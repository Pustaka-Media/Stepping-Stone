<h1>Kapasitansi dan Energi Tersimpan di Medan Listrik</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Kapasitor paralel plate; sferis dan silindris; hubungan C dan geometri; energy density u = ½εE²; kombinasi kapasitor (paralel/seri); aplikasi: penyimpanan, sensor, PFC; spark gap pengantar. TIDAK membahas elektrostatika elementer (milik Buku 18 (Elektromagnetisme) dan Buku 19 (Elektromagnetisme)), tidak membahas kapasitor dielektrik (milik Buku 10 (Elektromagnetisme) dan Buku 11 (Elektromagnetisme)). Seluruh penurunan dan contoh kuantitatif difokuskan pada medium vakum dan udara kering standar (ε ≈ ε₀ = 8,8541878188×10⁻¹² F·m⁻¹) sesuai CODATA 2022 tanpa polarisasi dielektrik P.</p>

<details>
<summary><h2>Bab 1: Hakikat Kapasitansi dan Posisi di dalam Elektrostatika</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini mendefinisikan kapasitansi sebagai sifat murni geometris konduktor di dalam vakum/udara serta menetapkan batas tegas terhadap Buku 18–19 (elektrostatika elementer) dan Buku 10–11 (kapasitor berdielektrik).</p>
  <details>
  <summary><h3>A. Pengertian Kapasitansi dari Muatan dan Beda Potensial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan kapasitansi C = Q/V sebagai ukuran kemampuan pasangan konduktor menampung pemisahan muatan +Q dan −Q per satuan beda potensial.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep pasangan konduktor ekipotensial terpisah vakum; definisi operasional C = |Q|/|ΔV|; satuan farad (1 F = 1 C/V) dan orde praktis (pF, nF, µF); sifat selalu positif C > 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi C [F]; muatan pada pelat positif Q [C]; beda potensial ΔV = V₊ − V₋ [V]; permitivitas vakum ε₀ [F·m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan muatan +Q pada konduktor 1 dan −Q pada konduktor 2. 2. Hitung medan listrik E(r) di ruang vakum antarkonduktor. 3. Hitung ΔV = ∫ E·dl dari konduktor 2 ke 1. 4. Ambil rasio positif C = Q/ΔV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sepasang konduktor di udara yang menampung ±88,54 nC pada beda potensial 400 V memiliki kapasitansi C = 88,54×10⁻⁹ / 400 = 221,35 pF. Latihan: jika beda potensial dinaikkan menjadi 600 V pada geometri sama, hitung muatan baru Q dan buktikan C tetap konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sistem konduktor di vakum/udara. Penurunan dasar gaya Coulomb dan hukum Gauss diserahkan ke Buku 18 dan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk formulasi dasar kapasitansi dalam Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5 dan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf); fondasi bagi Bab 2–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu farad adalah nilai kapasitansi kecil atau mengira kapasitansi bergantung pada besarnya tegangan V yang diberikan.</p>
  </details>
  <details>
  <summary><h3>B. Kemandirian Kapasitansi terhadap Q dan V (Sifat Geometris)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dari linearitas persamaan Laplace bahwa kapasitansi C semata-mata merupakan fungsi ukuran dan susunan geometris konduktor di ruang hampa.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip superposisi elektrostatik; jika muatan dikalikan faktor k maka E dan ΔV ikut terkalikan k sehingga rasio Q/ΔV tidak berubah; dimensi fisik [C] = [ε₀]·[L].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta skala k > 0; dimensi panjang karakteristik L [m]; faktor geometri G = C/ε₀ [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan penskalaan muatan Q′ = kQ pada persamaan Laplace ∇²V = 0 dengan syarat batas ekipotensial: V′ = kV, sehingga C′ = Q′/V′ = Q/V = C. Analisis dimensi memastikan ε₀ = 8,854×10⁻¹² F·m⁻¹ selalu dikali besaran berdimensi panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pelat vakum berkapasitansi 100 pF memiliki faktor geometri G = C/ε₀ = 11,3 m. Apabila seluruh ukuran panjangnya (lebar, panjang, dan jarak) diperbesar 2 kali, nilai C naik tepat menjadi 200 pF. Latihan: jelaskan mengapa satuan permitivitas vakum dapat ditulis pF/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bahan dielektrik tak-linear atau ketergantungan permitivitas pada frekuensi yang menjadi ranah Buku 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan tinjauan skala geometris Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.5; melengkapi Bab 1A sebelum memasuki geometri spesifik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa memperbesar muatan Q akan memperbesar nilai C hanya karena Q berada di pembilang rumus C = Q/V.</p>
  </details>
  <details>
  <summary><h3>C. Dari Botol Leyden ke Konsep Medan Energi Faraday–Maxwell</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri pergeseran pemahaman historis dari anggapan 'muatan tertahan di kaca' menuju pemahaman energi tersimpan di medan ruang hampa.</p>
  <h4>Poin bahasan</h4>
  <p>Eksperimen botol Leyden (1745); peran Michael Faraday memperkenalkan konsep garis medan; sintesis James Clerk Maxwell (1873) yang menempatkan energi elektrostatik di seluruh ruang tempat medan E berada.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsep klasik reservoir muatan vs konsep modern kerapatan energi medan E [V·m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua interpretasi: pandangan aksi jarak jauh (energi sebagai interaksi pasangan muatan Σ ½ qᵢVᵢ) dan pandangan medan lokal (energi sebagai integral volume ½ε₀ ∫ E² dτ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengosongkan dua konduktor melalui percikan udara, energi yang tampak keluar dari kabel sejatinya berasal dari runtuhnya medan E di ruang di antara kedua konduktor tersebut. Latihan: identifikasi keuntungan konseptual pandangan medan lokal ketika menganalisis radiasi elektromagnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan sejarah ringkas sebagai konteks; tidak mengulas riwayat penuh listrik statis (Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu karya primer Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I dan perspektif medan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi elektrostatik hanya tersimpan 'di dalam logam' konduktor tempat elektron berada.</p>
  </details>
  <details>
  <summary><h3>D. Peran ε₀ dan Keterkaitan dengan Konstanta Fundamental SI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kedudukan permitivitas vakum ε₀ sebagai faktor pengonversi geometri ruang ke satuan kapasitansi farad dalam Sistem Internasional (SI).</p>
  <h4>Poin bahasan</h4>
  <p>Revisi SI 2019 yang mengunci nilai e, h, dan c sehingga ε₀ = 1/(µ₀c²) memiliki ketidakpastian eksperimen sangat kecil (orde 10⁻¹⁰); ketepatan pembulatan praktis 8,854×10⁻¹² F·m⁻¹.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permitivitas vakum ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹; konstanta Coulomb k_e = 1/(4πε₀) ≈ 8,98755×10⁹ N·m²·C⁻².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai tepat ε₀ dari CODATA 2022 untuk verifikasi perhitungan presisi tinggi, dan verifikasi dimensi [F/m] = [C²/(N·m²)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung rasio 1/(4πε₀) dari ε₀ CODATA 2022 memberikan 8,98755179×10⁹ N·m²·C⁻². Di udara kering pada 1 atm, εr,udara ≈ 1,00059 sehingga aproksimasi udara ≈ vakum memiliki galat sistematis hanya ~0,06%. Latihan: hitung selisih persen pemakaian 8,85×10⁻¹² dibanding nilai CODATA 2022.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi permitivitas gas lembap atau bertekanan tinggi tidak dibahas rinci di sini (dirujuk ke standar gas terkait).</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu penuh pada nilai resmi NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf); konsisten di seluruh perhitungan Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap udara memiliki permitivitas nol atau membulatkan ε₀ terlalu kasar menjadi 9×10⁻¹² F·m⁻¹ pada perhitungan presisi.</p>
  </details>
  <details>
  <summary><h3>E. Peta Cakupan Buku 21 dan Batas terhadap Buku Tetangga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi Buku 21 di dalam rumpun Elektrostatika agar terhindar dari duplikasi terhadap Buku 10–11 dan Buku 18–20.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 18–19 (hukum Coulomb, medan, Gauss vakum) → Buku 20 (potensial listrik V dan kerja skalar) → Buku 21 (kapasitansi vakum/udara, energi medan u = ½ε₀E², kombinasi seri/paralel, sensor kapasitif, pengantar PFC, spark gap) → Buku 22 (konduktor & shielding). Dielektrik penuh berada di Buku 10–11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kepemilikan konsep antar-buku dalam cabang Elektromagnetisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria batas satu baris: setiap kali analisis memerlukan polarisasi P, dielektrik berlapis, atau standar kapasitor film/keramik industri, arahkan pembaca ke Buku 10 dan Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemetaan: menghitung kapasitansi bola konsentris di ruang hampa masuk Bab 4 buku ini; menghitung lonjakan medan pada celah udara di dalam resin epoksi berada di Buku 11. Latihan: klasifikasikan tiga topik (hukum Paschen celah bola, dielektrik bergradasi, dan kapasitor putar udara) ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode bayangan penuh (milik Buku 23) maupun elektrostatika numerik (Fisika Komputasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kepatuhan Batas Cakupan terhadap struktur rumpun Elektrostatika dan acuan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelipkan penurunan polarisasi atomik atau rumus dielektrik berlapis seri ke dalam buku elektrostatika ruang hampa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kapasitor Pelat Sejajar di Vakum dan Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas geometri kapasitor paling fundamental — dua pelat konduktor sejajar di ruang hampa — termasuk distribusi medan, syarat keseragaman, dan analisis efek tepi pengantar.</p>
  <details>
  <summary><h3>A. Penurunan Kapasitansi Pelat Sejajar C = ε₀A/d</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus C = ε₀A/d secara ketat menggunakan hukum Gauss dan integral beda potensial dalam vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Medan dari satu lembaran luas tak berhingga E₁ = σ/(2ε₀); superposisi dua lembaran berlawanan tanda menghasilkan E = σ/ε₀ di dalam dan E = 0 di luar; integrasi beda potensial ΔV = E·d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas tumpang tindih pelat A [m²]; jarak antarpelat d [m]; rapat muatan permukaan σ = Q/A [C·m⁻²].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Asumsikan d ≪ √A sehingga medan di antara pelat seragam. 2. Di dalam celah E = σ/ε₀ = Q/(ε₀A). 3. Beda potensial V = ∫₀^d E dz = Qd/(ε₀A). 4. Kapasitansi C = Q/V = ε₀A/d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): pelat sejajar vakum dengan A = 0,050 m², d = 2,00 mm memiliki C = 8,854188×10⁻¹² × 0,050 / 0,0020 = 221,35 pF. Pada V = 400 V, muatan Q = 88,54 nC dan medan E = 200,0 kV/m. Latihan: tentukan jarak celah d yang dibutuhkan untuk memperoleh C = 1,00 nF pada luas A = 0,10 m².</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal mengabaikan pelengkungan medan di tepi pelat dan ketebalan logam pelat.</p>
  <h4>Keterkaitan</h4>
  <p>Turunan klasik dari Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.2 dan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf); fondasi bagi sensor jarak di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan di dalam celah adalah σ/(2ε₀) (hanya kontribusi satu pelat, melupakan kontribusi pelat pasangan yang bernilai sama dan searah).</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan Kapasitansi pada Luas dan Jarak Elektroda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis sensitivitas perubahan kapasitansi terhadap perubahan luas A dan jarak d secara analitik.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan linear C ∝ A vs hubungan hiperbolik C ∝ 1/d; turunan parsial ∂C/∂A = ε₀/d dan ∂C/∂d = −ε₀A/d²; implikasi rekayasa pada desain celah sempit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas luas S_A = ∂C/∂A [F·m⁻²]; sensitivitas jarak S_d = ∂C/∂d [F·m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekspansi diferensial orde pertama ΔC/C ≈ ΔA/A − Δd/d untuk perubahan kecil (|Δd|/d ≪ 1) guna menaksir toleransi mekanik kapasitor udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kapasitor Bab 2A (C = 221,35 pF, d = 2,00 mm), jika celah meleset +1% (+20 µm), kapasitansi turun sekitar −1% (−2,21 pF). Latihan: bandingkan dampak toleransi jarak ±0,01 mm ketika jarak nominal adalah 1,0 mm vs 0,10 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan diferensial linier hanya akurat untuk pergeseran relatif kecil (<5%).</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu prinsip analisis sensitivitas dalam Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.5; langsung diterapkan pada Bab 13A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa perubahan d sebesar 10% mengubah C secara eksak sebesar 10% (nilai eksaknya 1/(1+0,1) = 0,909 atau −9,09%).</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksejajaran Pelat (Tilt Angle) pada Kapasitor Sejajar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pengaruh kemiringan sudut kecil θ antara kedua pelat terhadap kapasitansi efektif.</p>
  <h4>Poin bahasan</h4>
  <p>Model irisan paralel elemen strip lebar dx pada jarak d(x) = d₀ + x tan θ; integrasi kapasitansi C = ∫ (ε₀ w dx) / (d₀ + x tan θ); pembuktian ekspansi deret menunjukkan kemiringan kecil mengurangi atau mengubah C terhadap nilai nominal tengah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tengah d₀ [m]; lebar pelat w [m]; panjang L [m]; sudut miring θ [rad].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pelat persegi panjang L × w dengan jarak berubah linear dari d₁ = d₀ − (L/2)tan θ ke d₂ = d₀ + (L/2)tan θ: C = [ε₀ w / tan θ] ln(d₂/d₁). Untuk sudut sangat kecil, C ≈ (ε₀Lw/d₀)[1 + (L tan θ / (2d₀))² / 3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat bujur sangkar L = w = 0,10 m dengan d₀ = 2,0 mm mengalami kemiringan hingga d₁ = 1,8 mm dan d₂ = 2,2 mm menghasilkan C = (ε₀ × 0,10 / 0,004) ln(2,2/1,8) = 44,42 pF (naik tipis +0,33% dari nilai sejajar 44,27 pF). Latihan: jelaskan mengapa titik medan maksimum berpindah ke tepi terdekat d₁ dan berisiko memicu percikan lebih awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan sudut miring θ kecil sehingga garis medan tetap mendekati tegak lurus pelat.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan analitik dari Bab 2A menggunakan metode elemen strip Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973); relevan bagi metrologi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kemiringan kecil tidak memengaruhi batas tegangan tembus udara selama jarak rata-rata d₀ tetap sama.</p>
  </details>
  <details>
  <summary><h3>D. Energi dan Kerapatan Energi pada Pelat Sejajar Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi total U dan kerapatan energi u = ½ε₀E² khusus untuk kapasitor pelat sejajar ideal di vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetaraan U = ½CV² = Q²/(2C) = (½ε₀E²)(Ad); bagaimana menaikkan jarak d pada Q tetap menambah volume ruang bermedan sehingga menaikkan energi total U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi tersimpan U [J]; volume ruang celah Vol = A·d [m³]; kerapatan energi vakum u = ½ε₀E² [J·m⁻³].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung E = V/d. 2. Evaluasi u = ½ε₀E². 3. Kalikan dengan volume celah A·d untuk memperoleh U = u·Vol = ½CV².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): melanjutkan Bab 2A (A = 0,050 m², d = 2,00 mm, V = 400 V, E = 200,0 kV/m), diperoleh u = 0,1771 J·m⁻³ dan U = 0,1771 × (0,050 × 0,0020) = 17,71 µJ. Cek lewat ½CV² memberi tepat 17,71 µJ. Latihan: bila kedua pelat ditarik menjauh menjadi d = 4,00 mm dengan Q tetap, berapa energi baru dan dari mana datangnya tambahan energi itu?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum u = ½ε₀E² untuk sebarang distribusi ruang dibahas lengkap pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.2; jembatan ke Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan E berubah saat pelat sejajar terisolasi (Q tetap) ditarik menjauh satu sama lain.</p>
  </details>
  <details>
  <summary><h3>E. Batas Ideal Pelat Sejajar dan Pengantar Efek Tepi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi rasio aspek d/L agar rumus ideal C = ε₀A/d akurat serta memperkenalkan peran fisik medan tepi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan medan di tengah pelat vs pelengkungan di pinggiran; mengapa kapasitansi riil selalu sedikit lebih besar dari ε₀A/d; batasan praktis d/L < 0,01 untuk akurasi orde persen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek geometri d/L; kapasitansi aktual C_akt vs ideal C_id.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji kelayakan: jika d/√A > 0,05, gunakan koreksi tepi analitik (seperti rumus Kirchhoff di Buku 11) atau pemetaan medan; jika d/√A ≤ 0,01, rumus ideal memadai untuk estimasi teknik awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pelat sejajar berdimensi 20 cm × 20 cm dengan jarak 1 mm (d/L = 0,005), kontribusi tepi kecil (~1%); namun jika jarak diperlebar menjadi 5 cm (d/L = 0,25), rumus ideal tidak lagi akurat karena medan menyebar luas di sekitar pelat. Latihan: estimasi rasio d/√A untuk kapasitor Bab 2A.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap rumus koreksi tepi Kirchhoff dan transformasi Schwartz-Christoffel Palmer dikaji khusus pada Buku 11 agar tidak tumpang tindih.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu batas geometri pelat sejajar pada Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 2; menjaga batas cakupan terhadap Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus C = ε₀A/d untuk dua pelat koin kecil yang dipisahkan jarak sebanding diameternya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kapasitor Silindris dan Geometri Koaksial Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kapasitansi dan distribusi medan listrik radial pada dua silinder konduktor konsentris di ruang hampa, termasuk optimasi rasio jari-jari untuk batas tegangan tembus udara.</p>
  <details>
  <summary><h3>A. Penurunan Kapasitansi Silindris per Satuan Panjang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan C/L = 2πε₀ / ln(b/a) dari hukum Gauss simetri silinder dan integral potensial radial.</p>
  <h4>Poin bahasan</h4>
  <p>Permukaan Gauss silinder panjang L berjari-jari r (a < r < b); medan radial E(r) = λ/(2πε₀r); mengapa C hanya bergantung pada rasio b/a, bukan nilai absolut a atau b secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari konduktor dalam a [m]; jari-jari dalam silinder luar b [m]; panjang L [m]; rapat muatan linear λ = Q/L [C·m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. E(r) = λ/(2πε₀r). 2. V = ∫ₐᵇ E(r) dr = [λ/(2πε₀)] ln(b/a). 3. C = Q/V = 2πε₀L / ln(b/a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): kapasitor koaksial vakum dengan a = 2,0 mm, b = 8,0 mm, dan L = 2,0 m menghasilkan C = 2π(8,854188×10⁻¹²)(2,0) / ln(4,0) = 80,26 pF (atau 40,13 pF/m). Latihan: hitung kapasitansi per meter jika jari-jari a dan b sama-sama digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek ujung aksial di kedua ujung tabung silinder dan asumsi L ≫ b.</p>
  <h4>Keterkaitan</h4>
  <p>Turunan standar Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.2 dan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf); fondasi bagi Bab 3B–3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma basis 10 (log₁₀) alih-alih logaritma natural (ln) pada rumus C/L.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Medan Radial dan Lokasi Medan Puncak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis profil radial E(r) dan menunjukkan bahwa tegangan stres tertinggi selalu terjadi pada permukaan konduktor dalam r = a.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan E(r) = V / [r ln(b/a)]; nilai E_maks = V / [a ln(b/a)] vs E_min = V / [b ln(b/a)]; perbandingan ketidakseragaman medan terhadap pelat sejajar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan puncak E_maks [V·m⁻¹]; faktor ketidakseragaman f_u = E_maks/E_rata = (b − a) / [a ln(b/a)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi E(r) pada r = a dan r = b; bandingkan rasio E_maks/E_min = b/a. Semakin besar rasio b/a, semakin tidak merata medan di dalam celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kapasitor Bab 3A (a = 2,0 mm, b = 8,0 mm) dengan V = 1.000 V, medan puncak di permukaan dalam adalah E_maks = 1.000 / [0,0020 × ln(4)] = 360,7 kV/m, sedangkan di permukaan luar hanya 90,2 kV/m (4× lebih kecil!). Latihan: hitung faktor ketidakseragaman f_u untuk contoh ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kabel koaksial berdielektrik padat atau gradasi permitivitas radial (milik Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk analisis medan silinder Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.5; krusial bagi optimasi rasio di Bab 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung medan di dalam silinder konsentris menggunakan rumus pelat sejajar V/(b − a).</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Rasio Jari-Jari b/a = e untuk Tegangan Tembus Maksimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara kalkulus bahwa pada jari-jari luar b tetap, tegangan tembus maksimum dicapai ketika b/a = e ≈ 2,718.</p>
  <h4>Poin bahasan</h4>
  <p>Turunan d/da [a ln(b/a)] = 0 → ln(b/a) − 1 = 0 → b/a = e; konsekuensi praktis pada desain busbar gas terisolasi dan saluran koaksial udara tegangan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio optimal b/a = e ≈ 2,71828; tegangan tembus puncak Vbd,max = Ebd · b / e [V].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis Vbd(a) = Ebd · a ln(b/a). 2. Turunkan terhadap a dan nolkan: ln(b/a) = 1. 3. Peroleh a_opt = b/e dan Vbd,max = Ebd · b / e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung luar koaksial udara (Ebd ≈ 3,0 MV/m) berjari-jari b = 50 mm memiliki jari-jari dalam optimal a_opt = 50/2,718 = 18,4 mm yang mampu menahan tegangan hingga Vbd,max = 3,0×10⁶ × 0,050 / 2,718 = 55,2 kV. Jika a diperkecil menjadi 2 mm, Vbd anjlok menjadi 19,3 kV! Latihan: hitung C/L pada rasio optimal b/a = e.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tekanan gas seragam dan permukaan silinder halus tanpa gerigi mikro.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip klasik saluran koaksial udara dalam Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 2; selaras dengan batas tembus udara Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperkecil kawat tengah akan memberi celah udara lebih lebar sehingga tegangan tembus otomatis meningkat.</p>
  </details>
  <details>
  <summary><h3>D. Batas Celah Sempit (b − a ≪ a) Menuju Pelat Sejajar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ketika ketebalan celah d = b − a sangat kecil dibanding jari-jari a, rumus silindris tereduksi mulus menjadi rumus pelat sejajar.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi Taylor ln(1 + d/a) ≈ d/a; pembuktian luas selimut A = 2πaL sehingga C → ε₀A/d; uji akurasi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan celah d = b − a [m]; rasio kelengkungan d/a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan b = a + d ke ln(b/a) = ln(1 + d/a) ≈ d/a − d²/(2a²). Diperoleh C ≈ ε₀(2πaL)/d · [1 + d/(2a)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk silinder tipis a = 100 mm, b = 101 mm (d = 1 mm, d/a = 0,01), rumus eksak dan rumus pelat sejajar (A = 2πaL) berbeda hanya sekitar 0,5%. Latihan: hitung selisih persen ketika d/a = 0,20.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya valid secara matematis ketika d/a < 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara konsisten Bab 2A dan Bab 3A dengan rujukan analisis asimtotik Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kelengkungan saat d/a sudah melampaui 0,5.</p>
  </details>
  <details>
  <summary><h3>E. Energi Medan Radial dan Posisi Konsentrasi Energi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kerapatan energi u(r) ∝ 1/r² di dalam kapasitor silindris dan membuktikan bahwa integrasi volume menghasilkan ½CV².</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi volume U = ∫ₐᵇ ½ε₀ E(r)² (2πrL dr); bukti bahwa separuh energi tersimpan di dekat konduktor dalam hingga jari-jari geometris r = √(ab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat energi radial u(r) = ε₀ λ² / (8π²ε₀²r²) = λ²/(8π²ε₀r²) [J·m⁻³]; jari-jari rata-rata geometris r_g = √(ab) [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan E(r) = λ/(2πε₀r) ke u(r) = ½ε₀E(r)². 2. Integrasikan U = ∫ₐᵇ u(r) 2πrL dr = [λ²L/(4πε₀)] ln(b/a) = Q²/(2C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kapasitor Bab 3A (a = 2 mm, b = 8 mm), jari-jari pembagi separuh energi adalah r_g = √(2×8) = 4,0 mm. Artinya 50% energi tersimpan di annulus dalam selebar 2 mm (2–4 mm), sedangkan 50% sisanya tersebar di annulus luar selebar 4 mm (4–8 mm)! Latihan: hitung energi total U pada V = 1.000 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup energi medan magnetik (½LI²) bila arus bolak-balik mengalir.</p>
  <h4>Keterkaitan</h4>
  <p>Turunan langsung prinsip energi medan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8; mengantar ke Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setengah energi tersimpan di tengah jarak aritmetika (a + b)/2 = 5 mm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kapasitor Sferis dan Konduktor Terisolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kapasitor dua bola konsentris di ruang hampa, limit konduktor bola terisolasi seperti model kapasitansi Bumi, serta perkiraan kapasitansi diri konduktor tak-simetris.</p>
  <details>
  <summary><h3>A. Penurunan Kapasitansi Bola Konsentris Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus C = 4πε₀ ab/(b − a) menggunakan simetri bola hukum Gauss dan integral potensial.</p>
  <h4>Poin bahasan</h4>
  <p>Medan E(r) = Q/(4πε₀r²) di antara a < r < b; nol di r < a dan r > b bila muatan berlawanan sama besar; beda potensial V = [Q/(4πε₀)](1/a − 1/b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari bola dalam a [m]; jari-jari dalam kulit bola luar b [m]; konstanta 4πε₀ ≈ 1,11265×10⁻¹⁰ F·m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. E(r) = Q/(4πε₀r²). 2. V = ∫ₐᵇ E(r)dr = [Q/(4πε₀)](b − a)/(ab). 3. C = Q/V = 4πε₀ ab/(b − a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): dua bola konsentris vakum dengan a = 4,0 cm dan b = 6,0 cm menghasilkan C = 4π(8,854188×10⁻¹²)(0,040×0,060)/(0,020) = 13,35 pF. Latihan: hitung energi tersimpan jika bola diberi beda potensial 50 kV.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan lubang akses batang konduktor dan dudukan isolator penyangga bola dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1 dan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf); fondasi bagi Bab 4B–4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pecahan terbalik (b − a)/(ab) alih-alih ab/(b − a) pada rumus akhir C.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitansi Bola Terisolasi dan Model Kapasitansi Bumi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengambil limit b → ∞ untuk memperoleh C = 4πε₀R dan menghitung orde kapasitansi Planet Bumi.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep referensi potensial nol di tak-hingga (∞); sifat C ∝ R linear terhadap jari-jari; mengapa benda seukuran Bumi sekalipun hanya memiliki kapasitansi kurang dari 1 mF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari bola terisolasi R [m]; jari-jari rata-rata Bumi R_E ≈ 6,371×10⁶ m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari C = 4πε₀ a / (1 − a/b), saat b → ∞ diperoleh C_iso = 4πε₀ R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): bola terisolasi seukuran Bumi (R = 6,371×10⁶ m) hanya memiliki kapasitansi C_Bumi = 4π(8,854188×10⁻¹²) × 6,371×10⁶ ≈ 708,9 µF! Bandingkan dengan kapasitor elektronik kecil di papan sirkuit yang mudah mencapai 1.000 µF. Latihan: berapa jari-jari bola konduktor terisolasi agar mencapai kapasitansi tepat 1 F?</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini memperlakukan Bumi sebagai bola terisolasi di vakum tanpa pengaruh ionosfer (kapasitansi Bumi-ionosfer jauh lebih besar karena celahnya tipis).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik dalam Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.5 dan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html); meluruskan intuisi besaran satuan farad.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran fisik planet pasti menghasilkan kapasitansi ribuan farad.</p>
  </details>
  <details>
  <summary><h3>C. Limit Celah Tipis dan Perbandingan Tiga Geometri Kanonik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan secara simetris kapasitor pelat sejajar, silindris, dan sferis pada luas dan celah setara.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuktian ketika d = b − a ≪ a maka 4πε₀ ab/d ≈ ε₀(4πa²)/d = ε₀A/d; tabel perbandingan ketergantungan spasial E(r), V(r), u(r), dan faktor ketidakseragaman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak celah d = b − a [m]; rasio aspek d/a; medan maksimum E_maks = Vb/[a(b − a)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga geometri dengan menyamakan luas elektroda dalam A dan jarak celah d; uji apakah kelengkungan memperbesar E_maks (pelat < silinder < bola).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 5 cm dan b = 5,5 cm (d = 5 mm, d/a = 0,10), nilai C_bola = 61,2 pF sedangkan pendekatan pelat sejajar (A = 4πa²) memberi 55,6 pF (beda ~10% sesuai rasio b/a = 1,10). Latihan: hitung rasio E_maks/E_min pada bola konsentris dengan b = 2a.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan hanya berlaku pada medium vakum homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 2–4 berdasarkan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai C_iso = 4πε₀a untuk bola konsentris dengan celah sempit (b − a) ≪ a.</p>
  </details>
  <details>
  <summary><h3>D. Energi Medan Sferis dan Paradoks Energi Muatan Titik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi total tersimpan di luar bola konduktor bermuatan dan memahami divergensi energi saat jari-jari R → 0.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi U = ∫_R^∞ ½ε₀ [Q/(4πε₀r²)]² (4πr² dr) = Q²/(8πε₀R); implikasi fisis jari-jari elektron klasik r_e ketika energi elektrostatik disamakan dengan m_e c².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi diri elektrostatik U_self = Q²/(8πε₀R) [J]; energi diam elektron m_e c² ≈ 0,511 MeV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung u(r) = Q²/(32π²ε₀r⁴). 2. Integrasikan U = ∫_R^∞ u(r) 4πr² dr = Q²/(8πε₀R) = ½ Q² / C_iso. 3. Untuk bola konduktor beralas R, bandingkan terhadap batas Q²/(8πε₀a)(1 − a/b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola bermuatan Q = 2,0 µC berjari-jari R = 5,0 cm (kulit konduktor) menyimpan energi U = 359,50 mJ (cek Python di Bab 6B). Bila R diperkecil menuju nol (muatan titik sejati), U → ∞ yang menandakan batas teori klasik! Latihan: hitung jari-jari klasik elektron r_e = e²/(4πε₀ m_e c²).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori elektrostatika klasik tidak mampu menyelesaikan struktur internal elektron (memerlukan elektrodinamika kuantum/QED).</p>
  <h4>Keterkaitan</h4>
  <p>Analisis klasik Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8 dan Ch. 28; penghubung konseptual ke Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi total di luar bola bermuatan Q berjari-jari R sama dengan kQ²/R (lupa faktor ½).</p>
  </details>
  <details>
  <summary><h3>E. Perkiraan Kapasitansi Diri Tubuh Manusia dan Konduktor Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir orde besaran kapasitansi benda konduktor tak-simetris seperti tubuh manusia dalam kajian pelepasan muatan statik (ESD).</p>
  <h4>Poin bahasan</h4>
  <p>Model bola ekuivalen untuk objek 3D; parameter standar HBM (Human Body Model: C = 100 pF, R = 1,5 kΩ); perhitungan energi percikan statik saat menyentuh gagang pintu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi model tubuh manusia C_HBM ≈ 100 pF; tegangan statik V_ESD [kV]; energi pulsa U = ½CV² [mJ].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bola ekuivalen berjari-jari efektif R_eff ≈ 0,9 m untuk estimasi kasar C ≈ 4πε₀ R_eff ≈ 100 pF, lalu hitung energi pelepasan elektrostatik U = ½ C_HBM V_ESD².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tubuh manusia (C_HBM = 100 pF) yang termuati gesekan hingga V = 10 kV menyimpan energi U = ½ × 100×10⁻¹² × (10⁴)² = 5,0 mJ — cukup untuk dirasakan sebagai kejutan tajam dan sangat cukup untuk merusak gerbang oksida tipis MOSFET/IC modern. Latihan: berapa tegangan minimum agar energi pelepasan mencapai 10 µJ?</p>
  <h4>Batas Cakupan</h4>
  <p>HBM merupakan model pengujian industri disederhanakan; tidak membahas model CDM (Charged Device Model) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4B dan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) ke keselamatan elektrostatika sehari-hari; mengantar ke Bab 16 (ESD & spark gap).</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan tegangan statik beberapa kilovolt karena mengira muatannya terlalu kecil, padahal komponen semikonduktor sensitif terhadap orde mikrojoule.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kapasitansi Pasangan Konduktor Umum dan Matriks Koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi konsep kapasitansi ke sistem multi-konduktor sembarang menggunakan koefisien potensial dan koefisien kapasitansi Maxwell.</p>
  <details>
  <summary><h3>A. Definisi Umum Sistem N-Konduktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana hubungan linear antara muatan dan potensial dinyatakan melalui matriks kapasitansi ketika terdapat lebih dari dua konduktor.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip superposisi solusi persamaan Laplace; sistem persamaan Qᵢ = Σ Cᵢⱼ Vⱼ; pembedaan koefisien kapasitansi diri (Cᵢᵢ > 0) dan koefisien induksi (Cᵢⱼ < 0 untuk i ≠ j).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial konduktor ke-j Vⱼ [V]; muatan total konduktor ke-i Qᵢ [C]; matriks koefisien kapasitansi Cᵢⱼ [F].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan Vⱼ = 1 V dan semua konduktor lain 0 V. 2. Hitung muatan terinduksi Qᵢ pada seluruh konduktor. 3. Nilai tersebut adalah kolom ke-j matriks Cᵢⱼ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dua pelat sejajar dekat ground (konduktor 3), kapasitansi diri pelat 1 mencakup kapasitansi antar-pelat (C₁₂) ditambah kapasitansi bocor ke ground (C₁₀). Latihan: tuliskan sistem persamaan 2×2 untuk Q₁ dan Q₂ sebagai fungsi V₁ dan V₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk susunan konduktor kaku dalam medium linear tanpa muatan ruang bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan formulasi klasik Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I dan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira elemen luar diagonal Cᵢⱼ selalu bernilai positif (elemen luar diagonal matriks kapasitansi Maxwell selalu ≤ 0).</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Potensial Pᵢⱼ dan Sifat Simetri (Resiprositas)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan matriks kebalikan (elastansi/koefisien potensial) Pᵢⱼ dan membuktikan sifat simetri Cᵢⱼ = Cⱼᵢ melalui teorema resiprositas Green.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Vᵢ = Σ Pᵢⱼ Qⱼ; sifat simetri Pᵢⱼ = Pⱼᵢ dan Cᵢⱼ = Cⱼᵢ; makna fisis teorema resiprositas untuk desain elektroda dan sensor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien potensial Pᵢⱼ = (P⁻¹)⁻¹ → [P] = [C]⁻¹ [F⁻¹]; muatan Qⱼ [C].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan resiprositas dengan identitas Green: Σ Qᵢ Vᵢ′ = Σ Qᵢ′ Vᵢ untuk dua konfigurasi muatan berbeda pada geometri konduktor yang sama, yang langsung memaksa Pᵢⱼ = Pⱼᵢ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika menempatkan 1 nC pada konduktor A menaikkan potensial konduktor B sebesar +5,0 V, maka menempatkan 1 nC pada konduktor B pasti menaikkan potensial konduktor A tepat sebesar +5,0 V — betapapun anehnya bentuk A dan B! Latihan: verifikasi bahwa matriks 2×2 simetris pasti memiliki invers simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem non-resiprokal dengan medium gyrotropik atau magnetoplama.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk teorema resiprositas Green dalam Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.10 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konduktor yang jauh lebih besar akan menghasilkan potensial induksi lebih besar pada pasangannya secara tidak simetris.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitansi Sebagian (Partial Capacitance) vs Matriks Maxwell</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi matriks koefisien Maxwell Cᵢⱼ ke model kapasitor diskrit fisik (kapasitansi mutual cᵢⱼ ≥ 0) yang dipakai di simulator rangkaian.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan cᵢⱼ = −Cᵢⱼ (untuk i ≠ j) dan cᵢ₀ = Σⱼ Cᵢⱼ; cara membaca kapasitas antar-node pada skematik SPICE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi parsial fisik antar-konduktor cᵢⱼ ≥ 0 [F]; kapasitansi bocor ke tak-hingga cᵢ₀ ≥ 0 [F].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua konduktor di atas bidang ground: Q₁ = c₁₀ V₁ + c₁₂(V₁ − V₂) = (c₁₀ + c₁₂)V₁ − c₁₂V₂. Bandingkan dengan Q₁ = C₁₁V₁ + C₁₂V₂ sehingga c₁₂ = −C₁₂ dan c₁₀ = C₁₁ + C₁₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika matriks Maxwell 2-konduktor adalah C₁₁ = 15 pF, C₂₂ = 20 pF, C₁₂ = C₂₁ = −8 pF, maka kapasitansi mutual fisik antar keduanya c₁₂ = 8 pF, kapasitansi 1 ke ground c₁₀ = 7 pF, dan kapasitansi 2 ke ground c₂₀ = 12 pF. Latihan: cek konservasi tanda seluruh kapasitansi parsial bernilai positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan model SPICE skala besar berada di ranah rekayasa kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan dari teori medan Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) menuju pemodelan rangkaian dan sensor diferensial di Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai negatif C₁₂ secara langsung sebagai komponen kapasitor di simulator rangkaian.</p>
  </details>
  <details>
  <summary><h3>D. Energi Elektrostatik dalam Bentuk Matriks ½ Qᵀ P Q</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan energi total tersimpan pada sistem N-konduktor menggunakan bentuk kuadratik matriks kapasitansi dan potensial.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspresi U = ½ Σᵢ Qᵢ Vᵢ = ½ Σᵢⱼ Cᵢⱼ Vᵢ Vⱼ = ½ Σᵢⱼ Pᵢⱼ Qᵢ Qⱼ; sifat definit positif matriks C dan P karena U > 0 untuk setiap keadaan bermuatan tak-nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor muatan Q [C]; vektor potensial V [V]; energi elektrostatik total U [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung U dengan merakit konduktor secara proporsional dari skala λ = 0 hingga λ = 1: dW = Σ Vᵢ(λ) dQᵢ(λ) = λ (Σ Qᵢ Vᵢ) dλ, lalu integrasikan ∫₀¹ λ dλ = ½.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan matriks Bab 5C pada V₁ = 10 V dan V₂ = 5 V, diperoleh Q₁ = 15(10) − 8(5) = 110 pC dan Q₂ = −8(10) + 20(5) = 20 pC. Maka U = ½(110×10 + 20×5) pJ = 600 pJ. Latihan: cek hasil yang sama lewat jumlah energi tiga kapasitor parsial c₁₀, c₂₀, dan c₁₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi statik murni tanpa energi radiasi.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai penurunan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.11 dan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku silang 2C₁₂V₁V₂ dalam bentuk kuadratik sehingga menghitung energi secara tidak tepat.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan Dua Kawat Sejajar dan Kapasitansi Parasitik Jalur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kapasitansi per satuan panjang dua kawat sejajar di udara serta menaksir crosstalk kapasitif antarjalur sejajar.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi potensial dua muatan garis ±λ; rumus eksak C/L = πε₀ / arcosh(D/(2a)) dan pendekatan kawat tipis πε₀ / ln(D/a); aplikasi praktis pada kabel daya dan saluran komunikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari kawat a [m]; jarak sumbu ke sumbu D [m]; panjang sejajar L [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat D ≫ a, gunakan C/L ≈ πε₀ / ln(D/a). Apabila terdapat bidang ground di dekat kawat, gunakan metode bayangan (jarak 2h) untuk menghitung C_ground = 2πε₀ / ln(2h/a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kawat telepon udara berjari-jari a = 1,0 mm yang berjarak D = 20 mm sepanjang L = 10 m memiliki C/L ≈ π(8,854×10⁻¹²) / ln(20) = 9,28 pF/m → C_tot = 92,8 pF. Latihan: hitung kapasitansi satu kawat ke bidang tanah pada ketinggian h = 5 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perambatan gelombang dan induktansi saluran transmisi tidak dibahas di buku elektrostatika ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2 dan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 2.7; melengkapi seluruh geometri dasar Bab 2–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus ln(D/a) ketika D sangat dekat dengan 2a sehingga mengabaikan efek kedekatan (proximity effect) distribusi muatan permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Energi Tersimpan Sistem Muatan Diskrit dan Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kerja perakitan muatan diskrit dan kontinu dengan konsep energi tersimpan di kapasitor sebelum beralih sepenuhnya ke representasi rapat energi medan lokal di Bab 7.</p>
  <details>
  <summary><h3>A. Energi Perakitan Sistem Muatan Titik Diskrit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi potensial elektrostatik total untuk konfigurasi n muatan titik dengan menghindari penghitungan ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Perakitan muatan satu per satu dari tak-hingga; bentuk U = ½ Σᵢ qᵢ V(rᵢ) = (1/4πε₀) Σ_{i<j} qᵢqⱼ/rᵢⱼ; tanda positif (tolak-menolak) vs negatif (tarik-menarik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Muatan titik qᵢ, qⱼ [C]; jarak antar muatan rᵢⱼ = |rᵢ − rⱼ| [m]; energi perakitan U [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua pasangan unik (i < j) sebanyak n(n − 1)/2 pasangan. Jumlahkan k_e qᵢqⱼ / rᵢⱼ untuk tiap pasangan tanpa menyertakan suku diri (i = j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): tiga muatan identik q = +1,0 µC di sudut segitiga sama sisi bersisi s = 0,10 m membentuk 3 pasangan unik, sehingga U = 3 × 8,98755×10⁹ × (10⁻⁶)² / 0,10 = 269,627 mJ. Latihan: berapa energi sistem jika satu muatan diubah tandanya menjadi −1,0 µC?</p>
  <h4>Batas Cakupan</h4>
  <p>Energi diri masing-masing muatan titik (rᵢᵢ = 0) sengaja dikeluarkan karena bernilai tak-hingga dalam teori klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4.1 dan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8; fondasi menuju distribusi kontinu Bab 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ganda setiap pasangan muatan (misal mengalikan 6 bukan 3 untuk segitiga) tanpa faktor ½.</p>
  </details>
  <details>
  <summary><h3>B. Energi Distribusi Muatan Kontinu (Volume dan Permukaan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi elektrostatik untuk distribusi muatan volume ρ(r) dan permukaan σ(r) melalui integral.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus U = ½ ∫ ρ(r)V(r) dτ dan U = ½ ∫ σ(r)V(r) dA; perbandingan energi bola bermuatan seragam U = (3/5)k_e Q²/R terhadap kulit bola konduktor U = (1/2)k_e Q²/R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat muatan volume ρ [C·m⁻³]; rapat muatan permukaan σ [C·m⁻²]; elemen volume dτ [m³].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan medan E dan potensial V(r) dari distribusi ρ atau σ. 2. Substitusikan ke U = ½ ∫ ρV dτ (atau ½ ∫ σV dA). 3. Periksa konsistensi melalui integral medan ½ε₀ ∫ E² dτ (Bab 7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (terverifikasi Python): untuk muatan total Q = 2,0 µC pada jari-jari R = 5,0 cm, energi bola isolator bermuatan seragam adalah U = (3/5) × 8,98755×10⁹ × (2×10⁻⁶)² / 0,050 = 431,402 mJ, sedangkan kulit bola konduktor hanya U = 359,502 mJ (perbedaan 71,90 mJ berasal dari energi medan di dalam bola r < R!). Latihan: verifikasi angka 71,90 mJ dengan mengintegralkan ½ε₀E² dari 0 sampai R.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan distribusi muatan tetap (statik) selama proses perakitan.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4.2–2.4.3 dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973); bukti krusial kesetaraan dengan energi medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi bola bermuatan seragam sama dengan energi kulit bola konduktor berjari-jari dan bermuatan sama.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitansi dan Energi Tersimpan pada Kapasitor Linear</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan konsistensi penuh antara rumus perakitan muatan U = ½ ∫ σV dA dan rumus rangkaian U = ½CV² = Q²/(2C).</p>
  <h4>Poin bahasan</h4>
  <p>Pada dua pelat ekipotensial V₊ dan V₋: U = ½(Q V₊ + (−Q) V₋) = ½ Q ΔV; substitusi Q = CΔV menghasilkan ketiga bentuk energi kapasitor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda potensial ΔV = V₊ − V₋ [V]; muatan bebas Q [C]; energi U [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih salah satu dari tiga rumus sesuai besaran yang dijaga tetap: gunakan U = Q²/(2C) untuk analisis muatan tetap (terisolasi), dan U = ½CV² untuk analisis tegangan tetap (terhubung sumber).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kapasitor 221,35 pF (Bab 2A) dengan V = 400 V, Q = 88,54 nC: bentuk ½QV memberi 17,71 µJ, ½CV² memberi 17,71 µJ, dan Q²/(2C) memberi 17,71 µJ — semuanya konsisten! Latihan: hitung perubahan energi ΔU ketika muatan kapasitor digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tepat untuk sistem linear di mana Q ∝ ΔV.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1; jembatan dari Bab 6B ke aplikasi transien dan jaringan Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan U = QV tanpa faktor ½ karena menyamakannya dengan pemindahan muatan uji pada medan luar konstan.</p>
  </details>
  <details>
  <summary><h3>D. Energi Interaksi dan Energi Diri: Mengapa Energi Total Positif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis perbedaan antara energi interaksi yang dapat negatif dan energi total medan ½ε₀ ∫ E² dτ yang selalu non-negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi E = E₁ + E₂ → ∫ E² dτ = ∫ E₁² dτ + ∫ E₂² dτ + 2 ∫ E₁·E₂ dτ; dua suku pertama adalah energi diri positif, suku silang adalah energi interaksi yang bisa bernilai negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan masing-masing sumber E₁, E₂ [V·m⁻¹]; suku silang interaksi U_int = ε₀ ∫ E₁·E₂ dτ [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghitung gaya antara dua benda bermuatan yang kaku, energi diri masing-masing benda konstan sehingga hanya turunan energi interaksi U_int yang menyumbang gaya F = −∇U_int.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sepasang muatan +q dan −q, energi interaksi bernilai negatif (−k_e q²/r), sehingga keduanya tarik-menarik; namun total energi integral medan ½ε₀ ∫ |E₁ + E₂|² dτ tetap selalu positif karena menyertakan energi diri positif tak-hingga di dekat tiap inti muatan. Latihan: buktikan bahwa suku silang ε₀ ∫ E₁·E₂ dτ untuk dua muatan titik terpisah r tepat sama dengan k_e q₁q₂/r.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis renormalisasi energi diri kuantum di luar cakupan fisika klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Wawasan mendalam langsung dari Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa rumus U = ½ ∫ ρV dτ dan U = ½ε₀ ∫ E² dτ saling bertentangan ketika menjumpai energi negatif pada pasangan muatan berlawanan tanda.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Konservasi Kerja–Energi pada Pergeseran Muatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan perubahan energi elektrostatik ΔU dengan kerja agen luar W_luar saat memindahkan muatan dalam sistem terisolasi.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi tanda fisika: W_luar = +ΔU = −W_medan (proses kuasi-statik tanpa perubahan energi kinetik); contoh menggerakkan pelat kapasitor terisolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja agen eksternal W_luar [J]; kerja medan elektrostatik W_medan [J]; perubahan energi ΔU [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada energi kinetik tersisa (kecepatan awal = akhir = 0). Jika sistem terisolasi tanpa baterai, maka seluruh kerja mekanik yang dilakukan agen luar langsung tersimpan sebagai kenaikan energi medan ΔU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menarik kedua pelat kapasitor sejajar terisolasi (Bab 2A) dari jarak 2 mm menjadi 4 mm menggandakan energi dari 17,71 µJ menjadi 35,42 µJ; berarti agen luar melakukan kerja positif W_luar = +17,71 µJ melawan gaya tarik antarpelat. Latihan: berapa gaya rata-rata selama penarikan sepanjang Δd = 2 mm?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kerja baterai saat tegangan dijaga konstan (dibahas pada Bab 8B).</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai kaidah konservasi energi mekanik-elektrostatik Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 1; mengantar ke Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan tanda kerja oleh medan listrik (W_medan) dengan kerja oleh tangan/agen luar (W_luar).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rapat Energi Medan Listrik di Vakum (u = ½ε₀E²)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan ekspresi rapat energi medan listrik di ruang hampa, membandingkan lokasi energi dalam pandangan muatan versus medan, dan menghitung rapat energi serta batas fisiknya di udara.</p>
  <details>
  <summary><h3>A. Penurunan Rapat Energi dari Kapasitor Pelat Sejajar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rapat energi elektrostatik u = ½ε₀E² secara intuitif dari kapasitor pelat sejajar ideal di vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Energi tersimpan U = ½CV², substitusi C = ε₀A/d dan V = Ed; pembagian terhadap volume ruang antarpelat Ad menghasilkan u = U/(Ad) = ½ε₀E².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat energi volumetrik u [J·m⁻³]; permitivitas ruang hampa ε₀ = 8,8541878188×10⁻¹² F·m⁻¹; kuat medan E [V·m⁻¹]; volume ruang antarpelat τ = Ad [m³].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis U = ½CV²; (2) Ganti C = ε₀A/d dan V = Ed sehingga U = ½ε₀E²(Ad); (3) Bagi dengan volume τ = Ad untuk memperoleh u = ½ε₀E². Rumus ini berlaku universal di setiap titik ruang hampa, bukan hanya di dalam kapasitor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kapasitor pelat sejajar A = 0,05 m², d = 2 mm, V = 400 V (Bab 2A), medan E = 200,0 kV/m menghasilkan u = ½(8,8542×10⁻¹²)(2,0×10⁵)² = 0,1771 J/m³. Dikalikan volume τ = 0,05 × 0,002 = 10⁻⁴ m³ diperoleh U = 17,71 µJ. Latihan: jika E digandakan menjadi 400 kV/m, berapa faktor kenaikan u?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk vakum dan udara bertekanan standar (ε_r ≈ 1,00059); polarisasi dielektrik P tidak dibahas (milik Buku 10 dan Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Diturunkan mengikuti Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 1.11 dan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf); melanjutkan Bab 6C ke perumusan umum medan di Subbab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus u = ½ε₀E² hanya berlaku pada medan seragam di antara dua pelat sejajar.</p>
  </details>
  <details>
  <summary><h3>B. Derivasi Umum Rapat Energi dari Teorema Divergensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa energi elektrostatik total untuk distribusi muatan sembarang dapat ditulis sebagai integral volume U = ½ε₀ ∫ E² dτ.</p>
  <h4>Poin bahasan</h4>
  <p>Mulai dari U = ½ ∫ ρV dτ, substitusi hukum Gauss diferensial ρ = ε₀∇·E, integrasi parsial menggunakan identitas vektor ∇·(VE) = V(∇·E) + E·∇V, penerapan teorema divergensi, dan batas E = −∇V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat muatan volume ρ [C·m⁻³]; potensial V [V]; elemen volume dτ [m³]; elemen luas permukaan batas dS [m²]; operator nabla ∇ [m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) U = (ε₀/2) ∫_τ V(∇·E) dτ; (2) Gunakan integrasi parsial: U = (ε₀/2)[∮_S V E·dS − ∫_τ E·∇V dτ]; (3) Substitusi −∇V = E sehingga U = (ε₀/2)[∮_S V E·dS + ∫_τ E² dτ]; (4) Untuk distribusi muatan terbatas, saat jari-jari R → ∞ berlaku V ~ R⁻¹, E ~ R⁻², dan luas S ~ R², sehingga suku permukaan meluruh ~ R⁻¹ → 0, menyisakan U = ½ε₀ ∫_τ E² dτ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bola bermuatan kulit tipis (Bab 6B) dengan q = 2 µC dan R = 5 cm, integral E² dari r = R sampai ∞ menghasilkan (ε₀/2) ∫_R^∞ [q/(4πε₀r²)]² (4πr² dr) = q²/(8πε₀R) = 359,502 mJ, identik dengan U = ½qV(R). Latihan: verifikasi bahwa batas suku permukaan untuk muatan total nol (dipol) meluruh lebih cepat, yaitu ~ R⁻³.</p>
  <h4>Batas Cakupan</h4>
  <p>Suku permukaan tidak boleh dibuang jika volume integrasi tidak mencakup seluruh ruang; berlaku untuk medan statik vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuktian formal sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4.3 dan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.11; melengkapi Subbab 7A dan mendasari Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus integral permukaan secara otomatis ketika memotong ruang integrasi hanya pada bola berjari-jari berhingga.</p>
  </details>
  <details>
  <summary><h3>C. Lokalisasi Energi: Pandangan Medan versus Pandangan Muatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan interpretasi lokasi penyimpanan energi dalam kerangka potensial-muatan (½∫ρV dτ) dan kerangka medan (½ε₀∫E² dτ).</p>
  <h4>Poin bahasan</h4>
  <p>Equivalensi integral global vs distribusi lokal yang berbeda; bukti eksperimental/teoretis melalui radiasi elektromagnetik dan relativitas khusus bahwa energi benar-benar berada di medan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat energi berbasis muatan ½ρV [J·m⁻³]; rapat energi berbasis medan ½ε₀E² [J·m⁻³]; momentum energi medan (pratinjau). </p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kedua integral hanya sebagai dua cara menghitung total U secara global di seluruh ruang untuk elektrostatika. Untuk dinamika medan (gelombang merambat di ruang hampa di mana ρ = 0), hanya kerangka rapat energi medan u = ½ε₀E² yang konsisten dengan hukum konservasi energi lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bola konduktor terisolasi berjari-jari R, ρ hanya ada di permukaan (r = R) sehingga ½ρV bernilai nol di luar bola; sebaliknya u = ½ε₀E² bernilai nol di dalam bola dan seluruh energi 359,502 mJ tersebar di luar r > R, dengan separuh energi berada pada selang R < r < 2R. Latihan: buktikan bahwa tepat 50% energi medan kulit bola berada di antara r = R dan r = 2R.</p>
  <h4>Batas Cakupan</h4>
  <p>Dinamika vektor Poynting dan radiasi tidak dibahas rinci (ranah elektrodinamika lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada diskusi konseptual Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4.4; memperdalam Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa energi hanya ada di dalam logam konduktor dan ruang hampa di antara pelat benar-benar kosong energi.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Integral Rapat Energi pada Geometri Simetris</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan integral volume U = ½ε₀ ∫ E² dτ untuk menghitung energi total bola bermuatan seragam dan kabel koaksial.</p>
  <h4>Poin bahasan</h4>
  <p>Pecah domain integrasi sesuai daerah rumus medan E(r); integrasi elemen kulit bola 4πr² dr dan kulit silinder 2πrL dr.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari bola R [m]; rapat muatan seragam ρ₀ [C·m⁻³]; jari-jari silinder dalam a dan luar b [m]; panjang L [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan E(r) di setiap wilayah menggunakan hukum Gauss; (2) Kuadratkan E(r) dan kalikan faktor Jacobian geometri; (3) Jumlahkan integral dari setiap wilayah; (4) Verifikasi hasil terhadap U = ½QΔV atau U = Q²/(2C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola isolator bermuatan seragam q = 2 µC, R = 5 cm memiliki medan dalam E_in = qr/(4πε₀R³) dan medan luar E_out = q/(4πε₀r²). Integral dalam menyumbang 1/5 dari energi kulit bola (71,900 mJ), dan integral luar menyumbang 359,502 mJ, sehingga total U_unif_sph = 431,402 mJ = (3/5) k_e q²/R. Latihan: hitung fraksi energi total kabel koaksial (a = 2 mm, b = 8 mm) yang berada di paruh dalam 2 mm < r < 4 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan media vakum atau udara homogen tanpa polarisasi magnetik maupun efek tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan metode Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4.3 dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 1.11; menghubungkan Bab 3–4 dengan energi total Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan daerah bagian dalam (r < R) saat menghitung energi total bola bermuatan volume seragam.</p>
  </details>
  <details>
  <summary><h3>E. Skala Rapat Energi Medan Listrik: Atmosfer, Kapasitor, dan Batas Tembus Udara</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan orde besaran rapat energi medan listrik di berbagai konteks fisika dari atmosfer bumi hingga batas tembus udara.</p>
  <h4>Poin bahasan</h4>
  <p>Rapat energi cuaca cerah (E ≈ 100 V/m), kapasitor vakum tegangan sedang, hingga kuat medan tembus udara kering (E_brk ≈ 3×10⁶ V/m) pada tekanan 1 atm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan atmosfer cuaca cerah E_fair ≈ 100 V·m⁻¹; medan tembus udara E_brk ≈ 3×10⁶ V·m⁻¹; rapat energi batas udara u_brk [J·m⁻³].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung u = ½ε₀E² untuk masing-masing nilai E, lalu bandingkan terhadap rapat energi mekanik atau kimia tipikal (misalnya baterai Li-ion ~10⁹ J·m⁻³) untuk memahami mengapa kapasitor udara/vakum memiliki rapat energi rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cuaca cerah E_fair = 100 V/m, u_fair = ½(8,8542×10⁻¹²)(100)² = 44,271 nJ/m³. Pada batas tembus udara kering E_brk = 3,0×10⁶ V/m, u_brk = ½(8,8542×10⁻¹²)(3,0×10⁶)² = 39,84 J/m³. Nilai 39,84 J/m³ jauh lebih kecil dari densitas energi bahan bakar maupun baterai. Latihan: hitung berapa volume ruang udara yang dibutuhkan untuk menyimpan 1 kJ tepat di ambang tembus listrik 3 MV/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Kuat medan tembus udara bergantung tekanan dan jarak celah (dibahas rinci dengan hukum Paschen pada Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Data konstanta NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) dan acuan atmosfer Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 9; mempersiapkan Bab 12 (batas vakum) dan Bab 16 (spark gap).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitor udara mampu menggantikan tangki bahan bakar atau baterai kimia untuk penyimpanan energi besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kerja Pengisian, Gaya, dan Tekanan Medan pada Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesetimbangan energi selama pergeseran geometris kapasitor pada kondisi muatan konstan vs tegangan konstan, serta menghitung gaya dan tekanan elektrostatik pada permukaan konduktor.</p>
  <details>
  <summary><h3>A. Gaya pada Pelat Kapasitor: Pergeseran pada Muatan Konstan (Sistem Terisolasi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besar dan arah gaya tarik antarpelat kapasitor dengan metode prinsip kerja virtual pada muatan Q konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan F = −(dU/dx)_Q; karena U = Q²/(2C(x)), diperoleh F_x = +(Q²/(2C²))(dC/dx); hasil pelat sejajar F = −Q²/(2ε₀A) = −½ε₀AE².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya mekanik F_x [N]; koordinat pergeseran pelat x [m]; kapasitas C(x) [F]; energi pada Q tetap U(x) = Q²/(2C(x)) [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Kunci muatan Q (baterai dilepas); (2) Tulis U(x) = Q²/(2C(x)); (3) Turunkan terhadap x dengan tanda minus: F = −(∂U/∂x)_Q; (4) Tanda minus berarti gaya mengarah ke posisi yang meminimalkan energi U (pelat saling tarik). Perhatikan mengapa gaya adalah ½QE (bukan QE): pelat tidak mengalami medannya sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kapasitor pelat sejajar A = 0,05 m², d = 2 mm, V = 400 V (Bab 2A), Q = 88,54 nC, E = 200 kV/m, sehingga besar gaya tarik adalah F = Q²/(2ε₀A) = ½QE = ½(88,54×10⁻⁹)(2,0×10⁵) = 8,854 mN. Latihan: buktikan faktor ½ menggunakan rata-rata medan tepat di dalam dan tepat di luar permukaan pelat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi kuasi-statik vakum tanpa dielektrik geser.</p>
  <h4>Keterkaitan</h4>
  <p>Diturunkan sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.2 dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.6; mengembangkan Bab 6E menuju konsep tekanan elektrostatik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung gaya tarik antarpelat dengan F = QE sehingga menghasilkan nilai dua kali lipat terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran pada Tegangan Konstan: Peran Kerja Baterai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis keseimbangan energi saat geometri kapasitor diubah sementara baterai tetap terhubung menjaga tegangan V konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Kerja baterai W_bat = V ΔQ = V² ΔC; perubahan energi tersimpan ΔU = ½V² ΔC; kerja mekanik yang keluar W_mek = W_bat − ΔU = ½V² ΔC; gaya F_x = +(∂U/∂x)_V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja baterai W_bat [J]; perubahan muatan ΔQ [C]; perubahan kapasitansi ΔC [F]; gaya pada tegangan tetap F_x = +½V²(dC/dx) [N].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Catat tanda positif pada rumus gaya F_x = +(∂U/∂x)_V; (2) Saat pelat ditarik menjauh pada V konstan, C turun sehingga ΔU < 0, baterai menyerap energi (ΔQ < 0) dan agen luar tetap harus melakukan kerja positif; (3) Bandingkan nilai numerik gaya terhadap metode Q konstan — besar gaya F tetap sama persis pada posisi x yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat A = 0,05 m² pada V = 400 V ditarik dari d = 2 mm (C = 221,35 pF) ke d = 4 mm (C = 110,68 pF). Energi tersimpan turun dari 17,71 µJ ke 8,85 µJ (ΔU = −8,85 µJ). Muatan kembali ke baterai sebesar |ΔQ| = 44,27 nC, sehingga W_bat = −17,71 µJ. Kerja agen luar adalah W_luar = ΔU − W_bat = +8,85 µJ. Latihan: buktikan bahwa tepat setengah kerja baterai menjadi energi kapasitor saat pelat didekatkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan resistansi kawat dan induktansi radiasi transien saat muatan mengalir ke/dari baterai.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada analisis energi Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.2 dan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8; melengkapi Subbab 8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda minus F = −(∂U/∂x)_V ketika tegangan dijaga tetap oleh baterai.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan Elektrostatik pada Permukaan Konduktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan tekanan elektrostatik p = ½ε₀E² = σ²/(2ε₀) yang selalu mendorong permukaan konduktor ke arah luar.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan rapat muatan permukaan σ = ε₀E_luar, medan rata-rata di lapisan tipis muatan E_avg = ½E_luar = σ/(2ε₀), gaya per satuan luas f = σE_avg = ½ε₀E² = u.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan elektrostatik p [Pa = N·m⁻²]; rapat muatan permukaan σ [C·m⁻²]; medan tepat di luar permukaan E [V·m⁻¹]; satuan identik dengan rapat energi [J·m⁻³].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung medan luar tepat di permukaan konduktor E = σ/ε₀; (2) Hitung tekanan elektrostatik keluar p = σ²/(2ε₀) = ½ε₀E²; (3) Periksa arah gaya: selalu tegak lurus keluar menjauhi permukaan konduktor, baik muatannya positif maupun negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pelat kapasitor sejajar Bab 2A (E = 200 kV/m), tekanan elektrostatik p_pp = ½ε₀E² = 0,1771 Pa (sebanding dengan gaya 8,854 mN dibagi luas 0,05 m²). Pada ambang tembus udara E_brk = 3,0 MV/m, p_brk = 39,84 Pa (~0,0004 atm). Latihan: hitung kuat medan listrik yang diperlukan di vakum agar tekanan elektrostatik mencapai 1 atm (101.325 Pa).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku tepat di permukaan konduktor ideal dalam kesetimbangan elektrostatik di vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.3 dan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.11; menghubungkan rapat energi Bab 7A dengan mekanika permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira permukaan konduktor bermuatan negatif mengalami tekanan ke dalam; kuadrat E selalu memberi arah keluar.</p>
  </details>
  <details>
  <summary><h3>D. Energi dan Kerugian Pengisian Kapasitor melalui Resistor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema separuh energi (50% terbuang sebagai panas Joule) saat mengisi kapasitor kosong melalui resistor dari sumber tegangan DC ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Energi sumber W_s = QV = CV²; energi tersimpan kapasitor U = ½CV²; disipasi energi panas di resistor W_R = ∫ I²R dt = ½CV², tidak bergantung pada nilai R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi pengisi R [Ω]; konstanta waktu RC τ_RC = RC [s]; arus transien I(t) = (V/R)e^(−t/RC) [A]; energi disipasi W_R [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Selesaikan persamaan rangkaian V = IR + Q/C untuk memperoleh I(t); (2) Integralkan I²R dari t = 0 hingga ∞; (3) Bandingkan dengan U = ½CV² dan W_s = CV². Perhatikan bahwa pada batas R → 0 dalam rangkaian nyata, sisa energi terpancarkan sebagai gelombang elektromagnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengisi kapasitor C = 8 µF hingga V = 100 V dari baterai DC ideal: baterai menyuplai W_s = 80,00 mJ, kapasitor menyimpan U = 40,00 mJ, dan resistor (apakah 1 Ω atau 10 kΩ) mendisipasikan tepat W_R = 40,00 mJ sebagai panas. Latihan: hitung energi terdisipasi jika kapasitor diisi bertahap dua langkah melalui tegangan 50 V lalu 100 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengisian sumber arus konstan atau konverter induktif efisiensi tinggi tidak termasuk bahasan elektrostatik dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Diulas pada Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 4 dan Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I; mengantar ke kehilangan energi redistribusi Bab 11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menduga memperkecil nilai resistor R dapat menghilangkan kerugian panas pengisian dari sumber tegangan konstan.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Awal: Penggerak Elektrostatik dan Aktuator Pelat Sejajar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaplikasikan rumus gaya elektrostatik dan keseimbangan pegas untuk menjelaskan fenomena pull-in instability pada aktuator MEMS.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan gaya listrik F_e = ½ε₀AV²/x² dengan gaya pegas mekanik F_p = k(d₀ − x); instabilitas tarik-masuk terjadi ketika perpindahan mencapai sepertiga celah awal (x_pull = 2d₀/3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta pegas k [N·m⁻¹]; celah awal tanpa tegangan d₀ [m]; posisi celah aktual x [m]; tegangan pull-in V_PI = √(8kd₀³/(27ε₀A)) [V].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Samakan F_e(x) = F_p(x) untuk memperoleh V²(x) = (2k/(ε₀A)) x²(d₀ − x); (2) Cari titik maksimum d(V²)/dx = 0; (3) Diperoleh x = (2/3)d₀ dan tegangan kritis V_PI. Untuk V > V_PI, pelat langsung menutup rapat (snap-in).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aktuator mikro vakum dengan A = 100 µm × 100 µm = 10⁻⁸ m², d₀ = 2 µm, dan k = 1,0 N/m memiliki tegangan tarik-masuk V_PI = √(8 × 1,0 × (2×10⁻⁶)³ / (27 × 8,8542×10⁻¹² × 10⁻⁸)) ≈ 163,6 V. Latihan: tentukan bagaimana V_PI berubah jika celah awal d₀ diperkecil menjadi 1 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dinamika redaman gas (squeeze-film damping) dan gaya van der Waals skala nano tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi mekanisme gaya elektrostatik Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.6; membuka jalan ke sensor kapasitif di Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jarak celah pelat fleksibel dapat dikontrol stabil mendekati nol hanya dengan menaikkan tegangan DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Reduksi Jaringan Kapasitor Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan aturan kombinasi kapasitor paralel di udara/vakum berdasarkan kesamaan beda potensial dan penjumlahan muatan serta energi tersimpan.</p>
  <details>
  <summary><h3>A. Syarat Koneksi Paralel dan Derivasi C_eq = Σ Cᵢ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus kapasitansi ekuivalen hubungan paralel dari prinsip simetri beda potensial dan kekekalan muatan.</p>
  <h4>Poin bahasan</h4>
  <p>Dua atau lebih kapasitor yang kedua terminalnya terhubung pada simpul potensial yang sama memiliki ΔV₁ = ΔV₂ = ... = ΔV; muatan total Q_tot = Σ Qᵢ → C_p = Σ Cᵢ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi ekuivalen paralel C_p [F]; muatan cabang Qᵢ = CᵢΔV [C]; beda potensial bersama ΔV [V]; indeks komponen i = 1, ..., N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan kedua ujung semua cabang berada di pasangan simpul yang persis sama tanpa komponen di antaranya; (2) Terapkan Q_tot = Q₁ + Q₂ + ... + Q_N = (C₁ + C₂ + ... + C_N)ΔV; (3) Bagi dengan ΔV untuk memperoleh C_p = Σ Cᵢ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kapasitor C₁ = 6 µF dan C₂ = 12 µF dihubungkan paralel menghasilkan C_p = 6 + 12 = 18 µF. Pada beda potensial 50 V, Q₁ = 300 µC, Q₂ = 600 µC, dan Q_tot = 900 µC. Latihan: berapa kapasitansi total jika ditambahkan satu lagi kapasitor 2 µF secara paralel?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kapasitor ideal tanpa induktansi/resistansi seri parasitik (ESL/ESR).</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai kaidah dasar Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1; fondasi kombinasi seri di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua kapasitor yang tergambar bersebelahan secara geometris otomatis terhubung paralel tanpa memeriksa simpul listriknya.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Geometris: Penambahan Luas Pelat Efektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan aturan penjumlahan paralel dengan geometri kapasitor pelat sejajar melalui penjumlahan luas permukaan aktif.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kapasitor pelat sejajar dengan jarak d sama yang diparalelkan ekuivalen dengan satu pelat berluas A_tot = A₁ + A₂; konsistensi terhadap C = ε₀(A₁ + A₂)/d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas masing-masing pelat A₁, A₂ [m²]; jarak seragam d [m]; kapasitansi gabungan C_p [F].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah kapasitor paralel masih dalam batas desain vakum, periksa masing-masing medan Eᵢ = V/dᵢ; bila jarak dᵢ berbeda, pelat berjarak paling sempit menerima kuat medan tertinggi dan menentukan batas tembus listrik rangkaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghubungkan paralel 4 buah kapasitor pelat sejajar identik (masing-masing A = 0,05 m², d = 2 mm, C = 221,35 pF dari Bab 2A) menghasilkan C_p = 885,42 pF, sama persis dengan satu kapasitor berluas 0,20 m² pada d = 2 mm. Latihan: jika satu dari empat kapasitor memiliki d = 1 mm, bagaimana tegangan maksimum yang diizinkan di udara?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan medan tepi antarpelat saat ditempatkan berdekatan secara fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 6; memperkaya intuisi geometri Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tegangan kerja (voltage rating) gabungan paralel bertambah seperti kapasitasnya.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Muatan dan Aditivitas Energi pada Rangkaian Paralel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung distribusi muatan dan energi tersimpan pada setiap cabang paralel serta membuktikan kekekalan energi total.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio muatan Qᵢ/Q_tot = Cᵢ/C_p; energi tiap cabang Uᵢ = ½CᵢV²; total energi U_tot = Σ Uᵢ = ½C_p V².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi muatan cabang f_Q,i = Cᵢ/C_p [tak berdimensi]; energi cabang Uᵢ [J]; energi total U_tot [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung tegangan bersama V; (2) Hitung Qᵢ = CᵢV dan Uᵢ = ½CᵢV² untuk tiap cabang; (3) Verifikasi Σ Qᵢ = C_p V dan Σ Uᵢ = ½C_p V². Cabang berkapasitansi terbesar menyimpan muatan dan energi terbanyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C₁ = 6 µF dan C₂ = 12 µF paralel pada V = 50 V, energi tersimpan adalah U₁ = 7,50 mJ dan U₂ = 15,00 mJ; jumlahnya 22,50 mJ, sama tepat dengan ½(18 µF)(50)² = 22,50 mJ. Latihan: hitung rasio energi U₂/U₁ dan bandingkan dengan rasio kapasitansi C₂/C₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku saat seluruh cabang sudah dalam kesetimbangan elektrostatik (tidak ada arus mengalir antar cabang).</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan prinsip energi Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1; membedakan distribusi energi paralel dari seri di Bab 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi muatan total secara merata (Q₁ = Q₂) pada dua kapasitor paralel dengan nilai C berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Bank Kapasitor Paralel dan Batas Arus Kejut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip penyusunan bank kapasitor paralel untuk mencapai kapasitas besar dan resistansi seri ekuivalen (ESR) yang rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitansi meningkat N kali pada susunan N modul paralel; resistansi internal efektif ESR_eq = ESR/N; implikasi arus kejut puncak dan energi pelepasan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah modul paralel N; kapasitansi per modul C₀ [F]; arus puncak hubung singkat sesaat I_peak ≈ V/ESR_eq [A].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan susunan paralel ketika kebutuhan utama adalah menaikkan energi total pada tegangan tetap dan menurunkan rugi daya I²·ESR saat pulsa pelepasan cepat. Perhatikan juga bahwa tegangan maksimum tetap dibatasi oleh modul dengan rating terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 kapasitor vakum identik 2 nF (rated 30 kV) diparalelkan membentuk bank 10 nF pada 30 kV yang menyimpan U = ½(10×10⁻⁹)(30.000)² = 4,50 J — lima kali lipat energi satu kapasitor tanpa menaikkan tegangan kerja. Latihan: jika satu modul memiliki tegangan kerja hanya 20 kV, berapa batas tegangan maksimum aman bank paralel tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar desain konstruksi bank kapasitor daya industri berdielektrik (ranah Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip energi pulsa pada IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf) dan aplikasi Bab 12 & 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memparalelkan kapasitor berbeda rating tegangan dan mengoperasikannya pada rating kapasitor tertinggi.</p>
  </details>
  <details>
  <summary><h3>E. Efek Kapasitansi Parasitik Paralel dalam Pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana kapasitansi liar kabel dan alat ukur yang terhubung paralel menggeser hasil pembacaan kapasitansi sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Model C_terukur = C_objek + C_kabel + C_alat; signifikansi dampak ketika C_objek orde pikofarad (sensor kapasitif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi objek uji C_x [F]; kapasitansi kabel koaksial/parasitik C_stray [F]; galat relatif δC/C_x = C_stray/C_x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ukur kapasitansi kosong (open-circuit/probe terpasang tanpa objek) untuk mencatat C_stray; (2) Kurangkan secara langsung dari nilai terukur untuk kalibrasi nol; (3) Gunakan perisai (guard ring atau kabel pendek) saat mengukur kapasitor orde pF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur kapasitor pelat sejajar 13,35 pF (bola konsentris Bab 4A) menggunakan kabel koaksial 1 m berkapasitansi 80,26 pF (Bab 3A) menghasilkan pembacaan mentah 93,61 pF (galat lebih dari 600% tanpa kompensasi). Latihan: berapa panjang maksimum kabel koaksial (C/L = 40,13 pF/m) agar kapasitansi liarnya kurang dari 10% nilai C_x = 13,35 pF?</p>
  <h4>Batas Cakupan</h4>
  <p>Model parasitik frekuensi tinggi (induktansi dan kebocoran dielektrik kabel) berada di luar cakupan elektrostatika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada prinsip pengukuran Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.5 dan geometri kabel koaksial Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kapasitansi kabel probe ketika menguji sensor atau kapasitor udara berorde pikofarad.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Reduksi Jaringan Kapasitor Seri dan Pembagian Tegangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hukum kombinasi seri, mekanisme pembagian tegangan berbanding terbalik dengan kapasitansi, dan implikasinya terhadap tegangan tembus serta batas aman.</p>
  <details>
  <summary><h3>A. Syarat Koneksi Seri dan Derivasi 1/C_eq = Σ 1/Cᵢ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus kapasitansi ekuivalen seri dari kekekalan muatan pada pulau konduktor terisolasi di antara pelat.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi netralitas pulau konduktor dalam memaksa |Q₁| = |Q₂| = ... = Q; penjumlahan beda potensial V_tot = Σ Vᵢ = Q Σ (1/Cᵢ) → 1/C_s = Σ 1/Cᵢ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi ekuivalen seri C_s [F]; muatan bersama Q [C]; beda potensial cabang Vᵢ = Q/Cᵢ [V]; jumlah cabang N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan setiap simpul tengah hanya menghubungkan dua kapasitor tanpa cabang lain (tidak ada arus bocor maupun sambungan luar); (2) Tulis V_tot = V₁ + V₂ + ... + V_N; (3) Bagi dengan Q untuk memperoleh 1/C_s = 1/C₁ + ... + 1/C_N. Nilai C_s selalu lebih kecil daripada kapasitor terkecil dalam rantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kapasitor C₁ = 6 µF dan C₂ = 12 µF dihubungkan seri menghasilkan 1/C_s = 1/6 + 1/12 = 3/12 → C_s = 4,0 µF (lebih kecil dari 6 µF). Untuk kasus dua kapasitor berlaku rumus cepat C_s = C₁C₂/(C₁+C₂). Latihan: buktikan bahwa N kapasitor identik C₀ yang dipasang seri menghasilkan C_s = C₀/N.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika kapasitor awalnya tidak netral (memiliki muatan sisa), kesamaan |Q₁| = |Q₂| tidak lagi berlaku otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Diturunkan berdasarkan prinsip simpul terisolasi Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai kapasitor seri seperti resistor seri atau memakai rumus C₁C₂/(C₁+C₂) untuk tiga kapasitor sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Geometris: Penambahan Jarak Antarpelat Efektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan aturan seri dengan penambahan jarak total antarpelat pada kapasitor pelat sejajar.</p>
  <h4>Poin bahasan</h4>
  <p>Menyambung seri dua pelat sejajar berluas A sama dengan jarak d₁ dan d₂ ekuivalen dengan satu kapasitor berjarak d_tot = d₁ + d₂; peran pelat tengah yang netral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak masing-masing celah d₁, d₂ [m]; jarak total efektif d_tot = d₁ + d₂ [m]; luas penampang seragam A [m²].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan pelat logam tipis tak bermuatan (tebal t) sejajar di antara pelat utama: ia membagi jarak d menjadi d₁ + d₂ = d − t, sehingga C_s = ε₀A/(d − t) meningkat jika tebal t signifikan. Ini adalah prinsip kerja perisai elektrostatik tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kapasitor pelat sejajar identik (A = 0,05 m², d = 2 mm, C = 221,35 pF) disusun seri menghasilkan C_s = 110,68 pF, tepat sama dengan satu kapasitor berluas 0,05 m² dan jarak d = 4 mm. Latihan: hitung perubahan kapasitansi jika pelat logam setebal 0,5 mm disisipkan sejajar tepat di tengah celah d = 2 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku tepat untuk pelat sejajar ideal tanpa kebocoran tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai penurunan geometri Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 6 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka menyisipkan pelat logam tipis netral di antara pelat kapasitor menurunkan kapasitansi.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Tegangan dan Distribusi Energi dalam Rangkaian Seri</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tegangan dan energi di setiap kapasitor seri dan mengidentifikasi komponen yang memikul tegangan serta energi terbesar.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus pembagi tegangan kapasitif Vᵢ = V_tot (C_s/Cᵢ); untuk dua kapasitor V₁ = V_tot · C₂/(C₁+C₂); energi Uᵢ = Q²/(2Cᵢ) berbanding terbalik dengan Cᵢ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan cabang Vᵢ [V]; muatan bersama Q = C_s V_tot [C]; energi cabang Uᵢ [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung C_s terlebih dahulu; (2) Hitung Q = C_s V_tot; (3) Cari tegangan masing-masing Vᵢ = Q/Cᵢ dan energi Uᵢ = Q²/(2Cᵢ). Verifikasi Σ Vᵢ = V_tot dan Σ Uᵢ = ½C_s V_tot². Perhatikan: kapasitor TERKECIL selalu menerima tegangan dan energi TERBESAR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk C₁ = 6 µF dan C₂ = 12 µF seri pada V_tot = 60 V, diperoleh C_s = 4,0 µF dan Q = 240 µC. Maka V₁ = 40 V (2/3 total), V₂ = 20 V (1/3 total); energi U₁ = 4,80 mJ dan U₂ = 2,40 mJ (total U = 7,20 mJ = ½ × 4 µF × 60²). Latihan: jika C₁ = 1 µF dan C₂ = 100 µF seri pada 101 V, berapa tegangan yang dipikul C₁?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rangkaian kapasitor ideal tanpa arus bocor DC.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4; mengantar ke risiko tembus udara tidak merata pada Subbab 10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitor yang berkapasitansi lebih besar menerima porsi tegangan lebih besar pada sambungan seri.</p>
  </details>
  <details>
  <summary><h3>D. Susunan Seri untuk Tegangan Tinggi dan Risiko Tembus Tidak Merata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan menaikkan rating tegangan dengan susunan seri sekaligus risiko konsentrasi tegangan pada komponen terlemah.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitor seri identik ideal membagi tegangan V_tot/N merata; dalam praktik, toleransi kapasitansi dan perbedaan arus bocor menyebabkan satu kapasitor melebihi tegangan tembus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tahap seri N; rating tegangan per kapasitor V_rated [V]; toleransi kapasitas δC/C; tegangan puncak nyata V_max,i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperkirakan tegangan terburuk pada susunan dua kapasitor seri bernilai nominal C namun toleransi ±p%, anggap satu kapasitor bernilai C(1−p) dan sisanya C(1+p); kapasitor terkecil tersebut memikul fraksi tegangan paling berbahaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kapasitor udara nominal 100 pF dengan toleransi ±10% (90 pF dan 110 pF) dihubungkan seri pada 20 kV. Kapasitor 90 pF memikul V = 20 × 110/(90+110) = 11,0 kV (10% di atas nilai nominal 10 kV). Latihan: berapa batas tegangan total aman jika masing-masing kapasitor maksimum tahan 10 kV?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis resistor penyeimbang (bleeder/balancing resistor) untuk kebocoran DC dibahas secara praktis hanya sebagai catatan keamanan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada prinsip pengujian tegangan tinggi IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf) dan batas medan udara Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan N kapasitor seri selalu aman dioperasikan hingga tepat N × V_rated tanpa memperhitungkan toleransi.</p>
  </details>
  <details>
  <summary><h3>E. Analogi dan Kontras Formal terhadap Rangkaian Resistor dan Pegas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rumus reduksi seri–paralel kapasitor dengan resistor dan pegas mekanik untuk memperkuat pemahaman struktur fisika.</p>
  <h4>Poin bahasan</h4>
  <p>Kontras hukum Ohm (V = IR), kapasitas (Q = CV), dan hukum Hooke (F = kx); paralel kapasitor ↔ seri resistor ↔ paralel pegas (k_p = Σ kᵢ); seri kapasitor ↔ paralel resistor ↔ seri pegas (1/k_s = Σ 1/kᵢ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi R [Ω]; konduktansi G = 1/R [S]; konstanta pegas k [N·m⁻¹]; kapasitansi C [F].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta analogi: gunakan pasangan besaran usaha/potensial (V ↔ F) dan perpindahan/kuantitas (Q ↔ x); maka rasio C = Q/V beranalogi langsung dengan kelenturan (compliance) 1/k = x/F, sementara kekakuan k beranalogi dengan elastansi 1/C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengombinasikan dua pegas identik secara seri memperlemah kekakuan menjadi k/2 (memperbesar kelenturan jadi 2/k), persis seperti dua kapasitor paralel yang melipatgandakan kapasitas menjadi 2C. Latihan: susun tabel pemetaan 3 baris antara C, G, dan 1/k untuk susunan seri dan paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi terbatas pada perilaku aljabar linear statik; tidak mencakup disipasi energi pada resistor.</p>
  <h4>Keterkaitan</h4>
  <p>Pendekatan lintas-sistem klasik ala Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 6; memperkokoh penguasaan Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kapasitansi C dengan kekakuan pegas k alih-alih kelenturan 1/k saat membangun analogi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Jaringan Kapasitor Campuran, Jembatan, dan Redistribusi Muatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan reduksi seri–paralel bertahap untuk rangkaian campuran, membahas jembatan kapasitor seimbang maupun tak seimbang, serta menganalisis kehilangan energi pada redistribusi muatan.</p>
  <details>
  <summary><h3>A. Algoritma Reduksi Bertahap untuk Rangkaian Seri–Paralel Campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan algoritma reduksi iteratif untuk menghitung C_eq, tegangan simpul, muatan, dan energi pada jaringan kapasitor bercabang.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi pasangan murni seri atau paralel terdalam; ganti dengan kapasitor ekuivalen; ulangi hingga tinggal satu C_eq; lakukan substitusi balik (back-substitution) dari sumber ke setiap cabang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi ekuivalen langkah ke-k C_eq^(k) [F]; tegangan simpul V_simpul [V]; muatan cabang Qᵢ [C].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gambar ulang rangkaian dengan melabeli setiap simpul unik; (2) Reduksi berurutan sambil mencatat struktur seri/paralel tiap langkah; (3) Hitung Q_tot = C_eq V_tot; (4) Balikkan langkah reduksi: pada simpul paralel sebarkan tegangan V, pada rantai seri sebarkan muatan Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C₁ = 6 µF seri dengan paralel (C₂ = 4 µF ∥ C₃ = 8 µF). Langkah 1: C₂₃ = 12 µF. Langkah 2: C_eq = 6×12/(6+12) = 4,0 µF. Pada V = 60 V, Q_tot = 240 µC → V₁ = 40 V, V₂₃ = 20 V → Q₂ = 80 µC dan Q₃ = 160 µC. Latihan: verifikasi Σ Uᵢ = U_tot = ½(4 µF)(60)² = 7,20 mJ.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya langsung terpecahkan untuk jaringan planar seri–paralel; topologi jembatan butuh hukum simpul atau transformasi Δ–Y (Subbab 11B–C).</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai prosedur baku Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4; mengintegrasikan Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat mereduksi komponen yang tampak bersebelahan tanpa melabeli simpul untuk memastikan murni seri atau paralel.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan Kapasitor (Jembatan Wheatstone) Seimbang dan Tak Seimbang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kondisi keseimbangan jembatan empat kapasitor dan menyelesaikannya melalui hukum kekekalan muatan simpul pada kondisi tak seimbang.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat seimbang C₁/C₂ = C₃/C₄ (tidak ada beda potensial pada jembatan tengah C₅); metode potensial simpul V_A dan V_B saat jembatan tak seimbang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi empat lengan jembatan C₁, C₂, C₃, C₄ [F]; kapasitor diagonal tengah C₅ [F]; potensial simpul antara V_A, V_B [V].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uji C₁C₄ == C₂C₃; jika benar, C₅ dapat dilepas atau dihubung singkat tanpa mengubah C_eq; (2) Jika tidak seimbang, tulis kekekalan muatan pada simpul dalam A dan B: Σ Q_keluar = 0 (dengan asumsi muatan awal simpul terisolasi nol); (3) Selesaikan sistem dua persamaan linear untuk V_A dan V_B, lalu hitung Q_tot dan C_eq = Q_tot/V_tot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jembatan dengan lengan atas C₁ = 4 µF, C₂ = 8 µF, lengan bawah C₃ = 6 µF, C₄ = 12 µF memenuhi 4×12 = 8×6 = 48 (seimbang). Nilai C₅ (berapa pun, misalnya 100 µF) tidak berpengaruh, dan C_eq = (4×8/12) + (6×12/18) = 2,67 + 4,00 = 6,67 µF. Latihan: bila C₄ diubah menjadi 10 µF, tuliskan dua persamaan muatan simpul A dan B untuk menentukan V_A − V_B.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada jembatan kapasitor ideal dalam keadaan tunak elektrostatik; tidak mencakup jembatan AC impedansi kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I Ch. 7 dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4; dasar jembatan pengukur sensor Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus cabang diagonal tengah C₅ pada jembatan yang belum dicek keseimbangannya.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Delta–Bintang (Δ–Y) untuk Jaringan Non-Reduksibel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan rumus transformasi jaringan tiga-simpul Δ–Y dan Y–Δ pada rangkaian kapasitor.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan simpul 1–2–3 untuk kapasitansi delta (C_a, C_b, C_c) dan bintang (C₁, C₂, C₃); perhatikan kebalikan bentuk aljabar terhadap resistor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi cabang delta C_12, C_23, C_31 [F]; kapasitansi cabang bintang C₁, C₂, C₃ [F].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk mengubah Δ menjadi Y (di mana C₁ terhubung ke simpul 1, dst.): C₁ = (C_12 C_31 + C_12 C_23 + C_23 C_31) / C_23; (2) Untuk mengubah Y menjadi Δ: C_12 = C₁C₂ / (C₁ + C₂ + C₃). Gunakan rumus Δ–Y untuk langsung memecahkan jembatan Wheatstone tak seimbang menjadi rangkaian seri–paralel biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada segitiga Δ simetris dengan ketiga kapasitor identik C_Δ = 6 µF, transformasi ke bintang Y menghasilkan C_Y = 3 × 6 = 18 µF per cabang. Pengecekan: jarak antara dua simpul luar pada Δ adalah 6 + (6×6/12) = 9 µF; pada Y adalah seri 18 dan 18 = 9 µF (cocok!). Latihan: buktikan bahwa tiga kapasitor simetris Y bernilai 9 µF ekuivalen dengan segitiga Δ bernilai 3 µF.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengubah sifat eksternal antar tiga simpul luar; tegangan simpul pusat Y baru tidak sama dengan simpul dalam rangkaian asli.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi prinsip jaringan linear Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4; memperluas kemampuan reduksi Subbab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus transformasi resistor Δ–Y secara langsung pada kapasitor tanpa membalik pembilang/penyebut (karena C berperilaku seperti konduktansi G = 1/R).</p>
  </details>
  <details>
  <summary><h3>D. Redistribusi Muatan Saat Dua Kapasitor Dihubungkan Bersama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tegangan akhir, muatan akhir, dan hilangnya energi elektrostatik ketika dua kapasitor berbeda potensial disambungkan paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Kekekalan muatan Q_tot = C₁V₁ + C₂V₂; tegangan bersama akhir V_f = Q_tot/(C₁+C₂); kehilangan energi ΔU = U_i − U_f = ½[C₁C₂/(C₁+C₂)](V₁ − V₂)² ≥ 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi awal C₁, C₂ [F]; tegangan awal V₁, V₂ [V]; tegangan akhir bersama V_f [V]; energi hilang ΔU [J].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung muatan total dengan memperhatikan polaritas pelat yang disambungkan (+ ke + atau + ke −); (2) Hitung V_f = Q_tot/(C₁+C₂); (3) Hitung U_i = ½C₁V₁² + ½C₂V₂² dan U_f = ½(C₁+C₂)V_f²; (4) Verifikasi selisihnya persis sama dengan ½C_s(V₁ − V₂)². Energi yang hilang keluar sebagai panas Joule dan/atau radiasi elektromagnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor C₁ = 8 µF diisi pada V₁ = 100 V dihubungkan ke kapasitor kosong C₂ = 12 µF (V₂ = 0 V). Muatan awal Q_tot = 800 µC → tegangan akhir V_f = 800/20 = 40,0 V. Energi awal U_i = ½(8 µF)(100)² = 40,00 mJ; energi akhir U_f = ½(20 µF)(40)² = 16,00 mJ. Energi hilang ΔU = 24,00 mJ (60% hilang!). Latihan: bagaimana hasilnya jika C₂ awalnya bermuatan −50 V (polaritas terbalik)?</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme terperinci radiasi gelombang elektromagnetik dan osilasi LC saat resistansi nol tidak dibahas (ranah elektrodinamika lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik paradoks energi kapasitor dalam Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.5 dan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 8; mengaitkan Bab 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum kekekalan energi elektrostatik murni (U_i = U_f) ketika dua kapasitor dihubungkan bersama tanpa sumber luar.</p>
  </details>
  <details>
  <summary><h3>E. Metode Potensial Simpul untuk Jaringan Kapasitor Umum dan Muatan Terjebak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan analisis simpul umum untuk jaringan kapasitor dengan banyak simpul terisolasi atau kapasitor yang memiliki muatan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kekekalan muatan pada setiap pulau konduktor terisolasi Σ C_ij (V_i − V_j) = Q_bebas,i; penyusunan matriks kapasitansi C_mat dalam bentuk matriks simetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor potensial simpul V [V]; vektor muatan terperangkap Q_bebas [C]; matriks kapasitansi sistem M [F].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tetapkan satu simpul acuan (ground, V = 0) dan simpul terikat sumber tegangan tetap; (2) Untuk tiap simpul mengambang (floating), susun persamaan total muatan pelat yang terhubung sama dengan muatan bebas awal Q_bebas; (3) Selesaikan sistem persamaan linear matriks secara numerik atau aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem tiga konduktor dengan pelat 1 di V₁ = 10 V, pelat 3 ditanahkan (V₃ = 0), dan pelat 2 mengambang dengan muatan sisa Q_2 = +50 nC, terhubung via C_12 = 10 nF dan C_23 = 10 nF. Persamaan simpul 2: 10(V₂−10) + 10(V₂−0) = 50 → 20V₂ = 150 → V₂ = 7,5 V (bukan 5 V karena muatan terjebak). Latihan: berapa nilai Q_2 agar V₂ tepat sama dengan 10 V?</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi komputasi FEM/BEM skala besar di luar lingkup bab jaringan diskret ini.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan konsep koefisien kapasitansi Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I dan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.11; menutup pembahasan jaringan murni.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menetapkan total muatan nol di simpul mengambang padahal terdapat muatan sisa awal Q_bebas ≠ 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Penyimpanan Energi Elektrostatik dan Batas Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup bagian fondasi energi dengan mengulas bagaimana kapasitor berfungsi sebagai penyimpan energi berdaya tinggi, menghitung batas energi teoretis di udara/vakum, dan menetapkan batas cakupan terhadap kapasitor dielektrik.</p>
  <details>
  <summary><h3>A. Parameter Utama Penyimpanan Energi: Energi Spesifik dan Rapat Energi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kapasitas penyimpanan energi kapasitor terhadap besaran rapat energi volumetrik (J/m³) dan rapat energi gravimetrik (J/kg).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus u_V = ½ε₀E² [J·m⁻³] dan u_m = u_V/ρ_massa [J·kg⁻¹]; keunggulan kapasitor pada rapat daya (W/kg) karena pelepasan murni berbasis medan tanpa reaksi kimia lambat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat energi volumetrik u_V [J·m⁻³]; rapat energi gravimetrik u_m [J·kg⁻¹]; rapat daya P_m [W·kg⁻¹]; konstanta waktu pelepasan τ_d [s].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung energi tersimpan maksimum U_max = ½CV_max²; (2) Bagi dengan volume total untuk u_V atau massa total untuk u_m; (3) Bandingkan dengan kurva Ragone kualitatif: kapasitor berada di sudut daya sangat tinggi namun energi rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ruang udara pada ambang tembus listrik E_brk = 3,0 MV/m, rapat energi volumetrik hanya u_brk = 39,84 J/m³ (Bab 7E). Jika massa udara ρ = 1,225 kg/m³, rapat energi udara sendiri 32,5 J/kg — namun massa pelat logam konduktor dan rangka isolator membuat u_m perangkat aktual jauh lebih kecil. Latihan: hitung volume vakum minimum pada E = 3 MV/m untuk menyimpan 100 J energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup superkapasitor elektrokimia (EDLC) maupun dielektrik padat (milik Buku 10–11).</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada data fisik NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) dan konsep medan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5; menjadi jembatan ke aplikasi Bab 13–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keunggulan daya cepat kapasitor dengan kapasitas energi total seperti baterai elektrokimia.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Kapasitor Vakum untuk Aplikasi Tegangan Tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan ruang hampa tinggi sebagai medium isolator pada kapasitor tegangan tinggi dan frekuensi radio.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur pelat silinder konsentris berderet (nested cylinders) di dalam tabung keramik/kaca vakum; tidak adanya ionisasi gas sehingga tahan medan lebih tinggi dari udara 1 atm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan vakum operasional P_vak (<10⁻⁴ Pa); kapasitansi C [pF]; kuat medan batas permukaan vakum E_vac [MV·m⁻¹] (dipengaruhi emisi medan elektron).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperbesar luas efektif dalam ruang silinder kecil, kapasitor vakum menggunakan susunan banyak silinder konsentris yang saling bertautan secara paralel (mirip Bab 3 dan Bab 9B). Beda potensial maksimum tidak lagi dibatasi hukum Paschen udara, melainkan oleh emisi medan elektron (field emission) dari ketidakrataan mikro permukaan logam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor vakum industri 500 pF, 30 kV menyimpan energi U = ½(500×10⁻¹²)(30.000)² = 0,225 J. Jika dioperasikan pada jarak celah d = 3 mm (rata-rata E = 10 MV/m, lebih dari 3× batas tembus udara 1 atm!), kapasitor tetap tidak mengalami loncatan api karena ketiadaan molekul gas penumbuk. Latihan: bandingkan rapat energi pada E = 10 MV/m terhadap u_brk udara (39,84 J/m³).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail fisika kuantum emisi Fowler–Nordheim hanya disinggung sebagai batas mekanisme, bukan diturunkan.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf) dan prinsip silinder konsentris Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1; mengkontraskan batas vakum terhadap udara Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang hampa sempurna memiliki tegangan tembus tak hingga padahal permukaan logam tetap mengalami emisi medan elektron.</p>
  </details>
  <details>
  <summary><h3>C. Pelepasan Energi Cepat (Pulse Discharge) dan Energi Puncak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus awal, konstanta waktu, dan daya sesaat puncak saat kapasitor melepaskan energi melalui beban resistif.</p>
  <h4>Poin bahasan</h4>
  <p>Peluruhan tegangan V(t) = V₀ e^(−t/RC), arus puncak I₀ = V₀/R, daya sesaat puncak P₀ = V₀²/R, dan energi total yang diserahkan ∫ P(t) dt = ½CV₀².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan awal V₀ [V]; resistansi beban R [Ω]; konstanta waktu τ = RC [s]; daya puncak P₀ [W].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan energi awal U₀ = ½CV₀²; (2) Hitung konstanta waktu τ = RC; (3) Pastikan waktu pelepasan 5τ (ketika 99,3% tegangan telah meluruh dan 99,99% energi telah dilepas); (4) Hitung P₀ = V₀²/R dan bandingkan terhadap daya rata-rata selama τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor 2 nF bermuatan 30 kV (U = 0,90 J) dilepas melalui beban R = 50 Ω. Konstanta waktu τ = 50 × 2×10⁻⁹ = 100 ns; arus puncak awal I₀ = 600 A; daya puncak sesaat P₀ = 30.000 × 600 = 18 MW! Meskipun energinya kurang dari 1 Joule, daya sesaatnya sangat besar karena dilepas dalam orde ratusan nanodetik. Latihan: hitung fraksi energi awal yang tersisa pada saat t = τ.</p>
  <h4>Batas Cakupan</h4>
  <p>Model murni RC; efek osilasi induktansi parasitik (RLC) dibahas di luar lingkup elektrostatika.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis pelepasan energi celah percik Bab 16 menggunakan prinsip Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi 1 Joule tidak mampu menghasilkan daya puncak megawatt dalam waktu singkat.</p>
  </details>
  <details>
  <summary><h3>D. Kebocoran Muatan dan Waktu Tahan Energi (Self-Discharge)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme peluruhan muatan akibat resistansi isolasi terbatas pada penopang mekanik dan udara lembap.</p>
  <h4>Poin bahasan</h4>
  <p>Model kapasitor nyata dengan resistor bocor paralel R_leak; waktu peluruhan tegangan t_half = R_leak C ln(2); pengaruh kelembapan dan kotoran permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi bocor R_leak [Ω]; waktu paruh tegangan t_half [s]; arus bocor I_leak = V/R_leak [A].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ukur atau estimasi resistansi permukaan isolator penopang R_leak; (2) Hitung konstanta waktu penyimpanan τ_s = R_leak C; (3) Evaluasi waktu hingga tegangan turun 50% (t_half ≈ 0,693 R_leak C). Perhatikan: energi turun lebih cepat (50% energi hilang saat t = 0,347 R_leak C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor udara 221,35 pF (Bab 2A) memiliki penopang isolator dengan R_leak = 10¹² Ω (1 TΩ). Maka τ_s = 221,35 s (~3,7 menit), sehingga tegangan turun separuh dalam 2,56 menit dan energi turun separuh hanya dalam 1,28 menit. Latihan: berapa nilai R_leak minimum agar tegangan turun kurang dari 1% dalam 1 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mekanisme absorpsi dielektrik (dielectric soakage) pada bahan polimer.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 4 dan praktik pengukuran tegangan tinggi IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tegangan dan energi meluruh dengan waktu paruh yang sama (lupa U ∝ V²).</p>
  </details>
  <details>
  <summary><h3>E. Peta Batas Cakupan: Kapasitor Vakum/Udara vs Dielektrik dan Buku Tetangga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan perbedaan tegas antara penyimpanan energi medan di ruang hampa/udara pada buku ini dengan teknologi kapasitor dielektrik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan besaran fisika (E vs D, ε₀ vs ε = ε₀ε_r, P = 0 vs P ≠ 0); rujukan batas eksplisit ke Buku 10–11 (dielektrik, energi polarisasi) dan Buku 18–19 (hukum Coulomb & Gauss elementer).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permitiviitas vakum ε₀ [F·m⁻¹]; permitivitas relatif ε_r; vektor polarisasi P [C·m⁻²] (tidak digunakan aktif di buku ini).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan model: jika medium antarpelat berupa vakum atau udara kering standar tanpa lapisan polimer/keramik/oksida, gunakan penuh persamaan Buku 21. Bila melibatkan dielektrik padat/cair, polarisasi bahan, atau rugi histeresis, beralih ke Buku 10 dan Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan lembar kaca atau mika berpermitivitas relatif ε_r = 6 di antara pelat meningkatkan kapasitansi 6× tetapi memperkenalkan muatan terikat permukaan σ_b dan perubahan energi polarisasi yang menjadi cakupan Buku 11. Latihan: daftarkan tiga besaran baru yang muncul ketika dielektrik menggantikan vakum.</p>
  <h4>Batas Cakupan</h4>
  <p>Penegasan batas cakupan resmi terhadap seluruh berkas tetangga dalam cabang Elektromagnetisme.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas disiplin sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2 vs Bab 4; merangkum separuh pertama buku menuju aplikasi Bab 13–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus rapat energi vakum ½ε₀E² dengan kapasitor komersial dielektrik tinggi tanpa memperhitungkan ε_r dan polarisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sensor Kapasitif: Pergeseran, Jarak, dan Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan hubungan kapasitansi terhadap geometri (d dan A) pada prinsip transduser kapasitif udara/vakum untuk mengukur pergeseran linier, rotasi sudut, dan tekanan mekanik.</p>
  <details>
  <summary><h3>A. Sensor Pergeseran Jarak Pelat (Variasi Celah d)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis hubungan non-linear kapasitansi terhadap jarak celah d dan menentukan sensitivitas serta rentang linierisasi gerak kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi C(d) = ε₀A/d; sensitivitas terhadap celah dC/dd = −ε₀A/d²; aproksimasi linier ΔC/C₀ ≈ −Δd/d₀ untuk |Δd| ≪ d₀.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah nominal d₀ [m]; simpangan Δd [m]; kapasitansi nominal C₀ = ε₀A/d₀ [F]; sensitivitas jarak S_d = −C₀/d₀ [F·m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung C₀ = ε₀A/d₀; (2) Untuk simpangan kecil (|Δd/d₀| < 0,05), gunakan ΔC ≈ −C₀(Δd/d₀); (3) Untuk simpangan besar, gunakan rumus eksak ΔC = C₀[(1/(1+Δd/d₀)) − 1] dan hitung galat non-linearitasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor pergeseran udara A = 4 cm² = 4×10⁻⁴ m², d₀ = 0,5 mm memiliki C_s0 = 7,083 pF. Ketika jarak melebar 10% menjadi 0,55 mm, kapasitansi turun eksak menjadi C_s1 = 6,439 pF (ΔC = −0,644 pF), sedangkan aproksimasi linier memprediksi −0,708 pF (galat ~10%). Latihan: hitung galat non-linearitas jika simpangan hanya 1% (Δd = 5 µm).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek tepi (fringing) dan kemiringan pelat; rangkaian pengondisi sinyal elektronik AC hanya dibahas konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung hubungan geometri Bab 2A dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4; mengantar ke teknik diferensial Subbab 13C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi linier ΔC/C₀ ≈ −Δd/d₀ untuk perubahan jarak celah besar (>10%).</p>
  </details>
  <details>
  <summary><h3>B. Sensor Pergeseran Geser (Variasi Luas Tumpang Tindih A)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan karakteristik linier sensor kapasitif berbasis variasi luas pelat yang saling bertumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Pelat persegi panjang lebar w dengan panjang tumpang tindih x menghasilkan C(x) = ε₀wx/d; sensitivitas konstan dC/dx = ε₀w/d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar pelat aktif w [m]; panjang tumpang tindih x [m]; celah tetap d [m]; sensitivitas geser S_x = ε₀w/d [F·m⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan celah d dijaga konstan secara mekanis; (2) Tulis C(x) = (ε₀w/d)x; (3) Manfaatkan sifat linier bawaan (S_x independen terhadap posisi x) untuk rentang ukur besar dibanding metode variasi celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat udara w = 2 cm, d = 0,5 mm memiliki sensitivitas linier konstan S_x = (8,8542×10⁻¹² × 0,02)/0,0005 = 0,354 pF/mm. Pergeseran x sebesar 10 mm tepat menambah C sebesar 3,54 pF. Latihan: bagaimana perubahan sensitivitas jika celah d diperkecil menjadi 0,25 mm?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengasumsikan pergeseran lateral tanpa kemiringan sudut pelat maupun variasi ketebalan celah udara.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai analisis geometri pelat sejajar Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1 dan Bab 2B buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka pelat tumpang tindih tetap rentan terhadap non-linearitas hiperbolik seperti sensor celah d.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Push-Pull (Diferensial) untuk Linearisasi dan Penolakan Gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bagaimana konfigurasi tiga pelat diferensial melinierkan keluaran dan menghilangkan sensitivitas terhadap derau mode bersama.</p>
  <h4>Poin bahasan</h4>
  <p>Pelat tengah bergerak di antara dua pelat tetap membentuk C₁ = ε₀A/(d₀ − x) dan C₂ = ε₀A/(d₀ + x); rasio diferensial (C₁ − C₂)/(C₁ + C₂) = x/d₀.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi atas C₁(x) [F]; kapasitansi bawah C₂(x) [F]; simpangan relatif u = x/d₀ [tak berdimensi].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung C₁ − C₂ = 2ε₀Ax/(d₀² − x²); (2) Hitung C₁ + C₂ = 2ε₀Ad₀/(d₀² − x²); (3) Bagi keduanya sehingga faktor penyebut (d₀² − x²) dan ε₀ saling meniadakan tepat menjadi (C₁ − C₂)/(C₁ + C₂) = x/d₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada simpangan x = 0,05 mm dengan d₀ = 0,5 mm (rasio 0,10), C₁ = 7,870 pF dan C₂ = 6,439 pF. Rasio diferensial (C₁−C₂)/(C₁+C₂) = 1,431/14,309 = 0,1000 tepat tanpa galat non-linearitas maupun ketergantungan terhadap fluktuasi kecil ε₀ akibat suhu/kelembapan! Latihan: verifikasi identitas aljabar tersebut pada x = 0,2 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan kedua celah awal simetris tepat (d₁₀ = d₂₀ = d₀) dan kedua pelat luar identik.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi konsep jembatan simetris Bab 11B dan prinsip simetri Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membaca selisih C₁ − C₂ tanpa membaginya dengan C₁ + C₂ sehingga manfaat linearisasi eksak hilang.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Tekanan Kapasitif Berbasis Diafragma Melengkung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan beda tekanan mekanik pada diafragma konduktor tipis dengan perubahan kapasitansi terhadap elektroda referensi.</p>
  <h4>Poin bahasan</h4>
  <p>Defleksi pusat diafragma w₀ ∝ ΔP·R⁴/(Eh³); integrasi kapasitansi lokal dC = ε₀ dA/(d₀ − w(r)) untuk menghitung kurva ΔC(ΔP).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda tekanan ΔP [Pa]; jari-jari diafragma R [m]; tebal diafragma h [m]; modulus Young E [Pa]; defleksi lokal w(r) [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan profil lendutan diafragma kecil (mendekati parabolik w(r) = w₀(1 − r²/R²)²); (2) Integralkan elemen cincin 2πr dr/(d₀ − w(r)) dari 0 hingga R; (3) Untuk defleksi sangat kecil (w₀ ≪ d₀), dekati ΔC/C₀ ≈ w_avg/d₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor tekanan vakum berdiafragma silika metalisasi R = 2 mm, d₀ = 5 µm memiliki C₀ = 22,25 pF. Jika beda tekanan menyebabkan defleksi rata-rata w_avg = 0,25 µm (5% celah), kapasitansi meningkat sekitar ΔC ≈ 1,11 pF. Latihan: mengapa sensor diafragma vakum sangat peka terhadap tekanan rendah dibanding sensor mekanik biasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Teori elastisitas pelat tipis Kirchhoff–Love tidak diturunkan lengkap di sini; fokus pada pemetaan geometri ke kapasitansi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode integrasi celah tak seragam Bab 2E dengan kerangka medan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas diafragma melengkung memakai defleksi puncak w₀ secara merata di seluruh luas pelat.</p>
  </details>
  <details>
  <summary><h3>E. Sensor Sudut dan Kapasitor Putar (Variabel Geometri Rotasi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan perubahan kapasitansi linier terhadap sudut putar θ pada konfigurasi keping setengah lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Keping rotor setengah lingkaran berjari-jari luar R dan jari-jari poros dalam r₀ tumpang tindih sudut θ menghasilkan C(θ) = ε₀(R² − r₀²)θ/(2d); susunan multi-keping paralel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut tumpang tindih θ [rad]; jari-jari luar R dan dalam r₀ [m]; jumlah celah paralel N; celah d [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung luas sektor aktif A(θ) = ½(R² − r₀²)θ; (2) Kalikan ε₀/d dan jumlah celah udara N (= jumlah total pelat − 1); (3) Nyatakan dalam rentang 0 < θ < π untuk rotor 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor putar udara N = 10 celah dengan R = 2 cm, r₀ = 4 mm, d = 0,8 mm pada posisi tumpang tindih penuh (θ = π rad) memiliki A(π) = 6,03×10⁻⁴ m², sehingga C_max = 10 × 8,8542×10⁻¹² × 6,03×10⁻⁴ / 0,0008 ≈ 66,8 pF. Latihan: berapa sudut putar agar kapasitansi mencapai tepat setengah nilai maksimum?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kapasitor putar keramik atau film plastik; fokus murni pada keping udara klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk konstruksi klasik Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I dan aturan paralel Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan derajat langsung pada rumus A(θ) = ½(R² − r₀²)θ tanpa mengonversinya ke radian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sensor Kapasitif Akselerasi, Sentuh, dan Kedekatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi elektrostatik lanjutan pada akselerometer sisir (comb-drive), sensor sentuh kapasitif (self vs mutual capacitance), dan sensor kedekatan benda konduktor.</p>
  <details>
  <summary><h3>A. Akselerometer Kapasitif MEMS (Struktur Comb-Drive)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja massa uji terpegas yang menggerakkan puluhan pasang elektroda sisir diferensial di ruang vakum/gas tipis.</p>
  <h4>Poin bahasan</h4>
  <p>Percepatan a memicu gaya inersia F = ma sehingga simpangan x = ma/k = a/ω₀²; perubahan kapasitansi diferensial ΔC ∝ a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa uji m [kg]; kekakuan suspensi k [N·m⁻¹]; frekuensi resonansi mekanik f₀ = (1/2π)√(k/m) [Hz]; percepatan a [m·s⁻²].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung simpangan statik x = ma/k pada percepatan 1 g (9,81 m/s²); (2) Kalikan sensitivitas celah diferensial ΔC/x dari N pasangan jari sisir paralel; (3) Evaluasi trade-off antara sensitivitas (k kecil) dan lebar pita frekuensi (f₀ besar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa uji mikro m = 1 µg, k = 1 N/m memiliki f₀ = 159 Hz. Pada percepatan 1 g, simpangan hanya x ≈ 9,81 nm! Dengan 50 pasangan jari sisir berkapasitansi total 2 pF dan d₀ = 2 µm, simpangan 9,81 nm menghasilkan perubahan kapasitansi diferensial sekitar 19,6 fF (orde femetofarad). Latihan: mengapa sinyal sekecil 19,6 fF sangat menuntut pengurangan kapasitansi parasitik kabel (Bab 9E)?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrosesan sinyal CMOS dan pengemasan kedap vakum skala wafer berada di luar lingkup fisika buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi prinsip diferensial Bab 13C dan aktuator MEMS Bab 8E berbasis Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan trade-off fisika antara sensitivitas statik (∝ 1/ω₀²) dan kecepatan respons mekanik (∝ ω₀).</p>
  </details>
  <details>
  <summary><h3>B. Sensor Kedekatan Kapasitif terhadap Benda Konduktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pendekatan benda konduktor ditanahkan atau mengambang mengubah garis medan listrik dan kapasitansi elektroda sensor.</p>
  <h4>Poin bahasan</h4>
  <p>Modifikasi medan tepi (fringing field) antara elektroda aktif dan lingkungan sekitar; perbedaan respon benda ditanahkan (ground) versus benda konduktor terisolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi lingkungan C_0 [F]; tambahan kapasitansi kopling benda C_b [F]; jarak deteksi d_det [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konsep garis medan listrik: saat benda konduktor memasuki medan tepi elektroda, garis medan berakhir pada permukaan benda alih-alih melengkung jauh ke elektroda referensi, mengubah kapasitansi efektif terhadap ground secara terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pelat elektroda datar berdiameter 2 cm yang merasakan kapasitansi dasar 1 pF terhadap rangka logam akan mengalami kenaikan kapasitansi orde 0,1–0,5 pF ketika tangan atau benda logam mendekat hingga jarak beberapa milimeter. Latihan: mengapa penggunaan cincin pelindung aktif (active guard ring) dapat mengarahkan medan tepi ke depan?</p>
  <h4>Batas Cakupan</h4>
  <p>Deteksi benda isolator berpermitivitas tinggi (seperti plastik/air) melibatkan polarisasi dielektrik (ranah Buku 10–11).</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai kaidah konduktor dan perisai medan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5 dan Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sensor kedekatan kapasitif bekerja berdasarkan induksi magnetik seperti sensor induktif.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitansi Diri (Self-Capacitance) pada Layar Sentuh Dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis model listrik kapasitansi diri sebuah elektroda tunggal terhadap ground saat disentuh atau didekati jari manusia.</p>
  <h4>Poin bahasan</h4>
  <p>Model paralel C_total = C_parasitik + C_jari; penurunan tegangan atau perpanjangan waktu pengisian RC pada sirkuit pembacaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi diri elektroda C_p [pF]; kapasitansi tambahan jari C_f [pF]; konstanta waktu τ = R(C_p + C_f) [s].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ukur kapasitansi awal elektroda C_p; (2) Ketika jari mendekat (berperan sebagai konduktor bertanah lemah melalui kapasitas tubuh ~100–200 pF), kapasitansi bertambah sebesar C_f; (3) Hitung rasio kontras sinyal C_f/C_p. Perhatikan: skema baris–kolom self-capacitance mengalami ambiguitas 'ghost touch' pada dua sentuhan simultan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektroda tunggal memiliki C_p = 15 pF; sentuhan menambahkan C_f = 1,5 pF (kenaikan 10%). Bila diuji dengan resistor 100 kΩ, konstanta waktu naik dari 1,50 µs menjadi 1,65 µs. Latihan: gambarkan secara kualitatif mengapa dua sentuhan diagonal pada kisi baris–kolom memunculkan dua titik sentuh palsu.</p>
  <h4>Batas Cakupan</h4>
  <p>Lapisan pelindung kaca luar layar modern dibahas hanya secara prinsip jarak, bukan analisis dielektrik multi-lapis.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi aturan paralel Bab 9A dan konstanta waktu RC Bab 8D serta Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tubuh manusia harus terhubung kabel listrik ke ground agar kapasitansi diri berubah.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi Bersama (Mutual Capacitance) dan Eliminasi Ghost Touch</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep kopling medan antar dua elektroda silang (Tx–Rx) dan bagaimana benda konduktor menurunkan kapasitansi bersama tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi koefisien kapasitansi bersama C_m antara elektroda pengirim (Tx) dan penerima (Rx); efek perisai medan oleh jari yang mengurangi fluks listrik langsung dari Tx ke Rx.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi bersama tanpa sentuh C_m0 [pF]; kapasitansi bersama saat disentuh C_m1 < C_m0 [pF]; perubahan relatif ΔC_m/C_m0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tanda perubahan: pada self-capacitance, kedekatan jari MENAIKKAN kapasitansi (C_total naik); pada mutual-capacitance, jari mencegat garis medan tepi antara Tx dan Rx lalu mengalirkannya ke ground sehingga C_m TURUN. Setiap persilangan kisi dibaca secara independen, menghilangkan ambiguitas multi-sentuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simpul persilangan Tx–Rx memiliki C_m0 = 1,2 pF; saat jari diletakkan di atas simpul, fluks medan tepi terpotong sehingga C_m1 turun menjadi 0,9 pF (ΔC_m = −0,3 pF atau turun 25%). Latihan: bandingkan rasio sinyal-ke-latar 25% ini terhadap 10% pada contoh self-capacitance Subbab 14C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan citra sentuh digital dan modulasi frekuensi tinggi di luar cakupan fisika elektrostatik.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan teori matriks koefisien kapasitansi Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026) Vol. I dan Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua sensor sentuh kapasitif selalu bekerja dengan kenaikan nilai kapasitansi saat disentuh.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi, Derau Termal kT/C, dan Batas Resolusi Fisika Sensor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas derau termal fundamental k_B T/C pada pembacaan tegangan kapasitor dan merumuskan cara mengendalikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema ekipartisi energi termal ½C⟨V_n²⟩ = ½k_B T → tegangan derau RMS V_n = √(k_B T/C); implikasi pada kapasitor sensor berorde fF–pF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta Boltzmann k_B = 1,380649×10⁻²³ J·K⁻¹; suhu mutlak T [K]; tegangan derau RMS V_n [V]; muatan derau RMS Q_n = √(k_B T C) [C].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung k_B T pada suhu ruang T = 300 K (~4,14×10⁻²¹ J); (2) Hitung V_n = √(k_B T/C) dan Q_n = √(k_B T C); (3) Gunakan nilai ini sebagai batas bawah fisik (noise floor) sebelum mempertimbangkan derau penguat elektronik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 300 K, kapasitor sensor C = 1 pF memiliki tegangan derau termal V_n = √(4,14×10⁻²¹ / 10⁻¹²) ≈ 64,4 µV RMS dan muatan derau Q_n ≈ 64,4 aC (~402 elektron). Memperkecil C menjadi 10 fF menaikkan derau tegangan menjadi 644 µV RMS! Latihan: hitung kapasitansi minimum yang dibutuhkan pada 300 K agar V_n < 10 µV.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas batas derau termal klasik Nyquist–Johnson / ekipartisi; derau kuantum shot noise tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) (nilai eksak k_B Revisi SI 2019) dan prinsip energi termal-elektrostatik Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. I Ch. 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitor sensor yang semakin kecil selalu meningkatkan kinerja tanpa menaikkan batas derau tegangan kT/C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengantar Koreksi Faktor Daya (PFC) dari Perspektif Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan koreksi faktor daya (Power Factor Correction) pada beban induktif dari sudut pandang pertukaran energi medan listrik dan magnetik secara konseptual dan kuantitatif dasar.</p>
  <details>
  <summary><h3>A. Pertukaran Energi Medan Magnetik dan Medan Listrik dalam Beban AC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis mengapa beban induktif (motor, transformator) menyerap dan mengembalikan energi tanpa melakukan kerja netto.</p>
  <h4>Poin bahasan</h4>
  <p>Energi magnetik beban L berubah periodik (½LI²); sumber arus bolak-balik harus menyuplai dan menyerap ulang daya reaktif Q yang berosilasi dua kali frekuensi jala-jala.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya aktif P [W]; daya reaktif Q [var]; daya semu S = √(P² + Q²) [VA]; faktor daya PF = cos φ = P/S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan analogi osilasi energi: kapasitor dan induktor memiliki fase arus yang berlawanan 180° satu sama lain (arus kapasitor mendahului tegangan 90°, arus induktor tertinggal 90°). Ketika kapasitor dipasang paralel beban induktif, energi mengalir bolak-balik antara medan listrik kapasitor dan medan magnetik induktor secara lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika beban motor membutuhkan energi medan magnetik, kapasitor melepaskan energi medan listriknya ½CV²; seperempat siklus kemudian motor mengembalikan energi dan mengisi ulang kapasitor. Akibatnya, arus reaktif tidak perlu lagi berjalan jauh dari pembangkit listrik. Latihan: gambarkan kurva energi total u_E + u_B terhadap waktu pada pasangan LC ideal.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis fasor mendalam, harmonisa daya, dan standar IEC 60831-1 kapasitor daya industri bukan cakupan buku ini (milik Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Perspektif fisika energi medan sesuai Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 22 dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira daya reaktif Q terbuang menjadi panas di motor; sebenarnya ia adalah energi yang berosilasi namun memperbesar rugi I²R di kabel transmisi.</p>
  </details>
  <details>
  <summary><h3>B. Segitiga Daya dan Perhitungan Kapasitansi Koreksi Dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung daya reaktif kompensasi Q_c dan nilai kapasitansi paralel C yang diperlukan untuk menaikkan faktor daya dari cos φ₁ ke cos φ₂.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan segitiga daya Q₁ = P tan φ₁, Q₂ = P tan φ₂; daya reaktif kapasitor Q_c = P(tan φ₁ − tan φ₂); kapasitansi C = Q_c/(ωV_rms²).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan RMS jala-jala V_rms [V]; frekuensi sudut ω = 2πf [rad·s⁻¹]; sudut fase awal φ₁ dan target φ₂ [rad atau °].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung tan φ₁ = √(1−PF₁²)/PF₁ dan tan φ₂ = √(1−PF₂²)/PF₂; (2) Hitung Q_c = P(tan φ₁ − tan φ₂); (3) Hitung kapasitansi C = Q_c/(2πf V_rms²). Perhatikan satuan: P dalam W, Q_c dalam var, V_rms dalam V, C dalam F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beban industri satu fasa P = 50 kW dengan faktor daya awal PF₁ = 0,75 (tan φ₁ = 0,8819) hendak dikoreksi menjadi PF₂ = 0,95 (tan φ₂ = 0,3287). Daya reaktif yang dibutuhkan adalah Q_c = 50 × (0,8819 − 0,3287) = 27,66 kvar. Pada V_rms = 220 V, f = 50 Hz, C = 27.660 / (2π × 50 × 220²) ≈ 1,82 mF. Latihan: mengapa biasanya target PF dipilih 0,95 dan bukan tepat 1,00?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk model sinusoidal murni satu fasa linier tanpa distorsi harmonisa.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi konservasi energi AC Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 8; menjaga batas dengan standar peralatan Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan puncak V_peak alih-alih V_rms pada rumus Q_c = ωCV_rms² sehingga nilai C meleset faktor dua.</p>
  </details>
  <details>
  <summary><h3>C. Pengurangan Arus Saluran dan Rugi Panas Transmisi I²R</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara kuantitatif bagaimana perbaikan faktor daya menurunkan arus saluran dan menekan rugi daya di kabel distribusi.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan I = P/(V cos φ); rasio penurunan arus I₂/I₁ = PF₁/PF₂; rasio penurunan rugi konduktor P_loss,2/P_loss,1 = (PF₁/PF₂)².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus saluran sebelum/sesudah I₁, I₂ [A]; resistansi kabel saluran R_line [Ω]; rugi daya saluran P_loss = I²R_line [W].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung rasio PF₁/PF₂; (2) Kuadratkan untuk mendapatkan faktor sisa rugi daya kabel; (3) Persentase penghematan rugi konduktor = 1 − (PF₁/PF₂)².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada contoh Subbab 15B (PF₁ = 0,75 → PF₂ = 0,95), arus saluran turun menjadi 75/95 = 78,9% dari arus semula (turun 21,1%). Rugi daya panas I²R_line di kabel transmisi turun menjadi (0,789)² = 62,3%, artinya penghematan rugi saluran mencapai 37,7%! Latihan: hitung penghematan rugi saluran jika faktor daya dinaikkan dari 0,60 menjadi 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Rugi inti transformator dan rugi dielektrik kapasitor nyata tidak dihitung dalam model saluran resistif murni ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai prinsip efisiensi daya Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 22; menghubungkan energi kapasitor ke efisiensi jaringan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan penghematan rugi kabel sama dengan persentase penurunan arus (lupa ketergantungan kuadratik I²R).</p>
  </details>
  <details>
  <summary><h3>D. Batas Fisik Koreksi: Risiko Over-Compensation dan Resonansi LC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak negatif koreksi berlebih (faktor daya mendahului/leading) dan potensi resonansi seri atau paralel dengan induktansi jaringan.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku leading PF saat beban turun sementara kapasitor tetap terhubung; frekuensi resonansi alami f_r = 1/(2π√(LC)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi sumber/jaringan L_s [H]; kapasitansi bank C [F]; frekuensi resonansi f_r [Hz].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kondisi beban ringan: jika Q_c > Q_beban, arus menjadi mendahului tegangan (leading) yang dapat menaikkan tegangan ujung saluran (efek Ferranti mini). Periksa pula apakah f_r dekat dengan kelipatan harmonisa jala-jala (5f, 7f) yang memicu lonjakan arus/tegangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bank kapasitor C = 1,82 mF yang berinteraksi dengan induktansi saluran ekuivalen L_s = 0,5 mH memiliki frekuensi resonansi f_r = 1/(2π√(0,0005 × 0,00182)) ≈ 167 Hz — dekat sekali dengan harmonisa ketiga (150 Hz pada sistem 50 Hz!). Latihan: bagaimana cara menggeser frekuensi resonansi menjauh dari 150 Hz?</p>
  <h4>Batas Cakupan</h4>
  <p>Desain filter detuned reactor industri berada di luar lingkup pengantar fisika buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai analisis osilasi LC Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 8 dan kewaspadaan tegangan lebih IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjaga bank kapasitor tetap terhubung penuh pada saat beban motor sedang dimatikan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Cakupan: Pengantar PFC vs Kapasitor Daya Dielektrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas pembahasan fisika energi PFC di buku ini dari desain teknologi kapasitor daya film/kertas pada Buku 11.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel pembeda konsep energi medan vs konstruksi dielektrik berlapis, sistem proteksi sekring internal, dan pengujian standar industri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permitiviitas vakum ε₀ [F·m⁻¹] vs dielektrik industri ε_r; tegangan kerja V_rms [V].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bab ini untuk mengerti 'mengapa kapasitor menghemat arus jaringan' secara fisika energi medan. Untuk merancang bank kapasitor tegangan tinggi dunia nyata dengan dielektrik polypropylene dan standar IEC 60831-1, rujuk langsung ke Blueprint Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor udara berkapasitansi 1,82 mF untuk 220 V tidak praktis secara ukuran karena pada d = 0,5 mm dibutuhkan luas pelat sekitar 103.000 m²! Oleh karena itu PFC praktis wajib memakai dielektrik tipis berpermitivitas tinggi (ranah Buku 11). Latihan: verifikasi angka luas pelat 103.000 m² dari rumus C = ε₀A/d.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan disiplin dan menghindari tumpang tindih dengan Buku 10 dan Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi energi pada Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2 dan membuka bagian tegangan tinggi celah percik Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain PFC dunia nyata dengan asumsi kapasitor udara atau tanpa memperhatikan volume dan rating tegangan AC puncak (√2 V_rms).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Celah Percik (Spark Gap) dan Tembus Listrik Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mekanisme fisik loncatan bunga api di udara ketika medan listrik melampaui kekuatan dielektrik gas, pelepasan energi tersimpan, dan aplikasi dasar celah percik sebagai proteksi maupun sakelar.</p>
  <details>
  <summary><h3>A. Mekanisme Longsoran Elektron (Townsend Avalanche) di Udara</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif dan semi-kuantitatif bagaimana elektron bebas tunggal berlipat ganda menjadi kanal plasma konduktif di bawah medan listrik kuat.</p>
  <h4>Poin bahasan</h4>
  <p>Elektron primer dipercepat di antara tumbukan molekul gas; jika energi kinetik melampaui energi ionisasi, timbul elektron sekunder; koefisien ionisasi pertama Townsend α; pertumbuhan eksponensial I = I₀ e^(αd).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien ionisasi Townsend α [m⁻¹]; jarak celah d [m]; panjang jalan bebas rata-rata λ [m]; tegangan ionisasi udara (~15 eV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung medan E = V/d pada celah udara; (2) Evaluasi rasio E/P (medan tereduksi); (3) Saat mekanisme umpan balik sekunder γ(e^(αd) − 1) → 1, arus melonjak tak terkendali menjadi tembus listrik (breakdown) dan membentuk busur api.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada udara kering 1 atm, kuat medan tembus nominal ~3,0 MV/m (30 kV/cm) diperlukan untuk memberi elektron rata-rata energi cukup di antara tumbukan dengan panjang jalan bebas ~0,1–0,5 µm sehingga longsoran elektron mandiri terbentuk. Latihan: mengapa ruang hampa tinggi tidak mengalami longsoran Townsend?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan numerik streamer plasma penuh dan reaksi kimia ozon/NO_x berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Didasarkan pada mekanisme fisik Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026) dan tinjauan klasik IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf); melanjutkan batas u_brk Bab 7E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira loncatan api di udara disebabkan oleh logam elektroda yang meleleh dan melompati celah pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan Tembus Udara Uniform dan Pengaruh Bentuk Elektroda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tegangan tembus celah pelat sejajar seragam terhadap celah jarum atau ujung runcing akibat penguatan medan lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep faktor pemanfaatan medan η = E_avg/E_max; efek ujung runcing (lightning rod effect) menurunkan η sehingga memicu korona dan tembus jauh sebelum E_avg mencapai 3 MV/m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan rata-rata E_avg = V/d [V·m⁻¹]; medan puncak permukaan E_max [V·m⁻¹]; faktor efisiensi medan η [0 < η ≤ 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pada celah pelat sejajar atau bola besar (d ≪ R), η ≈ 1 sehingga V_bd ≈ 30 kV/cm × d; (2) Pada elektroda runcing (jarum–pelat), medan di ujung sangat tinggi (E_max ≫ E_avg) sehingga pelepasan korona muncul lebih awal dan tegangan tembus turun tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: celah udara d = 1 cm antara dua elektroda bola besar berjari-jari 10 cm (medan hampir seragam) memiliki V_bd ≈ 30 kV. Sebaliknya, celah jarum–jarum 1 cm dapat mengalami tembus listrik pada tegangan hanya sekitar 10–15 kV karena konsentrasi muatan pada jari-jari kelengkungan kecil. Latihan: mengapa bola konduktor lebih dipilih dibanding pelat datar bertopi tajam pada eksperimen tegangan tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode elemen batas untuk menghitung η pada geometri rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai prinsip konduktor berujung tajam Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5 dan aturan celah standar IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan patokan tunggal 30 kV/cm untuk semua bentuk elektroda termasuk ujung jarum atau kawat tipis.</p>
  </details>
  <details>
  <summary><h3>C. Pelepasan Energi Kapasitor melalui Celah Percik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi listrik yang dilepas seketika ke kanal percik, panas, cahaya, dan gelombang kejut akustik ketika V mencapai V_bd.</p>
  <h4>Poin bahasan</h4>
  <p>Energi pelepasan U_spark = ½C V_bd²; durasi pulsa sangat singkat (nanodetik–mikrodetik); konversi energi ke plasma, bunyi petir mikro, dan radiasi EM pita lebar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan tembus V_bd [V]; kapasitansi tersimpan C [F]; energi percik U_spark [J]; resistansi kanal busur R_arc [Ω].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan V_bd celah udara dari jarak d dan bentuk elektroda; (2) Hitung U_spark = ½C V_bd²; (3) Perkirakan daya puncak sesaat P_peak ≈ U_spark / τ_pulse untuk menilai potensi bahaya keselamatan atau tingkat energi pengapian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor 2 nF dihubungkan paralel celah udara bola d = 1 cm (V_bd ≈ 30 kV). Tepat saat tegangan mencapai 30 kV, percikan melompat dan melepaskan energi U_spark = ½(2×10⁻⁹)(30.000)² = 0,90 J secara seketika! Bandingkan dengan pelepasan muatan statis tubuh manusia (~100 pF pada 10 kV ≈ 5 mJ). Latihan: hitung energi percik jika celah diperlebar menjadi 2 cm pada kapasitor yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Dinamika suhu plasma dan spektrum optik loncatan bunga api berada di luar cakupan fisika elektrostatika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan energi kapasitor Bab 6C dan pelepasan pulsa Bab 12C ke fenomena Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai bahaya sengatan percikan hanya dari nilai tegangan V tanpa memperhitungkan kapasitansi C dan energi ½CV².</p>
  </details>
  <details>
  <summary><h3>D. Efek Pengondisian, Waktu Tunda Statistik, dan Kepadatan Udara</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan variasi tegangan tembus akibat ketiadaan elektron awal (statistical time lag), suhu, dan tekanan barometrik udara.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan elektron benih (seed electron) dari sinar kosmik atau radiasi UV; faktor koreksi kerapatan udara δ = (P/P₀)(T₀/T) sesuai praktik pengujian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan gas P [kPa]; suhu mutlak T [K]; faktor kerapatan udara relatif δ [tak berdimensi]; waktu tunda statistik t_s [s].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung kerapatan udara relatif δ = (P/101,325)(293,15/T); (2) Koreksi tegangan tembus terukur dengan V_bd(P,T) ≈ k_δ · V_bd(NTP) (mendekati sebanding dengan δ pada selang dekat standar); (3) Sediakan penyinaran UV lembut bila melakukan kalibrasi cepat agar elektron benih tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di kota pegunungan dengan tekanan udara 85 kPa dan suhu 20 °C (293,15 K), kerapatan udara relatif adalah δ = 85/101,325 = 0,839. Tegangan tembus celah 1 cm turun dari ~30 kV menjadi sekitar ~25 kV. Latihan: mengapa komponen tegangan tinggi pesawat terbang pada ketinggian jelajah membutuhkan jarak isolasi udara lebih lebar?</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi kelembapan absolut rinci (kurva k_h IEEE Std 4) hanya disebutkan sebagai faktor pengaruh tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Berdasarkan prosedur pengujian standar IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf) dan dasar teori tekanan gas Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan tembus udara di permukaan laut dan di dataran tinggi sama persis.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Dasar dan Keselamatan Celah Percik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi praktis celah percik sebagai pembatas tegangan lebih (surge arrester sederhana) dan prosedur kerja aman pengujian.</p>
  <h4>Poin bahasan</h4>
  <p>Sakelar cepat pelepasan energi (triggered spark gap, generator Marx pengantar); proteksi lonjakan surja; bahaya kejut listrik, radiasi UV, ozon, dan interferensi RF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan kerja normal V_op [V]; tegangan pengaman/potong V_bd > V_op [V]; jarak aman isolasi d_aman [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keselamatan dasar: (1) Pastikan selalu ada prosedur pembuangan muatan (discharge rod) setelah eksperimen kapasitor tegangan tinggi; (2) Gunakan pembatas arus resistif saat menguji; (3) Pastikan ventilasi ruangan baik untuk mengurai ozon sisa percikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk melindungi kapasitor berating 40 kV dari lonjakan transien, celah percik pengaman diatur agar tembus sekitar 35 kV (~d = 1,2 cm di udara kering 1 atm). Saat petir induksi datang, celah menjadi hubung singkat dan mengalihkan energi ke tanah sebelum merusak kapasitor utama. Latihan: susun daftar 3 tindakan keselamatan wajib sebelum menyentuh terminal kapasitor 2 nF, 30 kV.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar sertifikasi arrester ZnO komersial di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kaidah pengujian tegangan tinggi IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf); mempersiapkan pembahasan hukum Paschen Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh langsung terminal kapasitor setelah daya dimatikan karena mengira energi otomatis hilang seketika tanpa celah percik atau resistor bleeder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Hukum Paschen dan Pengukuran Tegangan Tinggi dengan Celah Bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menafsirkan kurva Paschen V_bd(pd), menjelaskan adanya tegangan tembus minimum, serta membahas metode klasik pengukuran puncak tegangan tinggi menggunakan celah bola standar.</p>
  <details>
  <summary><h3>A. Persamaan Kurva Paschen V_bd = f(pd)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan analitis Paschen untuk tegangan tembus antara dua pelat sejajar sebagai fungsi produk tekanan dan jarak celah (pd).</p>
  <h4>Poin bahasan</h4>
  <p>Model koefisien ionisasi pertama Townsend α/p = A exp(−Bp/E) dan syarat tembus mandiri γ(e^(αd) − 1) = 1; menghasilkan V_bd(pd) = B·pd / ln(A·pd / ln(1 + 1/γ)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk tekanan–jarak pd [Pa·m atau Torr·cm]; konstanta gas A [m⁻¹·Pa⁻¹] dan B [V·m⁻¹·Pa⁻¹]; koefisien emisi sekunder γ [tak berdimensi].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Substitusi α = pA exp(−Bpd/V) ke syarat Townsend αd = ln(1 + 1/γ); (2) Ambil logaritma alami kedua ruas; (3) Selesaikan untuk V_bd sebagai fungsi tunggal dari variabel gabungan pd. Tegangan tembus tidak bergantung p dan d secara terpisah, hanya pada hasil kalinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk udara kering dengan parameter empiris klasik A ≈ 11,25 m⁻¹·Pa⁻¹ (15 cm⁻¹·Torr⁻¹), B ≈ 273,8 V·m⁻¹·Pa⁻¹ (365 V·cm⁻¹·Torr⁻¹), dan γ ≈ 0,01, diperoleh kurva berbentuk huruf U. Pada pd besar (tekanan atmosfer dan d = 1 cm), kurva naik hampir linier (~30 kV/cm). Latihan: buktikan secara aljabar satuan dari rasio B/A memiliki satuan Volt.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada medan seragam dan rentang tekanan gas sedang; pada tekanan sangat tinggi/celah sub-mikron terjadi deviasi emisi medan.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk langsung karya klasik Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026); menjadi landasan teoretis Bab 16 dan pengukuran Subbab 17D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperpendek jarak celah atau menurunkan tekanan gas selalu secara monotonik menurunkan tegangan tembus.</p>
  </details>
  <details>
  <summary><h3>B. Minimum Paschen dan Cabang Kiri versus Cabang Kanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis keberadaan tegangan tembus minimum dan mengapa celah sangat sempit (cabang kiri) justru membutuhkan tegangan jauh lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan titik minimum dV_bd/d(pd) = 0; cabang kanan (pd besar): terlalu banyak tumbukan sehingga elektron kehilangan energi sebelum cukup mengionisasi; cabang kiri (pd kecil): terlalu sedikit molekul sehingga elektron menabrak anoda tanpa sempat menumbuk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pd minimum (pd)_min [Pa·m]; tegangan tembus minimum V_min [V] (~327 V untuk udara kering pada pd ≈ 0,75 Pa·m / 7,5 µm pada 1 atm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tetapkan argumen logaritma ln(A·pd / ln(1+1/γ)) = 1; (2) Diperoleh (pd)_min = (e/A) ln(1 + 1/γ); (3) Substitusi kembali sehingga V_min = e·B·ln(1+1/γ)/A. Perhatikan batas kiri kurva menjadi asimtot vertikal saat A·pd → ln(1+1/γ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di udara kering 1 atm (101,3 kPa), tegangan tembus minimum sekitar 327 V terjadi pada jarak celah d ≈ 7,5 µm. Apabila jarak dikurangi lagi menjadi 3 µm (cabang kiri), tegangan tembus justru naik kembali melampaui ratusan volt karena probabilitas ionisasi anjlok drastis. Latihan: jelaskan mengapa celah vakum tinggi berada jauh di sebelah kiri minimum Paschen.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai numerik V_min bergantung bahan katoda (melalui koefisien γ) dan jenis gas.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai analisis Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026) dan tinjauan fisik Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada udara 1 atm celah 1 µm pasti langsung tembus hanya pada tegangan 3 V (mengalikan 30 kV/cm secara naif).</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Hukum Paschen pada Tekanan Rendah dan Desain Ruang Hampa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum Paschen untuk menjelaskan fenomena korona ketinggian tinggi dan pemilihan tekanan operasi vakum pada peralatan tegangan tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Efek ketinggian penerbangan (penurunan p memindahkan pd mendekati minimum Paschen); penggunaan gas bertekanan tinggi atau vakum sangat rendah (jauh ke kiri minimum).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan ketinggian P(h) [kPa]; jarak celah desain d [m]; tegangan kerja aman V_op < V_bd(pd).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain isolasi gas: untuk mencegah percikan, pilih salah satu dari dua ekstrem: (1) Naikkan pd setinggi mungkin ke cabang kanan (tekanan tinggi atau jarak lebar), atau (2) Turunkan pd serendah mungkin jauh ke cabang kiri (vakum tinggi <10⁻³ Pa) seperti pada kapasitor vakum Bab 12B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua konduktor berjarak 1 mm di permukaan laut berada pada pd = 101 Pa·m (aman hingga ~4,5 kV). Bila sistem yang sama ditempatkan di ruang tekanan rendah 0,75 kPa, nilai pd bergeser tepat ke minimum Paschen (0,75 Pa·m), sehingga percikan bisa muncul hanya pada 327 V! Latihan: berapa batas tegangan aman minimum sistem udara pada semua jarak bila tekanan bervariasi bebas?</p>
  <h4>Batas Cakupan</h4>
  <p>Gas isolator sintetis seperti SF₆ tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai catatan aplikasi ketinggian tinggi Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026) dan prinsip isolasi IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengisolasi rangkaian 1 kV dengan pompa vakum kasar (~100 Pa) — tekanan tersebut justru sering berada di lembah paling mudah tembus!</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Tegangan Tinggi dengan Celah Bola Standar (Sphere Gap)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur pengukuran tegangan puncak AC/DC/impuls menggunakan tabel kalibrasi celah bola standar menurut IEEE Std 4.</p>
  <h4>Poin bahasan</h4>
  <p>Geometri dua bola logam berdiameter sama D dengan jarak celah d (aturan d ≤ 0,5D untuk menjaga medan seragam); koreksi kerapatan udara δ dan polaritas impuls.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter bola standar D [cm]; jarak celah d [cm]; faktor koreksi kerapatan udara k_d; ketidakpastian pengukuran tipikal (±3%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pilih diameter bola D agar rasio d/D ≤ 0,5; (2) Naikkan tegangan perlahan hingga terjadi 50% tembus listrik (V_50); (3) Baca tegangan referensi dari tabel standar pada kondisi NTP (20 °C, 101,3 kPa); (4) Kalikan dengan faktor koreksi kerapatan udara k_d sesuai suhu dan tekanan ruang uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan dua bola standar berdiameter D = 10 cm (100 mm) pada jarak celah d = 1 cm (d/D = 0,10, memenuhi syarat medan hampir seragam), tegangan tembus standar di NTP bernilai sekitar 31,7 kV puncak. Jika ruang uji bersuhu 25 °C dan 100 kPa (δ = 0,970), tegangan aktual terkoreksi menjadi ~30,7 kV. Latihan: mengapa d/D tidak boleh melebihi 0,5 dalam pengukuran presisi?</p>
  <h4>Batas Cakupan</h4>
  <p>Standar lengkap tabel nilai D = 2 cm hingga 200 cm hanya dirujuk sebagai sumber standar eksternal, bukan disalin penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada pedoman pengujian resmi IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan celah bola untuk membaca tegangan RMS secara langsung tanpa membaginya √2 dari nilai tegangan puncak.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Pengukuran Celah Percik dan Peran Kapasitor Pembagi Tegangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan celah bola dengan pembagi tegangan kapasitif sebagai alternatif pengukuran tegangan tinggi non-destruktif.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat destruktif/terputus dari celah bola (hanya mengukur sesaat terjadi percikan) versus pengukuran kontinu menggunakan dua kapasitor seri C₁ dan C₂ (pembagi kapasitif Bab 10C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitor tegangan tinggi C₁ [pF]; kapasitor lengan bawah C₂ [nF]; rasio pembagi k_div = (C₁+C₂)/C₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pasang kapasitor vakum tegangan tinggi C₁ (kecil) seri dengan kapasitor tegangan rendah C₂ (besar); (2) Ukur tegangan V₂ di C₂ dengan voltmeter impedansi sangat tinggi; (3) Hitung V_tot = V₂ · (C₁ + C₂)/C₁. Celah bola dipakai untuk mengkalibrasi pembagi ini sesekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembagi tegangan kapasitif vakum dengan C₁ = 10 pF dan C₂ = 10 nF (rasio pembagi ≈ 1001) memetakan tegangan puncak 30 kV menjadi hanya V₂ = 30,0 V di lengan bawah yang aman dibaca instrumen meja. Latihan: mengapa pembagi kapasitif ideal hanya akurat pada tegangan AC/pulsa dan mudah meleset akibat kebocoran DC?</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian kompensasi impedansi kabel koaksial panjang pada pembagi impuls berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi konsep seri Bab 10C, batas tegangan tinggi Bab 12B, dan standar IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang probe osiloskop biasa secara paralel ke C₂ tanpa memperhitungkan kapasitas input probe yang mengubah rasio pembagi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Energi Medan, Verifikasi Rumus, dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh struktur geometri kapasitor, mengaudit konsistensi dimensi dan batas limit fisik, menyediakan prosedur verifikasi mandiri numerik, dan menegaskan batas cakupan terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Tabel Sintesis Geometri Kapasitor Vakum dan Perilaku Limit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta terpadu rumus kapasitansi, medan, tegangan, dan energi tersimpan untuk geometri pelat sejajar, silinder koaksial, bola konsentris, dan bola tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan perbandingan ketergantungan parameter (A/d, L/ln(b/a), ab/(b−a), R); uji limit tipis (b − a = d ≪ a) yang memulihkan rumus pelat sejajar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi geometri C [F]; permitivitas vakum ε₀ [F·m⁻¹]; faktor skala geometri G [m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi silang: (1) Periksa bahwa setiap rumus memiliki bentuk C = ε₀ × [dimensi panjang]; (2) Ambil limit celah tipis b = a + d dengan d ≪ a pada silinder dan bola; (3) Pastikan keduanya kembali tepat ke ε₀A/d dengan A = 2πaL (silinder) dan A = 4πa² (bola).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bola konsentris a = 1 m, b = 1,001 m (d = 1 mm), rumus bola ab/(b−a) memberi 1,001×10³ m, hampir identik dengan pelat sejajar A/d = 4π(1)²/0,001 = 12,566×10³ m setelah dikalikan faktor 4π. Latihan: verifikasi limit tipis serupa untuk kabel koaksial dengan ekspansi ln(1 + d/a) ≈ d/a.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman murni untuk sistem dua konduktor di vakum/udara homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum hasil Bab 2–5 sesuai Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.1 dan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus kapasitansi tiap geometri secara terpisah tanpa memahami kesamaan struktur C = ε₀ × [besaran panjang].</p>
  </details>
  <details>
  <summary><h3>B. Analisis Dimensi dan Pengecekan Satuan SI pada Seluruh Persamaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan konsistensi dimensi dan satuan SI (F, C, V, J, J/m³, Pa, N) di seluruh persamaan utama buku.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi satuan pokok [F] = C/V = C²·s²/(kg·m²); pembuktian [ε₀E²] = [J/m³] = [Pa]; konsistensi satuan pada konstanta Paschen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi massa M, panjang L, waktu T, arus I; satuan SI [F], [V·m⁻¹], [J·m⁻³], [Pa].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit dimensi: (1) Uraikan ε₀ menjadi F·m⁻¹ dan E² menjadi V²·m⁻²; (2) Kalikan F·V² = J sehingga diperoleh [ε₀E²] = J·m⁻³; (3) Karena J = N·m, maka J·m⁻³ = N·m⁻² = Pa. Lakukan pengecekan serupa untuk Q²/(2C) dan ½CV².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan satuan konstanta waktu τ = RC adalah detik: [R] = V/A, [C] = C/V = (A·s)/V, sehingga [RC] = (V/A)(A·s/V) = s. Pengecekan cepat ini mencegah kesalahan orde satuan pF vs µF dan mm vs m. Latihan: buktikan bahwa satuan √(k_B T/C) adalah Volt.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku murni dalam sistem SI (menggunakan Revisi SI 2019), tidak mengonversi ke sistem cgs/Gaussian.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada standar konstanta dan satuan resmi NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai C dalam µF dan V dalam kV tanpa mengonversinya ke F dan V saat menghitung energi U dalam Joule.</p>
  </details>
  <details>
  <summary><h3>C. Uji Konsistensi Dua Jalur: Menghitung U dari Q, V, C vs Integral E²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun kebiasaan verifikasi mandiri dengan menghitung energi elektrostatik melalui dua jalur independen.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur makroskopis (½CV², ½QV, Q²/2C) vs jalur mikroskopis medan (½ε₀ ∫ E² dτ); pencocokan gaya melalui Q konstan vs V konstan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih relatif numerik ε_rel = |U_makro − U_medan|/U_makro.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung U memakai sifat rangkaian/geometri C; (2) Turunkan medan E(r) lalu integralkan u = ½ε₀E² di seluruh ruang; (3) Pastikan selisih keduanya bernilai nol (di dalam pembulatan desimal). Jika berbeda, ada batas integrasi atau faktor 2 yang salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bola konduktor terisolasi (Bab 4E & 6B) R = 5 cm, q = 2 µC, jalur makro memberi U = q²/(2C) = (2×10⁻⁶)² / (2 × 5,563×10⁻¹²) = 359,502 mJ; jalur integral medan dari r = R ke ∞ memberi tepat 359,502 mJ. Latihan: terapkan uji dua jalur ini pada kabel koaksial a = 2 mm, b = 8 mm, L = 2 m, V = 400 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada geometri simetris yang dapat diintegralkan secara analitik tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Strategi pemecahan masalah fundamental Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.4–2.5 dan Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X) Bab 1.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima hasil integral tunggal tanpa mengeceknya terhadap rumus kapasitansi makroskopis.</p>
  </details>
  <details>
  <summary><h3>D. Alur Keputusan Pemilihan Model: Kapasitansi, Energi, Sensor, dan Percikan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan diagram keputusan tekstual untuk memilih model persamaan yang tepat berdasarkan jenis persoalan fisika.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi persoalan: (1) Statika geometri vakum → Bab 2–5; (2) Energi & gaya → Bab 6–8; (3) Jaringan & redistribusi → Bab 9–11; (4) Aplikasi sensor & PFC → Bab 12–15; (5) Tembus udara → Bab 16–17.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter kunci penentu model: medium (vakum/udara vs dielektrik), kondisi batas (Q tetap vs V tetap), besar medan (E ≪ 3 MV/m vs mendekati tembus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 pertanyaan sebelum menghitung: (1) Apakah mediumnya vakum/udara? Jika dielektrik padat/cair, pindah ke Buku 10–11. (2) Apakah muatan terisolasi (Q konstan) atau tersambung sumber (V konstan)? (3) Apakah kuat medan masih aman jauh di bawah batas Paschen udara?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persoalan menanyakan gaya tarik pelat saat baterai dilepas dan jarak d diubah 10%: pertanyaan 1 = udara (Buku 21), pertanyaan 2 = Q konstan (Bab 8A, F = −dU/dx), pertanyaan 3 = cek E < 3 MV/m. Latihan: terapkan 3 pertanyaan tersebut untuk menentukan rumus pada masalah sensor pergeseran diferensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan model konseptual; tidak menggantikan verifikasi eksperimen laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh struktur buku selaras dengan Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973) Bab 1 & 3 dan Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus muatan konstan saat sumber baterai masih terpasang pada persoalan pergeseran pelat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kesalahan Konseptual Utama dan Cara Menghindarinya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menginventarisasi miskonsepsi tersering mengenai kapasitansi, rapat energi, kombinasi seri–paralel, dan tembus listrik udara.</p>
  <h4>Poin bahasan</h4>
  <p>Lima miskonsepsi klasik: (1) C bergantung pada Q atau V; (2) Energi tersimpan U = QV tanpa faktor ½; (3) Gaya antarpelat F = QE; (4) Kekekalan energi elektrostatik pada redistribusi muatan; (5) Memakai 30 kV/cm di bawah minimum Paschen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan rumus keliru vs rumus benar dengan alasan fisis singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa lima poin ini saat mengoreksi tugas, naskah soal, atau hasil simulasi numerik agar kesalahan mendasar segera terdeteksi sebelum perhitungan lanjut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa klaim 'memasang dua kapasitor 10 µF secara seri menghasilkan 20 µF dengan rating tegangan sama' — keliru dua kali: hasil seri adalah 5 µF, sedangkan rating tegangan gabungan idealnya naik (dengan catatan toleransi Bab 10D). Latihan: koreksi pernyataan keliru bahwa 'energi bola bermuatan seluruhnya berada di pusat bola'.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada miskonsepsi fisika elektrostatik dan aplikasi dasar Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Dirangkum dari koreksi konseptual Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html) Vol. II Ch. 6 & 8 serta Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735) Bab 2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji kewajaran fisis (sanity check) setelah menyelesaikan manipulasi aljabar.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Pustaka Terverifikasi dan Peta Transisi ke Buku Tetangga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan daftar rujukan primer terverifikasi untuk seluruh buku beserta peta transisi eksplisit menuju buku-buku tetangga dalam cabang Elektromagnetisme.</p>
  <h4>Poin bahasan</h4>
  <p>Rujukan teks akademik utama (Griffiths 2024, Purcell & Morin 2013, Jackson 1999, Feynman Vol. II, Maxwell 1873), sumber standar & data (NIST/CODATA 2022, IEEE Std 4-2013), serta rujukan empiris klasik (Paschen 1889); peta hubungan dengan Buku 10, 11, 18, 19, dan 22.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar sitasi bibliografi lengkap (penulis, tahun, judul, penerbit/jurnal, ISBN/DOI/URL terverifikasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keterlacakan: seluruh angka konstanta fundamental merujuk NIST/CODATA 2022; teori medan dan kapasitansi merujuk Griffiths/Purcell/Jackson/Feynman/Maxwell; tembus udara dan pengujian celah bola merujuk Paschen 1889 dan IEEE Std 4-2013. Pastikan naskah jadi mempertahankan pemisahan batas dengan Buku 10–11 (dielektrik) dan Buku 18–19 (elektrostatika elementer).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh keterlacakan: nilai ε₀ = 8,8541878188×10⁻¹² F·m⁻¹ di seluruh contoh numerik Bab 1–18 berasal langsung dari NIST/CODATA 2022; contoh celah bola D = 10 cm, d = 1 cm merujuk langsung IEEE Std 4-2013. Latihan bagi penyusun naskah: cocokkan setiap kutipan tabel angka pada naskah akhir terhadap berkas sumber primer sebelum masuk tahap tata letak.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh rujukan telah diverifikasi; tidak menambahkan sumber sekunder yang tidak terpakai pada isi Bab 1–18.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan lengkap buku: Griffiths, D. J. (2024), Introduction to Electrodynamics, 5th ed., Cambridge University Press (ISBN 978-1-009-39775-9, doi:10.1017/9781009397735); Purcell, E. M., & Morin, D. J. (2013), Electricity and Magnetism, 3rd ed., Cambridge University Press (ISBN 978-1-107-01402-2, doi:10.1017/CBO9781139012973); Jackson, J. D. (1999), Classical Electrodynamics, 3rd ed., John Wiley & Sons (ISBN 0-471-30932-X); Feynman, R. P., Leighton, R. B., & Sands, M. (1963/2013), The Feynman Lectures on Physics, Vol. II, Ch. 8 (https://www.feynmanlectures.caltech.edu/II_08.html); Maxwell, J. C. (1873), A Treatise on Electricity and Magnetism, Vol. I, Clarendon Press (https://www.aproged.pt/biblioteca/MaxwellI.pdf; diakses 2026); Paschen, F. (1889), Ueber die zum Funkenübergang in Luft, Wasserstoff und Kohlensäure bei verschiedenen Drucken erforderliche Potentialdifferenz, Annalen der Physik 273(5):69–96 (https://caton.com/application-notes/high-voltage-cable-assembly-performance-at-altitude; diakses 2026); IEEE Std 4-2013, IEEE Standard for High-Voltage Testing Techniques (https://www.ewh.ieee.org/soc/pes/switchgear/presentations/tp_files/2016-2_HVTT-IEEE_STD_4_Presentation.pdf); NIST/CODATA (2022) & Revisi SI (2019), ε₀ = 8,8541878188(14)×10⁻¹² F·m⁻¹, e = 1,602176634×10⁻¹⁹ C, c = 299.792.458 m·s⁻¹ (https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf). Transisi berikutnya dalam rumpun Elektrostatika: Blueprint Buku 22.md.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus atau angka batas tembus udara tanpa mencantumkan sumber standar dan kondisi tekanan/suhu acuan.</p>
  </details>
</details>
