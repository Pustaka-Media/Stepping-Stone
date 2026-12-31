<h1>Metode Variasional: Prinsip Rayleigh-Ritz</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Prinsip minimum energi dan bukti teorema variasional Rayleigh-Ritz; batas bawah Temple/Weinstein; fungsi uji Gaussian, eksponensial (Slater), polinomial, dan hiperbolik; skala variasional dan Teorema Virial; aplikasi 1D (bukti keadaan terikat, anharmonik, quantum bouncer, sumur ganda) dan 3D (Yukawa, Debye-Hückel, hidrogen l &gt; 0); matriks Rayleigh-Ritz dan teorema Hylleraas-Undheim; atom helium (Z_eff, korelasi, Hylleraas r₁₂, singlet/triplet); molekul H₂⁺ dan H₂ (Heitler-London, MO, CI); basis Gaussian dan STO-3G; jembatan konseptual Hartree-Fock, DFT, dan VMC; sistem terkurung nanometer; BEC Gross-Pitaevskii; prinsip hamburan Kohn/Schwinger; rantai spin dan VQE; serta dua studi kasus dan latihan terpadu. TIDAK membahas komputasi numerik penuh (dibahas di Buku 22 Fisika Kuantum).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8.</li>

  <li>Sakurai, J. J., &amp; Napolitano, J. (2020/2021). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4 / 978-1-108-58728-0.</li>

  <li>Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (2nd ed.). Springer. ISBN 978-0-306-44790-7 / 978-1-4757-0578-2.</li>

  <li>Szabo, A., &amp; Ostlund, N. S. (1996). <em>Modern Quantum Chemistry</em>. Dover Publications.</li>

  <li>Pethick, C. J., &amp; Smith, H. (2008). <em>Bose–Einstein Condensation in Dilute Gases</em> (2nd ed.). Cambridge University Press.</li>

</ul>

<details>
<summary><h2>Bab 1: Teorema Variasional dan Batas Atas Energi Keadaan Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membuktikan secara aljabar bahwa nilai harap Hamiltonian pada sembarang fungsi uji ternormalisasi tidak pernah lebih rendah dari energi keadaan dasar eksak E₀.</p>

  <details>
  <summary><h3>A. Bukti teorema variasional ⟨ψ|H|ψ⟩ ≥ E₀</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan ketidaksamaan dasar variasi dengan mengekspansi fungsi uji sembarang ke dalam basis eigen lengkap Hamiltonian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa energi percobaan selalu menjadi batas atas E₀ dan tepat sama hanya jika ψ berhimpit dengan keadaan dasar sejati.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ekspansi |ψ⟩ = ∑ c_n |n⟩ dengan ∑|c_n|² = 1.</li>

    <li>Penulisan ⟨H⟩ = ∑ |c_n|² E_n ≥ E₀ ∑ |c_n|² = E₀.</li>

    <li>Penggunaan kuosien Rayleigh-Ritz untuk fungsi uji tak ternormalisasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[ψ] = ⟨ψ|H|ψ⟩ / ⟨ψ|ψ⟩ ≥ E₀; selisih E[ψ] − E₀ = ∑ |c_n|²(E_n − E₀) ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih fungsi uji ψ(x; α) yang terintegralkan kuadrat dan memenuhi syarat batas fisis sistem.</li>

    <li>Hitung norma ⟨ψ|ψ⟩ serta nilai harap energi ⟨ψ|H|ψ⟩ sebagai fungsi parameter α.</li>

    <li>Minimalkan E(α) dengan dE/dα = 0 lalu verifikasi turunan kedua positif.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila fungsi uji memiliki kesalahan komponen keadaan eksitasi sebesar c₁ = 0,10 (10% amplitudo!), maka peluang |c₁|² = 0,01 hanya 1%. Artinya error energi variasi berorde kuadratik O(ε²) jauh lebih akurat dibanding error fungsi gelombang itu sendiri O(ε)! Latihan: hitung batas E[ψ] bila c₀ = 0,99 dan c₁ = √(1−0,99²) pada sumur dengan E₁ = 4E₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode variasional relativistik Dirac yang tak berbatas bawah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis seluruh Bab 2 hingga Bab 16. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Introduction to Quantum Mechanics (3rd ed.), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi uji tak kontinu atau melanggar syarat batas sehingga energi tampak di bawah E₀.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan orde dua pada energi vs orde satu pada fungsi gelombang</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa metode Rayleigh-Ritz mampu menghasilkan energi akurat hingga empat desimal meski bentuk fungsi ujinya hanya kasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan lewat ekspansi |ψ⟩ = |0⟩ + ε|δψ⟩ bahwa suku linier ε pada ⟨H⟩ menghilang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat stasioner δ⟨H⟩ = 0 tepat di sekitar setiap eigenstate |n⟩.</li>

    <li>Implikasi praktis: menebak bentuk puncak kasar saja sudah memberi energi sangat dekat E₀.</li>

    <li>Peringatan: nilai harap operator selain energi (seperti ⟨x²⟩ atau ⟨δ(r)⟩) tetap memiliki galat O(ε)!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δE = O(ε²) untuk |ψ⟩ = |0⟩ + ε|δψ⟩; namun δ⟨x²⟩ = O(ε).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai harap H pada fungsi uji dengan parameter optimal α*.</li>

    <li>Bandingkan error relatif energi terhadap error relatif nilai harap posisi ⟨r⟩ atau kerapatan inti |ψ(0)|².</li>

    <li>Tarik kesimpulan mengenai kecukupan fungsi uji bagi besaran teramati selain energi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi uji Gaussian untuk keadaan dasar atom hidrogen memiliki selisih energi E_opt = −11,5 eV vs eksak −13,6 eV (galat 15%), padahal nilai |ψ(0)|² di inti meleset hingga ~37%. Kesalahan kuadratik hanya menguntungkan energi, bukan kerapatan probabilitas lokal! Latihan: mengapa prinsip stasioner tidak melindungi ⟨δ(r)⟩?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan prinsip variasi untuk nilai harap operator umum (Dalgarno-Stewart) diulas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan batas tafsir sifat gelombang hasil variasi pada Bab 12. <strong>Sumber:</strong> Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai kerapatan elektron lokal |ψ(0)|² sama akuratnya dengan energi E₀ hasil optimasi.</p>

  </details>

  <details>
  <summary><h3>C. Syarat kelayakan fungsi uji: kontinuitas, normalisasi, dan batas</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aturan ketat agar fungsi uji ψ berada di dalam ranah (domain) operator Hermitean H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi uji tak sah (diskontinu, berujung tajam tak fisis) yang menyebabkan integrasi bagian gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kewajiban ψ dan ∂ψ/∂x kontinu (kecuali pada potensial delta Dirac).</li>

    <li>Konvergensi integral ⟨ψ|ψ⟩ &lt; ∞ dan ⟨ψ|p²|ψ⟩ &lt; ∞.</li>

    <li>Penggunaan bentuk simetri kuadratik |ψ&#x27;|² untuk menjaga energi kinetik tetap positif.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨T⟩ = (ℏ²/2m) ∫ |∇ψ|² d³r ≥ 0 (integrasi parsial dengan suku batas nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa bahwa ψ(x) → 0 cukup cepat saat |x| → ∞.</li>

    <li>Pastikan turunan pertama ψ&#x27; tidak memiliki lonjakan patah tak terhingga.</li>

    <li>Hitung energi kinetik melalui bentuk (ℏ²/2m)∫|∇ψ|² agar otomatis positif dan mudah diintegralkan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi segitiga sederhana ψ(x) = a − |x| untuk |x| ≤ a pada kotak 1D tetap sah dipakai dalam bentuk ∫|ψ&#x27;|²dx karena turunannya hanya lompat hingga (finite step), menghasilkan E = 5ℏ²/(ma²) = 10,00 × ℏ²/(2ma²) vs eksak π² ≈ 9,87 × ℏ²/(2ma²) (galat hanya 1,3%!). Latihan: buktikan energi batas bawah untuk fungsi persegi datar konstan gagal dihitung ⟨p²⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori ruang Sobolev H¹ untuk batas matematis ketat hanya disebutkan sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan sebelum menghitung integral Bab 2–5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk −ψ·ψ&#x27;&#x27; di titik patah fungsi segitiga sehingga kehilangan kontribusi positif delta Dirac.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan teorema variasional dengan prinsip aksi stasioner klasik</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan paralelisme antara meminimalkan fungsional kuosien Rayleigh dan persamaan Euler-Lagrange kalkulus variasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa syarat δ⟨ψ|H − E|ψ⟩ = 0 menghasilkan kembali persamaan Schrödinger tak bergantung waktu H|ψ⟩ = E|ψ⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pengali Lagrange E untuk menegakkan kendala normalisasi ⟨ψ|ψ⟩ = 1.</li>

    <li>Variasi independen terhadap ⟨δψ| dan |δψ⟩.</li>

    <li>Penemuan bahwa titik pelana (saddle point) berkorespondensi dengan keadaan tereksitasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ℒ[ψ, ψ*] = ⟨ψ|H|ψ⟩ − E(⟨ψ|ψ⟩ − 1); δℒ = 0 ⇔ (H − E)|ψ⟩ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tuliskan fungsional Lagrangian kuantum dengan pengali Lagrange E.</li>

    <li>Lakukan variasi pertama terhadap ψ* sambil menahan ψ tetap.</li>

    <li>Tarik keluar ⟨δψ| sehingga diperoleh persamaan eigen Schrödinger stasioner.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kita menambahkan kondisi kendala ⟨ψ|ψ⟩ = 1 lewat pengali λ, variasi δ(⟨ψ|H|ψ⟩ − λ⟨ψ|ψ⟩) = 0 secara langsung memaksa H|ψ⟩ = λ|ψ⟩. Nilai stasioner fungsional tersebut tepat bernilai eigen λ = E_n! Latihan: periksa apakah variasi pada keadaan eksitasi pertama merupakan minimum lokal atau titik pelana.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan formal fungsional densitas (DFT Hohenberg-Kohn) dibahas singkat di Bab 10C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani intuisi mekanika klasik ke optimasi linier Rayleigh-Ritz Bab 5. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kendala normalisasi sehingga nilai minimum absolut yang ditemukan selalu solusi trivial ψ ≡ 0.</p>

  </details>

  <details>
  <summary><h3>E. Pengecekan batas bawah energi (Temple dan Weinstein) secara singkat</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan fakta penting bahwa metode variasional standar hanya memberi batas atas, sehingga diperlukan ketidaksamaan pelengkap untuk mengurung nilai eksak E₀.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar pita jaminan ketidakpastian menggunakan varians energi ΔH = √(⟨H²⟩ − ⟨H⟩²).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ketidaksamaan Weinstein: selalu ada minimal satu nilai eigen dalam selang [⟨H⟩ − ΔH, ⟨H⟩ + ΔH].</li>

    <li>Ketidaksamaan Temple untuk batas bawah E₀ bila batas bawah E₁ diketahui.</li>

    <li>Ukuran kualitas fungsi uji sejati dari rasio ΔH/|⟨H⟩|.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E₀ ≥ ⟨H⟩ − (⟨H²⟩ − ⟨H⟩²) / (E₁ − ⟨H⟩) (bila ⟨H⟩ &lt; E₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai harap ⟨H⟩ dan varians energi σ_E² = ⟨H²⟩ − ⟨H⟩².</li>

    <li>Gunakan ketidaksamaan Weinstein untuk memastikan posisi eigenstate terdekat.</li>

    <li>Bila batas bawah E₁ tersedia, terapkan rumus Temple untuk mengurung nilai eksak E₀.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu fungsi uji memberi ⟨H⟩ = −0,490 a.u. dengan σ_E = 0,070 a.u. (σ_E² = 0,0049) dan diketahui E₁ ≥ −0,125 a.u., maka batas bawah Temple adalah E₀ ≥ −0,490 − 0,0049/(−0,125 + 0,490) ≈ −0,5034 a.u., yang secara sah mengurung energi keadaan dasar eksak hidrogen E₀ = −0,5000 a.u. Latihan: mengapa menghitung ⟨H²⟩ lebih sulit untuk fungsi berpatah?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan metode Eckart dan Stevenson lanjut di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alat kontrol kualitas bagi estimasi energi Bab 3–7. <strong>Sumber:</strong> Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap variasi mendekati E₀ sudah tuntas hanya karena ⟨H⟩ turun saat parameter ditambah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi Uji Dasar: Gaussian, Eksponensial, dan Polinomial</h2></summary>

<p><strong>Catatan:</strong> Kualitas dan kemudahan integrasi analitik sangat bergantung pada pemilihan bentuk fungsi uji yang meniru perilaku asimtotik potensial target.</p>

  <details>
  <summary><h3>A. Fungsi uji Gaussian untuk osilator harmonik dan potensial kurung</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan fungsi uji ψ(x) = A e^(−βx²) dan menghitung energi kinetik serta potensialnya secara analitik menggunakan integral Gaussian baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter optimal β* melalui turunan dE/dβ = 0 dan membandingkan hasilnya terhadap energi eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Integral Gaussian baku: ∫e^(−2βx²)dx = √(π/(2β)).</li>

    <li>Energi kinetik ⟨T⟩ = ℏ²β/(2m) yang linier terhadap β.</li>

    <li>Kecocokan eksak untuk osilator harmonik dan galat sangat kecil untuk potensial x⁴.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x; β) = (2β/π)^(1/4) e^(−βx²); ⟨x²⟩ = 1/(4β); ⟨x⁴⟩ = 3/(16β²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi ψ(x; β) menggunakan integral Gaussian standar.</li>

    <li>Hitung ⟨T⟩ = ℏ²β/(2m) dan ⟨V(x)⟩ sebagai fungsi β.</li>

    <li>Selesaikan dE/dβ = 0 untuk menemukan lebar optimal β* dan energi minimum E(β*).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk osilator anharmonik kuartik V(x) = c·x⁴ (T = −ℏ²/2m d²/dx²), fungsi uji Gaussian memberi E(β) = ℏ²β/(2m) + 3c/(16β²). Turunan dE/dβ = 0 menghasilkan β* = (3mc/(4ℏ²))^(1/3) dan E_min = (3/4)·(3/4)^(1/3) · (ℏ⁴c/m²)^(1/3) ≈ 0,681 (ℏ⁴c/m²)^(1/3), hanya meleset ~2,0% dari nilai numerik eksak ≈ 0,668 (ℏ⁴c/m²)^(1/3)! Latihan: uji fungsi yang sama untuk V(x) = ½mω²x².</p>

  <h4>Batas Cakupan</h4>
  <p>Kombinasi Gaussian multi-pusat untuk molekul dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pilihan fungsi uji utama untuk sumur halus Bab 3 dan kimia komputasi. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah faktor 2 dalam eksponen ∫|ψ|²dx = ∫e^(−2βx²)dx sehingga salah nilai β*.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi uji eksponensial (Slater-type) untuk potensial Coulomb</h3></summary>

  <p><strong>Catatan:</strong> Memakai bentuk ekor eksponensial ψ(r) = A e^(−αr) yang menangkap tepat titik puncak lancip inti (nuclear cusp) pada atom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi atom hidrogen dan ion mirip-hidrogen dengan parameter perisai efektif α = Z_eff / a₀.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Syarat cusp Kato pada potensial −Ze²/(4πε₀r) di r = 0.</li>

    <li>Keunggulan ekor e^(−αr) dibanding Gaussian e^(−βr²) di jarak jauh r → ∞.</li>

    <li>Alasan mengapa orbital tipe Slater (STO) konvergen cepat untuk satu atom namun sulit diintegralkan untuk banyak pusat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_STO(r; α) = √(α³/π) e^(−αr); ⟨T⟩ = ℏ²α²/(2m); ⟨1/r⟩ = α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan koordinat bola 4πr²dr untuk menormalisasi e^(−αr).</li>

    <li>Hitung ⟨T⟩ ∝ α² dan ⟨V⟩ ∝ −Zα.</li>

    <li>Minimalkan E(α) = Aα² − Bα untuk mendapatkan α* = B/(2A) dan energi minimum −B²/(4A).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ion mirip-hidrogen bermuatan inti Z, fungsi uji e^(−αr) memberi E(α) = (ℏ²α²/(2m)) − Ze²α/(4πε₀). Optimasi dE/dα = 0 menghasilkan α* = Z/a₀ dan tepat mereproduksi energi eksak E₀ = −13,6 Z² eV! Latihan: uji fungsi uji Gaussian pada potensial Coulomb 3D dan hitung persentase galatnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan perluasan STO-3G (3 Gaussian meniru 1 Slater) diperkenalkan di Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk perhitungan atom helium pada Bab 7. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi Gaussian murni untuk potensial Coulomb 3D tanpa memperkirakan bahwa galat puncaknya mencapai ~15%.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi uji polinomial sederhana pada kotak terbatas</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan polinomial orde rendah seperti x(a−x) yang otomatis bernilai nol di dinding sumur tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai energi variasi sumur tak hingga dan sumur berdasar miring tanpa memakai fungsi trigonometri.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pembangunan bentuk dasar ψ(x) = x^p (a−x)^q yang selalu memenuhi ψ(0) = ψ(a) = 0.</li>

    <li>Penggunaan parameter pangkat atau koefisien linier c pada ψ = x(a−x)(1 + cx).</li>

    <li>Konvergensi cepat menuju π² ≈ 9,8696.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x) = N·x(a−x); E = 10 ℏ²/(2ma²) = 5 ℏ²/(ma²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bangun polinomial simetris yang tepat nol di kedua tepi batas x = 0 dan x = a.</li>

    <li>Hitung ∫₀ᵃ |ψ&#x27;|²dx dan ∫₀ᵃ |ψ|²dx memakai rumus integral polinomial dasar.</li>

    <li>Bandingkan kuosien E dengan nilai eksak π²ℏ²/(2ma²).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi parabola sederhana ψ(x) = x(a−x) memberi E = 10,000 × ℏ²/(2ma²), selisih hanya 1,32% dari nilai eksak π² ≈ 9,8696! Dengan satu parameter simetri tambahan ψ(x) = x(a−x)[1 + γx(a−x)], galatnya langsung anjlok ke bawah 0,02%. Latihan: coba fungsi kubik ψ(x) = x(a−x)(2x−a) untuk keadaan eksitasi pertama n = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Polinomial ortogonal Legendre/Chebyshev dibahas singkat pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan tebakan bentuk geometris sederhana di Bab 3. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku x tanpa memastikan syarat batas ψ(a) = 0 tetap terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi uji berbentuk Lorentzian, hiperbolik sech, dan daya r</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan alternatif fungsi uji berekor aljabar atau hiperbolik yang sesuai untuk potensial sumur pendek (Pöschl-Teller) maupun delta Dirac.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih bentuk fungsi uji berdasarkan kecepatan peluruhan potensial V(r) saat r → ∞.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ekor potensial jarak pendek (sumur segi empat/delta) → eksponensial atau sech(αx).</li>

    <li>Potensial meluruh lambat → uji bentuk (1 + αr²)⁻ᵖ.</li>

    <li>Pertimbangan kemudahan integrasi analitik vs numerik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x) = N·sech(αx) cocok eksak untuk potensial V(x) = −V₀ sech²(ax).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa laju peluruhan potensial V(x) di jarak jauh.</li>

    <li>Cocokkan bentuk asimtotik fungsi uji terhadap persamaan Schrödinger di luar sumur.</li>

    <li>Hitung energi kinetik dan potensial lalu minimalkan parameter skala α.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial delta Dirac V(x) = −g·δ(x), fungsi uji Gaussian ψ = (2β/π)^(1/4)e^(−βx²) memberi E(β) = ℏ²β/(2m) − g√(2β/π). Minimasi menghasilkan E_min = −mg²/(πℏ²), yakni tepat 2/π ≈ 63,7% dari energi eksak −mg²/(2ℏ²)! Sebaliknya fungsi uji e^(−κ|x|) langsung menghasilkan 100% eksak! Latihan: hitung E_min untuk sech(αx) pada potensial delta Dirac.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail integral fungsi Beta dan Gamma dicatat sebagai rujukan kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya daftar fungsi uji untuk Bab 3 dan Bab 4. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1 &amp; Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi berekor Gaussian terlalu curam pada potensial lemah berjangkauan pendek sehingga energi terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Skala parameter variasional dan Teorema Virial kuantum</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap fungsi uji yang dioptimasi terhadap parameter skala panjang α secara otomatis memenuhi Teorema Virial 2⟨T⟩ = ⟨r·∇V⟩.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan Teorema Virial untuk memeriksa kebenaran aljabar hasil optimasi parameter skala tanpa mengulang diferensiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Transformasi skala ψ_α(r) = α^(3/2) ψ(αr) menjaga normalisasi tetap 1.</li>

    <li>Skala energi kinetik ⟨T⟩_α = α²⟨T⟩₁ dan potensial homogen derajat-k ⟨V⟩_α = α⁻ᵏ⟨V⟩₁.</li>

    <li>Syarat dE/dα = 0 tepat memberikan 2⟨T⟩ = −k⟨V⟩ (contoh Coulomb k = −1 → 2⟨T⟩ = −⟨V⟩).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(α) = α²⟨T⟩₁ + α⁻ᵏ⟨V⟩₁; pada α*: 2⟨T⟩ = −k⟨V⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan derajat homogenitas k dari potensial V(αr) = αᵏ V(r).</li>

    <li>Tulis energi total sebagai fungsi α²⟨T⟩₁ + αᵏ⟨V⟩₁.</li>

    <li>Setelah memperoleh α*, periksa apakah perbandingan ⟨T⟩/⟨V⟩ tepat memenuhi Teorema Virial.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial Coulomb V ∝ r⁻¹ (k = −1), setiap fungsi uji berskala optimal wajib memenuhi ⟨T⟩ = −½⟨V⟩ = −E_opt! Pada atom helium dengan perisai efektif Z*, cek bahwa ⟨T⟩ = +2,8477 a.u. dan ⟨V⟩ = −5,6953 a.u., tepat menghasilkan rasio −⟨V⟩/⟨T⟩ = 2,0000! Latihan: periksa rasio Virial untuk potensial kuartik V ∝ x⁴ (k = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Modifikasi Teorema Virial untuk potensial tak homogen dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai uji wajib pada atom helium (Bab 7) dan molekul H₂ (Bab 8). <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4 &amp; Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor normalisasi α^(d/2) saat menskalakan koordinat r menjadi αr dalam d dimensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Aplikasi Variasional pada Sistem 1D dan Bukti Keadaan Terikat</h2></summary>

<p><strong>Catatan:</strong> Penerapan prinsip variasi pada potensial 1D sederhana memberi intuisi tajam sekaligus membuktikan teorema terkenal bahwa setiap sumur tarik 1D selalu memiliki minimal satu keadaan terikat.</p>

  <details>
  <summary><h3>A. Bukti adanya keadaan terikat pada setiap sumur tarik 1D</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan teorema fundamental mekanika kuantum 1D bahwa betapapun dangkalnya potensial tarik V(x) ≤ 0, energi variasi E[ψ] selalu bisa dibuat negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai fungsi uji Gaussian lebar (β → 0) untuk menunjukkan suku potensial ∝ −√β mengalahkan suku kinetik ∝ +β.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Syarat potensial tarik: ∫V(x)dx &lt; 0 dengan V(x) ≤ 0.</li>

    <li>Pada β sangat kecil, ⟨T⟩ ∝ β menuju nol lebih cepat daripada ⟨V⟩ ∝ √β.</li>

    <li>Kegagalan bukti serupa pada dimensi 3D (munculnya ambang kedalaman sumur!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(β) ≈ (ℏ²/2m)β − √(2β/π) |∫ V(x)dx| &lt; 0 untuk β cukup kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih fungsi uji Gaussian lebar ψ(x) = (2β/π)^(1/4) e^(−βx²).</li>

    <li>Aproksimasi e^(−2βx²) ≈ 1 di dalam integral potensial berjangkauan sempit.</li>

    <li>Ambil limit β → 0⁺ dan tunjukkan suku negatif selalu mendominasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sumur tarik sangat dangkal V₀ = 1 meV selebar a = 1 Å (∫Vdx = −10⁻¹³ eV·m), terdapat nilai β cukup kecil sehingga suku potensial negatif melampaui energi kinetik positif, menjamin adanya minimal satu keadaan terikat di 1D. Latihan: mengapa argumen ini berhasil di 2D (secara logaritmik) namun gagal di 3D?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian eksak kondisi ambang 3D (Bargmann bound) dirujuk ke buku mekanika kuantum lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perilaku batas dimensi rendah dibandingkan potensial 3D Bab 4. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1 &amp; Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kesimpulan &#x27;selalu ada keadaan terikat&#x27; ke sumur bola dangkal 3D seperti deuteron.</p>

  </details>

  <details>
  <summary><h3>B. Osilator anharmonik kuartik dan perbandingan terhadap pertubasi</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan akurasi metode variasi Gaussian terhadap deret pertubasi Rayleigh-Schrödinger orde satu untuk V(x) = ½mω²x² + λx⁴.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi E₀(λ) di rezim kopling lemah (λ kecil) hingga kopling sangat kuat (λ → ∞) di mana deret pertubasi divergen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kelemahan deret pertubasi yang hanya sah untuk λ ≪ m²ω³/ℏ.</li>

    <li>Stabilitas metode variasi untuk seluruh nilai λ &gt; 0.</li>

    <li>Solusi persamaan kubik optimal β³ − (mω/2ℏ)²β − 3mλ/(4ℏ²) = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(β) = ℏ²β/(2m) + mω²/(8β) + 3λ/(16β²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi total E(β) memakai momen Gaussian ⟨x²⟩ dan ⟨x⁴⟩.</li>

    <li>Turunkan terhadap β dan selesaikan persamaan kubik untuk β*(λ).</li>

    <li>Bandingkan hasil variasi terhadap E_PT = ½ℏω + 3λℏ²/(4m²ω²) saat λ membesar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satuan ℏ = m = ω = 1, untuk λ = 1,0 pertubasi orde pertama memberi E_PT = 0,5 + 0,75 = 1,250, padahal nilai eksak numeriknya sekitar 0,804! Metode variasi Gaussian langsung menghasilkan E_var ≈ 0,812 (galat hanya ~1,0%!). Latihan: bandingkan kedua metode pada λ = 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi Padé dan penjumlahan Borel untuk deret divergen di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan nyata variasi atas pertubasi Buku 16. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus pertubasi orde satu pada λ = 1 lalu melaporkan hasil yang meleset lebih dari 50%.</p>

  </details>

  <details>
  <summary><h3>C. Partikel dalam sumur linier (quantum bouncer) dan fungsi Airy</h3></summary>

  <p><strong>Catatan:</strong> Menaksir energi keadaan dasar partikel yang memantul di atas lantai keras x = 0 di bawah medan gravitasi konstan V(x) = mgx.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai fungsi uji ψ(x) = x e^(−αx) dan membandingkannya terhadap akar pertama fungsi Airy eksak a₁ ≈ 2,3381.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Syarat batas dinding keras ψ(0) = 0 dan ψ(∞) = 0.</li>

    <li>Integral mudah dengan fungsi Gamma ∫₀∞ xⁿ e^(−2αx)dx = n!/(2α)^(n+1).</li>

    <li>Skala energi karakteristik E_g = (½mg²ℏ²)^(1/3).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_eksak = 2,3381·E_g; ψ(x) = 2α^(3/2) x e^(−αx) → ⟨T⟩ = ℏ²α²/(2m), ⟨V⟩ = 3mg/(2α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi ψ(x) = N·x·e^(−αx) di interval [0, ∞).</li>

    <li>Hitung ⟨T⟩ dan ⟨V⟩ sebagai fungsi parameter skala α.</li>

    <li>Minimalkan E(α) dan bandingkan terhadap nilai eksak Airy.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan fungsi uji x e^(−αx), diperoleh E(α) = ℏ²α²/(2m) + 3mg/(2α). Minimasi menghasilkan α* = (3m²g/(2ℏ²))^(1/3) dan E_min = (3/2)·(9/2)^(1/3)·E_g ≈ 2,476 E_g (dibanding akar Airy eksak 2,338 E_g → galat 5,9%!). Untuk neutron di gravitasi bumi, E_g ≈ 0,602 peV sehingga E₀ ≈ 1,41 peV. Latihan: coba ψ(x) = x e^(−βx²) untuk melihat apakah galatnya lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksperimen pantulan neutron ultra-dingin Nesvizhevsky dicatat sebagai validasi nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem potensial linier ke aproksimasi WKB Buku 19. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1 &amp; Ch. 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ψ(x) = e^(−αx) yang tidak bernilai nol di dinding keras x = 0.</p>

  </details>

  <details>
  <summary><h3>D. Sumur potensial ganda (double-well) dan pemisahan terowongan</h3></summary>

  <p><strong>Catatan:</strong> Memakai fungsi uji superposisi simetris dan antisimetris dua Gaussian terpusat di ±x₀ untuk menaksir energi keadaan dasar dan pemisahan energi ΔE = E₁ − E₀.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tumpang tindih S = ⟨ψ_L|ψ_R⟩ serta pemisahan terowongan pada sumur ganda simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kombinasi simetris (genap) ψ₊ ∝ ψ_L + ψ_R dan antisimetris (ganjil) ψ₋ ∝ ψ_L − ψ_R.</li>

    <li>Pengaruh tumpang tindih S = e^(−2βx₀²) di penyebut energi.</li>

    <li>Dasar intuitif molekul ion H₂⁺ (Bab 8) dan inversi molekul amonia NH₃.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_± = (H_LL ± H_LR) / (1 ± S); pemisahan ΔE = E₋ − E₊.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih dua fungsi Gaussian terlokalisasi di dasar masing-masing sumur −x₀ dan +x₀.</li>

    <li>Hitung integral tumpang tindih S, elemen diagonal H_LL, dan elemen silang H_LR.</li>

    <li>Evaluasi E₊ dan E₋ serta selisihnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua sumur terpisah cukup jauh sehingga S = 0,05, H_LL = 1,00 eV, dan H_LR = −0,08 eV, maka keadaan dasar simetris turun ke E₊ = 0,92/1,05 ≈ 0,876 eV sedangkan keadaan ganjil naik ke E₋ = 1,08/0,95 ≈ 1,137 eV. Pemisahan energi terowongan menjadi ΔE ≈ 0,261 eV! Latihan: berapa ΔE jika jarak kedua sumur diperjauh sehingga S → 0?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan terowongan WKB instan untuk sumur ganda dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka konseptual langsung bagi ikatan kovalen H₂⁺ dan H₂ di Bab 8. <strong>Sumber:</strong> Shankar (1994), Ch. 16.1 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan integral tumpang tindih S di penyebut sehingga memperoleh E_± simetris palsu.</p>

  </details>

  <details>
  <summary><h3>E. Keadaan eksitasi pertama melalui fungsi uji ortogonal (ganjil)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana prinsip variasi dapat diperluas untuk mencari batas atas energi eksitasi pertama E₁ jika fungsi uji dijamin ortogonal terhadap |0⟩.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan simetri paritas ganjil ψ(−x) = −ψ(x) pada potensial simetris untuk menjamin ⟨0|ψ⟩ = 0 secara otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Teorema batas atas E₁: bila ⟨ψ|0⟩ = 0 maka ⟨ψ|H|ψ⟩ ≥ E₁.</li>

    <li>Keuntungan simetri paritas: tidak perlu mengetahui fungsi gelombang dasar |0⟩ secara eksak!</li>

    <li>Contoh aplikasi pada osilator harmonik dan sumur segi empat tak hingga.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[ψ_ganjil] ≥ E₁ (jika V(−x) = V(x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan potensial bersifat simetris genap V(−x) = V(x).</li>

    <li>Pilih fungsi uji berparitas ganjil (misal x·e^(−βx²)).</li>

    <li>Hitung kuosien Rayleigh-Ritz dan minimalkan parameter β untuk mendapatkan batas atas E₁.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk osilator harmonik 1D, fungsi uji ganjil ψ(x) = N·x·e^(−βx²) tepat menghasilkan energi eksak E₁ = 3ℏω/2 saat β* = mω/(2ℏ)! Untuk potensial kuartik V = cx⁴, fungsi yang sama langsung menghasilkan batas atas akurat bagi keadaan eksitasi pertama E₁. Latihan: gunakan ψ(x) = x(a² − x²) pada sumur [−a, a] untuk menaksir E₁ = 4π²ℏ²/(8ma²).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode matriks Rayleigh-Ritz untuk banyak keadaan eksitasi sekaligus menjadi fokus Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan perluasan keadaan eksitasi Bab 5 dan Bab 7E. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi uji tak simetris untuk mencari E₁ tanpa memproyeksikan keluar komponen keadaan dasar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Aplikasi Variasional pada Potensial Sentral 3D</h2></summary>

<p><strong>Catatan:</strong> Perluasan ke ruang tiga dimensi menuntut penanganan suku sentrifugal l(l+1)ℏ²/(2mr²) serta ketergantungan ambang kedalaman sumur untuk membentuk keadaan terikat.</p>

  <details>
  <summary><h3>A. Ambang keberadaan keadaan terikat pada potensial Yukawa dan sumur 3D</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa tidak seperti 1D, potensial tarik 3D yang terlalu lemah tidak mampu menahan partikel dalam keadaan terikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas kekuatan minimum potensial Yukawa V(r) = −(g/r)e^(−r/a) menggunakan fungsi uji eksponensial e^(−αr).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Dominasi energi kinetik ∝ α² melawan energi potensial ∝ −α³/(α+1/2a)³ di 3D.</li>

    <li>Nilai kritis perisai Yukawa untuk munculnya keadaan terikat pertama.</li>

    <li>Penerapan pada gaya nuklir kuat antara proton dan neutron (deuteron).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(α) = (ℏ²α²)/(2m) − 4gα³ / (2α + 1/a)²; syarat terikat: 2mg a / ℏ² &gt; 1,68 (nilai eksak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis fungsi uji radial e^(−αr) untuk keadaan l = 0.</li>

    <li>Hitung ⟨T⟩ = ℏ²α²/(2m) dan ⟨V⟩ menggunakan integral radial 4πr²dr.</li>

    <li>Cari nilai minimum parameter kekuatan g·a agar E_min menyentuh tepat nol.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan fungsi uji eksponensial e^(−αr), energi bernilai negatif hanya ketika parameter tak berdimensi λ = 2mga/ℏ² &gt; 2,00 (batas atas variasi terhadap nilai kritis eksak λ_c ≈ 1,680!). Artinya jika jangkauan perisai terlalu pendek (a terlalu kecil), elektron langsung lepas menjadi keadaan bebas. Latihan: turunkan batas kritis untuk sumur bola segi empat 3D.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema ketidaksamaan Bargmann tidak dijabarkan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras tajam terhadap hasil 1D pada Bab 3A. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4 &amp; Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka keberadaan satu titik minimum energi negatif pada α tertentu tanpa mengecek apakah nilainya memang &lt; 0.</p>

  </details>

  <details>
  <summary><h3>B. Atom hidrogen dengan fungsi uji Gaussian vs eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kualitas numerik dua fungsi uji paling populer dalam fisika atom dan kimia kuantum pada sistem yang solusi eksaknya diketahui penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase galat energi E₀ dan nilai harap ⟨r⟩ antara fungsi Gaussian dan eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hasil eksponensial e^(−αr): E = −13,606 eV (eksak 100%).</li>

    <li>Hasil Gaussian tunggal e^(−βr²): E = −(4/(3π))·27,21 eV ≈ −11,546 eV (galat 15,1%!).</li>

    <li>Alasan mengapa kimia komputasi memakai gabungan 3–6 Gaussian (STO-3G) untuk meniru satu eksponensial.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_gauss = −(4/3π) m e⁴/((4πε₀)²ℏ²) = −0,4244 Hartree (vs eksak −0,5000 Hartree).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi ψ = (2β/π)^(3/4) e^(−βr²) dalam koordinat bola 3D.</li>

    <li>Hitung ⟨T⟩ = 3ℏ²β/(2m) dan ⟨−1/r⟩ = −2√(2β/π).</li>

    <li>Minimalkan terhadap β untuk mendapatkan β* = 8/(9πa₀²) dan E_min.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu fungsi Gaussian hanya mencapai energi −0,4244 Hartree (−11,55 eV) dibandingkan nilai eksak hidrogen −0,5000 Hartree (−13,61 eV). Namun dengan hanya menggabungkan dua Gaussian saja (STO-2G), energi langsung melonjak akurat ke −0,4858 Hartree (galat turun drastis di bawah 3%!). Latihan: cek nilai energi untuk 3 Gaussian pada tabel kimia komputasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail algoritma optimasi basis Gaussian penuh dibahas pada kimia kuantum lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemilihan basis fungsi pada Bab 7 dan Bab 9. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2 &amp; Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 3 dimensi pada energi kinetik Gaussian 3D (3ℏ²β/2m alih-alih ℏ²β/2m).</p>

  </details>

  <details>
  <summary><h3>C. Keadaan l &gt; 0 dan peran penghalang sentrifugal</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan metode variasi pada keadaan angular tinggi seperti 2p (l = 1) dan 3d (l = 2) memakai faktor radial r^l e^(−αr).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa fungsi uji r^l e^(−αr) Y_l^m tepat menghasilkan energi eksak untuk tingkat terendah di setiap sektor momentum sudut l.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan sektor momentum sudut yang saling ortogonal karena kekekalan L².</li>

    <li>Fungsi uji radial R_l(r) = N·r^l e^(−αr) yang otomatis ortogonal terhadap seluruh sektor l&#x27; ≠ l.</li>

    <li>Energi eksak keadaan terendah pada tiap l: E_l = −13,6 eV / (l+1)².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(α) = ℏ²α²/(2m) − (Ze²/(4πε₀))·[α/(l+1)]; minimum di α* = Z/[(l+1)a₀].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih fungsi uji ψ = N r^l e^(−αr) Y_l^m(θ, φ).</li>

    <li>Masukkan ke Hamiltonian radial termasuk suku sentrifugal l(l+1)ℏ²/(2mr²).</li>

    <li>Minimalkan terhadap α untuk memperoleh energi E_min.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan 2p (l = 1) hidrogen, tebakan radial r e^(−αr) memberi α* = 1/(2a₀) dan energi E = −13,6/4 = −3,40 eV (eksak!). Untuk keadaan 3d (l = 2), r² e^(−αr) menghasilkan α* = 1/(3a₀) dan E = −13,6/9 = −1,51 eV (juga eksak!). Latihan: mengapa r e^(−αr) tidak dapat langsung dipakai untuk mencari energi 3p?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan variasi keadaan 2s (orthogonal ke 1s) diuji di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan simetri rotasi untuk menurunkan dimensi optimasi. <strong>Sumber:</strong> Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku sentrifugal ganda ketika sudah menghitung energi kinetik 3D penuh ∇².</p>

  </details>

  <details>
  <summary><h3>D. Osilator harmonik 3D isotropik dan degenerasi</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi konsistensi energi keadaan dasar E₀ = 3ℏω/2 dan hubungan jari-jari rata-rata ⟨r²⟩ menggunakan fungsi uji Gaussian 3D.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kontribusi masing-masing derajat kebebasan (x, y, z) terhadap nilai harap energi total.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan fungsi gelombang ψ(x,y,z) = φ(x)φ(y)φ(z).</li>

    <li>Skala energi dasar menjadi 3 × ½ℏω = 3ℏω/2.</li>

    <li>Perbandingan terhadap osilator anharmonik radial V = ½mω²r² + λr⁴.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨T⟩ = 3ℏ²β/(2m); ⟨r²⟩ = 3/(4β); ⟨r⁴⟩ = 15/(16β²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan faktorisasi koordinat Kartesius atau koordinat bola untuk menghitung ⟨r²⟩ dan ⟨r⁴⟩.</li>

    <li>Substitusikan ke ekspresi kuosien Rayleigh-Ritz.</li>

    <li>Minimalkan terhadap β dan cek apakah Teorema Virial 2⟨T⟩ = ⟨r·∇V⟩ terpenuhi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator anharmonik 3D V(r) = λr⁴, momen ⟨r⁴⟩ = 15/(16β²) jauh lebih besar dibanding 1D (3/16β²). Minimasi E(β) = 3ℏ²β/(2m) + 15λ/(16β²) menghasilkan energi variasi yang sangat akurat untuk keadaan 1s isotropik! Latihan: hitung perbandingan ⟨r⁴⟩/⟨r²⟩² antara 1D dan 3D Gaussian.</p>

  <h4>Batas Cakupan</h4>
  <p>Kopling spin-orbit pada model kulit nuklir berada di cabang Fisika Nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi potensial 3D sebelum memasuki matriks Rayleigh-Ritz Bab 5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan momen 1D ⟨x⁴⟩ = 3/(16β²) untuk menggantikan ⟨r⁴⟩ 3D.</p>

  </details>

  <details>
  <summary><h3>E. Potensial Coulomb terperisai (Debye-Hückel) dan model plasma</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan metode variasi untuk menaksir pergeseran tingkat energi atom hidrogen yang terendam di dalam plasma panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang perisai Debye kritis λ_D saat tingkat 1s terdorong lepas ke kontinum (ionisasi tekanan).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Potensial terperisai V(r) = −(e²/(4πε₀r)) exp(−r/λ_D).</li>

    <li>Melemahnya energi ikat seiring memendeknya panjang Debye λ_D.</li>

    <li>Kesesuaian sangat baik dengan rumus analitik Yukawa Bab 4A.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat terikat 1s: λ_D / a₀ &gt; 0,84 (nilai eksak); batas variasi e^(−αr) memberi 1,00.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan parameter panjang perisai λ_D = a₀·u ke rumus energi Yukawa.</li>

    <li>Minimalkan E(α) secara numerik untuk beberapa nilai λ_D.</li>

    <li>Tentukan titik potong saat E_min mencapai nol.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam atmosfer plasma padat dengan panjang perisai Debye λ_D = 5 a₀ (~0,26 nm), energi ikat 1s atom hidrogen turun dari −13,6 eV menjadi sekitar −9,5 eV! Saat kerapatan plasma naik sehingga λ_D &lt; 0,84 a₀, keadaan terikat 1s lenyap sama sekali (fenomena Mott transition). Latihan: hitung energi variasi pada λ_D = 2 a₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek pergeseran plasma dinamis dari ion tetangga tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi nyata teori variasi pada fisika plasma dan astrofisika. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira atom di dalam plasma padat tetap memiliki deret energi tak hingga −13,6/n² eV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Metode Variasional Linier (Rayleigh-Ritz Matriks)</h2></summary>

<p><strong>Catatan:</strong> Dengan mengekspansi fungsi uji sebagai kombinasi linier dari N fungsi basis tetap |ψ⟩ = ∑ c_j |φ_j⟩, masalah kalkulus variasi berubah menjadi masalah nilai eigen matriks aljabar linier Hc = ESc.</p>

  <details>
  <summary><h3>A. Penurunan persamaan sekular umum Hc = ESc</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa minimasi kuosien Rayleigh-Ritz terhadap koefisien linier c_j melahirkan persamaan eigen tergeneralisasi dengan matriks tumpang tindih S.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks Hamiltonian H_ij = ⟨φ_i|H|φ_j⟩ dan matriks tumpang tindih S_ij = ⟨φ_i|φ_j⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ekspansi linier ψ = ∑_{j=1}^N c_j φ_j dengan fungsi basis φ_j tak harus ortogonal.</li>

    <li>Diferensiasi parsial ∂E/∂c_i* = 0 menghasilkan sistem linier ∑ (H_ij − E S_ij) c_j = 0.</li>

    <li>Syarat solusi non-trivial: determinan sekular det(H − E S) = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∑_{j=1}^N (H_ij − E S_ij) c_j = 0; det(H − E S) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih N fungsi basis yang secara fisis mencakup sifat sistem dan memenuhi syarat batas.</li>

    <li>Hitung elemen matriks simetris H_ij dan S_ij (bila basis ortonormal, S = I).</li>

    <li>Selesaikan persamaan nilai eigen umum untuk memperoleh N pendekatan energi E₀ ≤ E₁ ≤ ... ≤ E_{N−1}.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem basis 2 fungsi ortogonal dengan H₁₁ = 1,0 eV, H₂₂ = 3,0 eV, dan kopling H₁₂ = H₂₁ = 0,5 eV, determinan sekular (1−E)(3−E) − 0,25 = 0 memberi akar E = 2 ± √1,25 ≈ 0,882 eV dan 3,118 eV. Perhatikan bahwa keadaan bawah turun di bawah 1,0 eV dan keadaan atas terdorong di atas 3,0 eV (level repulsion)! Latihan: bagaimana hasil jika H₁₂ = 0?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan solver numerik berskala besar (Lanczos/Davidson) berada di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung utama bagi Bab 6 (teorema Hylleraas-Undheim), Bab 8 (LCAO), dan Bab 9. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4 &amp; Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan persamaan eigen biasa Hc = Ec tanpa matriks tumpang tindih S saat basis tidak ortogonal.</p>

  </details>

  <details>
  <summary><h3>B. Teorema pemisahan Hylleraas-Undheim-MacDonald</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa tidak hanya E₀, seluruh N energi eigen hasil diagonalisasi matriks N×N merupakan batas atas sejati bagi N energi eigen eksak pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat monotonik bahwa menambah satu fungsi basis baru selalu menurunkan (atau mempertahankan) seluruh taksiran energi eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ketidaksamaan ketat: E_k^(N) ≥ E_k^eksak untuk k = 0, 1, ..., N−1.</li>

    <li>Sifat penyisipan (interlacing): E_0^(N+1) ≤ E_0^(N) ≤ E_1^(N+1) ≤ E_1^(N).</li>

    <li>Jaminan konvergensi dari atas seiring penambahan ukuran basis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_k^(N+1) ≤ E_k^(N) dan E_k^(N) ≥ E_k^eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi E₀, E₁, ..., E_{N−1} untuk ukuran basis N.</li>

    <li>Tambahkan satu fungsi basis baru yang independen linier sehingga menjadi N+1.</li>

    <li>Verifikasi bahwa setiap akar energi baru turun atau tetap terhadap akar sebelumnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat kita memperluas basis sumur tak hingga dari N = 1 (hanya x(a−x)) ke N = 2 dengan menambahkan x²(a−x)² (simetris), taksiran keadaan dasar turun dari 10,000 menjadi 9,8697 × ℏ²/(2ma²) (selisih hanya 0,001% dari π² = 9,8696!), sekaligus langsung memunculkan batas atas keadaan genap berikutnya E₂ ≈ 102,1 vs eksak 9π² ≈ 88,8. Latihan: mengapa keadaan ganjil E₁ tak muncul dalam basis itu?</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap memakai teorema minimax Courant-Fischer dicatat sebagai rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan perhitungan keadaan eksitasi pada metode konfigurasi interaksi (CI). <strong>Sumber:</strong> Szabo &amp; Ostlund (1996) &amp; Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan fungsi basis baru yang bergantung linier sehingga matriks S menjadi singular (det S = 0).</p>

  </details>

  <details>
  <summary><h3>C. Orthonormalisasi Löwdin dan stabilitas kondisi matriks S</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara mengubah persamaan eigen umum Hc = ESc menjadi bentuk standar H&#x27;c&#x27; = Ec&#x27; melalui transformasi S⁻¹/² dan menghindari bahaya ketergantungan linier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kondisi matriks S hampir singular menggunakan bilangan kondisi κ(S) = λ_max/λ_min.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Transformasi ortogonalisasi simetris Löwdin: H&#x27; = S⁻¹/² H S⁻¹/².</li>

    <li>Bahaya overcompleteness saat dua fungsi Gaussian memiliki eksponen hampir identik.</li>

    <li>Pemangkasan vektor eigen S yang bernilai kecil (&lt; 10⁻⁶) untuk stabilitas numerik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S = U Λ U†; S⁻¹/² = U Λ⁻¹/² U†; c&#x27; = S¹/² c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Diagonalisasi matriks tumpang tindih simetris S untuk memeriksa seluruh nilai eigennya.</li>

    <li>Pastikan nilai eigen terkecil λ_min cukup besar (&gt; 10⁻⁶).</li>

    <li>Bentuk H&#x27; = S⁻¹/² H S⁻¹/² lalu diagonalisasi dengan routine matriks Hermitean standar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua orbital atom hidrogen hampir bertindih sehingga S₁₂ = 0,999, maka nilai eigen matriks S adalah 1,999 dan 0,001 (bilangan kondisi κ ≈ 2000). Akibatnya kesalahan pembulatan 10⁻¹² langsung teramplifikasi ribuan kali saat membalik S⁻¹/²! Latihan: berapa nilai eigen S bila S₁₂ = 0,25?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma dekomposisi Cholesky diperkenalkan singkat pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kestabilan perhitungan basis besar di Bab 8 dan Bab 9. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Modern Quantum Chemistry, Ch. 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan inversi langsung pada matriks tumpang tindih tanpa memeriksa bilangan kondisinya.</p>

  </details>

  <details>
  <summary><h3>D. Pemanfaatan simetri blok-diagonal untuk memangkas ukuran matriks</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana mengelompokkan fungsi basis berdasarkan bilangan kuantum simetri (paritas, L_z, spin) memecah matriks besar menjadi blok-blok kecil bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan komputasi yang sebanding dengan O(N³) ketika satu matriks dipecah menjadi beberapa blok simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Jika [H, P] = 0 maka elemen matriks antara basis genap dan ganjil tepat nol.</li>

    <li>Penerapan pada molekul diatomik simetris (gerade/ungerade, σ/π).</li>

    <li>Pengurangan waktu diagonalisasi drastis dari (N₁+N₂)³ menjadi N₁³ + N₂³.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_genap,ganjil = 0; biaya diagonalisasi ∝ N³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi seluruh operator simetri yang komut dengan Hamiltonian H.</li>

    <li>Kelompokkan fungsi basis ke dalam masing-masing representasi tak tereduksi.</li>

    <li>Diagonalisasi setiap blok secara terpisah lalu gabungkan spektrum energinya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah matriks 100×100 membutuhkan sekitar 10⁶ operasi kubik untuk didiagonalisasi. Bila dipecah rata oleh simetri paritas menjadi dua blok 50×50, biayanya turun menjadi 2 × 50³ = 2,5×10⁵ operasi—4× lebih cepat tanpa kehilangan akurasi sedikit pun! Latihan: berapa penghematan jika terpecah menjadi 4 blok sama besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori grup karakter penuh untuk molekul poliatomik berada pada Kimia Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis keadaan σ_g vs σ_u molekul H₂⁺ di Bab 8. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyia-nyiakan komputasi dengan mencampur orbital s, p, d dalam satu matriks padat tanpa pemisahan blok.</p>

  </details>

  <details>
  <summary><h3>E. Kombinasi parameter non-linier dan linier (optimasi bersarang)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan strategi terbaik yang memadukan fleksibilitas parameter eksponen α (optimasi non-linier) dengan akurasi matriks Rayleigh-Ritz (optimasi linier).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang loop optimasi dua lapis: loop luar menggeser eksponen β, loop dalam mendiagonalisasi Hc = ESc.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pengurangan dimensi optimasi non-linier yang rentan minimum lokal.</li>

    <li>Pencapaian akurasi ekstrem dengan hanya beberapa fungsi basis yang eksponennya dioptimasi.</li>

    <li>Contoh nyata keberhasilan fungsi uji Hylleraas pada atom helium.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_min = min_{α} [ min_{c} (c† H(α) c) / (c† S(α) c) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan sekumpulan tebakan awal eksponen non-linier α.</li>

    <li>Untuk tiap α, bentuk matriks H(α) dan S(α) lalu cari akar terkecil E₀(α).</li>

    <li>Gunakan algoritma optimasi skalar (misal golden-section atau Nelder-Mead) untuk meminimalkan E₀(α).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom hidrogen, memakai 3 fungsi Gaussian dengan eksponen tetap yang asal tebak hanya memberi E ≈ −0,46 a.u., namun dengan optimasi bersarang eksponennya langsung mencapai E ≈ −0,497 a.u. (galat turun dari 8% menjadi hanya 0,6%!). Latihan: mengapa optimasi eksponen terlalu banyak sekaligus rawan terjebak minimum lokal?</p>

  <h4>Batas Cakupan</h4>
  <p>Pencarian gradien analitik Pulay dirujuk ke literatur kimia kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan perhitungan akurat helium Bab 7. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996) &amp; Griffiths &amp; Schroeter (2018), Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan jumlah fungsi basis sambil mempertahankan eksponen yang salah skala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Perbandingan Sistematis: Variasional vs Pertubasi vs WKB</h2></summary>

<p><strong>Catatan:</strong> Sebelum memasuki aplikasi atomik dan molekular, bab ini menyandingkan keunggulan dan kelemahan ketiga metode hampiran klasik mekanika kuantum.</p>

  <details>
  <summary><h3>A. Jaminan batas atas vs ketiadaan arah galat pada pertubasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa energi variasional selalu dijamin berada di atas nilai eksak sedangkan pertubasi orde dua bisa meleset ke bawah maupun ke atas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode paling aman untuk menghasilkan klaim energi ikat minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat variasi: E_var ≥ E₀ selalu berlaku tanpa syarat potensial kecil.</li>

    <li>Sifat pertubasi: galat orde ke-1 juga batas atas, namun orde ke-2 bisa melewati batas eksak.</li>

    <li>Kegunaan penggabungan kedua metode untuk verifikasi silang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_var ≥ E₀; E_PT⁽¹⁾ = ⟨0|H₀+H&#x27;|0⟩ ≥ E₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa apakah parameter gangguan λ kecil (≪ 1) atau besar.</li>

    <li>Jika λ besar atau tidak ada pemisahan H₀ alami, utamakan metode variasi.</li>

    <li>Gunakan sifat batas atas variasi untuk menguji hasil estimasi pertubasi orde satu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom helium (Bab 7), pertubasi orde pertama memberi E⁽¹⁾ = −74,83 eV (galat 5,3%), yang sama persis dengan metode variasi bila Z_eff ditahan pada Z = 2! Namun variasi memungkinkan Z_eff turun menjadi 27/16 sehingga langsung memperbaiki energi ke −77,49 eV (galat hanya 1,9%). Latihan: bandingkan hasil ini terhadap nilai eksperimen −79,005 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode coupled-cluster dan DFT dibahas ringkas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 16 (pertubasi) dengan Bab 7–8 (helium dan H₂). <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi pertubasi orde kedua selalu berada di atas energi dasar eksak.</p>

  </details>

  <details>
  <summary><h3>B. Kelebihan metode variasional pada keadaan dasar vs kelemahan di eksitasi</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa metode variasional bersinar untuk keadaan dasar E₀ namun memerlukan kerja ekstra pada keadaan tereksitasi tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akurasi metode variasi vs WKB untuk bilangan kuantum n besar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Variasi optimal untuk n = 0, 1, 2 (berlaku prinsip batas atas).</li>

    <li>WKB optimal untuk n ≫ 1 (batas semiklasik Bohr-Sommerfeld).</li>

    <li>Kelebihan matriks Rayleigh-Ritz untuk menjangkau beberapa tingkat bawah serentak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi: n rendah; WKB: n ≫ 1; Pertubasi: |H&#x27;| ≪ ΔE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan bilangan kuantum n dari tingkat energi yang diincar.</li>

    <li>Untuk n rendah tanpa H₀ eksak, gunakan Rayleigh-Ritz.</li>

    <li>Untuk n sangat besar pada potensial halus, gunakan aturan kuantisasi WKB.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator anharmonik V = x⁴, energi dasar n = 0 sangat akurat dihitung oleh satu fungsi Gaussian variasi (galat 2%), sedangkan pada tingkat tinggi n = 20 pendekatan WKB langsung menghasilkan galat &lt; 0,05%! Latihan: metode mana yang terbaik untuk menghitung energi ikat ion H⁻?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh aproksimasi WKB berada pada Blueprint Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan posisi komplementer Buku 18 dan Buku 19. <strong>Sumber:</strong> Shankar (1994), Ch. 16.1–16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha membangun 50 simpul fungsi uji variasi untuk tingkat n = 30 padahal WKB menyelesaikannya dalam tiga baris.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan hasil terhadap tebakan fisik pengguna</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa keberhasilan metode variasi bergantung pada intuisi fisik membangun fungsi uji, bukan sekadar komputasi buta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah fungsi uji sudah menangkap sifat kunci potensial (simetri, simpul, ekor, dan cusp).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Empat ciri fisik utama: simetri, lokasi simpul, perilaku dekat singularitas, dan ekor jauh.</li>

    <li>Mengapa menambah parameter buta tanpa intuisi menghasilkan konvergensi lambat.</li>

    <li>Contoh perbandingan tebakan pintar vs tebakan kasar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas fungsi uji diukur dari selisih (E_var − E₀)/|E₀|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi lokasi singularitas potensial (misal r = 0 untuk inti).</li>

    <li>Tentukan perilaku asimtotik saat r → ∞.</li>

    <li>Sematkan parameter variasi di fitur yang paling berpengaruh secara fisis.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ion hidrogen negatif H⁻ (1 proton, 2 elektron), fungsi uji simetris sederhana Z_eff gagal memprediksi bahwa H⁻ terikat stabil (−0,473 vs batas H netral −0,500 a.u.)! Hanya dengan menambahkan parameter radial berbeda (in-out correlation) e^(−αr₁−βr₂) + e^(−βr₁−αr₂), H⁻ langsung terbukti terikat stabil pada −0,513 a.u. (&lt; −0,500!). Latihan: jelaskan arti fisik dari dua eksponen berbeda α dan β pada H⁻.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi korelasi elektron eksplisit r₁₂ dibahas di Bab 7D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi fisik untuk atom helium Bab 7. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ion H⁻ tidak eksis di alam semata-mata karena tebakan fungsi uji satu parameter gagal.</p>

  </details>

  <details>
  <summary><h3>D. Biaya komputasi dan skala faktorial pada banyak partikel</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan alasan fundamental mengapa perhitungan kimia kuantum eksak menjadi mustahil untuk molekul besar tanpa hampiran cerdas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pertumbuhan dimensi matriks konfigurasi penuh (FCI) terhadap jumlah elektron N dan orbital K.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Dimensi ruang keadaan tumbuh secara eksponensial C(2K, N).</li>

    <li>Kebutuhan metode mean-field seperti Hartree-Fock sebagai titik awal.</li>

    <li>Strategi pemangkasan ruang aktif (active space) pada molekul nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi determinan ≈ [K! / ((N/2)!(K−N/2)!)]² (untuk singlet spin tertutup).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung jumlah fungsi basis orbital spasial K dan pasangan elektron N/2.</li>

    <li>Taksir kombinasi banyaknya determinan Slater.</li>

    <li>Tentukan apakah metode eksak mungkin dijalankan atau perlu beralih ke Hartree-Fock/DFT.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem kecil N = 10 elektron dalam K = 20 orbital spasial, jumlah determinan singlet mencapai [C(20,5)]² = 15.504² ≈ 2,4×10⁸ konfigurasi! Matriks sebesar itu mustahil didiagonalisasi langsung secara naif di laptop. Latihan: hitung jumlah determinan untuk H₂ dalam basis minimal (N = 2, K = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Komputasi numerik penuh Hartree-Fock/CI berada pada Buku 22 Fisika Kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas teoritis variasi terhadap metode modern Bab 10. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Ch. 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan masalah banyak-elektron dengan fungsi uji produk tunggal yang melanggar prinsip Pauli.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan metrik akurasi energi kimia (chemical accuracy)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan standar emas ketelitian 1 kkal/mol (≈ 43 meV) yang menjadi target perhitungan variasi molekular modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi energi dari satuan Hartree (a.u.) ke eV, kJ/mol, dan kkal/mol secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>1 Hartree = 27,2114 eV = 627,509 kkal/mol = 2625,50 kJ/mol.</li>

    <li>Target akurasi kimia: 1 kkal/mol ≈ 1,59×10⁻³ Hartree ≈ 0,0434 eV.</li>

    <li>Alasan perlunya korelasi elektron yang kuat pada energi ikatan molekul.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 E_h = 27,2114 eV = 627,51 kkal/mol; akurasi kimia = 1,6 mE_h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Konversi selisih energi disosiasi dari satuan atom Hartree ke eV atau kkal/mol.</li>

    <li>Bandingkan selisih tersebut terhadap nilai eksperimen.</li>

    <li>Nilai apakah fungsi uji telah memenuhi standar akurasi kimia.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Energi total atom helium adalah −2,90372 E_h (−79,005 eV). Pendekatan variasi perisai tunggal menghasilkan −2,84766 E_h (−77,49 eV), sehingga selisihnya adalah 0,056 E_h ≈ 35,2 kkal/mol—belum mencapai standar akurasi kimia! Itulah sebabnya korelasi elektron sangat dibutuhkan. Latihan: konversikan energi ikat H₂ 4,75 eV ke kkal/mol.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek korelasi dinamis dan statik dirinci pada Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur keberhasilan seluruh contoh Bab 7–9. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996) &amp; CODATA.</p>

  <h4>Kesalahan umum</h4>
  <p>Merasa puas pada galat relatif 2% energi total atom tanpa menyadari nilainya meleset puluhan kkal/mol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Atom Helium: Perisai Muatan Efektif dan Korelasi Elektron</h2></summary>

<p><strong>Catatan:</strong> Atom helium (dua elektron) adalah tolok ukur klasik paling terkenal metode variasional karena suku tolakan antar elektron 1/r₁₂ menghalangi solusi analitik eksak.</p>

  <details>
  <summary><h3>A. Hamiltonian atom helium dan kegagalan separasi variabel</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan Hamiltonian dua-elektron non-relativistik beserta suku tolakan Coulomb yang mengikat koordinat r₁ dan r₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi tak terganggu (mengabaikan 1/r₁₂) sebagai titik pembanding sebelum koreksi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hamiltonian dalam satuan atom: H = −½∇₁² − ½∇₂² − 2/r₁ − 2/r₂ + 1/r₁₂.</li>

    <li>Energi tanpa tolakan elektron: E_00 = −2²/2 − 2²/2 = −4,000 a.u. (−108,85 eV).</li>

    <li>Nilai eksperimen sejati: E_eksak = −2,90372 a.u. (−79,005 eV).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H = H₁ + H₂ + 1/r₁₂; E_eksak = −79,005 eV; energi ionisasi pertama I₁ = 24,587 eV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selesaikan bagian independen untuk dua elektron tanpa suku 1/r₁₂.</li>

    <li>Hitung pertubasi orde pertama ⟨1/r₁₂⟩ = (5/8)Z = 1,25 a.u. (+34,01 eV).</li>

    <li>Bandingkan E⁽¹⁾ = −4 + 1,25 = −2,75 a.u. (−74,83 eV) terhadap nilai eksperimen.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengabaikan tolakan antar elektron membuat energi meleset hampir 30 eV (−108,85 vs −79,01 eV)! Menambahkan nilai harap ⟨1/r₁₂⟩ = +34,01 eV dengan Z = 2 memperbaiki tebakan ke −74,83 eV (galat turun menjadi 5,3%). Latihan: berapa energi ionisasi pertama yang diprediksi model E⁽¹⁾ (E_He⁺ = −54,42 eV)?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi struktur halus dan efek Lamb shift helium di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka langsung menuju parameter perisai Z_eff Bab 7B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan bahwa energi He⁺ sisa adalah −54,42 eV saat menghitung energi ionisasi pertama.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi uji produk dengan muatan inti efektif Z_eff</h3></summary>

  <p><strong>Catatan:</strong> Memakai parameter perisai Z_eff sebagai variabel variasi untuk menangkap efek bahwa setiap elektron sebagian menutupi tarikan inti terhadap elektron lainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai optimal Z* = Z − 5/16 = 27/16 = 1,6875 dan energi variasi E_min = −(Z − 5/16)² a.u.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi uji simetris ruang (singlet spin): ψ = (Z_eff³/π) e^(−Z_eff(r₁+r₂)).</li>

    <li>Komponen energi dalam satuan atom: ⟨T⟩ = Z_eff², ⟨V_ne⟩ = −2ZZ_eff, ⟨V_ee⟩ = (5/8)Z_eff.</li>

    <li>Makna fisis angka 5/16: konstanta perisai (screening) satu elektron 1s terhadap rekannya.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(Z_eff) = Z_eff² − (2Z − 5/8) Z_eff; Z* = Z − 5/16; E_min = −(Z − 5/16)² E_h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis energi total atom mirip-helium bermuatan Z sebagai fungsi kuadratik Z_eff.</li>

    <li>Hitung dE/dZ_eff = 0 untuk mendapatkan Z* = Z − 5/16.</li>

    <li>Masukkan Z* ke E(Z_eff) dan uji rasio Teorema Virial ⟨T⟩ = −E_min.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk helium (Z = 2), nilai optimalnya tepat Z* = 27/16 = 1,6875! Energi minimum yang diperoleh ialah E_min = −(27/16)² = −2,84766 E_h ≈ −77,49 eV (galat turun ke hanya 1,9% dari −79,01 eV!). Energi ionisasi pertamanya meningkat menjadi 77,49 − 54,42 = 23,07 eV (vs eksperimen 24,59 eV). Latihan: uji rumus yang sama untuk ion Li⁺ (Z = 3) dan H⁻ (Z = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan perisai Slater untuk atom berelektron lebih banyak dirujuk ke kimia fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh klasik paling terkenal penerapan Teorema Virial Bab 2E. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ⟨V_ee⟩ = (5/8)Z_eff tetap memakai Z = 2 sehingga kehilangan penurunan perisai.</p>

  </details>

  <details>
  <summary><h3>C. Keterbatasan Hartree-Fock dan energi korelasi elektron</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan energi korelasi sebagai selisih antara batas Hartree-Fock terbaik (independent-particle) dan energi non-relativistik sejati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis mengapa kedua elektron selalu berusaha saling menghindar lebih baik daripada model awan rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Batas Hartree-Fock atom helium: E_HF = −2,86168 E_h (−77,87 eV).</li>

    <li>Energi korelasi: E_corr = E_eksak − E_HF = −0,04204 E_h (−1,14 eV).</li>

    <li>Dominasi korelasi radial (in-out) dan sudut (angular) saat elektron berada dekat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_corr = E_exact − E_HF ≈ −0,0420 E_h (−1,14 eV ≈ −26,4 kkal/mol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan energi hasil optimasi Z_eff (−2,8477 E_h) terhadap batas HF (−2,8617 E_h).</li>

    <li>Hitung sisa selisih terhadap energi eksperimen sejati (−2,9037 E_h).</li>

    <li>Identifikasi bahwa tak ada fungsi produk tunggal f(r₁)f(r₂) yang mampu menembus batas HF.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Meski fungsi orbital terbaik dicari secara tak terbatas, model produk tunggal tetap mentok di −2,86168 E_h, masih meleset 26,4 kkal/mol dari kenyataan! Itu menunjukkan batas fundamental dari pengabaian korelasi sesaat r₁₂. Latihan: mengapa energi korelasi selalu bernilai negatif?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman persamaan Hartree-Fock iteratif SCF dibahas pada Bab 10A.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi fungsi uji Hylleraas yang memuat r₁₂ secara eksplisit pada Bab 7D. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Ch. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan penambahan ribuan orbital tunggal tetap mampu menembus batas Hartree-Fock tanpa korelasi.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi uji Hylleraas dengan koordinat eksplisit r₁₂</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan terobosan sejarah Egil Hylleraas (1929) yang memasukkan jarak antar elektron r₁₂ langsung ke dalam fungsi uji variasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tiga koordinat simetris (s = r₁+r₂, t = r₁−r₂, u = r₁₂) dan lompatan dramatis akurasi energi helium.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Bentuk sederhana 3-parameter: ψ ∝ e^(−αs) [1 + c·u + b·t²].</li>

    <li>Suku (1 + c·r₁₂) langsung memenuhi syarat cusp elektron-elektron Kato.</li>

    <li>Dengan hanya 3 parameter saja, energi turun ke −2,9024 E_h (galat &lt; 0,05%!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s = r₁ + r₂; t = r₁ − r₂; u = r₁₂; ψ = e^(−αs) ∑ c_{lmn} s^l t^(2m) u^n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Transformasikan elemen volume d³r₁d³r₂ menjadi 2π²(s² − t²) u ds dt du.</li>

    <li>Sematkan suku linier c·u untuk membuat elektron saling menghindar saat u → 0.</li>

    <li>Optimalkan koefisien linier (c, b) via Rayleigh-Ritz dan eksponen α.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan hanya satu suku korelasi (1 + c·r₁₂) membuat energi helium melonjak akurat dari −2,8477 E_h menjadi −2,8911 E_h (galat merosot dari 1,9% menjadi 0,44%!). Dengan 6–10 parameter Hylleraas, akurasi melampaui 0,002% dan melampaui akurasi kimia dengan mudah. Latihan: mengapa pangkat t harus selalu genap untuk keadaan dasar ¹S?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan modern ribuan suku Pekeris dirujuk ke riset fisika atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan intuisi korelasi jarak dibandingkan ekspansi basis buta. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4 &amp; Bethe &amp; Salpeter (1957).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat ganjil t yang melanggar simetri tukar ruang r₁ ↔ r₂ untuk keadaan singlet dasar.</p>

  </details>

  <details>
  <summary><h3>E. Keadaan tereksitasi orthohelium (triplet) dan parahelium (singlet)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan metode variasi dengan memperhatikan simetri tukar antisimetris total (Pauli) untuk keadaan 1s2s dan 1s2p.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa keadaan triplet 2³S (antisimetris ruang) selalu berenergi lebih rendah daripada singlet 2¹S (simetris ruang).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Singlet ruang: ψ₊ ∝ φ₁s(1)φ₂s(2) + φ₂s(1)φ₁s(2) (elektron boleh bertumpuk).</li>

    <li>Triplet ruang: ψ₋ ∝ φ₁s(1)φ₂s(2) − φ₂s(1)φ₁s(2) (elektron dipaksa saling menjauh → energi tolakan lebih rendah!).</li>

    <li>Pemisahan energi singlet-triplet sebesar ~0,80 eV akibat integral pertukaran K.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_± = E_0 + J ± K; J = integral Coulomb (&gt;0); K = integral pertukaran (&gt;0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan fungsi ruang memiliki simetri sesuai keadaan spin (simetris untuk singlet, antisimetris untuk triplet).</li>

    <li>Hitung integral langsung J dan integral pertukaran K.</li>

    <li>Bandingkan E_triplet = E₀ + J − K terhadap E_singlet = E₀ + J + K.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada helium, keadaan 1s2s triplet (2³S) memiliki energi −2,175 E_h (−59,2 eV), sedangkan 1s2s singlet (2¹S) berada di −2,146 E_h (−58,4 eV)—lebih tinggi 0,79 eV semata-mata karena elektron ber-spin sejajar terhindar satu sama lain oleh simetri antisimetri ruang! Latihan: mengapa dua elektron di orbital 1s yang sama tak bisa membentuk triplet?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan spektrum lengkap helium dirujuk ke cabang Fisika Atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan ikatan kovalen singlet vs triplet molekul H₂ Bab 8. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 5.1 &amp; Ch. 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menjaga syarat ortogonalitas keadaan singlet 2¹S terhadap 1¹S saat mengoptimalkan eksponen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Molekul Hidrogen Ion (H₂⁺) dan Molekul H₂ (Ikatan Kovalen)</h2></summary>

<p><strong>Catatan:</strong> Metode variasional Linear Combination of Atomic Orbitals (LCAO) menjelaskan dari prinsip pertama mengapa dua atom hidrogen mau berikatan membentuk molekul stabil.</p>

  <details>
  <summary><h3>A. Hampiran Born-Oppenheimer dan pemisahan gerak inti-elektron</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan dasar pemisahan fungsi gelombang elektron dari posisi inti R karena massa proton 1836 kali lebih berat dari elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kurva energi potensial efektif E_tot(R) = E_el(R) + e²/(4πε₀R) untuk menemukan jarak ikat setimbang R_e.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penurunan parameter adiabatik (m_e/M_p)^(1/4) ≈ 0,15.</li>

    <li>Energi tolak antar dua inti +1/R (dalam satuan atom).</li>

    <li>Definisi jarak setimbang R_e (minimum kurva) dan energi disosiasi D_e.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_tot(R) = E_el(R) + 1/R (satuan atom Hartree, Bohr).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bekukan jarak antar kedua proton pada nilai tetap R.</li>

    <li>Selesaikan energi elektronik E_el(R) menggunakan metode variasi.</li>

    <li>Tambahkan tolakan inti +1/R lalu ulangi untuk beberapa nilai R guna memetakan kurva potensial.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak R → ∞, kurva E_tot(R) untuk H₂⁺ mendatar ke energi satu atom hidrogen terisolasi (−0,500 a.u. = −13,61 eV). Munculnya lembah energi di bawah −0,500 a.u. pada jarak R_e ≈ 2,0 Bohr (1,06 Å) membuktikan secara kuantum terbentuknya ikatan kimia stabil! Latihan: mengapa kurva energi selalu naik tajam menuju +∞ saat R → 0?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi non-adiabatik vibronik tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja seluruh Bab 8B hingga Bab 8E. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku tolakan antar proton +1/R sehingga energi elektronik tampak makin rendah terus saat R → 0.</p>

  </details>

  <details>
  <summary><h3>B. LCAO untuk ion molekul H₂⁺: orbital ikatan (bonding) vs anti-ikatan</h3></summary>

  <p><strong>Catatan:</strong> Mengombinasikan dua orbital 1s pada inti A dan B untuk menurunkan rumus analitik energi keadaan simetris σ_g dan antisimetris σ_u.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tumpang tindih S(R), integral langsung D(R), dan integral pertukaran X(R) untuk menentukan jarak ikat dan energi ikat H₂⁺.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Orbital ikatan ψ₊ ∝ ψ_A + ψ_B (kerapatan elektron menumpuk di antara dua inti).</li>

    <li>Orbital anti-ikatan ψ₋ ∝ ψ_A − ψ_B (memiliki bidang simpul tepat di tengah antara dua inti).</li>

    <li>Persamaan energi analitik E_±(R) = E₁ + [1/R + (D ± X)/(1 ± S)].</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_±(R) = E₁ + (1/R) + (D ± X)/(1 ± S); S(R) = e^(−R/a₀)(1 + R/a₀ + R²/(3a₀²)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai integral tumpang tindih S(R), Coulomb D(R), dan pertukaran X(R) di jarak R.</li>

    <li>Evaluasi energi E₊(R) untuk orbital bonding dan E₋(R) untuk antibonding.</li>

    <li>Cari titik minimum E₊(R) guna menentukan R_e dan energi ikat D_e = E₁ − E₊(R_e).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Model LCAO sederhana (tanpa optimasi skala Z_eff) memprediksi H₂⁺ stabil dengan jarak ikat R_e ≈ 2,50 a₀ (1,32 Å) dan energi disosiasi D_e ≈ 1,76 eV (dibandingkan nilai eksperimen R_e = 2,00 a₀ dan D_e = 2,79 eV!). Dengan menambahkan parameter skala Z_eff(R), D_e melonjak akurat ke 2,35 eV. Latihan: cek nilai S(R) pada R = 2 a₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi eksak H₂⁺ memakai koordinat elipsoidal prolate dirujuk ke literatur lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan dua-elektron molekul H₂ pada Bab 8C dan 8D. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.3 &amp; Shankar (1994), Ch. 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi ikatan murni berasal dari gaya elektrostatik padahal sebagian besar berasal dari penurunan energi kinetik delokalisasi.</p>

  </details>

  <details>
  <summary><h3>C. Metode Heitler-London (Valence Bond) pada molekul H₂</h3></summary>

  <p><strong>Catatan:</strong> Memakai fungsi uji dua-elektron yang menjaga satu elektron pada tiap atom untuk memprediksi ikatan kovalen pertama dalam sejarah kimia kuantum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kurva energi keadaan singlet (ikatan) dan triplet (tolakan) beserta perilaku benar saat kedua atom dipisahkan ke R → ∞.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi ruang singlet: ψ_HL ∝ ψ_A(1)ψ_B(2) + ψ_B(1)ψ_A(2).</li>

    <li>Keunggulan utama Heitler-London: tepat terdisosiasi menjadi dua atom H netral di R → ∞!</li>

    <li>Hasil tanpa optimasi Z_eff: R_e ≈ 1,64 a₀ (0,87 Å) dan D_e ≈ 3,14 eV (eksperimen 4,75 eV).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_HL(R) = 2E₁ + 1/R + (J + K)/(1 + S²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bangun fungsi gelombang ruang simetris (singlet) dari pasangan orbital atomik A dan B.</li>

    <li>Hitung integral Coulomb J, integral pertukaran K, dan kuadrat tumpang tindih S².</li>

    <li>Cari minimum kurva E_HL(R) terhadap jarak antar inti R.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dari H₂⁺, molekul H₂ memiliki ikatan jauh lebih kuat: model Heitler-London sederhana memberi D_e = 3,14 eV (dan menjadi 3,78 eV dengan Z_eff ≈ 1,17!). Sementara keadaan triplet selalu bersifat tolak-menolak murni di seluruh jarak R. Latihan: periksa limit E_HL saat R → ∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan metode valence bond modern (VB) dibahas di kimia kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap metode Orbital Molekul (MO) Bab 8D. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996) &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan normalisasi penyebut (1 + S²) sehingga energi di jarak dekat melenceng tajam.</p>

  </details>

  <details>
  <summary><h3>D. Metode Orbital Molekul (MO) pada H₂ dan kegagalan disosiasi</h3></summary>

  <p><strong>Catatan:</strong> Memasukkan kedua elektron ber-spin berlawanan ke dalam orbital ikatan bersama σ_g dan membandingkannya terhadap Heitler-London.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara aljabar mengapa MO sederhana gagal pada jarak pisah besar R → ∞ karena mengandung bobot 50% komponen ionik H⁺ + H⁻.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi ruang MO: ψ_MO = ψ_σg(1)ψ_σg(2) ∝ [ψ_A(1)ψ_B(2) + ψ_B(1)ψ_A(2)] + [ψ_A(1)ψ_A(2) + ψ_B(1)ψ_B(2)].</li>

    <li>Komponen ionik berlebih membuat energi di R → ∞ terlalu tinggi sekitar 6 eV.</li>

    <li>Hasil MO di sekitar R_e: D_e ≈ 2,68 eV (Z_eff = 1) atau 3,49 eV (Z_eff = 1,197).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_MO = ψ_kovalen + ψ_ionik (bobot 50:50).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ekspansi hasil kali [ψ_A(1)+ψ_B(1)][ψ_A(2)+ψ_B(2)].</li>

    <li>Pisahkan suku kovalen (satu elektron per inti) dari suku ionik (kedua elektron di satu inti).</li>

    <li>Evaluasi energi pada jarak besar R → ∞ untuk melihat galat disosiasi MO terbatas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di jarak ikat setimbang R_e ≈ 1,40 a₀, metode MO dengan Z_eff optimal menghasilkan D_e = 3,49 eV, namun di R → ∞ energinya meleset ke rata-rata dua atom H dan pasangan ion H⁺H⁻ (terlalu tinggi ~0,25 E_h!). Latihan: sebutkan cara paling sederhana memperbaiki disosiasi MO.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode UHF (Unrestricted Hartree-Fock) untuk pemisahan spin dirujuk ke literatur kimia kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi Configuration Interaction (CI) Bab 8E. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Modern Quantum Chemistry, Ch. 3.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira metode MO dasar akurat di seluruh rentang jarak antar inti R.</p>

  </details>

  <details>
  <summary><h3>E. Perbaikan Configuration Interaction (CI) minimal untuk H₂</h3></summary>

  <p><strong>Catatan:</strong> Mencampur konfigurasi dasar |(σ_g)²⟩ dengan konfigurasi eksitasi ganda |(σ_u)²⟩ dalam matriks 2×2 Rayleigh-Ritz untuk memperbaiki akurasi sekaligus memulihkan disosiasi benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana matriks 2×2 CI menekan bobot suku ionik secara otomatis saat jarak R diperbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kombinasi linier: ψ_CI = c₁ |σ_g²⟩ + c₂ |σ_u²⟩.</li>

    <li>Saat R → ∞, koefisien c₂ → −c₁ sehingga suku ionik saling meniadakan sempurna!</li>

    <li>Energi disosiasi naik menuju ~4,0 eV (dan 4,75 eV dengan basis lebih besar).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_CI = c₁|σ_g²⟩ + c₂|σ_u²⟩; saat R → ∞: |c₁| = |c₂| = 1/√2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Susun matriks Hamiltonian 2×2 pada basis {|σ_g²⟩, |σ_u²⟩}.</li>

    <li>Selesaikan persamaan eigen pada berbagai nilai jarak R.</li>

    <li>Amati pergeseran bobot |c₂|² dari kecil di R_e menuju 0,50 di R → ∞.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak ikat R_e = 1,40 a₀, konfigurasi dasar |σ_g²⟩ mendominasi dengan c₁ ≈ 0,99 dan c₂ ≈ −0,11 (bobot eksitasi ganda hanya ~1,2%). Namun saat ikatan diregangkan ke R = 10 a₀, c₂ melonjak ke −0,707, tepat membatalkan komponen ionik dan memberi energi tepat −1,000 E_h (dua atom H bebas)! Latihan: mengapa konfigurasi eksitasi tunggal |σ_g σ_u⟩ tidak ikut bercampur?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan metode Multi-Configuration SCF (MCSCF) berada di ranah lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan matriks Rayleigh-Ritz Bab 5 dengan ikatan kovalen H₂. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Ch. 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konfigurasi eksitasi ganda |(σ_u)²⟩ karena mengira hanya eksitasi tunggal yang penting.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Basis Gaussian, Integral Dua-Pusat, dan Pendekatan STO-nG</h2></summary>

<p><strong>Catatan:</strong> Alasan utama hampir seluruh perangkat lunak kimia kuantum modern memakai fungsi Gaussian bukanlah bentuk fisiknya melainkan kemudahan menghitung integral empat-pusat lewat teorema produk Gaussian.</p>

  <details>
  <summary><h3>A. Teorema Produk Gaussian (Gaussian Product Theorem)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa perkalian dua fungsi Gaussian berpusat di titik R_A dan R_B menghasilkan tepat satu fungsi Gaussian baru di titik tengah berbobot P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pusat gabungan P dan faktor pelemahan eksponensial K_AB dari dua Gaussian berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pusat baru: P = (α R_A + β R_B) / (α + β).</li>

    <li>Faktor eksponensial luar: exp[−(αβ/(α+β)) |R_A − R_B|²].</li>

    <li>Reduksi drastis integral tolak elektron empat-pusat menjadi dua-pusat!</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e^(−α|r−R_A|²) · e^(−β|r−R_B|²) = K_AB · e^(−(α+β)|r−P|²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan pusat R_A, R_B dan eksponen α, β kedua Gaussian.</li>

    <li>Hitung pusat gabungan berbobot P dan jarak kuadrat |R_A − R_B|².</li>

    <li>Kalikan dengan konstanta pre-eksponensial K_AB.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua Gaussian sama besar (α = β = 1,0 a₀⁻²) di pusat x_A = −1 a₀ dan x_B = +1 a₀ (jarak 2 a₀) berkalikan menjadi tepat satu Gaussian di pusat P = 0 dengan eksponen 2,0 dan faktor pelemahan K_AB = exp(−(1/2)×4) = e⁻² ≈ 0,135! Latihan: hitung posisi P bila α = 3 dan β = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan analitik integral error-function F_0(x) untuk 1/r₁₂ dirujuk ke Szabo &amp; Ostlund.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan dominasi Gaussian atas Slater pada perhitungan molekul poliatomik. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Appendix A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira eksponen hasil perkalian dua Gaussian adalah rata-rata ½(α+β) alih-alih penjumlahan (α+β).</p>

  </details>

  <details>
  <summary><h3>B. Pendekatan STO-3G (kontraksi Gaussian meniru Slater)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana kombinasi linier tetap dari 3 fungsi Gaussian primitif mampu meniru bentuk lancip dan ekor eksponensial satu orbital Slater.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akurasi energi atom hidrogen dan molekul H₂ antara STO-1G, STO-2G, dan STO-3G.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Orbital terkontraksi (CGF): φ = ∑_{k=1}^n d_k g_k(α_k, r).</li>

    <li>Koefisien d_k dan eksponen α_k dioptimasi satu kali lalu dibekukan.</li>

    <li>Pengurangan beban integral karena banyak primitif berbagi satu variabel variasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>STO-3G untuk 1s (ζ = 1): α = {3,425; 0,624; 0,169}, d = {0,154; 0,535; 0,445}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi jumlah kuadrat deviasi ∫|φ_STO − φ_CGF|² d³r.</li>

    <li>Gunakan satu fungsi terkontraksi sebagai satu elemen dalam matriks Rayleigh-Ritz.</li>

    <li>Hitung energi ikat dan bandingkan terhadap orbital Slater murni.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Memakai satu Gaussian (STO-1G) memberi energi atom hidrogen −0,4244 E_h (galat 15%). Dengan menaikkan kontraksi menjadi STO-3G, energi langsung melonjak ke −0,4949 E_h (galat merosot hanya menjadi 1,0%!). Latihan: mengapa STO-3G tetap disebut basis minimal?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan basis split-valence (6-31G) dan polarisasi (cc-pVTZ) dirujuk ke buku kimia komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan Bab 4B dengan algoritma matriks Bab 5. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Ch. 3.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka 3 fungsi primitif dalam STO-3G menambah ukuran matriks Rayleigh-Ritz menjadi 3×3.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi geometri dan gaya Hellmann-Feynman</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa turunan energi variasi terhadap koordinat inti R dapat dihitung langsung sebagai nilai harap −⟨ψ|∂H/∂R|ψ⟩ bila fungsi gelombang eksak atau teroptimasi penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi kesetimbangan molekul tanpa perlu menghitung beda hingga energi di banyak titik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Teorema Hellmann-Feynman: ∂E/∂R = ⟨ψ|∂H/∂R|ψ⟩.</li>

    <li>Koreksi gaya Pulay yang muncul ketika fungsi basis bergerak ikut menempel pada inti.</li>

    <li>Syarat gaya bersih nol F_A = 0 di titik minimum R_e.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_A = −∂E/∂R_A = −⟨ψ|∂H/∂R_A|ψ⟩ + koreksi Pulay.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi elektronik E(R) di suatu konfigurasi inti.</li>

    <li>Evaluasi turunan analitik operator potensial inti-elektron terhadap R.</li>

    <li>Sertakan koreksi Pulay apabila basis berpusat atom.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom hidrogen di dekat muatan titik Q berjarak R, gaya Hellmann-Feynman menunjukkan bahwa muatan Q tepat menarik inti proton ditambah muatan rata-rata awan elektron—selaras persis dengan hukum elektrostatik klasik! Latihan: kapan koreksi gaya Pulay bernilai tepat nol?</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan kedua (Hessian) untuk frekuensi vibrasi molekul berada pada literatur kimia komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan kurva Bab 8A dengan efisiensi optimasi geometri. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 7 &amp; Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koreksi gaya Pulay saat mengoptimasi geometri memakai basis Gaussian kecil berpusat atom.</p>

  </details>

  <details>
  <summary><h3>D. Masalah kesalahan superposisi basis (BSSE) dan koreksi counterpoise</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan artefak variasi yang membuat energi ikat kompleks dua molekul tampak terlalu kuat karena molekul A ikut &#x27;meminjam&#x27; fungsi basis milik molekul B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode counterpoise Boys-Bernardi memakai orbital hantu (ghost orbitals).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Muncul akibat ketidaklengkapan basis lokal di sekitar tiap fragmen.</li>

    <li>Semakin buruk pada basis kecil (STO-3G) dan mengecil pada basis besar (cc-pVQZ).</li>

    <li>Rumus koreksi: ΔE_CP = E_AB(AB) − E_A(AB) − E_B(AB).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BSSE = [E_A(A) − E_A(AB)] + [E_B(B) − E_B(AB)] &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi kompleks penuh E_AB memakai basis gabungan A+B.</li>

    <li>Hitung energi fragmen A sendirian namun tetap menyertakan fungsi basis B (tanpa inti/elektron B).</li>

    <li>Kurangi energi gabungan dengan kedua energi counterpoise tersebut.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perhitungan interaksi lemah dua atom helium (ikatan van der Waals ~0,02 kkal/mol), BSSE dengan basis sedang bisa mencapai 0,10 kkal/mol—lima kali lebih besar dari ikatannya sendiri! Koreksi counterpoise mutlak wajib dipakai. Latihan: mengapa energi E_A(AB) selalu ≤ E_A(A)?</p>

  <h4>Batas Cakupan</h4>
  <p>Metode basis set extrapolation (CBS limit) dicatat sebagai rujukan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin evaluasi energi ikatan berbasis variasi. <strong>Sumber:</strong> Boys &amp; Bernardi (1970) &amp; Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan energi ikat kompleks van der Waals dari basis kecil tanpa koreksi counterpoise.</p>

  </details>

  <details>
  <summary><h3>E. Panduan singkat memilih ukuran basis sesuai sumber daya</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan praktis memilih tingkat basis Gaussian untuk eksperimen pengajaran maupun perhitungan awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai keseimbangan antara jumlah fungsi basis, ketepatan energi ikat, dan waktu diagonalisasi matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Minimal (STO-3G): kualitatif dan sangat cepat.</li>

    <li>Split-valence + polarisasi (6-31G*, cc-pVDZ): standar awal molekul kecil.</li>

    <li>Diffuse functions (aug-): wajib untuk anion seperti H⁻ dan ikatan lemah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi polarisasi menambahkan momentum sudut lebih tinggi (mis. p di H, d di C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan apakah sistem netral, anion, atau terikat lemah.</li>

    <li>Tambahkan fungsi polarisasi bila sudut ikatan dan momen dipol penting.</li>

    <li>Lakukan uji konvergensi terhadap satu tingkat basis yang lebih besar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung struktur molekul air H₂O, menambah fungsi polarisasi d pada oksigen dan p pada hidrogen memperbaiki sudut ikat dari 112° (terlalu lebar) menjadi ~105°—sangat dekat dengan nilai eksperimen 104,5°! Latihan: mengapa fungsi diffuse wajib untuk ion negatif H⁻?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan basis gelombang bidang (plane-wave) untuk kristal periodik dirujuk ke Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian basis kimia kuantum sebelum studi kasus implementasi. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996) &amp; Jensen (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai basis tanpa fungsi diffuse saat mencoba menghitung afinitas elektron anion.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengembangan Lanjut: Medan Konsisten-Mandiri (HF) &amp; Prinsip DFT</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan bagaimana prinsip variasi Rayleigh-Ritz menjadi fondasi bagi dua algoritma komputasi kuantum paling sukses di dunia sains modern: Hartree-Fock dan Density Functional Theory.</p>

  <details>
  <summary><h3>A. Prinsip variasi pada persamaan Hartree-Fock (SCF)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan Fock efektif satu-elektron dengan meminimalkan energi determinan Slater tunggal terhadap variasi orbital.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan siklus iteratif medan konsisten-mandiri (self-consistent field) dari tebakan awal hingga konvergen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Operator Fock: F = h + ∑ (2J_j − K_j).</li>

    <li>Pertukaran non-lokal K_j muncul murni dari sifat antisimetri determinan Slater.</li>

    <li>Konvergensi energi dihentikan saat |ΔE| &lt; 10⁻⁶ E_h.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(1) ψ_i(1) = ε_i ψ_i(1); E_HF = ∑ ε_i − ½∑(2J_ij − K_ij).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Susun matriks Fock memakai tebakan awal matriks densitas P.</li>

    <li>Selesaikan persamaan Roothaan-Hall FC = SCε.</li>

    <li>Bentuk matriks densitas baru dari koefisien C dan ulangi hingga selisih energi konvergen.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa energi total Hartree-Fock bukanlah sekadar jumlah nilai eigen orbital ∑ε_i, sebab penjumlahan itu menghitung dua kali energi tolakan antar elektron! Pengurangan ½∑(2J−K) memperbaiki hitungan ganda tersebut. Latihan: mengapa energi ionisasi menurut teorema Koopmans didekati oleh −ε_HOMO?</p>

  <h4>Batas Cakupan</h4>
  <p>Detail kode implementasi penuh SCF berada pada Buku 22 Fisika Kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perluasan langsung metode variasi atom helium Bab 7 ke semua unsur tabel periodik. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Ch. 3.1–3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai eigen orbital ∑ε_i langsung sebagai energi total molekul.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Roothaan-Hall dalam basis non-ortogonal</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan metode variasi linier Rayleigh-Ritz (Bab 5) dengan teori Hartree-Fock ke dalam bentuk matriks aljabar FC = SCε.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ketergantungan non-linier matriks Fock F(P) terhadap vektor eigen C yang sedang dicari.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Matriks densitas P_μν = 2 ∑_{a=1}^{N/2} C_μa C_νa*.</li>

    <li>Penyimpanan tensor integral dua-elektron (μν|λσ) berskala O(K⁴).</li>

    <li>Penggunaan teknik DIIS untuk mempercepat konvergensi iterasi SCF.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_μν = H_μν^core + ∑_{λσ} P_λσ [(μν|λσ) − ½(μλ|νσ)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung satu kali matriks H^core, S, dan tensor integral (μν|λσ).</li>

    <li>Di tiap iterasi, perbarui F dari P dan diagonalisasi FC = SCε.</li>

    <li>Periksa konvergensi norma selisih matriks densitas ΔP.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk K = 50 fungsi basis, jumlah integral dua-elektron unik kira-kira K⁴/8 ≈ 780.000 angka (sangat ringan bagi komputer modern, ~6 MB!). Namun pada K = 500, angkanya melonjak 10.000× lipat menjadi 60 GB sehingga wajib memakai algoritma direct-SCF. Latihan: mengapa F harus dihitung ulang tiap iterasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi integral cepat pada GPU di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5A dan Bab 9A dengan alur kerja komputasi modern. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996), Ch. 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan Roothaan-Hall dapat diselesaikan hanya dalam satu langkah diagonalisasi matriks.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Hohenberg-Kohn dan prinsip variasi kerapatan elektron (DFT)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan lompatan konseptual revolusioner yang mengganti fungsi gelombang 3N-dimensi menjadi sekadar kerapatan elektron 3-dimensi ρ(r).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan kedua teorema Hohenberg-Kohn yang mengjamin adanya fungsional energi universal E[ρ] yang minimum di ρ₀(r).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Teorema 1: potensial eksternal V_ext(r) ditentukan secara unik oleh kerapatan dasar ρ₀(r).</li>

    <li>Teorema 2: E[ρ̃] ≥ E₀ untuk setiap kerapatan uji ρ̃(r) yang memenuhi ∫ρ̃ d³r = N.</li>

    <li>Pengurangan dimensi luar biasa dari 3N variabel menjadi tepat 3 variabel (x, y, z).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[ρ] = F_HK[ρ] + ∫ V_ext(r) ρ(r) d³r ≥ E₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan kerapatan uji memenuhi syarat positif ρ(r) ≥ 0 dan ∫ρ(r)d³r = N.</li>

    <li>Evaluasi fungsional energi termasuk energi tukar-korelasi E_xc[ρ].</li>

    <li>Minimalkan energi terhadap variasi ρ(r) memakai persamaan Kohn-Sham.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk molekul sedang seperti kafein (N = 102 elektron), fungsi gelombang penuh hidup dalam ruang berdimensi 3×102 = 306! Sebaliknya DFT hanya memetakan fungsi kerapatan elektron ρ(x,y,z) dalam ruang 3 dimensi biasa sehingga dapat dihitung dalam hitungan detik. Latihan: mengapa fungsional eksak E_xc[ρ] tetap tidak diketahui secara tertutup?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam pilihan fungsional LDA/GGA/hybrid (B3LYP) berada pada literatur DFT.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kelanjutan modern langsung dari teorema variasi Bab 1. <strong>Sumber:</strong> Hohenberg &amp; Kohn (1964) / Griffiths &amp; Schroeter (2018), Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka teorema variasi menjamin energi DFT selalu di atas E₀ saat memakai fungsional hampiran E_xc.</p>

  </details>

  <details>
  <summary><h3>D. Metode Quantum Monte Carlo (VMC) untuk fungsi uji kompleks</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara menghitung kuosien Rayleigh-Ritz pada dimensi tinggi 3N memakai pencuplikan stokastik Metropolis alih-alih kuadratur grid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep energi lokal E_L(R) = [Hψ(R)]/ψ(R) dan sifat nol-varians saat ψ mendekati eigenstate eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pencuplikan acak distribusi peluang P(R) = |ψ(R)|² / ∫|ψ|²dR.</li>

    <li>Rata-rata energi: ⟨H⟩ ≈ (1/M) ∑ E_L(R_k).</li>

    <li>Keuntungan: bebas batasan integral analitik sehingga dapat memakai faktor Jastrow r₁₂ sebarang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_L(R) = Hψ(R) / ψ(R); σ²(E_L) → 0 saat ψ → ψ_eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Definisikan konfigurasi koordinat seluruh elektron R = (r₁, ..., r_N).</li>

    <li>Hasilkan sampel R_k mengikuti |ψ(R)|² memakai algoritma Metropolis-Hastings.</li>

    <li>Rata-ratakan nilai energi lokal E_L(R_k) beserta simpangan baku statistiknya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fungsi uji tepat sama dengan keadaan dasar eksak, maka Hψ = E₀ψ sehingga energi lokal E_L(R) bernilai konstan E₀ di setiap titik R dan varians statistiknya tepat NOL! Minimasi varians VMC bahkan sering lebih stabil daripada minimasi energi saja. Latihan: bagaimana galat statistik VMC turun terhadap jumlah sampel M?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma Diffusion Monte Carlo (DMC) dirujuk ke literatur komputasi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan cara mengatasi batas integral analitik Bab 7D pada atom berat. <strong>Sumber:</strong> Foulkes et al. (2001), Rev. Mod. Phys. 73, 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan uji autokorelasi sampel Metropolis sehingga meremehkan ketidakpastian statistik energi.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan menuju Buku 22 (Komputasi Numerik Penuh)</h3></summary>

  <p><strong>Catatan:</strong> Menutup bab pengantar komputasi dengan menegaskan batas tegas antara konsep analitik Buku 18 dan implementasi perangkat lunak penuh di Buku 22.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca pada sumber referensi komputasi untuk eksperimen pemrograman berskala besar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Buku 18 fokus pada bukti, prinsip fisik, analitik 1D/3D, He, dan H₂.</li>

    <li>Buku 22 fokus pada diskritisasi grid, metode beda hingga, Crank-Nicolson, dan kode SCF penuh.</li>

    <li>Keterkaitan erat dengan pustaka numerik Python/SciPy.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan tegas cakupan sesuai katalog seri Stepping-Stone.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pahami seluruh derivasi analitik Bab 1–9 sebelum beralih ke kode grid penuh.</li>

    <li>Gunakan skrip verifikasi pendek Python untuk memeriksa hasil contoh analitik.</li>

    <li>Lanjutkan ke Buku 22 bila ingin membangun solver DFT/HF mandiri.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam kurikulum Fisika Kuantum, pemahaman mengapa H⁻ tak terikat di model Z_eff atau mengapa MO gagal terdisosiasi jauh lebih berharga sebelum menekan tombol &#x27;Run&#x27; pada perangkat lunak kimia kuantum komersial. Latihan: sebutkan dua topik komputasi yang secara sengaja disimpan untuk Buku 22.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga disiplin batas cakupan sesuai pernyataan awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 dengan Buku 22. <strong>Sumber:</strong> Katalog seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan kode black-box SCF tanpa memahami batas teori di baliknya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Dua Studi Kasus Perhitungan Variasional Lengkap</h2></summary>

<p><strong>Catatan:</strong> Mendemonstrasikan alur perhitungan tuntas dua sistem klasik mulai dari penulisan fungsi uji hingga perbandingan angka eksak dan uji Teorema Virial.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Perhitungan lengkap ion litium Li⁺ (Z = 3) dan H⁻ (Z = 1)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus variasi perisai Z_eff untuk memprediksi stabilitas deret isoelektronik dua elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi total, konstanta perisai, dan energi ionisasi pertama serta memeriksa batas kestabilan anion.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rumus umum: E_min(Z) = −(Z − 5/16)² E_h.</li>

    <li>Deret Z = 1 (H⁻), Z = 2 (He), Z = 3 (Li⁺), Z = 4 (Be²⁺).</li>

    <li>Evaluasi rasio galat relatif yang makin kecil saat Z membesar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_min = −(Z − 0,3125)² × 27,2114 eV; E_satu_elektron = −13,6057 Z² eV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Substitusikan Z = 1, 2, 3, 4 ke rumus E_min(Z).</li>

    <li>Bandingkan E_min terhadap energi satu elektron terionisasi −0,5 Z² E_h.</li>

    <li>Evaluasi galat relatif terhadap nilai eksperimen.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Li⁺ (Z = 3), diperoleh Z* = 2,6875 dan E_min = −7,2227 E_h (−196,5 eV) vs eksak −7,2799 E_h (−198,1 eV) — galat menyusut tajam menjadi hanya 0,79%! Sebaliknya untuk H⁻ (Z = 1), Z* = 0,6875 memberi E_min = −0,4727 E_h yang lebih tinggi dari atom H netral (−0,5000 E_h), gagal memprediksi stabilitas H⁻! Latihan: hitung galat relatif untuk ion Be²⁺ (Z = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ion negatif stabil dengan korelasi in-out merujuk ke Bab 6C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2E, Bab 6A, dan Bab 7B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan energi korelasi tetap pada Z rendah tanpa menyadari perannya mendominasi pada H⁻.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Matriks Rayleigh-Ritz 2×2 untuk sumur potensial miring</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan partikel dalam kotak [0, a] yang lantainya miring V(x) = V₀(x/a) menggunakan dua fungsi basis sinus eksak kotak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks Hamiltonian 2×2, menghitung elemen off-diagonal secara analitik, lalu menyelesaikan persamaan eigennya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Basis ortonormal: φ₁ = √(2/a) sin(πx/a) dan φ₂ = √(2/a) sin(2πx/a).</li>

    <li>Elemen diagonal: H₁₁ = E₁⁰ + V₀/2, H₂₂ = 4E₁⁰ + V₀/2.</li>

    <li>Elemen kopel: H₁₂ = −(16/9π²) V₀ ≈ −0,1801 V₀.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H = [[E₁⁰ + V₀/2, −0,1801 V₀], [−0,1801 V₀, 4E₁⁰ + V₀/2]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan rasio kekuatan kemiringan V₀/E₁⁰ = 2,0.</li>

    <li>Evaluasi elemen diagonal dan off-diagonal matriks H 2×2.</li>

    <li>Hitung nilai eigen E_± = ½(H₁₁+H₂₂) ± ½√[(H₁₁−H₂₂)² + 4H₁₂²].</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satuan E₁⁰ = 1 dengan kemiringan V₀ = 2, diperoleh H₁₁ = 2,000, H₂₂ = 5,000, dan H₁₂ = −0,3602. Diagonalisasi menghasilkan E₀ = 1,957 E₁⁰ dan E₁ = 5,043 E₁⁰. Bandingkan dengan nilai rata-rata diagonal 2,000: kopling ke keadaan kedua tepat menurunkan energi dasar sebesar 0,043 E₁⁰! Latihan: berapa E₀ jika V₀ dinaikkan menjadi 5 E₁⁰?</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi 10×10 diselesaikan cepat lewat `numpy.linalg.eigh`.</p>

  <h4>Keterkaitan</h4>
  <p>Mendemonstrasikan secara konkret Bab 5A dan Bab 5B. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan normalisasi √(2/a) atau tanda negatif elemen off-diagonal.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi numerik kedua studi kasus dengan Python</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan skrip verifikasi singkat untuk menguji hasil diagonalisasi matriks Rayleigh-Ritz dan perbandingan terhadap solusi grid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kesalahan aljabar maupun salah hitung akar kuadrat pada perhitungan manual.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemakaian `scipy.linalg.eigh(H, S)` untuk masalah nilai eigen tergeneralisasi.</li>

    <li>Pengecekan konvergensi saat ukuran basis ditingkatkan dari N = 2 ke N = 5.</li>

    <li>Validasi otomatis bahwa setiap akar memenuhi E_k^(N+1) ≤ E_k^(N).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi uji analitik vs numerik &lt; 10⁻⁶.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan matriks H dan S ke skrip Python.</li>

    <li>Bandingkan nilai eigen keluaran dengan hasil hitungan tangan Studi Kasus 2.</li>

    <li>Cetak bobot koefisien |c₁|² dan |c₂|² untuk menafsirkan bentuk fungsi gelombang campuran.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Studi Kasus 2 (V₀ = 2 E₁⁰), `eigh` memberikan E₀ = 1,9573 E₁⁰ dengan vektor eigen c = [0,993; 0,118], menunjukkan partikel sedikit bergeser ke sisi kiri sumur yang berenergi lebih rendah. Latihan: tambahkan basis φ₃ = √(2/a) sin(3πx/a) dan cek penurunan E₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Kode produksi berskala besar disimpan untuk Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi Bab 11A dan Bab 11B. <strong>Sumber:</strong> Dokumentasi SciPy &amp; Griffiths &amp; Schroeter (2018), Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `numpy.linalg.eig` umum yang rentan mengembalikan angka kompleks kecil alih-alih `eigh` untuk matriks simetris.</p>

  </details>

  <details>
  <summary><h3>D. Strategi pemilihan basis pada soal ujian variasi</h3></summary>

  <p><strong>Catatan:</strong> Merangkum alur pikir cepat memilih fungsi uji terbaik saat menghadapi soal analitik batas waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan dalam 30 detik apakah soal cocok diselesaikan dengan Gaussian, eksponensial, polinomial, atau matriks 2×2.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Cek simetri potensial (genap, ganjil, bola, atau silinder).</li>

    <li>Cek keberadaan dinding keras (ψ = 0) dan titik singularitas (1/r).</li>

    <li>Hitung ⟨T⟩ memakai integral bentuk positif ∫|ψ&#x27;|²dx.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar cek cepat: Syarat batas → Normalisasi → ⟨T⟩ → ⟨V⟩ → dE/dα = 0 → Virial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gambar sketsa kasar potensial V(x) untuk membayangkan letak puncak dan ekor ψ.</li>

    <li>Pastikan fungsi uji memenuhi seluruh syarat batas dan dapat dinormalisasi.</li>

    <li>Selalu lakukan pemeriksaan turunan kedua positif d²E/dα² &gt; 0 di titik optimal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menghadapi potensial |x| (linier simetris di seluruh garis bilangan), Gaussian langsung memberikan galat hanya ~1,2% dengan perhitungan dua baris, jauh lebih efisien dibanding fungsi sepotong-sepotong. Latihan: pilih fungsi uji terbaik untuk V(x) = −V₀ e^(−x²/a²).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman pedagogis latihan soal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong kesiapan pembaca sebelum rangkuman akhir. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih fungsi uji kompleks 4 parameter untuk soal ujian yang sebenarnya cukup diselesaikan satu parameter.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pemenuhan satuan atom (Hartree)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan tabel konversi cepat antara satuan SI dan satuan atom (ℏ = m_e = e = 4πε₀ = 1) yang mendominasi literatur variasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah tempat faktor 2 antara satuan Hartree dan satuan Rydberg.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>1 Hartree = 2 Rydberg = 27,2114 eV.</li>

    <li>1 Bohr (a₀) = 0,529177 Å = 5,29177×10⁻¹¹ m.</li>

    <li>Energi dasar hidrogen = −0,5 E_h = −1,0 Ry = −13,6057 eV.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi cepat: E(eV) = 27,2114 × E(Hartree).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan di awal apakah seluruh persamaan memakai Hartree atau Rydberg.</li>

    <li>Pastikan faktor ½ di depan energi kinetik (Hartree: −½∇²; Rydberg: −∇²).</li>

    <li>Konversikan hasil akhir kembali ke eV atau Joule sesuai pertanyaan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Energi dasar helium dalam satuan atom Hartree adalah −2,9037 E_h. Bila dikalikan 27,2114 eV, diperoleh −79,01 eV; bila keliru dikalikan 13,6 eV (Rydberg!), hasilnya langsung meleset separuh menjadi −39,5 eV! Latihan: konversikan energi disosiasi H₂ 4,75 eV ke satuan Hartree.</p>

  <h4>Batas Cakupan</h4>
  <p>Satuan energi kimia kkal/mol dirujuk ke Bab 6E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi satuan di Bab 7–11. <strong>Sumber:</strong> CODATA &amp; BIPM SI Brochure (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur persamaan energi kinetik −½∇² (Hartree) dengan energi hidrogen −1 (Rydberg).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sistem Terkurung Nanometer: Titik Kuantum dan Sumur Ganda</h2></summary>

<p><strong>Catatan:</strong> Penerapan metode variasional untuk memprediksi pergeseran energi akibat kurungan ruang pada semikonduktor dan sumur ganda simetris.</p>

  <details>
  <summary><h3>A. Eksiton dalam titik kuantum bola (quantum dot)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung energi ikat eksiton terkurung menggunakan fungsi uji radial r-eksponensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai persaingan antara energi kurungan kinetik ∝ 1/R² dan tarikan Coulomb ∝ −1/R.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rezim kurungan kuat ketika jari-jari R jauh lebih kecil dari jari-jari Bohr eksiton a_B*.</li>

    <li>Rumus Brus: E_gap(R) ≈ E_g + ℏ²π²/(2μR²) − 1,8e²/(4πε₀ε_r R).</li>

    <li>Pergeseran biru (blueshift) warna fluoresensi saat ukuran titik kuantum diperkecil.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_Brus(R) = E_g + ℏ²π²/(2μR²) − 1,786 e²/(4πε₀ε_r R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan massa tereduksi μ dan permitivitas relatif ε_r semikonduktor.</li>

    <li>Masukkan jari-jari titik kuantum R ke suku kinetik 1/R² dan suku Coulomb −1/R.</li>

    <li>Hitung energi foton emisi dan ubah ke panjang gelombang λ = 1239,84/E.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada titik kuantum CdSe (E_g = 1,74 eV, μ ≈ 0,10 m₀, ε_r ≈ 9,5) berjari-jari R = 2,0 nm, suku kurungan mencapai ~0,94 eV sedangkan tarikan Coulomb −0,13 eV, sehingga energi celah naik menjadi ~2,55 eV (λ ≈ 486 nm, biru!). Latihan: hitung E_gap bila R = 4,0 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek sintesis koloid kimia titik kuantum berada pada cabang Nanosains.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi sistem 3D Bab 4 dengan kurungan material modern. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8 &amp; Brus (1984).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku tarikan Coulomb −1,8/R saat menghitung warna emisi titik kuantum berukuran sedang.</p>

  </details>

  <details>
  <summary><h3>B. Keadaan dasar elektron pada kawat kuantum (2D)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan fungsi uji Gaussian 2D terfaktorisasi e^(−βρ²) pada kurungan silinder parabolik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi ikat keadaan dasar 2D dan ketergantungannya pada lebar kawat kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Bentuk energi kinetik radial 2D: ⟨T⟩ = ℏ²β/m.</li>

    <li>Tarikan Coulomb efektif yang makin kuat akibat terbatasnya ruang gerak.</li>

    <li>Penerapan pada devais transistor FET modern.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨T⟩_2D = ℏ²β/m; ⟨ρ²⟩ = 1/(2β).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi ψ(ρ) = √(2β/π) e^(−βρ²) pada bidang x-y.</li>

    <li>Hitung nilai harap energi kinetik dan potensial kurung.</li>

    <li>Minimalkan terhadap β dan cek Teorema Virial 2D.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron di kawat kuantum parabolik 2D (ℏω = 20 meV), energi dasar melintangnya tepat ℏω = 20 meV (dua derajat kebebasan, bukan ½ℏω!). Latihan: berapa jari-jari karakteristik ρ_rms saat m* = 0,067 m₀?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek magnetik subband Landau berada di fisika benda padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan faktor dimensi antara 1D, 2D, dan 3D. <strong>Sumber:</strong> Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai harap 3D ⟨T⟩ = 3ℏ²β/(2m) pada perhitungan kawat kuantum 2D.</p>

  </details>

  <details>
  <summary><h3>C. Atom hidrogen 2D dan pergeseran energi ikat 4× lipat</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan lewat fungsi uji e^(−αr) bahwa mengurung atom hidrogen pada bidang 2D menaikkan energi ikatnya menjadi empat kali lipat (4 Ry).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi variasi eksak keadaan 1s atom hidrogen dua dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hamiltonian 2D dengan potensial Coulomb −e²/(4πε₀ρ).</li>

    <li>Nilai harap: ⟨T⟩ = ℏ²α²/(2m) dan ⟨V⟩ = −(2αe²)/(4πε₀).</li>

    <li>Energi eksak: E₀ = −4 × 13,6 eV = −54,4 eV.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(α) = ℏ²α²/(2m) − 2e²α/(4πε₀); α* = 2/a₀; E_min = −4 Ry.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi ψ(ρ) = √(2/π)·α e^(−αr) menggunakan elemen luas 2πρdρ.</li>

    <li>Hitung nilai harap energi kinetik dan potensial.</li>

    <li>Minimalkan terhadap α dan bandingkan terhadap kasus 3D.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Faktor energi ikat 4× lebih besar di 2D (contoh eksiton pada lembaran monolayer MoS₂/WSe₂!) membuat eksiton stabil bahkan pada suhu ruang (E_b ~ 300–500 meV dibanding ~4 meV di GaAs curah!). Latihan: berapa nilai jari-jari rata-rata ⟨ρ⟩ pada atom hidrogen 2D?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek perisai dielektrik Keldysh pada material 2D dirujuk ke riset benda padat.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi potensial Coulomb Bab 4B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan elemen volume 4πr²dr saat mengerjakan masalah atom hidrogen 2D.</p>

  </details>

  <details>
  <summary><h3>D. Sumur kuantum ganda simetris dan resonansi terowongan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung perpisahan tingkat energi simetris-antisimetris ΔE pada sepasang sumur kuantum semikonduktor yang dipisahkan penghalang tipis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan matriks Rayleigh-Ritz 2×2 untuk menentukan laju osilasi elektron antar sumur kiri dan kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Periode osilasi terowongan: T_osc = 2πℏ/ΔE.</li>

    <li>Pengaruh ketebalan penghalang b terhadap penurunan eksponensial ΔE.</li>

    <li>Dasar laser kaskade kuantum (QCL).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE = E_anti − E_sim; frekuensi Rabi terowongan f_osc = ΔE / h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil fungsi gelombang masing-masing sumur terisolasi ψ_L dan ψ_R.</li>

    <li>Bentuk matriks 2×2 H dan S lalu selesaikan akar E_±.</li>

    <li>Hitung waktu pindah elektron dari kiri ke kanan t_transfer = h/(2ΔE).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika celah pemisahan energi dua sumur GaAs adalah ΔE = 2,0 meV, maka elektron berpindah bolak-balik pada frekuensi f = 2×10⁻³ / (4,136×10⁻¹⁵) ≈ 0,484 THz (waktu pindah ~1,03 ps!). Latihan: bagaimana t_transfer berubah bila penghalang dipertebal sehingga ΔE turun 10×?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan WKB untuk penghalang melengkung dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3D dengan rekayasa devais semikonduktor. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu pindah penuh adalah h/ΔE (satu siklus penuh) alih-alih h/(2ΔE) (setengah siklus).</p>

  </details>

  <details>
  <summary><h3>E. Potensial anharmonik tak simetris (V = ½mω²x² + gx³)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan osilator dengan kemiringan kubik menggunakan fungsi uji Gaussian tergeser pusat ψ(x) = N e^(−β(x−x₀)²).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai dua parameter variasi sekaligus (lebar β dan pergeseran pusat x₀) untuk menangkap sifat tak simetris potensial.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pentingnya parameter pergeseran x₀ agar fungsi uji mampu miring ke sisi potensial lebih landai.</li>

    <li>Nilai harap: ⟨x⟩ = x₀, ⟨x²⟩ = x₀² + 1/(4β), ⟨x³⟩ = x₀³ + 3x₀/(4β).</li>

    <li>Penerapan pada ekspansi termal kisi kristal.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(β, x₀) = ℏ²β/(2m) + ½mω²(x₀² + 1/(4β)) + g(x₀³ + 3x₀/(4β)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai harap H dengan memindahkan titik asal u = x − x₀.</li>

    <li>Turunkan secara serentak terhadap x₀ dan β.</li>

    <li>Verifikasi bahwa untuk g kecil, pergeseran rata-rata x₀ ≈ −3gℏ/(4m²ω³).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk g &gt; 0, sisi kiri (x &lt; 0) bernilai lebih rendah sehingga titik pusat gelombang bergeser ke kiri (x₀ &lt; 0). Pada g = 0,1 (satuan m = ω = ℏ = 1), diperoleh x₀ ≈ −0,075. Latihan: mengapa Gaussian tak tergeser (x₀ = 0) memberi koreksi energi orde pertama nol pada potensial gx³?</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ketidakstabilan terowongan saat |x| → ∞ dirujuk ke Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai tambah optimasi dua parameter non-linier. <strong>Sumber:</strong> Shankar (1994), Ch. 16.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menahan pusat Gaussian tetap di x₀ = 0 saat menguji potensial ganjil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kondensat Bose-Einstein dan Persamaan Gross-Pitaevskii</h2></summary>

<p><strong>Catatan:</strong> Penerapan langsung prinsip variasi energi pada gas atom ultradingin yang saling berinteraksi lemah untuk memprediksi lebar awan kondensat.</p>

  <details>
  <summary><h3>A. Fungsional energi Gross-Pitaevskii untuk boson terperangkap</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan energi total N boson yang semuanya menempati satu orbital makroskopis ψ(r).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kontribusi energi kinetik, perangkap harmonik, dan energi interaksi rata-rata ∝ g|ψ|⁴.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsional: E[ψ] = N ∫ [ (ℏ²/2m)|∇ψ|² + V_trap|ψ|² + ½g(N−1)|ψ|⁴ ] d³r.</li>

    <li>Parameter interaksi g = 4πℏ²a_s/m (a_s = panjang hamburan s-wave).</li>

    <li>Efek tolak-menolak (a_s &gt; 0) vs tarik-menarik (a_s &lt; 0).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E/N = ∫ [(ℏ²/2m)|∇ψ|² + ½mω²r²|ψ|² + ½gN|ψ|⁴] d³r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi ψ(r) ke satu (∫|ψ|²d³r = 1).</li>

    <li>Masukkan tebakan Gaussian isotropik ψ = (πσ²)⁻³/⁴ e^(−r²/(2σ²)).</li>

    <li>Hitung integral kuartik ∫|ψ|⁴d³r = (2πσ²)⁻³/².</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 10⁵ atom ⁸⁷Rb (a_s ≈ 5,2 nm) di perangkap harmonik 100 Hz (a_ho ≈ 1,08 μm), energi interaksi tolak jauh melampaui energi kinetik sehingga jari-jari awan membesar beberapa kali lipat dari ukuran osilator murni! Latihan: hitung tanda perubahan energi jika a_s &lt; 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika soliton gelap/terang BEC dibahas di literatur atom dingin.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teorema variasi pada fungsional non-linier. <strong>Sumber:</strong> Pethick &amp; Smith (2008) &amp; Griffiths &amp; Schroeter (2018), Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor ½ pada energi interaksi dua-benda yang menyebabkan double-counting pasangan atom.</p>

  </details>

  <details>
  <summary><h3>B. Hampiran Thomas-Fermi untuk interaksi kuat (N·a_s/a_ho ≫ 1)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika energi kinetik jauh lebih kecil dari interaksi tolak, bentuk awan BEC menjadi parabola terbalik yang tajam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jari-jari Thomas-Fermi R_TF dan potensial kimia μ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pengabaian suku kinetik −ℏ²∇²/(2m).</li>

    <li>Profil kerapatan n(r) = (μ − V_trap(r))/g untuk V_trap &lt; μ.</li>

    <li>Perbandingan lebar variasi Gaussian vs jari-jari Thomas-Fermi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_TF = a_ho [15 N a_s / a_ho]^(1/5); μ = ½mω²R_TF².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung parameter interaksi tak berdimensi χ = N·a_s/a_ho.</li>

    <li>Jika χ ≫ 1, abaikan suku kinetik dan tentukan μ dari syarat normalisasi ∫n(r)d³r = N.</li>

    <li>Evaluasi jari-jari tepi awan R_TF.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 10⁵, a_s = 5,2 nm, dan a_ho = 1,08 μm, diperoleh χ = 481 (≫ 1!). Jari-jari Thomas-Fermi menjadi R_TF = 1,08×(15×481)^(1/5) ≈ 6,36 μm—hampir 6× lebih lebar dibanding awan gas ideal! Latihan: hitung R_TF bila N dinaikkan 32×.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi batas halus lapisan tipis di tepi awan R_TF dirujuk ke literatur lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi optimasi Gaussian pada Bab 13A. <strong>Sumber:</strong> Pethick &amp; Smith (2008), Bose-Einstein Condensation in Dilute Gases.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran Thomas-Fermi pada kondensat berinteraksi tarik (a_s &lt; 0).</p>

  </details>

  <details>
  <summary><h3>C. Batas kritis keruntuhan (collapse) BEC berinteraksi tarik</h3></summary>

  <p><strong>Catatan:</strong> Memakai fungsi uji variasi Gaussian untuk membuktikan bahwa kondensat dengan panjang hamburan negatif a_s &lt; 0 runtuh saat jumlah atom melampaui N_c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai kritis tak berdimensi N_c |a_s|/a_ho ≈ 0,671 menggunakan analisis titik pelana kurva E(σ).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Persaingan kinetik (+1/σ²) melawan potensial tarik (−|a_s|N/σ³).</li>

    <li>Hilangnya minimum lokal pada kurva E(σ) saat N ≥ N_c.</li>

    <li>Verifikasi eksperimen keruntuhan Bosenova pada atom ⁷Li.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(σ)/Nℏω = ¾(a_ho/σ)² + ¾(σ/a_ho)² − [N|a_s|/(√(2π)a_ho)](a_ho/σ)³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Plot kurva energi terhadap lebar awan ternormalisasi s = σ/a_ho.</li>

    <li>Cari titik belok di mana dE/ds = 0 dan d²E/ds² = 0 secara serentak.</li>

    <li>Tarik jumlah atom maksimum stabil N_c.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk atom ⁷Li (a_s ≈ −1,45 nm) pada perangkap a_ho = 3 μm, prediksi variasi menghasilkan N_c ≈ 0,67 × (3000/1,45) ≈ 1386 atom! Penambahan atom melewati batas itu memicu keruntuhan drastis (Bosenova). Latihan: bagaimana N_c berubah bila perangkap diperlonggar (a_ho diperbesar 2×)?</p>

  <h4>Batas Cakupan</h4>
  <p>Peran gaya tolak tiga-benda yang menghentikan keruntuhan total tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh brilian bagaimana metode variasi memprediksi transisi stabilitas makroskopis. <strong>Sumber:</strong> Pethick &amp; Smith (2008) &amp; Sackett et al. (1998).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka energi interaksi −1/σ³ dapat ditahan terus oleh energi kinetik +1/σ² saat σ → 0.</p>

  </details>

  <details>
  <summary><h3>D. Osilasi bernapas (breathing mode) melalui variasi bergantung waktu</h3></summary>

  <p><strong>Catatan:</strong> Memperluas prinsip variasi ke fungsional aksi Dirac-Frenkel untuk memprediksi frekuensi osilasi kolektif awan kondensat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan frekuensi mode monopol ω_M = √5·ω pada batas Thomas-Fermi 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsional aksi L = ∫ [iℏ/2(ψ*ψ̇ − ψ̇*ψ) − ℋ] d³r.</li>

    <li>Ansatz Gaussian dengan parameter lebar σ(t) dan kelengkungan fasa β(t).</li>

    <li>Persamaan Newton efektif untuk koordinat lebar awan σ(t).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_breathe = 2ω (gas ideal) → √5·ω ≈ 2,236·ω (interaksi kuat Thomas-Fermi 3D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan parameter fasa kuadratik exp(iβ(t)r²) agar arus probabilitas tak nol.</li>

    <li>Hitung Lagrangian efektif L(σ, σ̇, β).</li>

    <li>Linearisasi persamaan Euler-Lagrange di sekitar titik setimbang σ₀.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perangkap isotropik 100 Hz, gas ideal berosilasi bernapas pada 200 Hz (2ω). Saat interaksi tolak Thomas-Fermi mendominasi, frekuensi terukur naik menjadi √5 × 100 ≈ 223,6 Hz—memberi konfirmasi presisi interaksi kuantum! Latihan: berapa frekuensi pada gas 2D Thomas-Fermi?</p>

  <h4>Batas Cakupan</h4>
  <p>Osilasi kuadrupol dan vorteks kuantum dibahas di riset atom dingin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani variasi stasioner ke dinamika waktu kolektif. <strong>Sumber:</strong> Pethick &amp; Smith (2008), Ch. 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor fasa kuadratik exp(iβr²) dalam fungsi uji sehingga menghilangkan energi kinetik aliran.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan panjang koherensi (healing length) ξ</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan skala jarak minimum di mana fungsi gelombang BEC pulih kembali ke kerapatan curah di dekat dinding keras.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai ξ = 1/√(8πna_s) dari keseimbangan energi kinetik dan energi interaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keseimbangan ℏ²/(2mξ²) = gn.</li>

    <li>Ukuran inti vorteks kuantum sebanding dengan healing length ξ.</li>

    <li>Skala tipikal: ~0,1–0,5 μm dalam eksperimen atom dingin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ξ = 1 / √(8π n a_s); energi kimia μ = ℏ²/(2mξ²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan kerapatan puncak kondensat n dan panjang hamburan a_s.</li>

    <li>Evaluasi ξ = 1/√(8πna_s).</li>

    <li>Bandingkan ξ terhadap ukuran awan R_TF untuk memvalidasi batas Thomas-Fermi (ξ ≪ R_TF).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kerapatan puncak n = 10¹⁴ cm⁻³ (10²⁰ m⁻³) dan a_s = 5,2 nm, diperoleh ξ = 1/√(8π×10²⁰×5,2×10⁻⁹) ≈ 0,277 μm. Karena jauh lebih kecil daripada R_TF ≈ 6 μm, hampiran Thomas-Fermi sangat akurat! Latihan: hitung ξ bila n turun 100×.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat superfluiditas dan kriteria Landau dibahas di literatur benda padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian fisika banyak-benda boson dengan metode variasi. <strong>Sumber:</strong> Pethick &amp; Smith (2008), Ch. 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kerapatan rata-rata dalam cm⁻³ langsung bersama a_s dalam meter tanpa konversi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Prinsip Variasional dalam Teori Hamburan (Kohn &amp; Schwinger)</h2></summary>

<p><strong>Catatan:</strong> Metode variasional tidak hanya berlaku untuk energi keadaan terikat, melainkan juga untuk menaksir pergeseran fasa hamburan δ_l(k) dan panjang hamburan a_s.</p>

  <details>
  <summary><h3>A. Prinsip variasi Hulthén-Kohn untuk pergeseran fasa</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan fungsional stasioner untuk tan δ₀(k) pada hamburan gelombang-s energi rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koreksi stasioner δ_var terhadap panjang hamburan percobaan a_trial.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsional I[u] = ∫₀∞ u(r)(d²/dr² + k² − U(r))u(r)dr.</li>

    <li>Sifat stasioner: tan δ_exact ≈ tan δ_trial − (1/k) I[u_trial].</li>

    <li>Keuntungan: galat orde dua O(δu²) pada pergeseran fasa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k cot δ_var = k cot δ_trial − ∫₀∞ u(r)[−u&#x27;&#x27; − k²u + Uu]dr (konvensi normalisasi baku).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih fungsi uji radial u(r) yang bernilai nol di r = 0 dan memiliki bentuk asimtotik sin(kr + δ_t).</li>

    <li>Evaluasi fungsional integral I[u] beserta parameter bebas di dalam u(r).</li>

    <li>Substitusikan nilai optimal ke rumus stasioner untuk memperoleh δ₀.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada energi sangat rendah (k → 0), panjang hamburan a dihitung dari batas lim (−tan δ₀/k). Dengan fungsi uji linier sederhana di dalam sumur bola, prinsip Kohn menghasilkan nilai a jauh lebih presisi dibanding hampiran Born orde satu! Latihan: mengapa fungsional Kohn tidak menjamin batas atas mutlak seperti E₀?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan anomali singularitas Schwartz dirujuk ke literatur hamburan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penerapan variasi dari spektrum diskret ke spektrum kontinu. <strong>Sumber:</strong> Joachain (1975) &amp; Shankar (1994), Ch. 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prinsip variasi Kohn menjamin batas atas ketat seperti teorema Rayleigh-Ritz keadaan dasar.</p>

  </details>

  <details>
  <summary><h3>B. Panjang hamburan s-wave dan batas atas energi nol</h3></summary>

  <p><strong>Catatan:</strong> Menghitung panjang hamburan a menggunakan variasi untuk potensial pendek yang belum memiliki keadaan terikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan tanda panjang hamburan (a &lt; 0 tarik lemah vs a &gt; 0 tolak atau ada keadaan terikat) terhadap kedalaman potensial.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konvensi asimtotik u(r) → C(r − a) saat k → 0.</li>

    <li>Hubungan langsung penampang lintang energi nol: σ(0) = 4πa².</li>

    <li>Divergensi panjang hamburan (|a| → ∞) tepat ketika muncul keadaan terikat baru di E = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_tot(k→0) = 4π a²; u(r) ∝ 1 − r/a di luar jangkauan potensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan perilaku luar u(r) = 1 − r/a.</li>

    <li>Masukkan tebakan dalam sumur yang menyambung mulus di r = R.</li>

    <li>Optimasi parameter variasi untuk memperoleh nilai a.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bola keras berjari-jari R, syarat batas u(R) = 0 tepat memaksa a = R sehingga penampang lintang hamburan energi rendahnya adalah σ(0) = 4πR²—empat kali lebih besar dari luas penampang geometris klasik πR²! Latihan: berapa σ(0) bila a = 5,2 nm (⁸⁷Rb)?</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi jangkauan efektif (effective range r₀) dicatat sebagai ekstensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal parameter panjang hamburan a_s yang dipakai di Bab 13. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 6.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penampang lintang hamburan energi nol sama dengan luas bayangan klasik πR².</p>

  </details>

  <details>
  <summary><h3>C. Prinsip variasi Schwinger yang bebas syarat batas asimtotik</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan bentuk integral Schwinger menggunakan fungsi Green bebas yang secara otomatis memenuhi syarat batas gelombang keluar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kepraktisan Schwinger untuk menaksir amplitudo hamburan dari fungsi uji lokal hanya di dalam jangkauan potensial V(r).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tidak memerlukan normalisasi khusus fungsi uji di r → ∞.</li>

    <li>Bentuk kuosien tak bergantung skala normalisasi ψ.</li>

    <li>Reproduksi hampiran Born sebagai kasus paling sederhana saat ψ_trial = gelombang bidang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_Schw = −(m/(2πℏ²)) [⟨k_f|V|ψ⟩⟨ψ|V|k_i⟩] / [⟨ψ|V − VG₀V|ψ⟩].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan tebakan awal ψ = e^(ik_i·r) ke pembilang dan penyebut.</li>

    <li>Evaluasi integral terhadap rentang lokal di mana V(r) ≠ 0.</li>

    <li>Perhatikan bahwa rasio kuosien otomatis menghapus faktor skala sebarang.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila suku VG₀V di penyebut sangat kecil, maka rumus Schwinger langsung tereduksi tepat ke hampiran Born pertama −(m/2πℏ²)⟨k_f|V|k_i⟩; menyertakan VG₀V memberikan peningkatan dramatis setara menjumlahkan sebagian deret Born tak hingga! Latihan: cek bahwa mengganti ψ menjadi 5ψ tidak mengubah nilai f_Schw.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi numerik kernel VG₀V penuh berada pada Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 Bab 12 (Born) dengan metode variasional Buku 18. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 6 &amp; Joachain (1975).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan usaha memenuhi syarat batas asimtotik jauh ketika memakai prinsip Schwinger.</p>

  </details>

  <details>
  <summary><h3>D. Resonansi hamburan dan keadaan kuasi-terikat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara memanfaatkan metode stabilisasi variasi untuk mendeteksi posisi energi resonansi berumur pendek di atas penghalang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati mendatarnya kurva nilai eigen kotak E_n(L) saat ukuran kotak L diperbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keadaan kontinu bergeser turun ∝ 1/L² ketika kotak diperbesar.</li>

    <li>Keadaan resonansi tetap mendatar stabil pada energi E_res.</li>

    <li>Posisi plateau menentukan energi resonansi tanpa integrasi waktu penuh.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_plateau ≈ E_res; kemiringan dE/dL ≈ 0 di sekitar resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kurung sistem hamburan di dalam kotak buatan berukuran L.</li>

    <li>Hitung nilai eigen diskret Rayleigh-Ritz untuk beberapa variasi L.</li>

    <li>Identifikasi tingkat energi yang tidak bergerak saat L bertambah besar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada potensial sumur terkelilingi penghalang setinggi 5 eV, tingkat resonansi di E = 2,3 eV muncul jelas sebagai garis datar stabil ketika ukuran kotak uji diubah dari 5 nm ke 15 nm, sementara semua tingkat latar kontinum terus melorot turun. Latihan: mengapa resonansi ini disebut juga kuasi-terikat?</p>

  <h4>Batas Cakupan</h4>
  <p>Metode rotasi koordinat kompleks (complex scaling) dirujuk ke riset fisika atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan variasi kotak Bab 5 dengan fisika terowongan Buku 19. <strong>Sumber:</strong> Hazi &amp; Taylor (1970) &amp; Sakurai &amp; Napolitano (2020), Ch. 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua nilai eigen diskret di atas V(∞) merupakan keadaan terikat sejati.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan prinsip variasi energi vs hamburan</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan perbedaan struktur matematis dan batas error antara Rayleigh-Ritz, Kohn, dan Schwinger.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih prinsip variasi yang paling sesuai apakah sasaran berupa energi ikat, pergeseran fasa, atau resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rayleigh-Ritz: jaminan batas atas E₀.</li>

    <li>Kohn: stasioner untuk tan δ₀ namun bukan batas atas mutlak.</li>

    <li>Schwinger: invarian skala normalisasi dan sangat akurat untuk hamburan lokal.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan berdasarkan sifat spektrum (diskret vs kontinu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan jenis masalah: diskret (bound state) atau kontinu (scattering).</li>

    <li>Pilih fungsional stasioner yang sesuai.</li>

    <li>Uji konvergensi dengan menambah satu fungsi uji independen.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam perhitungan panjang hamburan atom alkali modern, penggabungan Rayleigh-Ritz untuk menentukan posisi tingkat terikat terakhir dekat E = 0 dan Kohn untuk δ₀ menghasilkan akurasi sub-persen. Latihan: sebutkan syarat batas utama fungsi uji Kohn.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyatuan penuh dalam teori R-matrix dirujuk ke buku pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perluasan teori hamburan sebelum kembali ke latihan akhir. <strong>Sumber:</strong> Joachain (1975) &amp; Shankar (1994), Ch. 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan pembuktian batas atas Rayleigh-Ritz langsung pada masalah hamburan kontinum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendekatan Variasional pada Spin, Kisi, dan Sistem Kuantum Terkopel</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan keampuhan fungsi uji produk medan-rata (mean-field) dan ansatz terbelit pada model rantai spin Heisenberg serta Ising.</p>

  <details>
  <summary><h3>A. Model Ising transversal 1D dan transisi fase kuantum</h3></summary>

  <p><strong>Catatan:</strong> Memakai fungsi uji produk sudut miring θ untuk menemukan titik kritis transisi fase feromagnetik ke paramagnetik pada T = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi per situs e(θ) = −J cos²θ − h sin θ dan menentukan nilai medan kritis h_c.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hamiltonian: H = −J ∑ σ_i^z σ_{i+1}^z − h ∑ σ_i^x.</li>

    <li>Sudut θ = 0 (feromagnetik penuh sepanjang z) vs θ = π/2 (paramagnetik sepanjang x).</li>

    <li>Prediksi medan rata-rata: h_c = 2J (vs nilai eksak Onsager-Jordan-Wigner h_c = J).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e(θ) = −J cos²θ − h sin θ; minimum di sin θ* = h/(2J) untuk h &lt; 2J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih keadaan produk |ψ(θ)⟩ = ⊗_i [cos(θ/2)|↑⟩ + sin(θ/2)|↓⟩].</li>

    <li>Hitung nilai harap ⟨σ^z⟩ = cos θ dan ⟨σ^x⟩ = sin θ.</li>

    <li>Minimalkan energi per situs terhadap θ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat medan transversal kecil h = 0,5 J, sudut optimal adalah sin θ* = 0,25 sehingga magnetisasi spontan tetap besar: ⟨σ^z⟩ = √(1 − 0,0625) ≈ 0,968! Ketika h melewati 2J, θ* terkunci tepat di π/2 dan magnetisasi z jatuh ke nol. Latihan: mengapa mean-field menaksir h_c terlalu tinggi 2× dibanding nilai eksak h_c = J di 1D?</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi eksak transformasi Jordan-Wigner dibahas di fisika benda padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan variasi pada transisi fase kuantum. <strong>Sumber:</strong> Sachdev (2011) &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa dalam dimensi rendah 1D fluktuasi kuantum sangat besar sehingga merusak hampiran produk tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Rantai spin Heisenberg antiferomagnetik dan keadaan Néel</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan energi keadaan klasik selang-seling Néel |↑↓↑↓...⟩ terhadap keadaan dimer singlet terbelit untuk menaksir energi dasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keterbelitan kuantum menurunkan energi jauh di bawah konfigurasi spin klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hamiltonian: H = J ∑ S_i · S_{i+1} (J &gt; 0).</li>

    <li>Energi per ikatan keadaan Néel: −¼ J.</li>

    <li>Energi per ikatan dimer singlet: −⅜ J (turun 50% lebih rendah!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨S₁·S₂⟩ = +¼ (triplet) dan −¾ (singlet).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi per situs keadaan klasik Néel (hanya komponen S_z·S_z yang tak nol).</li>

    <li>Bentuk keadaan produk pasangan singlet |s⟩ = (|↑↓⟩ − |↓↑⟩)/√2.</li>

    <li>Hitung energi rata-rata per ikatan dan bandingkan terhadap nilai eksak Bethe ansatz (≈ −0,443 J).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Keadaan klasik Néel memberi energi per situs −0,250 J, sedangkan pasangan singlet terbelit langsung memangkasnya menjadi −0,375 J (selisih besar 0,125 J!). Sebagai pembanding, solusi eksak Bethe ansatz menghasilkan −0,443 J per situs. Latihan: cek energi rata-rata sebuah pasangan singlet terisolasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan Matrix Product States (MPS/DMRG) diulas singkat pada Bab 15E.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan peran penting entanglement dalam fungsi uji variasi. <strong>Sumber:</strong> Auerbach (1994) &amp; Shankar (1994), Ch. 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan dasar antiferomagnetik Heisenberg sama persis dengan pola klasik selang-seling Néel.</p>

  </details>

  <details>
  <summary><h3>C. Variational Quantum Eigensolver (VQE) pada komputer kuantum</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana teorema variasi Rayleigh-Ritz menjadi algoritma hibrida klasik-kuantum terpopuler saat ini untuk menghitung energi molekul H₂ dan LiH.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan siklus kerja VQE: siapkan sirkuit berparameter |ψ(θ)⟩ → ukur nilai harap ⟨H⟩ → optimasi parameter θ secara klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemetaan Hamiltonian fermion ke operator Pauli (Jordan-Wigner/Bravyi-Kitaev).</li>

    <li>Keuntungan kedalaman sirkuit pendek tahan derau perangkat NISQ.</li>

    <li>Batas jaminan teori: ⟨H⟩_VQE ≥ E₀.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(θ) = ⟨0| U†(θ) H U(θ) |0⟩ ≥ E₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ekspansi Hamiltonian molekul sebagai jumlah suku Pauli H = ∑ c_k P_k.</li>

    <li>Jalankan sirkuit kuantum berparameter θ dan ukur tiap ekspektasi ⟨P_k⟩ secara berulang.</li>

    <li>Jumlahkan terbobot dan perbarui θ memakai pengoptimal klasik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk molekul H₂ dalam basis minimal STO-3G, hanya dibutuhkan 2 qubit (setelah reduksi simetri) dan satu parameter sudut θ pada sirkuit ansatz UCCSD. Nilai energi VQE konvergen mulus menuju nilai FCI eksak basis minimal −1,137 E_h pada R_e = 0,74 Å! Latihan: mengapa VQE rentan terhadap derau pengukuran statistik (shot noise)?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan fenomena barren plateaus dirujuk ke riset komputasi kuantum modern.</p>

  <h4>Keterkaitan</h4>
  <p>Membawa teori klasik Rayleigh-Ritz Bab 1 langsung ke riset komputer kuantum terkini. <strong>Sumber:</strong> Peruzzo et al. (2014), Nature Commun. 5, 4213 &amp; Nielsen &amp; Chuang (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur seluruh suku Pauli yang tidak saling komut secara bersamaan dalam satu kali tembakan sirkuit.</p>

  </details>

  <details>
  <summary><h3>D. Optimalisasi energi bebas pada suhu hingga (variasi Bogoliubov)</h3></summary>

  <p><strong>Catatan:</strong> Memperluas prinsip variasi ke mekanika statistik kuantum dengan meminimalkan energi bebas Helmholtz F = U − TS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan ketidaksamaan Bogoliubov-Gibbs-Feynman F ≤ F₀ + ⟨H − H₀⟩₀ untuk menaksir sistem terkopel pada suhu T &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penggantian fungsi gelombang murni dengan matriks densitas termal ρ₀ = e^(−βH₀)/Z₀.</li>

    <li>Ketidaksamaan konveksitas eksponensial ⟨e^(−x)⟩ ≥ e^(−⟨x⟩).</li>

    <li>Aplikasi pada model Ising dan osilator anharmonik suhu hingga.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_exact ≤ F_trial = F₀ + ⟨H − H₀⟩₀; β = 1/(k_B T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih Hamiltonian referensi terpecahkan H₀(α) yang memuat parameter variasi α.</li>

    <li>Hitung energi bebas F₀(α) dan nilai harap termal ⟨H − H₀⟩₀.</li>

    <li>Minimalkan F_trial(α) terhadap α untuk memperoleh batas atas energi bebas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator anharmonik suhu tinggi, memilih H₀ berupa osilator harmonik efektif berfrekuensi ω_eff(T) yang bergantung suhu menghasilkan pendekatan frekuensi bergeser ke atas seiring kenaikan T karena partikel makin sering menabrak dinding curam x⁴! Latihan: cek bahwa saat T → 0, ketidaksamaan Bogoliubov kembali tepat ke teorema variasi Rayleigh-Ritz.</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan penuh memakai ketidaksamaan Klein dirujuk ke fisika statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 dengan Fisika Statistik Kuantum. <strong>Sumber:</strong> Feynman (1972), Statistical Mechanics.</p>

  <h4>Kesalahan umum</h4>
  <p>Meminimalkan energi dalam ⟨H⟩ saja pada T &gt; 0 tanpa memperhitungkan suku entropi −TS.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan menuju jaringan tensor (MPS/DMRG) secara konseptual</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan alasan mengapa ansatz terbelit Matrix Product States merevolusi penyelesaian rantai kuantum 1D dengan akurasi mesin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dimensi ikatan (bond dimension χ) sebagai tombol pengatur jumlah keterbelitan yang disimpan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hukum luas (area law) entanglement untuk sistem 1D bercelah energi.</li>

    <li>Reduksi parameter eksponensial 2^N menjadi polinomial ~N·χ².</li>

    <li>Hubungan langsung dengan algoritma sweep DMRG.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah parameter MPS ≈ 2 N χ² (vs 2^N untuk vektor penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan dimensi ikatan maksimum χ (misal χ = 16 atau 64).</li>

    <li>Optimalkan tensor satu per satu secara bergantian (variational sweeping).</li>

    <li>Periksa penurunan energi saat χ digandakan untuk menguji konvergensi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rantai N = 100 spin-1/2, vektor penuh membutuhkan 2¹⁰⁰ ≈ 1,26×10³⁰ angka (mustahil di seluruh komputer bumi!). Dengan MPS berdimensi ikatan χ = 64, jumlah parameternya hanya 2×100×64² ≈ 8,2×10⁵ angka (~6,5 MB)—muat mudah di memori laptop! Latihan: kapan metode MPS mulai melambat?</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi kode DMRG lengkap tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh bab perluasan teori variasi modern. <strong>Sumber:</strong> Schollwöck (2011), Ann. Phys. 326, 96.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dimensi ikatan χ = 1 (keadaan produk biasa) lalu berharap mendapatkan korelasi antiferomagnetik kuat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Sensitivitas, Derau Numerik, dan Pengecekan Akhir</h2></summary>

<p><strong>Catatan:</strong> Memberikan alat diagnostik praktis untuk membedakan konvergensi fisis sejati dari jebakan minimum lokal maupun galat pembulatan numerik.</p>

  <details>
  <summary><h3>A. Jebakan minimum lokal pada optimasi parameter non-linier</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan risiko algoritma turun gradien berhenti di titik minimum palsu ketika fungsi uji memiliki banyak eksponen non-linier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan strategi multi-start dan pemeriksaan matriks Hessian untuk memvalidasi keaslian minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tanda bahaya: nilai E_min berbeda saat titik tebakan awal digeser.</li>

    <li>Uji kurvatur kedua (nilai eigen Hessian seluruhnya positif).</li>

    <li>Keuntungan memakai kombinasi linier Rayleigh-Ritz untuk memangkas jumlah parameter non-linier.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat minimum lokal: ∇_α E = 0 dan seluruh λ_i(Hessian) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jalankan optimasi dari minimal 5 set tebakan awal berbeda.</li>

    <li>Bandingkan energi akhir yang dicapai tiap run.</li>

    <li>Pilih solusi terendah yang tetap memiliki bilangan kondisi matriks S aman.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada fungsi uji dua eksponen e^(−α₁r) + c·e^(−α₂r), bila tebakan awal α₁ = α₂ maka gradien turunan kedua hampir nol (singular) sehingga optimasi langsung macet! Memulai dari α₁ = 0,5 dan α₂ = 2,0 langsung membawa konvergensi mulus. Latihan: mengapa menukar label α₁ ↔ α₂ menciptakan dua minimum identik?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma optimasi global (simulated annealing) dirujuk ke ilmu komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5E tentang optimasi bersarang. <strong>Sumber:</strong> Szabo &amp; Ostlund (1996) &amp; dokumentasi SciPy.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan satu kali tebakan awal lalu melaporkan hasil macetnya sebagai energi dasar terbaik.</p>

  </details>

  <details>
  <summary><h3>B. Cek kestabilan numerik kuadratur dan batas integrasi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kesalahan memotong batas integral tak hingga r_max atau langkah dx terlalu besar dapat menghasilkan &#x27;energi palsu&#x27; di bawah nilai eksak E₀.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan uji konvergensi grid sebelum mempercayai hasil integrasi numerik kuosien Rayleigh.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Alasan angka numerik bisa melanggar batas atas teorema variasi.</li>

    <li>Pemilihan r_max ≥ 6–10 kali lebar karakteristik ψ.</li>

    <li>Uji perbandingan metode kuadratur Simpson vs Gauss-Hermite/Gauss-Laguerre.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat integral uji: |E(r_max) − E(1,5·r_max)| &lt; 10⁻⁶.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lakukan perhitungan kuosien Rayleigh-Ritz pada dua nilai batas atas r_max dan 1,5 r_max.</li>

    <li>Lipatgandakan jumlah titik integrasi dan pastikan energi stabil hingga digit target.</li>

    <li>Utamakan integral analitik tertutup bila tersedia.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fungsi uji eksponensial e^(−r) diintegralkan di Python hanya sampai r_max = 3, ekor yang terpotong (~5% norma) mendistorsi pembagian energi dan menghasilkan angka palsu! Memperpanjang ke r_max = 15 memangkas galat pemotongan di bawah 10⁻¹¹. Latihan: berapa r_max aman untuk Gaussian e^(−x²)?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik adaptif quadrature `scipy.integrate.quad` disarankan untuk fungsi mulus 1D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin integrasi di seluruh contoh komputasi. <strong>Sumber:</strong> Dokumentasi SciPy &amp; Griffiths &amp; Schroeter (2018), Ch. 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas potong integral terlalu kecil lalu mengklaim berhasil memecahkan teorema variasi.</p>

  </details>

  <details>
  <summary><h3>C. Pengujian konsistensi antara metode variasi dan pertubasi</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan perilaku kopling lemah λ → 0 sebagai alat kalibrasi otomatis untuk membuktikan bebasnya kesalahan aljabar pada ekspresi variasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekspansi energi variasi optimal E_min(λ) dalam deret Taylor kecil dan mencocokkannya dengan pertubasi orde pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kecocokan wajib pada suku λ⁰ (eksak) dan λ¹ (nilai harap pertubasi orde 1).</li>

    <li>Pengecekan batas λ → ∞ (aturan skala dimensi).</li>

    <li>Deteksi instan kesalahan faktor 2 atau tanda minus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_var(λ) = E₀ + λ⟨0|V|0⟩ + O(λ²) saat λ → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Turunkan rumus energi variasi terhadap parameter gangguan λ.</li>

    <li>Evaluasi limit dE_var/dλ saat λ → 0.</li>

    <li>Pastikan hasilnya tepat sama dengan nilai harap ⟨0|V|0⟩.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator anharmonik kuartik V = λx⁴ (Bab 3B), ekspansi variasi Gaussian saat λ → 0 tepat memberi dE_var/dλ|_{λ=0} = 3ℏ²/(4m²ω²)—persis identik dengan pertubasi orde pertama ⟨0|x⁴|0⟩! Kecocokan ini langsung mengesahkan seluruh aljabar optimasi. Latihan: uji kecocokan yang sama pada potensial linier λ|x|.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Hellmann-Feynman menjamin kesamaan turunan tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan verifikasi silang Bab 3 dan Bab 6. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah menguji rumus variasi baru pada kasus limit terkenal λ = 0.</p>

  </details>

  <details>
  <summary><h3>D. Pola pelaporan hasil penelitian perhitungan variasional</h3></summary>

  <p><strong>Catatan:</strong> Menentukan standar informasi wajib saat mempublikasikan atau mendokumentasikan hasil estimasi energi variasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca lain dapat mereproduksi kembali hasil energi hingga digit desimal yang diklaim.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Cantumkan bentuk eksplisit fungsi uji beserta syarat batasnya.</li>

    <li>Laporkan nilai parameter optimal, energi ⟨T⟩, ⟨V⟩, rasio Virial, dan ukuran basis.</li>

    <li>Sertakan perbandingan terhadap nilai eksak/eksperimen dan persentase galat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format baku: E_var = [angka] ± [galat numerik] E_h (galat vs eksak: x,xx%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis parameter optimal lengkap minimal 4 angka penting.</li>

    <li>Laporkan pemisahan kontribusi energi kinetik dan potensial.</li>

    <li>Sertakan rasio Teorema Virial sebagai bukti kualitas optimasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan hasil atom helium yang baik menuliskan: Z* = 1,6875, ⟨T⟩ = +2,8477 E_h, ⟨V⟩ = −5,6953 E_h, −⟨V⟩/⟨T⟩ = 2,0000, E_var = −2,8477 E_h (−77,49 eV; selisih +1,51 eV atau 1,92% di atas nilai eksperimen −79,01 eV). Latihan: susun satu baris pelaporan serupa untuk H₂⁺.</p>

  <h4>Batas Cakupan</h4>
  <p>Pedoman arsip kode terbuka jurnal fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong kesiapan publikasi atau tugas akhir mahasiswa. <strong>Sumber:</strong> Standar pelaporan ilmiah Pustaka Media.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya angka akhir energi tanpa menyebut fungsi uji maupun parameter optimalnya.</p>

  </details>

  <details>
  <summary><h3>E. Uji konvergensi ukuran basis dan ekstrapolasi batas lengkap (CBS)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mengekstrapolasi deret energi dari basis terbatas (N = 2, 3, 4) menuju batas basis lengkap (Complete Basis Set).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir energi sisa tak tertangkap oleh pemotongan basis menggunakan hukum konvergensi eksponensial atau pangkat X⁻³.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konvergensi cepat bagian Hartree-Fock (eksponensial e^(−aX)) terhadap konvergensi lambat korelasi (pangkat X⁻³).</li>

    <li>Rumus ekstrapolasi dua-titik Helgaker: E_corr(∞) ≈ [X³E(X) − Y³E(Y)] / (X³ − Y³).</li>

    <li>Kriteria konvergensi praktis: selisih antar tingkat basis berturutan &lt; 1 mE_h.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_corr(X) = E_CBS + A · X⁻³ (X = nomor kardinal basis, mis. 2 untuk DZ, 3 untuk TZ, 4 untuk QZ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi korelasi menggunakan dua tingkat basis berurutan (misal cc-pVDZ dan cc-pVTZ).</li>

    <li>Substitusikan kedua nilai energi ke rumus Helgaker X⁻³ untuk mengestimasi batas CBS.</li>

    <li>Verifikasi apakah energi CBS yang dihasilkan masih konsisten dengan batas eksperimen.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk atom helium dengan E_corr(X=2) = −0,0350 E_h dan E_corr(X=3) = −0,0399 E_h, ekstrapolasi dua-titik memberi E_CBS = [27(−0,0399) − 8(−0,0350)] / 19 ≈ −0,04196 E_h—hampir tepat menyentuh nilai eksak −0,04204 E_h! Latihan: hitung hasil ekstrapolasi bila memakai X = 3 dan X = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis korelasi-konsisten skala besar dirujuk ke literatur kimia kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan stabilitas numerik Bab 16A–16D. <strong>Sumber:</strong> Helgaker et al. (1997), J. Chem. Phys. 106, 9639 &amp; Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi energi total tanpa memisahkan komponen HF dan korelasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Daftar Latihan Terpadu dan Pemecahan Soal Klasik</h2></summary>

<p><strong>Catatan:</strong> Kumpulan singkat kerangka soal pemantapan untuk menguji penguasaan gabungan fungsi uji, matriks 2×2, dan verifikasi Teorema Virial.</p>

  <details>
  <summary><h3>A. Latihan 1: Potensial nilai mutlak 1D V(x) = c|x|</h3></summary>

  <p><strong>Catatan:</strong> Menguji pemilihan fungsi uji Gaussian pada potensial simetris yang tidak terdiferensialkan di titik asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi minimum E_min(c) menggunakan ⟨|x|⟩ = 1/√(2πβ).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Normalisasi ψ = (2β/π)^(1/4)e^(−βx²).</li>

    <li>Energi: E(β) = ℏ²β/(2m) + c/√(2πβ).</li>

    <li>Bandingkan dengan nilai eksak akar turunan fungsi Airy (a₁&#x27; ≈ −1,0188).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_var = 3[c²ℏ²/(16πm)]^(1/3) ≈ 1,024 · (c²ℏ²/(2m))^(1/3) (vs eksak 1,019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung integral ∫₀∞ 2x e^(−2βx²)dx untuk menemukan ⟨|x|⟩.</li>

    <li>Turunkan E(β) terhadap β dan selesaikan untuk β*.</li>

    <li>Periksa Teorema Virial 2⟨T⟩ = ⟨V⟩ karena derajat homogenitas k = 1.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Galat metode Gaussian pada potensial V(x) = c|x| hanyalah (1,024 − 1,019)/1,019 ≈ 0,5%! Perhatikan bahwa rasio ⟨V⟩/⟨T⟩ tepat bernilai 2,0000 sesuai k = 1. Latihan: bandingkan hasil ini dengan fungsi uji eksponensial e^(−α|x|).</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi Airy penuh diulas pada Blueprint Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan keterampilan Bab 2A dan Bab 2E. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor 2 saat mengintegralkan |x| dari −∞ hingga +∞.</p>

  </details>

  <details>
  <summary><h3>B. Latihan 2: Sumur terpotong berdasar parabolik</h3></summary>

  <p><strong>Catatan:</strong> Menguji fungsi uji kosinus cos(πx/a) pada kotak [−a/2, a/2] yang memiliki tambahan potensial kecil V(x) = V₀(2x/a)².</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas atas energi keadaan dasar dan membandingkannya dengan pertubasi orde pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi uji dasar: φ₁ = √(2/a) cos(πx/a) memenuhi batas dinding keras.</li>

    <li>Nilai harap ⟨x²⟩ = a²/12 − a²/(2π²) ≈ 0,03267 a².</li>

    <li>Kontribusi potensial: ⟨V⟩ = 4V₀(1/12 − 1/(2π²)) ≈ 0,1307 V₀.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_var = E₁⁰ + 0,1307 V₀ (untuk V₀ = 5 E₁⁰ → E_var = 1,653 E₁⁰).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung elemen matriks 2×2 H dan S untuk φ₁ dan φ₂.</li>

    <li>Selesaikan persamaan sekular det(H − ES) = 0.</li>

    <li>Verifikasi E₀^(2) ≤ E₀^(1) dan bandingkan terhadap π² ≈ 9,8696.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V₀ = 5 E₁⁰, penambahan suku basis kedua cos(3πx/a) menurunkan energi variasi dari 1,653 E₁⁰ menjadi sekitar 1,622 E₁⁰—membuktikan prinsip penyisipan Hylleraas-Undheim! Latihan: hitung nilai harap ⟨V⟩ untuk cos(3πx/a).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan basis sinus yang sudah eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman Bab 5A dan Bab 5B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung matriks tumpang tindih S₁₂ karena φ₁ dan φ₂ tidak saling ortogonal.</p>

  </details>

  <details>
  <summary><h3>C. Latihan 3: Energi ikat ion dua-elektron berilium Be²⁺ (Z = 4)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus variasi perisai Z_eff pada ion bermuatan inti tinggi Z = 4 untuk melihat penurunan galat relatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi total Be²⁺, energi ionisasi ketiga I₃ = E(Be³⁺) − E(Be²⁺), dan membandingkannya dengan eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>E(Be³⁺) = −13,606 × 4² = −217,7 eV (eksak satu-elektron).</li>

    <li>Z*(Be²⁺) = 4 − 5/16 = 3,6875 → E_var = −(3,6875)² × 27,211 = −369,99 eV.</li>

    <li>Nilai eksperimen Be²⁺: E_eksak ≈ −371,6 eV (I₃ ≈ 153,9 eV).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I₃(Be²⁺, var) = 369,99 − 217,7 = 152,3 eV (galat hanya −1,0%!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung E(He⁺) = −13,606 × 2² eV.</li>

    <li>Kurangkan energi total He hasil variasi (−77,49 eV).</li>

    <li>Tentukan energi ionisasi ganda total I₁ + I₂.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z = 4, galat relatif energi total Be²⁺ turun menjadi hanya 0,43% (vs 1,92% pada He) karena gaya inti-elektron Z = 4 makin mendominasi tolakan antar-elektron 1/r₁₂! Latihan: hitung galat relatif pada ion karbon C⁴⁺ (Z = 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek massa tereduksi inti helium diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 6E dan Bab 7B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi ionisasi pertama atom helium tepat sama dengan separuh energi totalnya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan 4: Evaluasi integrasi silang Teorema Virial</h3></summary>

  <p><strong>Catatan:</strong> Menguji kemampuan menurunkan rasio ⟨T⟩/⟨V⟩ langsung dari eksponen potensial tanpa menghitung angka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi hubungan eksak antara energi kinetik dan potensial untuk berbagai bentuk potensial.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Coulomb (k = −1): ⟨T⟩ = −½⟨V⟩ = −E.</li>

    <li>Linier (k = +1): ⟨T⟩ = ½⟨V⟩ = ⅓E.</li>

    <li>Harmonik (k = +2): ⟨T⟩ = ⟨V⟩ = ½E; Kuartik (k = +4): ⟨T⟩ = 2⟨V⟩ = ⅔E.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umum: ⟨T⟩ = (k/2)⟨V⟩; E = (1 + 2/k)⟨T⟩ (k ≠ −2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi pangkat homogenitas k pada potensial V(r) ∝ rᵏ.</li>

    <li>Gunakan 2⟨T⟩ = k⟨V⟩ untuk mencari rasio ⟨T⟩/E dan ⟨V⟩/E.</li>

    <li>Tafsirkan kasus batas kritis k = −2 (energi total nol!).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada potensial kuartik V = cx⁴ (k = 4), energi kinetik selalu dua kali lipat energi potensial (⟨T⟩ = ⅔E, ⟨V⟩ = ⅓E). Informasi ini langsung menghemat waktu separuh pada pemeriksaan hasil numerik! Latihan: berapa rasio ⟨T⟩/E untuk potensial V ∝ r⁶?</p>

  <h4>Batas Cakupan</h4>
  <p>Potensial logaritmik (limit k → 0) memberi ⟨T⟩ = konstanta.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan Teorema Virial Bab 2E. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada k = −1 sehingga memperoleh energi kinetik negatif.</p>

  </details>

  <details>
  <summary><h3>E. Latihan 5: Peta ringkas langkah pemecahan masalah variasi</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh alur berpikir pemecahan soal variasional dalam 5 langkah ringkas siap hafal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menyelesaikan persoalan variasi baru secara terstruktur dan bebas keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pilih bentuk fungsi uji sesuai simetri, singularitas, dan batas.</li>

    <li>Normalisasi dan evaluasi ⟨T⟩ serta ⟨V⟩.</li>

    <li>Minimalkan terhadap parameter, cek turunan kedua, dan verifikasi Teorema Virial.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur baku 5 langkah: Bentuk → Normalisasi → Kuosien → Optimasi → Verifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gambar profil potensial V(x) terlebih dulu sebelum memilih ψ.</li>

    <li>Pastikan semua syarat batas dan kontinuitas dipenuhi.</li>

    <li>Lakukan pengecekan batas atas serta dimensi satuan di akhir jawaban.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan disiplin 5 langkah ini mencegah 90% kesalahan umum mahasiswa seperti lupa normalisasi, memakai fungsi diskontinu, atau salah faktor 2π/ℏ. Latihan: terapkan kelima langkah tersebut pada V(x) = −V₀ sech²(x/a).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian latihan terpadu Blueprint Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 12 dan Bab 17. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8 &amp; Shankar (1994), Ch. 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke diferensiasi tanpa memastikan fungsi uji memenuhi syarat batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Rujukan Utama, Glosarium, dan Audit Kesiapan Produksi</h2></summary>

<p><strong>Catatan:</strong> Menghimpun pustaka primer terverifikasi, glosarium istilah inti Bahasa Indonesia baku, dan verifikasi kelengkapan 18 bab Blueprint Buku 18.</p>

  <details>
  <summary><h3>A. Pustaka inti dan pemetaan bab rujukan</h3></summary>

  <p><strong>Catatan:</strong> Merinci edisi, penerbit, dan ISBN buku teks utama metode variasional yang dirujuk di sepanjang buku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pelacakan bukti teoretis dari sumber akademik resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Griffiths &amp; Schroeter (2018), Introduction to Quantum Mechanics (3rd ed.), Cambridge — Bab 8.</li>

    <li>Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Cambridge — Bab 5.4.</li>

    <li>Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Springer — Bab 16.1.</li>

    <li>Szabo &amp; Ostlund (1996), Modern Quantum Chemistry, Dover — Bab 2–4 &amp; Appendix A.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISBN terverifikasi: Griffiths 978-1-107-18963-8; Sakurai 978-1-108-47322-4; Shankar 978-0-306-44790-7.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ikuti penunjuk bab spesifik pada label Sumber di tiap subbab.</li>

    <li>Periksa keseragaman definisi satuan atom (Hartree) pada buku rujukan.</li>

    <li>Gunakan referensi jurnal klasik (Hylleraas 1929, Boys &amp; Bernardi 1970) untuk pendalaman.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh persamaan inti pada atom helium (Z* = 27/16) dan molekul H₂⁺ terverifikasi silang antara Griffiths Ch. 8 dan Sakurai Ch. 5.4. Latihan: bandingkan notasi tumpang tindih S pada Szabo &amp; Ostlund terhadap Griffiths.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat pustaka akademik terverifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang seluruh Bab 1 hingga Bab 12. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Sakurai &amp; Napolitano (2020), Shankar (1994), Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi lama atau buku tanpa memeriksa perubahan penomoran bab.</p>

  </details>

  <details>
  <summary><h3>B. Glosarium istilah inti metode variasional</h3></summary>

  <p><strong>Catatan:</strong> Merangkum definisi singkat istilah teknis utama dalam Bahasa Indonesia baku dan padanan Inggrisnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keseragaman terminologi di seluruh bab buku.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Akurasi kimia, batas atas (upper bound), BSSE, cusp Kato, dan determinan sekular.</li>

    <li>Fungsi uji (trial function), korelasi elektron, kuosien Rayleigh-Ritz, dan LCAO.</li>

    <li>Orbital ikatan/anti-ikatan, perisai efektif (screening), dan Teorema Virial.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ejaan baku EYD V dengan pemisah desimal koma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan istilah Bahasa Indonesia baku sebagai sebutan utama.</li>

    <li>Sertakan istilah Inggris dalam tanda kurung pada pemunculan pertama.</li>

    <li>Selaraskan definisi terhadap persamaan bab yang bersangkutan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Istilah &#x27;energi korelasi&#x27; merujuk spesifik pada selisih E_eksak − E_HF (selalu negatif), bukan selisih terhadap fungsi uji satu parameter. Membedakan keduanya menghindarkan salah tafsir tabel literatur kimia kuantum. Latihan: jelaskan arti &#x27;integral pertukaran&#x27; (exchange integral) dalam satu kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan istilah metode perturbasi bergantung waktu milik Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keterbacaan naskah akhir buku. <strong>Sumber:</strong> EYD V &amp; Glosarium Fisika Kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar istilah &#x27;orbital ikatan&#x27; (bonding) dengan &#x27;orbital terisi&#x27; (occupied).</p>

  </details>

  <details>
  <summary><h3>C. Spesifikasi diagram vektor dan grafik pendukung</h3></summary>

  <p><strong>Catatan:</strong> Menentukan daftar ilustrasi kunci untuk memperjelas prinsip minimum energi, kurva ikatan H₂⁺/H₂, dan perbandingan fungsi uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh grafik terbaca jelas baik di versi cetak hitam-putih maupun digital.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kurva E(α) terhadap parameter skala dengan garis batas eksak E₀.</li>

    <li>Perbandingan bentuk radial Slater e^(−r) vs Gaussian e^(−r²) di dekat inti r = 0.</li>

    <li>Kurva potensial E_tot(R) ikatan bonding vs antibonding H₂⁺ dan perbandingan HL/MO/CI pada H₂.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format vektor SVG/PDF resolusi ≥ 300 dpi dengan pola garis pembeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Beri label sumbu lengkap dalam satuan eV/Hartree dan Bohr/Å.</li>

    <li>Cantumkan keterangan gambar yang mandiri.</li>

    <li>Verifikasi seluruh angka puncak kurva terhadap hasil perhitungan teks.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Plot perbandingan radial Slater vs Gaussian di sekitar r = 0 langsung memperlihatkan mengapa Gaussian datar tumpul sementara Slater memiliki puncak runcing tajam (cusp Kato). Latihan: rancang keterangan ringkas untuk kurva disosiasi H₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sampul buku ditangani terpisah oleh tim desain.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang kejelasan visual Bab 2, Bab 4, Bab 7, dan Bab 8. <strong>Sumber:</strong> Standar produksi buku teks ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan kurva energi H₂⁺ tanpa memberi label titik minimum R_e dan garis asimtotik −13,6 eV.</p>

  </details>

  <details>
  <summary><h3>D. Peta silang terhadap buku tetangga Fisika Kuantum</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan batas cakupan agar Blueprint Buku 18 tidak bertabrakan dengan Buku 17 (bergantung waktu), Buku 19 (WKB), maupun Buku 22 (numerik penuh).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca melanjutkan jalur belajar yang utuh dalam rumpun Fisika Kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Buku 17: transisi kuantum bergantung waktu, Aturan Emas Fermi, laser kuat.</li>

    <li>Buku 19: aproksimasi WKB, peluruhan alfa, fusi bintang, dan STM.</li>

    <li>Buku 22: komputasi numerik penuh, diskritisasi grid, dan solver penuh.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan penuh terhadap pernyataan Batas Cakupan pembuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rujuk Buku 22 untuk implementasi kode DFT/HF skala penuh.</li>

    <li>Rujuk Buku 19 untuk terowongan kuantum semiklasik.</li>

    <li>Pertahankan fokus Buku 18 pada prinsip Rayleigh-Ritz, analitik, helium, dan H₂.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan Roothaan-Hall pada Bab 10B sengaja dibatasi pada struktur aljabar FC = SCε sebagai jembatan konsep, bukan penurunan kode 1000 baris solver molekul poliatomik (milik Buku 22). Latihan: sebutkan batas tegas antara Buku 18 dan Buku 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Koherensi katalog seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh buku rumpun Metode Hampiran. <strong>Sumber:</strong> Katalog seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ulang panjang lebar algoritma Crank-Nicolson di dalam buku variasi.</p>

  </details>

  <details>
  <summary><h3>E. Peta evaluasi mandiri pembaca dan alur pemilihan metode</h3></summary>

  <p><strong>Catatan:</strong> Membantu pembaca memeriksa penguasaan mandiri atas tiga pilar buku: teorema Rayleigh-Ritz, optimasi parameter non-linier, dan matriks sekular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan setiap jenis persoalan mekanika kuantum ke teknik variasi paling efisien.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Cek pemahaman syarat kelayakan fungsi uji (batas, kontinuitas, dan normalisasi).</li>

    <li>Cek penguasaan Teorema Virial dan determinan sekular det(H − ES) = 0.</li>

    <li>Cek kemampuan menafsirkan batas atas energi dan energi korelasi pada He serta H₂.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_corr(X) = E_CBS + A · X⁻³ (X = nomor kardinal basis, mis. 2 untuk DZ, 3 untuk TZ, 4 untuk QZ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tinjau ulang seluruh contoh perhitungan Bab 2, Bab 5, Bab 7, dan Bab 8 tanpa melihat penyelesaian.</li>

    <li>Kerjakan latihan variasi sistem baru pada Bab 17 sebagai uji komprehensif.</li>

    <li>Bandingkan hasil analitik sendiri terhadap skrip verifikasi numerik Python Bab 11C.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai uji mandiri terakhir: jika potensial V(r) = −V₀ e^(−r/a) diberikan pada 3D, pembaca dapat segera memilih fungsi uji e^(−αr), menghitung ⟨T⟩ dan ⟨V⟩, dan menentukan ambang munculnya keadaan terikat. Latihan: cek kembali perbandingan akurasi STO-1G vs STO-3G pada Bab 9B.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap penerbitan akhir berada di luar cakupan blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 18. <strong>Sumber:</strong> Helgaker et al. (1997), J. Chem. Phys. 106, 9639 &amp; Szabo &amp; Ostlund (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewati uji Teorema Virial saat mengevaluasi hasil optimasi skala parameter baru.</p>

  </details>

  <details>
  <summary><h3>F. Rekapitulasi rumus kunci dan verifikasi dimensi cepat</h3></summary>

  <p><strong>Catatan:</strong> Menghadirkan lembar contekan rumus inti satu halaman untuk mempermudah pemeriksaan cepat saat penulisan naskah penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan seluruh persamaan puncak dari teorema dasar, skala Virial, helium, H₂⁺, hingga Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kuosien Rayleigh-Ritz, Teorema Virial 2⟨T⟩ = −k⟨V⟩, dan determinan sekular det(H − ES) = 0.</li>

    <li>Energi helium Z* = Z − 5/16, E_min = −(Z − 5/16)² E_h.</li>

    <li>Teorema produk Gaussian dan rumus energi bonding/antibonding H₂⁺.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh energi dinyatakan dalam Hartree (E_h) atau SI secara eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Cocokkan kembali setiap konstanta numerik terhadap nilai CODATA terbaru.</li>

    <li>Periksa tidak ada benturan simbol antara α (eksponen Slater) dan α (konstanta struktur halus).</li>

    <li>Arsipkan lembar rekapitulasi bersama draf pertama buku.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan hanya mengingat tiga ekspresi kunci—E(α) = α²⟨T⟩₁ + αᵏ⟨V⟩₁, E_He = −(Z−5/16)² E_h, dan det(H−ES) = 0—pembaca telah menguasai kerangka kerja utama seluruh buku ini. Latihan: cek dimensi setiap suku dalam persamaan sekular H − ES.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti penurunan lengkap tiap bab.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan produksi Blueprint Buku 18. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 8 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai simbol yang sama (misal α) untuk dua konstanta berbeda di dalam satu bab tanpa penjelasan.</p>

  </details>

</details>
