<h1>Pendinginan Laser dan Jebakan Magneto-Optik Atom (MOT)</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Doppler cooling; red detuning; keseimbangan Doppler; MOT enam sinar; aplikasi optik kisi dan atom ultradingin. TIDAK membahas kondensasi Bose-Einstein lebih jauh (dibahas di cabang Fisika Kuantum).</p>

<h2>Daftar Pustaka Utama</h2>

<ol>

  <li>Foot, C. J. (2005). <em>Atomic Physics</em> (Oxford Master Series in Physics). Oxford University Press. ISBN 978-0-19-850696-6. <a href="https://global.oup.com/academic/product/atomic-physics-9780198506966">https://global.oup.com/academic/product/atomic-physics-9780198506966</a></li>

  <li>Metcalf, H. J., &amp; van der Straten, P. (1999). <em>Laser Cooling and Trapping</em> (Graduate Texts in Contemporary Physics). Springer. ISBN 978-0-387-98728-6. <a href="https://www.vitalsource.com/products/laser-cooling-and-trapping-harold-j-metcalf-peter-van-v9781461214700">https://www.vitalsource.com/products/laser-cooling-and-trapping-harold-j-metcalf-peter-van-v9781461214700</a></li>

</ol>

<details>
<summary><h2>Bab 1: Momentum Foton dan Tekanan Radiasi Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan dasar mekanis interaksi cahaya resonan dengan atom dua tingkat yang menghasilkan gaya hamburan terarah.</p>

  <details>
  <summary><h3>A. Gaya hamburan radiasi pada atom dua tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar gaya hamburan tunak dari laju absorpsi foton dan emisi spontan pada atom dua tingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi siklik tertutup antara tingkat dasar dan tereksitasi</li>
    <li>Arah momentum absorpsi searah vektor gelombang laser</li>
    <li>Rerata momentum emisi spontan bernilai nol per siklus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya hamburan F_scatt menyatakan transfer momentum rata-rata per satuan waktu ke atom. Vektor gelombang k = 2π/λ menentukan arah dan skala momentum foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_scatt = ħk Γ ρ_ee = (ħk Γ / 2) [s_0 / (1 + s_0 + (2δ/Γ)²)]. Langkah: tentukan s_0 = I/I_sat, hitung detuning ternormalisasi 2δ/Γ, lalu kalikan energi momentum foton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada resonansi (δ = 0) dengan s_0 = 1 untuk Rb-87 (λ = 780,24 nm, Γ/2π = 6,065 MHz), F_scatt = ħkΓ/4 = 8,09 × 10^-21 N. Latihan: Hitung F_scatt saat s_0 = 2 dan δ = 0. Kunci: 1,08 × 10^-20 N.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gaya dipol konservatif dari gradien intensitas laser jauh dari resonansi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi perhitungan percepatan maksimum dan efek Doppler pada bab berikutnya. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Momentum foton tunggal dan laju pentalan atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan perubahan kecepatan atom akibat satu kali absorpsi foton pada transisi D2 alkali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momentum foton p = h/λ pada panjang gelombang optik</li>
    <li>Kekekalan momentum linear saat penyerapan tunggal</li>
    <li>Kecepatan pentalan v_r sebagai kuantum perubahan laju atom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan pentalan v_r = ħk/m menunjukkan seberapa besar laju atom berubah saat menyerap satu foton. Besaran ini kecil dibandingkan kecepatan termal ruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>v_r = h / (m λ). Langkah: hitung massa isotop dalam kg dari satuan massa atom, kemudian bagi konstanta Planck dengan hasil kali massa dan panjang gelombang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 pada λ = 780,24 nm (m = 86,909 u), v_r = 5,88 mm/s. Latihan: Hitung v_r untuk Na-23 pada λ = 589,16 nm. Kunci: 29,46 mm/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pentalan non-relativistik pada satu dimensi propagasi foton.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis gaya hamburan dengan skala diskrit tiap peristiwa serapan. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Bloch optik dan populasi keadaan tereksitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan populasi tunak keadaan tereksitasi ρ_ee dari persamaan gerak matriks kerapatan dua tingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi Rabi Ω sebagai ukuran kuat kopling medan listrik</li>
    <li>Laju peluruhan spontan Γ pada suku diagonal</li>
    <li>Konstanta koherensi optik dan solusi tunak dρ/dt = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kerapatan ρ merangkum populasi (ρ_gg, ρ_ee) dan koherensi fase (ρ_ge, ρ_eg). Detuning laser δ = ω_L - ω_0 mengukur simpangan frekuensi terhadap resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ρ_ee = (Ω²/4) / (δ² + Γ²/4 + Ω²/2). Langkah: substitusi Ω² = s_0 Γ²/2, kemudian sederhanakan penyebut ke bentuk Lorentzian yang diperlebar daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila Ω = Γ dan δ = 0, ρ_ee = (1/4)/(1/4 + 1/2) = 0,333. Latihan: Tentukan ρ_ee ketika Ω = Γ dan δ = Γ/2. Kunci: 0,250.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi aproksimasi gelombang putar (RWA) berlaku untuk detuning kecil dibanding ω_0.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ρ_ee langsung dipakai dalam rumus gaya hamburan radiasi. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Parameter saturasi intensitas dan lebar garis alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ambang intensitas saturasi I_sat dan pelebaran daya profil absorpsi Lorentzian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi I_sat = πhcΓ/(3λ³) dari laju emisi spontan</li>
    <li>Hubungan lebar penuh setengah maksimum FWHM dengan s_0</li>
    <li>Batas jenuh ρ_ee menuju 0,5 pada intensitas sangat tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas saturasi I_sat menandai titik ketika laju stimulasi sebanding dengan peluruhan spontan. Parameter saturasi s_0 = I/I_sat bersifat tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Γ_eff = Γ √(1 + s_0). Langkah: hitung I_sat dari λ dan waktu hidup τ = 1/Γ, tentukan s_0 = I/I_sat, lalu evaluasi lebar garis efektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 dengan I_sat = 1,67 mW/cm² dan I = 5,01 mW/cm², s_0 = 3,00 sehingga Γ_eff = 2Γ = 12,13 MHz. Latihan: Tentukan s_0 agar Γ_eff = 3Γ. Kunci: s_0 = 8,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelebaran Doppler akibat gerak termal kolektif uap.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar penentuan lebar garis efektif pada pendinginan molasses. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Hamburan spontan versus emisi terstimulasi dalam pendinginan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran disipatif emisi spontan dengan sifat reversibel emisi terstimulasi pada gerak atom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transfer momentum searah pada absorpsi dari berkas laser</li>
    <li>Sifat isotropik emisi spontan yang merata nol</li>
    <li>Penghapusan energi kinetik melalui siklus absorpsi-emisi spontan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hamburan spontan bersifat ireversibel karena foton dipancarkan ke sudut ruang acak 4π steradian. Emisi terstimulasi memancarkan foton searah berkas sehingga tidak membuang momentum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δp_siklus = ħk - ħk_s, dengan nilai harap ⟨ħk_s⟩ = 0. Langkah: bandingkan perubahan energi kinetik total dan fluktuasi kuadrat momentum untuk N siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melambatkan atom Rb-87 dari v = 300 m/s dengan v_r = 5,88 mm/s dibutuhkan N = v/v_r = 51.020 foton. Latihan: Hitung jumlah foton untuk mengurangi laju sebesar 120 m/s. Kunci: 20.408 foton.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau proses pada satu sumbu linear sebelum masuk ke ruang tiga dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat kuantum emisi spontan dengan difusi momentum di Bab 3. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>F. Batas percepatan maksimum gaya radiasi untuk Rubidium-87</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung percepatan deselerasi maksimum a_max dan panjang lintasan henti minimum atom alkali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas asimtotik laju hamburan Γ/2 saat s_0 tak hingga</li>
    <li>Skala percepatan a_max dalam satuan gravitasi g</li>
    <li>Panjang henti balok atom termal dari kinematika lurus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Percepatan maksimum a_max tercapai ketika ρ_ee jenuh pada 0,5. Gaya tidak dapat melampaui ħkΓ/2 karena waktu hidup keadaan tereksitasi membatasi siklus emisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>a_max = ħkΓ / (2m); L_min = v_0² / (2 a_max). Langkah: evaluasi a_max dalam m/s², lalu hitung jarak minimum menghentikan atom dari laju awal v_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87, a_max = 1 × 10^5 m/s² (sekitar 1 × 10^4 g). Dari v_0 = 300 m/s, L_min = 40,1 cm. Latihan: Hitung L_min untuk v_0 = 200 m/s. Kunci: 17,8 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan pergeseran frekuensi Doppler selama perlambatan yang kelak diatasi Zeeman slower.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 sekaligus menjembatani kebutuhan red detuning pada Bab 2. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Efek Doppler Optik dan Red Detuning</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara frekuensi laser digeser ke bawah resonansi agar atom bergerak menyerap foton dari arah hadapan.</p>

  <details>
  <summary><h3>A. Pergeseran frekuensi Doppler untuk berkas laser berlawanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan frekuensi efektif yang dirasakan atom bergerak relatif terhadap dua berkas kontra-propagasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atom menghadap berkas mengalami pergeseran frekuensi biru</li>
    <li>Atom menjauhi berkas mengalami pergeseran frekuensi merah</li>
    <li>Detuning efektif δ_eff = δ ∓ k·v</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek Doppler non-relativistik menggeser frekuensi sudut cahaya sebesar -k·v pada kerangka diam atom. Tanda negatif berlaku untuk berkas yang merambat berlawanan dengan kecepatan v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>δ_+ = δ - kv (berkas lawan arah v &gt; 0); δ_- = δ + kv (berkas searah). Langkah: kalikan k = 2π/λ dengan komponen kecepatan v_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (λ = 780,24 nm) dan v_z = 5 m/s, Δν_D = v_z/λ = 6,41 MHz. Latihan: Hitung Δν_D saat v_z = 2,5 m/s. Kunci: 3,20 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup Doppler orde pertama (v/c sangat kecil).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input utama bagi model gaya hambat pada subbab berikutnya. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Makna fisis red detuning terhadap resonansi transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis alasan frekuensi laser harus berada di bawah resonansi (δ &lt; 0) untuk menghasilkan pendinginan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resonansi selektif kecepatan bagi atom yang datang mendekat</li>
    <li>Penekanan absorpsi foton dari berkas pendorong belakang</li>
    <li>Peran blue detuning yang justru memicu pemanasan termal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Red detuning berarti ω_L &lt; ω_0 sehingga δ = ω_L - ω_0 bernilai negatif. Kondisi ini memastikan atom yang bergerak menuju sumber laser tergeser lebih dekat ke puncak resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat resonansi: δ - kv = 0, memberikan v_res = δ/k &lt; 0 pada berkas +z. Langkah: periksa tanda δ sebelum mengevaluasi gaya bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat δ/2π = -6,065 MHz pada Rb-87, atom dengan laju |v| = 4,73 m/s berada tepat pada puncak resonansi berkas depan. Latihan: Hitung |v_res| jika δ/2π = -12,13 MHz. Kunci: 9,46 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pergeseran AC Stark akibat intensitas laser tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal gaya pendingin berlawanan arah kecepatan. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Gaya hambat linear pada atom bergerak lambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan pendekatan linear F(v) ≈ -βv dari selisih dua gaya hamburan berlawanan arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi Taylor orde pertama untuk |kv| jauh di bawah Γ</li>
    <li>Penjumlahan aljabar F_+ dan F_- dengan s_0 identik</li>
    <li>Kestabilan gaya pemulih kecepatan menuju v = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya total pada atom merupakan superposisi dorongan dua berkas kontra-propagasi. Di sekitar v = 0, kemiringan kurva gaya bernilai negatif saat δ &lt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_tot(v) = F_+(v) - F_-(v) ≈ 8 ħk² s_0 (δ/Γ) v / [1 + s_0 + (2δ/Γ)²]². Langkah: evaluasi faktor dalam kurung untuk nilai δ dan s_0 yang diberikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada δ = -Γ/2 dan s_0 = 1, penyebut kuadrat bernilai 9 sehingga F/v = -4ħk²/9. Untuk Rb-87, nilai ini -2,05 × 10^-21 N·s/m. Latihan: Hitung F(v) pada v = 0,2 m/s. Kunci: -4,10 × 10^-22 N.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan linear hanya akurat untuk laju atom |v| &lt; Γ/(4k).</p>

  <h4>Keterkaitan</h4>
  <p>Membentuk dasar definisi koefisien gesek β pada subbab D. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Koefisien gesek optik beta dan waktu redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta gesek β dan waktu relaksasi kecepatan τ_d = m/β pada molasses satu dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan F = -βv dengan persamaan gerak dv/dt = -(β/m)v</li>
    <li>Nilai maksimum β pada detuning δ = -Γ/2</li>
    <li>Skala waktu pendinginan orde puluhan mikrodetik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien gesek optik β (N·s/m) analog dengan hambatan viskos cairan kental. Waktu redaman τ_d menyatakan lama waktu laju atom menyusut ke 1/e nilai awalnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>β = -4 ħk² s_0 (2δ/Γ) / [1 + s_0 + (2δ/Γ)²]²; τ_d = m/β. Langkah: periksa positifnya β saat δ &lt; 0, lalu bagi massa atom dengan β.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada s_0 = 0,5 dan δ = -Γ/2 untuk Rb-87, β = 1,56 × 10^-21 N·s/m sehingga τ_d = m/β = 92,4 μs. Latihan: Hitung laju sisa dari v_0 = 1 m/s setelah 92,4 μs. Kunci: 0,368 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan pemanasan difusi stokastik yang dibahas pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada persamaan kesetimbangan Doppler. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Rentang kecepatan tangkap dari profil Lorentzian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan batas kecepatan tangkap atom v_c tempat gaya hambat mencapai nilai puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar profil kecepatan sebanding dengan Γ/(2k)</li>
    <li>Pengaruh pelebaran daya s_0 terhadap lebar tangkap</li>
    <li>Kegagalan pengereman atom cepat di luar kurva Lorentzian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan tangkap v_c adalah laju terbesar tempat atom masih merasakan perlambatan signifikan dari pasangan berkas molasses. Atom di atas v_c melintas tanpa tertangkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>v_c ≈ Γ √(1 + s_0) / (2k). Langkah: hitung Γ/(2k) dalam m/s lalu kalikan faktor pelebaran daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 pada s_0 = 0, v_c ≈ 2,37 m/s; saat s_0 = 3, v_c ≈ 4,73 m/s. Latihan: Tentukan v_c untuk Na-23 (λ = 589,16 nm, Γ/2π = 9,795 MHz) pada s_0 = 0. Kunci: 2,89 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk molasses murni tanpa gradien medan magnet.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke kajian keseimbangan pemanasan-pendinginan pada Bab 3. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Molasses Optik Satu Dimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas keseimbangan gaya viskos dan pemanasan difusi momentum dari emisi spontan acak.</p>

  <details>
  <summary><h3>A. Konfigurasi dua berkas laser kontra-propagasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tata letak optik dua sinar berlawanan arah dengan intensitas dan detuning seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolimasi diameter berkas agar menutupi volume interaksi</li>
    <li>Penyeimbangan daya optik melalui pembagi berkas polarisasi</li>
    <li>Dampak ketidakseimbangan intensitas terhadap kecepatan hanyut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Molasses optik 1D dibentuk oleh dua gelombang datar dengan vektor gelombang +k dan -k. Atom merasakan lingkungan seperti cairan kental yang meredam laju gerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔI/I = (I_+ - I_-)/(I_+ + I_-); laju hanyut v_d ≈ (ΔI/I) Γ/(4k). Langkah: hitung rasio ketidakseimbangan intensitas lalu kalikan skala kecepatan alami.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketidakseimbangan daya 2% pada Rb-87 (Γ/4k = 1,18 m/s) menimbulkan v_d = 0,024 m/s. Latihan: Berapa v_d bila ΔI/I = 5%? Kunci: 0,059 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek interferensi polarisasi spasial.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis keseimbangan gaya dan difusi momentum berikutnya. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan gaya hamburan terhadap kecepatan atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kurva gaya total F(v) lengkap terhadap kecepatan dan menentukan stabilitas titik nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan profil Lorentzian simetris di +δ/k dan -δ/k</li>
    <li>Kemiringan negatif stabil di sekitar titik asal v = 0</li>
    <li>Rentang kecepatan di mana gaya hambat turun menjadi setengah puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada plot F(v) terhadap v, dua puncak berlawanan tanda muncul di sekitar ±δ/k. Titik setimbang v = 0 bersifat stabil karena simpangan kecil selalu ditarik kembali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dF/dv|_{v=0} = -β &lt; 0 (stabil). Langkah: evaluasi F pada v = 0,5 m/s, 2 m/s, dan 5 m/s untuk memastikan transisi dari rezim linear ke peluruhan ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada δ = -Γ/2 dan s_0 = 1 untuk Rb-87, F(v) memuncak di v ≈ -2,37 m/s sebesar +0,27 ħkΓ. Latihan: Tentukan tanda F(v) saat v = +3 m/s pada δ &lt; 0. Kunci: Negatif (mengerem).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada intensitas rendah hingga sedang di mana aproksimasi penjumlahan tak koheren sah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas mekanik dengan model difusi termal. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Fluktuasi momentum dari emisi spontan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gerak acak (random walk) momentum atom akibat arah emisi spontan yang isotropik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rerata langkah momentum bernilai nol tetapi varians positif</li>
    <li>Laju pertumbuhan kuadrat momentum d⟨p²⟩/dt</li>
    <li>Peran emisi spontan sebagai sumber pemanasan intrinsik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun rata-rata gaya emisi spontan nol, nilai harap kuadratnya tidak nol. Setiap siklus absorpsi dan emisi menambah energi kinetik acak sebesar (ħk)²/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨Δp²⟩ = N (ħk)² (1 + α), dengan α faktor geometri emisi dipol (rata-rata 1). Langkah: kalikan total laju hamburan R_scatt dari kedua berkas dengan (ħk)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 dengan R_scatt = 10^7 s^-1 per berkas, total laju perubahan ⟨p²⟩ adalah 4 × 10^7 (ħk)² s^-1. Latihan: Hitung peningkatan laju rms v_rms selama 100 μs dari keadaan diam. Kunci: 0,37 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan korelasi foton sub-Poissonian yang kecil pada s_0 rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan koefisien difusi D_p pada subbab selanjutnya. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Koefisien difusi momentum dan pemanasan atomik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai koefisien difusi D_p dan laju kenaikan energi kinetik dalam molasses optik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi D_p = (1/2) d⟨p²⟩/dt untuk difusi 1D</li>
    <li>Kontribusi absorpsi dan emisi spontan pada D_p</li>
    <li>Laju pemanasan termal dE/dt = D_p / m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien difusi momentum D_p (kg²·m²/s³) mengukur kecepatan penyebaran distribusi momentum. Nilai D_p berbanding lurus dengan intensitas total cahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>D_p = (ħk)² (R_+ + R_-) ≈ ħ²k² Γ s_0 / [1 + s_0 + (2δ/Γ)²]. Langkah: substitusi s_0 dan 2δ/Γ pada kondisi setimbang v ≈ 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 pada s_0 = 0,2 dan δ = -Γ/2, penyebut bernilai 2,2 sehingga D_p = 0,091 ħ²k²Γ. Latihan: Hitung dE/dt = D_p/m dalam satuan μK/ms (bagi k_B). Kunci: 34,9 μK/ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi s_0 kecil sehingga suku fluktuasi emisi terstimulasi dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan β untuk menurunkan suhu Doppler di Bab 4. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Persamaan Fokker-Planck untuk distribusi kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan evolusi fungsi distribusi P(p,t) melalui keseimbangan aliran drift dan difusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku arus drift -(β/m) p P(p,t)</li>
    <li>Suku difusi -D_p ∂P/∂p dalam ruang momentum</li>
    <li>Solusi stasioner distribusi Gaussian Maxwell-Boltzmann</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Fokker-Planck menghubungkan redaman deterministik dan difusi acak. Di keadaan tunak, arus total bernilai nol sehingga suhu efektif atom konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>∂P/∂t = ∂[(β/m) p P]/∂p + D_p ∂²P/∂p². Solusi tunak: P(p) ∝ exp(-p² / (2 m k_B T)) dengan k_B T = D_p / β.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio D_p/β = 2,02 × 10^-27 J setara dengan suhu T = (D_p/β)/k_B = 146 μK. Latihan: Jika D_p tetap dan β naik dua kali lipat, berapa suhu akhir barunya? Kunci: 73 μK.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi analitik mengasumsikan β dan D_p tidak bergantung momentum di dekat p = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi penurunan batas suhu Doppler pada Bab 4. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas Suhu Doppler dan Keseimbangan Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan suhu terendah teori Doppler dan membandingkannya pada beberapa isotop atom alkali.</p>

  <details>
  <summary><h3>A. Penurunan suhu Doppler minimum dari rasio difusi dan gesek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan analitik T_D dari keseimbangan laju pendinginan dan pemanasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan k_B T = D_p / β pada keadaan tunak</li>
    <li>Pengurangan faktor s_0 pada batas intensitas rendah</li>
    <li>Ketergantungan suhu akhir terhadap fungsi detuning</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu Doppler T_D adalah batas teoretis minimum untuk pendinginan atom dua tingkat. Besar T_D hanya ditentukan oleh lebar garis alami Γ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>k_B T(δ) = (ħΓ/4) [(1 + (2δ/Γ)²) / (-2δ/Γ)]. Langkah: tulis x = -2δ/Γ &gt; 0 sehingga fungsi menjadi (x + 1/x)/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi T(δ) untuk Rb-87 (ħΓ/2k_B = 145,5 μK) saat x = 2 (δ = -Γ): T = 145,5 × (2,5/2) = 181,9 μK. Latihan: Hitung T saat x = 0,5 (δ = -Γ/4). Kunci: 181,9 μK.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada rezim intensitas rendah (s_0 jauh lebih kecil dari 1).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penentuan nilai optimum detuning pada subbab B. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Kondisi detuning optimal setengah lebar garis alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara kalkulus bahwa suhu minimum dicapai tepat pada δ = -Γ/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan pertama fungsi f(x) = (x + 1/x)/2 sama dengan nol</li>
    <li>Nilai minimum global T_D = ħΓ / (2 k_B)</li>
    <li>Dampak pelebaran daya terhadap kenaikan suhu efektif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi simetris (x + 1/x)/2 mencapai nilai minimum tunggal sebesar 1 pada x = 1. Hal ini setara dengan detuning laser setengah lebar garis alami di bawah resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>df/dx = (1 - 1/x²)/2 = 0 ⇒ x = 1 ⇒ δ = -Γ/2; T_D = ħΓ / (2 k_B). Langkah: sertakan koreksi intensitas (1 + s_0) untuk laser kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan s_0 = 1 dan δ = -Γ/2 untuk Rb-87, suhu naik menjadi 291 μK pada pendekatan klasik linier. Latihan: Tentukan nilai δ/2π optimal untuk Cs-133 (Γ/2π = 5,223 MHz). Kunci: -2,612 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek sub-Doppler akibat struktur tingkat hiperhalus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan angka pada perbandingan spesies atom alkali. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Nilai suhu Doppler untuk Na-23, Rb-87, dan Cs-133</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan batas suhu Doppler dan kecepatan termal rms untuk tiga atom alkali populer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu Doppler bergantung murni pada laju peluruhan spontan Γ</li>
    <li>Kecepatan Doppler v_D = √(k_B T_D / m)</li>
    <li>Hubungan waktu hidup keadaan tereksitasi terhadap T_D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom dengan lebar garis alami lebih sempit memiliki batas suhu Doppler lebih rendah. Sebaliknya, massa isotop yang lebih besar menghasilkan kecepatan rms lebih kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_D = ħΓ / (2 k_B); v_D = √(k_B T_D / m). Langkah: hitung T_D dalam μK lalu evaluasi v_D dalam cm/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Na-23 memiliki T_D = 235,0 μK; Rb-87 memiliki T_D = 145,5 μK; Cs-133 memiliki T_D = 125,3 μK. Latihan: Hitung kecepatan rms 1D v_D untuk Rb-87. Kunci: 11,8 cm/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai berlaku untuk transisi tertutup D2 masing-masing unsur.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi tolok ukur bagi hasil eksperimen aktual pada subbab D. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Deviasi eksperimen awal dari prediksi teori Doppler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis temuan suhu awan atom di bawah batas Doppler yang memicu lahirnya teori sub-Doppler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran Lett dkk. (1988) pada natrium sebesar 43 μK</li>
    <li>Perbedaan signifikan terhadap teori dua tingkat (235 μK)</li>
    <li>Peran struktur sub-tingkat Zeeman dan polarisasi lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen molasses awal menghasilkan awan atom hingga enam kali lebih dingin daripada T_D. Anomali ini membuktikan model atom dua tingkat belum memadai untuk atom alkali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio anomali r = T_eks / T_D. Langkah: bandingkan hasil ukur dengan batas Doppler teoritis untuk mengidentifikasi rezim pendinginan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Natrium terukur pada 43 μK dibanding T_D = 235 μK menghasilkan rasio r = 0,183. Latihan: Jika awan Rb-87 terukur 20 μK, hitung rasio terhadap T_D = 145,5 μK. Kunci: 0,137.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau gejala makroskopik sebelum mekanisme mikroskopik di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca menuju kebutuhan model molasses tiga dimensi. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran suhu awan atom dengan metode time-of-flight</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan suhu awan atom dari pelebaran radius Gaussian selama ekspansi balistik bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mematikan berkas laser dan medan magnet secara serentak</li>
    <li>Evolusi varians posisi σ(t)² = σ_0² + (k_B T / m) t²</li>
    <li>Regresi linear σ² terhadap kuadrat waktu jatuh t²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode time-of-flight (TOF) mengukur suhu tanpa mengganggu keadaan energi selama jatuh bebas. Kemiringan grafik σ² terhadap t² berbanding lurus dengan T/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T = (m / k_B) [σ(t)² - σ_0²] / t². Langkah: ubah radius 1/e² awan ke simpangan baku σ = w/2 lalu hitung gradien terhadap t².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Awan Rb-87 dengan σ_0 = 0,50 mm melebar menjadi σ = 1,30 mm setelah t = 10 ms. Maka T = 150,5 μK. Latihan: Hitung σ saat t = 15 ms bila T = 100 μK dan σ_0 = 0,50 mm. Kunci: 1,55 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan tumbukan antar atom selama fase ekspansi balistik.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada diagnostik karakterisasi MOT di Bab 14. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Molasses Optik Tiga Dimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas konsep redaman ke ruang tiga dimensi menggunakan enam berkas laser ortogonal.</p>

  <details>
  <summary><h3>A. Geometri enam berkas laser ortogonal berlawanan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tata letak tiga pasang berkas pada sumbu x, y, dan z yang saling berpotongan tegak lurus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persilangan ketiga sumbu di pusat ruang vakum</li>
    <li>Pembagian intensitas merata pada keenam lengan sinar</li>
    <li>Volume interaksi ditentukan oleh irisan ketiga diameter berkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Molasses 3D terbentuk di daerah tumpang tindih tiga pasangan berkas kontra-propagasi. Setiap komponen kecepatan v_x, v_y, v_z mengalami perlambatan lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_overlap ≈ (4/3) π r_b³ (pendekatan sferis untuk radius berkas r_b). Langkah: hitung intensitas total I_tot = 6 I_beam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika daya tiap berkas 10 mW dengan diameter 2 cm (r = 1 cm), I_beam = 3,18 mW/cm² dan I_tot = 19,1 mW/cm². Latihan: Hitung s_0 total untuk Rb-87 (I_sat = 1,67 mW/cm²). Kunci: 11,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi profil intensitas seragam (flat-top) pada daerah pusat.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan besar parameter saturasi efektif dalam ruang 3D. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Koppel kecepatan dan gesek isotropik dalam ruang 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pengaruh parameter saturasi total dari keenam berkas terhadap penurunan gesek tiap sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek saturasi silang antar pasangan sumbu x, y, dan z</li>
    <li>Koefisien gesek β_3D sedikit lebih kecil daripada 1D pada I yang sama</li>
    <li>Arah gaya viskos selalu antiparalel vektor kecepatan v</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom yang sedang menyerap foton dari sumbu x juga terkena cahaya dari sumbu y dan z. Intensitas total menaikkan s_0 efektif di penyebut rumus gaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_i ≈ -β_3D v_i dengan β_3D = -4 ħk² s_0 (2δ/Γ) / [1 + 6 s_0 + (2δ/Γ)²]². Langkah: bandingkan penyebut dengan kasus 1D untuk melihat pengaruh saturasi silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada s_0 = 0,2 per berkas dan δ = -Γ/2, penyebut 3D menjadi (1 + 1,2 + 1)² = 10,24 dibanding 1D sebesar 1,96. Latihan: Tentukan rasio β_3D/β_1D pada kondisi tersebut. Kunci: 0,191.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek interferensi koheren antara berkas berbeda sumbu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman tentang redaman termal sebelum bahasan difusi ruang. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Interferensi polarisasi dan gradien medan listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pola interferensi gelombang berdiri yang muncul saat enam berkas saling bertemu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi medan listrik bergantung fase relatif sinar</li>
    <li>Modulasi lokal polarisasi antara linear dan sirkuler</li>
    <li>Pengaruh getaran cermin terhadap pergeseran kisi cahaya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi enam berkas koheren membentuk kisi intensitas dan polarisasi berperiode skala panjang gelombang. Pola ini menjadi sumber pergeseran AC Stark lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δx_fringe = λ / 2. Langkah: hitung jarak antar simpul intensitas untuk berkas laser yang bersilangan 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (λ = 780,24 nm), periode kisi cahaya adalah λ/2 = 390,12 nm. Latihan: Hitung periode kisi untuk Na-23 (λ = 589,16 nm). Kunci: 294,58 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan lengkap Hamiltonian atom dalam kisi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung untuk mekanisme pendinginan Sisyphus pada Bab 6. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Ketiadaan gaya pemulih posisi pada molasses murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan awan atom tetap menyebar perlahan meski kecepatan termalnya sangat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya optik molasses hanya bergantung pada v, bukan posisi r</li>
    <li>Tidak ada titik minimum potensial ruang di pusat berkas</li>
    <li>Atom mengalami gerak Brown teredam (overdamped)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Molasses optik mendinginkan distribusi momentum tetapi tidak menjebak atom. Karena tidak terdapat gaya pegas -κr, fluktuasi acak membuat atom melayang keluar zona sinar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨r²(t)⟩ = 6 D_pos t dengan D_pos = k_B T / β. Langkah: hitung D_pos dalam m²/s lalu evaluasi waktu difusi melintasi jari-jari berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T = 100 μK dan β = 1,5 × 10^-21 N·s/m, D_pos = 9,2 × 10^-7 m²/s. Dalam t = 1 s, r_rms = 2,35 mm. Latihan: Hitung r_rms setelah t = 4 s. Kunci: 4,70 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan percepatan gravitasi ke bawah yang juga mempercepat jatuhnya awan.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi perlunya medan magnet kuadrupol untuk jebakan MOT di Bab 8-9. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Waktu tinggal awan atom akibat difusi ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan lamanya atom bertahan di dalam zona tumpang tindih berkas sebelum hilang ke dinding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan waktu tinggal τ_esc ≈ r_b² / (6 D_pos)</li>
    <li>Peningkatan waktu tinggal pada radius berkas yang lebih lebar</li>
    <li>Pengaruh kecepatan jatuh gravitasi pada batas atas waktu tinggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom akan lepas dari wilayah molasses saat jarak difusi atau jarak jatuh gravitasi melampaui jari-jari sinar laser. Biasanya waktu tinggal berkisar ratusan milidetik hingga detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>τ_esc = r_b² / (6 D_pos); jarak jatuh y = (1/2) g t². Langkah: bandingkan batas waktu difusi dan batas waktu gravitasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan r_b = 1 cm dan D_pos = 9,2 × 10^-7 m²/s, τ_esc = 18,1 s, tetapi gravitasi menjatuhkan atom 1 cm dalam t = √(2r_b/g) = 45,2 ms. Latihan: Hitung waktu jatuh gravitasi untuk r_b = 2 cm. Kunci: 63,9 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuangan akibat tumbukan gas latar belakang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan molasses murni dan membuka pintu sub-Doppler. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mekanisme Pendinginan Sub-Doppler</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pendinginan melampaui batas Doppler melalui pemompaan optik dan gradien polarisasi.</p>

  <details>
  <summary><h3>A. Struktur tingkat hiperhalus dan sub-tingkat Zeeman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan multi-tingkat m_F pada atom alkali sebagai prasyarat pendinginan gradien polarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan energi hiperhalus akibat kopling spin inti I dan elektron J</li>
    <li>Sub-tingkat magnetik m_F terdegenerasi tanpa medan magnet</li>
    <li>Aturan seleksi Δm_F = 0, ±1 untuk polarisasi berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan sub-Doppler memanfaatkan struktur multi-tingkat dasar seperti F_g = 2 pada Rb-87. Pergeseran energi cahaya berbeda untuk tiap m_F bergantung pada polarisasi lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔE_LS(m_F) = (ħΩ² / 4δ) C(m_F). Langkah: periksa tanda detuning δ &lt; 0 sehingga pergeseran cahaya menurunkan energi sub-tingkat yang paling kuat berkopling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila Ω/2π = 6 MHz dan δ/2π = -30 MHz, skala ΔE_LS/h = -0,30 MHz (setara 14,4 μK). Latihan: Berapa ΔE_LS/h jika δ diperbesar menjadi -60 MHz? Kunci: -0,15 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas transisi F_g → F_e = F_g + 1 pada aproksimasi detuning besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi visualisasi bukit-lembah potensial pada efek Sisyphus. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi polarisasi lin-perp-lin dalam medan berdiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan variasi polarisasi periodik dari dua gelombang linier ortogonal berlawanan arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polarisasi berubah dari σ⁺, linier, σ⁻, linier tiap λ/8</li>
    <li>Interferensi dua komponen ortogonal menciptakan eliptisitas periodik</li>
    <li>Modulasi spasial energi dasar bagi m_F = -1/2 dan +1/2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua sinar berpolarisasi linier saling tegak lurus merambat berlawanan, intensitas total konstan tetapi polarisasinya berosilasi cepat dalam ruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E(z) = E_0 [x̂ cos(kz) + i ŷ sin(kz)]. Langkah: evaluasi rasio fase pada z = 0, λ/8, λ/4, dan 3λ/8 untuk mengidentifikasi tipe polarisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada λ = 780,24 nm, transisi dari σ⁺ ke σ⁻ berjarak λ/4 = 195,06 nm. Latihan: Tentukan jarak perpindahan dari σ⁺ ke polarisasi linier terdekat. Kunci: 97,53 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan 1D yang merupakan model idealisasi dari interaksi polarisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk menerangkan siklus Sisyphus pada subbab C. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Efek Sisyphus dan pemompaan optik berkala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan siklus kehilangan energi kinetik saat atom terus memanjat bukit potensial cahaya sebelum dipompa turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atom mulai di lembah potensial dan kehilangan laju saat mendaki</li>
    <li>Pemompaan optik paling mungkin terjadi di puncak bukit</li>
    <li>Selisih energi dibuang melalui foton fluoresensi berenergi sedikit lebih tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada mekanisme Sisyphus, atom secara rata-rata selalu mendaki lereng potensial AC Stark dan jatuh kembali ke lembah lewat emisi spontan. Energi kinetik berubah menjadi energi foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔE_siklus ≈ U_0 (kedalaman sumur cahaya); syarat v τ_p ≈ λ/4. Langkah: cocokkan waktu pemompaan optik τ_p dengan jarak λ/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kedalaman potensial U_0/k_B = 15 μK dan atom Rb-87 bergerak pada v = 0,1 m/s, energi kinetik awal adalah 52 μK. Setelah 3 siklus, energi turun di bawah 10 μK. Latihan: Berapa siklus untuk membuang 90 μK jika ΔE = 15 μK/siklus? Kunci: 6 siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek melemah bila atom bergerak terlalu cepat sehingga melewati beberapa puncak sebelum terpompa.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa suhu molasses aktual jauh lebih rendah daripada T_D. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Pendinginan polarisasi sigma-plus sigma-minus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme σ⁺-σ⁻ yang tidak memiliki modulasi kedalaman energi dari efek Sisyphus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polarisasi lokal tetap linier tetapi arah sumbu memutar bak heliks</li>
    <li>Asimetri populasi m_F akibat gerak atom menembus sumbu putar</li>
    <li>Keseimbangan gaya gesek berasal dari perbedaan laju serap σ⁺ dan σ⁻</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua berkas berpolarisasi sirkuler berlawanan menghasilkan medan linier dengan arah putar heliks periode λ/2. Atom bergerak merasakan rotasi kerangka yang memicu ketidakseimbangan populasi spin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ω_rot = k v. Langkah: bandingkan frekuensi rotasi k·v dengan laju pemompaan optik γ_p untuk menilai efisiensi pendinginan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada v = 5 cm/s dan λ = 780,24 nm, ω_rot/2π = v/λ = 64,1 kHz. Latihan: Hitung kecepatan atom agar ω_rot/2π = 100 kHz. Kunci: 7,80 cm/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme tidak bergantung pada bukit AC Stark tetapi menuntut F_g ≥ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pendinginan efektif di geometri MOT enam sinar yang memakai polarisasi sirkuler. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Hubungan kedalaman sumur cahaya terhadap suhu akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan suhu akhir pendinginan sub-Doppler sebagai kelipatan kecil dari kedalaman potensial U_0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala suhu linier terhadap parameter Ω² / |δ|</li>
    <li>Pengurangan intensitas bertahap untuk menekan suhu akhir</li>
    <li>Batas bawah suhu saat mendekati energi pentalan tunggal E_r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan batas Doppler yang konstan, suhu sub-Doppler dapat diturunkan dengan memperkecil rasio I/|δ|. Penurunan berlanjut hingga mendekati batas pentalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>k_B T ≈ C · ħ Ω² / |δ|, dengan konstanta C orde 0,1-0,5 tergantung struktur atom. Langkah: perkecil I atau perbesar |δ| sambil menjaga s_0 tidak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika T = 40 μK pada I = 10 mW/cm² dan δ = -2Γ, menurunkan daya ke I = 2,5 mW/cm² (detuning tetap) memangkas T menjadi sekitar 10 μK. Latihan: Berapa suhu bila δ digandakan ke -4Γ pada I = 10 mW/cm²? Kunci: 20 μK.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum linier gagal bila T mendekati beberapa kali suhu pentalan T_r.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan batas pentalan foton tunggal pada Bab 7. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Batas Pentalan Foton Tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau batas fundamental pendinginan optik yang berasal dari momentum diskrit satu foton.</p>

  <details>
  <summary><h3>A. Definisi kecepatan dan suhu pentalan atomik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skala energi dan suhu pentalan foton tunggal bagi atom alkali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi pentalan E_r = (ħk)² / (2m)</li>
    <li>Suhu pentalan T_r = 2 E_r / k_B</li>
    <li>Keterbatasan fisis bila satu foton emisi mengacak laju atom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu pentalan T_r adalah skala suhu setara energi kinetik atom yang diam setelah menyerap satu foton. Proses emisi spontan acak mencegah pendinginan standar turun di bawah nilai ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_r = ħ² k² / (2m); T_r = ħ² k² / (m k_B). Langkah: hitung k = 2π/λ lalu evaluasi E_r dalam Joule dan suhu dalam nanokelvin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (λ = 780,24 nm), E_r/h = 3,77 kHz dan T_r = 362 nK. Latihan: Hitung T_r untuk Cs-133 (λ = 852,35 nm, m = 132,905 u). Kunci: 198 nK.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rejim di mana energi ikat kisi mengalahkan energi pentalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas bawah pembanding bagi suhu Doppler Bab 4. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan suhu pentalan terhadap suhu Doppler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis rasio besar antara T_D dan T_r untuk memetakan ruang kerja sub-Doppler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>T_D orde ratusan mikrokelvin</li>
    <li>T_r orde ratusan nanokelvin</li>
    <li>Rentang dua hingga tiga orde magnitudo bagi eksperimen presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan lebar antara T_D dan T_r membuka ruang luas bagi teknik Sisyphus, pendinginan Raman, dan pendinginan evaporatif lanjutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R = T_D / T_r = (m Γ) / (2 ħ k²). Langkah: evaluasi rasio menggunakan satuan yang seragam (misalnya keduanya dalam nanokelvin).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Rb-87, T_D/T_r = 1 × 10^5 / 362 ≈ 402. Latihan: Jika T_D = 125 μK dan T_r = 198 nK untuk Cs-133, hitung rasio R. Kunci: 631.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada transisi dipol listrik kuat atom alkali.</p>

  <h4>Keterkaitan</h4>
  <p>Menilai efisiensi berbagai skema pendinginan sub-recoil. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Pendinginan selektif kecepatan dengan resonansi koheren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep keadaan gelap (dark state) dalam skema VSCPT untuk menembus batas pentalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi kuantum keadaan dasar yang terputus dari laser</li>
    <li>Atom dengan p ≈ 0 terjebak di dark state tanpa menyerap foton</li>
    <li>Pengumpulan populasi bertahap di dekat momentum nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Velocity-Selective Coherent Population Trapping (VSCPT) memanfaatkan interferensi kuantum destruktif untuk menghentikan hamburan foton hanya pada atom berkecepatan nyaris nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat resonansi keadaan gelap: |p ≈ 0⟩ terkopel dengan laju hamburan γ_dark ∝ p². Langkah: tingkatkan waktu interaksi τ agar lebar puncak momentum menyempit ∝ 1/√τ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peningkatan waktu interaksi 4 kali lipat mempersempit lebar momentum efektif sekitar faktor 2 (suhu turun faktor 4). Latihan: Bila suhu turun dari 400 nK dengan menaikkan τ sembilan kali lipat, berapa suhu momentum efektifnya? Kunci: Setara 1/3 lebar momentum awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan kualitatif tanpa menuliskan operator evolusi lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan jalan menuju suhu sub-recoil sebelum pendinginan evaporatif. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Pendinginan Raman terpulsasi untuk atom alkali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan penggunaan dua berkas laser Raman berlawanan untuk menggeser atom ke kecepatan mendekati nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi Raman dua foton antara dua tingkat hiperhalus dasar</li>
    <li>Lebar pita efektif sangat sempit akibat tidak adanya peluruhan cepat</li>
    <li>Urutan pulsa terprogram dan pemompaan ulang optik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulsa Raman menyapu momentum atom sebesar 2ħk ke arah v = 0 dengan akurasi sangat tinggi. Atom di dekat v = 0 dijaga tidak tersentuh oleh pulsa berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δp_Raman = 2 ħ k; Δv_Raman = 2 v_r. Langkah: hitung jumlah langkah kecepatan diskrit untuk menurunkan atom dari kecepatan awal ke dekat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (v_r = 5,88 mm/s), satu pulsa Raman menggeser laju sebesar 11,77 mm/s. Latihan: Berapa pulsa Raman minimal untuk mengerem atom dari 58,8 mm/s ke 0? Kunci: 5 pulsa.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas oleh kerapatan optik awan agar foton pemompa ulang tidak memanaskan kembali.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi sub-recoil tanpa mengandalkan perangkap magnetik murni. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Limitasi densitas fase dalam pendinginan laser murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan pendinginan optik tidak cukup untuk mencapai degenerasi kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kerapatan ruang fase D = n λ_dB³</li>
    <li>Panjang gelombang de Broglie termal λ_dB = h / √(2π m k_B T)</li>
    <li>Batasan reabsorpsi foton menahan kepadatan maksimum n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan ruang fase D mengukur tumpang tindih fungsi gelombang termal antar atom. Pendinginan laser murni mentok di sekitar D ≈ 10^-5 akibat pemanasan reabsorpsi cahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>λ_dB = h / √(2π m k_B T); D = n λ_dB³. Langkah: hitung λ_dB pada suhu T lalu pangkatkan tiga dan kalikan kepadatan atom n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 pada T = 100 μK, λ_dB = 18,7 nm; jika n = 10^11 cm^-3 (10^17 m^-3), D = 6,5 × 10^-7. Latihan: Berapa kenaikan D jika T turun 10 kali dan n tetap? Kunci: Naik faktor 31,6 (menjadi 2,06 × 10^-5).</p>

  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas kondensasi Bose-Einstein lebih jauh sesuai batas cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan batas pendinginan optik dan membuka rancangan jebakan ruang Bab 8. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Medan Magnet Kuadrupol dan Pergeseran Zeeman</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan medan magnet tidak seragam untuk memberi ketergantungan posisi pada resonansi atom.</p>

  <details>
  <summary><h3>A. Konfigurasi kumparan anti-Helmholtz tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan struktur sepasang kumparan sejajar berarus berlawanan yang menciptakan titik medan nol di pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus berlawanan menghapus medan B di titik tengah z = 0</li>
    <li>Sumbu simetri aksial z memiliki gradien dua kali lebih kuat</li>
    <li>Persamaan Maxwell ∇·B = 0 memaksa B_r = -(1/2) B&#x27; r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan kumparan anti-Helmholtz berjari-jari R dan berjarak s menghasilkan medan kuadrupol linear di sekitar pusatnya. Titik B = 0 menjadi lokasi keseimbangan jebakan MOT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B(r, z) = B&#x27; (-(x/2) x̂ - (y/2) ŷ + z ẑ). Langkah: pastikan rasio gradien aksial terhadap radial selalu bernilai 2:1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila gradien aksial B&#x27;_z = 15 G/cm, gradien radial B&#x27;_r = 7,5 G/cm. Pada z = 4 mm, |B| = 6 G. Latihan: Hitung |B| pada titik (x=4 mm, y=0, z=0). Kunci: 3 G.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau daerah linier di dekat titik asal |r|, |z| jauh di bawah R.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi perhitungan pergeseran Zeeman linier pada subbab berikutnya. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Gradien medan magnet aksial dan radial linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar gradien aksial B&#x27;_z dari arus, jumlah lilitan, dan geometri kumparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Biot-Savart di sepanjang sumbu simetri kumparan</li>
    <li>Ketergantungan kuat gradien terhadap arus I dan jumlah lilitan N</li>
    <li>Optimalisasi jarak pisah s = √3 R untuk kelinearan maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain kumparan MOT menyeimbangkan kebutuhan gradien tinggi (10-20 G/cm) dengan batas disipasi panas arus listrik pada kabel tembaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B&#x27;_z = (3 μ_0 N I R s) / [2 (R² + (s/2)²)^(5/2)]. Langkah: masukkan parameter geometri dalam meter dan arus dalam Ampere untuk mendapatkan T/m (1 T/m = 100 G/cm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan N = 100 lilitan, R = 0,05 m, s = 0,08 m, I = 3 A menghasilkan gradien aksial sekitar 0,14 T/m (14 G/cm). Latihan: Jika arus dinaikkan ke 4,5 A, berapa gradien barunya? Kunci: 21 G/cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan ketebalan gulungan kawat (model lilitan tipis).</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan penyesuaian kekuatan pegas magnetik MOT di Bab 9. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Efek Zeeman lemah pada transisi tertutup siklik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi sub-tingkat m_F akibat medan magnet lokal yang lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ΔE = g_F μ_B m_F B</li>
    <li>Faktor Lande hiperhalus g_F bagi atom alkali</li>
    <li>Diferensiasi sensitivitas transisi σ⁺ dan σ⁻ terhadap posisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan rendah beberapa Gauss, efek Zeeman bersifat linier terhadap B. Energi sub-tingkat m_F terpecah simetris sehingga transisi optik bergantung posisi atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δω_Z = μ&#x27; B / ħ, dengan μ&#x27; = (g_e m_e - g_g m_g) μ_B. Langkah: evaluasi nilai μ&#x27;/h dalam MHz/G untuk transisi siklik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk transisi siklik Rb-87 (μ&#x27;/h ≈ 1,40 MHz/G) pada B = 10 G, pergeseran Zeeman adalah 14,0 MHz. Latihan: Hitung Δν_Z pada posisi z = 5 mm dengan gradien 12 G/cm. Kunci: 8,40 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rezim Paschen-Back pada medan magnet sangat kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Diterjemahkan langsung menjadi gaya pemulih posisi di Bab 9. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Aturan seleksi polarisasi sirkuler terhadap arah medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan aturan seleksi momentum sudut foton Δm_F = ±1 dengan arah medan B di kedua sisi titik nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Foton σ⁺ menaikkan m_F sebesar +1</li>
    <li>Foton σ⁻ menurunkan m_F sebesar -1</li>
    <li>Pembalikan arah B di z = 0 menukar peran σ⁺ dan σ⁻ secara alami</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena arah B berbalik saat melewati z = 0, atom yang bergeser ke +z selalu lebih dekat resonansi dengan berkas pembalik yang datang dari kanan bila polarisasinya dipilih tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δm_F = +1 untuk penyerapan σ⁺; Δm_F = -1 untuk penyerapan σ⁻ relatif terhadap sumbu kuantisasi lokal. Langkah: pastikan helisitas berkas di +z cocok dengan transisi turun ΔE &lt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk δ &lt; 0 dan atom berada di +z (ΔE_{m=-1} &lt; 0), atom paling kuat menyerap berkas yang menggerakkan transisi Δm = -1 menuju pusat. Latihan: Ke mana arah gaya jika polarisasi berkas salah ditukar? Kunci: Menjauhi pusat (anti-jebakan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan skematis transisi model J=0 → J=1 yang berlaku luas untuk atom alkali.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan inti mekanisme penjebakan MOT. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Kesesuaian gradien medan dengan lebar garis transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jendela gradien medan optimal agar pergeseran Zeeman tidak melebihi lebar garis tangkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran Zeeman di tepi berkas harus sebanding dengan |δ|</li>
    <li>Gradien terlalu rendah membuat gaya pegas lemah</li>
    <li>Gradien terlalu tinggi memperkecil volume tangkap atom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan gradien medan magnet harus selaras dengan lebar garis Γ dan detuning laser δ. Untuk atom alkali umum, gradien optimal berkisar 10-15 G/cm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B&#x27;_opt ≈ |δ| / (μ&#x27; r_eff). Langkah: substitusi detuning tipikal δ = -2Γ dan radius awan tangkap 5 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (μ&#x27;/h = 1,4 MHz/G) dengan |δ|/2π = 12 MHz dan r_eff = 0,6 cm, B&#x27;_opt ≈ 14,3 G/cm. Latihan: Berapa radius tangkap jika B&#x27; dinaikkan ke 24 G/cm pada δ tetap? Kunci: 0,36 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek kompresi sementara CMOT yang dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani rancangan medan magnet ke persamaan gerak MOT di Bab 9. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Prinsip Kerja Jebakan Magneto-Optik MOT</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan gaya gesek Doppler dan pergeseran Zeeman menjadi persamaan gerak osilator teredam.</p>

  <details>
  <summary><h3>A. Mekanisme gaya pemulih bergantung posisi di pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan gaya optik posisi F(z) pada atom diam yang bergeser dari titik nol medan magnet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Detuning efektif δ_± = δ ∓ kv ± μ&#x27; B&#x27; z / ħ</li>
    <li>Selisih hamburan F_+ dan F_- menghasilkan gaya -κz</li>
    <li>Stabilitas potensial harmonik di pusat jebakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MOT, posisi atom mengubah pergeseran Zeeman sehingga menciptakan ketidakseimbangan serapan cahaya yang selalu mendorong atom kembali ke pusat z = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_MOT(z, v) = -β v - κ z, dengan κ = (μ&#x27; B&#x27; / ħk) β. Langkah: hitung dulu β dari parameter molasses lalu kalikan rasio gradien Zeeman terhadap k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan β = 1,5 × 10^-21 N·s/m dan B&#x27; = 15 G/cm untuk Rb-87, μ&#x27;B&#x27;/(ħk) = 10,3 s^-1 sehingga κ = 1,55 × 10^-20 N/m. Latihan: Hitung gaya pemulih pada jarak z = 2 mm. Kunci: -3,10 × 10^-23 N.</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi linier sah selama |μ&#x27;B&#x27;z/ħ| lebih kecil dari Γ.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan sinergi langsung antara Doppler cooling dan gradien medan. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Kombinasi gaya gesek Doppler dan gaya pegas magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kontribusi gaya kecepatan dan gaya posisi pada awan atom tipikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio redaman γ = β/m dan frekuensi sudut ω_0 = √(κ/m)</li>
    <li>Pemeriksaan rezim overdamped (γ &gt; 2ω_0)</li>
    <li>Kembali lambat atom tanpa osilasi bolak-balik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya gesek di dalam MOT sangat kuat dibanding kekakuan pegasnya. Akibatnya atom bergerak seperti bola logam dalam madu yang perlahan merayap turun ke pusat jebakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ω_0 = √(κ/m); γ = β/m; syarat overdamped: γ &gt; 2ω_0. Langkah: evaluasi keduanya dalam rad/s dan s^-1 lalu bandingkan rasio γ/(2ω_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 dengan β = 1,5 × 10^-21 N·s/m dan κ = 1,55 × 10^-20 N/m, γ = 10.395 s^-1 sedangkan ω_0 = 327,7 rad/s. Karena γ &gt;&gt; 2ω_0, gerak sangat overdamped. Latihan: Hitung konstanta waktu relaksasi posisi τ_pos = β/κ. Kunci: 96,8 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan gaya tolak akibat reabsorpsi foton di awan sangat padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemodelan dinamika pemuatan dan stabilitas MOT. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Persamaan gerak osilator teredam pada atom terjebak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan diferensial gerak posisi rata-rata atom menuju titik pusat jebakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan m z̈ + β ż + κ z = 0</li>
    <li>Dua akar karakteristik r_1 ≈ -κ/β (lambat) dan r_2 ≈ -β/m (cepat)</li>
    <li>Skala waktu pemadatan spasial awan orde puluhan milidetik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan atom menuju pusat MOT terbagi dua tahap: pengereman cepat kecepatan dalam mikrodetik, diikuti perayapan lambat posisi dalam puluhan milidetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>z(t) ≈ z_0 exp(-κt / β) pada waktu t &gt;&gt; m/β. Langkah: tentukan τ_pos = β/κ untuk mengestimasi berapa lama awan memadat ke pusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila atom dilepas diam di z_0 = 4 mm dengan τ_pos = 96,8 ms, posisinya setelah 100 ms adalah 1,42 mm. Latihan: Hitung waktu agar z turun menjadi 10% dari nilai awal. Kunci: 223 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Model satu partikel tanpa tumbukan maupun gaya radiasi kolektif.</p>

  <h4>Keterkaitan</h4>
  <p>Memprediksi respons transien saat medan magnet MOT dinyalakan. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Konstanta pegas efektif kappa dan frekuensi jebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh detuning, intensitas, dan gradien medan terhadap nilai κ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>κ berbanding lurus dengan gradien B&#x27;</li>
    <li>Ketergantungan non-monoton κ terhadap detuning δ</li>
    <li>Optimasi rasio gradien terhadap intensitas agar awan kompak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai konstanta pegas κ menentukan seberapa rapat atom dikurung di sekitar titik nol medan. Penyetelan κ memungkinkan kendali ukuran awan atom secara real-time.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>κ = (μ&#x27; B&#x27; / ħk) β(δ, s_0). Langkah: perhatikan bahwa memperkecil |δ| menaikkan κ tetapi mempersempit wilayah tangkap linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gradien dinaikkan dari 10 G/cm ke 20 G/cm pada parameter laser tetap, κ naik tepat dua kali lipat dan frekuensi ω_0 naik √2 kali. Latihan: Hitung persentase kenaikan ω_0 tersebut. Kunci: 41,4%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan koreksi saturasi silang enam sinar secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk memperkirakan ukuran termal awan pada subbab E. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Estimasi radius awan atom menggunakan teorema ekuipartisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran radius Gaussian σ_z awan atom MOT dari suhu T dan konstanta pegas κ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi potensial rata-rata (1/2) κ ⟨z²⟩ = (1/2) k_B T</li>
    <li>Hubungan radius rms σ_z = √(k_B T / κ)</li>
    <li>Batas transisi ke rezim terbatas kepadatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk awan tipis (jumlah atom kecil), interaksi antar atom dapat diabaikan sehingga ukuran awan ditentukan semata oleh keseimbangan energi termal dan pegas magnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ_z = √(k_B T / κ); ukuran penuh FWHM = 2,355 σ_z. Langkah: substitusi T dalam Kelvin dan κ dalam N/m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 pada T = 146 μK dan κ = 1,55 × 10^-20 N/m, σ_z = 0,361 mm (FWHM = 0,85 mm). Latihan: Hitung σ_z jika suhu turun menjadi 36,5 μK akibat sub-Doppler. Kunci: 0,180 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Gagal untuk awan padat di atas 10^8 atom yang dikendalikan gaya tolak reabsorpsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis konfigurasi optik enam sinar pada Bab 10. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Konfigurasi MOT Enam Sinar dan Polarisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur optik enam lengan sinar untuk memastikan keseimbangan gaya dan polarisasi di titik jebakan.</p>

  <details>
  <summary><h3>A. Skema pembagian daya berkas pendingin tiga sumbu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jaringan pembagi berkas polarisasi (PBS) dan pelat setengah gelombang (HWP) untuk membagi daya laser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluaran serat optik menjaga profil mode Gaussian TEM_00</li>
    <li>Pengaturan HWP menentukan rasio daya antar sumbu x, y, dan z</li>
    <li>Menyamakan intensitas di ketiga sumbu utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas MOT sangat bergantung pada keseragaman intensitas keenam berkas. Sistem PBS dan HWP memungkinkan penyesuaian daya tiap sumbu secara halus tanpa memutar laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_refl = I_0 sin²(2θ); I_trans = I_0 cos²(2θ). Langkah: set θ = 22,5° untuk membagi daya 50:50 dan θ = 17,6° untuk rasio 1:2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari daya total 30 mW ke tiga lengan utama, tiap lengan mendapat 10 mW dengan HWP pertama pada θ = 17,6° (10 mW pantul, 20 mW terus). Latihan: Berapa sudut HWP kedua untuk membelah 20 mW menjadi dua berkas 10 mW? Kunci: 22,5°.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan rugi pantulan sekitar 1-2% per elemen optik.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kondisi awal intensitas untuk penyeimbangan polarisasi berikutnya. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Pengaturan pelat seperempat gelombang pada enam lengan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan orientasi sumbu cepat pelat λ/4 (QWP) guna memperoleh polarisasi sirkuler σ⁺ dan σ⁻ murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu cepat miring 45° terhadap polarisasi linier masuk</li>
    <li>Pembalikan helisitas alami saat sinar dipantulkan cermin 0°</li>
    <li>Korelasi polarisasi sumbu aksial vs sumbu radial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sumbu aksial (arah B keluar), polarisasi masuk harus berlawanan dengan pasangan sumbu radial akibat perbedaan tanda gradien kuadrupol (∇·B = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sudut QWP = ±45° relatif terhadap sumbu transmisi PBS. Langkah: periksa orientasi vektor B lokal sebelum menetapkan tanda +45° atau -45°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kesalahan penyetelan sudut QWP sebesar 5° menurunkan kemurnian daya sirkuler dari 100% ke cos²(10°) = 97,0% pada arah yang diinginkan. Latihan: Hitung kemurnian jika meleset 15°. Kunci: 75,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaruh birefringence kaca jendela vakum.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pembentukan anti-jebakan akibat kesalahan polarisasi. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Skema retro-refleksi cermin versus berkas independen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan praktis retro-refleksi dengan kestabilan daya skema enam berkas terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Retro-refleksi memangkas kebutuhan daya laser hingga setengahnya</li>
    <li>Rugi transmisi dua kali melewati jendela vakum menyebabkan ketidakseimbangan daya</li>
    <li>Kompensasi lewat berkas sedikit konvergen pada lengan balik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema retro-refleksi memakai tiga sinar yang dipantulkan kembali melalui QWP ganda sehingga lebih sederhana. Namun rugi daya 5-10% pada jendela menggeser pusat awan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_balik = T_win² R_mir I_datang. Langkah: hitung selisih intensitas relatif (1 - T_win² R_mir) untuk memperkirakan pergeseran pusat jebakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan transmisi jendela T_win = 0,96 dan refleksi cermin R_mir = 0,99, I_balik = 0,912 I_datang (rugi 8,8%). Latihan: Hitung rasio daya balik bila T_win = 0,98 dan R_mir = 0,99. Kunci: 0,951.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas geometri standar enam berkas, bukan tetrahedral MOT.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi panduan penyeimbangan gaya di laboratorium eksperimen. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Toleransi ketidakseimbangan daya terhadap pergeseran pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak pergeseran posisi awan Δz akibat selisih intensitas antar pasangan sinar berlawanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran pusat saat gaya dorong ΔF = κ Δz</li>
    <li>Kerugian simetri bila awan menjauh dari titik nol B</li>
    <li>Ketidaksesuaian pusat MOT dengan titik fokus optik kisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakseimbangan daya membuat awan mencari posisi keseimbangan baru tempat pergeseran Zeeman mengkompensasi perbedaan intensitas cahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δz ≈ (ΔI / I_tot) · (Γ / (2 μ&#x27; B&#x27;)). Langkah: ubah ketidakseimbangan daya menjadi pergeseran frekuensi efektif lalu bagi gradien Zeeman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih daya 4% pada Rb-87 (Γ/2π = 6,07 MHz, μ&#x27;/h = 1,4 MHz/G, B&#x27; = 15 G/cm) menggeser awan sebesar Δz ≈ 0,12 mm. Latihan: Berapa Δz jika B&#x27; diperlemah menjadi 7,5 G/cm? Kunci: 0,24 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Model satu sumbu tanpa efek pembayangan antar atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan pentingnya pengamatan posisi awan saat melakukan pencitraan. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Kompensasi medan magnet bumi dengan kumparan trim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tiga pasang kumparan Helmholtz kecil untuk membatalkan medan magnet latar belakang laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan magnet bumi sekitar 0,3-0,5 G menggeser titik B = 0</li>
    <li>Pergeseran awan saat berpindah dari MOT ke molasses optik</li>
    <li>Penyetelan arus trim guna memaksimalkan waktu pengembangan molasses</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa kompensasi medan latar belakang, posisi nol kuadrupol bergeser dan sub-Doppler cooling terganggu oleh pemisahan Zeeman residu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δz_bg = B_bg / B&#x27;. Langkah: ukur komponen B_x, B_y, B_z dengan fluxgate magnetometer lalu atur arus kumparan trim hingga medan residu &lt; 10 mG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan bumi B_bg = 0,45 G pada gradien 15 G/cm menggeser titik nol MOT sebesar 0,30 mm. Latihan: Berapa pergeseran bila B&#x27; diturunkan ke 5 G/cm saat CMOT? Kunci: 0,90 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pelindung mu-metal penuh yang lazim di jam atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kesiapan medan sebelum pembahasan sistem laser di Bab 11. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sistem Laser Pendingin dan Laser Repump</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan perangkat keras sumber laser sempit dan stabilisasi frekuensi untuk mempertahankan resonansi atom.</p>

  <details>
  <summary><h3>A. Kebutuhan laser repump akibat kebocoran transisi hiperhalus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme hilangnya atom ke tingkat dasar gelap dan fungsi berkas repump untuk mengembalikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi siklik D2 masih memiliki probabilitas eksitasi off-resonansi</li>
    <li>Peluruhan ke tingkat dasar F_g = 1 tidak lagi terserap laser pendingin</li>
    <li>Laser repump memompa balik atom ke siklus pendinginan utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena tingkat hiperhalus tereksitasi F_e = 2 hanya terpisah ratusan MHz dari F_e = 3 pada Rb-87, atom sesekali bocor ke F_g = 1. Tanpa repump, awan MOT hilang dalam milidetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_leak ∝ (Γ / 2 Δ_hf)²; daya repump hanya perlu 5-10% daya pendingin. Langkah: periksa jarak hiperhalus Δ_hf untuk memastikan daya repump cukup memulihkan populasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Rb-87, pemisahan F_e = 2 ke 3 adalah 266,65 MHz sehingga rasio kebocoran kira-kira 1 dari 1000 siklus hamburan. Latihan: Jika R_scatt = 10^7 s^-1, berapa waktu hidup atom tanpa repump? Kunci: Sekitar 0,1 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan khusus struktur D2 atom alkali (Rb-87 dan Cs-133).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rancangan sumber cahaya ganda bagi pengoperasian MOT. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Dioda laser rongga eksternal ECDL untuk lebar pita sempit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan prinsip kisi difraksi konfigurasi Littrow untuk menyempitkan lebar garis laser dioda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Umpan balik optik orde pertama memilih satu mode longitudinal</li>
    <li>Penyempitan lebar garis dari puluhan MHz ke di bawah 1 MHz</li>
    <li>Penyetelan frekuensi halus lewat aktuator piezoelektrik (PZT)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser dioda biasa memiliki lebar garis melebihi Γ atom sehingga tidak efisien. ECDL mengunci panjang gelombang melalui sudut kisi difraksi sehingga selaras dengan transisi atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>λ = 2 d sin θ_L. Langkah: tentukan sudut Littrow θ_L dari kerapatan garis kisi (misalnya 1800 garis/mm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi 1800 garis/mm (d = 555,6 nm) untuk λ = 780,24 nm, sin θ_L = 0,7022 sehingga θ_L = 44,6°. Latihan: Hitung sudut Littrow untuk λ = 852,35 nm pada kisi yang sama. Kunci: 50,1°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur DBR atau fiber laser berdaya tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan sumber laser stabil untuk penguncian frekuensi di subbab C. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Penguncian frekuensi saturasi absorpsi pada sel uap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis teknik bebas Doppler untuk memunculkan puncak referensi setajam lebar garis alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas pompa kuat menjenuhkan kelompok kecepatan atom v_z = 0</li>
    <li>Berkas probe lemah mendeteksi celah transparansi (Lamb dip)</li>
    <li>Puncak persilangan (crossover) di tengah antara dua transisi nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektroskopi absorpsi biasa tertutup pelebaran Doppler ratusan MHz. Saturasi absorpsi menyingkirkan pelebaran tersebut sehingga mengunci laser ke ketelitian sub-MHz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δν_D = (ν_0 / c) √(8 k_B T ln 2 / m). Langkah: bandingkan lebar pelebaran Doppler uap ruang dengan lebar garis alami Γ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 300 K untuk Rb-87 (ν_0 = 384,2 THz), lebar Doppler Δν_D ≈ 512 MHz dibanding Γ/2π = 6,07 MHz. Latihan: Hitung rasio pelebaran Doppler terhadap Γ. Kunci: 84,3.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas prinsip fisis tanpa sirkuit PID elektronik terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan referensi frekuensi mutlak sebelum digeser oleh AOM. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Modulasi frekuensi dengan modulator akusto-optik AOM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan difraksi Bragg pada kristal piezoelektrik untuk menggeser frekuensi dan mengatur daya sinar secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran frekuensi ±f_RF sebesar puluhan hingga ratusan MHz</li>
    <li>Pengaturan waktu mati (shutter) dalam hitungan ratusan nanodetik</li>
    <li>Konfigurasi double-pass untuk menjaga arah berkas konstan saat detuning diubah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AOM bertindak ganda sebagai penggeser frekuensi halus ke wilayah red detuning sekaligus saklar cepat saat eksperimen time-of-flight dimulai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_out = f_in + m f_RF (m = ±1). Langkah: pada konfigurasi double-pass, kalikan pergeseran frekuensi dengan faktor 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser dikunci pada puncak crossover berjarak -133 MHz dari resonansi. AOM double-pass disetel f_RF = +60 MHz agar detuning akhir δ/2π = -133 + 120 = -13 MHz. Latihan: Berapa f_RF agar δ/2π = -6 MHz? Kunci: +63,5 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi difraksi tipikal berkisar 60-85% per lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin presisi detuning untuk proses pendinginan dan pencitraan. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas jangka panjang frekuensi terhadap derau termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh suhu dan arus terhadap pergeseran frekuensi rongga eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi termal dudukan PZT menggeser panjang rongga L</li>
    <li>Kontrol suhu Peltier dengan kestabilan di bawah 1 mK</li>
    <li>Koreksi otomatis menggunakan sinyal error loop umpan balik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas termal dan mekanik sangat menentukan keandalan operasional MOT selama berjam-jam tanpa kehilangan kunci resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δν / ν = -ΔL / L. Langkah: hitung perubahan panjang rongga yang menyebabkan pergeseran 1 MHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rongga L = 2 cm pada ν = 384,2 THz, pergeseran 1 MHz setara ΔL = 52 pm. Latihan: Berapa pergeseran frekuensi jika ΔL = 1 nm? Kunci: 19,2 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan derau akustik frekuensi tinggi yang disaring kontrol arus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek perangkat keras laser sebelum kajian pemuatan atom Bab 12. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemuatan Atom dari Uap Latar Belakang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kinetika penangkapan atom lambat dari uap suhu ruang ke dalam volume perangkap MOT.</p>

  <details>
  <summary><h3>A. Persamaan laju pemuatan dan kehilangan atom dalam MOT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan persamaan diferensial pertumbuhan jumlah atom N(t) beserta solusi eksponensialnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju pemuatan konstan R dari ekor kecepatan lambat uap</li>
    <li>Laju kehilangan satu badan γ_loss N akibat tumbukan gas latar</li>
    <li>Jumlah atom tunak N_ss = R / γ_loss</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah atom di dalam MOT meningkat cepat saat laser dinyalakan hingga laju penangkapan seimbang dengan laju kehilangan akibat tumbukan termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dN/dt = R - γ_loss N ⇒ N(t) = (R/γ_loss)[1 - exp(-γ_loss t)]. Langkah: identifikasi waktu pengisian τ_load = 1/γ_loss.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R = 10^8 s^-1 dan τ_load = 2 s (γ_loss = 0,5 s^-1), maka N_ss = 2 × 10^8 atom. Latihan: Hitung N(t) pada t = 2 s. Kunci: 1,26 × 10^8 atom.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan suku kehilangan dua badan -β_loss N² yang dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter vakum dengan kapasitas awan atom. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Kecepatan tangkap efektif dari distribusi Maxwell-Boltzmann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan fraksi atom uap ruang yang bergerak lebih lambat daripada kecepatan tangkap v_c.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi laju rendah f(v) ∝ v²</li>
    <li>Fraksi atom lambat sangat sensitif terhadap pangkat empat v_c</li>
    <li>Laju pemuatan R ∝ n_bg r_b² v_c⁴ / v_th³</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walau hanya sebagian kecil atom uap ruang yang berada di bawah v_c (sekitar 20-40 m/s), peningkatan kecil ukuran berkas r_b atau kecepatan tangkap mendongkrak R secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>v_c ≈ √(2 a_max r_b). Langkah: evaluasi v_c lalu hitung rasio (v_c / v_th)³ untuk mengestimasi fraksi tertangkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan a_max = 1,11 × 10^5 m/s² dan r_b = 1 cm, v_c ≈ 47,1 m/s (mendekati 25-35 m/s praktis akibat pergeseran Doppler). Latihan: Jika r_b diperbesar 2 kali lipat, berapa faktor kenaikan R (pada v_c ∝ √r_b)? Kunci: 16 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pemodelan perlambatan konstan yang merupakan batas atas teoritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan memakai berkas laser berdiameter besar. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Waktu pengisian awan atom dan jumlah atom tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara waktu muat, tekanan vakum, dan jumlah atom maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan tekanan uap rubidium menaikkan R maupun γ_loss</li>
    <li>Pada batas uap tunggal, N_ss menjadi nyaris tidak bergantung tekanan Rb</li>
    <li>Pentingnya menjaga gas asing non-Rb tetap ultra-rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila tekanan uap hanya berasal dari atom rubidium, baik laju tangkap maupun laju kehilangan sebanding dengan tekanan Rb sehingga rasio N_ss cenderung jenuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>γ_loss = γ_Rb + γ_bg. Langkah: perhatikan bila γ_bg jauh lebih besar daripada γ_Rb, menaikkan tekanan Rb akan menambah N_ss.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika τ_load = 1 s saat tekanan tinggi dan naik ke 5 s saat vakum membaik tanpa kehilangan R dari Zeeman slower, N_ss melonjak 5 kali. Latihan: Bila N_ss = 5 × 10^7 dengan τ_load = 0,8 s, berapa laju pemuatan R? Kunci: 6,25 × 10^7 s^-1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan satu spesies gas dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Menilai kompromi antara kecepatan ulang eksperimen dan jumlah atom. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh tekanan uap rubidium dan vakum ultra-tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kisaran tekanan ruang vakum ultra-tinggi (UHV) yang diperlukan untuk pengoperasian MOT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tekanan latar tipikal 10^-9 hingga 10^-11 Torr</li>
    <li>Penggunaan dispenser alkali dan pompa ion sputter</li>
    <li>Estimasi waktu hidup atom dari penampang lintang tumbukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu tumbukan dengan molekul gas sisa bersuhu ruang (sekitar 300 K) langsung melempar atom ultradingin keluar dari perangkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>τ_life ≈ 1 / (n_gas σ v_rel). Langkah: konversi tekanan P ke rapat molekul n_gas = P/(k_B T) pada T = 300 K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P = 10^-9 Torr (1,33 × 10^-7 Pa), n_gas ≈ 3,2 × 10^13 m^-3. Dengan σ v_rel = 10^-14 m³/s, τ_life ≈ 3,1 s. Latihan: Berapa τ_life saat tekanan turun ke 10^-10 Torr? Kunci: 31 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai penampang lintang σ berbeda untuk H₂, N₂, dan Rb.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat lingkungan untuk jebakan dipol optik di Bab 15. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Pemuatan berkecepatan tinggi dengan Zeeman slower</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan penggunaan tabung medan magnet berubah guna mengerem balok atom termal sebelum masuk MOT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil medan B(z) = B_0 √(1 - z/L) menjaga resonansi sepanjang tabung</li>
    <li>Pemisahan ruang sumber oven dan ruang eksperimen UHV</li>
    <li>Laju pemuatan melampaui 10^9 atom/s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk eksperimen yang membutuhkan miliaran atom dalam vakum ultra-tinggi, MOT diisi oleh balok atom yang telah diperlambat oleh Zeeman slower.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B(z) = B_0 √(1 - z/L), dengan L = v_0² / (2 η a_max). Langkah: pilih faktor efisiensi η ≈ 0,5 agar tidak terjadi kehilangan resonansi akibat fluktuasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengerem atom Rb-87 dari v_0 = 300 m/s dengan η = 0,5 (a = 5,55 × 10^4 m/s²), panjang tabung L = 81 cm. Latihan: Hitung L jika η dinaikkan ke 0,75. Kunci: 54 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail pendinginan melintang 2D sebelum masuk MOT.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek pemuatan atom dan mengarah ke interaksi padat di Bab 13. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Tumbukan dan Batas Kepadatan Awan MOT</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis efek kolektif yang membatasi kepadatan ruang maksimum di dalam jebakan magneto-optik.</p>

  <details>
  <summary><h3>A. Penyerapan ulang foton dan gaya tolak radiasi internal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme tolakan Coulomb semu antar atom akibat pertukaran foton fluoresensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atom terluar menyerap foton yang dipancarkan atom bagian dalam</li>
    <li>Gaya tolak efektif F_rep ∝ r / r³ (mirip hukum Gauss)</li>
    <li>Penciptaan batas kerapatan maksimum sekitar 10^10-10^11 cm^-3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika jumlah atom melewati 10^7, probabilitas foton diserap kembali oleh atom lain sebelum lolos meningkat tajam. Tekanan radiasi internal ini menggembungkan ukuran awan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>n_max ≈ (3/4π) (F_abs / F_rep_skala). Langkah: amati bahwa radius awan mulai tumbuh seperti N^(1/3) alih-alih konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jumlah atom N naik 8 kali dalam rezim densitas tetap (terbatas reabsorpsi), radius awan tumbuh 8^(1/3) = 2 kali lipat. Latihan: Berapa kenaikan radius jika N naik 27 kali? Kunci: 3 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan sferis kerapatan seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Mendorong penggunaan metode dark-spot MOT pada subbab E. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Kehilangan akibat tumbukan perubahan keadaan hiperhalus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan tumbukan inelastis antar dua atom dingin yang melepaskan energi hiperhalus ke energi kinetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relaksasi dari tingkat F_g atas ke F_g bawah melepas ΔE_hf</li>
    <li>Energi ΔE_hf jauh melebihi kedalaman jebakan MOT</li>
    <li>Kedua atom langsung terlempar keluar perangkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada atom rubidium, energi hiperhalus setara ratusan milikelvin. Jika dilepaskan ke energi kinetik saat tumbukan, kecepatan atom jauh melampaui v_c MOT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dN/dt = R - γ N - β_col ∫ n² d³r. Langkah: hitung energi kinetik hasil bagi ΔE_hf/2 per atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Rb-87 (ΔE_hf/h = 6,835 GHz), ΔE_hf/k_B = 328 mK sehingga tiap atom menerima 164 mK energi kinetik. Latihan: Hitung kecepatan pentalan atom Rb-87 tersebut. Kunci: 5,60 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tergantung kuat pada intensitas laser dan keberadaan populasi tingkat tereksitasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan suku kehilangan kuadratik pada dinamika MOT padat. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Tumbukan pelepas energi radiatif pada awan padat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis tumbukan cahaya berbantu (light-assisted collisions) yang melibatkan satu atom tereksitasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial dipol-dipol 1/r³ saat dua atom saling mendekat</li>
    <li>Akselerasi atom menuju jarak dekat sebelum peluruhan spontan</li>
    <li>Pelepasan energi kinetik melebihi kedalaman jebakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat laser menyala, satu atom dapat menyerap foton lalu menarik atom tetangga lewat gaya dipol. Energi potensial yang hilang selama pendekatan berubah menjadi energi kinetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju kehilangan dua badan: Γ_2 = β_lac n. Langkah: evaluasi penurunan waktu hidup efektif bila densitas naik sepuluh kali lipat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan β_lac = 10^-11 cm³/s dan n = 5 × 10^10 cm^-3, laju kehilangan Γ_2 = 0,5 s^-1 (τ_2 = 2 s). Latihan: Berapa τ_2 jika n = 2 × 10^11 cm^-3? Kunci: 0,5 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai β_lac sangat bergantung pada detuning laser pendingin.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan laser MOT dimatikan segera sebelum transfer ke jebakan konservatif. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Kompresi sementara CMOT untuk meningkatkan kepadatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang urutan waktu pemampatan awan selama puluhan milidetik melalui peningkatan detuning dan gradien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperbesar red detuning menurunkan laju hamburan dan reabsorpsi</li>
    <li>Menaikkan gradien B&#x27; memperkeras konstanta pegas κ</li>
    <li>Kepadatan meningkat satu orde magnitudo sebelum fase berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Compressed MOT (CMOT) mengorbankan laju tangkap sementara demi memadatkan awan atom secara tajam sebelum ditransfer ke jebakan dipol optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Durasi tipikal Δt_CMOT = 10-50 ms; δ digeser dari -2Γ ke -5Γ. Langkah: evaluasi rasio penurunan laju reabsorpsi akibat detuning jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggeser δ dari -2Γ ke -6Γ memangkas laju hamburan sekitar faktor (1 + 4)/(1 + 36) ≈ 1/7,4 sehingga reabsorpsi turun tajam. Latihan: Jika radius awan mengecil faktor 2, berapa kali densitas n naik? Kunci: 8 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan kehilangan atom lambat bila waktu CMOT dijaga singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur standar sebelum memuat jebakan dipol di Bab 15. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Dark-spot MOT untuk menekan penyerapan ulang cahaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan titik gelap di pusat berkas repump agar atom padat di tengah berhenti menyerap cahaya pendingin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghalang kecil diletakkan di tengah berkas repump</li>
    <li>Atom di pusat jatuh ke tingkat gelap F_g bawah</li>
    <li>Densitas puncak menembus 10^11 hingga 10^12 cm^-3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengosongkan cahaya repump hanya di inti awan, atom bagian dalam tidak ikut memancarkan maupun menyerap foton sehingga gaya tolak reabsorpsi terhenti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Radius daerah gelap r_dark ≈ 2-4 mm. Langkah: pastikan lapisan luar tetap terkena repump penuh agar proses penangkapan tidak terganggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila densitas awan naik dari 3 × 10^10 cm^-3 menjadi 6 × 10^11 cm^-3 memakai dark-spot MOT, faktor peningkatannya adalah 20 kali. Latihan: Jika volume awan tetap, hitung rasio kenaikan jumlah atom. Kunci: 20 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Banyak diterapkan pada atom natrium dan sesium.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan batas densitas dan mengarah ke karakterisasi Bab 14. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Diagnostik Optik dan Karakterisasi Awan Atom</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teknik pengukuran kuantitatif untuk mengekstrak jumlah atom, densitas kolom, radius, dan suhu.</p>

  <details>
  <summary><h3>A. Pengukuran jumlah atom melalui citra fluoresensi mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total atom N dari daya optik fluoresensi yang ditangkap lensa pengumpul menuju detektor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut ruang efektif lensa Ω_lens = π D² / (16 d²)</li>
    <li>Daya foton P_fl = N ħω_0 R_scatt (Ω_lens / 4π)</li>
    <li>Sensitivitas detektor fotodioda atau kamera CCD</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran fluoresensi bersifat sederhana karena langsung memakai cahaya pendingin MOT yang sedang menyala. Namun ketelitiannya terbatas oleh ketidakpastian s_0 dan ketebalan optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N = P_fl / [ħω_0 R_scatt (Ω_lens / 4π)]. Langkah: hitung fraksi cahaya tertangkap Ω_lens/4π lalu bagi daya terukur dengan daya pancar per atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lensa diameter D = 2,5 cm pada jarak d = 10 cm memiliki Ω_lens/4π = 3,91 × 10^-3. Untuk Rb-87 (E_γ = 2,55 × 10^-19 J) dan R_scatt = 10^7 s^-1, satu atom memberi 9,97 × 10^-15 W; P_fl = 1 μW berarti N = 1,00 × 10^8 atom. Latihan: Berapa P_fl jika N = 5 × 10^7 atom? Kunci: 0,50 μW.</p>

  <h4>Batas Cakupan</h4>
  <p>Akurat untuk awan optik tipis di mana reabsorpsi dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik pencitraan absorpsi di subbab B. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Pencitraan absorpsi bayangan dan kerapatan kolom optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hukum Beer-Lambert pada seberkas cahaya probe resonan untuk mengukur rapat kolom atom n_col(x,y).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio citra dengan atom I_abs terhadap citra referensi I_0</li>
    <li>Optical depth OD(x,y) = -ln(I_abs / I_0)</li>
    <li>Integrasi kerapatan kolom memberikan jumlah atom N mutlak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencitraan absorpsi adalah standar emas karakterisasi atom ultradingin karena hasilnya tidak bergantung pada efisiensi pengumpulan sudut lensa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>OD(x,y) = -ln[(I_abs - I_bg)/(I_0 - I_bg)] = σ_0 ∫ n dz. Langkah: jumlahkan OD seluruh piksel lalu kalikan luas piksel efektif dibagi σ_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika I_abs/I_0 = 0,20, maka OD = -ln(0,20) = 1,61. Dengan σ_0 = 2,90 × 10^-9 cm² (Rb-87, sirkuler), kerapatan kolom n_col = 5,55 × 10^8 cm^-2. Latihan: Hitung OD saat transmisi I_abs/I_0 = 0,50. Kunci: 0,693.</p>

  <h4>Batas Cakupan</h4>
  <p>Intensitas probe harus jauh di bawah I_sat agar tidak memicu saturasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan peta spasial dua dimensi untuk analisis Gaussian. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Kalibrasi magnifikasi lensa dan sensitivitas kamera CCD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran piksel efektif di bidang atom untuk memastikan ketepatan pengukuran radius dan integrasi N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnifikasi M = d_i / d_o dari rasio jarak lensa</li>
    <li>Ukuran piksel bidang atom p_eff = p_cam / M</li>
    <li>Pengurangan frame latar belakang gelap (dark frame)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kalibrasi magnifikasi sebesar 5% akan menimbulkan kesalahan luas piksel dan jumlah atom terhitung sebesar 10%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_pix = (p_cam / M)². Langkah: verifikasi nilai M secara eksperimental dengan menjatuhkan awan atom di bawah gravitasi g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kamera dengan ukuran piksel p_cam = 6,5 μm dan M = 0,50 memiliki p_eff = 13,0 μm (luas A_pix = 169 μm²). Latihan: Hitung p_eff jika magnifikasi dinaikkan menjadi M = 2,0. Kunci: 3,25 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan aberasi sferis pada daerah tepi bidang pandang.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan skala panjang yang dipakai pada fit Gaussian subbab D. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Analisis profil Gaussian untuk radius awan 1/e kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencocokkan kurva distribusi Gaussian pada citra absorpsi guna menentukan lebar awan dan kepadatan puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi f(x) = A exp(-x² / (2σ_x²))</li>
    <li>Hubungan radius 1/e² w = 2σ</li>
    <li>Kepadatan puncak n_0 = N / [(2π)^(3/2) σ_x σ_y σ_z]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Awan atom dingin di dalam jebakan harmonik memiliki profil densitas mendekati distribusi Gaussian. Lebar σ menjadi besaran kunci pada uji time-of-flight.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>n_0 = N / [(2π)^(3/2) σ_x σ_y σ_z]. Langkah: ubah σ ke meter atau sentimeter agar konsisten dengan satuan densitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Awan sferis N = 10^8 atom dengan σ = 0,5 mm memiliki n_0 = 10^8 / (15,75 × 1,25 × 10^-4 cm³) = 5,08 × 10^10 cm^-3. Latihan: Berapa n_0 bila σ mengecil separuh? Kunci: 4,06 × 10^11 cm^-3.</p>

  <h4>Batas Cakupan</h4>
  <p>Profil mulai rata di puncak (flat-top) jika efek reabsorpsi mendominasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan langsung dengan perhitungan suhu pada subbab E. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Ekstraksi suhu dari ekspansi balistik bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi suhu T dari serangkaian citra absorpsi pada berbagai waktu jatuh bebas t_TOF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fit linear σ(t)² terhadap t² untuk meminimalkan derau piksel</li>
    <li>Pemisahan suhu sumbu horizontal T_x dan vertikal T_z</li>
    <li>Verifikasi simetri termalisasi awan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengambil 5-10 titik waktu jatuh yang berbeda, efek ukuran awal awan σ_0 dapat dihilangkan secara akurat tanpa mengasumsikan titik sumber ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>σ(t)² = σ_0² + (k_B T / m) t². Langkah: ambil kemiringan S = d(σ²)/dt² lalu hitung T = m S / k_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila kemiringan S = 0,0040 m²/s² untuk Rb-87 (m = 1,443 × 10^-25 kg), maka T = 41,8 μK. Latihan: Hitung T jika S = 0,010 m²/s². Kunci: 104,5 μK.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi berkas laser dan medan magnet mati sempurna dalam skala mikrodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian diagnostik dan menyiapkan transfer ke jebakan dipol Bab 15. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Jebakan Dipol Optik Far-Off-Resonance</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme kurungan atom menggunakan gaya dipol konservatif dari laser berdetuning sangat jauh.</p>

  <details>
  <summary><h3>A. Gaya dipol konservatif dari gradien intensitas laser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan gaya dipol optik dari interaksi momen dipol induksi dengan gradien medan cahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbanding lurus dengan gradien intensitas ∇I</li>
    <li>Berbanding terbalik dengan detuning δ (bukan δ²)</li>
    <li>Sifat konservatif memungkinkan perangkap tanpa hamburan foton kuat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jauh dari resonansi, gaya hamburan menurun seperti 1/δ² sementara potensial dipol hanya menurun seperti 1/δ. Celah skala ini memungkinkan penjebakan atom secara hampir tanpa pemanasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>U_dip(r) = (3 π c² / 2 ω_0³) (Γ / δ) I(r). Langkah: periksa tanda δ untuk menentukan apakah titik fokus menjadi sumur atau bukit potensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 pada λ = 1064 nm (red detuned jauh), intensitas fokus tinggi menciptakan potensial tarik sebesar puluhan mikrokelvin. Latihan: Jika daya laser digandakan pada fokus sama, berapa faktor kenaikan kedalaman |U_dip|? Kunci: 2 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi dua tingkat untuk detuning lebih kecil daripada jarak D1-D2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep jebakan cahaya merah dan biru pada subbab B. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Potensial cahaya merah dan biru jauh dari resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan jebakan fokus sederhana (red detuned) dengan jebakan rongga atau donat (blue detuned).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Red detuning (δ &lt; 0) menarik atom ke titik intensitas tertinggi</li>
    <li>Blue detuning (δ &gt; 0) mendorong atom ke wilayah gelap minimum</li>
    <li>Keunggulan jebakan biru dalam menekan laju hamburan spontan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser YAG 1064 nm lazim dipakai untuk atom alkali karena letaknya merah jauh dari garis 780 nm, sehingga atom cukup dijebak tepat di titik pinggang fokus lensa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>U_dip &lt; 0 saat ω_L &lt; ω_0; U_dip &gt; 0 saat ω_L &gt; ω_0. Langkah: cocokkan geometri berkas dengan tanda detuning yang dipilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (D2 780 nm), λ = 1064 nm memberikan δ &lt; 0 sehingga atom terkumpul di fokus; sebaliknya λ = 532 nm (δ &gt; 0) menolak atom. Latihan: Sebutkan jenis gaya untuk λ = 850 nm pada Rb-87. Kunci: Menarik (red detuned).</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan panjang gelombang tunggal kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pilihan laser untuk laju hamburan rendah di subbab C. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Laju hamburan foton minimal pada detuning besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara laju hamburan residu dan kedalaman sumur potensial dipol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_scatt = (Γ / ħδ) U_dip</li>
    <li>Rasio laju pemanasan berbanding terbalik terhadap |δ|</li>
    <li>Waktu simpan atom mencapai puluhan detik dalam UHV</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jebakan far-off-resonance (FORT) menjaga suhu awan tetap stabil selama detik karena atom rata-rata hanya menghamburkan beberapa foton per detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_scatt = (Γ / |δ|) (|U_dip| / ħ). Langkah: evaluasi |U_dip|/ħ dalam rad/s lalu kalikan rasio kecil Γ/|δ|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |U_dip|/k_B = 50 μK dan Γ/|δ| = 10^-6, R_scatt ≈ 6,5 s^-1. Latihan: Jika detuning diperjauh 5 kali sambil menjaga kedalaman tetap, berapa laju hamburan barunya? Kunci: 1,3 s^-1.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan pemanasan akibat derau intensitas dan getaran posisi berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kompatibilitas perangkap untuk aplikasi kisi optik. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Pemuatan atom dari MOT ke jebakan dipol optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan urutan waktu penumpukan posisi dan pendinginan sub-Doppler agar efisiensi transfer tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedalaman FORT biasanya lebih kecil daripada T_D sehingga butuh suhu rendah</li>
    <li>Syarat T_MOT jauh di bawah |U_0|/k_B</li>
    <li>Fase CMOT menaikkan tumpang tindih kerapatan atom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemuatan yang efisien mensyaratkan awan atom yang lebih dingin daripada kedalaman potensial laser perangkap dan selaras tepat di pusat pinggang berkas Gaussian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>η_load ≈ exp(-k_B T / |U_0|) (pendekatan kasar Boltzmann). Langkah: turunkan T melalui molasses sub-Doppler sesaat sebelum laser dipol memikul beban penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila T = 30 μK dan kedalaman jebakan |U_0|/k_B = 150 μK, rasio |U_0|/(k_B T) = 5. Latihan: Hitung suhu maksimum yang disarankan agar rasio tetap minimal 5 saat |U_0|/k_B = 100 μK. Kunci: 20 μK.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan efek AC Stark lokal di pusat fokus terhadap resonansi molasses.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fase akhir MOT ke perangkap konservatif. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Kedalaman potensial dan frekuensi osilasi harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan frekuensi osilasi radial ω_r dan aksial ω_z dari ekspansi kuadratik berkas Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pinggang berkas w_0 dan panjang Rayleigh z_R = π w_0² / λ</li>
    <li>Frekuensi radial ω_r = √(4 |U_0| / (m w_0²))</li>
    <li>Frekuensi aksial ω_z = √(2 |U_0| / (m z_R²))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dekat pusat fokus berkas Gaussian, potensial dipol berbentuk parabola sehingga menghasilkan gerak harmonik dengan aspek rasio lonjong bak cerutu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ω_r = √(4 |U_0| / (m w_0²)); z_R = π w_0² / λ. Langkah: hitung z_R lalu evaluasi perbandingan ω_r / ω_z = √2 z_R / w_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 dalam berkas λ = 1064 nm, w_0 = 30 μm (z_R = 2,66 mm), |U_0|/k_B = 100 μK, maka ω_r/2π ≈ 1,03 kHz. Latihan: Hitung rasio ω_r/ω_z. Kunci: 125.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku di sekitar pusat di mana r &lt;&lt; w_0 dan z &lt;&lt; z_R.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi analisis kisi optik gelombang berdiri pada Bab 16. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Konsep Dasar Optik Kisi dan Interferensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pembentukan potensial periodik menyerupai kristal buatan melalui interferensi berkas laser.</p>

  <details>
  <summary><h3>A. Pembentukan kisi potensial periodik dari gelombang berdiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk potensial V(z) = V_0 sin²(kz) dari interferensi dua gelombang dipol kontra-propagasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi simpul dan perut intensitas dengan jarak d = λ/2</li>
    <li>Amplitudo puncak 4 kali lebih besar daripada berkas tunggal</li>
    <li>Analogi kristal padat bebas cacat dan bebas fonon</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memantulkan kembali berkas dipol optik menciptakan susunan periodik ribuan sumur potensial mikro yang dapat menampung atom secara teratur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V(z) = V_0 sin²(k z) dengan V_0 = 4 |U_sing|. Langkah: perhatikan periode kisi d = λ/2 dalam orde ratusan nanometer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser λ = 1064 nm menghasilkan kisi optik dengan jarak antar sumur d = 532 nm. Latihan: Hitung jarak antar sumur untuk laser λ = 813 nm (panjang gelombang ajaib Sr). Kunci: 406,5 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi berkas kolimasi sempurna dengan rasio amplitudo ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkenalkan satuan energi kisi pada subbab B dan C. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Geometri kisi optik satu, dua, dan tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan struktur ruang kisi pancake (1D), tabung (2D), dan kubus sederhana (3D).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1D menghasilkan deretan cakram tipis (pancake)</li>
    <li>2D menghasilkan tabung panjang satu dimensi</li>
    <li>3D menghasilkan susunan kubus tiga dimensi menyerupai telur dalam rak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan pasangan sumbu gelombang berdiri secara ortogonal mengurangi derajat kebebasan gerak atom dari sistem kontinu menjadi lokal di tiap simpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V(x,y,z) = V_0 [sin²(kx) + sin²(ky) + sin²(kz)]. Langkah: pastikan ada sedikit beda frekuensi antar sumbu agar tidak muncul interferensi silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghindari interferensi silang sumbu x dan y, frekuensi sumbu y digeser 40 MHz memakai AOM. Latihan: Berapa panjang periode kisi kubus untuk λ = 1064 nm? Kunci: 532 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas geometri kubus ortogonal sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi wadah fisik bagi atom ultradingin pada aplikasi jam kisi optik. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Energi pentalan sebagai satuan alami skala kisi optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan kedalaman potensial kisi V_0 dalam satuan tak berdimensi s = V_0 / E_r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E_r = ħ² k² / (2m) menggunakan k laser kisi</li>
    <li>Skala s = 5-10 memfasilitasi lompatan kuantum antar sumur</li>
    <li>Skala s &gt; 30 mengunci atom terlokalisasi di masing-masing situs</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyatakan kedalaman kisi dalam satuan E_r memudahkan perbandingan lintas spesies atom maupun lintas panjang gelombang laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>s = V_0 / E_r; frekuensi osilasi lokal ω_lat ≈ (2 E_r / ħ) √s. Langkah: hitung E_r laser kisi (bukan laser pendingin) lalu evaluasi s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi Rb-87 (λ_lat = 1064 nm, E_r/h = 2,03 kHz), kedalaman s = 25 memberi V_0/h = 50,7 kHz dan ω_lat/2π ≈ 20,3 kHz. Latihan: Berapa V_0/h jika s = 16? Kunci: 32,5 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi harmonik berlaku untuk s jauh lebih besar dari 1.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menaksir peluang tunneling pada subbab D. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Keterkaitan kedalaman kisi dengan amplitudo tunneling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan penurunan eksponensial probabilitas lompatan kuantum J saat kedalaman kisi dinaikkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi penghalang potensial membatasi tumpang tindih fungsi gelombang</li>
    <li>Rumus asimtotik J/E_r ≈ (4/√π) s^(3/4) exp(-2√s)</li>
    <li>Transisi dari fase superfluid menuju isolator secara konseptual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat unik optik kisi adalah kemampuan mengatur laju tunneling atom J secara instan hanya dengan memutar daya laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J/E_r ≈ (4/√π) s^(3/4) exp(-2√s). Langkah: evaluasi eksponen -2√s untuk melihat sensitivitas ekstrem terhadap perubahan daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada s = 9 (√s = 3), J/E_r ≈ 0,029; bila s dinaikkan ke 16 (√s = 4), J/E_r turun menjadi 0,0061 (hampir lima kali lebih kecil). Latihan: Bandingkan nilai exp(-2√s) saat s naik dari 4 ke 16. Kunci: Menurun faktor e^4 ≈ 54,6.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Bose-Hubbard penuh maupun BEC lebih jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kebolehan kendali kuantum presisi tinggi di atas dasar atom ultradingin. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Pemuatan atom ultradingin ke pita Bloch terendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pentingnya ramping daya kisi secara adiabatik agar atom tetap tinggal di pita energi dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat waktu naik adiabatik τ_ramp &gt;&gt; ħ / ΔE_gap</li>
    <li>Pengukuran distribusi momentum lewat time-of-flight (band mapping)</li>
    <li>Pencegahan pemanasan akibat transisi ke pita tereksitasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyalakan kisi optik secara mendadak melontarkan atom ke pita atas sehingga memicu pemanasan. Peningkatan daya lambat menjaga atom di pita Bloch terendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Celah energi pita pertama ΔE_gap ≈ ħ ω_lat. Langkah: pilih τ_ramp orde puluhan milidetik untuk memenuhi syarat adiabatik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila celah energi pita pertama ΔE_gap/h = 20 kHz, skala waktu 1/(20 kHz) = 50 μs; menaikkan kisi secara halus selama 20 ms jauh melampaui syarat adiabatik. Latihan: Mengapa menaikkan kisi dalam 10 μs merusak distribusi atom? Kunci: Lebih cepat dari 50 μs (diabatik).</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan pemuatan pita dasar tanpa membahas dinamika pita tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kisi optik dengan metrologi presisi di Bab 17. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi Atom Ultradingin pada Metrologi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan bagaimana atom terdinginkan merevolusi ketelitian jam atom, gravimetri, dan sensor kuantum.</p>

  <details>
  <summary><h3>A. Jam atom air mancur sesium berbasis awan terdinginkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan prinsip peluncuran vertikal awan atom Cs-133 melalui rongga gelombang mikro untuk standar waktu SI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluncuran vertikal memanfaatkan perbedaan frekuensi kecil antar berkas MOT</li>
    <li>Waktu interogasi Ramsey T_R mencapai 0,5 hingga 1 detik</li>
    <li>Lebar garis resonansi menyempit ke orde 1 Hz</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan laser memperpanjang waktu atom berada dalam rongga pengukur hingga seratus kali lebih lama dibanding balok termal, sehingga menurunkan ketidakpastian jam atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δf_Ramsey = 1 / (2 T_R); tinggi puncak H = g T_R² / 8. Langkah: hitung tinggi lintasan vertikal untuk memperoleh waktu Ramsey tertentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T_R = 0,5 s, tinggi puncak air mancur H = 9,81 × 0,25 / 8 = 30,7 cm dan Δf_Ramsey = 1,0 Hz. Latihan: Hitung Δf_Ramsey bila T_R = 1,0 s. Kunci: 0,5 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas mekanisme dasar transisi hiperhalus 9,192631770 GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh puncak manfaat pendinginan Doppler dan sub-Doppler. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Interferometri atom untuk gravimetri dan giroskopi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran fase interferometer atom Mach-Zehnder (π/2 - π - π/2) di bawah medan gravitasi g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pulsa Raman membelah, memantulkan, dan menggabungkan fungsi gelombang</li>
    <li>Pergeseran fase Δφ = k_eff g T²</li>
    <li>Sensitivitas tinggi terhadap anomali gravitasi lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat gelombang atom ultradingin memungkinkan pembangunan sensor percepatan dan rotasi berbasis interferensi kuantum yang melampaui presisi alat mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δφ = k_eff g T², dengan k_eff = 2 k. Langkah: perhatikan pertumbuhan kuadratik sensitivitas terhadap interval waktu pulsa T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Rb-87 (k_eff = 1,61 × 10^7 m^-1) dan T = 100 ms, Δφ = 1,58 × 10^6 rad. Perubahan g sebesar 10^-9 g menggeser fase sebesar 1,58 mrad. Latihan: Hitung kenaikan sensitivitas Δφ jika T digandakan menjadi 200 ms. Kunci: 4 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan gradien gravitasi orde kedua dan efek Coriolis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Raman sub-recoil yang diperkenalkan di Bab 7. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Sensor medan magnet presisi tinggi berbasis spin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pemanfaatan presesi Larmor atom dingin dalam jebakan optik untuk pemetaan medan magnet lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi Larmor ω_L = g_F μ_B B / ħ</li>
    <li>Isolasi dari tumbukan dinding ruang akibat pengurungan optik</li>
    <li>Resolusi spasial orde puluhan mikrometer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Awan atom dingin memiliki waktu koherensi spin panjang tanpa terganggu oleh gas penyangga, ideal untuk mendeteksi medan magnet lemah berskala mikro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_L = (g_F μ_B / h) B. Langkah: gunakan sensitivitas Rb-87 sekitar 0,70 MHz/G untuk menerjemahkan frekuensi terukur menjadi kuat medan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Presesi Larmor terukur 7,0 kHz pada Rb-87 menunjukkan kuat medan B = 10 mG. Latihan: Berapa f_L untuk medan 1 mG? Kunci: 700 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup magnetometri skala medan lemah non-relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum pemanfaatan atom ultradingin di metrologi. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Kisi optik strontium untuk standar frekuensi generasi baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan konsep panjang gelombang ajaib (magic wavelength) agar pergeseran cahaya kisi tidak mengganggu transisi jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyamakan polarizabilitas keadaan dasar dan tereksitasi</li>
    <li>Pergeseran AC Stark neto pada frekuensi transisi menjadi nol</li>
    <li>Ribuan atom diukur serentak guna menekan derau kuantum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jam kisi optik strontium beroperasi pada frekuensi optik (ratusan THz) dan mencapai ketidakpastian fraksional di bawah 10^-18 berkat isolasi dari gerak Doppler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δν_AC = -(Δα / 4h) E_0² = 0 saat λ = λ_magic. Langkah: pilih laser kisi pada 813 nm untuk atom Sr-87.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peningkatan frekuensi dasar dari gelombang mikro (9,2 GHz) ke optik (429 THz) meningkatkan faktor kualitas Q lebih dari 46.000 kali pada lebar garis yang sama. Latihan: Hitung rasio frekuensi Sr (429 THz) terhadap Cs (9,19 GHz). Kunci: 46.681.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori relasi energi atom dua elektron secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh pemanfaatan puncak kisi optik dari Bab 16. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Reduksi pergeseran Doppler orde pertama pada spektroskopi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan mengurung atom dalam rezim Lamb-Dicke (η &lt;&lt; 1) pada kisi optik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter Lamb-Dicke η = k x_0</li>
    <li>Saat x_0 &lt;&lt; λ/2π, pentalan diserap seluruh kisi</li>
    <li>Pita pembawa (carrier) terbebas dari pelebaran Doppler dan pentalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam sumur kisi yang cukup dalam, fungsi gelombang atom menyempit jauh di bawah panjang gelombang cahaya pengukur sehingga mengunci frekuensi resonansi sangat tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>η = √(E_r / ħ ω_lat) &lt;&lt; 1. Langkah: bandingkan energi pentalan laser pengukur dengan jarak tingkat energi harmonik sumur kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila E_r/h = 3,5 kHz dan ω_lat/2π = 56 kHz, η = √(3,5/56) = 0,25. Latihan: Berapa ω_lat/2π yang dibutuhkan agar η = 0,10? Kunci: 350 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada asumsi atom di keadaan vibrasi dasar n = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan koreksi kesalahan sistematis di Bab 18. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Batas Eksperimen dan Jembatan Fisika Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum anggaran kesalahan sistematis eksperimen atom dingin dan arah riset pasca-MOT.</p>

  <details>
  <summary><h3>A. Anggaran kesalahan sistematis pergeseran Zeeman kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pergeseran energi orde dua akibat medan bias kecil pada transisi jam atom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi m_F = 0 ke m_F = 0 kebal terhadap Zeeman linier</li>
    <li>Pergeseran kuadratik Δν = K_Z B² tetap muncul</li>
    <li>Evaluasi ketidakpastian akibat fluktuasi arus bias</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk standar frekuensi dengan akurasi tinggi, pergeseran kuadratik harus dipetakan dan dikoreksi dengan sangat presisi memakai kalibrasi resonansi transisi sensitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δν = K_Z B²; ketidakpastian δ(Δν) = 2 K_Z B δB. Langkah: jaga medan bias kecil dan stabil guna menekan ralat kuadratik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Cs-133 (K_Z = 427,45 Hz/G²) dengan B = 10 mG (0,01 G), pergeseran adalah 0,0427 Hz. Latihan: Hitung pergeseran pada B = 50 mG. Kunci: 1,07 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan pergeseran orde empat yang tidak signifikan di bawah 1 G.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis ketidakpastian metrologi dari Bab 17. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh radiasi benda hitam ruang terhadap transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran AC Stark kecil yang dipicu foton inframerah termal dari dinding ruang vakum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum radiasi benda hitam pada T = 300 K berpusat di ~10 μm</li>
    <li>Pergeseran frekuensi sebanding dengan T⁴</li>
    <li>Pentingnya kestabilan suhu lingkungan eksperimen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun atom dijaga pada puluhan nanokelvin, dinding kaca di sekitarnya bersuhu 300 K memancarkan radiasi termal yang menggeser tingkat energi atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δν_BBR = β_BBR (T / 300 K)⁴. Langkah: pantau suhu dinding ruang vakum dengan termistor presisi tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ketidakpastian suhu ruang sekitar 1 K pada 300 K, fraksi perubahan T⁴ adalah 4/300 = 1,33%. Latihan: Berapa penurunan Δν_BBR bila perisai kriogenik menurunkan T ke 150 K? Kunci: Faktor 16 (turun ke 6,25%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain detail perisai kriogenik ruang vakum.</p>

  <h4>Keterkaitan</h4>
  <p>Menggambarkan batas akhir ketelitian spektroskopi suhu ruang. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>C. Transisi menuju pendinginan evaporatif di luar lingkup MOT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep pelepasan atom terpanas secara selektif guna meningkatkan kerapatan ruang fase pasca-MOT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendinginan laser dihentikan setelah transfer ke jebakan konservatif</li>
    <li>Pengurangan tinggi penghalang jebakan secara perlahan</li>
    <li>Re-termalisasi lewat tumbukan elastis dua badan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah densitas atom diperbesar lewat CMOT dan dimuat ke perangkap dipol atau magnetik, pendinginan evaporatif menurunkan suhu hingga wilayah nanokelvin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>D_akhir = n λ_dB³. Langkah: pastikan laju tumbukan elastis cukup cepat dibandingkan waktu hidup vakum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kehilangan atom dua pertiga selama evaporasi menaikkan suhu turun faktor 100, densitas ruang fase D melonjak ribuan kali lipat. Latihan: Mengapa evaporasi memerlukan vakum sangat tinggi? Kunci: Agar tumbukan latar tidak membuang atom sebelum termalisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas kondensasi Bose-Einstein lebih jauh (dibahas di cabang Fisika Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menandai batas cakupan resmi buku ini sesuai deskripsi awal. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kepadatan ruang fase atom sebelum degenerasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan performa bertahap mulai dari uap ruang, MOT standar, CMOT, hingga transfer FORT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uap ruang: D sekitar 10^-18</li>
    <li>MOT standar: D sekitar 10^-7</li>
    <li>FORT pasca-transfer: D sekitar 10^-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jebakan magneto-optik menutup lebih dari sepuluh orde magnitudo jarak menuju dunia kuantum makroskopik meskipun tahap akhirnya diteruskan metode non-optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio peningkatan: log10(D_MOT / D_uap). Langkah: bandingkan hasil pada berbagai tahapan eksperimen untuk menilai kinerja sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan D dari 10^-18 (uap ruang 300 K) ke 10^-7 (MOT) mewakili peningkatan 11 orde magnitudo. Latihan: Berapa peningkatan jika D naik lagi dari 10^-7 ke 10^-5 pada FORT? Kunci: 2 orde magnitudo (100 kali).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka representatif untuk Rubidium-87 pada sistem laboratorium standar.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum perjalanan kuantitatif pendinginan laser dari Bab 1 hingga 18. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

  <details>
  <summary><h3>E. Arah riset pendinginan laser untuk molekul dan ion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan tantangan perluasan teknik pendinginan ke molekul berstruktur vibrasi kompleks serta ion bermuatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Molekul memiliki banyak saluran peluruhan vibrasi-rotasi</li>
    <li>Pemilihan molekul kuasi-siklik seperti SrF dan CaF</li>
    <li>Pendinginan ion dalam perangkap Paul untuk komputasi kuantum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip dasar gaya Doppler, red detuning, dan penyeimbangan gaya MOT kini diadaptasi untuk mendinginkan molekul sederhana guna studi kimia ultradingin dan fisika fundamental.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pendinginan molekul: faktor Franck-Condon diagonal mendekati 1. Langkah: tambahkan beberapa laser repump vibrasi untuk menutup kebocoran utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila faktor Franck-Condon transisi utama 0,98, setelah 50 hamburan fraksi sisa adalah 0,98^50 = 36,4%. Latihan: Berapa fraksi sisa bila faktor naik ke 0,995 setelah 50 hamburan? Kunci: 77,8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan pengantar tanpa menuliskan Hamiltonian rotasi-vibrasi molekul.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup buku ini dan menjembatani pembaca ke Buku 10-11 Fisika Molekul. Sumber rujukan: Foot (2005), Atomic Physics (ISBN 978-0-19-850696-6); Metcalf &amp; van der Straten (1999), Laser Cooling and Trapping (ISBN 978-0-387-98728-6).</p>

  </details>

</details>
