<h1>Diagram Feynman: Aturan dan Kalkulasi Scattering</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> Feynman diagrams untuk QED vertex; rule propagator dan vertex; loop diagrams; Wick&#x27;s theorem sekilas. TIDAK membahas renormalization (dibahas di Buku 39 (Fisika Kuantum)).</p>

<h2>Daftar Pustaka Utama</h2>

<ol>

  <li>Peskin, M. E., &amp; Schroeder, D. V. (1995/2018). <em>An Introduction to Quantum Field Theory</em>. CRC Press / Taylor &amp; Francis. ISBN 978-0-201-50397-5 / 978-0-367-32056-0. <a href="https://www.routledge.com/An-Introduction-To-Quantum-Field-Theory/Peskin-Schroeder/p/book/9780367320560">https://www.routledge.com/An-Introduction-To-Quantum-Field-Theory/Peskin-Schroeder/p/book/9780367320560</a></li>

  <li>Schwartz, M. D. (2014). <em>Quantum Field Theory and the Standard Model</em>. Cambridge University Press. ISBN 978-1-107-03473-0. <a href="https://www.cambridge.org/highereducation/books/quantum-field-theory-and-the-standard-model/A4CD66B998F2C696DCC75B984A7D5799">https://www.cambridge.org/highereducation/books/quantum-field-theory-and-the-standard-model/A4CD66B998F2C696DCC75B984A7D5799</a></li>

  <li>Lancaster, T., &amp; Blundell, S. J. (2014). <em>Quantum Field Theory for the Gifted Amateur</em>. Oxford University Press. ISBN 978-0-19-969933-9. <a href="https://global.oup.com/academic/product/quantum-field-theory-for-the-gifted-amateur-9780199699339">https://global.oup.com/academic/product/quantum-field-theory-for-the-gifted-amateur-9780199699339</a></li>

</ol>

<details>
<summary><h2>Bab 1: Gambaran Interaksi dan Ekspansi Matriks-S</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan transisi dari medan bebas Buku 35 menuju teori interaksi QED melalui operator evolusi waktu Dyson.</p>

  <details>
  <summary><h3>A. Gambaran interaksi Dirac (interaction picture)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan evolusi Hamiltonian bebas H_0 pada operator dari evolusi interaksi H_int pada keadaan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H = H_0 + H_int</li>
    <li>Operator berevolusi mengikuti H_0 seperti medan bebas</li>
    <li>Keadaan berevolusi mengikuti H_I(t) = e^(iH_0 t) H_int e^(-iH_0 t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gambaran interaksi adalah kerangka kerja ideal untuk teori gangguan QFT karena mempertahankan seluruh sifat propagator bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>iħ ∂|ψ_I(t)⟩/∂t = H_I(t) |ψ_I(t)⟩. Langkah: tulis medan ψ_I dan A_I dalam bentuk ekspansi mode bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk QED, H_int = e ∫ d³x ψ̄ γ^μ ψ A_μ. Latihan: Mengapa gambaran interaksi lebih praktis daripada Schrödinger? Kunci: Propagator tetap berupa propagator bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas renormalisasi (dibahas di Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Pijakan langsung deret Dyson di subbab B. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Interacting fields &amp; Dyson series); Schwartz (2014), Bab 6 (S-matrix &amp; LSZ).</p>

  </details>

  <details>
  <summary><h3>B. Deret Dyson dan operator pengurutan waktu T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan operator evolusi waktu U_I(t, t_0) = T exp[-i ∫ H_I(t&#x27;) dt&#x27;] sebagai deret pangkat kopling e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>T{A(t_1) B(t_2)} menempatkan waktu lebih akhir di sebelah kiri</li>
    <li>Orde ke-n memuat n buah interaksi H_I</li>
    <li>Basis sistematis perhitungan diagram orde demi orde</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret Dyson mengubah persamaan diferensial matriks-S menjadi penjumlahan eksponensial terurut waktu yang siap diterjemahkan ke diagram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>U = 1 + (-i)∫ dt_1 H_I(t_1) + ((-i)²/2!) ∫ dt_1 dt_2 T{H_I(t_1) H_I(t_2)} + … Langkah: identifikasi faktor 1/n! di orde n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kopling lemah QED (e²/4π ≈ 1/137), setiap dua tambahan simpul (1 orde α) mengecilkan amplitudo sekitar ~100×. Latihan: Apa fungsi simbol T dalam ekspansi Dyson? Kunci: Mengurutkan operator dari waktu terkecil (kanan) ke terbesar (kiri).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan gangguan untuk kopling kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan matriks-S di subbab C. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Interacting fields &amp; Dyson series); Schwartz (2014), Bab 6 (S-matrix &amp; LSZ).</p>

  </details>

  <details>
  <summary><h3>C. Definisi matriks-S dan amplitudo invarian M</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan bagian tak berinteraksi (identitas 1) dari bagian hamburan iT dalam elemen matriks S_fi = ⟨f|S|i⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>S = 1 + iT</li>
    <li>⟨f|iT|i⟩ = (2π)⁴ δ⁴(P_f - P_i) iM</li>
    <li>Fungsi delta menjamin kekekalan energi dan momentum 4D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo invarian M merangkum seluruh fisika hamburan murni yang langsung dikuadratkan untuk menghitung laju reaksi dan penampang lintang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S_fi = δ_fi + i(2π)⁴ δ⁴(Σp_i - Σp_f) M_fi. Langkah: pisahkan faktor delta sebelum mengevaluasi |M|².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika proses tidak mengalami interaksi, S = 1 dan M = 0. Latihan: Besaran fisika apa yang dijamin oleh faktor δ⁴(P_f - P_i)? Kunci: Kekekalan energi total dan momentum total.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi baku Peskin-Schroeder.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penampang lintang Bab 3. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Interacting fields &amp; Dyson series); Schwartz (2014), Bab 6 (S-matrix &amp; LSZ).</p>

  </details>

  <details>
  <summary><h3>D. Unitaritas matriks-S dan teorema optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat uniter S† S = 1 yang menjamin total probabilitas seluruh hasil reaksi sama dengan 100%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>S† S = 1 ⇒ -i(T - T†) = T† T</li>
    <li>Bagian imajiner amplitudo maju sebanding penampang lintang total</li>
    <li>σ_tot = (1/s) Im M(i → i)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema optik menghubungkan bagian imajiner diagram loop ke kuadrat amplitudo diagram pohon melalui hukum kekekalan probabilitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>2 Im M(i→i) = Σ_f ∫ dΠ_f |M(i→f)|². Langkah: periksa hubungan tanda imajiner pada energi ambang produksi partikel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Im M(i→i) &gt; 0, selalu ada saluran hamburan terbuka tempat partikel akhir bisa terdeteksi. Latihan: Apa konsekuensi fisik jika S† S ≠ 1? Kunci: Probabilitas total tidak kekal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan singkat tanpa aturan Cutkosky lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan loop Bab 15 ke kekekalan. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Interacting fields &amp; Dyson series); Schwartz (2014), Bab 6 (S-matrix &amp; LSZ).</p>

  </details>

  <details>
  <summary><h3>E. Lagrangian QED dan simpul interaksi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan L_QED = ψ̄(iγ^μ ∂_μ - m)ψ - (1/4)F_{μν} F^{μν} - e ψ̄ γ^μ ψ A_μ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku bebas Dirac (spin 1/2)</li>
    <li>Suku bebas Maxwell (spin 1)</li>
    <li>Satu-satunya suku interaksi: vertex -ie γ^μ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh keagungan elektrodinamika kuantum berasal dari satu simpul interaksi tiga kaki yang menghubungkan satu elektron masuk, satu keluar, dan satu foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L_int = -e ψ̄ γ^μ ψ A_μ. Langkah: konversi tanda -iL_int menjadi faktor vertex -ie γ^μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kekekalan muatan listrik otomatis dijamin karena setiap vertex memuat satu ψ̄ (keluar/positron) dan satu ψ (masuk/elektron). Latihan: Berapa banyak garis bertemu pada satu vertex QED dasar? Kunci: 3 garis (2 fermion, 1 foton).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi kuat QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh diagram QED Bab 6-14. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Interacting fields &amp; Dyson series); Schwartz (2014), Bab 6 (S-matrix &amp; LSZ).</p>

  </details>

  <details>
  <summary><h3>F. Batas cakupan menuju aturan Feynman bebas renormalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa buku ini fokus pada kalkulasi tree-level dan konsep loop tanpa masuk skema renormalisasi Buku 39.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan: Wick sekilas, propagator, vertex, e⁺e⁻→μ⁺μ⁻, Compton, Bhabha</li>
    <li>Renormalisasi UV dibahas tuntas di Buku 39</li>
    <li>Koreksi QED presisi (g-2, Lamb shift) dibahas di Buku 37</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan aturan kalkulasi diagram dari kerumitan renormalisasi UV memungkinkan penguasaan cepat mekanika perhitungan scattering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rute lanjut: Buku 36 (Diagram Feynman) → Buku 37 (QED &amp; α) → Buku 39 (Renormalisasi). Langkah: fokuskan ketelitian pada jejak matriks Dirac dan kinematika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh penampang lintang orde terendah (tree-level) sudah menghasilkan angka terhingga tanpa butuh renormalisasi. Latihan: Di buku mana renormalisasi dibahas lengkap? Kunci: Buku 39 (Fisika Kuantum).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Interacting fields &amp; Dyson series); Schwartz (2014), Bab 6 (S-matrix &amp; LSZ).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Medan Fermion Dirac dan Spinor (Ringkasan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum notasi matriks gamma, spinor u/v, dan relasi kelengkapan yang mutlak diperlukan dalam diagram Feynman QED.</p>

  <details>
  <summary><h3>A. Persamaan Dirac dan matriks gamma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan (iγ^μ ∂_μ - m)ψ = 0 serta aljabar Clifford {γ^μ, γ^ν} = 2 g^{μν}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat matriks 4×4: γ^0, γ^1, γ^2, γ^3</li>
    <li>Metrik Minkowski g^{μν} = diag(+1, -1, -1, -1)</li>
    <li>Notasi slash Feynman: p̸ = γ^μ p_μ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar Clifford memungkinkan penyederhanaan hasil kali berantai matriks gamma tanpa perlu menulis angka elemen matriks 4×4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p̸ p̸ = p² I_4. Langkah: hafalkan sifat (γ^0)² = +1 dan (γ^i)² = -1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk partikel bermassa m pada keadaan on-shell (p² = m²), berlaku p̸ p̸ = m². Latihan: Hitung trace dari matriks identitas Tr(I_4). Kunci: 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan operasional untuk QED.</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama perhitungan jejak Bab 7. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 3 (The Dirac Field); Schwartz (2014), Bab 10-11 (Spinors &amp; Dirac solutions).</p>

  </details>

  <details>
  <summary><h3>B. Solusi gelombang datar: spinor u(p) dan v(p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi spinor energi positif u^s(p) untuk elektron dan energi negatif v^s(p) untuk positron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(p̸ - m) u^s(p) = 0</li>
    <li>(p̸ + m) v^s(p) = 0</li>
    <li>Normalisasi relativistik ū^r(p) u^s(p) = 2m δ^{rs}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kaki fermion eksternal pada diagram Feynman diwakili oleh salah satu dari u, ū, v, atau v̄ bergantung pada status masuk/keluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ū = u† γ^0; v̄ = v† γ^0. Langkah: pastikan arah panah fermion kontinu dari ujung ke ujung rantai matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron masuk diwakili u(p); elektron keluar diwakili ū(p&#x27;). Latihan: Spinor apa yang mewakili positron keluar? Kunci: v(p&#x27;).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Peskin-Schroeder.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan aturan eksternal QED Bab 6. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 3 (The Dirac Field); Schwartz (2014), Bab 10-11 (Spinors &amp; Dirac solutions).</p>

  </details>

  <details>
  <summary><h3>C. Relasi kelengkapan spin (spin sums)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan Σ_s u^s(p) ū^s(p) = p̸ + m dan Σ_s v^s(p) v̄^s(p) = p̸ - m saat menghitung hamburan tak terpolarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Σ_s u_a(p) ū_b(p) = (p̸ + m)_{ab}</li>
    <li>Σ_s v_a(p) v̄_b(p) = (p̸ - m)_{ab}</li>
    <li>Mengubah kuadrat amplitudo menjadi jejak matriks (trace)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trik kelengkapan spin dari Casimir menghilangkan seluruh pekerjaan manual menghitung empat kombinasi spin secara terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Σ |ū A u&#x27;|² = Tr[(p̸+m) A (p̸&#x27;+m) Ā]. Langkah: gunakan Ā = γ^0 A† γ^0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas ultrarelativistik (m → 0), kedua rumus kelengkapan menyederhana menjadi p̸. Latihan: Apa nilai (γ^0 γ^μ† γ^0)? Kunci: γ^μ.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat paling kuat di QED tree-level.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung di Bab 8-12. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 3 (The Dirac Field); Schwartz (2014), Bab 10-11 (Spinors &amp; Dirac solutions).</p>

  </details>

  <details>
  <summary><h3>D. Konjugasi medan dan garis panah arus muatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan aturan penulisan panah di garis fermion selalu melacak arah aliran muatan (bukan selalu arah momentum).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elektron bergerak maju: panah searah momentum</li>
    <li>Positron bergerak maju: panah berlawanan momentum</li>
    <li>Total jumlah spinor berbar (ū/v̄) sama dengan tanpa bar (u/v)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membedakan arah panah aliran muatan dari arah momentum mencegah kesalahan tanda dalam diagram dengan positron atau loop fermion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam rantai matriks, baca dari KEPALA panah (kiri) ke EKOR panah (kanan). Langkah: selalu ikuti urutan panah saat mengalikan faktor vertex dan propagator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada anihilasi e⁺e⁻ → γγ, panah masuk dari elektron, melewati propagator fermion, lalu keluar menuju positron masuk. Latihan: Apakah muatan listrik selalu kekal di setiap vertex QED? Kunci: Ya (satu panah masuk, satu keluar).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan wajib penulisan amplitudo.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat urutan matriks 4×4. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 3 (The Dirac Field); Schwartz (2014), Bab 10-11 (Spinors &amp; Dirac solutions).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas trace matriks gamma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan lima identitas trace dasar yang cukup menyelesaikan 95% soal QED tree-level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tr(ganjil matriks γ) = 0</li>
    <li>Tr(γ^μ γ^ν) = 4 g^{μν}</li>
    <li>Tr(γ^μ γ^ν γ^ρ γ^σ) = 4(g^{μν}g^{ρσ} - g^{μρ}g^{νσ} + g^{μσ}g^{νρ})</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai sifat siklik trace dan ketiga identitas di atas memungkinkan evaluasi analitik eksak amplitudo hanya dalam beberapa baris aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontraksi metrik: γ^μ γ_μ = 4; γ^μ a̸ γ_μ = -2 a̸. Langkah: kontraksikan indeks kembar lebih dulu sebelum mengambil trace.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung Tr(a̸ b̸) = 4 (a · b). Latihan: Berapa nilai γ^μ γ^ν γ_μ? Kunci: -2 γ^ν.</p>

  <h4>Batas Cakupan</h4>
  <p>Keterampilan mekanis inti Bab 7-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 3 (The Dirac Field); Schwartz (2014), Bab 10-11 (Spinors &amp; Dirac solutions).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Penampang Lintang (Cross Section) dan Laju Peluruhan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan kuadrat amplitudo |M|² dengan besaran eksperimen terukur di akselerator, yaitu penampang lintang σ dan laju peluruhan Γ.</p>

  <details>
  <summary><h3>A. Definisi penampang lintang diferensial dσ/dΩ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dσ/dΩ dari |M|², faktor fluks awal, dan ruang fase dua partikel akhir (CM frame).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(dσ/dΩ)_CM = (1 / 64π² s) (|p_f| / |p_i|) |M|²</li>
    <li>Satuan alami GeV^-2 dikonversi ke barn/pb</li>
    <li>1 GeV^-2 = 0,3894 mb = 389,4 μb</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penampang lintang σ mengukur luas efektif sasaran bagi dua partikel bertumbukan untuk menghasilkan suatu reaksi tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk partikel bermassa sama atau m→0: (dσ/dΩ)_CM = |M|² / (64π² s). Langkah: integrasikan atas sudut ruang dΩ = d(cos θ) dφ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila √s = 100 GeV (s = 10^4 GeV²) dan |M|² = e⁴ ≈ 0,0084, maka skala dσ/dΩ ~ 1,3 × 10^-9 GeV^-2 ≈ 0,5 pb. Latihan: Konversikan 1 GeV^-2 ke mb. Kunci: 0,3894 mb.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi satuan alami ħ = c = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Standar seluruh perhitungan Bab 8-12. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Cross sections &amp; decay rates); Schwartz (2014), Bab 5 (Cross sections).</p>

  </details>

  <details>
  <summary><h3>B. Variabel Mandelstam s, t, dan u</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan tiga invarian Lorentz untuk hamburan 2 → 2: s = (p_1+p_2)², t = (p_1-p_3)², u = (p_1-p_4)².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>s = E_CM² (energi pusat massa kuadrat)</li>
    <li>t = -2 p²(1 - cos θ) untuk massa sama (transfer momentum)</li>
    <li>Identitas kekekalan: s + t + u = Σ m_i²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyatakan amplitudo dalam s, t, dan u memastikan hasil akhir langsung invarian Lorentz dan mudah diperiksa simetri persilangannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk partikel tak bermassa: s + t + u = 0; t = -(s/2)(1 - cos θ), u = -(s/2)(1 + cos θ). Langkah: uji selalu penjumlahan s+t+u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan ultrarelativistik di sudut θ = 90° (cos θ = 0), berlaku t = u = -s/2. Latihan: Hitung t pada θ = 180° (hamburan balik) bila √s = 10 GeV. Kunci: -100 GeV².</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci efisiensi aljabar QED.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan di Compton, Bhabha, dan Moller. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Cross sections &amp; decay rates); Schwartz (2014), Bab 5 (Cross sections).</p>

  </details>

  <details>
  <summary><h3>C. Rata-rata spin awal dan penjumlahan spin akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan pembagian jumlah keadaan spin awal saat menghitung reaksi tak terpolarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elektron/positron/foton: masing-masing 2 keadaan spin</li>
    <li>Hamburan 2 → 2 QED standar: bagi 4 (= 2 × 2)</li>
    <li>⟨|M|²⟩ = (1/4) Σ_{spin} |M|²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena berkas akselerator umumnya tak terpolarisasi, kita merata-ratakan seluruh konfigurasi spin awal dan menjumlahkan seluruh konfigurasi spin akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kalikan faktor 1/2 untuk tiap fermion atau foton di keadaan awal (bila tak terpolarisasi). Langkah: jangan pernah merata-ratakan spin akhir!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada e⁺e⁻ → μ⁺μ⁻, jumlahkan 16 kombinasi spin lalu bagi 4 untuk 2 fermion awal. Latihan: Berapa pembagi spin awal untuk hamburan Compton γ + e⁻ → γ + e⁻? Kunci: 4 (2 foton × 2 elektron).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah kesalahan faktor 2 atau 4.</p>

  <h4>Keterkaitan</h4>
  <p>Standar di seluruh perhitungan Bab 8-12. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Cross sections &amp; decay rates); Schwartz (2014), Bab 5 (Cross sections).</p>

  </details>

  <details>
  <summary><h3>D. Faktor simetri partikel identik di keadaan akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan faktor 1/n! dalam integrasi sudut ruang bila terdapat n partikel identik yang keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>e⁺e⁻ → γγ: dua foton identik ⇒ faktor 1/2</li>
    <li>e⁻e⁻ → e⁻e⁻ (Møller): dua elektron identik ⇒ faktor 1/2</li>
    <li>e⁺e⁻ → μ⁺μ⁻: tidak identik ⇒ faktor 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa faktor 1/2, integrasi penuh 0 sampai 4π akan menghitung konfigurasi yang persis sama sebanyak dua kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ_tot = (1/n!) ∫ (dσ/dΩ) dΩ. Langkah: cek apakah kedua partikel akhir berjenis identik sebelum mengintegralkan cos θ dari -1 hingga +1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada anihilasi e⁺e⁻ → γγ, dua foton tak terbedakan sehingga integral atas cos θ cukup dari 0 hingga 1 (atau 1/2 dari -1 ke 1). Latihan: Apakah e⁺e⁻ → e⁺e⁻ (Bhabha) butuh faktor 1/2? Kunci: Tidak (partikel berbeda: e⁺ dan e⁻).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan umum paling sering di ujian QFT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin angka σ_tot tepat. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Cross sections &amp; decay rates); Schwartz (2014), Bab 5 (Cross sections).</p>

  </details>

  <details>
  <summary><h3>E. Laju peluruhan dua badan Γ dan waktu hidup τ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Γ = (|p| / 8π M²) |M|² dan kaitannya dengan waktu hidup τ = ħ / Γ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk partikel diam bermassa M → 1 + 2</li>
    <li>Lebar peluruhan Γ berdimensi energi (GeV/MeV)</li>
    <li>τ(s) = 6,582 × 10^-25 / Γ(GeV)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu hidup partikel tak stabil berbanding terbalik terhadap total laju peluruhannya ke seluruh saluran yang diizinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Γ = (S / 8π M²) |p_f| ⟨|M|²⟩ (S faktor simetri). Langkah: konversi satuan Γ dari GeV ke detik memakai konstanta ħ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Boson Z memiliki lebar peluruhan total Γ_Z = 2,495 GeV ⇒ waktu hidup τ_Z = 2,64 × 10^-25 detik. Latihan: Jika suatu partikel punya Γ = 1,0 keV, berapa perkiraan waktu hidupnya? Kunci: 6,58 × 10^-19 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Siap masuk ke Teorema Wick Bab 4. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Cross sections &amp; decay rates); Schwartz (2014), Bab 5 (Cross sections).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pengurutan Normal dan Teorema Wick (Sekilas)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara sistematis mengubah hasil kali operator terurut waktu T{…} menjadi jumlahan suku terurut normal dan kontraksi propagator.</p>

  <details>
  <summary><h3>A. Definisi pengurutan normal :AB: untuk boson dan fermion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami penempatan seluruh operator kreasi di sebelah kiri operator anihilasi untuk menghapus kontribusi vakum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Boson: :a a†: = a† a (tanpa ubah tanda)</li>
    <li>Fermion: :b b†: = -b† b (berubah tanda negatif!)</li>
    <li>⟨0|:O:|0⟩ = 0 untuk semua operator berorde &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurutan normal langsung memastikan nilai harap vakum seluruh suku tanpa kontraksi bernilai tepat nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda minus muncul untuk setiap pertukaran dua operator fermionik. Langkah: hitung paritas permutasi saat mengurutkan fermion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fermion, ⟨0|:b_p b_p†:|0⟩ = ⟨0|-b_p† b_p|0⟩ = 0. Latihan: Apa nilai ⟨0|:a_1 a_2†:|0⟩ untuk boson? Kunci: 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan prasyarat teorema Wick.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan deret Dyson. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Wick's theorem); Schwartz (2014), Bab 7A (Normal ordering &amp; Wick's theorem).</p>

  </details>

  <details>
  <summary><h3>B. Konsep kontraksi dua operator sebagai propagator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan kontraksi X• Y• = T{XY} - :XY: = ⟨0|T{XY}|0⟩ sebagai propagator Feynman bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontraksi φ(x) dengan φ(y) → propagator skalar D_F(x-y)</li>
    <li>Kontraksi ψ(x) dengan ψ̄(y) → propagator Dirac S_F(x-y)</li>
    <li>Kontraksi A_μ(x) dengan A_ν(y) → propagator foton D_F^{μν}(x-y)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraksi adalah jembatan ajaib yang mengubah pasangan medan internal di ruang-waktu menjadi garis penghubung propagator di diagram Feynman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T{φ(x) φ(y)} = :φ(x) φ(y): + D_F(x-y). Langkah: identifikasi pasangan medan yang dikontraksikan (ψ hanya berkontraksi dengan ψ̄).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontraksi ψ(x) dengan ψ(y) bernilai tepat nol karena keduanya hanya memuat jenis operator yang salah untuk membentuk propagator. Latihan: Pasangan medan apa yang membentuk propagator foton? Kunci: A_μ(x) dan A_ν(y).</p>

  <h4>Batas Cakupan</h4>
  <p>Inti fisik teorema Wick.</p>

  <h4>Keterkaitan</h4>
  <p>Melahirkan aturan garis internal Bab 5. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Wick's theorem); Schwartz (2014), Bab 7A (Normal ordering &amp; Wick's theorem).</p>

  </details>

  <details>
  <summary><h3>C. Pernyataan umum teorema Wick untuk n medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas teorema Wick: T{φ_1…φ_n} = :φ_1…φ_n: + (semua kemungkinan kontraksi tunggal, ganda, penuh).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontraksi penuh memberi kontribusi vakum (disconnected bubbles)</li>
    <li>Kontraksi parsial dengan sisa medan tak terkontraksi memberi kaki eksternal</li>
    <li>Diperluas mudah ke QED dengan menjaga tanda minus fermion</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Wick adalah mesin otomatis yang menjamin tidak ada satu pun diagram yang terlewat saat menghitung amplitudo orde n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah total kontraksi penuh 2m medan skalar = (2m - 1)!!. Langkah: pisahkan diagram terhubung (connected) dari gelembung vakum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 4 medan skalar φ_1 φ_2 φ_3 φ_4, terdapat (4-1)!! = 3 cara kontraksi penuh: (12)(34), (13)(24), dan (14)(23). Latihan: Berapa cara kontraksi penuh untuk 6 medan? Kunci: 5×3×1 = 15 cara.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan ringkas sesuai batas cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar munculnya kanal s, t, dan u. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Wick's theorem); Schwartz (2014), Bab 7A (Normal ordering &amp; Wick's theorem).</p>

  </details>

  <details>
  <summary><h3>D. Gelembung vakum tak terhubung (disconnected diagrams)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan seluruh diagram tanpa kaki eksternal terfaktorisasi dan tepat saling menghapus dengan penyebut normalisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram vacuum bubbles melambangkan fluktuasi vakum tak teramati</li>
    <li>Tersusun eksponensial exp(Σ gelembung)</li>
    <li>Terhapus sempurna oleh faktor ⟨0|S|0⟩</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam perhitungan hamburan praktis, kita hanya perlu menggambar diagram terhubung yang memiliki kaki terikat ke partikel masuk dan keluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨f|S|i⟩ = (Σ diagram terhubung &amp; amputated). Langkah: buang seluruh loop tertutup terpisah tanpa kaki eksternal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah diagram Compton disertai satu gelembung vakum terpisah di sampingnya tidak menambah kontribusi baru terhadap penampang lintang. Latihan: Apakah gelembung vakum perlu dihitung saat mencari penampang lintang QED? Kunci: Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghapus kebingungan diagram berlebih.</p>

  <h4>Keterkaitan</h4>
  <p>Fokus ke diagram fisik. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Wick's theorem); Schwartz (2014), Bab 7A (Normal ordering &amp; Wick's theorem).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan tanda minus fermion dan loop tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat dua aturan tanda penting dari antikomutasi fermion: pertukaran dua kaki identik dan (-1) untuk tiap loop fermion tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran dua elektron akhir (Møller) memberi tanda relatif minus</li>
    <li>Tiap loop fermion tertutup mengalikan faktor (-1)</li>
    <li>Kontraksi berurutan wajib mengikuti arah panah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda relatif antara dua diagram (mis. t-channel vs u-channel pada Møller) akan mengubah total interferensi secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor tanda loop = (-1)^{N_fermion_loop}. Langkah: selalu beri label urutan indeks saat menghitung diagram lebih dari satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan Møller e⁻e⁻ → e⁻e⁻, amplitudo total adalah M_t - M_u (bukan ditambah!). Latihan: Berapa faktor tanda untuk satu loop vakum polarisasi elektron? Kunci: -1.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 (Wick sekilas).</p>

  <h4>Keterkaitan</h4>
  <p>Masuk ke daftar lengkap aturan Feynman Bab 5. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4 (Wick's theorem); Schwartz (2014), Bab 7A (Normal ordering &amp; Wick's theorem).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aturan Propagator, Vertex, dan Kaki Eksternal QED</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun resep lengkap aturan Feynman dalam ruang momentum untuk mengubah gambar diagram langsung menjadi rumus amplitudo iM.</p>

  <details>
  <summary><h3>A. Aturan kaki eksternal (masuk dan keluar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan enam kemungkinan partikel eksternal QED ke faktor gelombang datar (spinor dan vektor polarisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>e⁻ masuk: u^s(p); e⁻ keluar: ū^s(p)</li>
    <li>e⁺ masuk: v̄^s(p); e⁺ keluar: v^s(p)</li>
    <li>γ masuk: ε_μ(k); γ keluar: ε_μ*(k)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap garis yang menyentuh tepi luar diagram mewakili partikel nyata on-shell yang terdeteksi di eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konvensi indeks Lorentz: μ dipakai pada ε_μ dan cocok dengan indeks γ^μ di vertex tempat ia menempel. Langkah: cek jumlah indeks bebas hasil akhir harus nol (skalar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foton keluar berindeks μ dikontraksikan dengan simpul -ie γ^μ menghasilkan suku -ie ε_μ* γ^μ. Latihan: Faktor apa untuk positron masuk? Kunci: v̄^s(p).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel wajib hafalan QED.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai di setiap soal Bab 7-12. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4-5 (Feynman rules for QED); Schwartz (2014), Bab 7 &amp; 13 (QED Feynman rules).</p>

  </details>

  <details>
  <summary><h3>B. Aturan propagator internal (fermion dan foton)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan propagator fermion Dirac i(p̸+m)/(p²-m²+iε) dan propagator foton -ig_{μν}/(k²+iε).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagator fermion: garis panah internal membawa momentum p</li>
    <li>Propagator foton: garis bergelombang internal membawa momentum k</li>
    <li>Arah momentum internal ditentukan oleh kekekalan 4-momentum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis internal melambangkan partikel virtual off-shell (p² ≠ m² atau k² ≠ 0) yang menjadi perantara gaya elektromagnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S_F(p) = i(p̸ + m) / (p² - m² + iε); D_F^{μν}(k) = -i g^{μν} / (k² + iε) (gauge Feynman). Langkah: perhatikan ketelitian tanda minus di propagator foton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan Coulomb t &lt; 0, penyebut propagator foton menjadi 1/t yang memunculkan hukum 1/sin⁴(θ/2) Rutherford! Latihan: Mengapa propagator memiliki +iε? Kunci: Menjaga kausalitas kutub (Buku 35).</p>

  <h4>Batas Cakupan</h4>
  <p>Pilar utama ruang momentum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Buku 35 ke QED. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4-5 (Feynman rules for QED); Schwartz (2014), Bab 7 &amp; 13 (QED Feynman rules).</p>

  </details>

  <details>
  <summary><h3>C. Aturan simpul interaksi (vertex) QED</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan faktor -ie γ^μ pada setiap titik pertemuan dua garis fermion dan satu garis foton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya ada satu jenis vertex dalam QED</li>
    <li>Nilai e = √(4π α) ≈ 0,3028 (dalam satuan alami Heaviside-Lorentz)</li>
    <li>Membawa indeks Lorentz μ yang terhubung ke garis foton</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesederhanaan QED tercermin dari hanya satu aturan vertex; kompleksitas fisika muncul saat menggabungkan beberapa vertex sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor vertex = -ie γ^μ (tanpa i ekstra lain). Langkah: jumlahkan pangkat e dari seluruh vertex untuk mengetahui orde diagram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap diagram QED tree-level 2 → 2 memuat tepat 2 vertex sehingga |M|² sebanding dengan e⁴ = (4πα)² ≈ 16π² α². Latihan: Berapa nilai orde α untuk diagram dengan 4 vertex? Kunci: O(α²) pada |M|² (atau O(α) relatif terhadap tree-level).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Peskin-Schroeder.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar hitung seluruh proses dasar. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4-5 (Feynman rules for QED); Schwartz (2014), Bab 7 &amp; 13 (QED Feynman rules).</p>

  </details>

  <details>
  <summary><h3>D. Kekekalan 4-momentum dan integral loop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan δ⁴ pada tiap vertex dan mengintegralkan ∫ d⁴l / (2π)⁴ untuk setiap momentum loop l yang tak terkunci.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah momentum masuk = jumlah momentum keluar di tiap vertex</li>
    <li>Diagram pohon (tree-level): tidak ada integral loop</li>
    <li>Diagram 1-loop: tepat 1 buah integral ∫ d⁴l / (2π)⁴</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi momentum bebas l adalah sumber seluruh koreksi radiatif sekaligus munculnya divergensi ultraviolet yang kelak direnormalisasi di Buku 39.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L = I - V + 1 (jumlah loop dari garis internal I dan vertex V). Langkah: selalu periksa bahwa total 4-momentum eksternal kekal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diagram koreksi vertex 1-loop memiliki I = 3 garis internal dan V = 3 vertex sehingga L = 3 - 3 + 1 = 1 loop. Latihan: Berapa banyak integral loop pada diagram pohon e⁺e⁻ → μ⁺μ⁻ (I=1, V=2)? Kunci: 0 loop.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan topologi diagram.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 15. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4-5 (Feynman rules for QED); Schwartz (2014), Bab 7 &amp; 13 (QED Feynman rules).</p>

  </details>

  <details>
  <summary><h3>E. Alur sistematis 5 langkah menulis iM dari gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum urutan pasti: gambar semua diagram → beri momentum → ikuti panah dari kanan ke kiri → tulis faktor → beri tanda relatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Gambar seluruh topologi terhubung pada orde e^n</li>
    <li>2. Tetapkan arah panah dan label 4-momentum kekal</li>
    <li>3. Tulis rantai spinor berlawanan arah panah</li>
    <li>4. Masukkan propagator &amp; vertex</li>
    <li>5. Evaluasi faktor tanda (-1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengikuti lima langkah baku ini hampir sepenuhnya menghilangkan kesalahan urutan matriks atau indeks Lorentz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca: [ū / v̄] (vertex) (propagator) (vertex) [u / v]. Langkah: pastikan jumlah indeks μ, ν berpasangan atas-bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk e⁺e⁻ → μ⁺μ⁻, rantai muon dan elektron terpisah oleh 1 propagator foton virtual berindeks μ dan ν. Latihan: Apakah matriks γ^μ pada rantai elektron boleh langsung dikalikan dengan γ_ν pada rantai muon? Kunci: Tidak (keduanya ruang spinor terpisah).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipraktikkan mulai Bab 6. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 4-5 (Feynman rules for QED); Schwartz (2014), Bab 7 &amp; 13 (QED Feynman rules).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Klasifikasi Topologi: Kanal s, t, dan u</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tiga pola pertukaran dasar untuk proses hamburan 2 → 2 beserta hubungan simetri persilangannya.</p>

  <details>
  <summary><h3>A. Kanal s (annihilation / time-like)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan dua partikel bergabung menjadi satu partikel virtual pembawa energi total s = (p_1+p_2)² &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: e⁺e⁻ → μ⁺μ⁻</li>
    <li>Foton virtual bersifat time-like (k² = s &gt; 0)</li>
    <li>Menghasilkan puncak resonansi tajam saat s ≈ M² (bila ada boson bermassa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kanal s menggambarkan proses anihilasi pasangan menjadi energi murni yang kemudian melahirkan pasangan partikel baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>k = p_1 + p_2 ⇒ k² = s. Langkah: substitusi s di penyebut propagator foton (-ig_{μν}/s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penumbuk LEP, penampang lintang e⁺e⁻ → μ⁺μ⁻ melonjak jutaan kali tepat di √s = 91,2 GeV (massa boson Z). Latihan: Berapa tanda k² pada kanal s? Kunci: Positif (time-like).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep sentral fisika akselerator.</p>

  <h4>Keterkaitan</h4>
  <p>Dihitung penuh pada Bab 7. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Elementary QED processes &amp; crossing); Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>B. Kanal t (scattering / space-like)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan dua partikel saling menukar foton virtual dengan transfer momentum kuadrat t = (p_1-p_3)² &lt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: e⁻μ⁻ → e⁻μ⁻, Møller, dan Bhabha</li>
    <li>Foton virtual bersifat space-like (t &lt; 0)</li>
    <li>Singularitas tajam di sudut kecil θ → 0 (t → 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kanal t mewakili gaya tolak atau tarik klasik antara dua muatan yang saling melintas dan membelokkan lintasan satu sama lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t = -(s/2)(1 - cos θ) untuk massa nol. Langkah: perhatikan t → 0 saat θ → 0 menimbulkan divergensi maju Rutherford.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hamburan Rutherford elektron oleh inti berat didominasi sepenuhnya oleh kanal t berbanding terbalik 1/t². Latihan: Berapa sudut hamburan ketika t = 0? Kunci: θ = 0° (tanpa belokan).</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar Bab 8-10.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke batas klasik Coulomb. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Elementary QED processes &amp; crossing); Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>C. Kanal u (crossed scattering)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan pertukaran identitas kedua partikel keluar atau penempatan silang garis pada Compton dan Møller.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>u = (p_1 - p_4)² &lt; 0</li>
    <li>Wajib disertakan bersama kanal t pada Møller e⁻e⁻ → e⁻e⁻</li>
    <li>Muncul pula pada hamburan Compton (u-channel fermion)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kanal u menjaga simetri penuh mekanika kuantum ketika dua partikel identik tidak dapat dibedakan siapa yang menghambur ke mana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada e⁻e⁻ → e⁻e⁻: M_tot = M_t - M_u. Langkah: tukar label p_3 ↔ p_4 pada M_t untuk langsung mendapatkan M_u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat θ = 90° pada hamburan Møller, kanal t dan kanal u bernilai sama kuat (t = u = -s/2) dan saling berinterferensi kuat. Latihan: Proses mana yang memiliki kanal s DAN kanal t? Kunci: Bhabha (e⁺e⁻ → e⁺e⁻).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat penting bagi simetri silang.</p>

  <h4>Keterkaitan</h4>
  <p>Memangkas setengah kerja aljabar. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Elementary QED processes &amp; crossing); Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>D. Prinsip simetri silang (crossing symmetry)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah amplitudo satu proses menjadi proses lain hanya dengan menukar variabel Mandelstam s ↔ t ↔ u.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>e⁺e⁻ → μ⁺μ⁻ (s) ditukar ke e⁻μ⁻ → e⁻μ⁻ (t)</li>
    <li>Anihilasi pasangan e⁺e⁻ → γγ ditukar ke Compton e⁻γ → e⁻γ</li>
    <li>Dapat diuji langsung dari batas fisik positif |M|²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri silang adalah keajaiban analitik QFT yang menghubungkan reaksi berbeda secara mutlak melalui satu fungsi aljabar tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar: (p_masuk) ↔ (-p_keluar). Langkah: perhatikan tanda minus ekstra bila memindahkan satu garis fermion melintasi batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti (s, t, u) → (t, s, u) pada ⟨|M|²⟩(e⁺e⁻→μ⁺μ⁻) = 2e⁴(t²+u²)/s² langsung memberi e⁻μ⁻→e⁻μ⁻ = 2e⁴(s²+u²)/t²! Latihan: Tukar variabel mana yang mengubah Møller (t,u) ke Bhabha (s,t)? Kunci: Tukar u ↔ s.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat verifikasi ampuh di Bab 7-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat waktu hitung drastis. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Elementary QED processes &amp; crossing); Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>E. Matriks ringkas jumlah diagram tree-level QED</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum berapa dan jenis kanal diagram apa saja yang muncul pada lima proses klasik QED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>e⁺e⁻ → μ⁺μ⁻: 1 diagram (s)</li>
    <li>e⁻μ⁻ → e⁻μ⁻: 1 diagram (t)</li>
    <li>Møller: 2 (t, u); Bhabha: 2 (s, t); Compton: 2 (s, u)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali peta topologi ini di depan mata memastikan tidak ada satu pun diagram terlewat saat memulai evaluasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu: apakah kedua partikel akhir identik atau ada pasangan partikel-antipartikel sejenis di awal dan akhir. Langkah: gambar semua kanal sebelum menulis satu huruf pun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada e⁺e⁻ → μ⁺μ⁻ hanya 1 diagram karena elektron dan muon berbeda rasa (flavor), sedangkan pada Bhabha e⁺e⁻ → e⁺e⁻ ada tambahan kanal s. Latihan: Berapa diagram pohon pada hamburan Compton? Kunci: 2 diagram (s dan u).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Memasuki kalkulasi penuh pertama Bab 7. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Elementary QED processes &amp; crossing); Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kalkulasi Lengkap: e+e- → μ+μ- (Kanal s)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perhitungan menyeluruh langkah demi langkah dari aturan Feynman hingga σ_tot = 4πα² / (3s).</p>

  <details>
  <summary><h3>A. Menulis amplitudo iM dari diagram tunggal kanal s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan hasil kali dua arus fermion yang dihubungkan propagator foton virtual -ig_{μν}/s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>iM = [v̄(p_2)(-ieγ^μ)u(p_1)] (-ig_{μν}/s) [ū(p_3)(-ieγ^ν)v(p_4)]</li>
    <li>Sederhanakan tanda: (-i)(-i)(-i) = +i</li>
    <li>M = -(e²/s) [v̄_2 γ^μ u_1] [ū_3 γ_μ v_4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ini adalah perhitungan paling bersih dan paling terkenal dalam QFT yang menjadi gerbang menuju seluruh kalkulasi penampang lintang QED.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>s = (p_1 + p_2)² = (p_3 + p_4)². Langkah: pisahkan jejak ruang elektron dan ruang muon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Periksa dimensi [M] = 1 (tak berdimensi) karena e² tak berdimensi, spinor berdimensi M^(1/2), dan propagator M^-2. Latihan: Berapa jumlah spinor pada amplitudo iM? Kunci: 4 spinor (2 elektron, 2 muon).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ultrarelativistik m_e &lt;&lt; m_μ &lt;&lt; √s.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah pertama menuju σ_tot. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (e⁺e⁻ → μ⁺μ⁻); Schwartz (2014), Bab 5 (e⁺e⁻ → μ⁺μ⁻).</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi trace ruang elektron dan muon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah ⟨|M|²⟩ menjadi hasil kali dua trace empat matriks gamma L^{μν} dan M_{μν}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L^{μν} = Tr[p̸_2 γ^μ p̸_1 γ^ν] = 4(p_2^μ p_1^ν + p_2^ν p_1^μ - (p_1·p_2)g^{μν})</li>
    <li>M_{μν} serupa untuk p_3 dan p_4</li>
    <li>Faktor rata-rata spin awal 1/4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat simetris kedua tensor L^{μν} dan M_{μν} memangkas separuh pekerjaan aljabar kontraksi indeks Lorentz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨|M|²⟩ = (e⁴ / 4 s²) L^{μν} M_{μν}. Langkah: abaikan massa elektron di awal (m_e → 0) agar trace sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontraksi L^{μν} M_{μν} dalam batas m→0 menghasilkan 32 [(p_1·p_3)(p_2·p_4) + (p_1·p_4)(p_2·p_3)]. Latihan: Mengapa trace suku ganjil m_e tidak muncul? Kunci: Trace dari jumlah ganjil matriks gamma tepat nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Jantung teknik jejak Feynman.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali di semua bab berikutnya. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (e⁺e⁻ → μ⁺μ⁻); Schwartz (2014), Bab 5 (e⁺e⁻ → μ⁺μ⁻).</p>

  </details>

  <details>
  <summary><h3>C. Substitusi kinematika Mandelstam dan sudut θ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan hasil kontraksi ke bentuk ringkas ⟨|M|²⟩ = 2 e⁴ (t² + u²) / s² = e⁴ (1 + cos²θ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p_1·p_3 = p_2·p_4 = -t/2 = (s/4)(1 - cos θ)</li>
    <li>p_1·p_4 = p_2·p_3 = -u/2 = (s/4)(1 + cos θ)</li>
    <li>(t² + u²) / s² = (1 + cos²θ) / 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi sudut khas (1 + cos²θ) adalah tanda tangan universal produksi pasangan fermion spin-1/2 melalui foton virtual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨|M|²⟩ = e⁴ (1 + cos²θ) (untuk m_μ → 0). Langkah: substitusi ke rumus dσ/dΩ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di θ = 0° dan 180° (maju-mundur), amplitudo dua kali lebih besar daripada di θ = 90° (tegak lurus). Latihan: Berapa rasio dσ/dΩ di θ=0° dibanding θ=90°? Kunci: 2:1.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbukti persis pada detektor LEP/SLAC.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti eksperimental spin 1/2 muon. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (e⁺e⁻ → μ⁺μ⁻); Schwartz (2014), Bab 5 (e⁺e⁻ → μ⁺μ⁻).</p>

  </details>

  <details>
  <summary><h3>D. Integrasi sudut ruang dan rumus σ_tot = 4πα²/(3s)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan dσ/dΩ = (α²/4s)(1 + cos²θ) atas seluruh sudut ruang untuk memperoleh penampang lintang total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>∫_{-1}^{1} (1 + cos²θ) d(cos θ) = 8/3</li>
    <li>Kalikan 2π dari integral φ</li>
    <li>σ_tot = 4π α² / (3 s) = 86,8 nb / E_CM²(GeV²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus sederhana 4πα²/(3s) adalah salah satu angka terpenting dalam seluruh fisika partikel eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ(nb) ≈ 86,8 / s(GeV²). Langkah: periksa penurunan tajam penampang lintang sebanding 1/E_CM².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada √s = 10 GeV (s = 100 GeV²), σ_tot ≈ 0,868 nb. Pada √s = 100 GeV, turun 100× menjadi 8,68 pb. Latihan: Hitung σ_tot pada √s = 20 GeV. Kunci: 0,217 nb (217 pb).</p>

  <h4>Batas Cakupan</h4>
  <p>Patokan dasar rasio R QCD!</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh eksperimen kolider. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (e⁺e⁻ → μ⁺μ⁻); Schwartz (2014), Bab 5 (e⁺e⁻ → μ⁺μ⁻).</p>

  </details>

  <details>
  <summary><h3>E. Koreksi massa muon di dekat ambang produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan suku massa m_μ ≠ 0 untuk melihat perilaku penampang lintang tepat saat √s → 2 m_μ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>σ = (4πα²/3s) √(1 - 4m_μ²/s) (1 + 2m_μ²/s)</li>
    <li>Menuju nol saat energi pas 2 m_μ = 211,3 MeV</li>
    <li>Mengembalikan 4πα²/(3s) saat s &gt;&gt; m_μ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor ruang fase √(1 - 4m²/s) menjaga proses tetap mustahil secara energi di bawah ambang produksi dua muon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang energi minimum: E_CM = 2 m_μ c² = 211,3 MeV. Langkah: evaluasi rasio r = 4m_μ²/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat s = 8 m_μ² (r = 0,5), faktor koreksi menjadi √0,5 × 1,25 = 0,884 dibanding kasus tanpa massa. Latihan: Apa nilai σ saat √s &lt; 211,3 MeV? Kunci: Tepat nol (terlarang secara kinematik).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Lanjut ke proses kanal t di Bab 8. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (e⁺e⁻ → μ⁺μ⁻); Schwartz (2014), Bab 5 (e⁺e⁻ → μ⁺μ⁻).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hamburan e-μ- → e-μ- dan Batas Rutherford</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan simetri silang pada hasil Bab 7 untuk mendapatkan penampang lintang hamburan dua fermion berbeda.</p>

  <details>
  <summary><h3>A. Simetri silang dari e+e- → μ+μ- ke e-μ- → e-μ-</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menukar variabel s ↔ t pada ⟨|M|²⟩ Bab 7 untuk langsung memperoleh ⟨|M|²⟩ = 2 e⁴ (s² + u²) / t².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak perlu mengulang trace dari awal</li>
    <li>Hasil exact: 2 e⁴ (s² + u²) / t²</li>
    <li>Penyebut t² memicu puncak besar pada sudut kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri silang menunjukkan kekuatan matematis QFT: dua proses yang tampak sangat berbeda ternyata berasal dari satu fungsi yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨|M|²⟩ = 2 e⁴ [4 + (1 + cos θ)²] / (1 - cos θ)² (batas massa nol). Langkah: verifikasi penyebut saat θ → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = 90° (t = u = -s/2), ⟨|M|²⟩ = 2e⁴(s² + s²/4)/(s²/4) = 10 e⁴. Latihan: Apa arti fisika θ → 0 menghasilkan |M|² → ∞? Kunci: Jangkauan gaya Coulomb tak terhingga (foton tak bermassa).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan Bab 7 dan 8.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti efisiensi variabel Mandelstam. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Crossing &amp; Rutherford/Mott); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan hamburan Mott (elektron ultrarelativistik pada inti diam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi batas target muon sangat berat (m_μ &gt;&gt; E_e) untuk mendapatkan rumus hamburan Mott.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dσ/dΩ = (Z² α² / 4 E² sin⁴(θ/2)) [1 - β² sin²(θ/2)]</li>
    <li>Suku (1 - β² sin²(θ/2)) menekan hamburan balik 180°</li>
    <li>Akibat kekekalan helisitas elektron spin-1/2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada energi sangat tinggi (β → 1), faktor cos²(θ/2) melenyapkan hamburan tepat ke belakang 180° karena melanggar kekekalan momentum sudut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk β ≈ 1: dσ/dΩ = (Z² α² / 4 E² sin⁴(θ/2)) cos²(θ/2). Langkah: periksa θ = 180° ⇒ cos²(90°) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan sudut kecil (θ &lt;&lt; 1), cos²(θ/2) ≈ 1 sehingga kembali persis ke rumus klasik Rutherford. Latihan: Mengapa hamburan balik 180° dilarang bagi elektron tak bermassa? Kunci: Helisitas kekal sehingga spin harus berbalik, melanggar kekekalan J_z.</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan efek spin 1/2 secara langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai memetakan ukuran inti atom. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Crossing &amp; Rutherford/Mott); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>C. Pemulihan hukum klasik Rutherford (β &lt;&lt; 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa batas energi non-relativistik e⁻μ⁻ → e⁻μ⁻ tepat mengembalikan dσ/dΩ = α² / (16 E_k² sin⁴(θ/2)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada v &lt;&lt; c: s ≈ (m_e + M)², |t| = 4 p² sin²(θ/2)</li>
    <li>Faktor cos²(θ/2) mendekati 1</li>
    <li>Tidak bergantung pada tanda muatan (+ atau -)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji batas klasik Rutherford memverifikasi seluruh konstanta 2, π, dan e⁴ pada aturan Feynman QED.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dσ/dΩ = (Z α / 4 E_k)² / sin⁴(θ/2). Langkah: gunakan E_k = p²/(2m) non-relativistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada α = 1/137, Z = 1, dan E_k = 1,0 MeV di θ = 60° (sin(30°)=0,5), dσ/dΩ ≈ 2,1 × 10^-29 m²/sr. Latihan: Jika energi kinetik dinaikkan 2×, berapa kali kecil penampang lintangnya? Kunci: 4× lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas korespondensi klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Jaminan keabsahan mekanika QED. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Crossing &amp; Rutherford/Mott); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa penampang lintang total divergen maju</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arti fisis divergensi ∫ dσ/dΩ saat θ_min → 0 dan peran efek perisai (screening) atom di dunia nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral 1/sin⁴(θ/2) divergen di θ = 0</li>
    <li>Parameter impak b → ∞ tetap membelokkan partikel bermuatan</li>
    <li>Dalam materi nyata, elektron atom memotong gaya di jarak ~a_0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi inframerah sudut kecil bukanlah kegagalan teori, melainkan cerminan fakta bahwa potensi 1/r Coulomb memiliki jangkauan tak terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Potensial Yukawa terperisai e^(-r/a)/r mengganti t → t - μ² sehingga menghilangkan kutub di t = 0. Langkah: gunakan sudut potong minimum θ_min sesuai ukuran detektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Detektor akselerator tidak pernah diletakkan tepat di sumbu berkas (θ = 0°), melainkan mulai dari θ_min ~10-50 mrad. Latihan: Apa penyebab fisis divergensi sudut kecil pada hamburan Coulomb? Kunci: Jangkauan tak hingga foton tak bermassa.</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan mental ke divergensi IR.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga intuisi fisis tetap tajam. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Crossing &amp; Rutherford/Mott); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan kanal s vs kanal t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan perilaku energi dan sudut antara e⁺e⁻→μ⁺μ⁻ dan e⁻μ⁻→e⁻μ⁻.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kanal s: halus di semua sudut (1+cos²θ), σ_tot terhingga</li>
    <li>Kanal t: tajam di sudut depan (1/sin⁴(θ/2)), σ_tot divergen</li>
    <li>Keduanya berbagi nilai yang sama di simetri silang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola perbandingan ini memandu pembaca membaca cepat setiap hasil detektor hamburan berenergi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu: adakah kutub 1/t² di diagram? Jika ya, hamburan pasti didominasi sudut kecil. Langkah: pastikan tidak membandingkan σ_tot t-channel tanpa menyebutkan θ_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi collider yang sama, laju peristiwa sudut kecil t-channel jauh melampaui laju anihilasi s-channel. Latihan: Kanal mana yang memiliki distribusi sudut (1 + cos²θ)? Kunci: Kanal s.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Lanjut ke Møller dan Bhabha. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Crossing &amp; Rutherford/Mott); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Hamburan Møller (e-e-) dan Bhabha (e+e-)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas proses dua diagram dengan interferensi kuantum langsung antara dua kanal berbeda.</p>

  <details>
  <summary><h3>A. Dua diagram kanal t dan u pada hamburan Møller</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan amplitudo total M = M_t - M_u lengkap dengan tanda minus relatif dari prinsip Pauli elektron identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>M_t menukar foton virtual dengan t = (p_1-p_3)²</li>
    <li>M_u menukar identitas dua elektron keluar dengan u = (p_1-p_4)²</li>
    <li>Tanda minus wajib akibat antikomutasi fermion</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hamburan Møller adalah uji langsung interferensi kuantum dua amplitudo identitas fermion pada energi relativistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨|M|²⟩ = 2 e⁴ [(s²+u²)/t² + (s²+t²)/u² + 2s²/(tu)]. Langkah: periksa simetri mutlak bila t ↔ u ditukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suku interferensi silang +2s²/(tu) selalu bernilai positif karena kedua t dan u negatif! Latihan: Mengapa ada tanda minus antara M_t dan M_u? Kunci: Prinsip larangan Pauli / antikomutasi dua fermion identik akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Model klasik 2-diagram interferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi silang rumus t ↔ u. Sumber rujukan: Lancaster &amp; Blundell (2014), Bagian IX (QED scattering cross sections); Peskin &amp; Schroeder (1995/2018), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Distribusi sudut simetris Møller</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan penampang lintang Møller ke variabel θ pusat massa dan menunjukkan simetri cermin di θ = 90°.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(dσ/dΩ)_CM = (α² / 2s) [(3 + cos²θ)² / sin⁴θ]</li>
    <li>Minimum tepat di θ = 90° (cos θ = 0)</li>
    <li>Divergen di θ = 0° DAN θ = 180°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena dua elektron akhir identik, hamburan ke sudut 180° (u → 0) tidak terbedakan dari hamburan lurus 0° (t → 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada θ = 90°: (3)² / 1⁴ = 9. Langkah: selalu bagi faktor simetri 1/2 bila mengintegralkan di seluruh ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai dσ/dΩ di θ = 90° adalah 9 α² / (2s), tepat sembilan kali lebih besar daripada skala dasar α²/2s. Latihan: Di sudut mana dσ/dΩ Møller mencapai nilai minimum? Kunci: θ = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Teruji di eksperimen SLAC E158.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh penting faktor simetri. Sumber rujukan: Lancaster &amp; Blundell (2014), Bagian IX (QED scattering cross sections); Peskin &amp; Schroeder (1995/2018), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Dua diagram kanal s dan t pada hamburan Bhabha</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan amplitudo total e⁺e⁻ → e⁺e⁻ sebagai selisih kanal t (hamburan) dan kanal s (anihilasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kanal t: dominan pada sudut kecil θ → 0</li>
    <li>Kanal s: menjadi penting pada sudut besar θ ~ 90°-180°</li>
    <li>Tidak ada faktor simetri 1/2 (e⁺ ≠ e⁻)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hamburan Bhabha sudut kecil merupakan alat pengukur luminositas baku di hampir seluruh akselerator penumbuk e⁺e⁻ di dunia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨|M|²⟩ = 2 e⁴ [(s²+u²)/t² + (t²+u²)/s² + 2u²/(st)]. Langkah: cek simetri silang u ↔ s dari rumus Møller.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sudut kecil (θ &lt; 5°), suku kanal t ∝ 1/θ⁴ mendominasi mutlak sehingga dapat dihitung dengan akurasi &lt; 0,1% untuk kalibrasi luminositas. Latihan: Apakah Bhabha memerlukan faktor simetri 1/2? Kunci: Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat ukur luminositas akselerator.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan vital Bab 6D. Sumber rujukan: Lancaster &amp; Blundell (2014), Bagian IX (QED scattering cross sections); Peskin &amp; Schroeder (1995/2018), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan puncak sudut Bhabha vs Møller</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketiadaan puncak balik di θ = 180° pada Bhabha terhadap simetri penuh Møller.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Møller divergen di 0° dan 180° (t=0 dan u=0)</li>
    <li>Bhabha hanya divergen di 0° (t=0), berhingga di 180°</li>
    <li>Keduanya berbagi suku interferensi silang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan drastis perilaku sudut 180° langsung membedakan hamburan partikel identik dari pasangan partikel-antipartikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Bhabha θ = 180°: t = -s, u = 0 ⇒ hanya tersisa suku 2e⁴(1 + 1) = 4e⁴. Langkah: substitusikan nilai t dan u pada kedua rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Detektor e⁺e⁻ melihat sangat banyak peristiwa ke depan (sudut kecil) tetapi sedikit sekali yang memantul tepat balik ke belakang. Latihan: Di antara Møller dan Bhabha, mana yang simetris terhadap θ = 90°? Kunci: Møller.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembandingan langsung dua proses kembar.</p>

  <h4>Keterkaitan</h4>
  <p>Menajamkan intuisi kanal. Sumber rujukan: Lancaster &amp; Blundell (2014), Bagian IX (QED scattering cross sections); Peskin &amp; Schroeder (1995/2018), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan uji presisi luminositas Bhabha</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan formula L = N_event / (σ_Bhabha × Δt) yang dipakai menentukan jumlah tabrakan di collider.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju peristiwa R = L · σ</li>
    <li>Hamburan Bhabha dihitung sangat presisi dalam QED</li>
    <li>Dipakai menormalisasi seluruh penemuan partikel baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa kalibrasi luminositas Bhabha yang terpercaya, tidak ada satu pun penampang lintang partikel baru (seperti Higgs atau Z) yang dapat diukur akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L = R_Bhabha / σ_Bhabha. Langkah: tempatkan detektor luminositas presisi tinggi di sudut depan sempit (~2-5°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika σ_Bhabha dalam sudut detektor adalah 100 nb dan teramati 1000 peristiwa per detik, luminositas collider L = 10^34 cm^-2 s^-1. Latihan: Jika luminositas naik 2×, berapa laju peristiwa reaksi baru? Kunci: Naik 2×.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Lanjut ke proses foton eksternal: Compton. Sumber rujukan: Lancaster &amp; Blundell (2014), Bagian IX (QED scattering cross sections); Peskin &amp; Schroeder (1995/2018), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Hamburan Compton (e-γ → e-γ) dan Klein-Nishina</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas interaksi langsung foton nyata dan elektron melalui kanal s dan u hingga lahirnya rumus Klein-Nishina.</p>

  <details>
  <summary><h3>A. Dua diagram kanal s dan u pada hamburan Compton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan amplitudo jumlah dua diagram dengan satu propagator elektron virtual (p+k) dan (p-k&#x27;).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kanal s: menyerap foton awal lalu memancarkan foton akhir</li>
    <li>Kanal u: memancarkan foton akhir lebih dulu lalu menyerap foton awal</li>
    <li>Keduanya memiliki tanda relatif sama (+)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari hamburan dua fermion, hamburan Compton mengaitkan dua polarisasi foton eksternal dengan sebuah propagator fermion Dirac.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M = -ie² ε_μ*(k&#x27;) ε_ν(k) ū(p&#x27;) [γ^μ (p̸+k̸+m)/(s-m²) γ^ν + γ^ν (p̸-k̸&#x27;+m)/(u-m²) γ^μ] u(p). Langkah: uji invariansi gauge k_μ M^μ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti ε(k) → k pada amplitudo Compton langsung menghasilkan hasil tepat nol akibat identitas Ward (saling hapus kanal s dan u). Latihan: Berapa banyak diagram tree-level pada hamburan Compton? Kunci: 2 diagram.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar identitas Ward.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib pada semua proses berfoton eksternal. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Compton scattering &amp; Klein-Nishina); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>B. Penjumlahan polarisasi foton (trik pengganti g_{μν})</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa Σ_{λ=1,2} ε_μ* ε_ν dapat diganti langsung oleh -g_{μν} berkat identitas Ward.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang polarisasi non-fisik (longitudinal &amp; skalar) tepat saling menghapus</li>
    <li>Syarat mutlak: proses harus invarian gauge</li>
    <li>Sangat menyederhanakan trace kuadrat amplitudo</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian -g_{μν} menyelamatkan kalkulasi Compton dari puluhan suku tidak kovarian yang membosankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Σ |ε_μ M^μ|² = -g_{μν} M^μ M^{ν*}. Langkah: pastikan tanda minus tidak tertinggal agar penampang lintang tetap positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlahkan dua polarisasi foton awal dan dua polarisasi foton akhir menggunakan dua buah -g_{μν} sehingga menghasilkan faktor (-1)² = +1. Latihan: Apakah trik -g_{μν} berlaku jika identitas Ward dilanggar? Kunci: Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik aljabar paling penting di QED.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan lagi di anihilasi γγ Bab 11. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Compton scattering &amp; Klein-Nishina); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>C. Rumus pergeseran panjang gelombang Compton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus terkenal λ&#x27; - λ = (h / m_e c) (1 - cos θ) murni dari kekekalan 4-momentum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(p + k - k&#x27;)² = p&#x27;² = m_e²</li>
    <li>Panjang gelombang Compton λ_C = h / (m_e c) = 2,426 pm</li>
    <li>Energi foton akhir ω&#x27; = ω / [1 + (ω/m_e)(1 - cos θ)]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinematika Compton menegaskan bahwa foton selalu kehilangan sebagian energinya ke elektron diam saat berhamburan ke sudut θ &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δλ = 2,426 pm × (1 - cos θ). Langkah: evaluasi pergeseran terbesar tepat di hamburan balik θ = 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = 180° (1 - cos θ = 2), pergeseran selalu Δλ = 4,852 pm terlepas dari panjang gelombang sinar-X datang. Latihan: Berapa Δλ pada sudut tegak lurus θ = 90°? Kunci: 2,426 pm.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti historis sifat partikel foton.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar kinematika rumus Klein-Nishina. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Compton scattering &amp; Klein-Nishina); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Rumus Klein-Nishina untuk energi tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan penampang lintang diferensial dσ/dΩ = (α² / 2 m²) (ω&#x27;/ω)² [ω&#x27;/ω + ω/ω&#x27; - sin²θ].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah satu keberhasilan pertama QED relativistik (1929)</li>
    <li>Menurun cepat di sudut besar saat ω &gt;&gt; m_e</li>
    <li>Sangat tajam ke arah depan pada sinar gamma MeV</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Klein-Nishina menjelaskan dengan tepat bagaimana sinar gamma berenergi tinggi menembus materi dan meluruh energinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ_KN ~ (π α² / m² x) [ln(2x) + 1/2] untuk x = ω/m &gt;&gt; 1. Langkah: perhatikan penyusutan tajam σ pada energi sangat tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk foton gamma 511 keV (ω = m_e) di θ = 90° (ω&#x27;/ω = 0,5), faktor kurung bernilai 0,5 + 2 - 1 = 1,5. Latihan: Berapa ω&#x27;/ω pada θ = 0° (maju)? Kunci: 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus puncak Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Penting dalam fisika medis dan astrofisika. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Compton scattering &amp; Klein-Nishina); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>E. Batas energi rendah: hamburan Thomson klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa saat ω &lt;&lt; m_e (ω&#x27; ≈ ω), Klein-Nishina tepat menyusut menjadi σ_T = (8π/3) r_e² = 0,665 barn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dσ/dΩ = (α² / 2 m²) (1 + cos²θ)</li>
    <li>r_e = α / m_e = 2,818 fm (jari-jari elektron klasik)</li>
    <li>σ_T = 6,652 × 10^-29 m² = 0,665 barn</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hamburan Thomson mengendalikan kelegaan cahaya di alam semesta muda (latar belakang CMB) dan corona bintang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ_T = (8π/3) (α/m_e)² = 0,6652 b. Langkah: periksa bahwa integral (1+cos²θ) atas sudut ruang memberi 16π/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi sinar tampak (~2 eV &lt;&lt; 511 keV), rasio ω/m_e ≈ 4 × 10^-6 sehingga hamburan tepat mengikuti Thomson. Latihan: Apa batas rasio ω&#x27;/ω saat energi foton jauh di bawah massa diam elektron? Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Lanjut ke anihilasi pasangan Bab 11. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Compton scattering &amp; Klein-Nishina); Schwartz (2014), Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Anihilasi Pasangan (e+e- → γγ) dan Produksi Pasangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas proses kebalikan Compton melalui simetri silang untuk menghitung laju anihilasi positron menjadi dua foton gamma.</p>

  <details>
  <summary><h3>A. Diagram kanal t dan u pada e+e- → γγ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa anihilasi menjadi satu foton dilarang oleh kekekalan 4-momentum sehingga minimal wajib menghasilkan dua foton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam kerangka pusat massa, total momentum p = 0</li>
    <li>Satu foton tunggal tidak mungkin memiliki p = 0 dan E &gt; 0</li>
    <li>Dua foton memancar berlawanan arah dengan E = m_e c² = 511 keV</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Munculnya dua foton 511 keV tepat berlawanan 180° menjadi prinsip dasar pencitraan medis PET scan modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_γ = 511 keV (saat anihilasi dari keadaan diam). Langkah: gambar kedua diagram t dan u simetris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Detektor cincin PET mendeteksi dua foton 511 keV serentak untuk melokalisasi lokasi tumor secara presisi. Latihan: Mengapa e⁺e⁻ → γ tidak mungkin terjadi di ruang hampa? Kunci: Melanggar kekekalan energi-momentum.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung kedokteran nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus penampang lintang. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Pair annihilation into photons); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>B. Penampang lintang total Dirac pada batas non-relativistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_tot = π r_e² / β saat positron lambat bertemu elektron bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor 1/β membuat penampang lintang membesar saat laju lambat</li>
    <li>Laju anihilasi v·σ_tot = π r_e² c bernilai konstan</li>
    <li>Wajib memasukkan faktor simetri 1/2 untuk dua foton identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat konstan v·σ membuat waktu hidup positron dalam padatan hanya bergantung langsung pada kerapatan elektron lokal materi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Γ_ann = n_e π r_e² c. Langkah: periksa satuan s^-1 dari perkalian m^-3 · m² · m/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kerapatan elektron logam khas n_e = 10^29 m^-3, laju anihilasi ~7,5 × 10^9 s^-1 (waktu hidup ~130 ps). Latihan: Mengapa faktor 1/2 wajib dalam σ_tot(e⁺e⁻→γγ)? Kunci: Dua foton akhir identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar teknik spektroskopi positron.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi simetri silang Compton. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Pair annihilation into photons); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>C. Batas ultrarelativistik e+e- → γγ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perilaku penurunan logaritmik σ_tot = (2π α²/s) [ln(s/m²) - 1] pada energi kolider tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominan di sudut kecil (θ → 0° dan 180°)</li>
    <li>Propagator fermion hampir on-shell saat E &gt;&gt; m_e</li>
    <li>Pembanding langsung terhadap e⁺e⁻ → μ⁺μ⁻</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penampang lintang anihilasi ke foton meluruh lebih lambat daripada ke muon akibat adanya tambahan faktor logaritma dari kanal t dan u.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio σ(γγ)/σ(μ⁺μ⁻) ≈ (3/2)[ln(s/m²) - 1] untuk s &gt;&gt; m². Langkah: cek bahwa keduanya tetap turun seperti ~1/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada √s = 100 GeV, ln(s/m_e²) ≈ 24,4 sehingga anihilasi γγ jauh melampaui produksi muon. Latihan: Apa tanda sudut puncak anihilasi γγ pada energi tinggi? Kunci: Sangat tajam ke depan dan ke belakang.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh peran logaritma kinematik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencocokkan teori dan data kolider. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Pair annihilation into photons); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>D. Produksi pasangan γγ → e+e- (hamburan Breit-Wheeler)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan simetri balik untuk menaksir ambang energi dua foton saling bertumbukan membentuk pasangan elektron-positron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ambang energi CM: √(2 E_1 E_2 (1 - cos θ)) ≥ 2 m_e c²</li>
    <li>Foton gamma galaksi diserap oleh foton latar belakang CMB/EBL</li>
    <li>Membatasi jangkauan alam semesta sinar gamma ultra-tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ruang antar galaksi, foton gamma berenergi TeV dapat berubah menjadi pasangan e⁺e⁻ saat menabrak foton cahaya bintang redup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang tumbukan kepala-ke-kepala (cos θ = -1): E_1 E_2 ≥ m_e² c⁴. Langkah: gunakan m_e c² = 0,511 MeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foton CMB memiliki E_2 ≈ 0,6 meV; maka foton gamma harus memiliki E_1 ≥ (0,511 MeV)² / 0,6 meV ≈ 435 TeV untuk berpasangan. Latihan: Hitung E_1 ambang bila bertumbukan dengan foton tampak 1 eV. Kunci: ~261 GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi astrofisika energi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan universalitas diagram QED. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Pair annihilation into photons); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

  <details>
  <summary><h3>E. Keadaan positronium: parapositronium vs ortopositronium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peluruhan singlet (p-Ps → 2γ, 125 ps) dari triplet (o-Ps → 3γ, 142 ns) berdasarkan kekekalan paritas muatan C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konjugasi muatan foton C(nγ) = (-1)^n</li>
    <li>p-Ps (S=0, C=+1): wajib meluruh ke jumlah foton GENAP (2γ)</li>
    <li>o-Ps (S=1, C=-1): wajib meluruh ke jumlah foton GANJIL (3γ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan waktu hidup seribu kali lipat antara kedua keadaan positronium adalah bukti dramatis aturan seleksi konjugasi muatan dan tambahan faktor α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio Γ(3γ)/Γ(2γ) ~ O(α) ≈ 1/137 (plus faktor ruang fase). Langkah: periksa paritas C keadaan awal dan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena o-Ps terlarang meluruh ke 2γ, waktu hidupnya memanjang drastis menjadi 142 ns dibanding p-Ps 125 ps. Latihan: Bolehkah p-Ps (C=+1) meluruh menjadi 3 foton? Kunci: Tidak (C(3γ) = -1).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan indah simetri diskrit. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 5 (Pair annihilation into photons); Lancaster &amp; Blundell (2014), Bagian IX.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Bremstrahlung dan Radiasi Lunak (Pengantar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas proses orde α³ ketika satu elektron memancarkan foton tambahan saat dibelokkan oleh medan inti atom.</p>

  <details>
  <summary><h3>A. Diagram tree-level orde e³ pada bremsstrahlung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan pemancaran foton nyata dari kaki elektron masuk maupun keluar saat melewati medan Coulomb inti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak mungkin terjadi oleh elektron bebas di ruang hampa</li>
    <li>Memerlukan inti berat Z untuk menyerap momentum pentalan</li>
    <li>Penampang lintang sebanding dengan Z² α³</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bremsstrahlung adalah mekanisme kehilangan energi utama elektron berenergi tinggi ketika menembus pelindung logam maupun atmosfer bumi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dσ ∝ Z² α³ dω / ω. Langkah: amati bahwa energi radiasi dE = ω dσ berdistribusi hampir merata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Timbal (Z = 82) jauh lebih efektif menghentikan elektron menjadi sinar-X dibanding aluminium (Z = 13) karena faktor Z² ~ 40×. Latihan: Mengapa elektron bebas tidak bisa memancarkan foton tanpa inti? Kunci: Melanggar kekekalan energi-momentum.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan ke teori koreksi radiatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal spektrum sinar-X kontinu. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6 (Soft bremsstrahlung &amp; IR divergences); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>B. Divergensi inframerah (IR) saat energi foton ω → 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan asal munculnya integral ln(ω_max/ω_min) yang membesar tanpa batas ketika foton lunak dipancarkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang memancarkan 1 foton sangat lunak ∝ dω/ω divergen</li>
    <li>Setiap detektor memiliki batas resolusi energi minimum E_res</li>
    <li>Divergensi ini tepat saling menghapus dengan loop virtual Bab 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Bloch-Nordsieck menjamin bahwa divergensi foton lunak nyata dan loop virtual selalu meniadakan satu sama lain dalam hasil eksperimen terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_soft ∝ (α/π) ln(q²/m²) ln(E_res/λ_IR). Langkah: jaga selalu parameter cutoff sementara λ_IR hingga keduanya dijumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada akselerator nyata, foton berenergi di bawah 1 keV lolos tak terdeteksi sehingga dihitung inklusif bersama hamburan elastis. Latihan: Apa syarat agar divergensi IR lenyap dalam teori? Kunci: Menjumlahkan proses elastis (virtual) dan inelastis lunak (nyata).</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci kelengkapan QED.</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan langsung ke Bab 13. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6 (Soft bremsstrahlung &amp; IR divergences); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>C. Panjang radiasi (radiation length) X_0 pada materi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak tempuh rata-rata saat energi elektron menyusut menjadi 1/e (36,8%) akibat bremsstrahlung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E(x) = E_0 exp(-x / X_0)</li>
    <li>Timbal: X_0 = 0,56 cm; Besi: X_0 = 1,76 cm; Udara: ~300 m</li>
    <li>Menentukan ketebalan kalorimeter elektromagnetik CERN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsep panjang radiasi merangkum seluruh fisika hamburan bremsstrahlung ke dalam satu angka desain detektor yang praktis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>X_0 ∝ A / (ρ Z² ln(183 Z^(-1/3))). Langkah: bandingkan ketebalan dalam satuan X_0 untuk dua material berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron 10 GeV yang menembus lempeng timbal setebal 1,12 cm (2 X_0) menyisakan energi rata-rata 10 × e^-2 = 1,35 GeV. Latihan: Berapa sisa energi setelah melewati tepat 1 X_0? Kunci: 36,8% energi awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung detektor partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan QFT ke teknik nuklir. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6 (Soft bremsstrahlung &amp; IR divergences); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Energi kritis pemisah ionisasi vs bremsstrahlung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kehilangan energi ionisasi (konstan) dengan bremsstrahlung (∝ E) untuk menemukan energi kritis E_c.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E_c(MeV) ≈ 610 / (Z + 1,24) (padatan)</li>
    <li>Di bawah E_c: elektron rugi lewat ionisasi atom</li>
    <li>Di atas E_c: bremsstrahlung dan shower EM mendominasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di atas energi kritis, elektron dan foton memicu hujan partikel berantai (electromagnetic shower) di dalam detektor kalorimeter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: E_c(MeV) ≈ 610 / (Z + 1,24) (padatan); Di bawah E_c: elektron rugi lewat ionisasi atom; Di atas E_c: bremsstrahlung dan shower EM mendominasi. Pastikan konsistensi tanda metrik dan satuan alami ħ=c=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk timbal (Z = 82): E_c ≈ 7,3 MeV. Latihan: Perkiraan E_c untuk aluminium (Z = 13). Kunci: ~43 MeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Relevansi deteksi sinar kosmik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran fisika radiasi. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6 (Soft bremsstrahlung &amp; IR divergences); Schwartz (2014), Bab 13.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan peran foton eksternal tambahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan bahwa setiap tambahan garis foton nyata menurunkan penampang lintang sebesar satu faktor α (~1/137).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tree 2→2: O(α²)</li>
    <li>Radiasi 2→3: O(α³)</li>
    <li>Pola ekspansi gangguan yang amat teratur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecilan konstanta α membuat deret diagram Feynman tetap konvergen cepat untuk sebagian besar proses elektromagnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: selalu waspadai logaritma besar ln(s/m²) yang dapat memperbesar koreksi efektif α ln(s/m²). Langkah: perhitungkan energi skala kolider.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi 100 GeV, α ln(s/m²) ≈ 0,18 sehingga koreksi radiatif bremsstrahlung bisa mencapai belasan persen. Latihan: Berapa kira-kira orde α dari proses e⁺e⁻ → μ⁺μ⁻ + 2γ? Kunci: O(α⁴).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Masuk ke konsep diagram loop Bab 13. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6 (Soft bremsstrahlung &amp; IR divergences); Schwartz (2014), Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pengantar Diagram Loop dan Koreksi Radiatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan tiga diagram satu-loop dasar QED (self-energy, vacuum polarization, vertex) beserta konsep divergensi UV.</p>

  <details>
  <summary><h3>A. Tiga diagram 1-loop fundamental QED</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi koreksi propagator elektron, propagator foton, dan simpul vertex pada orde α.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Self-energy elektron Σ(p): elektron memancarkan lalu menyerap fotonnya sendiri</li>
    <li>Vacuum polarization Π^{μν}(q): foton berubah sementara menjadi pasangan e⁺e⁻</li>
    <li>Vertex correction Λ^μ(p&#x27;,p): foton virtual melintas di atas vertex</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga diagram 1-loop inilah yang melahirkan pergeseran Lamb, momen magnetik anomali g-2, dan konstanta α yang bergantung skala energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruhnya memuat tepat 1 integral momentum bebas ∫ d⁴l / (2π)⁴. Langkah: pastikan tidak menghitung diagram ini sebagai renormalisasi penuh (Buku 39).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diagram koreksi vertex Schwinger langsung memberi nilai (g-2)/2 = α/(2π) ≈ 0,0011614 yang dibahas tuntas di Buku 37! Latihan: Sebutkan nama tiga diagram 1-loop utama QED. Kunci: Self-energy elektron, polarisasi vakum, dan koreksi vertex.</p>

  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas renormalisasi penuh (Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan tepat ke Buku 37 dan 39. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6-7 &amp; 10 (One-loop structure &amp; superficial degree of divergence).</p>

  </details>

  <details>
  <summary><h3>B. Penghitungan derajat divergensi superfisial D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah integral loop konvergen atau divergen pada momentum besar l → ∞ hanya dari pangkat l.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D = 4 L - 2 I_γ - I_f (dalam 4 dimensi ruang-waktu)</li>
    <li>D &lt; 0: biasanya konvergen</li>
    <li>D = 0: divergen logaritmik; D = 1: linear; D = 2: kuadratik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghitungan derajat divergensi superfisial memberi peta cepat diagram mana saja yang membutuhkan prosedur renormalisasi di Buku 39.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk QED: D = 4 - E_γ - (3/2) E_f (hanya bergantung kaki eksternal!). Langkah: masukkan jumlah foton eksternal E_γ dan fermion E_f.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk koreksi vertex (E_γ = 1, E_f = 2), D = 4 - 1 - 3 = 0 (divergen logaritmik). Latihan: Hitung D untuk polarisasi vakum (E_γ = 2, E_f = 0). Kunci: D = 2 (turun jadi 0 berkat invariansi gauge!).</p>

  <h4>Batas Cakupan</h4>
  <p>Alat diagnostik utama teori gangguan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke Buku 39. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6-7 &amp; 10 (One-loop structure &amp; superficial degree of divergence).</p>

  </details>

  <details>
  <summary><h3>C. Gambaran fisis polarisasi vakum dan screening muatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pasangan virtual e⁺e⁻ bertindak seperti medium dielektrik yang menutupi muatan inti elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Foton virtual membelah sesaat menjadi dipol e⁺e⁻</li>
    <li>Muatan positif ditarik mendekat ke inti elektron</li>
    <li>Makin dekat jaraknya (energi tinggi), makin besar muatan efektif α(q²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari bayangan ruang kosong klasik, vakum QED bertindak seperti dielektrik kuantum yang menyaring muatan listrik telanjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efek ini terverifikasi nyata pada energi 91 GeV di mana α^-1 turun dari 137 ke ~128. Langkah: simpan bahasan lengkap running α untuk Buku 37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jarak jauh (atom hidrogen), kita mengukur muatan tersaring α ≈ 1/137. Latihan: Apakah muatan efektif QED makin kuat atau lemah pada jarak sangat pendek? Kunci: Makin kuat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar inti Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Menarik minat menuju QED presisi. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6-7 &amp; 10 (One-loop structure &amp; superficial degree of divergence).</p>

  </details>

  <details>
  <summary><h3>D. Gambaran parameter Feynman untuk menggabung penyebut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal trik aljabar 1/(AB) = ∫_0^1 dx [xA + (1-x)B]^-2 guna menyederhanakan integral loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah dua penyebut berbeda menjadi satu kuadrat sempurna</li>
    <li>Memungkinkan pergeseran momentum loop l → l&#x27;</li>
    <li>Dasar evaluasi integral loop 4D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi Feynman adalah kunci mekanis pertama saat menghitung nilai numerik diagram satu-loop seperti koreksi Schwinger.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1/(A_1 A_2…A_n) = (n-1)! ∫ dx_i δ(Σx_i-1) [Σ x_i A_i]^-n. Langkah: pastikan batas integral x selalu dari 0 sampai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 2 dengan A = l² dan B = (l-q)², gabungan memberi penyebut [(l-xq)² + x(1-x)q²]². Latihan: Berapa nilai (n-1)! untuk 3 penyebut (n=3)? Kunci: 2! = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik baku kalkulasi loop.</p>

  <h4>Keterkaitan</h4>
  <p>Pijakan untuk Buku 37 dan 39. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6-7 &amp; 10 (One-loop structure &amp; superficial degree of divergence).</p>

  </details>

  <details>
  <summary><h3>E. Penanda batas cakupan terhadap renormalisasi Buku 39</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa regularisasi dimensional, counterterm, dan persamaan grup renormalisasi dibahas lengkap di Buku 39.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 36 mengenalkan topologi loop dan D superfisial</li>
    <li>Buku 37 menyajikan hasil fisik teruji (g-2, Lamb shift, α)</li>
    <li>Buku 39 mengupas penuh prosedur renormalisasi formal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian fokus antar buku mencegah beban berlebih sambil menjaga alur belajar dari dasar ke tingkat lanjut tetap logis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek rute: Buku 36 → Buku 37 → Buku 39. Langkah: kuasai aturan tree-level terlebih dulu sebelum masuk ke skema MS-bar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Semua divergensi di Buku 36 cukup diidentifikasi derajatnya tanpa dituntut menyelesaikan counterterm dua loop. Latihan: Di buku mana renormalisasi dibahas tuntas? Kunci: Buku 39 (Fisika Kuantum).</p>

  <h4>Batas Cakupan</h4>
  <p>Mematuhi batas cakupan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian pengantar loop. Sumber rujukan: Peskin &amp; Schroeder (1995/2018), Bab 6-7 &amp; 10 (One-loop structure &amp; superficial degree of divergence).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kalkulasi QED Skalar dan Interaksi Boson Bermuatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyandingkan aturan Feynman QED spin-1/2 dengan QED skalar (spin 0) untuk menonjolkan peran matriks gamma.</p>

  <details>
  <summary><h3>A. Aturan vertex ganda pada QED skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan munculnya vertex 3-kaki -ie(p+p&#x27;)^μ DAN vertex 4-kaki seagull 2ie² g^{μν} pada boson spin-0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kovarian D_μ φ menghasilkan suku A_μ dan A_μ A^μ</li>
    <li>Vertex 3-kaki bergantung momentum (p+p&#x27;)^μ</li>
    <li>Vertex 4-kaki seagull mutlak menjaga invariansi gauge</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan QED skalar dengan QED Dirac memperjelas bahwa kesederhanaan vertex tunggal QED berasal langsung dari sifat linear persamaan Dirac.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L_int = -ie A^μ(φ*∂_μφ - φ∂_μφ*) + e² A_μ A^μ φ*φ. Langkah: selalu sertakan diagram seagull saat menghitung Compton skalar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa diagram 4-kaki seagull, amplitudo hamburan foton-pion melanggar invariansi gauge k_μ M^μ ≠ 0. Latihan: Berapa jumlah jenis vertex dalam QED skalar? Kunci: Dua (3-kaki dan 4-kaki).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembanding pedagogis.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas keunikan fermion Dirac. Sumber rujukan: Schwartz (2014), Bab 9 (Scalar quantum electrodynamics); Lancaster &amp; Blundell (2014), Bagian IV.</p>

  </details>

  <details>
  <summary><h3>B. e+e- → π+π- (produksi pasangan skalar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi sudut sin²θ produksi pasangan boson spin-0 dibanding (1+cos²θ) produksi muon spin-1/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>dσ/dΩ ∝ sin²θ (nol di sudut 0° dan 180°)</li>
    <li>Berlawanan tajam dengan (1+cos²θ) muon</li>
    <li>Bukti langsung spin partikel hasil tumbukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya dengan melihat apakah peristiwa menumpuk di tengah (90°) atau di tepi (0°/180°), fisikawan langsung tahu apakah partikel baru berspin 0 atau 1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ_tot(π⁺π⁻) = (1/4) σ_tot(μ⁺μ⁻) = πα²/(3s) pada batas massa nol. Langkah: perhatikan perbandingan faktor 1/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi tinggi, laju produksi pasangan skalar bermuatan selalu seperempat laju produksi muon. Latihan: Pada sudut mana produksi pasangan spin-0 mencapai maksimum? Kunci: θ = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh indah uji spin di kolider.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung dengan Bab 7. Sumber rujukan: Schwartz (2014), Bab 9 (Scalar quantum electrodynamics); Lancaster &amp; Blundell (2014), Bagian IV.</p>

  </details>

  <details>
  <summary><h3>C. Uji invariansi gauge pada QED skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa jumlah ketiga diagram Compton skalar (s, u, dan seagull) tepat menghasilkan k_μ M^μ = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram s saja tidak invarian gauge</li>
    <li>Diagram u saja tidak invarian gauge</li>
    <li>s + u + seagull tepat nol saat ε → k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji invariansi gauge adalah cara paling ampuh memeriksa tidak ada salah tanda maupun faktor 2 pada perhitungan amplitudo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat: k_μ M^μ = 0. Langkah: selalu lakukan uji cepat ini bila menemukan jawaban aneh pada reaksi berfoton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sisa suku +2ie² g^{μν} dari penjumlahan s+u tepat dibatalkan oleh vertex seagull -2ie² g^{μν}. Latihan: Apa tanda paling pasti bahwa ada satu diagram terlupakan? Kunci: Invariansi gauge dilanggar.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat verifikasi mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci disiplin QFT. Sumber rujukan: Schwartz (2014), Bab 9 (Scalar quantum electrodynamics); Lancaster &amp; Blundell (2014), Bagian IV.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan laju total spin 0 vs spin 1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan faktor kelipatan spin (2s+1) dan ketergantungan energi antar kedua teori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spin 0: 1 keadaan spin, tidak ada trace gamma</li>
    <li>Spin 1/2: 2 keadaan spin, wajib trace gamma</li>
    <li>Keduanya berbagi propagator foton sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur propagator foton tidak pernah berubah karena hanya ditentukan oleh sifat spin-1 cahaya pembawa gaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio produksi titik m→0: (spin 0) : (spin 1/2) = 1 : 4. Langkah: perhatikan pentingnya faktor distribusi sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di laboratorium, pola sudut sin²θ langsung membedakan meson skalar elementer dari kuark spin-1/2. Latihan: Berapa perbandingan total penampang lintang pasangan skalar terhadap muon? Kunci: 1:4.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Kembali ke fokus QED fermion. Sumber rujukan: Schwartz (2014), Bab 9 (Scalar quantum electrodynamics); Lancaster &amp; Blundell (2014), Bagian IV.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa konvensi tanda dan satuan alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum konvensi (+,-,-,-), e = √(4πα), dan faktor konversi ħc = 197,3 MeV·fm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ħ = c = 1 menyatukan massa, energi, dan momentum dalam GeV</li>
    <li>Panjang dan waktu dalam GeV^-1</li>
    <li>1 GeV^-2 = 0,3894 mb</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakkonsistenan konvensi tanda metrik antara dua buku teks adalah penyebab tersering kesalahan tanda pada perhitungan pertama QFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: pada metrik (+,-,-,-), p² = +m² dan t &lt; 0. Langkah: jangan campur rumus dari buku bermetrik (-,+,+,+).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi diam elektron 0,511 MeV ditulis m = 0,000511 GeV; panjang Compton ħ/mc = 1/m ≈ 386 fm. Latihan: Konversikan 10 GeV^-2 ke mb. Kunci: 3,894 mb.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin notasi.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal penting Bab 15-19. Sumber rujukan: Schwartz (2014), Bab 9 (Scalar quantum electrodynamics); Lancaster &amp; Blundell (2014), Bagian IV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus Soal Hitungan Terpadu Scattering QED</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan latihan numerik trace gamma, variabel Mandelstam, konversi σ(nb), Klein-Nishina, dan kinematika anihilasi.</p>

  <details>
  <summary><h3>A. Latihan aljabar trace dan kontraksi indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ekspresi Tr(a̸ γ^μ b̸ γ_μ) dan Tr(p̸_1 p̸_2 p̸_3 p̸_4) tanpa kesalahan faktor 2 atau tanda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>γ^μ b̸ γ_μ = -2 b̸</li>
    <li>Tr(a̸ b̸) = 4(a·b)</li>
    <li>Tr(a̸ b̸ c̸ d̸) = 4[(a·b)(c·d)-(a·c)(b·d)+(a·d)(b·c)]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah: (1) kontraksikan indeks kembar μ terlebih dahulu, (2) terapkan identitas trace, (3) sederhanakan produk skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: γ^μ b̸ γ_μ = -2 b̸; Tr(a̸ b̸) = 4(a·b); Tr(a̸ b̸ c̸ d̸) = 4[(a·b)(c·d)-(a·c)(b·d)+(a·d)(b·c)]. Pastikan konsistensi tanda metrik dan satuan alami ħ=c=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tr(a̸ γ^μ b̸ γ_μ) = -2 Tr(a̸ b̸) = -8 (a·b). Latihan: Hitung nilai Tr(a̸ b̸ b̸ a̸) bila a² = b² = m². Kunci: 4 m⁴.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji penguasaan Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan kecepatan aljabar. Sumber rujukan: sintesis latihan kuantitatif lintas bab dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>B. Latihan konversi variabel Mandelstam dan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung s, t, u, dan dσ/dΩ dari energi berkas E_beam dan sudut deteksi θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>s = 4 E_beam² (tumbukan simetris CM)</li>
    <li>t = -(s/2)(1 - cos θ); u = -(s/2)(1 + cos θ)</li>
    <li>1 GeV^-2 = 0,3894 mb</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah: (1) hitung s dalam GeV², (2) evaluasi t dan u pada θ diberikan, (3) masukkan ke ⟨|M|²⟩ lalu kalikan 0,3894 mb/GeV^-2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: s = 4 E_beam² (tumbukan simetris CM); t = -(s/2)(1 - cos θ); u = -(s/2)(1 + cos θ); 1 GeV^-2 = 0,3894 mb. Pastikan konsistensi tanda metrik dan satuan alami ħ=c=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk E_beam = 5 GeV (s = 100 GeV²) pada θ = 60° (cos θ = 0,5), t = -25 GeV² dan u = -75 GeV². Latihan: Verifikasi s + t + u. Kunci: 100 - 25 - 75 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji penguasaan Bab 3 &amp; 6.</p>

  <h4>Keterkaitan</h4>
  <p>Keterampilan dasar analisis kolider. Sumber rujukan: sintesis latihan kuantitatif lintas bab dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>C. Latihan penampang lintang e+e- → μ+μ- dan rasio R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_tot pada berbagai energi kolider serta perbandingan terhadap produksi hadron kuark (R = 3 Σ Q_q²).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>σ(μ⁺μ⁻) = 86,8 nb / s(GeV²)</li>
    <li>R = σ(hadrons) / σ(μ⁺μ⁻)</li>
    <li>R = 3 × [(2/3)² + (-1/3)² + (-1/3)²] = 2 (untuk u,d,s)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah: hitung σ_μ dalam nb/pb, lalu kalikan faktor R jumlah warna×kuadrat muatan kuark.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: σ(μ⁺μ⁻) = 86,8 nb / s(GeV²); R = σ(hadrons) / σ(μ⁺μ⁻); R = 3 × [(2/3)² + (-1/3)² + (-1/3)²] = 2 (untuk u,d,s). Pastikan konsistensi tanda metrik dan satuan alami ħ=c=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada √s = 30 GeV (s = 900 GeV²), σ(μ⁺μ⁻) = 86,8/900 = 0,096 nb (96 pb). Dengan 5 kuark (u,d,s,c,b), R = 11/3 ≈ 3,67 sehingga σ(hadron) ≈ 352 pb. Latihan: Hitung R untuk 4 kuark (u,d,s,c). Kunci: 10/3 ≈ 3,33.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji penguasaan Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti bersejarah 3 warna kuark. Sumber rujukan: sintesis latihan kuantitatif lintas bab dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pergeseran dan energi akhir Compton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi foton terhambur ω&#x27; dan energi kinetik elektron pental T_e pada sinar gamma energi MeV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ω&#x27; = ω / [1 + (ω/m_e)(1 - cos θ)]</li>
    <li>T_e = ω - ω&#x27;</li>
    <li>m_e c² = 0,511 MeV</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah: (1) hitung rasio x = ω/0,511, (2) evaluasi faktor (1-cos θ), (3) hitung ω&#x27; lalu kurangkan dari ω untuk T_e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: ω&#x27; = ω / [1 + (ω/m_e)(1 - cos θ)]; T_e = ω - ω&#x27;; m_e c² = 0,511 MeV. Pastikan konsistensi tanda metrik dan satuan alami ħ=c=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinar gamma 0,511 MeV (x = 1) terhambur θ = 180° (1-cos θ = 2) menghasilkan ω&#x27; = 0,511 / 3 = 0,170 MeV dan T_e = 0,341 MeV. Latihan: Hitung ω&#x27; pada θ = 90°. Kunci: 0,256 MeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji penguasaan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung berguna pada detektor gamma. Sumber rujukan: sintesis latihan kuantitatif lintas bab dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>E. Latihan luminositas Bhabha dan laju peristiwa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah peristiwa tahunan yang diharapkan dari penampang lintang σ dan luminositas terintegrasi ∫L dt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>N_event = σ × ∫L dt</li>
    <li>1 fb^-1 = 10^3 fb / b = 10^6 pb^-1</li>
    <li>Contoh skala LHC/LEP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah: samakan satuan penampang lintang (fb/pb) dengan satuan kebalikan luminositas terintegrasi (fb^-1/pb^-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: N_event = σ × ∫L dt; 1 fb^-1 = 10^3 fb / b = 10^6 pb^-1; Contoh skala LHC/LEP. Pastikan konsistensi tanda metrik dan satuan alami ħ=c=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proses dengan σ = 2,5 pb pada luminositas terintegrasi 10 fb^-1 (= 10.000 pb^-1) menghasilkan N = 2,5 × 10.000 = 25.000 peristiwa. Latihan: Hitung N jika σ = 0,5 nb dan ∫L dt = 2 pb^-1. Kunci: 1.000.000 peristiwa.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji penguasaan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk riset eksperimen. Sumber rujukan: sintesis latihan kuantitatif lintas bab dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 5 &amp; 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Diagram Feynman pada Fisika Detektor dan Astrofisika</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana proses tree-level QED menentukan desain eksperimen modern dari kalorimeter hingga sinar kosmik.</p>

  <details>
  <summary><h3>A. Proses shower elektromagnetik di kalorimeter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pergantian berantai bremsstrahlung (e → eγ) dan produksi pasangan (γ → e⁺e⁻) menjadi jutaan partikel energi rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah partikel berlipat ganda tiap 1 panjang radiasi X_0</li>
    <li>Berhenti saat energi per partikel mencapai energi kritis E_c</li>
    <li>Total cahaya sintilator sebanding energi awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh detektor elektron dan foton raksasa di CERN mengandalkan pengulangan sederhana dua diagram tree-level QED.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N_max ≈ E_0 / E_c. Langkah: hitung kedalaman puncak shower x_max ≈ X_0 ln(E_0 / E_c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron 100 GeV mengenai kalorimeter timbal (E_c ≈ 7,3 MeV) menghasilkan sekitar 13.700 partikel sekunder di puncak shower. Latihan: Apa dua proses QED yang menyusun hujan elektromagnetik? Kunci: Bremsstrahlung dan produksi pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 11-12.</p>

  <h4>Keterkaitan</h4>
  <p>Koneksi ke teknik nuklir. Sumber rujukan: sintesis aplikasi detektor/astrofisika berdasar Peskin &amp; Schroeder (1995/2018), Bab 5-6.</p>

  </details>

  <details>
  <summary><h3>B. Penyerapan sinar gamma pada perisai radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga mekanisme dominan bergantung energi foton: efek fotolistrik, hamburan Compton, dan produksi pasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi rendah (&lt;100 keV): efek fotolistrik dominan</li>
    <li>Energi menengah (0,1-10 MeV): Compton (Klein-Nishina) dominan</li>
    <li>Energi tinggi (&gt;10 MeV): produksi pasangan dominan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil atenuasi sinar gamma menentukan ketebalan perisai timbal atau beton di rumah sakit radioterapi maupun reaktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I(x) = I_0 exp(-μ x). Langkah: identifikasi proses QED dominan berdasarkan energi foton MeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk radioterapi Co-60 (1,25 MeV), mekanisme kehilangan energi utama di tubuh pasien adalah hamburan Compton. Latihan: Di atas energi berapa produksi pasangan mulai terjadi di dekat inti? Kunci: 2 m_e c² = 1,022 MeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi medis dan keselamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10-11. Sumber rujukan: sintesis aplikasi detektor/astrofisika berdasar Peskin &amp; Schroeder (1995/2018), Bab 5-6.</p>

  </details>

  <details>
  <summary><h3>C. Hamburan Compton terbalik di astrofisika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan foton energi rendah (CMB) yang ditendang elektron relativistik menjadi sinar-X dan sinar gamma berenergi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi foton akhir meningkat faktor ~γ²</li>
    <li>Terjadi di sekitar pulsar, quasar, dan lubang hitam aktif</li>
    <li>Dapat dihitung langsung dari boost Lorentz rumus Compton</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses Compton terbalik mengubah elektron berenergi tinggi menjadi pemancar sinar gamma yang teramati teleskop antariksa Fermi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨E_γ&#x27;⟩ ≈ (4/3) γ² E_γ. Langkah: hitung faktor Lorentz γ = E_e / (m_e c²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron 1 GeV (γ ≈ 2000) menabrak foton cahaya tampak 1 eV melontarkannya menjadi sinar gamma ~5,3 MeV! Latihan: Hitung faktor γ untuk elektron 5,11 GeV. Kunci: γ = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Simetri Lorentz indah pada Compton.</p>

  <h4>Keterkaitan</h4>
  <p>Relevansi astrofisika modern. Sumber rujukan: sintesis aplikasi detektor/astrofisika berdasar Peskin &amp; Schroeder (1995/2018), Bab 5-6.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi neutrino melalui hamburan elastis e-ν (analogi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kemiripan struktur diagram kanal t pertukaran boson W/Z dengan foton QED untuk mendeteksi neutrino matahari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram mirip e⁻μ⁻ → e⁻μ⁻ tetapi foton diganti boson Z⁰/W±</li>
    <li>Karena M_Z besar, penyebut t - M_Z² ≈ -M_Z² (konstanta)</li>
    <li>Menghasilkan penampang lintang sangat kecil (~10^-44 cm²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur diagram Feynman QED adalah bahasa universal yang tinggal diganti garis propagasinya untuk mempelajari gaya lemah dan kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>G_F / √2 = g² / (8 M_W²). Langkah: bandingkan propagasi foton 1/t vs boson Z 1/(t-M_Z²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi MeV, penampang lintang neutrino jauh lebih kecil ~10^-20 kali daripada hamburan elektron akibat massa besar M_Z = 91 GeV. Latihan: Mengapa foton punya jangkauan tak hingga sementara gaya lemah sangat pendek? Kunci: Foton tak bermassa; W/Z sangat bermassa.</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan daya generalisasi Feynman.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke Model Standar. Sumber rujukan: sintesis aplikasi detektor/astrofisika berdasar Peskin &amp; Schroeder (1995/2018), Bab 5-6.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan kegunaan praktis diagram pohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa hampir seluruh prediksi awal detektor energi tinggi cukup dikerjakan pada tingkat tree-level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde terendah memberi skala laju dan distribusi sudut</li>
    <li>Koreksi loop memberi presisi 0,1-1% berikutnya</li>
    <li>Menjadi fondasi generator simulasi Monte Carlo (MadGraph/Pythia)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap peristiwa eksperimen modern dibandingkan terhadap simulasi jutaan diagram Feynman yang dihitung otomatis komputer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek kecocokan teori tree-level terhadap orde magnitudo data sebelum menyetel koreksi halus. Langkah: lanjutkan ke ketepatan ultra-tinggi QED di Buku 37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grafik distribusi sudut cos θ muon dari LEP langsung membuktikan rumus 1+cos²θ tanpa keraguan. Latihan: Apa langkah selanjutnya setelah tree-level selesai? Kunci: Koreksi radiatif loop dan uji presisi Buku 37.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 17-19. Sumber rujukan: sintesis aplikasi detektor/astrofisika berdasar Peskin &amp; Schroeder (1995/2018), Bab 5-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Kalkulasi Diagram Feynman</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyoroti lima kekeliruan teknis tersering saat menurunkan amplitudo dan penampang lintang QED beserta cara cek silangnya.</p>

  <details>
  <summary><h3>A. Salah urutan perkalian matriks gamma dan spinor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kekeliruan menulis rantai spinor searah panah sehingga indeks matriks menjadi tidak kompatibel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai selalu dibaca berlawanan arah panah (ujung kepala di kiri)</li>
    <li>Selalu berakhir dengan ū atau v̄ di kiri dan u atau v di kanan</li>
    <li>Hasil rantai fermion adalah satu bilangan kompleks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan urutan kecil pada rantai fermion merusak seluruh evaluasi trace dan menghasilkan nilai tak masuk akal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: periksa bentuk dimensi matriks (1×4)(4×4)…(4×4)(4×1) = (1×1). Langkah: selalu beri tanda panah jelas sebelum menulis iM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menulis u(p) γ^μ ū(p&#x27;) salah dimensi matriks; bentuk benarnya adalah ū(p&#x27;) γ^μ u(p). Latihan: Di sisi mana (kiri/kanan) spinor bertanda bar berada? Kunci: Sebelah kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan error aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dicek tiap pengerjaan. Sumber rujukan: sintesis panduan verifikasi dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 7 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>B. Lupa faktor rata-rata spin awal atau faktor simetri 1/n!</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi hasil penampang lintang yang meleset tepat faktor 2 atau 4 akibat salah menghitung rata-rata spin atau partikel identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi 2 untuk tiap fermion/foton awal tak terpolarisasi</li>
    <li>Jangan bagi spin partikel akhir</li>
    <li>Bagi n! untuk n partikel akhir identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek silang menggunakan batas klasik Rutherford atau nilai diketahui seperti 4πα²/(3s) langsung membongkar kesalahan faktor 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas: θ → 0 harus kembali ke rumus Coulomb/Thomson yang tepat. Langkah: tulis faktor 1/4 dan 1/n! secara eksplisit di baris pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lupa faktor 1/2 pada Møller menghasilkan penampang lintang dua kali terlalu besar di seluruh sudut. Latihan: Jika ada 2 elektron awal tak terpolarisasi dan 2 foton akhir identik, berapa faktor total pembaginya? Kunci: 4 × 2 = 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Jebakan klasik nomor satu.</p>

  <h4>Keterkaitan</h4>
  <p>Penyelamat akurasi kalkulasi. Sumber rujukan: sintesis panduan verifikasi dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 7 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>C. Salah tanda relatif antara dua diagram interferensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan pentingnya aturan tanda minus akibat pertukaran dua garis fermion identik pada Møller dan Bhabha.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran dua kaki fermion luar → kalikan (-1)</li>
    <li>Loop fermion tertutup → kalikan (-1)</li>
    <li>Pada Compton (pertukaran dua foton boson) → tetap (+)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda relatif yang salah langsung menghancurkan invariansi gauge atau membalik bentuk distribusi sudut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: pada Compton, uji k_μ M^μ = 0 seketika mengungkap tanda salah. Langkah: bandingkan susunan kaki dengan teorema Wick.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila M_t + M_u dipakai keliru pada Møller, hasil tidak sesuai data hamburan elektron di 90°. Latihan: Berapa tanda relatif antara kanal s dan u pada hamburan Compton? Kunci: Positif (+).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan konseptual penting.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci konsistensi Bab 9-10. Sumber rujukan: sintesis panduan verifikasi dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 7 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>D. Salah konvensi metrik dan tanda propagator foton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pencampuran tanda negatif pada penyebut s, t, u serta lupa faktor (-1) dari Σ ε* ε = -g_{μν}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada (+,-,-,-): p² = +m²; t &lt; 0; u &lt; 0</li>
    <li>Propagator foton Feynman: -ig_{μν}/(k²+iε)</li>
    <li>Penjumlahan polarisasi foton nyata: -g_{μν}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hasil akhir ⟨|M|²⟩ bernilai negatif pada sudut fisik tertentu, penyebab hampir pasti adalah tanda minus polarisasi atau metrik yang terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek mutlak: ⟨|M|²⟩ ≥ 0 di semua sudut fisik 0° ≤ θ ≤ 180°. Langkah: lakukan uji angka pada θ = 90° untuk memastikan tanda positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lupa tanda minus dari -g_{μν} pada Compton menghasilkan nilai penampang lintang negatif yang mustahil! Latihan: Apa uji cepat paling ampuh mendeteksi salah tanda g_{μν}? Kunci: Cek apakah ⟨|M|²⟩ positif di θ = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghindari galat fatal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci kepercayaan hasil hitung. Sumber rujukan: sintesis panduan verifikasi dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 7 &amp; 13.</p>

  </details>

  <details>
  <summary><h3>E. Salah memasukkan faktor i dan 1/s saat mengkuadratkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa dalam perhitungan |M|², seluruh faktor fasa keseluruhan (i atau -1) hilang menjadi +1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>|i M|² = |M|²</li>
    <li>Hanya tanda relatif antar dua diagram berbeda yang bertahan</li>
    <li>Selalu cek dimensi akhir [σ] = GeV^-2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi menyelamatkan Anda dari lupa mengkuadratkan pangkat s atau salah menyertakan faktor 2π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi: [dσ/dΩ] = M^-2; [M] = 1 (untuk 2→2). Langkah: tulis pengecekan pangkat E di akhir setiap jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila rumus σ_tot memberi 4πα²/(3s²), dimensi menjadi M^-4 (salah!) bukan M^-2. Latihan: Apa dimensi energi bagi [σ] dalam satuan alami ħ=c=1? Kunci: GeV^-2.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Standar QA perhitungan teoretis. Sumber rujukan: sintesis panduan verifikasi dari Peskin &amp; Schroeder (1995/2018), Bab 4-5, dan Schwartz (2014), Bab 7 &amp; 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perangkat Komputasi Modern untuk Diagram Feynman</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan secara ringkas otomatisasi perhitungan ratusan diagram melalui perangkat lunak simbolik dan numerik.</p>

  <details>
  <summary><h3>A. Otomatisasi aljabar trace (FeynCalc dan Form)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara Mathematica/FeynCalc menyelesaikan ratusan indeks gamma dan kontraksi Mandelstam dalam hitungan detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menginput definisi propagator dan vertex</li>
    <li>Menjalankan perintah DiracSimplify dan Tr</li>
    <li>Mengurangi risiko salah aljabar manusia pada orde tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proses dengan 5 atau 6 partikel eksternal yang memuat ratusan diagram, perangkat lunak simbolik menjadi keharusan riset modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi perangkat lunak selalu diuji dulu terhadap hasil analitik terkenal seperti e⁺e⁻→μ⁺μ⁻. Langkah: cek simetri silang keluaran komputer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perhitungan QED 2-loop yang memakan ribuan suku trace diselesaikan Form hanya dalam beberapa menit. Latihan: Apa keuntungan utama memakai FeynCalc dibanding manual pada proses 2 → 3? Kunci: Bebas kesalahan hitung indeks dan jauh lebih cepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar komputasi QFT.</p>

  <h4>Keterkaitan</h4>
  <p>Relevansi riset terkini. Sumber rujukan: sintesis perangkat komputasi modern merujuk literatur QFT berbasis Peskin &amp; Schroeder (1995/2018) dan Schwartz (2014).</p>

  </details>

  <details>
  <summary><h3>B. Simulasi Monte Carlo peristiwa scattering (MadGraph)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan alur generasi gambar diagram otomatis dan integrasi ruang fase multi-partikel menggunakan metode Monte Carlo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input sederhana: generate e+ e- &gt; mu+ mu-</li>
    <li>Menggambar seluruh diagram tree-level secara otomatis</li>
    <li>Menghasilkan jutaan peristiwa simulasi untuk dibandingkan data detektor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MadGraph memungkinkan fisikawan eksperimen menghitung prediksi latar belakang bahkan sebelum akselerator dinyalakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat integrasi Monte Carlo turun ∝ 1/√N_sample. Langkah: pilih jumlah titik sampling sesuai ketelitian persen yang diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menempatkan potongan sudut θ &gt; 10° di MadGraph langsung menghilangkan divergensi maju pada simulasi Bhabha. Latihan: Mengapa metode Monte Carlo unggul pada ruang fase 10 dimensi dibanding grid biasa? Kunci: Akurasi 1/√N tidak bergantung dimensi ruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat standar kolaborasi CERN.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori ke eksperimen. Sumber rujukan: sintesis perangkat komputasi modern merujuk literatur QFT berbasis Peskin &amp; Schroeder (1995/2018) dan Schwartz (2014).</p>

  </details>

  <details>
  <summary><h3>C. Metode helicity amplitude (spinor-helicity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami gagasan menghitung amplitudo langsung untuk konfigurasi helisitas tertentu tanpa mengkuadratkan menjadi trace raksasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah diagram meledak pada proses banyak gluon/foton</li>
    <li>Helicity amplitude langsung memberi angka kompleks kecil</li>
    <li>Rumus Parke-Taylor untuk amplitudo MHV super ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode spinor-helicity merevolusi perhitungan kolider karena menyusutkan ratusan halaman aljabar trace menjadi satu baris elegan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan basis tak bermassa untuk energi jauh di atas m. Langkah: perhatikan bahwa hasil nol untuk banyak kombinasi helisitas langsung menghemat waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada e⁺e⁻ → μ⁺μ⁻ di batas massa nol, hanya 4 dari 16 kombinasi helisitas yang tak nol (dua pasang identik). Latihan: Berapa kombinasi helisitas tak nol pada e⁺e⁻→μ⁺μ⁻ tanpa massa? Kunci: 4 kombinasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan metode modern.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pandangan pasca-Peskin. Sumber rujukan: sintesis perangkat komputasi modern merujuk literatur QFT berbasis Peskin &amp; Schroeder (1995/2018) dan Schwartz (2014).</p>

  </details>

  <details>
  <summary><h3>D. Peran verifikasi manual pada era perangkat lunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan bahwa pemahaman aturan dasar tetap wajib guna menyusun uji batas fisis terhadap keluaran komputer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas klasik (Rutherford/Thomson)</li>
    <li>Uji invariansi gauge dan simetri silang</li>
    <li>Uji dimensi dan positifnya |M|²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa intuisi aturan Feynman manual, peneliti mudah menerima angka keliru akibat salah input parameter atau potongan kinematika di software.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan hasil numerik komputer pada titik khusus dengan hitungan tangan sederhana. Langkah: catat versi software dan parameter α.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjalankan e⁺e⁻→μ⁺μ⁻ di √s = 10 GeV harus tepat memberi ~0,87 nb sebagai uji kalibrasi awal skrip. Latihan: Mengapa hasil software tidak boleh dipercaya buta? Kunci: Salah definisi pemotongan sudut atau konvensi massa dapat mengubah angka drastis.</p>

  <h4>Batas Cakupan</h4>
  <p>Etika verifikasi komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18. Sumber rujukan: sintesis perangkat komputasi modern merujuk literatur QFT berbasis Peskin &amp; Schroeder (1995/2018) dan Schwartz (2014).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perangkat lunak ekosistem QFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta peran singkat: FeynArts (gambar), FeynCalc (trace), LoopTools (loop), dan MadGraph (Monte Carlo).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FeynArts: generator topologi diagram</li>
    <li>FeynCalc: aljabar Dirac dan Mandelstam</li>
    <li>MadGraph: simulasi peristiwa kolider</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui peran masing-masing alat memudahkan pembaca melanjutkan ke proyek riset fisika partikel komputasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rute praktis: pelajari manual (Buku 36) → verifikasi dengan FeynCalc → simulasi di MadGraph. Langkah: mulai dari proses QED 2→2 paling sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu rangkaian skrip lengkap dapat menghasilkan plot dσ/dΩ yang siap dibandingkan dengan data publikasi PDG. Latihan: Alat mana yang paling cocok untuk menggambar dan menghasilkan jutaan peristiwa simulasi detektor? Kunci: MadGraph.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup bagian komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menuju sintesis akhir Bab 19. Sumber rujukan: sintesis perangkat komputasi modern merujuk literatur QFT berbasis Peskin &amp; Schroeder (1995/2018) dan Schwartz (2014).</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Diagram Feynman dan Jembatan ke QED Presisi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh aturan scattering QED dan mengantar pembaca menuju uji presisi tinggi QED (Buku 37).</p>

  <details>
  <summary><h3>A. Matriks rangkuman lima proses klasik QED</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan kanal, ⟨|M|²⟩, dan σ_tot atau dσ/dΩ untuk e⁺e⁻→μ⁺μ⁻, e⁻μ⁻, Møller, Bhabha, dan Compton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>e⁺e⁻→μ⁺μ⁻ (s): 4πα²/(3s)</li>
    <li>Møller (t,u) &amp; Bhabha (s,t): interferensi dua kanal</li>
    <li>Compton (s,u): Klein-Nishina → Thomson 0,665 b</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima proses ini merupakan kanon wajib yang menguji seluruh aturan Feynman dari vertex, propagator, simetri silang, hingga polarisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek hubungan silang: (s↔t) menghubungkan μ⁺μ⁻ dan e⁻μ⁻; (u↔s) menghubungkan Møller dan Bhabha. Langkah: arsipkan tabel ini untuk rujukan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memahami penuh kelima proses ini membuka pintu langsung menuju seluruh literatur fisika energi tinggi modern. Latihan: Proses mana yang memiliki batas klasik 0,665 barn? Kunci: Hamburan Compton (batas Thomson).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis puncak buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan 19 bab dengan utuh. Sumber rujukan: sintesis lintas bab dari Peskin &amp; Schroeder (1995/2018), Schwartz (2014), dan Lancaster &amp; Blundell (2014); jembatan seri Stepping-Stone.</p>

  </details>

  <details>
  <summary><h3>B. Rangkuman lima langkah emas penulisan amplitudo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan ulang alur gambar → momentum → rantai spinor → faktor propagator/vertex → uji gauge &amp; dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi jumlah vertex dan orde α</li>
    <li>Uji invariansi gauge untuk foton eksternal</li>
    <li>Uji batas massa nol / energi rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin mengikuti ceklis ini menjadikan perhitungan QED bebas dari error konyol dan selalu terverifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan selalu cek tanda ⟨|M|²⟩ ≥ 0 di θ = 90°. Langkah: periksa satuan hasil akhir (GeV^-2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu pengujian cepat di θ = 90° cukup menangkap 90% kesalahan tanda pada aljabar trace panjang. Latihan: Apa cek terakhir setelah mendapat rumus dσ/dΩ? Kunci: Uji dimensi, positifitas, dan batas fisik klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal seumur hidup QFT. Sumber rujukan: sintesis lintas bab dari Peskin &amp; Schroeder (1995/2018), Schwartz (2014), dan Lancaster &amp; Blundell (2014); jembatan seri Stepping-Stone.</p>

  </details>

  <details>
  <summary><h3>C. Dari diagram pohon menuju presisi 10 angka desimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan transisi dari akurasi ~1% tree-level (Buku 36) menuju uji 12 angka signifikan pada g-2 (Buku 37).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tree-level memberi akurasi orde ~α ≈ 1%</li>
    <li>1-loop memberi akurasi ~α² ≈ 10^-4</li>
    <li>5-loop QED mencapai akurasi ~10^-12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Feynman tidak hanya memberi gambar kualitatif tetapi juga kalkulator paling akurat dalam seluruh sejarah ilmu pengetahuan manusia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi anomali magnetik Schwinger: a_e = α / (2π) ≈ 0,0011614. Langkah: lanjutkan perhitungan ini secara rinci di Buku 37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih antara prediksi teori QED dan pengukuran eksperimen momen magnetik elektron sepakat hingga lebih dari 10 angka di belakang koma. Latihan: Berapa kira-kira skala orde perbaikan 1-loop relatif terhadap tree-level? Kunci: Faktor α ≈ 1/137 (&lt; 1%).</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi mulus ke Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Motivasi langsung belajar QED presisi. Sumber rujukan: sintesis lintas bab dari Peskin &amp; Schroeder (1995/2018), Schwartz (2014), dan Lancaster &amp; Blundell (2014); jembatan seri Stepping-Stone.</p>

  </details>

  <details>
  <summary><h3>D. Penegasan batas cakupan ke Buku 37 dan 39</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa hasil presisi QED (g-2, Lamb shift, α) dikaji di Buku 37 dan renormalisasi penuh di Buku 39.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 36: aturan Feynman &amp; kalkulasi scattering</li>
    <li>Buku 37: QED presisi, g-2, konstanta α ≈ 1/137, Lamb shift</li>
    <li>Buku 39: renormalisasi UV dan grup renormalisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur modular seri Fisika Kuantum memastikan setiap langkah teoretis dibangun sistematis tanpa melompat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa pemahaman propagator, trace, dan parameterisasi Feynman ke bab awal Buku 37. Langkah: tetap gunakan konvensi Peskin-Schroeder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koreksi vertex 1-loop yang baru dikenalkan di Bab 13 akan menjadi tokoh utama perhitungan g-2 di Buku 37. Latihan: Apa fokus utama Buku 37 berikutnya? Kunci: QED, momen magnetik anomali g-2, α ≈ 1/137, dan pergeseran Lamb.</p>

  <h4>Batas Cakupan</h4>
  <p>Mematuhi batas cakupan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian seri. Sumber rujukan: sintesis lintas bab dari Peskin &amp; Schroeder (1995/2018), Schwartz (2014), dan Lancaster &amp; Blundell (2014); jembatan seri Stepping-Stone.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Blueprint Buku 36</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup buku dengan merangkum kesatuan visual dan aljabar diagram Feynman sebagai bahasa universal fisika partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu gambar mewakili satu integral eksak</li>
    <li>Simetri silang mempersatukan banyak reaksi</li>
    <li>Siap masuk ke Putaran 3: Buku 37</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Feynman berhasil mengubah perhitungan integral medan kuantum yang menakutkan menjadi alat intuisi visual yang jernih dan terstruktur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rute lanjut: Buku 35 → Buku 36 → Buku 37. Langkah: lanjutkan estafet pembangunan ke Buku 37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bahkan di fisika zat padat dan gravitasi kuantum, bahasa diagram propagator dan vertex tetap menjadi alat komunikasi utama antar ilmuwan. Latihan: Sebutkan satu konstanta fundamental yang akan dikupas tuntas di Buku 37. Kunci: Konstanta struktur halus α ≈ 1/137.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Blueprint Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Siap lanjut ke BB37. Sumber rujukan: sintesis lintas bab dari Peskin &amp; Schroeder (1995/2018), Schwartz (2014), dan Lancaster &amp; Blundell (2014); jembatan seri Stepping-Stone.</p>

  </details>

</details>
