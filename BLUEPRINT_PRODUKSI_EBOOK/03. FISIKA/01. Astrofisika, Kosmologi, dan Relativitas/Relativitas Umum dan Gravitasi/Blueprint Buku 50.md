<h1>Persamaan Medan Einstein: Geometri sebagai Gravitasi</h1>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 01. Astrofisika, Kosmologi, dan Relativitas<br>
<strong>Rumpun:</strong> Relativitas Umum dan Gravitasi<br>
<strong>Identitas Buku:</strong> Buku 50</p>

<p><strong>Batas Cakupan:</strong> Tensor metrik pengantar; prinsip variational pengantar; persamaan medan (G<sub>&mu;&nu;</sub> + &Lambda;g<sub>&mu;&nu;</sub> = 8&pi;GT<sub>&mu;&nu;</sub>/c<sup>4</sup>); solusi Schwarzschild; arti dan konsekuensi; batasan energi densitas; kosmological constant; peran energi-momentum tensor; aplikasi sederhana. TIDAK membahas matematika penuh (bidang 01 MATEMATIKA), tidak membahas solusi Kerr (milik Buku 54 (Astrofisika, Kosmologi, dan Relativitas))</p>

<p><strong>Prasyarat &amp; Posisi Kurikuler:</strong> Pembaca disarankan telah memahami kalkulus vektor dan diferensial multivariabel dasar, mekanika Newton (hukum gravitasi universal dan orbit Kepler), serta pengantar relativitas khusus (transformasi Lorentz, ruang-waktu Minkowski, dan empat-vektor). Buku ini berperan sebagai jembatan konseptual-formal dari prinsip ekuivalensi dan geometri dasar menuju perumusan utuh persamaan medan Einstein serta solusi statik-simetris-bola Schwarzschild, sebelum pembaca melanjutkan ke gelombang gravitasi, kosmologi presisi, lubang hitam berputar (Kerr), dan gravitasi kuantum.</p>

<p><strong>Notasi Global &amp; Konvensi Satuan:</strong> Seluruh blueprint ini menggunakan tanda tangan metrik <strong>(&minus;, +, +, +)</strong> mengikuti konvensi Carroll (2004), Wald (1984), dan Misner, Thorne, &amp; Wheeler (1973), dengan satuan SI lengkap (<em>G</em>, <em>c</em> dipertahankan secara eksplisit pada rumus fisika, kecuali saat disebutkan penggunaan satuan geometri <em>G = c = 1</em>). Konvensi penjumlahan Einstein berlaku pada setiap indeks Yunani (&mu;, &nu;, &rho;, &sigma; &isin; {0, 1, 2, 3}) dan Latin (<em>i, j, k</em> &isin; {1, 2, 3}) yang muncul berpasangan atas&ndash;bawah.</p>

<h2>Daftar Bab Buku 50</h2>

<details>
<summary><h2>Bab 1: Kedudukan Persamaan Medan Einstein dan Transisi dari Gravitasi Newtonian</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan mengapa gravitasi Newtonian tidak kompatibel dengan relativitas khusus dan bagaimana gagasan geometri ruang-waktu melengkung melahirkan persamaan medan Einstein (1915).</p>
  <details>
  <summary><h3>A. Ketegangan Gravitasi Newtonian terhadap Relativitas Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konflik antara aksi-pada-jarak seketika hukum Newton dan batas kecepatan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan dua alasan mendasar mengapa hukum gravitasi Newton ∇²Φ = 4πGρ gagal menjadi teori relativistik.</p>
  <h4>Poin bahasan</h4><p>Sifat seketika persamaan Poisson tanpa suku waktu; ketidakinvarianan potensial skalar Newtonian di bawah transformasi Lorentz; perubahan massa energi sebagai sumber gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ: potensial gravitasi Newtonian (J/kg atau m²/s²); ρ: rapat massa (kg/m³); G = 6,6743×10⁻¹¹ m³·kg⁻¹·s⁻²; c = 2,9979×10⁸ m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Poisson ∇²Φ = 4πGρ tidak memiliki turunan waktu (−(1/c²)∂²Φ/∂t²), sehingga perubahan ρ langsung mengubah Φ di seluruh ruang tanpa jeda. Prosedur analisis: periksa transformasi persamaan di bawah Lorentz → identifikasi kebutuhan teori medan kovarian berkecepatan rambat hingga c.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila Matahari mendadak lenyap, hukum Newton memprediksi orbit Bumi berubah seketika; secara relativistik perubahan medan tidak boleh lebih cepat dari 8 menit 19 detik (1 SA / c). Latihan: hitung waktu tempuh cahaya minimum dari Jupiter ke Bumi saat jaraknya 4,2 SA (~6,28×10¹¹ m).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transformasi Lorentz lengkap dari postulat relativitas khusus.</p>
  <h4>Keterkaitan</h4><p>Membuka kebutuhan kerangka geometris yang diperkenalkan pada Subbab B–C. <strong>Sumber:</strong> Carroll (2004, Bab 1); Einstein (1915, Sitzungsber. 844–847).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kesetaraan Lemah dan Kuat sebagai Motivasi Geometri</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kesamaan massa inersia dan massa gravitasi dengan gagasan bahwa jatuh bebas menghilangkan gaya gravitasi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip kesetaraan lemah (WEP) dan prinsip kesetaraan Einstein (EEP) serta konsekuensinya pada gerak lintasan universal.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan ketergantungan percepatan jatuh bebas pada komposisi materi; eksperimen Eötvös dan MICROSCOPE; lift Einstein yang dipercepat vs diam di medan gravitasi seragam; pembelokan berkas cahaya lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>m_i: massa inersia; m_g: massa gravitasi; EEP: Einstein Equivalence Principle; kerangka inersia lokal (LIF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam hukum Newton m_i·a = m_g·g, kesamaan m_i = m_g menjadikan lintasan partikel a = g bebas dari jenis benda. Prosedur uji konseptual: bandingkan dua peristiwa dalam lift tertutup cukup kecil sehingga gradien pasang surut dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang seukuran lift biasa di dekat permukaan Bumi, percepatan g = 9,81 m/s² identik secara lokal dengan roket yang dipercepat 9,81 m/s² jauh dari semua massa; namun perbedaan arah ke pusat Bumi baru terasa pada skala besar sebagai gaya pasang surut. Latihan: sebutkan satu eksperimen yang dapat membedakan lift diam di Bumi dari roket dipercepat bila lift tersebut berukuran selebar benua.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas uji laboratorium presisi tinggi prinsip kesetaraan di luar ilustrasi konsep.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika intuitif dengan kebutuhan geodesik pada metrik lengkung (Bab 2 dan 15). <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira prinsip kesetaraan menghilangkan seluruh gravitasi secara global; nyatanya kelengkungan pasang surut tetap tak dapat dihilangkan oleh pemilihan koordinat apa pun.</p>
  </details>
  <details>
  <summary><h3>C. Dari Gaya ke Geometri: Paradigma Ruang-Waktu Melengkung</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip dua arah Wheeler: ruang-waktu mengatur gerak materi, dan materi mengatur kelengkungan ruang-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan dua komponen utama relativitas umum—persamaan geodesik dan persamaan medan—secara paralel terhadap hukum gerak dan persamaan Poisson Newton.</p>
  <h4>Poin bahasan</h4><p>Peran lintasan bebas sebagai geodesik; perbandingan skematik ∇²Φ = 4πGρ vs G_μν + Λg_μν = (8πG/c⁴)T_μν; sifat non-linearitas karena medan gravitasi membawa energi dan berinteraksi dengan dirinya sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Geodesik: lintasan dengan waktu diri stasioner pada ruang-waktu lengkung; G_μν: tensor Einstein; T_μν: tensor energi-momentum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan gravitasi terbagi dua: (1) evolusi geometri oleh materi (persamaan medan Einstein); (2) respons partikel uji terhadap geometri (persamaan geodesik). Prosedur pemahaman: selalu pisahkan antara besaran sisi kiri (kelengkungan murni) dan sisi kanan (sumber energi-momentum).</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak seperti elektrodinamika Maxwell yang linear (gelombang cahaya tidak saling membelokkan secara langsung di vakum), medan gravitasi memiliki energi sehingga dua berkas gelombang gravitasi berinteraksi secara non-linear. Latihan: sebutkan satu konsekuensi fisis dari fakta bahwa energi medan gravitasi sendiri turut melengkungkan ruang-waktu.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan matematika murni topologi diferensial berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan bagi seluruh Bab 2 hingga Bab 19. <strong>Sumber:</strong> Carroll (2004, Bab 1 &amp; 4); Misner, Thorne, &amp; Wheeler (1973, Bab 1).</p>
  </details>
  <details>
  <summary><h3>D. Jejak Historis November 1915: Einstein dan Kontribusi Hilbert</h3></summary>
  <p><strong>Catatan:</strong> Merekam proses perumusan akhir persamaan medan Einstein selama empat kuliah berturut-turut di Akademi Sains Prusia pada November 1915.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan evolusi persamaan Einstein dari teori Entwurf (1913) menuju bentuk kovarian final pada 25 November 1915.</p>
  <h4>Poin bahasan</h4><p>Tahap 4 November (R_μν = −κT_μν yang hanya cocok bila jejak T = 0); tahap 11 November (hipotesis materi elektromagnetik); tahap 18 November (hitung perihelion Merkurius 43 detik busur/abad); tahap 25 November (penambahan suku jejak untuk kovariansi konservasi energi-momentum); pendekatan variasional Hilbert.</p>
  <h4>Definisi &amp; notasi</h4><p>κ = 8πG/c⁴ (konstanta kopling Einstein); T = g^μν T_μν (jejak tensor energi-momentum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan suku jejak menghasilkan bentuk G_μν = κ·T_μν (ekuivalen dengan R_μν − ½g_μνR = κT_μν). Prosedur historis: verifikasi bahwa divergensi kovarian sisi kiri lenyap secara identik sehingga ∇^μ T_μν = 0 otomatis terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam makalah 25 November 1915 (hanya 4 halaman!), Einstein mengunci persamaan akhir yang langsung konsisten dengan nilai anomali perihelion Merkurius 43 detik busur per abad dan pembelokan cahaya di tepi Matahari 1,75 detik busur. Latihan: jelaskan mengapa persamaan R_μν = κT_μν gagal untuk fluida biasa bertekanan/rapat massa non-nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas perdebatan biografis personal maupun bukti arsip korespondensi di luar aspek fisika persamaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan asal sejarah dengan penurunan aksi Einstein–Hilbert di Bab 7 dan Identitas Bianchi di Bab 5. <strong>Sumber:</strong> Einstein (1915, Sitzungsber. 844–847); Hilbert (1915/1916); Classics Review (2026).</p>
  </details>
  <details>
  <summary><h3>E. Konvensi Tanda Metrik, Satuan Geometris, dan Pembacaan Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar notasi konsisten yang dipakai di seluruh buku agar pembaca tidak tersesat oleh perbedaan tanda antar buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan konvensi tanda metrik (−,+,+,+) terhadap (+,−,−,−) dan menerapkan konvensi penjumlahan Einstein.</p>
  <h4>Poin bahasan</h4><p>Tanda metrik mostly plus (−,+,+,+) mengikuti Carroll/Wald/MTW; konvensi penjumlahan indeks atas–bawah (kontravarian vs kovarian); arti satuan geometris G = c = 1 sebagai penyederhana aljabar serta cara mengembalikannya ke SI.</p>
  <h4>Definisi &amp; notasi</h4><p>η_μν = diag(−1, +1, +1, +1): metrik Minkowski datar; x^μ = (ct, x, y, z): koordinat empat-vektor; indeks Yunani μ, ν ∈ {0, 1, 2, 3}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Elemen garis datar ditulis ds² = η_μν dx^μ dx^ν = −c²dt² + dx² + dy² + dz². Prosedur konversi satuan: jika massa ditulis dalam panjang geometris M_geom = G·M/c², kalikan kembali dengan c²/G untuk kembali ke kilogram.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Matahari (M☉ ≈ 1,9885×10³⁰ kg), nilai massa dalam satuan geometris adalah G·M☉/c² ≈ 1,477 km, separuh jari-jari Schwarzschild-nya (~2,95 km). Latihan: hitung massa Bumi (M⊕ ≈ 5,972×10²⁴ kg) dalam satuan panjang geometris (satuan milimeter).</p>
  <h4>Batas Cakupan</h4><p>Konvensi tanda Riemann dan Ricci tetap dicatat secara eksplisit setiap kali berbeda dari literatur referensi lain.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan notasi wajib untuk seluruh rumus mulai Bab 2 sampai Bab 19. <strong>Sumber:</strong> Carroll (2004, Bab 1–2); Misner, Thorne, &amp; Wheeler (1973, Bab 1–2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tensor Metrik sebagai Pengukur Jarak dan Geometri Ruang-Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tensor metrik g_μν secara fisis sebagai potensial gravitasi yang diperluas—menggantikan satu fungsi skalar Newtonian dengan sepuluh komponen simetris.</p>
  <details>
  <summary><h3>A. Elemen Garis dan Tensor Metrik Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana tensor metrik g_μν menghitung interval ruang-waktu invarian antar dua kejadian berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis elemen garis ds² = g_μν dx^μ dx^ν serta menjelaskan alasan metrik 4D memiliki 10 komponen independen.</p>
  <h4>Poin bahasan</h4><p>Simetri g_μν = g_νμ; reduksi dari 16 komponen matriks 4×4 menjadi 10 komponen bebas; arti tanda ds² untuk interval bak-waktu (timelike), bak-cahaya (null), dan bak-ruang (spacelike).</p>
  <h4>Definisi &amp; notasi</h4><p>g_μν: tensor metrik kovarian; g^μν: metrik invers (g^μα g_αν = δ^μ_ν); ds²: kuadrat interval ruang-waktu invarian (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koordinat umum x^μ, ds² = Σ_{μ,ν=0}^3 g_μν(x)·dx^μ·dx^ν. Prosedur klasifikasi interval (tanda mostly plus): ds² kurang dari 0 → bak-waktu (partikel bermassa); ds² = 0 → bak-cahaya (foton); ds² lebih dari 0 → bak-ruang (tidak terhubung kausal).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam ruang-waktu datar Minkowski, dunia jam yang diam (dx = dy = dz = 0) memberi ds² = −c²dt² = −c²dτ², sehingga waktu diri dτ sama dengan waktu koordinat dt. Latihan: tentukan jenis interval (bak-waktu, bak-cahaya, atau bak-ruang) untuk Δx^μ = (3 m, 4 m, 0, 0) pada metrik Minkowski.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konstruksi formal bundel tangen dan kotangen dari manifold topologis (bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi metrik koordinat lengkung di Bab 3 dan solusi Schwarzschild di Bab 13. <strong>Sumber:</strong> Carroll (2004, Bab 2); Wald (1984, Bab 2).</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan dan Menaikkan Indeks serta Vektor Ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan peran g_μν dan inversnya g^μν dalam menghubungkan komponen kovarian dan kontravarian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hasil kali dalam dua empat-vektor serta menaikkan atau menurunkan indeks komponen tensor menggunakan g_μν.</p>
  <h4>Poin bahasan</h4><p>Perbedaan komponen atas A^μ dan komponen bawah A_μ; invarian skalar A_μ B^μ = g_μν A^μ B^ν; sifat delta Kronecker δ^μ_ν.</p>
  <h4>Definisi &amp; notasi</h4><p>A_μ = g_μν A^ν; A^μ = g^μν A_ν; g = det(g_μν): determinan matriks metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metrik diagonal g_μν = diag(g_00, g_11, g_22, g_33), metrik inversnya hanyalah g^μν = diag(1/g_00, 1/g_11, 1/g_22, 1/g_33). Prosedur: hitung g_μν → inversi matriks → kontrakkan indeks kembar untuk memperoleh besaran skalar bebas koordinat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada metrik bola 2D permukaan jari-jari R, ds² = R²(dθ² + sin²θ dφ²), maka g_φφ = R² sin²θ dan g^φφ = 1/(R² sin²θ). Latihan: jika vektor A^μ = (2, 1, 0, 0) dalam metrik Minkowski (−,+,+,+), hitung komponen kovarian A_μ dan norma kuadrat A_μ A^μ.</p>
  <h4>Batas Cakupan</h4><p>Operasi aljabar multilinear tingkat abstrak tanpa koordinat berada di bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam konstruksi skalar Ricci R = g^μν R_μν di Bab 4. <strong>Sumber:</strong> Carroll (2004, Bab 2).</p>
  </details>
  <details>
  <summary><h3>C. Koordinat Lengkung di Ruang Datar vs Kelengkungan Sejati</h3></summary>
  <p><strong>Catatan:</strong> Membedakan komponen metrik tak-konstan yang semata akibat pilihan koordinat (seperti polar/bola) dari kelengkungan fisik sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa g_μν yang bergantung posisi tidak otomatis berarti ada gravitasi atau kelengkungan ruang-waktu.</p>
  <h4>Poin bahasan</h4><p>Contoh metrik polar datar ds² = dr² + r²dφ² (g_φφ bergantung r tetapi ruang tetap datar); transformasi balik ke Kartesius; konsep metrik lokal datar (normal coordinates) di satu titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat normal Riemann: sistem koordinat lokal tempat g_μν(p) = η_μν dan turunan pertamanya ∂_λ g_μν(p) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di sekitar titik kejadian p mana pun dalam ruang-waktu lengkung, kita selalu dapat memilih koordinat sehingga g_μν = η_μν + O(x²), tetapi turunan keduanya (∂²g) umumnya tidak dapat dihapus serentak. Prosedur uji: untuk memastikan kelengkungan nyata, periksa apakah tensor Riemann lenyap atau tidak (Bab 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan silinder tampak melengkung di ruang 3D, namun metrik intrinsiknya ds² = R²dφ² + dz² dapat dibuat konstan (datar) melalui substitusi s = Rφ—sehingga kelengkungan intrinsiknya nol! Latihan: sebutkan satu besaran geometris pada segitiga besar di permukaan bola yang berbeda dari segitiga di bidang datar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema Egregium Gauss secara formal.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah tafsir singularitas koordinat r = r_s pada metrik Schwarzschild di Bab 14. <strong>Sumber:</strong> Carroll (2004, Bab 2–3); Misner, Thorne, &amp; Wheeler (1973, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengira kemunculan faktor 1/r atau sin²θ dalam komponen metrik merupakan tanda adanya medan gravitasi di ruang tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Elemen Volume Invarian dan Akar Determinan Metrik √(−g)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa integrasi fisis di ruang-waktu lengkung wajib menyertakan faktor Jacobian √(−g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung elemen volume invarian d⁴x √(−g) untuk koordinat bola dan metrik diagonal sederhana.</p>
  <h4>Poin bahasan</h4><p>Sifat transformasi d⁴x' = |det(∂x'/∂x)| d⁴x; transformasi g' = det(∂x/∂x')² · g; invariansi kombinasi d⁴x √(−g) pada seluruh pilihan koordinat.</p>
  <h4>Definisi &amp; notasi</h4><p>g = det(g_μν) (selalu negatif untuk tanda metrik Lorentzian (−,+,+,+)); √(−g): kerapatan skalar bobot +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metrik diagonal, g = g_00 · g_11 · g_22 · g_33, sehingga √(−g) = √(−g_00 · g_11 · g_22 · g_33). Prosedur: hitung determinan matriks metrik → ambil akar nilai absolut → kalikan dengan elemen koordinat d⁴x.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada metrik Minkowski dalam koordinat bola (ct, r, θ, φ), g = −r⁴ sin²θ sehingga √(−g) = r² sin θ, memulihkan elemen volume klasik c dt · r² sin θ dr dθ dφ! Latihan: hitung nilai √(−g) untuk metrik Schwarzschild (Bab 13) di mana g_00 = −(1 − r_s/r) dan g_rr = (1 − r_s/r)⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bentuk diferensial volume (volume form) eksterior secara abstrak.</p>
  <h4>Keterkaitan</h4><p>Mutlak diperlukan untuk menyusun aksi Einstein–Hilbert ∫ √(−g) R d⁴x di Bab 7. <strong>Sumber:</strong> Carroll (2004, Bab 2 &amp; 4); Wald (1984, Bab 2).</p>
  </details>
  <details>
  <summary><h3>E. Kerucut Cahaya dan Struktur Kausal Ruang-Waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan bagaimana perubahan nilai g_μν memiringkan dan menyempitkan kerucut cahaya di dekat benda masif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kemiringan kerucut cahaya lokal dt/dr dari syarat ds² = 0 pada metrik 1+1 sederhana.</p>
  <h4>Poin bahasan</h4><p>Persamaan lintasan cahaya ds² = 0; pembagian masa depan kausal, masa lalu kausal, dan daerah luar kausal; kemiringan kerucut cahaya saat mendekati horizon Schwarzschild.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerucut cahaya (light cone): permukaan batas semua lintasan yang dapat ditempuh cahaya dari satu titik kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gerak radial dalam metrik diagonal g_tt dt² + g_rr dr² = 0, diperoleh kemiringan |dr/dt| = √(−g_tt / g_rr). Prosedur: set dθ = dφ = 0 dan ds² = 0 → selesaikan dr/dt sebagai fungsi koordinat.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruang-waktu Minkowski, |dr/dt| = c (sudut 45° dalam satuan ct). Di dekat benda masif dengan g_tt = −(1 − r_s/r) dan g_rr = (1 − r_s/r)⁻¹, |dr/dt| = c(1 − r_s/r) yang menyempit ke nol saat r → r_s. Latihan: hitung |dr/dt| dalam satuan c pada jarak r = 2 r_s.</p>
  <h4>Batas Cakupan</h4><p>Diagram kausal Kruskal–Szekeres dan diagram Penrose lengkap hanya disinggung di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci memahami mengapa cahaya tidak dapat lepas dari r ≤ r_s pada Bab 13–14. <strong>Sumber:</strong> Carroll (2004, Bab 1 &amp; 5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Koneksi Affine, Turunan Kovarian, dan Transportasi Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa turunan parsial biasa gagal menghasilkan tensor pada ruang-waktu lengkung dan memperkenalkan simbol Christoffel Γ^λ_μν sebagai koreksi geometris.</p>
  <details>
  <summary><h3>A. Mengapa Turunan Parsial Gagal Menjadi Tensor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan munculnya suku turunan kedua transformasi koordinat yang merusak kovariansi ∂_μ V^ν.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi suku anomali dalam transformasi ∂_μ V^ν dan merumuskan syarat agar suatu turunan bersifat kovarian.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai transformasi ∂'_μ V'^ν; kemunculan faktor ∂²x/∂x'² saat koordinat tidak linear; perlunya suku kompensasi linier pada V^ν.</p>
  <h4>Definisi &amp; notasi</h4><p>∂_μ = ∂/∂x^μ: turunan parsial biasa; ∇_μ: turunan kovarian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan biasa berubah dengan tambahan suku tak-tensorial: (∂x'^ν/∂x^ρ)(∂²x^ρ/∂x'^μ∂x'^σ)V'^σ. Prosedur perbaikan: tambahkan koneksi Γ^ν_μλ V^λ sehingga suku non-tensorialnya saling meniadakan secara persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam koordinat polar bidang datar, sebuah vektor konstan V = (1, 0) di Kartesius memiliki komponen (V^r, V^φ) yang berubah-ubah terhadap sudut φ sehingga ∂_φ V^r ≠ 0 walaupun vektor fisiknya konstan! Latihan: sebutkan mengapa turunan parsial skalar ∂_μ f sudah otomatis merupakan tensor (1-form) tanpa butuh simbol Christoffel.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan koneksi pada bundel serat umum (non-metric) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memotivasi definisi simbol Christoffel pada Subbab B. <strong>Sumber:</strong> Carroll (2004, Bab 3).</p>
  </details>
  <details>
  <summary><h3>B. Simbol Christoffel dan Koneksi Levi-Civita</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus unik koneksi tanpa torsi yang kompatibel dengan tensor metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komponen simbol Christoffel Γ^λ_μν dari turunan pertama tensor metrik diagonal sederhana.</p>
  <h4>Poin bahasan</h4><p>Dua syarat koneksi Levi-Civita: (1) bebas torsi (Γ^λ_μν = Γ^λ_νμ); (2) kompatibilitas metrik (∇_λ g_μν = 0); sifat bahwa Γ^λ_μν sendiri bukan tensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Γ^λ_μν: simbol Christoffel jenis kedua (satuan m⁻¹ bila x^μ berdimensi panjang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus baku: Γ^λ_μν = ½·g^λσ·(∂_μ g_σν + ∂_ν g_σμ − ∂_σ g_μν). Prosedur perhitungan: (1) cari semua turunan parsial tak-nol ∂_α g_βγ; (2) masukkan ke rumus untuk setiap indeks λ yang dicari; (3) manfaatkan simetri μ ↔ ν untuk menghemat setengah kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk koordinat polar datar (g_rr = 1, g_φφ = r²), hanya ∂_r g_φφ = 2r yang tak-nol, menghasilkan Γ^r_φφ = −r dan Γ^φ_rφ = Γ^φ_φr = 1/r. Latihan: gunakan rumus yang sama untuk menghitung Γ^θ_φφ pada permukaan bola 2D dengan g_θθ = R² dan g_φφ = R² sin²θ.</p>
  <h4>Batas Cakupan</h4><p>Teori gravitasi bertorsi (Einstein–Cartan) dikecualikan dari buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan penyusun langsung tensor kelengkungan Riemann di Bab 4. <strong>Sumber:</strong> Carroll (2004, Bab 3); Wald (1984, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira Γ^λ_μν adalah tensor karena memiliki tiga indeks; padahal di koordinat normal lokal Γ dapat dibuat nol sekaligus.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Turunan Kovarian pada Vektor, Kovektor, dan Tensor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola tanda tambah (+) untuk indeks atas dan tanda kurang (−) untuk indeks bawah pada operator ∇_μ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan turunan kovarian untuk skalar, vektor kontravarian, kovektor, dan tensor orde dua.</p>
  <h4>Poin bahasan</h4><p>∇_μ φ = ∂_μ φ; ∇_μ V^ν = ∂_μ V^ν + Γ^ν_μλ V^λ; ∇_μ ω_ν = ∂_μ ω_ν − Γ^λ_μν ω_λ; sifat Leibniz dan kompatibilitas ∇_λ g_μν = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>∇_μ: operator turunan kovarian sepanjang arah koordinat x^μ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan umum: setiap indeks atas menambah satu suku +Γ, setiap indeks bawah mengurang satu suku −Γ. Prosedur khusus divergensi: ∇_μ V^μ = (1/√(−g))·∂_μ(√(−g)·V^μ) memakai identitas Γ^μ_μλ = ∂_λ ln √(−g).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam koordinat bola 3D (√g = r² sin θ), rumus divergensi kovarian langsung memulihkan rumus vektor klasik ∇·V = (1/r²)∂_r(r²V^r) + ... tanpa perlu menghitung tiap simbol Christoffel satu per satu. Latihan: tuliskan ekspresi eksplisit untuk ∇_μ T^μν pada tensor energi-momentum kontravarian orde dua.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema keunikan Levi-Civita baris demi baris.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk merumuskan hukum kekekalan kovarian ∇_μ T^μν = 0 di Bab 5 dan 6. <strong>Sumber:</strong> Carroll (2004, Bab 3).</p>
  </details>
  <details>
  <summary><h3>D. Transportasi Paralel dan Makna Geometris Kelengkungan</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan pergeseran vektor menjaga sudut dan panjang lokal sepanjang suatu kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan transportasi paralel dan menjelaskan mengapa vektor berubah arah setelah menempuh lintasan tertutup di permukaan bola.</p>
  <h4>Poin bahasan</h4><p>Definisi turunan sepanjang kurva dx^μ/dλ · ∇_μ V^ν = 0; ketergantungan pada lintasan (path dependence) di ruang lengkung; hubungan pergeseran sudut vektor dengan integral kelengkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>x^μ(λ): kurva terparametrisasi oleh parameter λ; dV^ν/dλ + Γ^ν_μσ (dx^μ/dλ) V^σ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi transportasi paralel: sepanjang lintasan x^μ(λ), komponen vektor berubah agar turunan kovariannya bernilai nol. Prosedur uji kelengkungan: bawa vektor dari kutub utara ke ekuator → geser 90° di ekuator → kembali ke kutub utara; vektor akhir berputar 90° terhadap vektor awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bola berjari-jari R, sudut putar Δα vektor setelah mengitari lintasan segitiga sferis tertutup sebanding dengan luas segitiga dibagi R² (α = A/R²). Latihan: jelaskan secara kualitatif mengapa rotasi vektor pada segitiga kecil di bidang datar selalu bernilai Δα = 0.</p>
  <h4>Batas Cakupan</h4><p>Konsep holonomi grup Lie pada manifold umum masuk bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi geometris utama bagi komutator [∇_μ, ∇_ν] dan tensor Riemann di Bab 4. <strong>Sumber:</strong> Carroll (2004, Bab 3); Misner, Thorne, &amp; Wheeler (1973, Bab 10).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Geodesik dari Transportasi Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa geodesik adalah lintasan lurus tergeneralisasi yang membawa vektor tangennya sendiri secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan geodesik dan menunjukkan bahwa partikel bebas pada ruang datar bergerak dengan kecepatan konstan.</p>
  <h4>Poin bahasan</h4><p>Syarat tangen U^μ = dx^μ/dλ ditransportasikan paralel terhadap dirinya sendiri; parameter affine λ (waktu diri τ untuk partikel bermassa); kaitan langsung simbol Christoffel dengan gaya gravitasi Newtonian.</p>
  <h4>Definisi &amp; notasi</h4><p>U^μ = dx^μ/dτ: empat-kecepatan partikel uji (U_μ U^μ = −c²); τ: waktu diri (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan geodesik: d²x^λ/dλ² + Γ^λ_μν (dx^μ/dλ)(dx^ν/dλ) = 0. Prosedur penggunaan: hitung Γ^λ_μν dari metrik → substitusikan → pecahkan persamaan diferensial orde dua (atau manfaatkan konstanta gerak simetri).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam batas kecepatan rendah dan medan statis lemah, komponen ruang persamaan geodesik menyusut menjadi d²x^i/dt² ≈ −c²·Γ^i_00 = −∂_i Φ, tepat memulihkan hukum gerak Newton a = −∇Φ! Latihan: pada bidang datar koordinat Kartesius di mana Γ^λ_μν = 0, tunjukkan solusi umum persamaan geodesik berupa garis lurus x^λ(τ) = a^λ τ + b^λ.</p>
  <h4>Batas Cakupan</h4><p>Pencarian orbit Schwarzschild menggunakan potensial efektif dibahas penuh pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri koneksi dengan gerak partikel uji dan pembuktian batas Newtonian (Bab 9). <strong>Sumber:</strong> Carroll (2004, Bab 3).</p>
  </details>
  <details>
  <summary><h3>F. Vektor Killing dan Kuantitas Kekal pada Geodesik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan jalan pintas ampuh berbasis simetri metrik untuk memperoleh energi dan momentum sudut kekal tanpa menyelesaikan seluruh persamaan geodesik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi vektor Killing dari komponen metrik yang tidak bergantung koordinat tertentu dan menuliskan kuantitas kekalnya.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara simetri translasi waktu (∂_t g_μν = 0) dengan kekekalan energi; simetri rotasi azimut (∂_φ g_μν = 0) dengan kekekalan momentum sudut; persamaan Killing ∇_μ K_ν + ∇_ν K_μ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>K^μ: vektor Killing; p_μ: empat-momentum partikel uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika komponen metrik g_αβ tidak bergantung pada koordinat x^σ, maka vektor basis K = ∂_σ adalah vektor Killing sehingga p_σ = g_σμ p^μ konstan sepanjang geodesik. Prosedur: inspeksi metrik → cari koordinat siklis (yang absen dari g_μν) → langsung catat p_σ = konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada metrik Schwarzschild, koordinat t dan φ tidak muncul di g_μν, sehingga energi spesifik E = −u_t = (1 − r_s/r)c²(dt/dτ) dan momentum sudut spesifik L = u_φ = r² sin²θ (dφ/dτ) langsung kekal! Latihan: pada bidang datar polar ds² = dr² + r²dφ², tunjukkan kuantitas kekal yang muncul akibat ketiadaan variabel φ.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan secara lengkap aljabar Lie dari seluruh grup Killing ruang simetris maksimal.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung langsung untuk menurunkan potensial efektif Schwarzschild di Bab 15. <strong>Sumber:</strong> Carroll (2004, Bab 3 &amp; 5); Wald (1984, Bab 3).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kelengkungan Ruang-Waktu: Tensor Riemann, Ricci, dan Skalar Ricci</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengemas informasi kelengkungan intrinsik ruang-waktu ke dalam tensor Riemann dan menyusutkannya menjadi tensor Ricci serta skalar Ricci yang muncul dalam persamaan medan Einstein.</p>
  <details>
  <summary><h3>A. Komutator Turunan Kovarian dan Definisi Tensor Riemann</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan cara kerja tensor Riemann sebagai pengukur kegagalan dua turunan kovarian untuk saling bertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis rumus eksplisit tensor Riemann R^ρ_σμν dalam simbol Christoffel serta menjelaskan arti fisiknya lewat transportasi paralel.</p>
  <h4>Poin bahasan</h4><p>Sifat komutator [∇_μ, ∇_ν] V^ρ = R^ρ_σμν V^σ; sifat bahwa R^ρ_σμν adalah tensor murni bebas koordinat; syarat perlu dan cukup ruang datar: R^ρ_σμν = 0 di semua titik.</p>
  <h4>Definisi &amp; notasi</h4><p>R^ρ_σμν: tensor kelengkungan Riemann (dimensi m⁻² dalam koordinat panjang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresi baku: R^ρ_σμν = ∂_μ Γ^ρ_νσ − ∂_ν Γ^ρ_μσ + Γ^ρ_μλ Γ^λ_νσ − Γ^ρ_νλ Γ^λ_μσ. Prosedur evaluasi: hitung di titik normal lokal tempat Γ = 0 tetapi ∂Γ ≠ 0 untuk membuktikan identitas aljabar secara ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Walaupun metrik ruang datar dapat ditulis dalam koordinat bola dengan Γ tak-nol, substitusi ke rumus di atas selalu menghasilkan R^ρ_σμν = 0 persis. Latihan: sebutkan mengapa syarat R^ρ_σμν = 0 tidak dapat diuji hanya dengan melihat apakah Γ^λ_μν = 0 di satu sistem koordinat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara rinci penyusunan tensor Weyl C_μνρσ dalam klasifikasi Petrov.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan tensor Ricci (Subbab C) dan deviasi geodesik (Subbab E). <strong>Sumber:</strong> Carroll (2004, Bab 3); Wald (1984, Bab 3).</p>
  </details>
  <details>
  <summary><h3>B. Simetri Aljabar Tensor Riemann dan Jumlah Komponen Bebas</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa dari 4⁴ = 256 komponen tensor Riemann 4D, hanya 20 komponen yang benar-benar independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan simetri antisimetri dan pertukaran pasangan indeks tensor Riemann R_ρσμν untuk menghitung jumlah komponen bebas di dimensi D.</p>
  <h4>Poin bahasan</h4><p>Empat simetri dasar: antisimetri pasangan pertama (ρ↔σ), antisimetri pasangan kedua (μ↔ν), simetri pertukaran pasangan (ρσ↔μν), dan identitas Bianchi aljabar pertama; rumus D²(D²−1)/12.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ρσμν = g_ρλ R^λ_σμν: tensor Riemann kovarian penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah komponen independen tensor Riemann dalam ruang berdimensi D adalah N_R = D²(D² − 1)/12. Prosedur pemeriksaan: uji nilai N_R pada D = 1, 2, 3, dan 4 untuk memahami lahirnya gravitasi dinamis pada D ≥ 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 1: N_R = 0 (garis tidak punya kelengkungan intrinsik); D = 2: N_R = 1 (kelengkungan Gaussian K tunggal); D = 3: N_R = 6 (sepenuhnya ditentukan Ricci); D = 4: N_R = 20 (10 di Ricci + 10 di tensor Weyl yang membawa gelombang gravitasi bebas di vakum!). Latihan: hitung jumlah komponen independen tensor Riemann dalam ruang berdimensi D = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi Weyl pada teori dimensi ekstra Kaluza–Klein.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa di vakum (R_μν = 0) ruang-waktu 4D tetap bisa melengkung seperti solusi Schwarzschild. <strong>Sumber:</strong> Carroll (2004, Bab 3); Misner, Thorne, &amp; Wheeler (1973, Bab 13).</p>
  </details>
  <details>
  <summary><h3>C. Tensor Ricci dan Skalar Ricci melalui Kontraksi Indeks</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi 20 komponen tensor Riemann menjadi 10 komponen tensor Ricci dan 1 bilangan skalar Ricci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan R_μν dan R dari kontraksi Riemann serta menjelaskan perbedaan arti fisisnya dari kelengkungan penuh.</p>
  <h4>Poin bahasan</h4><p>Kontraksi tunggal R_μν = R^λ_μλν (simetris R_μν = R_νμ); kontraksi penuh R = g^μν R_μν; kenyataan bahwa R_μν = 0 tidak mengharuskan R^ρ_σμν = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>R_μν: tensor Ricci (10 komponen bebas di 4D, dimensi m⁻²); R: skalar kelengkungan Ricci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara geometris, komponen R_00 mengukur perubahan volume bola partikel uji yang jatuh bebas di ruang waktu akibat kehadiran sumber energi-momentum lokal. Prosedur: susun daftar komponen R^λ_μλν tak-nol → jumlahkan indeks kembar λ → kontrakkan dengan g^μν untuk mendapat R.</p>
  <h4>Contoh &amp; latihan</h4><p>Di permukaan bola 2D berjari-jari a, R_θθ = 1, R_φφ = sin²θ, dan skalar Ricci bernilai konstan positif R = 2/a². Latihan: buktikan bahwa pada ruang-waktu berdimensi D = 2 berlaku R_μν = ½ R g_μν sehingga tensor Einstein otomatis nol identik.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan komponen Ricci penuh untuk metrik Schwarzschild diringkas secara operasional di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk membentuk tensor Einstein G_μν = R_μν − ½g_μνR pada Bab 5. <strong>Sumber:</strong> Carroll (2004, Bab 3); Wald (1984, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa di ruang hampa (R_μν = 0) tidak ada gaya gravitasi sama sekali; gaya pasang surut tetap hidup di bagian bebas-jejak (tensor Weyl) dari Riemann.</p>
  </details>
  <details>
  <summary><h3>D. Invarian Kelengkungan Kretschmann sebagai Uji Singularitas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kombinasi kuadratik Riemann yang sepenuhnya bebas dari pilihan koordinat untuk mendeteksi singularitas sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan skalar Kretschmann K = R_αβγδ R^αβγδ untuk memisahkan singularitas koordinat dari singularitas fisik.</p>
  <h4>Poin bahasan</h4><p>Definisi K sebagai skalar positif/non-nol yang tak dapat dibuat lenyap lewat ganti koordinat; perbandingan perilaku K saat r → r_s (berhingga) versus r → 0 (tak hingga).</p>
  <h4>Definisi &amp; notasi</h4><p>K = R_αβγδ R^αβγδ: invarian Kretschmann (dimensi m⁻⁴).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada metrik Schwarzschild, evaluasi langsung memberi K(r) = 12 r_s² / r⁶ = 48 G² M² / (c⁴ r⁶). Prosedur diagnosis singularitas: hitung K(r) pada titik mencurigakan → bila K berhingga, curigai singularitas koordinat; bila K → ∞, konfirmasi singularitas kelengkungan fisik sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Di horizon peristiwa Schwarzschild r = r_s, K(r_s) = 12 / r_s⁴ — nilai yang semakin KECIL untuk lubang hitam yang semakin besar! Untuk lubang hitam supermasif M = 10⁸ M☉, gaya pasang surut di horizon jauh lebih lembut daripada di horizon lubang hitam bermassa bintang. Latihan: hitung rasio K(r_s) antara lubang hitam 10 M☉ dan lubang hitam 10⁶ M☉.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan ketidakmungkinan perpanjangan metrik kontinu di r = 0 secara analitik (hasil Sbierski).</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti utama pemisahan r = r_s dan r = 0 pada Bab 14. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Deviasi Geodesik dan Gaya Pasang Surut</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tensor Riemann secara langsung dengan percepatan relatif dua benda jatuh bebas berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan komponen R^i_0j0 sebagai tensor gaya pasang surut gravitasi Newtonian dalam batas medan lemah.</p>
  <h4>Poin bahasan</h4><p>Gerak relatif vektor pemisah S^μ antara dua geodesik berdekatan; interpretasi fisik efek regangan radial dan kompresi tangensial (spaghetifikasi); keterkaitan langsung dengan batas tensor kelengkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>S^μ: vektor pemisah infinitesimal antar dua geodesik tetangga; D²S^μ/dτ²: percepatan relatif kovarian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan deviasi geodesik (konvensi Carroll 2004): D²S^μ/dτ² = R^μ_νρσ U^ν U^ρ S^σ. Dalam batas Newtonian di dekat massa M (dengan R^i_0j0 ≈ +(1/c²)·∂²Φ/(∂x^i∂x^j) sesuai definisi Bab 4A), sifat antisimetri dua indeks terakhir memberi R^i_00j = −R^i_0j0 ≈ −(1/c²)·∂²Φ/(∂x^i∂x^j), sehingga untuk U^0 ≈ c diperoleh D²S^i/dτ² = R^i_00j (c²) S^j ≈ −(∂²Φ/∂x^i∂x^j)S^j. Prosedur: evaluasi turunan kedua potensial Φ = −GM/r sepanjang sumbu radial dan tangensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk benda jatuh radial ke massa M, regangan pasang surut radial adalah a_r ≈ +(2GM/r³)Δr, sedangkan himpitan tangensial adalah a_θ ≈ −(GM/r³)Δx_θ; jumlah jejaknya nol (2 − 1 − 1 = 0) sesuai kondisi vakum R_00 = 0! Latihan: hitung rasio besar percepatan pasang surut pada jarak r dan 2r dari sebuah planet bermassa M.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan secara rinci persamaan Raychaudhuri untuk kongruensi geodesik penuh.</p>
  <h4>Keterkaitan</h4><p>Memberikan arti laboratorium langsung atas tensor Riemann dan melandasi batas medan lemah di Bab 9. <strong>Sumber:</strong> Carroll (2004, Bab 3); Misner, Thorne, &amp; Wheeler (1973, Bab 1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Identitas Bianchi dan Konstruksi Tensor Einstein G_μν</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ringkas mengapa tensor Ricci saja tidak cukup untuk persamaan medan Einstein dan bagaimana identitas Bianchi melahirkan kombinasi unik G_μν = R_μν − ½g_μνR.</p>
  <details>
  <summary><h3>A. Identitas Bianchi Kedua dan Kontraksinya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sifat diferensial intrinsik tensor Riemann yang otomatis berlaku di setiap ruang-waktu metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis bentuk identitas Bianchi kedua dan melakukan kontraksi indeks ganda untuk memperoleh divergensi tensor Einstein.</p>
  <h4>Poin bahasan</h4><p>Bentuk siklis ∇_[λ R_ρσ]μν = 0; pembuktian cepat di titik koordinat normal lokal (Γ = 0); proses kontraksi dua kali berturut-turut dengan g^λρ dan g^μσ.</p>
  <h4>Definisi &amp; notasi</h4><p>∇_λ R_ρσμν + ∇_ρ R_σλμν + ∇_σ R_λρμν = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontraksi ganda menghasilkan 2·∇^μ R_μν − ∇_ν R = 0, yang langsung dapat ditulis ulang sebagai ∇^μ(R_μν − ½g_μνR) = 0. Prosedur: manfaatkan kompatibilitas metrik ∇^μ g_μν = 0 agar g_μν bebas masuk-keluar tanda turunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat ∇^μ G_μν = 0 adalah identitas geometris murni—bukan hukum fisika tambahan—sama halnya dengan identitas divergensi medan elektromagnetik ∇·(∇×B) = 0. Latihan: tunjukkan mengapa konstanta tambahan Λg_μν juga memiliki divergensi kovarian nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas identitas Bianchi dalam bahasa bentuk diferensial eksterior Cartan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan logis tunggal di balik koreksi Einstein pada 25 November 1915 (Bab 1D). <strong>Sumber:</strong> Carroll (2004, Bab 3–4); Wald (1984, Bab 3).</p>
  </details>
  <details>
  <summary><h3>B. Definisi Tensor Einstein dan Sifat Konservasi Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tensor Einstein G_μν sebagai sisi kiri resmi persamaan medan dan menjamin kecocokannya dengan hukum kekekalan energi-momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis G_μν, menghitung jejaknya G = g^μν G_μν dalam dimensi D, dan menjelaskan keharusan G_μν berdivergensi nol.</p>
  <h4>Poin bahasan</h4><p>Definisi G_μν = R_μν − ½g_μνR; sifat simetri (10 komponen bebas); arti jejak G = (1 − D/2)R; implikasi langsung G_μν = κT_μν → ∇^μ T_μν = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>G_μν: tensor Einstein (dimensi m⁻²); G = g^μν G_μν: jejak tensor Einstein.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam ruang-waktu 4D, kontraksi dengan g^μν memberi G = R − ½(4)R = −R. Prosedur pembalikan persamaan medan (tanpa Λ): G_μν = κT_μν ↔ R_μν = κ(T_μν − ½g_μνT). Gunakan bentuk ini saat ingin membaca kelengkungan Ricci langsung dari materi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam vakum (T_μν = 0), persamaan medan menyusut menjadi G_μν = 0 → −R = 0 → R = 0 → R_μν = 0 (tensor Ricci nol). Latihan: hitung nilai koefisien jejak G/R pada ruang-waktu berdimensi D = 3 dan D = 5.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh suku konstanta kosmologis Λ pada pembalikan jejak dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri murni dengan sumber fisis T_μν di Bab 6. <strong>Sumber:</strong> Carroll (2004, Bab 4); Einstein (1915, Sitzungsber. 844–847).</p>
  </details>
  <details>
  <summary><h3>C. Teorema Lovelock: Keunikan Tensor Einstein di 4 Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan mengapa tidak ada suku kelengkungan orde lebih tinggi di sisi kiri persamaan medan Einstein standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan syarat teorema Lovelock yang menjamin hanya G_μν dan Λg_μν yang dapat membentuk sisi kiri persamaan medan 4D.</p>
  <h4>Poin bahasan</h4><p>Syarat: (1) simetris; (2) berdivergensi nol; (3) hanya memuat paling banyak turunan kedua metrik g_μν; hasil menakjubkan bahwa di D = 4 kombinasi linear paling umum hanyalah a·G_μν + b·g_μν.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Lovelock (1971): teorema keunikan tensor divergensi nol orde kedua dari metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk paling umum sisi kiri di 4D yang memenuhi ketiga syarat Lovelock adalah E_μν = G_μν + Λg_μν. Prosedur verifikasi: bila suatu teori alternatif menambahkan R² atau R_μνR^μν di 4D, persamaan geraknya pasti memuat turunan ketiga atau keempat metrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Keunikan ini menjelaskan mengapa menambahkan konstanta kosmologis Λ pada tahun 1917 tidak melanggar struktur logis relativitas umum—suatu kemungkinan yang sempat terlewat pada paragraf penutup makalah Einstein 1915. Latihan: sebutkan syarat mana dari teorema Lovelock yang dilanggar oleh teori gravitasi f(R).</p>
  <h4>Batas Cakupan</h4><p>Teori gravitasi Gauss–Bonnet di dimensi D lebih dari 4 berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teori untuk konstanta kosmologis Λ pada Bab 10. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
  <details>
  <summary><h3>D. Arti Fisis ∇^μ T_μν = 0: Konservasi Lokal vs Global</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hukum kekekalan energi-momentum lokal di ruang-waktu lengkung dari kekekalan energi global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa persamaan ∇^μ T_μν = 0 hanya menjamin kekekalan energi lokal di bingkai inersia kecil, bukan integral global seluruh alam semesta.</p>
  <h4>Poin bahasan</h4><p>Kehadiran suku simbol Christoffel Γ^μ_μλ T^λν + Γ^ν_μλ T^μλ sebagai pertukaran energi-momentum dengan medan gravitasi; pergeseran merah foton kosmologis yang menurunkan energi radiasi tanpa melanggar ∇^μ T_μν = 0; ketiadaan tensor densitas energi gravitasi lokal sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>∇^μ T_μν = ∂_μ T^μν + Γ^μ_μλ T^λν + Γ^ν_μλ T^μλ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena suku Γ tidak bisa ditulis sebagai divergensi parsial murni tensor kovarian, teorema Gauss gagal menghasilkan satu angka energi gravitasi global konstan pada ruang-waktu dinamis umum. Prosedur: selalu nyatakan kekekalan energi global hanya pada ruang-waktu asimtotik datar atau memiliki vektor Killing waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada alam semesta mengembang FLRW, energi total foton CMB menurun seiring faktor skala a⁻¹ karena tekanan radiasi melakukan kerja terhadap ruang yang mengembang—sementara ∇^μ T_μν = 0 tetap berlaku persis! Latihan: jelaskan mengapa upaya Einstein pada 1915 menulis energi medan gravitasi sebagai tensor lokal akhirnya digantikan oleh konsep pseudo-tensor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas formalisme massa ADM maupun energi Bondi di asimtotik nol.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskusi tensor energi-momentum pada Bab 6 dan konstanta kosmologis pada Bab 10. <strong>Sumber:</strong> Carroll (2004, Bab 4); Classics Review (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengira ∇^μ T_μν = 0 berarti energi total alam semesta selalu tetap; itu hanya berlaku bila ada vektor Killing bak-waktu.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Simetri Persamaan: 10 Persamaan, 6 Independen, 4 Kebebasan Koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penghitungan derajat kebebasan sistem persamaan medan Einstein akibat identitas Bianchi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa 10 komponen persamaan medan Einstein sejatinya hanya memberikan 6 kendala independen untuk menentukan 10 komponen g_μν.</p>
  <h4>Poin bahasan</h4><p>10 persamaan G_μν = κT_μν dikurangi 4 identitas diferensial Bianchi (∇^μ G_μν = 0) menyisakan 6 persamaan dinamis sejati; 4 sisa kebebasan metrik bertepatan tepat dengan 4 kebebasan pemilihan koordinat x^μ → x'^μ(x).</p>
  <h4>Definisi &amp; notasi</h4><p>Kebebasan gauge/difeomorfisme: invariansi hukum fisika di bawah transformasi koordinat mulus 4D.</p>
  <h4>Rumus &amp; prosedur</h4><p>10 komponen metrik − 4 kondisi pilihan koordinat = 6 komponen fisik → cocok tepat dengan 6 persamaan independen! Prosedur: dalam menyelesaikan persamaan Einstein secara praktis, selalu terapkan kondisi koordinat (gauge) seperti koordinat harmonik atau koordinat Schwarzschild.</p>
  <h4>Contoh &amp; latihan</h4><p>Sisa 4 kebebasan koordinat inilah yang membuat dua solusi metrik yang tampak sangat berbeda (misalnya Schwarzschild standar vs Eddington–Finkelstein) dapat mewakili ruang-waktu fisik yang sama persis. Latihan: sebutkan mengapa 4 identitas Bianchi tidak boleh dianggap kebetulan matematis melainkan konsekuensi simetri difeomorfisme.</p>
  <h4>Batas Cakupan</h4><p>Analisis masalah Cauchy (nilai awal ADM 3+1) tidak dibahas secara mendalam di buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi pemilihan koordinat sebelum menurunkan solusi Schwarzschild di Bab 13. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tensor Energi-Momentum T_μν sebagai Sumber Gravitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah isi sisi kanan persamaan medan Einstein—tensor energi-momentum T_μν—yang menyatakan bahwa bukan hanya massa, melainkan juga energi, momentum, tekanan, dan tegangan geser turut membengkokkan ruang-waktu.</p>
  <details>
  <summary><h3>A. Definisi Operasional Komponen T^μν</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan setiap blok matriks 4×4 dari tensor energi-momentum sebagai rapat dan fluks empat-momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan arti fisis T^00, T^0i, T^i0, dan T^ij dalam satuan energi per volume (J/m³ atau Pa).</p>
  <h4>Poin bahasan</h4><p>T^00: rapat energi total (termasuk massa diam ρc²); T^0i/c: rapat momentum; c·T^0i: fluks energi; T^ij: fluks momentum ke arah i melintasi bidang tegak lurus j (tekanan di diagonal, tegangan geser di luar diagonal).</p>
  <h4>Definisi &amp; notasi</h4><p>T^μν: tensor simetris (T^μν = T^νμ) berdimensi energi/volume (J/m³ = N/m² = Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam bingkai inersia lokal, T^μν dapat dibaca sebagai matriks blok: [[ε, S_x/c, S_y/c, S_z/c], [S_x/c, σ_xx, σ_xy, σ_xz], ...]. Prosedur: pastikan kesetaraan satuan seluruh komponen dengan mengalikan komponen waktu memakai faktor c bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk energi diam materi berkerapatan massa ρ = 1000 kg/m³ (air), T^00 = ρc² ≈ 9×10¹⁹ J/m³—jauh melampaui tekanan atmosfer 10⁵ Pa sehingga di Bumi tekanan hampir tak menyumbang gravitasi dibanding massa. Latihan: sebutkan jenis objek astrofisika tempat tekanan P memiliki orde besar yang sebanding dengan rapat energi ρc².</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konstruksi tensor Belinfante–Rosenfeld untuk medan spin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan fluida sempurna (Subbab C) dan kondisi energi (Bab 11). <strong>Sumber:</strong> Carroll (2004, Bab 1 &amp; 4); Misner, Thorne, &amp; Wheeler (1973, Bab 5).</p>
  </details>
  <details>
  <summary><h3>B. Debu (Dust) dan Fluida Tanpa Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan model sumber materi paling sederhana dalam kosmologi dan keruntuhan gravitasi ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan tensor energi-momentum debu T^μν = ρ U^μ U^ν dan menunjukkan konsistensinya dengan gerak geodesik.</p>
  <h4>Poin bahasan</h4><p>Model partikel tak berinteraksi dengan tekanan P = 0; bentuk kovarian T^μν = ρ U^μ U^ν; bukti bahwa ∇_μ T^μν = 0 otomatis menghasilkan kontinuitas massa dan persamaan geodesik.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ: rapat massa kerangka diam (kg/m³); U^μ: empat-kecepatan fluida (U_μ U^μ = −c²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam kerangka diam fluida (U^μ = (c, 0, 0, 0)), hanya komponen T^00 = ρc² yang tak-nol. Prosedur: ekspansikan ∇_μ(ρU^μ U^ν) = 0 menjadi U^ν ∇_μ(ρU^μ) + ρ U^μ ∇_μ U^ν = 0, lalu proyeksikan sejajar dan tegak lurus U^μ.</p>
  <h4>Contoh &amp; latihan</h4><p>Materi gelap dingin dan gugus galaksi pada skala kosmologis besar dimodelkan dengan baik sebagai debu bertekanan nol (w = P/(ρc²) = 0). Latihan: hitung nilai jejak T = g_μν T^μν untuk debu bermassa rapat ρ dalam tanda metrik (−,+,+,+).</p>
  <h4>Batas Cakupan</h4><p>Model keruntuhan bola debu Oppenheimer–Snyder hanya disinggung sebagai catatan penutup Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal sebelum menambahkan tekanan pada Subbab C. <strong>Sumber:</strong> Carroll (2004, Bab 1 &amp; 4).</p>
  </details>
  <details>
  <summary><h3>C. Fluida Sempurna (Perfect Fluid) dan Peran Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan model sumber paling penting dalam relativitas umum—digunakan mulai dari bintang neutron hingga kosmologi alam semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis rumus kovarian fluida sempurna serta menjelaskan mengapa tekanan P ikut memperbesar tarikan gravitasi.</p>
  <h4>Poin bahasan</h4><p>Tidak adanya viskositas dan konduksi panas; bentuk kovarian T^μν = (ρ + P/c²)U^μ U^ν + P g^μν; parameter persamaan keadaan w = P/(ρc²); pengaruh positif P pada suku aktif (ρ + 3P/c²).</p>
  <h4>Definisi &amp; notasi</h4><p>P: tekanan isotropik (Pa); ε = ρc²: rapat energi (J/m³); w = P/ε: parameter persamaan keadaan tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di kerangka diam fluida lokal, T^μν = diag(ε, P, P, P), dan jejaknya adalah T = g_μν T^μν = −ε + 3P. Prosedur: masukkan ke persamaan medan balik R_00 = (8πG/c⁴)(T_00 − ½g_00T) untuk melihat bahwa rapat massa gravitasi aktif adalah ε + 3P.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam bintang neutron atau inti bintang masif, tekanan P tidak menolong menahan gravitasi secara tak terbatas; justru semakin tinggi tekanan, semakin besar suku sumber (ρ + 3P/c²) yang memperkuat keruntuhan! Latihan: evaluasi nilai jejak T = −ε + 3P untuk gas foton ultra-relativistik dengan w = 1/3.</p>
  <h4>Batas Cakupan</h4><p>Fluida kental (Navier–Stokes relativistik) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada pembahasan kondisi energi (Bab 11) dan konstanta kosmologis w = −1 (Bab 10). <strong>Sumber:</strong> Carroll (2004, Bab 1 &amp; 4); Wald (1984, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan positif dalam relativitas umum hanya bekerja mendorong keluar melawan gravitasi seperti di fisika Newton; di dalam persamaan Einstein tekanan ikut bertindak sebagai sumber gravitasi.</p>
  </details>
  <details>
  <summary><h3>D. Tensor Energi-Momentum Elektromagnetik dan Sifat Bebas Jejak</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa radiasi cahaya murni memiliki energi, momentum, dan membengkokkan ruang-waktu meski bermassa diam nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan bentuk T_μν untuk medan elektromagnetik dan membuktikan sifat bebas jejaknya (T = 0) di 4 dimensi.</p>
  <h4>Poin bahasan</h4><p>Rumus T_μν = (1/μ₀)(F_μα F_ν^α − ¼ g_μν F_αβ F^αβ); pembuktian T = g^μν T_μν = 0 khusus di D = 4; keselarasan dengan w = 1/3 untuk gas radiasi isotropik.</p>
  <h4>Definisi &amp; notasi</h4><p>F_μν: tensor medan elektromagnetik antisimetris; μ₀: permeabilitas vakum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontraksi dengan g^μν menghasilkan T = (1/μ₀)(F_αβ F^αβ − (D/4)F_αβ F^αβ), yang tepat lenyap ketika D = 4. Prosedur implikasi: substitusi T = 0 ke persamaan Einstein menghasilkan R = 0 langsung bagi ruang-waktu radiasi murni (seperti Reissner–Nordström).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiadaan jejak inilah yang membuat Einstein pada 11 November 1915 sempat berharap seluruh materi alam semesta bersifat elektromagnetik agar R_μν = κT_μν dapat dipertahankan sebelum menambahkan suku −½g_μνR dua minggu kemudian. Latihan: hitung nilai rapat energi T_00 bagi medan listrik murni E dan medan magnetik murni B.</p>
  <h4>Batas Cakupan</h4><p>Solusi lubang hitam bermuatan listrik Reissner–Nordström tidak dibahas rinci (hanya rujukan silang).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sejarah revisi 11 → 25 November 1915 pada Bab 1D. <strong>Sumber:</strong> Carroll (2004, Bab 1 &amp; 4); Einstein (1915, Sitzungsber. 799 &amp; 844).</p>
  </details>
  <details>
  <summary><h3>E. Medan Skalar dan Energi Vakum Efektif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tensor energi-momentum dari sebuah medan skalar φ sebagai jembatan menuju pemahaman energi gelap dan inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis T_μν medan skalar kanonik dan mengenali kondisi kapan medan skalar berperilaku menyerupai konstanta kosmologis.</p>
  <h4>Poin bahasan</h4><p>Lagrangian L = −½g^αβ ∂_αφ ∂_βφ − V(φ); dominasi potensial V(φ) saat ∂_μφ ≈ 0 (slow roll) yang menghasilkan T_μν ≈ −V(φ)·g_μν; persamaan keadaan w = −1.</p>
  <h4>Definisi &amp; notasi</h4><p>φ: medan skalar; V(φ): kerapatan energi potensial (J/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tensor energi-momentum medan skalar: T_μν = ∂_μφ ∂_νφ − g_μν(½g^αβ ∂_αφ ∂_βφ + V(φ)). Prosedur batas vakum: set ∂_μφ = 0 → T_μν = −V₀·g_μν → setara tekanan negatif P = −ε = −V₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tekanan negatif P = −ε, sumber gravitasi aktif menjadi ε + 3P = −2ε (bernilai negatif!), yang menghasilkan efek gravitasi tolak atau percepatan ekspansi kosmos. Latihan: untuk medan skalar homogen φ = φ(t), tuliskan ekspresi rapat energi ε dan tekanan P dalam suku ½φ̇² dan V(φ).</p>
  <h4>Batas Cakupan</h4><p>Teori inflasi kosmik kuantum lengkap tidak dibahas di dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung konseptual paling langsung ke konstanta kosmologis Λ (Bab 10). <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 8).</p>
  </details>
  <details>
  <summary><h3>F. Sumber Vakum vs Sumber Materi dan Syarat Batas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan solusi vakum (T_μν = 0 di luar bintang) dari solusi interior (T_μν ≠ 0 di dalam bintang) beserta syarat penyambungannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan bagaimana persamaan medan berlaku secara lokal sehingga T_μν = 0 di ruang luar bintang tetap menghasilkan medan gravitasi kuat.</p>
  <h4>Poin bahasan</h4><p>Sifat lokal persamaan Einstein; ruang hampa eksterior bintang (R_μν = 0 namun R^ρ_σμν ≠ 0); syarat kontinuitas metrik di permukaan r = R.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi vakum: ruang-waktu dengan T_μν = 0 di domain tinjauan; solusi interior: domain tempat T_μν ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk benda bulat bermassa M berjari-jari R, ruang dibagi menjadi interior (r ≤ R, T_μν ≠ 0) dan eksterior (r lebih dari R, T_μν = 0) yang disambungkan mulus di r = R. Prosedur: selesaikan R_μν = 0 di luar bintang → tentukan konstanta integrasi dari pencocokan massa total M (atau batas Newtonian).</p>
  <h4>Contoh &amp; latihan</h4><p>Massa Bumi tetap menarik bulan dan satelit melalui ruang hampa yang memiliki T_μν = 0; peran T_μν berada di dalam Bumi untuk menetapkan nilai konstanta M pada solusi eksterior. Latihan: sebutkan mengapa suatu ruang kosong tanpa massa di mana pun tetap dapat memiliki gelombang gravitasi merambat melaluinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan syarat sambung Israel junction conditions secara formal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka pembatas solusi vakum Schwarzschild (Bab 12–13). <strong>Sumber:</strong> Carroll (2004, Bab 4–5); Schwarzschild (1916).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Variasional dan Aksi Einstein–Hilbert Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan medan Einstein secara elegan dari prinsip aksi stasioner (variasi terhadap metrik invers g^μν) mengikuti jalur yang diperkenalkan David Hilbert pada 1915.</p>
  <details>
  <summary><h3>A. Prinsip Aksi Stasioner untuk Medan Fisika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani prinsip Hamilton dari mekanika partikel menuju aksi ruang-waktu bagi medan gravitasi dan materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan memvariasikan koordinat q(t) pada mekanika klasik terhadap memvariasikan medan metrik g^μν(x) di seluruh ruang-waktu.</p>
  <h4>Poin bahasan</h4><p>Struktur aksi S = ∫ d⁴x √(−g) L; sifat kovarian densitas Lagrangian √(−g)L; syarat batas variasi δg^μν = 0 di batas wilayah integrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>S: aksi (satuan J·s); L: rapat Lagrangian skalar (J/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip aksi menuntut δS = 0 untuk setiap variasi infinitesimal δg^μν yang lenyap di batas. Prosedur: tulis aksi invarian → hitung δS → faktorkan δg^μν setelah integrasi parsial → samakan koefisien di dalam integral dengan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak seperti elektromagnetik yang memakai potensial vektor A_μ sebagai variabel dinamis, dalam relativitas umum variabel dinamis utamanya adalah tensor metrik ruang-waktu itu sendiri. Latihan: sebutkan mengapa L harus berupa skalar murni tanpa indeks bebas agar aksi S bersifat invarian koordinat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kuantisasi lintasan integral (path integral) gravitasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bentuk aksi Einstein–Hilbert pada Subbab B. <strong>Sumber:</strong> Carroll (2004, Bab 4); Hilbert (1915/1916).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Aksi Einstein–Hilbert dan Suku Kosmologis</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa skalar Ricci R adalah pilihan paling sederhana untuk Lagrangian gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan aksi total S = S_EH + S_m lengkap dengan konstanta kosmologis Λ dan memeriksa satuan SI tiap sukunya.</p>
  <h4>Poin bahasan</h4><p>Aksi Einstein–Hilbert S_EH = (c⁴/(16πG)) ∫ d⁴x √(−g) (R − 2Λ); keharusan konstanta c⁴/(16πG) agar cocok dengan batas Poisson; pemisahan dari aksi materi S_m.</p>
  <h4>Definisi &amp; notasi</h4><p>S_EH: aksi Einstein–Hilbert; Λ: konstanta kosmologis (satuan m⁻²); S_m: aksi materi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dimensi: [R] = m⁻², [d⁴x] = m⁴ (dengan x⁰ = ct), sehingga [∫√(−g)R d⁴x] = m²; dikalikan [c⁴/(16πG)] = N = J/m menghasilkan J·m (dibagi c memberi J·s, satuan aksi). Prosedur: pastikan koefisien suku Λ bernilai −2Λ agar kelak keluar +Λg_μν di sisi kiri persamaan medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tanda mostly plus (−,+,+,+), tanda koefisien di depan R harus positif agar batas energi kinetik gelombang gravitasi positif. Latihan: cek dimensi dari kombinasi c³/(16πG) bila waktu terpisah dt dan d³x dipakai alih-alih d⁴x = c dt d³x.</p>
  <h4>Batas Cakupan</h4><p>Aksi f(R) atau suku kuadratik Weyl tidak dimasukkan ke dalam aksi standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan langsung untuk proses variasi δS pada Subbab C–D. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
  <details>
  <summary><h3>C. Tiga Suku Variasi: δ√(−g), g^μνδR_μν, dan R_μνδg^μν</h3></summary>
  <p><strong>Catatan:</strong> Memecah variasi aksi Einstein–Hilbert menjadi tiga bagian sederhana dan menunjukkan peran identitas Palatini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan identitas Jacobi untuk δ√(−g) dan menjelaskan mengapa suku g^μν δR_μν tereduksi menjadi suku batas.</p>
  <h4>Poin bahasan</h4><p>Variasi determinan δ√(−g) = −½√(−g) g_μν δg^μν; variasi R_μν lewat identitas Palatini δR_μν = ∇_λ(δΓ^λ_νμ) − ∇_ν(δΓ^λ_λμ); penggunaan teorema Stokes pada divergensi total.</p>
  <h4>Definisi &amp; notasi</h4><p>δΓ^λ_μν: selisih dua koneksi (merupakan tensor sejati!).</p>
  <h4>Rumus &amp; prosedur</h4><p>δS_EH = (c⁴/(16πG)) ∫ d⁴x √(−g) [ (R_μν − ½g_μνR + Λg_μν) δg^μν + g^μν δR_μν ]. Prosedur: reduksi suku kedua memakai ∇_λ g^μν = 0 menjadi ∇_λ V^λ (suku batas) sehingga tidak memengaruhi persamaan gerak di dalam domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena δS menghasilkan persis kombinasi (R_μν − ½g_μνR + Λg_μν) sebagai koefisien δg^μν, penurunan Hilbert otomatis menjamin persamaan Einstein memiliki divergensi nol! Latihan: sebutkan mengapa δΓ^λ_μν bersifat tensor meskipun Γ^λ_μν sendiri bukan tensor.</p>
  <h4>Batas Cakupan</h4><p>Suku batas Gibbons–Hawking–York (GHY) untuk ruang-waktu berbatas tak-nol hanya disinggung sebagai catatan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Digabung langsung dengan variasi aksi materi S_m pada Subbab D. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
  <details>
  <summary><h3>D. Definisi Tensor Energi-Momentum Variasional (Hilbert)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan hubungan erat antara variasi aksi materi terhadap metrik dan munculnya T_μν di sisi kanan persamaan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi Hilbert T_μν = (−2/√(−g)) δS_m/δg^μν dan menerapkan rumus ini pada konstanta kosmologis atau medan skalar.</p>
  <h4>Poin bahasan</h4><p>Keunggulan definisi Hilbert yang otomatis simetris (T_μν = T_νμ) dibanding tensor kanonik Noether; penggabungan δS_EH + δS_m = 0 yang langsung melahirkan G_μν + Λg_μν = (8πG/c⁴)T_μν.</p>
  <h4>Definisi &amp; notasi</h4><p>T_μν = −(2/√(−g)) · (δS_m / δg^μν).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari δS_EH + δS_m = 0: (c⁴/(16πG))(G_μν + Λg_μν) − ½ T_μν = 0 → kalikan kedua ruas dengan 16πG/c⁴ → G_μν + Λg_μν = (8πG/c⁴)T_μν. Prosedur: uji definisi dengan memasukkan Lagrangian skalar V(φ) tanpa turunan untuk mendapat T_μν = −V(φ)g_μν.</p>
  <h4>Contoh &amp; latihan</h4><p>Aksi konstanta kosmologis setara dengan aksi vakum bermuatan energi konstan ε_Λ = c⁴Λ/(8πG) yang memiliki tekanan negatif P_Λ = −ε_Λ. Latihan: gunakan aturan rantai untuk memeriksa perubahan tanda bila variasi dilakukan terhadap δg_μν alih-alih δg^μν.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara detail perbandingan panjang terhadap tensor energi-momentum kanonik Noether.</p>
  <h4>Keterkaitan</h4><p>Menutup penurunan formal persamaan medan Einstein sebelum bedah penuh di Bab 8. <strong>Sumber:</strong> Carroll (2004, Bab 4).</p>
  </details>
  <details>
  <summary><h3>E. Invariansi Difeomorfisme sebagai Sumber Identitas Bianchi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara elegan bahwa invariansi aksi Einstein–Hilbert di bawah pergeseran koordinat otomatis menghasilkan ∇^μ G_μν = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kaitan teorema Noether kedua (simetri lokal) dengan hukum kekekalan energi-momentum kovarian.</p>
  <h4>Poin bahasan</h4><p>Transformasi infinitesimal x^μ → x^μ + ξ^μ yang menginduksi δg_μν = ∇_μ ξ_ν + ∇_ν ξ_μ; integrasi parsial δS_EH = 0 menghasilkan ∇^μ G_μν = 0; analogi dengan invariansi gauge Maxwell → ∂_μ J^μ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>ξ^μ: medan vektor pembangkit transformasi koordinat infinitesimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi δg^μν = −(∇^μ ξ^ν + ∇^ν ξ^μ) ke δS_EH = 0 → integrasi parsial → ∫ √(−g) ξ^ν (∇^μ G_μν) d⁴x = 0 untuk setiap ξ^ν → ∇^μ G_μν = 0. Prosedur yang sama diterapkan pada S_m memberikan ∇^μ T_μν = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagaimana simetri gauge elektromagnetik menjamin konservasi muatan listrik, simetri difeomorfisme ruang-waktu menjamin konservasi energi-momentum materi. Latihan: sebutkan syarat pada ξ^μ di batas domain integrasi agar suku batas dapat dihilangkan.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal ruang-waktu berbatas atau simetri asimtotik BMS tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang geometris Bab 5 dengan sudut pandang aksi Bab 7. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Persamaan Medan Einstein: Struktur, Tanda Konvensi, dan Arti Fisis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh bentuk baku G_μν + Λg_μν = (8πG/c⁴)T_μν sebagai persamaan diferensial parsial hiperbolik non-linear yang menyatukan seluruh gravitasi klasik.</p>
  <details>
  <summary><h3>A. Anatomi Sisi Kiri dan Sisi Kanan Persamaan Medan</h3></summary>
  <p><strong>Catatan:</strong> Menelaah arti setiap simbol, satuan, dan skala numerik konstanta kopling Einstein κ = 8πG/c⁴.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai numerik κ dalam satuan SI dan menjelaskan mengapa ruang-waktu bersifat sangat kaku terhadap kelengkungan.</p>
  <h4>Poin bahasan</h4><p>Arti geometris G_μν + Λg_μν (m⁻²); nilai amat kecil κ = 8πG/c⁴ ≈ 2,076×10⁻⁴³ N⁻¹ (atau m/J); konsekuensi bahwa diperlukan massa/energi amat raksasa untuk membengkokkan ruang secara nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>κ = 8πG/c⁴ ≈ 2,076×10⁻⁴³ m/J (atau s²·kg⁻¹·m⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>G_μν + Λg_μν = (8πG/c⁴)·T_μν. Prosedur membaca orde besar: untuk mendapatkan kelengkungan G ≈ 1 m⁻², dibutuhkan rapat energi T ≈ 5×10⁴² J/m³ (setara massa ~5×10²⁵ kg per meter kubik!).</p>
  <h4>Contoh &amp; latihan</h4><p>Kekakuan luar biasa ruang-waktu inilah yang membuat gelombang gravitasi dari tabrakan lubang hitam berjarak ratusan Mpc hanya mengubah panjang lengan 4 km LIGO sebesar orde 10⁻¹⁸ m. Latihan: verifikasi angka κ = 8πG/c⁴ memakai G = 6,6743×10⁻¹¹ dan c = 2,9979×10⁸ dalam satuan SI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstanta kopling dimensi tinggi D ≠ 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan angka praktis saat menghitung kelengkungan bintang dan kosmologi (Bab 10 dan 13). <strong>Sumber:</strong> Carroll (2004, Bab 4); Einstein (1915, Sitzungsber. 844–847).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Trace-Reversed dan Hubungan Langsung ke Tensor Ricci</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan medan ke bentuk yang lebih ringkas saat mencari solusi materi atau vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk trace-reversed R_μν = (8πG/c⁴)(T_μν − ½g_μνT) + Λg_μν dari bentuk standar.</p>
  <h4>Poin bahasan</h4><p>Pengambilan jejak G + 4Λ = κT → −R + 4Λ = κT → R = 4Λ − κT; substitusi balik untuk menghilangkan R dari sisi kiri; kegunaan khusus saat menyelesaikan ruang vakum (T_μν = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>T = g^μν T_μν: jejak tensor energi-momentum.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_μν = κ·(T_μν − ½g_μνT) + Λg_μν. Prosedur: di ruang vakum murni (T_μν = 0, Λ = 0), cukup selesaikan R_μν = 0; bila ada Λ, ruang vakum memenuhi R_μν = Λg_μν (ruang Einstein).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fluida sempurna bertekanan P dan rapat energi ε, bentuk trace-reversed langsung memperlihatkan R_00 = (4πG/c⁴)(ε + 3P) − Λ, menunjukkan peran P dan Λ secara transparan! Latihan: turunkan persamaan trace-reversed yang setara di ruang-waktu berdimensi D = 5.</p>
  <h4>Batas Cakupan</h4><p>Bentuk komponen per indeks dalam koordinat bola dikerjakan spesifik pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam penurunan batas Poisson Newtonian (Bab 9) dan kondisi energi kuat (Bab 11). <strong>Sumber:</strong> Carroll (2004, Bab 4).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Persamaan Medan Bersifat Non-Linear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber matematika dan fisika dari kerumitan superposisi pada relativitas umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mengapa dua solusi persamaan Einstein tidak dapat dijumlahkan begitu saja seperti pada listrik–magnet.</p>
  <h4>Poin bahasan</h4><p>Kehadiran produk Γ·Γ dan g^μν·∂g di dalam R_μν; arti fisik bahwa medan gravitasi membawa energi dan menjadi sumber bagi dirinya sendiri; pengecualian terbatas hanya pada rezim medan sangat lemah (linierisasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi gagal: jika g¹_μν dan g²_μν solusi, maka g¹_μν + g²_μν umumnya bukan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur skematik G_μν[g] ~ g⁻¹∂²g + g⁻²(∂g)² = κT_μν. Prosedur penanganan praktis: gunakan asumsi simetri tinggi (seperti bola pada Schwarzschild), teori perturbasi medan lemah (Bab 9), atau simulasi numerik penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Di sekitar sistem biner lubang hitam rapat, tidak cukup menjumlahkan dua metrik Schwarzschild statis—dibutuhkan komputer super untuk mengintegrasikan evolusi penuh medan non-linear! Latihan: bandingkan sifat linear persamaan gelombang Maxwell di vakum dengan sifat non-linear R_μν = 0.</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik 3+1 dan bentuk gelombang merger merupakan topik Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa solusi eksak seperti Schwarzschild sangat berharga dan langka. <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 7); Misner, Thorne, &amp; Wheeler (1973, Bab 17).</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Tanda (−,+,+,+) vs (+,−,−,−) dalam Literatur</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca agar kebal terhadap perbedaan tanda persamaan medan ketika membaca buku teks atau makalah berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan tiga tanda standar MTW (s₁, s₂, s₃) dan memeriksa tanda sisi kanan persamaan medan.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi MTW: s₁ (tanda metrik), s₂ (tanda definisi Riemann), s₃ (tanda sisi kanan G_μν = s₃ κT_μν); perbandingan antara Carroll/Wald/MTW (+,+,+) dengan Weinberg (−,−,−) dan Landau–Lifshitz.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda MTW: triplet (s₁, s₂, s₃) dengan s_i ∈ {+1, −1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam konvensi Carroll/MTW: (−,+,+,+), R^ρ_σμν = +∂_μΓ^ρ_νσ − ..., dan G_μν + Λg_μν = +(8πG/c⁴)T_μν. Prosedur verifikasi cepat saat membuka buku baru: cek tanda komponen T_00 dan tanda pada batas Poisson ∇²Φ = +4πGρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan paling sering mahasiswa saat berpindah dari buku Carroll ke Weinberg adalah salah membalik tanda konstanta kosmologis Λ atau komponen G_00. Latihan: bila seorang penulis memakai tanda metrik (+,−,−,−) namun tetap mendefinisikan T^00 = +ρc², apakah tanda komponen kovarian T_00 positif atau negatif?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun daftar tabel konvensi untuk lebih dari empat buku teks standar.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian tanda saat memeriksa rumus Schwarzschild di Bab 13 dan Λ di Bab 10. <strong>Sumber:</strong> Misner, Thorne, &amp; Wheeler (1973, halaman depan); Carroll (2004, Bab 4).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Medan dalam Bentuk Dimensi Komponen dan Masalah Nilai Awal</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran bagaimana 6 persamaan dinamis dievolusikan dari satu irisan ruang tiga dimensi menuju irisan waktu berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan 4 persamaan kendala (constraints: G_0μ = κT_0μ) dari 6 persamaan evolusi (G_ij = κT_ij).</p>
  <h4>Poin bahasan</h4><p>Dekomposisi komponen waktu (00, 0i) yang bebas turunan waktu kedua g_ij; persamaan evolusi spasial (ij) yang mengatur perambatan kelengkungan; sifat hiperbolik yang menjamin kecepatan kausal hingga c.</p>
  <h4>Definisi &amp; notasi</h4><p>G_00 dan G_0i: persamaan kendala (Hamiltonian dan momentum); G_ij: persamaan evolusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila data awal memenuhi 4 persamaan kendala pada t = t₀, identitas Bianchi menjamin kendala tersebut tetap terpenuhi sepanjang evolusi waktu t selanjutnya. Prosedur: pilih pengirisan waktu (slicing) → selesaikan kendala awal → evolusikan metrik spasial.</p>
  <h4>Contoh &amp; latihan</h4><p>Analogi paling dekat dalam fisika klasik adalah persamaan Maxwell: hukum Gauss (∇·E = ρ/ε₀) adalah persamaan kendala yang bebas turunan waktu kedua, sementara hukum Ampère–Faraday merupakan persamaan evolusi. Latihan: sebutkan mengapa 4 persamaan G_0μ = κT_0μ dapat dianggap pembatas geometris pada distribusi awal materi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan formulasi formal Arnowitt–Deser–Misner (ADM).</p>
  <h4>Keterkaitan</h4><p>Menjadi catatan penting sebelum beralih ke uji batas Newtonian di Bab 9. <strong>Sumber:</strong> Wald (1984, Bab 10); Carroll (2004, Bab 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Batas Medan Lemah dan Pemulihan Hukum Poisson Newtonian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji syarat wajib setiap teori gravitasi baru: dalam batas medan lemah, statis, dan kecepatan rendah (v ≪ c), persamaan medan Einstein harus menyusut tepat ke persamaan Poisson Newton.</p>
  <details>
  <summary><h3>A. Tiga Syarat Batas Newtonian dan Perturbasi Metrik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan asumsi fisis yang menghubungkan ruang-waktu melengkung kembali ke geometri Euclidean bertambahan potensial skalar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dekomposisi g_μν = η_μν + h_μν beserta ketiga syarat batas Newtonian.</p>
  <h4>Poin bahasan</h4><p>Syarat 1: medan lemah (|h_μν| ≪ 1); syarat 2: kuasi-statis (∂_0 h_μν ≈ 0); syarat 3: kecepatan partikel sumber dan uji rendah (v ≪ c) sehingga T_00 ≈ ρc² ≫ |T_0i|, |T_ij|.</p>
  <h4>Definisi &amp; notasi</h4><p>h_μν: gangguan metrik kecil tak berdimensi; g^μν ≈ η^μν − h^μν pada orde pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada orde linier, hanya suku O(h) yang disimpan sementara produk h·h dan Γ·Γ diabaikan. Prosedur: substitusikan g_μν = η_μν + h_μν ke persamaan geodesik dan persamaan Einstein → pangkas suku orde tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Di permukaan Bumi, ukuran gangguan metrik |h_00| = 2GM⊕/(R⊕c²) ≈ 1,39×10⁻⁹, sehingga asumsi |h| ≪ 1 berlaku sangat akurat! Latihan: hitung besar |h_00| di permukaan Matahari (M☉ ≈ 1,9885×10³⁰ kg, R☉ ≈ 6,96×10⁸ m).</p>
  <h4>Batas Cakupan</h4><p>Koreksi post-Newtonian orde lebih tinggi (v²/c² dan v⁴/c⁴) masuk cakupan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah awal untuk mengidentifikasi h_00 = −2Φ/c² di Subbab B. <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 7).</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi h_00 = −2Φ/c² dari Persamaan Geodesik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara langsung bagaimana komponen waktu metrik menghasilkan percepatan gravitasi Newtonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan d²x^i/dt² = −∂_i Φ dari persamaan geodesik orde pertama dan mengidentifikasi h_00 = −2Φ/c².</p>
  <h4>Poin bahasan</h4><p>Aproksimasi empat-kecepatan U^μ ≈ (c, v^i) dengan dx^0/dτ ≈ c; penyederhanaan simbol Christoffel Γ^i_00 ≈ −½∂_i h_00; pencocokan dengan hukum Newton.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ = −GM/r: potensial gravitasi Newtonian (bernilai negatif di dekat massa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari d²x^i/dτ² + Γ^i_00 (dx^0/dτ)² ≈ 0 diperoleh d²x^i/dt² ≈ ½c² ∂_i h_00. Menyamakan dengan −∂_i Φ menghasilkan h_00 = −2Φ/c² sehingga g_00 ≈ −(1 + 2Φ/c²). Prosedur: cek tanda saat r → ∞ (Φ → 0 → g_00 → −1) dan di dekat massa (Φ negatif → |g_00| kurang dari 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk benda bulat bermassa M, Φ = −GM/r langsung memberi g_00 ≈ −(1 − 2GM/(rc²))—tepat sama dengan komponen waktu solusi eksak Schwarzschild (Bab 13)! Latihan: hitung selisih nilai |g_00| dari 1 pada ketinggian orbit satelit GPS (r ≈ 26.560 km dari pusat Bumi).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan suku gravitomagnit h_0i dari sumber berputar (efek Lense–Thirring / Buku 54).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada penurunan persamaan Poisson (Subbab C) dan pergeseran merah gravitasi (Bab 17). <strong>Sumber:</strong> Carroll (2004, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Salah memberi tanda g_00 = −(1 − 2Φ/c²); dengan Φ = −GM/r, tanda yang benar agar waktu melambat di dekat massa adalah g_00 = −(1 + 2Φ/c²).</p>
  </details>
  <details>
  <summary><h3>C. Pemulihan Persamaan Poisson ∇²Φ = 4πGρ dan Penetapan κ = 8πG/c⁴</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara pasti mengapa koefisien di sisi kanan persamaan Einstein bernilai tepat 8πG/c⁴.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ∇²Φ = 4πGρ dari komponen (0,0) persamaan trace-reversed Einstein pada batas medan lemah.</p>
  <h4>Poin bahasan</h4><p>Evaluasi R_00 ≈ ∂_i Γ^i_00 = −½∇²h_00 = ∇²Φ/c²; evaluasi sisi kanan T_00 − ½g_00T ≈ ρc² − ½(−1)(−ρc²) = ½ρc²; penyatuan kedua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>∇²: operator Laplacian spasial tiga dimensi (m⁻²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menyamakan R_00 = κ(T_00 − ½g_00T) memberi ∇²Φ/c² = κ(½ρc²) → ∇²Φ = (½κc⁴)ρ. Agar sama dengan hukum Poisson ∇²Φ = 4πGρ, wajib dipenuhi κ = 8πG/c⁴! Prosedur: selalu cek konversi ini bila memvalidasi ulang teori gravitasi termodifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Faktor 8π (bukan 4π) lahir dari penggabungan faktor 4π hukum Gauss dengan faktor 2 dari hubungan h_00 = −2Φ/c² serta suku ½ jejak energi-momentum. Latihan: bila seorang fisikawan mendefinisikan teori baru dengan persamaan R_00 = κ' T_00 (tanpa suku jejak), berapa nilai κ' yang harus dipilih agar cocok dengan Newton?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan batas Newton dengan suku konstanta kosmologis Λ dibahas khusus di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengunci validitas seluruh persamaan yang dibangun di Bab 5–8. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
  <details>
  <summary><h3>D. Komponen Spasial h_ij dan Kelengkungan Ruang di Medan Lemah</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa bukan hanya waktu yang melengkung—ruang 3D juga terdistorsi dengan besar sama pada batas Newtonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa g_ij ≈ (1 − 2Φ/c²)δ_ij dalam koordinat isotropik dan menjelaskan dampak gandanya pada pembelokan cahaya.</p>
  <h4>Poin bahasan</h4><p>Komponen R_ij pada batas medan lemah; kesetaraan orde |h_rr| ≈ |h_00| ≈ 2GM/(rc²); alasan partikel lambat hanya merasakan h_00 sementara foton (v = c) merasakan h_00 + h_rr secara setara.</p>
  <h4>Definisi &amp; notasi</h4><p>ds² ≈ −(1 + 2Φ/c²)c²dt² + (1 − 2Φ/c²)(dx² + dy² + dz²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk foton (ds² = 0), kecepatan koordinat efektif menjadi |dr/dt| ≈ c(1 + 2Φ/c²), setara indeks bias optik efektif n(r) ≈ 1 − 2Φ/c² = 1 + 2GM/(rc²). Prosedur: bandingkan faktor 2 tersebut dengan prediksi Newtonian murni (hanya merasakan h_00).</p>
  <h4>Contoh &amp; latihan</h4><p>Inilah sebabnya Einstein pada 1915 memperoleh pembelokan cahaya 1,75 detik busur di tepi Matahari—tepat DUA KALI lipat nilai prediksi parsial Newtonian (~0,87 detik busur)! Latihan: hitung nilai indeks bias efektif ruang-waktu n(r) − 1 tepat di permukaan Matahari.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan integral pembelokan cahaya penuh dilakukan di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjembatani batas Newtonian dengan pengujian lensa gravitasi dan pembelokan cahaya (Bab 16 dan 18). <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 7).</p>
  </details>
  <details>
  <summary><h3>E. Linierisasi, Transformasi Gauge, dan Gelombang Gravitasi Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana penghapusan asumsi kuasi-statis dalam batas medan lemah melahirkan persamaan gelombang □h̄_μν = 0 di vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan gangguan berjejak terbalik h̄_μν dan persamaan gelombang dalam gauge harmonik (Lorenz).</p>
  <h4>Poin bahasan</h4><p>Definisi h̄_μν = h_μν − ½η_μν h; syarat gauge harmonik ∂^μ h̄_μν = 0; munculnya persamaan □h̄_μν = −(16πG/c⁴)T_μν; konfirmasi kecepatan rambat c.</p>
  <h4>Definisi &amp; notasi</h4><p>□ = −(1/c²)∂_t² + ∇²: operator d'Alembertian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di ruang vakum (T_μν = 0), □h̄_μν = 0 memiliki solusi gelombang bidang h̄_μν = A_μν exp(i k_α x^α) dengan k_α k^α = 0 (merambat tepat pada kecepatan cahaya c). Prosedur: gunakan kebebasan gauge untuk menyaring komponen fisik menjadi dua polarisasi h_+ dan h_×.</p>
  <h4>Contoh &amp; latihan</h4><p>Walaupun teori Einstein sangat non-linear, solusi gelombang gravitasi di dekat detektor Bumi memiliki h ~ 10⁻²¹ sehingga pendekatan linierisasi ini luar biasa akurat! Latihan: sebutkan mengapa buku ini hanya memaparkan linierisasi singkat dan merujuk detail sumber biner ke Buku 46.</p>
  <h4>Batas Cakupan</h4><p>Deteksi LVK, bentuk gelombang IMR, dan kilonova merupakan cakupan penuh Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keselarasan internal antara teori medan Bab 8–9 dan observasi Buku 46. <strong>Sumber:</strong> Carroll (2004, Bab 7); Wald (1984, Bab 4).</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Medan Gravitasi Lemah vs Kuat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rezim fisis di alam semesta berdasarkan parameter kekompakan tak berdimensi ε = GM/(Rc²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ε = GM/(Rc²) untuk berbagai objek astrofisika dan menentukan apakah pendekatan Newtonian memadai atau perlu GR penuh.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi Bumi (~10⁻⁹), Matahari (~10⁻⁶), katai putih (~10⁻⁴), bintang neutron (~0,2), dan horizon lubang hitam (0,5).</p>
  <h4>Definisi &amp; notasi</h4><p>ε = GM/(Rc²) = r_s/(2R): parameter kekuatan medan gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ε kurang dari 10⁻³, pendekatan Newtonian cukup untuk dinamika orbital kasar (kecuali presisi jam atom seperti GPS atau anomali perihelion Merkurius). Bila ε ≥ 0,05, solusi eksak GR wajib digunakan. Prosedur: hitung ε dari massa dan jari-jari → pilih model matematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Di orbit Merkurius (r ≈ 5,8×10¹⁰ m), ε ≈ 2,5×10⁻⁸—cukup kecil sehingga efek GR hanya berupa pergeseran halus 43 detik busur/abad. Sebaliknya, di permukaan bintang neutron (M = 1,4 M☉, R = 12 km), ε ≈ 0,17 sehingga koreksi GR sangat besar! Latihan: hitung nilai parameter ε di permukaan katai putih bermassa 0,6 M☉ dan jari-jari 8000 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas klasifikasi medan gravitasi kuat di sekitar lubang hitam berputar (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Membuka transisi dari pendekatan lemah menuju solusi eksak Schwarzschild di Bab 12–13. <strong>Sumber:</strong> Carroll (2004, Bab 4–5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konstanta Kosmologis Λ, Vakum, dan Energi Gelap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah peran suku Λg_μν dalam persamaan medan Einstein—dari sejarah blunder Einstein 1917 hingga penemuan percepatan ekspansi kosmos dan nilai Planck 2018.</p>
  <details>
  <summary><h3>A. Pengenalan Suku Λg_μν dan Sifat Ruang-Waktu Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua cara membaca konstanta kosmologis: sebagai properti geometris sisi kiri atau energi vakum di sisi kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan suku Λg_μν dari sisi kiri ke sisi kanan persamaan medan untuk memperoleh ρ_Λ dan P_Λ efektif.</p>
  <h4>Poin bahasan</h4><p>Bentuk geometri G_μν + Λg_μν = κT_μν; bentuk fluida vakum G_μν = κ(T_μν + T^(Λ)_μν) dengan T^(Λ)_μν = −(c⁴Λ/(8πG))g_μν; persamaan keadaan w = −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Λ: konstanta kosmologis (m⁻²); ρ_Λ = c²Λ/(8πG): rapat massa efektif vakum (kg/m³); P_Λ = −ρ_Λ c².</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua interpretasi identik secara matematis pada skala klasik. Prosedur konversi: untuk Λ ≈ 1,1×10⁻⁵² m⁻², hitung ρ_Λ = c²Λ/(8πG) ≈ 5,9×10⁻²⁷ kg/m³ (sekitar beberapa proton per meter kubik!).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Λ positif, tekanan efektif P_Λ bernilai negatif sehingga rapat gravitasi aktif ρ_Λ + 3P_Λ/c² = −2ρ_Λ bersifat menolak secara gravitasi. Latihan: tunjukkan mengapa solusi vakum dengan Λ positif (ruang de Sitter) memiliki skalar Ricci konstan R = 4Λ.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan secara lengkap geometri global ruang de Sitter dan Anti-de Sitter.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teorema Lovelock (Bab 5C) dengan aplikasi kosmologi modern. <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 8); Planck Collaboration (2020, A&amp;A 641, A1).</p>
  </details>
  <details>
  <summary><h3>B. Batas Newtonian dengan Konstanta Kosmologis Λ</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan munculnya gaya tolak linear yang tumbuh seiring jarak pada persamaan gerak Newtonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Poisson termodifikasi ∇²Φ = 4πGρ − Λc² dan gaya F_Λ/m = +(1/3)Λc²r.</p>
  <h4>Poin bahasan</h4><p>Suku tambahan −Λc² di persamaan Poisson; solusi potensial Φ_Λ = −(1/6)Λc²r²; efek yang tak terasa di Tata Surya namun mendominasi pada skala ratusan megaparsec.</p>
  <h4>Definisi &amp; notasi</h4><p>a_Λ = +(1/3)·Λ·c²·r: percepatan radial keluar akibat konstanta kosmologis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi Φ = Φ_N − (1/6)Λc²r² ke ∇²Φ menghasilkan −Λc² (karena ∇²r² = 6). Prosedur: bandingkan besar percepatan tarik Newton GM/r² dengan percepatan tolak (1/3)Λc²r untuk menentukan skala dominasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada orbit Bumi (r = 1 SA), percepatan tolak a_Λ ≈ 5×10⁻²⁵ m/s²—22 orde lebih kecil daripada tarikan Matahari (6×10⁻³ m/s²). Namun di jarak antar-gugus galaksi puluhan Mpc, efek Λ menjadi penggerak utama! Latihan: hitung pada jarak berapa (dalam kpc atau Mpc) tarikan gravitasi galaksi Bima Sakti (M ≈ 10¹² M☉) diimbangi tepat oleh gaya tolak Λ = 1,1×10⁻⁵² m⁻².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika stabilitas gugus galaksi penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis batas Newtonian Bab 9. <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 8).</p>
  </details>
  <details>
  <summary><h3>C. Sejarah: Alam Semesta Statis Einstein 1917 dan Kebangkitan Modern</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perubahan dramatis peran Λ dari penyeimbang statis menjadi penjelasan percepatan ekspansi kosmos 1998.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa model statis Einstein (1917) tidak stabil dan bagaimana pengamatan supernova serta CMB memulihkan Λ.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan rapuh Λ_E = 4πGρ/c² dalam alam semesta statis; penemuan ekspansi Hubble (1929); penemuan percepatan ekspansi dari Supernova Tipe Ia (1998); konfirmasi presisi oleh misi Planck.</p>
  <h4>Definisi &amp; notasi</h4><p>Λ_E: nilai kritis Einstein untuk alam semesta statis tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan statis menuntut ä = 0 sehingga ρ + 3P/c² − Λc²/(4πG) = 0; namun sedikit saja gangguan memperbesar/mengecilkan ρ membuat alam semesta langsung mengembang atau runtuh tak terkendali. Prosedur: bandingkan keseimbangan tersebut dengan alam semesta dinamis ΛCDM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model standar ΛCDM modern, bukan hanya alam semesta tidak statis—ekspansinya justru bertransisi dari melambat menjadi dipercepat sekitar z ≈ 0,63 (a = (Ω_m / 2Ω_Λ)^(1/3) ≈ 0,613). Latihan: gunakan nilai Ω_m = 0,315 dan Ω_Λ = 0,685 untuk memeriksa nilai pergeseran merah transisi z ≈ 0,63.</p>
  <h4>Batas Cakupan</h4><p>Detail pengamatan supernova dan spektrum daya CMB bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi latar pengamatan bagi nilai konstanta Λ di Subbab D. <strong>Sumber:</strong> Planck Collaboration (2020, A&amp;A 641, A1); Classics Review (2026).</p>
  </details>
  <details>
  <summary><h3>D. Nilai Observasional Λ (Planck 2018) dan Parameter Ω_Λ</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan angka empiris terkini konstanta kosmologis beserta ketelitian dan arti fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai Λ dalam satuan m⁻² dari parameter Ω_Λ dan H₀ hasil misi Planck 2018.</p>
  <h4>Poin bahasan</h4><p>Nilai Planck 2018: H₀ = 67,4 ± 0,5 km·s⁻¹·Mpc⁻¹, Ω_Λ = 0,6847 ± 0,0073, Ω_m h² = 0,1428 ± 0,0011; usia alam semesta 13,787 ± 0,020 miliar tahun; konversi Λ = 3 H₀² Ω_Λ / c².</p>
  <h4>Definisi &amp; notasi</h4><p>Ω_Λ = ρ_Λ / ρ_crit: parameter densitas energi gelap; ρ_crit = 3H₀²/(8πG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari persamaan Friedmann pertama, Λ = 3·Ω_Λ·(H₀/c)². Prosedur konversi: ubah H₀ = 67,4 km/s/Mpc ke s⁻¹ (≈ 2,184×10⁻¹⁸ s⁻¹) → kuadratkan → kalikan 3·0,6847/c².</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi angka Planck 2018 menghasilkan Λ ≈ 3 × 0,6847 × (2,184×10⁻¹⁸ / 2,9979×10⁸)² ≈ 1,09×10⁻⁵² m⁻² (atau sekitar 1,1×10⁻⁵² m⁻²). Latihan: hitung rapat energi vakum ε_Λ = ρ_Λ c² dalam satuan J/m³ dan perkirakan berapa eV per cm³.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketegangan H₀ (Hubble tension) secara mendalam (dibahas pada Buku 46 dan kosmologi).</p>
  <h4>Keterkaitan</h4><p>Memberikan angka nyata bagi parameter geometri ruang-waktu di alam semesta. <strong>Sumber:</strong> Planck Collaboration (2020, A&amp;A 641, A1).</p>
  </details>
  <details>
  <summary><h3>E. Masalah Konstanta Kosmologis dan Ketegangan Energi Vakum</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan kesenjangan 60–120 orde magnitudo antara prediksi naif teori medan kuantum dan nilai terukur Λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif mengapa masalah konstanta kosmologis dianggap salah satu teka-teki terbesar fisika modern.</p>
  <h4>Poin bahasan</h4><p>Energi titik nol medan kuantum pada batas cutoff skala Planck (~10⁷⁶ GeV⁴) dibandingkan nilai terukur (~10⁻⁴⁷ GeV⁴); pembedaan masalah besarnya nilai (old problem) dan masalah kebetulan hari ini Ω_m ~ Ω_Λ (coincidence problem).</p>
  <h4>Definisi &amp; notasi</h4><p>ε_Planck ≈ M_Pl⁴ c⁵/ℏ³: skala rapat energi Planck.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio antara taksiran energi vakum Planck dan nilai terukur Planck 2018 berada di orde 10¹²⁰ (atau ~10⁶⁰ bila dibatasi skala supersimetri/elektrolemah). Prosedur sikap ilmiah: bedakan dengan tegas antara Λ sebagai parameter klasik yang terukur mantap vs asal-usul mikroskopis kuantumnya yang masih terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Walaupun tidak seorang pun tahu mengapa Λ begitu kecil namun tak nol, pada tingkat persamaan medan klasik Λ adalah parameter paling konsisten secara matematis untuk menjelaskan pengamatan kosmologi. Latihan: sebutkan perbedaan antara masalah skala besar Λ dan masalah kebetulan (coincidence problem).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spekulasi lanskap teori dawai atau argumen antropik secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi catatan penting bagi batas pengetahuan fisika pada Bab 19. <strong>Sumber:</strong> Carroll (2004, Bab 4 &amp; 8); Planck Collaboration (2020, A&amp;A 641, A1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kondisi Energi (Energy Conditions) dan Batasan Densitas Fisis</h2></summary>
<p><strong>Catatan:</strong> Karena persamaan medan Einstein secara matematis membolehkan metrik apa pun (tinggal hitung G_μν lalu definisikan T_μν = G_μν/κ), fisikawan menerapkan kondisi energi untuk menyaring distribusi materi yang realistis secara fisis.</p>
  <details>
  <summary><h3>A. Mengapa Kita Memerlukan Kondisi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya membaca persamaan medan Einstein secara terbalik tanpa batasan kelayakan materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan alasan metrik eksotis (seperti warp drive atau wormhole) membutuhkan pelanggaran kondisi energi.</p>
  <h4>Poin bahasan</h4><p>Setiap metrik mulus g_μν secara aljabar dapat dipasangkan dengan T_μν = G_μν/κ; kebutuhan batasan tak-bergantung-koordinat agar rapat energi tidak negatif liar; peran kondisi energi dalam teorema singularitas Hawking–Penrose.</p>
  <h4>Definisi &amp; notasi</h4><p>Energy conditions: ketaksamaan kovarian yang membatasi kontraksi T_μν dengan vektor bak-waktu atau bak-cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk umum pembatasan dinyatakan sebagai T_μν V^μ V^ν ≥ 0 atau modifikasinya untuk segala pengamat bak-waktu (U^μ) atau bak-cahaya (k^μ). Prosedur evaluasi: pilih vektor uji di kerangka diam fluida → ubah menjadi ketaksamaan antara ε = ρc² dan tekanan P.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tidak ada kondisi energi sama sekali, kita bebas menuliskan metrik lubang cacing traversable di atas kertas, lalu menghitung bahwa materi pembuatnya wajib memiliki rapat energi negatif raksasa yang belum pernah diamati secara makroskopis! Latihan: sebutkan satu alasan mengapa sifat fisis materi tidak cukup dibatasi dengan syarat T_00 ≥ 0 di satu sistem koordinat saja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan secara formal teorema singularitas Penrose dan Hawking.</p>
  <h4>Keterkaitan</h4><p>Mendasari empat kondisi energi utama di Subbab B–E. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 9).</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Energi Lemah (WEC) dan Kondisi Energi Nol (NEC)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat agar setiap pengamat inersia selalu mengukur rapat energi lokal yang tidak negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi kovarian WEC dan NEC serta menerjemahkannya ke dalam batas ε dan P bagi fluida sempurna.</p>
  <h4>Poin bahasan</h4><p>WEC: T_μν t^μ t^ν ≥ 0 untuk setiap vektor bak-waktu t^μ; NEC: T_μν k^μ k^ν ≥ 0 untuk setiap vektor bak-cahaya k^μ; implikasi WEC → NEC lewat batas kontinuitas.</p>
  <h4>Definisi &amp; notasi</h4><p>WEC: Weak Energy Condition; NEC: Null Energy Condition.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fluida sempurna T_μν = diag(ε, P, P, P): WEC menuntut ε ≥ 0 DAN ε + P ≥ 0; NEC cukup menuntut ε + P ≥ 0. Prosedur pengujian: cek batas w = P/ε → WEC berlaku bila ε ≥ 0 dan w ≥ −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Energi gelap berbentuk konstanta kosmologis (w = −1) berada tepat di tepi batas WEC dan NEC karena ε + P = ε + (−ε) = 0! Sebaliknya, fluida phantom (w kurang dari −1) melanggar keduanya. Latihan: periksa apakah gas radiasi (ε lebih dari 0, w = 1/3) dan debu (ε lebih dari 0, w = 0) memenuhi WEC dan NEC.</p>
  <h4>Batas Cakupan</h4><p>Efek Casimir kuantum yang secara lokal melanggar WEC hanya disebut sebagai catatan batas klasik.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membandingkan sifat fluida normal terhadap energi gelap (Bab 10). <strong>Sumber:</strong> Carroll (2004, Bab 4).</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Energi Kuat (SEC) dan Hubungannya dengan Gaya Tarik Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat geometris agar gravitasi selalu bersifat memfokuskan (menarik) kongruensi geodesik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan SEC dalam bentuk R_μν t^μ t^ν ≥ 0 dan membuktikan bahwa konstanta kosmologis positif melanggarnya.</p>
  <h4>Poin bahasan</h4><p>SEC: (T_μν − ½g_μνT) t^μ t^ν ≥ 0 (ekuivalen dengan R_μν t^μ t^ν ≥ 0 dalam GR); kondisi fluida sempurna ε + P ≥ 0 dan ε + 3P ≥ 0; pelanggaran oleh Λ positif dan inflasi.</p>
  <h4>Definisi &amp; notasi</h4><p>SEC: Strong Energy Condition.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari bentuk trace-reversed Einstein, R_00 ∝ ε + 3P. Maka SEC menuntut ε + 3P ≥ 0 (yaitu w ≥ −1/3 untuk ε lebih dari 0). Prosedur: substitusi w = −1 → ε + 3P = −2ε kurang dari 0 → melanggar SEC!</p>
  <h4>Contoh &amp; latihan</h4><p>Fakta bahwa percepatan ekspansi kosmos melanggar SEC bukanlah bencana fisika—itu justru syarat matematis agar alam semesta dapat mengalami percepatan ekspansi dan inflasi! Latihan: tentukan batas nilai w maksimum negatif agar fluida masih mematuhi SEC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan secara lengkap persamaan fokus Raychaudhuri.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci memahami mengapa WEC lebih fundamental daripada SEC dalam kosmologi modern. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira SEC berarti ε lebih dari 0 lebih kuat dari WEC; nyatanya SEC dan WEC adalah syarat yang berbeda—Λ memenuhi WEC tetapi melanggar SEC.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Energi Dominan (DEC) dan Batas Kecepatan Aliran Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa tidak ada materi klasik yang dapat membawa energi atau informasi melebihi kecepatan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi DEC dan menerjemahkannya ke dalam batas |P| ≤ ε untuk fluida sempurna.</p>
  <h4>Poin bahasan</h4><p>DEC: T_μν t^μ t^ν ≥ 0 dan vektor fluks energi J^μ = −T^μ_ν t^ν bersifat bak-waktu atau bak-cahaya; jaminan kausalitas aliran energi lokal; penerjemahan ke ε ≥ |P|.</p>
  <h4>Definisi &amp; notasi</h4><p>DEC: Dominant Energy Condition.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fluida sempurna: ε ≥ 0 dan −ε ≤ P ≤ +ε (artinya |w| ≤ 1). Prosedur: bila suatu model persamaan keadaan bintang neutron memiliki P melebihi ε, cek potensi pelanggaran DEC dan batas kecepatan suara c_s² = dP/dρ ≤ c².</p>
  <h4>Contoh &amp; latihan</h4><p>Debu (w = 0), radiasi (w = 1/3), dan konstanta kosmologis (w = −1) semuanya memenuhi DEC! Sebaliknya, fluida kaku ekstrem (stiff matter) dengan w lebih dari 1 melanggar DEC. Latihan: uji apakah sebuah fluida dengan ε = 100 J/m³ dan P = 120 Pa memenuhi WEC, NEC, SEC, dan DEC.</p>
  <h4>Batas Cakupan</h4><p>Perdebatan kecepatan fase vs kecepatan grup suara dalam medium dispersif berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan batas fisis model bintang padat dan materi kosmologis. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 9).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Matriks Kondisi Energi dan Batas Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh empat kondisi energi klasik dalam satu tabel banding terhadap parameter w dan batas berlakunya di dunia kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai cepat status kepatuhan WEC, NEC, SEC, dan DEC bagi sebarang fluida ideal berdasarkan nilai w.</p>
  <h4>Poin bahasan</h4><p>Ringkasan syarat w (untuk ε lebih dari 0): NEC (w ≥ −1), WEC (w ≥ −1), SEC (w ≥ −1/3), DEC (−1 ≤ w ≤ +1); batas pelanggaran oleh efek kuantum (radiasi Hawking dan energi Casimir).</p>
  <h4>Definisi &amp; notasi</h4><p>Averaged Null Energy Condition (ANEC): rata-rata sepanjang geodesik nol sebagai pengganti lebih longgar di era semiklasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta keputusan cepat: periksa tanda ε → bandingkan w = P/ε terhadap −1, −1/3, dan +1. Prosedur audit model: tandai apakah sebuah metrik teoretis membutuhkan materi eksotis (pelanggaran NEC).</p>
  <h4>Contoh &amp; latihan</h4><p>Radiasi Hawking dari lubang hitam secara halus melanggar NEC tepat di sekitar horizon sehingga memungkinkan massa lubang hitam berkurang—menunjukkan bahwa kondisi energi klasik bersifat aproksimasi makroskopis. Latihan: susun urutan empat nilai w (−1,5; −1; 0; +1/3) lalu sebutkan kondisi energi mana saja yang lolos pada tiap kasus.</p>
  <h4>Batas Cakupan</h4><p>Teorema energi positif Schoen–Yau dan Witten tidak dibuktikan di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian sumber dan batasan sebelum melangkah ke solusi eksak Schwarzschild (Bab 12–13). <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 9).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Simetri Bola dan Teorema Birkhoff: Menuju Solusi Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu langkah demi langkah penyederhanaan 10 komponen metrik menjadi ansatz bersimetri bola statis dan menjelaskan kehebatan teorema Birkhoff (1923).</p>
  <details>
  <summary><h3>A. Arti Fisis Simetri Bola dan Reduksi Koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simetri rotasi tiga dimensi untuk memangkas sepuluh fungsi metrik tak diketahui menjadi hanya dua fungsi radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ansatz metrik bersimetri bola statis ds² = −e^(2α(r))c²dt² + e^(2β(r))dr² + r²dΩ².</p>
  <h4>Poin bahasan</h4><p>Pengertian koordinat keliling r (luas permukaan bola A = 4πr², bukan jarak radial penggaris); ketiadaan suku silang dt dθ, dr dφ akibat simetri rotasi; penghapusan suku dt dr melalui definisi ulang waktu koordinat pada kasus statis.</p>
  <h4>Definisi &amp; notasi</h4><p>dΩ² = dθ² + sin²θ dφ²: elemen sudut ruang bola satuan; α(r), β(r): dua fungsi tak diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvensi eksponensial e^(2α) dan e^(2β) otomatis menjaga tanda Lorentzian (g_tt negatif dan g_rr positif) selama α dan β bernilai real. Prosedur: tuliskan bentuk paling umum simetri bola → hapus suku tak-diagonal dengan simetri waktu/rotasi → siap hitung simbol Christoffel.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena r didefinisikan agar luas bola bernilai 4πr², jarak radial sejati antara r₁ dan r₂ adalah ∫ e^β dr, yang selalu lebih besar daripada r₂ − r₁ di luar massa. Latihan: sebutkan mengapa metrik berputar seperti Kerr (Buku 54) tidak dapat menghapus suku silang dt dφ.</p>
  <h4>Batas Cakupan</h4><p>Solusi rotasi aksisimetris Kerr merupakan cakupan Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan masukan langsung untuk penurunan metrik Schwarzschild di Bab 13. <strong>Sumber:</strong> Carroll (2004, Bab 5); Schwarzschild (1916).</p>
  </details>
  <details>
  <summary><h3>B. Konsep Ruang-Waktu Statis versus Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Membedakan medan yang tidak berubah terhadap waktu dan tidak berputar (statis) dari medan yang tidak berubah namun berputar mantap (stasioner).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan syarat statis (invariansi pembalikan waktu t → −t) dari stasioner (hanya ∂_t g_μν = 0).</p>
  <h4>Poin bahasan</h4><p>Metrik statis bebas suku dt dx^i (contoh: Schwarzschild); metrik stasioner memiliki suku dt dφ akibat aliran momentum sudut (contoh: Kerr); kaitan dengan vektor Killing ortogonal-hiperbidang.</p>
  <h4>Definisi &amp; notasi</h4><p>Statis: ∂_t g_μν = 0 dan g_0i = 0; Stasioner: ∂_t g_μν = 0 namun g_0i boleh tak-nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian cepat: lakukan substitusi t → −t pada elemen garis ds². Jika ds² tetap identik persis, ruang-waktu bersifat statis; jika suku silang dt dφ berubah tanda, ruang-waktu bersifat stasioner. Prosedur: gunakan simetri ini untuk menyederhanakan ansatz sebelum menyelesaikan R_μν = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Air terjun yang mengalir tenang tetap sama setiap saat (stasioner) tetapi alirannya berbalik arah jika film diputar mundur (tidak statis). Demikian pula lubang hitam Kerr bersifat stasioner, sedangkan Schwarzschild bersifat statis. Latihan: periksa apakah metrik dengan suku silang 2 f(r) dt dr bersifat statis atau tidak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam metrik stasioner Kerr diserahkan penuh ke Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami pernyataan tepat teorema Birkhoff pada Subbab E. <strong>Sumber:</strong> Carroll (2004, Bab 5–6).</p>
  </details>
  <details>
  <summary><h3>C. Daftar Simbol Christoffel untuk Ansatz Bersimetri Bola</h3></summary>
  <p><strong>Catatan:</strong> Menyusun secara sistematis sembilan komponen simbol Christoffel tak-nol dari ansatz dua fungsi α(r) dan β(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ulang beberapa simbol Christoffel utama ansatz simetri bola memakai rumus Levi-Civita.</p>
  <h4>Poin bahasan</h4><p>Turunan parsial g_tt = −c²e^(2α), g_rr = e^(2β), g_θθ = r², g_φφ = r²sin²θ; ekspresi Γ^t_tr = α', Γ^r_tt = c²e^(2(α−β))α', Γ^r_rr = β', Γ^r_θθ = −re^(−2β), dan lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda aksen (') menyatakan turunan terhadap koordinat r: α' = dα/dr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena metrik diagonal dan hanya bergantung pada r dan θ, sebagian besar dari 40 komponen unik Γ^λ_μν langsung bernilai nol. Prosedur pemeriksaan: hitung tiap indeks λ satu per satu dan pastikan kesimetrian μ ↔ ν.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh verifikasi, Γ^θ_φφ = −½ g^θθ ∂_θ g_φφ = −½(1/r²)(2r² sin θ cos θ) = −sin θ cos θ, identik dengan hasil bola datar karena bagian sudut tidak terpengaruh α dan β! Latihan: hitung Γ^t_tr = ½ g^tt ∂_r g_tt dari ansatz g_tt = −c²e^(2α(r)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan penurunan komponen penuh untuk kasus bergantung waktu α(t,r), β(t,r).</p>
  <h4>Keterkaitan</h4><p>Langsung disubstitusikan ke komponen tensor Ricci di Subbab D. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>D. Komponen Tensor Ricci dan Penyelesaian R_μν = 0</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan langkah aljabar bersih yang memaksa α + β = konstan dan e^(2α) = 1 − r_s/r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti eliminasi α dan β dari komponen R_tt, R_rr, dan R_θθ hingga menghasilkan solusi Schwarzschild.</p>
  <h4>Poin bahasan</h4><p>Bentuk kombinasi e^(2(β−α))R_tt/c² + R_rr = (2/r)(α' + β') = 0 → α + β = 0 (melalui penskalaan ulang t); integrasi R_θθ = e^(−2β)(r(β'−α')−1) + 1 = 0 → d/dr(r·e^(2α)) = 1 → e^(2α) = 1 + C/r.</p>
  <h4>Definisi &amp; notasi</h4><p>C: konstanta integrasi berdimensi panjang (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari d/dr(r·e^(2α)) = 1 diperoleh r·e^(2α) = r + C → e^(2α) = 1 + C/r. Pencocokan dengan batas Newtonian g_00 ≈ −(1 − 2GM/(rc²)) (Bab 9B) mengunci tepat C = −2GM/c² = −r_s! Prosedur: selalu verifikasi bahwa ketiga komponen R_tt, R_rr, R_θθ serentak lenyap.</p>
  <h4>Contoh &amp; latihan</h4><p>Keajaiban aljabar terjadi karena penjumlahan R_tt dan R_rr menghapus hampir seluruh turunan kedua sehingga langsung menyisakan α' + β' = 0! Latihan: periksa apakah solusi e^(2α) = 1 − r_s/r memenuhi syarat asimtotik datar saat r → ∞.</p>
  <h4>Batas Cakupan</h4><p>Untuk kasus Λ ≠ 0 (solusi Schwarzschild–de Sitter), suku kanan menjadi R_θθ = Λr² yang menghasilkan tambahan suku −(1/3)Λr².</p>
  <h4>Keterkaitan</h4><p>Melahirkan bentuk eksplisit solusi Schwarzschild di Bab 13. <strong>Sumber:</strong> Carroll (2004, Bab 5); Schwarzschild (1916).</p>
  </details>
  <details>
  <summary><h3>E. Teorema Birkhoff (1923): Keunikan dan Konsekuensi Fisis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bahkan bintang bulat yang berdenyut atau meledak secara simetris tidak dapat memancarkan gelombang gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan isi teorema Birkhoff dan menerangkan dua implikasi astrofisikanya yang paling dramatis.</p>
  <h4>Poin bahasan</h4><p>Pernyataan: setiap solusi vakum bersimetri bola (bahkan tanpa mengasumsikan statis di awal!) pasti statis dan isometris dengan metrik Schwarzschild; ketiadaan radiasi gelombang gravitasi monopol; konsistensi eksterior bintang berdenyut.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Birkhoff (1923): keunikan solusi vakum simetri bola di relativitas umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan membiarkan α(t,r) dan β(t,r) bergantung waktu, komponen R_tr = (2/r)∂_t β = 0 langsung memaksa β tak bergantung waktu, diikuti α hanya berbeda fungsi waktu f(t) yang dapat diserap ke redefinisi koordinat t. Prosedur implikasi: asalkan massa total M konstan dan simetri bola terjaga, medan luar selalu persis Schwarzschild.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Matahari berdenyut membesar-mengecil secara bulat sempurna, orbit Bumi sama sekali tidak terganggu dan tidak ada gelombang gravitasi yang terpancar—sejalan dengan ketiadaan radiasi monopol gravitasi! Latihan: jelaskan mengapa ledakan supernova yang benar-benar simetris bola tidak akan terdeteksi oleh detektor LIGO.</p>
  <h4>Batas Cakupan</h4><p>Teorema ini tidak berlaku di dalam materi bintang maupun bagi sistem non-simetri bola (seperti biner padat pada Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menjamin ketangguhan penggunaan solusi Schwarzschild sebagai model eksterior bintang. <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  </details>
  <details>
  <summary><h3>F. Pencocokan Batas Newtonian dan Makna Jari-Jari Schwarzschild</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan hubungan antara konstanta integrasi C dan massa total gravitasi M yang diukur dari orbit jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jari-jari Schwarzschild r_s = 2GM/c² untuk objek apa pun dari Bumi hingga lubang hitam supermasif.</p>
  <h4>Poin bahasan</h4><p>Definisi r_s = 2GM/c²; tabel skala r_s (Bumi ~8,87 mm; Matahari ~2,95 km; Sgr A* ~12 juta km); peringatan bahwa r_s hanya berupa horizon jika seluruh massa M termampatkan di dalam r ≤ r_s.</p>
  <h4>Definisi &amp; notasi</h4><p>r_s = 2GM/c² ≈ 2,953 km · (M/M☉).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan cepat: r_s (km) ≈ 2,953 × (M/M☉). Untuk bintang biasa berjari-jari R jauh lebih besar dari r_s, solusi vakum Schwarzschild berhenti berlaku di permukaan r = R.</p>
  <h4>Contoh &amp; latihan</h4><p>Matahari memiliki jari-jari fisik ~696.000 km sementara r_s hanya ~2,95 km, sehingga permukaan Matahari aman di luar r_s; Bumi hanya perlu dimampatkan seukuran kelereng (~8,87 mm) agar menjadi lubang hitam. Latihan: hitung nilai r_s untuk planet Jupiter (M_J ≈ 1,898×10²⁷ kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan struktur dalam bintang Tolman–Oppenheimer–Volkoff.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup menuju studi penuh metrik Schwarzschild di Bab 13. <strong>Sumber:</strong> Carroll (2004, Bab 5); Schwarzschild (1916).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Solusi Schwarzschild: Bentuk Metrik dan Sifat Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh solusi eksak pertama persamaan medan Einstein yang ditemukan Karl Schwarzschild pada akhir 1915 di tengah Perang Dunia I.</p>
  <details>
  <summary><h3>A. Elemen Garis Schwarzschild dan Interpretasi Tiap Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan metrik vakum eksak untuk medan di luar benda bulat tak berputar dan membaca arti geometris setiap sukunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan elemen garis Schwarzschild lengkap dalam koordinat (t, r, θ, φ) dan membedakan waktu koordinat t dari waktu diri τ.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku ds² = −(1 − r_s/r)c²dt² + (1 − r_s/r)⁻¹dr² + r²dΩ²; sifat asimtotik datar saat r → ∞; sifat statis dan simetri bola; makna r sebagai jari-jari keliling.</p>
  <h4>Definisi &amp; notasi</h4><p>t: waktu koordinat (jam di tak hingga r → ∞); τ: waktu diri pengamat lokal (dτ² = −ds²/c²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengamat diam di koordinat (r, θ, φ) tetap (dr = dθ = dφ = 0), berlaku dτ = √(1 − r_s/r)·dt. Untuk penggaris radial sesaat (dt = dθ = dφ = 0), panjang sejati adalah dℓ = dr / √(1 − r_s/r). Prosedur: evaluasi faktor √(1 − r_s/r) selalu untuk r lebih dari r_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak r = 1,25 r_s, jam diam berdetak √(1 − 0,8) = √0,2 ≈ 0,447 kali kecepatan jam di tak hingga, sementara penggaris radial tampak memanjang 1/0,447 ≈ 2,24 kali dibanding selisih koordinat dr. Latihan: hitung rasio dτ/dt dan dℓ/dr bagi pengamat diam tepat di jarak r = 4 r_s.</p>
  <h4>Batas Cakupan</h4><p>Solusi muatan (Reissner–Nordström) dan rotasi (Kerr / Buku 54) tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi seluruh analisis singularitas (Bab 14) dan geodesik (Bab 15). <strong>Sumber:</strong> Schwarzschild (1916); Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Geometri Lain: Koordinat Isotropik Schwarzschild</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana substitusi radial sederhana membuat bagian ruang menjadi proporsional sempurna terhadap metrik Euclidean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami hubungan antara koordinat Schwarzschild r dan koordinat isotropik ρ.</p>
  <h4>Poin bahasan</h4><p>Transformasi r = ρ·(1 + r_s/(4ρ))²; bentuk isotropik yang memudahkan perbandingan langsung dengan batas medan lemah (Bab 9D); keterbatasan pada wilayah eksterior r lebih dari r_s.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ: koordinat radial isotropik (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam koordinat isotropik, ds² = −[(1 − r_s/(4ρ))/(1 + r_s/(4ρ))]² c²dt² + (1 + r_s/(4ρ))⁴(dρ² + ρ²dΩ²). Prosedur: ekspansikan untuk r_s/ρ ≪ 1 → langsung memulihkan g_tt ≈ −(1 − r_s/ρ) dan g_ij ≈ (1 + r_s/ρ)δ_ij.</p>
  <h4>Contoh &amp; latihan</h4><p>Batas horizon peristiwa r = r_s terletak pada ρ = r_s/4 di koordinat isotropik, memperlihatkan secara nyata bahwa nilai koordinat radial bergantung pada pilihan peta. Latihan: cek nilai r ketika ρ = r_s/4 disubstitusikan ke r = ρ(1 + r_s/(4ρ))².</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi koordinat isotropik untuk ruang-waktu berputar.</p>
  <h4>Keterkaitan</h4><p>Menegaskan keselarasan eksak dengan hasil perturbasi medan lemah di Bab 9D. <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  </details>
  <details>
  <summary><h3>C. Pertukaran Peran Ruang dan Waktu di Dalam r kurang dari r_s</h3></summary>
  <p><strong>Catatan:</strong> Menelaah perubahan tanda g_tt dan g_rr saat melintasi horizon r = r_s menuju interior lubang hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa tidak ada benda maupun cahaya yang dapat diam atau bergerak keluar ke r lebih besar di dalam wilayah r kurang dari r_s.</p>
  <h4>Poin bahasan</h4><p>Untuk r kurang dari r_s: faktor (1 − r_s/r) bernilai negatif → g_tt lebih dari 0 (bak-ruang!) dan g_rr kurang dari 0 (bak-waktu!); arti bahwa arah menuju r = 0 menjadi masa depan tak terelakkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Interior Schwarzschild: domain 0 kurang dari r kurang dari r_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi partikel bermassa (ds² kurang dari 0), karena g_rr negatif dan g_tt positif, perubahan koordinat r wajib tak-nol (dr ≠ 0) menuju r yang terus mengecil. Prosedur: ikuti tanda metrik untuk melihat arah wajib gerak masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu pengamat melintasi r = r_s ke dalam, berhenti diam di satu jari-jari r sama mustahilnya seperti berhenti melaju ke hari esok di luar angkasa! Latihan: hitung batas waktu diri maksimum yang bisa dialami pengamat jatuh dari r = r_s menuju r = 0 (τ_max = π G M / c³ = (π/2)(r_s/c)).</p>
  <h4>Batas Cakupan</h4><p>Koordinat teratur di horizon (Eddington–Finkelstein dan Kruskal) dibahas khusus pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisis sifat satu arah horizon peristiwa. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>D. Solusi Schwarzschild–de Sitter (Kottler) dengan Λ ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Memperluas solusi simetri bola vakum dengan menyertakan konstanta kosmologis Λ yang terukur di alam semesta kita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi f(r) = 1 − r_s/r − (1/3)Λr² dan mengenali munculnya horizon kosmologis di samping horizon lubang hitam.</p>
  <h4>Poin bahasan</h4><p>Penggabungan daya tarik massa lokal dan daya tolak ekspansi kosmologis; dua akar positif f(r) = 0 pada kondisi 9ΛG²M²/c⁴ kurang dari 1 (horizon peristiwa r_b dan horizon kosmologis r_c).</p>
  <h4>Definisi &amp; notasi</h4><p>f(r) = 1 − r_s/r − (1/3)Λr².</p>
  <h4>Rumus &amp; prosedur</h4><p>Elemen garis menjadi ds² = −f(r)c²dt² + f(r)⁻¹dr² + r²dΩ². Prosedur mencari skala dominasi: bandingkan suku r_s/r terhadap suku Λr²/3 untuk menentukan wilayah stabilitas orbit.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi Matahari dan Λ ≈ 1,1×10⁻⁵² m⁻², nilai suku Λr²/3 di orbit Bumi baru mencapai ~8×10⁻³¹—teramat kecil sehingga solusi Schwarzschild murni (Λ = 0) sudah sangat sempurna di Tata Surya! Latihan: hitung nilai r_c (horizon kosmologis de Sitter murni bila M = 0) dari f(r) = 1 − Λr²/3 = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas termodinamika dua horizon pada ruang Schwarzschild–de Sitter.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10 (konstanta kosmologis) dan Bab 13 (solusi Schwarzschild). <strong>Sumber:</strong> Carroll (2004, Bab 5 &amp; 8).</p>
  </details>
  <details>
  <summary><h3>E. Rujukan Ringkas ke Keluarga Solusi Eksak Lainnya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan posisi Schwarzschild dalam peta keluarga solusi eksak lubang hitam berdasarkan tiga parameter teorema tanpa-rambut (M, Q, J).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan empat anggota utama keluarga Kerr–Newman berdasarkan kombinasi massa M, muatan Q, dan momentum sudut J.</p>
  <h4>Poin bahasan</h4><p>Schwarzschild (M saja); Reissner–Nordström (M, Q); Kerr (M, J — milik Buku 54); Kerr–Newman (M, Q, J); mengapa lubang hitam astrofisika umumnya dianggap netral (Q ≈ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema tanpa-rambut (no-hair): solusi lubang hitam stasioner vakum–elektrovakum hanya ditentukan oleh (M, Q, J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi sederhana: (M, 0, 0) → Schwarzschild; (M, Q, 0) → Reissner–Nordström; (M, 0, J) → Kerr; (M, Q, J) → Kerr–Newman. Prosedur pemilihan model astrofisika: gunakan Schwarzschild untuk pemahaman dasar atau bintang non-rotasi, dan rujuk Buku 54 untuk lubang hitam berputar realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Netralisasi cepat oleh plasma antarbintang memastikan muatan listrik lubang hitam astrofisika dapat diabaikan, sehingga hanya M dan spin J yang berperan penting dalam pengamatan. Latihan: sebutkan satu perbedaan kualitatif utama antara metrik Schwarzschild dan metrik Kerr yang dibahas di Buku 54.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan maupun membahas metrik Kerr, ergosfer, atau proses Penrose (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan tegas terhadap Buku 54. <strong>Sumber:</strong> Carroll (2004, Bab 6); Wald (1984, Bab 6).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Singularitas Koordinat versus Singularitas Fisis pada Metrik Schwarzschild</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar ilusi tak hingga di r = r_s pada koordinat Schwarzschild standar dan membedakannya secara tegas dari singularitas kelengkungan sejati di r = 0.</p>
  <details>
  <summary><h3>A. Dua Titik Bermasalah di Koordinat Schwarzschild: r = r_s dan r = 0</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa meledaknya komponen metrik g_rr → ∞ tidak otomatis berarti ruang-waktu robek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan uji invarian Kretschmann untuk mengklasifikasikan r = r_s sebagai singularitas koordinat dan r = 0 sebagai singularitas sejati.</p>
  <h4>Poin bahasan</h4><p>Analogi kutub utara pada koordinat bola 2D (g_φφ = 0 padahal permukaan bola mulus); perilaku g_tt = 0 dan g_rr → ∞ di r = r_s; perilaku K(r) = 12r_s²/r⁶ di kedua titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Singularitas koordinat: cacat sistem label koordinat; Singularitas fisis: besaran skalar kelengkungan menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: evaluasi K(r_s) = 12/r_s⁴ (berhingga dan mulus!) versus limit r → 0 dari K(r) = ∞ (tak dapat dihilangkan oleh koordinat apa pun). Prosedur diagnosis: jangan pernah menyimpulkan singularitas fisik hanya dari matriks komponen g_μν.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi lubang hitam bermassa Matahari (r_s ≈ 2,95 km), K(r_s) ≈ 0,16 km⁻⁴; bagi lubang hitam supermasif 10⁹ M☉ (r_s ≈ 3×10⁹ km), K(r_s) ≈ 10⁻³⁷ km⁻⁴—sangat mulus! Latihan: hitung perbandingan waktu jatuh diri menuju r = 0 dari r = r_s bagi lubang hitam bermassa 10 M☉ versus 10⁶ M☉.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teorema ketidaklengkapan geodesik secara abstrak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan invarian Kretschmann yang diperkenalkan di Bab 4D. <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira benda yang melintasi horizon r = r_s akan tercabik seketika atau membentur dinding fisik padat; kenyataannya pengamat jatuh bebas tak merasakan anomali lokal di horizon.</p>
  </details>
  <details>
  <summary><h3>B. Koordinat Kura-Kura (Tortoise Coordinate) r*</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peregangan koordinat radial yang mendorong horizon r = r_s ke −∞ agar lintasan cahaya kembali berbentuk garis lurus 45°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung r* dari r dan menuliskan persamaan cahaya radial dalam bidang (ct, r*).</p>
  <h4>Poin bahasan</h4><p>Definisi dr* = dr/(1 − r_s/r); hasil integrasi r* = r + r_s ln|r/r_s − 1|; alasan nama 'kura-kura' (perbandingan jarak yang terus memanjang saat mendekati r_s).</p>
  <h4>Definisi &amp; notasi</h4><p>r*: koordinat radial kura-kura (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bidang (ct, r*), metrik radial menjadi ds² = (1 − r_s/r)(−c²dt² + dr*²), sehingga berkas cahaya radial memenuhi ct = ±r* + konstan. Prosedur: gunakan r* sebagai batu loncatan membangun koordinat Eddington–Finkelstein dan Kruskal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = r_s + δ dengan δ sangat kecil, nilai r* meluncur menuju −∞ secara logaritmik—itulah sebabnya pengamat luar melihat cahaya yang memancar makin dekat ke r_s membutuhkan waktu koordinat t tak terhingga untuk sampai. Latihan: cek nilai turunan dr*/dr pada batas r ≫ r_s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas persamaan gelombang skalar Regge–Wheeler di koordinat r*.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada Subbab C dan D. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>C. Koordinat Eddington–Finkelstein: Menembus Horizon Secara Mulus</h3></summary>
  <p><strong>Catatan:</strong> Menghapus singularitas koordinat di r = r_s memakai koordinat nol masuk (ingoing) v = ct + r*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa metrik Eddington–Finkelstein beraturan sempurna dan dapat dibalik tepat di r = r_s.</p>
  <h4>Poin bahasan</h4><p>Penggantian waktu koordinat t dengan koordinat nol v = ct + r*; bentuk elemen garis ds² = −(1 − r_s/r)dv² + 2dv dr + r²dΩ²; determinan g = −r⁴ sin²θ tetap tak-nol di r = r_s; kemiringan kerucut cahaya yang seluruhnya mengarah masuk untuk r ≤ r_s.</p>
  <h4>Definisi &amp; notasi</h4><p>v = ct + r*: koordinat Eddington–Finkelstein masuk (ingoing null coordinate).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat cahaya radial ds² = 0 terfaktorisasi menjadi dv[−(1 − r_s/r)dv + 2dr] = 0, menghasilkan dua cabang: sinar masuk dv = 0 (meluncur mulus menembus horizon!) dan sinar keluar dr/dv = ½(1 − r_s/r) (berhenti di r = r_s dan mengarah masuk bila r kurang dari r_s). Prosedur: cek bahwa tidak ada komponen metrik yang meledak di r = r_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah lampu senter dinyalakan tepat saat astronot melintas di r = r_s, cabang cahaya yang ditembakkan ke luar akan tertahan di r = r_s sementara cabang satunya meluncur ke r = 0. Latihan: tunjukkan mengapa cabang koordinat u = ct − r* (outgoing) tepat untuk menggambarkan lubang putih (white hole) alih-alih lubang hitam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varian koordinat Gullstrand–Painlevé secara rinci.</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara aljabar bahwa r = r_s bukanlah penghalang fisik. <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  </details>
  <details>
  <summary><h3>D. Koordinat Kruskal–Szekeres dan Perluasan Maksimal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peta global paling lengkap dari ruang-waktu Schwarzschild vakum abadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali keempat wilayah (I: eksterior kita, II: lubang hitam, III: wilayah paralel, IV: lubang putih) dalam diagram Kruskal.</p>
  <h4>Poin bahasan</h4><p>Penggabungan koordinat nol u dan v menjadi koordinat ruang-waktu (T, X); permukaan r = r_s sebagai garis lurus diagonal X = ±T; singularitas r = 0 sebagai hiperbola T² − X² = 1; peringatan bahwa wilayah III–IV hanya milik lubang hitam abadi ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>(T, X): koordinat Kruskal–Szekeres tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi pada wilayah I (r lebih dari r_s): X² − T² = (r/r_s − 1)e^(r/r_s). Di seluruh diagram, kerucut cahaya radial selalu miring tepat 45°! Prosedur pembacaan: setiap lintasan fisik bermassa wajib melaju ke atas dengan kemiringan lebih curam dari 45°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lubang hitam astrofisika nyata yang lahir dari keruntuhan bintang, wilayah III (jembatan Einstein–Rosen) dan wilayah IV (lubang putih) seluruhnya tertutup dan digantikan oleh materi bintang yang runtuh! Latihan: jelaskan mengapa jembatan Einstein–Rosen pada diagram Kruskal tidak dapat dilalui oleh cahaya (non-traversable).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi diagram konformal Penrose hanya disebut sebagai ringkasan visual.</p>
  <h4>Keterkaitan</h4><p>Menutup pemahaman struktur kausal global Schwarzschild. <strong>Sumber:</strong> Carroll (2004, Bab 5); Misner, Thorne, &amp; Wheeler (1973, Bab 31).</p>
  </details>
  <details>
  <summary><h3>E. Horizon Peristiwa dari Pandangan Pengamat Jauh vs Jatuh Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan paradoks klasik mengapa pengamat luar tak pernah melihat benda melintas horizon sementara benda itu sendiri melintasinya dalam waktu hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua sudut pandang berbeda tersebut tanpa kontradiksi kausal melalui pergeseran merah ekstrem dan waktu diri.</p>
  <h4>Poin bahasan</h4><p>Waktu diri τ jatuh bebas yang berhingga (~mikrodetik hingga detik untuk lubang hitam bermassa bintang); waktu koordinat t → ∞ yang diamati dari jauh; peredupan eksponensial jumlah foton terakhir yang keluar (benda tampak membeku lalu memudar hitam).</p>
  <h4>Definisi &amp; notasi</h4><p>Redshift eksponensial: 1 + z ∝ exp(ct / (2r_s)) untuk pengamat jauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena interval antar foton yang dipancarkan benda jatuh meregang tajam saat mendekati r_s, dalam praktiknya jumlah foton terbatas membuat pengamat jauh hanya melihat benda menghilang dalam hitungan milidetik untuk lubang hitam bermassa bintang! Prosedur penyelesaian paradoks: bedakan secara tegas waktu koordinat t (sinyal optik) vs waktu diri τ (jam yang dibawa benda).</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi lubang hitam bermassa 10 M☉, setelah benda mencapai jarak dekat horizon, waktu peluruhan eksponensial sinyal optik e^(−ct/(2r_s)) hanya sekitar ~0,1 ms sehingga lubang hitam segera tampak gelap sempurna. Latihan: sebutkan mengapa pengamat yang jatuh bebas tidak pernah melihat jam tangannya berhenti di horizon.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan paradoks informasi kuantum Hawking berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskusi pergeseran merah gravitasi di Bab 17. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Geodesik Schwarzschild: Potensial Efektif Orbit Masif dan Foton</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan vektor Killing (Bab 3F) untuk mereduksi seluruh dinamika orbit partikel bermassa maupun foton di sekitar massa bulat menjadi persoalan mekanika 1D berpotensial efektif.</p>
  <details>
  <summary><h3>A. Konstanta Gerak E dan L dari Simetri Metrik</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ketiadaan t dan φ pada metrik Schwarzschild untuk menulis persamaan energi radial satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan gerak radial (dr/dλ)² + V_eff(r) = E²/c² bagi partikel bermassa dan foton.</p>
  <h4>Poin bahasan</h4><p>Gerak bidang datar di bidang ekuator (θ = π/2); konstanta energi spesifik E = (1 − r_s/r)c²(dt/dλ) dan momentum sudut spesifik L = r²(dφ/dλ); faktor κ_norm = 1 (partikel bermassa, λ = τ) dan κ_norm = 0 (foton).</p>
  <h4>Definisi &amp; notasi</h4><p>κ_norm = −g_μν (dx^μ/dλ)(dx^ν/dλ)/c² (bernilai 1 untuk masif, 0 untuk foton).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi E dan L ke kondisi normalisasi empat-kecepatan menghasilkan ½(dr/dλ)² + V_eff(r) = ½(E²/c²), dengan V_eff(r) = ½κ_norm c²(1 − r_s/r) + ½(1 − r_s/r)(L²/r²). Prosedur: analisis titik ekstrem dV_eff/dr = 0 untuk mencari orbit lingkaran stabil maupun tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Hanya ada satu suku baru yang membedakan potensi efektif Schwarzschild dari mekanika Newton, yaitu suku kubik menarik −GML²/(c²r³)! Latihan: tunjukkan bahwa bila kita membuang suku relativistik r_s/r pada bagian L²/r², kita kembali tepat ke potensial efektif orbit Kepler Newtonian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan orbit miring di luar bidang ekuator karena simetri bola selalu mengizinkan rotasi koordinat ke θ = π/2.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada Subbab B–F dan uji perihelion Merkurius (Bab 16). <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>B. Potensial Efektif Partikel Bermassa dan Suku Penarik −GML²/(c²r³)</h3></summary>
  <p><strong>Catatan:</strong> Membedah bentuk kurva V_eff(r) yang memiliki sumur stabil (orbit elips/lingkaran) sekaligus puncak penghalang menuju keruntuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa di relativitas umum partikel bermassa dengan momentum sudut tak-nol tetap dapat jatuh ke r = 0.</p>
  <h4>Poin bahasan</h4><p>Dalam Newton, penghalang sentrifugal L²/(2r²) → +∞ mencegah tabrakan langsung; dalam GR, suku −GML²/(c²r³) mendominasi di jarak amat dekat sehingga menarik puncak ke nilai berhingga lalu anjlok menuju −∞ di r → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>V_eff(r) = −GM/r + L²/(2r²) − GML²/(c²r³) (versi dikurangi energi diam ½c²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Puncak potensial muncul bila L ≥ √3·r_s·c = √12·GM/c; jika energi partikel melebihi puncak tersebut, partikel pasti jatuh melintasi horizon menuju singularitas. Prosedur: gambar atau evaluasi V_eff untuk tiga rezim momentum sudut (L kurang dari L_c, L = L_c, L lebih dari L_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Efek penarik kubik −GML²/(c²r³) inilah yang bertanggung jawab atas presesi maju perihelion Merkurius maupun batas stabilitas orbit terdalam di sekitar lubang hitam. Latihan: sebutkan syarat pada nilai energi E agar sebuah partikel uji membentuk orbit terikat (bound orbit) dan tidak lepas ke tak hingga.</p>
  <h4>Batas Cakupan</h4><p>Efek pasang surut bintang berdiameter besar (limit Roche) di luar cakupan titik uji.</p>
  <h4>Keterkaitan</h4><p>Langsung melahirkan penurunan jari-jari ISCO di Subbab C. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>C. Orbit Lingkaran Stabil Terdalam (ISCO) di r = 6GM/c²</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan secara aljabar batas akhir orbit lingkaran stabil di sekitar lubang hitam Schwarzschild.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan nilai r_ISCO = 3 r_s = 6GM/c² dari syarat dV_eff/dr = 0 dan d²V_eff/dr² = 0.</p>
  <h4>Poin bahasan</h4><p>Turunan pertama menghasilkan persamaan kuadrat r² − (2L²/(r_s c²))r + 3L²/c² = 0; syarat diskriminan nol untuk titik belok (penggabungan orbit stabil dan tak stabil); nilai energi ikat ~5,72% massa diam.</p>
  <h4>Definisi &amp; notasi</h4><p>ISCO: Innermost Stable Circular Orbit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat akar kembar persamaan kuadrat memberikan L_ISCO = √3·r_s·c dan r_ISCO = 3 r_s = 6GM/c². Prosedur: masukkan r_ISCO ke energi spesifik orbit lingkaran E/(mc²) = (1 − r_s/r)/√(1 − 3r_s/(2r)) sehingga pada r_ISCO = 3 r_s diperoleh E/(mc²) = (2/3)/√(1/2) = 2√2/3 ≈ 0,9428 (energi ikat ≈ 5,72%).</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi r = 3 r_s memberi E/(mc²) = (2/3)/√(1/2) = 2√2/3 ≈ 0,9428; artinya materi di piringan akresi lubang hitam tak berputar dapat memancarkan hingga ~5,72% dari energi diam mc² sebelum jatuh ke horizon! Latihan: hitung nilai jari-jari r_ISCO dalam satuan kilometer bagi lubang hitam Schwarzschild bermassa 10 M☉.</p>
  <h4>Batas Cakupan</h4><p>Pada lubang hitam berputar Kerr (Buku 54), r_ISCO prograde dapat menyusut hingga GM/c².</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada penjelasan tepi dalam piringan akresi dan batas akhir inspiral. <strong>Sumber:</strong> Carroll (2004, Bab 5); Misner, Thorne, &amp; Wheeler (1973, Bab 25).</p>
  </details>
  <details>
  <summary><h3>D. Geodesik Foton dan Bola Foton (Photon Sphere) di r = 3GM/c²</h3></summary>
  <p><strong>Catatan:</strong> Membedah potensial efektif tak bermassa (κ_norm = 0) dan menemukan orbit melingkar tak stabil cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa orbit lingkaran foton berada tepat di r_ph = 1,5 r_s = 3GM/c² dan mendefinisikan parameter dampak kritis b_c.</p>
  <h4>Poin bahasan</h4><p>Potensial efektif foton V_eff(r) = (1 − r_s/r)(L²/r²); puncak tunggal tak stabil pada dV_eff/dr = 0 → r_ph = 1,5 r_s; parameter dampak b = cL/E dengan nilai kritis b_c = (3√3/2)r_s ≈ 2,598 r_s.</p>
  <h4>Definisi &amp; notasi</h4><p>r_ph = 3GM/c² = 1,5 r_s: jari-jari bola foton; b_c = 3√3 GM/c² ≈ 5,196 GM/c²: parameter dampak kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk foton datang dari jauh: bila b kurang dari b_c, foton tertangkap masuk ke lubang hitam; bila b lebih dari b_c, foton dibelokkan lalu kembali ke tak hingga. Prosedur: evaluasi r_ph dan b_c sebagai ukuran bayangan gelap lubang hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Akibat kelengkungan ruang yang membelokkan cahaya keluar, ukuran tampak 'bayangan lubang hitam' yang dilihat pengamat jauh adalah R_shadow = b_c ≈ 2,6 r_s—lebih besar 2,6 kali lipat dibanding jari-jari horizonnya sendiri! Latihan: hitung nilai b_c dalam satuan km bagi lubang hitam Sgr A* bermassa ~4×10⁶ M☉.</p>
  <h4>Batas Cakupan</h4><p>Pencitraan interferometri radio VLBI (Event Horizon Telescope) dibahas dalam studi lubang hitam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman lensa gravitasi kuat dan bayangan lubang hitam. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Orbit Angular u(φ) dan Koreksi Relativistik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah koordinat radial r menjadi u = 1/r untuk menyiapkan perhitungan langsung anomali perihelion Merkurius dan pembelokan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan Binet relativistik d²u/dφ² + u = GM/L² + (3GM/c²)u² untuk partikel bermassa.</p>
  <h4>Poin bahasan</h4><p>Penggantian variabel u = 1/r dan aturan rantai dr/dλ = −L(du/dφ); perbandingan langsung terhadap persamaan elips Newtonian d²u/dφ² + u = GM/L²; bentuk foton d²u/dφ² + u = (3GM/c²)u².</p>
  <h4>Definisi &amp; notasi</h4><p>u = 1/r (m⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Binet GR: d²u/dφ² + u = (κ_norm GM/L²) + (3GM/c²)u². Prosedur penyelesaian gangguan: selesaikan orde nol (elips Kepler atau garis lurus) → masukkan kembali ke suku kecil (3GM/c²)u² untuk membaca koreksi orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kekuatan metode Binet adalah kesederhanaannya: satu baris persamaan diferensial mampu menghasilkan dua pengujian klasik terbesar relativitas umum—perihelion Merkurius (Bab 16A) dan pembelokan cahaya (Bab 16C)! Latihan: tunjukkan bahwa solusi orde nol dari persamaan foton d²u/dφ² + u = 0 adalah garis lurus u = (sin φ)/b.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan solusi eksak berbasis fungsi eliptik Weierstrass.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada dua perhitungan utama Bab 16. <strong>Sumber:</strong> Carroll (2004, Bab 5); Einstein (1915, Sitzungsber. 831).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Batas Jari-Jari Kritis Schwarzschild</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh jari-jari kunci yang mengatur perilaku cahaya dan materi di sekitar lubang hitam tak berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan dan membedakan fungsi fisis r = 0, r_s, r_ph, b_c, dan r_ISCO.</p>
  <h4>Poin bahasan</h4><p>r = 0 (singularitas fisis); r_s = 2GM/c² (horizon peristiwa); r_ph = 3GM/c² (bola foton tak stabil); b_c ≈ 5,20 GM/c² (radius bayangan tampak); r_ISCO = 6GM/c² (orbit lingkaran stabil terdalam).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan dimensi terhadap satuan alami massa geometris M_geom = GM/c².</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan nilai tepat: 0 → 2M (horizon) → 3M (bola foton) → 3√3 M (bayangan) → 6M (ISCO). Prosedur: jadikan patokan cepat saat memverifikasi hasil soal maupun interpretasi simulasi astrofisika.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lubang hitam 10 M☉ (M_geom ≈ 14,77 km): horizon di ~29,5 km, bola foton di ~44,3 km, radius bayangan di ~76,8 km, dan ISCO di ~88,6 km. Latihan: sebutkan mengapa cahaya yang melintas di r = 4M masih mungkin kembali ke luar angkasa bila sudut tembaknya cukup tangensial.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan ergosfer maupun horizon Cauchy milik solusi Kerr (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman geometris sebelum masuk ke pengujian empiris Bab 16–17. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Klasik Tata Surya: Perihelion Merkurius dan Pembelokan Cahaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara langsung dua bukti historis paling menentukan bagi penerimaan relativitas umum: pergeseran perihelion Merkurius (1915) dan pembelokan cahaya gerhana (1919).</p>
  <details>
  <summary><h3>A. Penurunan Pergeseran Perihelion Orbit Elips</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar sudut maju perihelion Δφ per revolusi dari persamaan Binet relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus Δφ = 6πGM / (a(1 − e²)c²) dan memaknai ketergantungannya pada sumbu semi-mayor a dan eksentrisitas e.</p>
  <h4>Poin bahasan</h4><p>Metode gangguan linier u = u₀ + u₁; kemunculan suku resonansi cos φ yang mendorong pergeseran sudut; periode sudut melampaui 2π sebesar Δφ.</p>
  <h4>Definisi &amp; notasi</h4><p>a: sumbu semi-mayor elips (m); e: eksentrisitas orbit; Δφ: sudut presesi per satu putaran (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi solusi elips u₀ = (1 + e cos φ)/p dengan p = a(1 − e²) ke suku gangguan (3GM/c²)u² menghasilkan suku resonansi (6GMe/(p²c²))cos φ → Δφ = 6πGM / (a(1 − e²)c²) = 3π r_s / (a(1 − e²)). Prosedur: hitung Δφ dalam radian per orbit → konversi ke detik busur per abad.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin dekat orbit ke Matahari (a kecil) dan semakin lonjong (e mendekati 1), semakin besar presesi relativistik per putaran—sehingga Merkurius menjadi kandidat paling ideal di Tata Surya! Latihan: bandingkan faktor 1/(a^(5/2)(1−e²)) untuk laju per abad antara Merkurius dan Venus.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gangguan tarikan planet-planet lain (Venus, Bumi, Jupiter) yang menyumbang ~532 detik busur/abad pada Merkurius.</p>
  <h4>Keterkaitan</h4><p>Langsung dihitung numerik pada Subbab B. <strong>Sumber:</strong> Einstein (1915, Sitzungsber. 831); Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Numerik Merkurius: 43 Detik Busur per Abad</h3></summary>
  <p><strong>Catatan:</strong> Melakukan perhitungan lengkap anomali perihelion Merkurius memakai data orbit nyata Tata Surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rumus Δφ untuk Merkurius dan memperoleh hasil ~42,98 detik busur per abad.</p>
  <h4>Poin bahasan</h4><p>Data orbit Merkurius: a ≈ 5,791×10¹⁰ m, e ≈ 0,2056, periode P ≈ 87,969 hari (415,2 revolusi/abad); r_s Matahari ≈ 2953 m; konversi 1 rad ≈ 206.265 detik busur; kesesuaian dengan residu observasi ~43″/abad.</p>
  <h4>Definisi &amp; notasi</h4><p>1 abad Julian = 36.525 hari; 1 radian = 180×3600/π ≈ 206.265″.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δφ per orbit = 3π(2953) / [5,791×10¹⁰(1 − 0,2056²)] ≈ 5,02×10⁻⁷ rad ≈ 0,1035″/orbit. Dikalikan 415,2 orbit/abad memberi ≈ 42,98″/abad! Prosedur: selalu tampilkan perbandingan nilai GR terhadap ketidakpastian pengamatan modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai klasik 43″/abad yang dihitung Einstein pada November 1915 cocok persis dengan angka modern 42,98″/abad tanpa satu pun parameter bebas yang disetel! Latihan: gunakan rumus yang sama untuk memperkirakan presesi perihelion Bumi (a = 1,496×10¹¹ m, e = 0,0167, 100 orbit/abad; hasil ~3,8″/abad).</p>
  <h4>Batas Cakupan</h4><p>Presesi quadrupole jendela Matahari (J₂) hanya disebut sebagai koreksi kecil modern.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keberhasilan empiris pertama persamaan medan Einstein. <strong>Sumber:</strong> Einstein (1915, Sitzungsber. 831); Classics Review (2026).</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Pembelokan Cahaya di Dekat Benda Masif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut defleksi total Δθ = 4GM/(bc²) dari persamaan orbit foton Schwarzschild.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus Δθ = 4GM/(bc²) = 2r_s/b dan membandingkannya dengan prediksi naif Newtonian.</p>
  <h4>Poin bahasan</h4><p>Solusi garis lurus u₀ = (sin φ)/b; substitusi ke suku gangguan (3GM/c²)u² memberi solusi u₁ = (GM/(b²c²))(1 + cos²φ); evaluasi batas u → 0 saat φ → −δ dan π + δ; defleksi total 2δ.</p>
  <h4>Definisi &amp; notasi</h4><p>b: parameter dampak jarak terdekat garis lurus tak terganggu (m); Δθ: sudut defleksi (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat r → ∞ (u → 0), sin φ ≈ −δ sehingga −δ/b + 3GM/(b²c²) ≈ 0 → δ = 2GM/(bc²) (perhatikan suku cos²φ = 1 + (1 − sin²φ) memberi faktor total 2GM/(bc²)). Sudut total dari −∞ ke +∞ adalah Δθ = 2δ = 4GM/(bc²) = 2r_s/b. Prosedur: masukkan massa M dan radius minimum b.</p>
  <h4>Contoh &amp; latihan</h4><p>Tepat di tepi Matahari (b = R☉ ≈ 6,96×10⁸ m, r_s ≈ 2953 m), Δθ = 2 × 2953 / (6,96×10⁸) ≈ 8,49×10⁻⁶ rad ≈ 1,75″—tepat dua kali lipat prediksi Newtonian (~0,87″)! Latihan: hitung sudut pembelokan cahaya bintang yang menyerempet tepat tepi planet Jupiter (M_J ≈ 1,898×10²⁷ kg, R_J ≈ 7,15×10⁷ m).</p>
  <h4>Batas Cakupan</h4><p>Untuk foton yang melintasi dekat bola foton (b ≈ b_c), pendekatan orde pertama gagal dan defleksi dapat melingkar berkali-kali.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembahasan lensa gravitasi tipis pada Bab 18B. <strong>Sumber:</strong> Carroll (2004, Bab 5); Classics Review (2026).</p>
  </details>
  <details>
  <summary><h3>D. Ekspedisi Gerhana 1919 dan Verifikasi Radio VLBI Modern</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri sejarah verifikasi eksperimental pembelokan cahaya mulai dari Eddington–Dyson hingga quasar radio modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memaparkan mengapa pengukuran radio VLBI modern jauh melampaui ketelitian fotografi gerhana 1919.</p>
  <h4>Poin bahasan</h4><p>Ekspedisi Pulau Principe (Eddington) dan Sobral Brasil (Dyson) pada gerhana 29 Mei 1919; keterbatasan atmosfer dan pelat fotografi (~10–20% galat); presisi modern VLBI (Very Long Baseline Interferometry) di bawah 0,01% terhadap prediksi GR.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter PPN γ: menguji defleksi melalui Δθ = (1 + γ)/2 · (4GM/(bc²)), dengan γ = 1 dalam GR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran presisi quasar yang melintas di belakang Matahari mengunci nilai γ pada kisaran 1,0000 ± 0,0001 (khususnya uji Cassini). Prosedur evaluasi: bandingkan galat sistematis atmosfer korona matahari pada optik vs frekuensi radio ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Di tahun 1919, pengumuman bahwa cahaya bintang bergeser ~1,75″ melambungkan teori Einstein ke halaman depan surat kabar dunia; kini pengukuran radio modern membuktikannya ribuan kali lebih presisi. Latihan: sebutkan mengapa pengamatan radio tidak perlu menunggu terjadinya gerhana Matahari total.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian korelasi sinyal antena interferometer VLBI.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seri uji parameter PPN (Bab 17). <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  </details>
  <details>
  <summary><h3>E. Presisi Bintang S2 di Pusat Galaksi sebagai Uji Schwarzschild Modern</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan versi skala raksasa uji perihelion Merkurius pada bintang yang mengorbit Sgr A*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan skala kekuatan medan bintang S2 di sekitar Sgr A* terhadap Merkurius di sekitar Matahari.</p>
  <h4>Poin bahasan</h4><p>Massa Sgr A* (~4,3×10⁶ M☉); orbit bintang S2 dengan pendekatan terdekat ~120 SA (~1400 r_s) dan kecepatan puncak ~7600 km/s (~2,5% c); pengamatan pergeseran Schwarzschild ~12 menit busur per revolusi (~16 tahun) oleh kolaborasi GRAVITY.</p>
  <h4>Definisi &amp; notasi</h4><p>Presesi Schwarzschild S2 ≈ 12′ per orbit (sekitar 6700× lebih besar per orbit dibanding Merkurius!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menggunakan rumus yang sama Δφ = 3π r_s / (a(1 − e²)), lonjakan nilai r_s/(a(1−e²)) sebesar empat orde magnitudo langsung menghasilkan presesi orde menit busur yang dapat dilacak teleskop VLT. Prosedur: periksa konsistensi pergeseran merah gravitasi dan presesi orbit serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Orbit bintang S2 di jantung Bima Sakti memperluas jangkauan validitas rumus Schwarzschild dari skala Tata Surya ke rezim lubang hitam supermasif! Latihan: hitung rasio v/c bintang S2 pada titik terdekat jika kecepatan puncaknya sekitar 7600 km/s.</p>
  <h4>Batas Cakupan</h4><p>Diskusi pengaruh spin lubang hitam Sgr A* (Kerr) masuk ranah Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori klasik 1915 dengan astrofisika observasional terkini. <strong>Sumber:</strong> Carroll (2004, Bab 5); GRAVITY Collaboration (2020, A&amp;A 636, L5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pergeseran Merah Gravitasi, Dilatasi Waktu, dan Tunda Shapiro</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tiga efek relativistik yang menyangkut laju waktu dan perjalanan cahaya dalam medan gravitasi Schwarzschild.</p>
  <details>
  <summary><h3>A. Dilatasi Waktu Gravitasi dari Komponen g_tt</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan laju detak dua jam atom diam yang berada pada ketinggian berbeda di dalam sumur gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan laju detak jam atom berdasarkan rumus dτ/dt = √(1 − r_s/r).</p>
  <h4>Poin bahasan</h4><p>Pengamatan jam bawah (dekat massa) yang berdetak lebih lambat dibanding jam atas; aproksimasi medan lemah Δτ/τ ≈ ΔΦ/c² = gh/c² untuk tinggi h kecil di Bumi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δτ/τ: perbedaan fraksional laju waktu; g = 9,81 m/s².</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan dua jam diam di r₁ dan r₂ memberi dτ₂/dτ₁ = √(1 − r_s/r₂) / √(1 − r_s/r₁). Untuk beda ketinggian kecil h ≪ R⊕, aproksimasi linier memberi (dτ₂ − dτ₁)/dτ₁ ≈ gh/c². Prosedur: masukkan h dan g → konversi perbedaan waktu per hari dengan mengalikan 86.400 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih ketinggian 1 meter saja di Bumi menyebabkan jam atas berdetak lebih cepat sekitar gh/c² ≈ 1,09×10⁻¹⁶ dibanding jam bawah—perbedaan yang kini rutin terukur oleh jam kisi optik strontium! Latihan: hitung perbedaan laju waktu fraksional antara permukaan laut dan puncak gunung setinggi h = 3000 m.</p>
  <h4>Batas Cakupan</h4><p>Penggabungan efek dilatasi gravitasi dengan efek kecepatan khusus GPS dibahas lengkap di Bab 18A.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk menurunkan pergeseran merah gravitasi di Subbab B. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Merah Gravitasi (Gravitational Redshift)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana foton yang merambat naik keluar dari sumur gravitasi kehilangan frekuensi terukurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter pergeseran merah z = (λ_obs − λ_emit)/λ_emit untuk cahaya yang dipancarkan dari jari-jari r₁ dan diterima di r₂.</p>
  <h4>Poin bahasan</h4><p>Hubungan 1 + z = √((1 − r_s/r₂)/(1 − r_s/r₁)); batas r₂ → ∞ memberi 1 + z = (1 − r_s/r₁)^(−1/2); makna fisik bukan sebagai 'foton melambat', melainkan perbedaan laju waktu jam pemancar dan penerima.</p>
  <h4>Definisi &amp; notasi</h4><p>z: pergeseran merah gravitasi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk emisi dari permukaan bintang lemah (r₁ = R, r₂ → ∞): z ≈ r_s/(2R) = GM/(Rc²). Prosedur: hitung z dari rasio massa/jari-jari bintang → periksa apakah pergeseran terukur melampaui lebar garis Doppler termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada permukaan Matahari, pergeseran merah gravitasi bernilai z ≈ 2,12×10⁻⁶ (setara pergeseran Doppler ~0,64 km/s). Pada bintang neutron kompak (r_s/(2R) ≈ 0,17 atau r_s/R ≈ 0,34), z melompat ke ~0,23! Latihan: hitung nilai z eksak bila foton dipancarkan tepat dari bola foton r = 1,5 r_s menuju pengamat di tak hingga.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran merah kosmologis akibat ekspansi ruang bukan topik bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mekanisme memudarnya cahaya di horizon Bab 14E. <strong>Sumber:</strong> Carroll (2004, Bab 5); Einstein (1916).</p>
  </details>
  <details>
  <summary><h3>C. Eksperimen Pound–Rebka (1959) dan Uji Jam Atom Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengulas konfirmasi laboratorium pertama pergeseran merah gravitasi memakai efek Mössbauer pada menara setinggi 22,5 meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar pergeseran frekuensi γ Fe-57 pada percobaan Pound–Rebka.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan inti ⁵⁷Fe pada menara Universitas Harvard (h = 22,5 m); pergeseran fraksional gh/c² ≈ 2,46×10⁻¹⁵; pengamatan modulasi kecepatan absorber untuk memulihkan resonansi gamma; uji lanjutan oleh Gravity Probe A (roket 10.000 km).</p>
  <h4>Definisi &amp; notasi</h4><p>Efek Mössbauer: emisi dan absorpsi sinar gamma bebas tendangan balik (recoil-free).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan: Δf/f = (9,81 × 22,5) / (2,9979×10⁸)² ≈ 2,46×10⁻¹⁵. Prosedur: kecepatan gerak absorber Doppler yang diperlukan untuk meniadakan pergeseran adalah v = c·(Δf/f) ≈ 0,74 μm/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pound dan Rebka mampu mengukur pergeseran frekuensi seperseribu triliun di gedung universitas biasa—membuktikan secara langsung berlakunya prinsip kesetaraan Einstein di Bumi! Latihan: bila percobaan serupa dilakukan pada menara setinggi h = 45 m, hitung besar kecepatan kompensasi Doppler v dalam μm/s.</p>
  <h4>Batas Cakupan</h4><p>Detail instrumentasi kriostat dan detektor sintilasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi eksperimental rumus dilatasi waktu Subbab A–B. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>D. Efek Tunda Waktu Shapiro (1964)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterlambatan perjalanan pulang-pergi sinyal radar yang melintas tipis di dekat Matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan asal geometris tunda Shapiro dari perlambatan kecepatan koordinat cahaya dr/dt = c(1 − r_s/r).</p>
  <h4>Poin bahasan</h4><p>Usulan Irwin Shapiro (1964) sebagai uji klasik keempat GR; pemantulan radar ke Venus dan Merkurius serta transponder wahana antariksa; pertambahan waktu tempuh orde ~200 μs di dekat tepi Matahari.</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_Shapiro ≈ (2r_s/c)·ln(4 r_E r_P / b²): tunda pulang-pergi orde pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari elemen garis radial ds² = 0, waktu koordinat melintas lebih lama karena jalur ruang melengkung dan jam melambat di dekat Matahari. Prosedur: masukkan jarak Bumi r_E, jarak planet r_P, dan jarak terdekat b ke Matahari.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sinyal radio yang memantul dari planet Mars di seberang Matahari (b ≈ R☉), sinyal tiba sekitar 200–250 mikrodetik lebih lambat dibanding ramalan geometri datar Euclidean! Latihan: jelaskan mengapa efek tunda Shapiro memuncak saat planet target hampir berada di belakang Matahari (konjungsi superior).</p>
  <h4>Batas Cakupan</h4><p>Uji selisih Shapiro antara gelombang gravitasi dan foton pada GW170817 dibahas pada Buku 46.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keempat uji klasik relativitas umum. <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  </details>
  <details>
  <summary><h3>E. Uji Ketepatan Wahana Cassini dan Ringkasan Pengujian GR</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pencapaian eksperimen tunda Shapiro wahana Cassini (2003) dalam mengunci parameter PPN γ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketelitian relatif keempat uji klasik relativitas umum (perihelion, defleksi, redshift, Shapiro).</p>
  <h4>Poin bahasan</h4><p>Uji Cassini pada perjalanan menuju Saturnus memakai tautan radio pita-ganda (X dan Ka) untuk menghilangkan derau plasma korona matahari; hasil γ − 1 = (2,1 ± 2,3)×10⁻⁵.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter PPN γ = 1 dalam relativitas umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunda Shapiro bergantung pada faktor (1 + γ)/2, sehingga pengukuran perubahan frekuensi selama wahana melewati konjungsi superior mengunci γ dengan galat hanya sekitar dua per seratus ribu! Prosedur perbandingan: sejajarkan uji lemah Tata Surya dengan uji medan kuat Buku 46.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesesuaian penuh keempat uji klasik hingga tingkat 10⁻⁵ menempatkan persamaan medan Einstein sebagai salah satu teori fisika paling teruji sepanjang sejarah. Latihan: sebutkan satu uji gravitasi yang TIDAK dapat dilakukan di Tata Surya sehingga membutuhkan merger lubang hitam.</p>
  <h4>Batas Cakupan</h4><p>Detail daftar parameter PPN lengkap (β, α₁, α₂, dst.) di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Membawa pembahasan menuju aplikasi kehidupan nyata sehari-hari di Bab 18. <strong>Sumber:</strong> Carroll (2004, Bab 5); Wald (1984, Bab 6).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Sederhana: GPS, Lensa Gravitasi Tipis, dan Skala Horizon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membumikan persamaan medan Einstein ke dalam aplikasi praktis yang langsung menyentuh kehidupan modern serta astronomi sehari-hari.</p>
  <details>
  <summary><h3>A. Koreksi Relativitas pada Sistem Penentu Posisi Global (GPS)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perpaduan efek dilatasi waktu gravitasi (GR) dan kecepatan (SR) pada satelit GPS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koreksi bersih +38,6 mikrodetik per hari pada jam atom satelit GPS dan kesalahannya dalam kilometer bila diabaikan.</p>
  <h4>Poin bahasan</h4><p>Parameter orbit GPS: r ≈ 26.560 km, kecepatan v ≈ 3,87 km/s; efek GR (jam lebih cepat +45,7 μs/hari); efek SR (jam lebih lambat −7,1 μs/hari); koreksi bersih +38,6 μs/hari; penyimpangan posisi ~11,6 km/hari jika tak dikoreksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_GR = +(ΔΦ/c²)·T; Δt_SR = −½(v²/c²)·T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi gabungan: Δt/T = (GM⊕/c²)(1/R⊕ − 1/r) − ½(v²/c²). Karena satelit melaju pada v² = GM⊕/r, rumusnya menyederhana menjadi (GM⊕/c²)(1/R⊕ − 3/(2r)). Prosedur: kalikan dengan 86.400 s/hari → kalikan dengan c untuk mendapatkan galat jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kesalahan waktu hanya 38,6 μs dikalikan c ≈ 3×10⁵ km/s menghasilkan penyimpangan navigasi sekitar 11,6 km setiap hari—membuat GPS sama sekali tidak berguna tanpa persamaan Einstein! Latihan: hitung besar efek GR saja (+45,7 μs/hari) dan SR saja (−7,1 μs/hari) untuk orbit satelit rendah seperti ISS (h ≈ 400 km, v ≈ 7,67 km/s) dan tentukan tanda koreksi bersihnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi eksentrisitas orbit kecil maupun atmosfer ionosfer.</p>
  <h4>Keterkaitan</h4><p>Menjadikan rumus dilatasi waktu Bab 17A langsung terpakai nyata. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>B. Lensa Gravitasi Tipis dan Cincin Einstein</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus defleksi cahaya Δθ = 4GM/(bc²) untuk memprediksi cincin cahaya sempurna ketika sumber, lensa, dan pengamat sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jari-jari sudut cincin Einstein θ_E dari massa lensa M dan jarak kosmologis.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi sumber (S), lensa (L), pengamat (O); aproksimasi sudut kecil lensa tipis; rumus cincin Einstein θ_E = √((4GM/c²)·(D_LS/(D_L·D_S))).</p>
  <h4>Definisi &amp; notasi</h4><p>θ_E: jari-jari sudut cincin Einstein (rad atau detik busur); D_L, D_S, D_LS: jarak diameter sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari geometri segitiga kecil, θ·D_S = β·D_S + Δθ(b)·D_LS dengan b = θ·D_L. Pada kesejajaran sempurna (β = 0), penyelesaian untuk θ langsung memberi θ_E. Prosedur: masukkan massa lensa dan jarak untuk memperkirakan ukuran cincin atau busur gambar ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk galaksi lensa bermassa ~10¹¹ M☉ pada jarak ~1 Gpc (dengan D_LS/D_S ≈ 0,5), cincin Einstein memiliki radius sudut orde ~1 detik busur—tepat di rentang ketajaman teleskop Hubble dan JWST! Latihan: hitung nilai θ_E dalam detik busur untuk lensa bermassa 1 M☉ di jarak 4 kpc dengan sumber di 8 kpc (mikrolensa Galaksi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan lensa kuat non-simetris maupun kurva kaustik.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan rumus pembelokan cahaya Bab 16C ke skala galaksi. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>C. Mikrolensa Gravitasi untuk Mendeteksi Objek Gelap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembesaran cahaya sementara saat bintang/planet tak tampak melintas di depan bintang latar menjadi alat pencari eksoplanet dan lubang hitam terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor perbesaran cahaya kurva Paczyński A(u) berdasarkan jarak sudut u dalam satuan θ_E.</p>
  <h4>Poin bahasan</h4><p>Skala sudut terlalu kecil (mili-detik busur) untuk dilihat sebagai cincin terpisah; lonjakan kecerahan simetris khas akibat fokus cahaya; pemanfaatan anomali puncak ganda untuk menemukan eksoplanet.</p>
  <h4>Definisi &amp; notasi</h4><p>u = β/θ_E: pemisahan sudut ternormalisasi; A(u) = (u² + 2) / (u√(u² + 4)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat lensa melintas tepat di garis pandang (u → 0), perbesaran A meningkat tajam; saat u = 1 (jarak satu jari-jari Einstein), A = 3/√5 ≈ 1,34. Prosedur: cocokkan durasi melintas t_E = θ_E/μ dan puncak perbesaran A_max untuk menaksir massa objek lensa.</p>
  <h4>Contoh &amp; latihan</h4><p>Mikrolensa gravitasi merupakan satu-satunya metode yang mampu mendeteksi lubang hitam bermassa bintang terisolasi maupun planet pengembara yang tak memancarkan cahaya sama sekali. Latihan: hitung perbesaran cahaya A(u) bila sebuah lensa melintas pada pemisahan minimum u = 0,2.</p>
  <h4>Batas Cakupan</h4><p>Analisis efek paralaks satelit dan lensa biner kompleks tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab B pada rezim lensa bermassa kecil. <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>D. Skala Kerapatan Pembentuk Horizon dan Paradoks Lubang Hitam Raksasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara intuitif mengapa kepadatan rata-rata yang diperlukan untuk membentuk lubang hitam turun drastis seiring naiknya massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat massa rata-rata ρ_BH = 3M/(4πr_s³) dan menunjukkan kesebandingannya dengan M⁻².</p>
  <h4>Poin bahasan</h4><p>Penggunaan rumus r_s = 2GM/c² ke dalam rumus volume bola; perbandingan kepadatan lubang hitam bermassa Bumi vs Matahari vs supermasif 10⁹ M☉.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_BH = 3c⁶ / (32π G³ M²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena V ∝ r_s³ ∝ M³, rapat massa rata-rata memenuhi ρ_BH ∝ M/M³ = M⁻². Prosedur: substitusi massa M dalam kelipatan M☉ memakai patokan ρ_BH(M☉) ≈ 1,85×10¹⁹ kg/m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang hitam bermassa Matahari membutuhkan kepadatan lebih tinggi dari inti atom (~10¹⁹ kg/m³), tetapi lubang hitam supermasif bermassa ~1,4×10⁸ M☉ memiliki rapat rata-rata setara kepadatan AIR (~1000 kg/m³)! Latihan: hitung berapa massa lubang hitam yang rapat rata-ratanya sama dengan kerapatan udara di permukaan laut (~1,2 kg/m³).</p>
  <h4>Batas Cakupan</h4><p>Kepadatan rata-rata ini hanya skala geometris M/V_horizon; di dalam vakum Schwarzschild seluruh kelengkungan terkonsentrasi di r = 0.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan mengapa gaya pasang surut di horizon lubang hitam supermasif sangat lembut (Bab 14A). <strong>Sumber:</strong> Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>E. Simulasi Visual Sederhana: Lembar Karet vs Geometri 4D</h3></summary>
  <p><strong>Catatan:</strong> Mengkritisi secara ilmiah analogi klasik 'lembar karet yang melengkung' dan mengusulkan cara visualisasi yang lebih jujur secara fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan dua kelemahan fatal analogi lembar karet dan menjelaskan mengapa kelengkungan waktu (g_tt) jauh lebih dominan di Bumi.</p>
  <h4>Poin bahasan</h4><p>Kelemahan 1: analogi lembar karet memakai gravitasi Bumi di bawahnya untuk menjelaskan gravitasi (penalaran melingkar); kelemahan 2: hanya memperlihatkan kelengkungan ruang 2D sambil menyembunyikan pelambatan waktu g_tt yang sebenarnya paling dirasakan benda jatuh pelan.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram embedding Flamm's paraboloid: irisan ruang t = konstan, θ = π/2 dari metrik Schwarzschild.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan paraboloid Flamm adalah z(r) = 2√(r_s(r − r_s)) untuk r ≥ r_s; permukaan ini hanya menggambarkan kelengkungan spasial murni, bukan kelengkungan waktu. Prosedur edukasi: gunakan diagram kerucut cahaya miring dan perbandingan jam atom saat mengajar konsep GR.</p>
  <h4>Contoh &amp; latihan</h4><p>Di permukaan Bumi, gerak jatuh buah apel dipicu terutama oleh komponen waktu g_tt (≈ 10⁻⁹) bukan oleh penyusutan ruang murni yang tak kasatmata bagi benda bergerak lambat. Latihan: sebutkan satu keunggulan dan satu kekurangan paraboloid Flamm sebagai alat peraga pembelajaran relativitas umum.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan panduan pembuatan simulasi grafik 3D berbasis kode.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketajaman konsep pedagogis sebelum penutup buku di Bab 19. <strong>Sumber:</strong> Carroll (2004, Bab 5); Misner, Thorne, &amp; Wheeler (1973, Bab 23).</p>
  <h4>Kesalahan umum</h4><p>Menganggap diagram corong lubang hitam menggambarkan lubang fisik yang menjatuhkan benda ke dimensi bawah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Batas Validitas, Non-Linearitas, dan Sintesis Geometri sebagai Gravitasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pencapaian struktur logis persamaan medan Einstein, mengenali batas keberlakuan klasik di dekat singularitas dan skala kuantum, serta membuka jalur lanjutan menuju kosmologi, gelombang gravitasi, dan lubang hitam Kerr.</p>
  <details>
  <summary><h3>A. Batas Validitas Klasik di Skala Planck</h3></summary>
  <p><strong>Catatan:</strong> Menghitung skala panjang, waktu, dan massa tempat efek gravitasi kuantum diperkirakan mengambil alih persamaan Einstein klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi nilai panjang Planck ℓ_P, waktu Planck t_P, dan massa Planck M_P dari kombinasi G, c, dan ℏ.</p>
  <h4>Poin bahasan</h4><p>Konflik antara ruang-waktu kontinu mulus GR dan prinsip ketidakpastian Heisenberg; kemunculan skala ℓ_P = √(ℏG/c³) ≈ 1,616×10⁻³⁵ m, t_P ≈ 5,39×10⁻⁴⁴ s, dan M_P ≈ 2,176×10⁻⁸ kg.</p>
  <h4>Definisi &amp; notasi</h4><p>ℏ = 1,0546×10⁻³⁴ J·s: konstanta Planck tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis dimensi: samakan [G^a · ℏ^b · c^d] dengan panjang/waktu/massa → selesaikan sistem persamaan linier untuk memperoleh (a, b, d). Pada jarak ~ℓ_P, panjang gelombang Compton benda bermassa M setara dengan jari-jari Schwarzschild-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>Energi Planck setara ~1,22×10¹⁹ GeV—sekitar 15 orde magnitudo di atas energi tumbukan LHC, menandakan bahwa persamaan Einstein klasik luar biasa akurat pada seluruh skala astrofisika di luar inti singularitas dan momen awal Big Bang. Latihan: cek dimensi eksak kombinasi √(ℏG/c³) dalam satuan SI untuk memverifikasi hasilnya berupa meter.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teori dawai, loop quantum gravity, maupun gravitasi asimtotik aman secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas fundamental singularitas r = 0 yang ditemui pada Bab 14. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 14).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Singularitas Secara Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa singularitas r = 0 bukan sekadar akibat asumsi simetri bola sempurna Schwarzschild.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan gagasan utama teorema singularitas Penrose (1965) tentang ketidaklengkapan geodesik di dalam permukaan terperangkap.</p>
  <h4>Poin bahasan</h4><p>Kekhawatiran awal bahwa sedikit asimetri saat runtuhan bintang akan menghindari singularitas; munculnya konsep permukaan terperangkap (trapped surface) saat kedua cabang cahaya masuk dan keluar menyusut luasnya; konsekuensi tak terelakkan bagi teori klasik jika kondisi energi berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Geodesic incompleteness: berakhirnya lintasan benda/cahaya dalam waktu diri atau parameter affine berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat utama teorema Penrose: (1) ruang-waktu hiperbolik global; (2) kondisi energi nol (NEC: R_μν k^μ k^ν ≥ 0); (3) keberadaan permukaan terperangkap tertutup. Prosedur kesimpulan: setidaknya ada satu geodesik cahaya yang tak dapat diperpanjang tanpa batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenyataan bahwa singularitas tak terhindarkan justru menandakan bahwa persamaan medan Einstein klasik memprediksi batas validitasnya sendiri di dalam lubang hitam—memanggil teori gravitasi kuantum masa depan. Latihan: sebutkan syarat fisis mana dari ketiga syarat Penrose yang berpotensi dilanggar oleh efek mekanika kuantum.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian matematis lengkap teorema Penrose–Hawking tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kondisi energi (Bab 11) dengan struktur horizon (Bab 14). <strong>Sumber:</strong> Wald (1984, Bab 9); Carroll (2004, Bab 5).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Gravitasi Sulit Dikuantisasi Secara Naif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kualitatif sifat renormalisasi elektrodinamika kuantum (QED) terhadap gravitasi Einstein–Hilbert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan arti fisis fakta bahwa konstanta kopling Newton G memiliki dimensi massa negatif (−2) dalam satuan alami.</p>
  <h4>Poin bahasan</h4><p>Di satuan alami (ℏ = c = 1), konstanta struktur halus α tak berdimensi sehingga QED renormalizable; sebaliknya [G] = M⁻² mengakibatkan suku tak hingga baru terus bermunculan pada energi tinggi; status GR sebagai teori medan efektif (EFT) berakurasi tinggi pada energi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>EFT: Effective Field Theory; non-renormalizable (suku gangguan tumbuh sebagai (E/M_P)^n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proses tumbukan pada energi E, koreksi loop gravitasi kuantum berskala (G·E²) = (E/M_P)². Prosedur interpretasi: selama E ≪ M_P, seluruh suku koreksi kuantum dapat diabaikan secara terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada energi LHC (E ~ 10⁴ GeV), faktor (E/M_P)² hanya ~10⁻³⁰—membuktikan mengapa GR sebagai teori medan efektif klasik adalah deskripsi fenomenal bagi seluruh alam semesta teramati. Latihan: sebutkan mengapa pendekatan EFT tetap dapat menghitung koreksi kuantum kecil pada potensial Newtonian antara dua massa besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan aturan Feynman graviton ataupun divergensi dua-loop Goroff–Sagnotti.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab A mengenai batas validitas kuantum. <strong>Sumber:</strong> Carroll (2004, Bab 4).</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Solusi Lanjutan: Kerr (Buku 54) dan Keruntuhan Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah lanjutan langsung bagi pembaca yang ingin memperdalam lubang hitam berputar dan dinamika bintang runtuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tambahan fitur fisis pada solusi Kerr (Buku 54) dibandingkan Schwarzschild (Buku 50).</p>
  <h4>Poin bahasan</h4><p>Munculnya suku silang dt dφ (frame dragging / efek Lense–Thirring); ergosfer di luar horizon peristiwa; dua horizon (r_+ dan r_−); singularitas berbentuk cincin; pengingat bahwa model keruntuhan Oppenheimer–Snyder menyambung interior debu ke eksterior Schwarzschild.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter spin tak berdimensi a* = cJ/(GM²) ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat a* → 0, metrik Kerr menyusut persis kembali ke metrik Schwarzschild. Prosedur belajar berjenjang: kuasai penuh geodesik dan koordinat Kruskal Schwarzschild di Buku 50 sebelum memasuki ergosfer dan ekstraksi energi Penrose di Buku 54.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir seluruh lubang hitam nyata di alam semesta lahir dari bintang yang berputar sehingga membawa momentum sudut J signifikan; oleh sebab itu pemahaman Schwarzschild adalah prasyarat wajib menuju Buku 54. Latihan: sebutkan satu besaran fisis yang muncul pada bintang berputar yang tidak ada dalam metrik Schwarzschild.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan elemen garis Boyer–Lindquist penuh (wilayah eksklusif Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menjaga keterhubungan antar-buku yang rapi di dalam rumpun Relativitas Umum dan Gravitasi. <strong>Sumber:</strong> Carroll (2004, Bab 6); Wald (1984, Bab 6).</p>
  </details>
  <details>
  <summary><h3>E. Alternatif dan Modifikasi Gravitasi di Era Observasi Modern</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara singkat mengapa fisikawan tetap menguji modifikasi persamaan medan Einstein terhadap data kosmologi dan gelombang gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan tiga cara utama memodifikasi GR berdasarkan pelanggaran syarat teorema Lovelock.</p>
  <h4>Poin bahasan</h4><p>Menambah medan dinamis ekstra (teori skalar-tensor / Horndeski / Brans–Dicke); menambah turunan orde tinggi (teori f(R)); menambah dimensi ruang ekstra; pembatasan ketat oleh uji Cassini (Bab 17E) dan kecepatan gelombang gravitasi v_GW = c (Buku 46).</p>
  <h4>Definisi &amp; notasi</h4><p>Teori f(R): mengganti skalar R pada aksi Einstein–Hilbert dengan fungsi non-linear f(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Modifikasi apa pun wajib memulihkan prediksi GR di dalam Tata Surya (mekanisme screening seperti chameleon atau Vainshtein) sekaligus menjaga v_GW = c pada era modern. Prosedur evaluasi teori baru: uji terhadap (1) batas Newtonian, (2) Cassini γ ≈ 1, dan (3) pengamatan GW170817/GWTC.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesesuaian ketat antara pengamatan Tata Surya, bintang S2, dan gelombang gravitasi membuat ruang bagi modifikasi gravitasi klasik semakin sempit, namun pencarian penyimpangan halus terus berlanjut untuk menguak misteri energi gelap. Latihan: sebutkan satu alasan ilmiah mengapa fisikawan menguji teori f(R) meskipun GR sangat berhasil.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan medan eksplisit teori Horndeski maupun TeVeS.</p>
  <h4>Keterkaitan</h4><p>Menempatkan Buku 50 dalam lanskap riset gravitasi kontemporer. <strong>Sumber:</strong> Carroll (2004, Bab 4); Wald (1984, Bab 4).</p>
  </details>
  <details>
  <summary><h3>F. Sintesis Utuh: Dari Tensor Metrik ke Aplikasi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh alur konseptual 19 bab menjadi satu peta besar teori gravitasi geometris Einstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum secara utuh alur logika dari prinsip kesetaraan hingga verifikasi empiris dan aplikasi kehidupan sehari-hari.</p>
  <h4>Poin bahasan</h4><p>Rangkuman alur: motivasi fisika (Bab 1) → bahasa geometri &amp; metrik (Bab 2–4) → identitas Bianchi &amp; T_μν (Bab 5–6) → aksi Einstein–Hilbert &amp; struktur persamaan (Bab 7–8) → batas Newtonian &amp; Λ &amp; kondisi energi (Bab 9–11) → solusi Schwarzschild, horizon, &amp; geodesik (Bab 12–15) → uji klasik &amp; aplikasi modern (Bab 16–18) → batas kuantum (Bab 19).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan puncak buku: G_μν + Λg_μν = (8πG/c⁴)T_μν.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta verifikasi mandiri: (1) turunkan G_μν dari δS_EH; (2) periksa ∇^μ G_μν = 0; (3) pulihkan ∇²Φ = 4πGρ; (4) verifikasi R_μν = 0 pada Schwarzschild; (5) hitung 43″/abad, 1,75″, dan +38,6 μs/hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Keindahan terbesar persamaan medan Einstein terletak pada kesederhanaannya: satu baris persamaan tensor mampu menjelaskan jatuhnya sebutir apel, navigasi GPS, melengkungnya cahaya galaksi, evolusi alam semesta, hingga lahirnya lubang hitam. Latihan sintesis: buat peta satu halaman yang menghubungkan komponen (g_μν, Γ^λ_μν, R^ρ_σμν, G_μν, T_μν, Λ) dan tuliskan satu bukti observasional untuk tiap cabang uji klasik.</p>
  <h4>Batas Cakupan</h4><p>Tetap mematuhi penuh Batas Cakupan Buku 50 tanpa mengambil alih matematika murni (Bidang 01) maupun solusi Kerr (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian belajar Buku 50 secara utuh dan terintegrasi. <strong>Sumber:</strong> Einstein (1915); Schwarzschild (1916); Carroll (2004); Wald (1984); Misner, Thorne, &amp; Wheeler (1973); Planck Collaboration (2020).</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh sitasi <code>Sumber:</code> pada setiap Brief subbab merujuk langsung pada sumber primer, buku teks akademik otoritatif, dan laporan kolaborasi observasi berikut. Tanda baca halaman atau bab pada Brief menandai lokasi materi pendukung yang spesifik.</p>
<ol>
<li><strong>Carroll, S. M. (2004).</strong> <em>Spacetime and Geometry: An Introduction to General Relativity</em>. Addison-Wesley. Teks akses PDF: <a href="https://pierre.ag.gerard.web.ulb.be/textbooks/books/Carroll_GR.pdf">https://pierre.ag.gerard.web.ulb.be/textbooks/books/Carroll_GR.pdf</a></li>
<li><strong>Einstein, A. (1915).</strong> &ldquo;Die Feldgleichungen der Gravitation.&rdquo; <em>Sitzungsberichte der Preu&szlig;ischen Akademie der Wissenschaften zu Berlin</em>, hlm. 844&ndash;847 (disampaikan 25 November 1915; mencakup makalah pendahuluan 4, 11, dan 18 November 1915). Arsip &amp; konteks: <a href="https://classicsreview.org/r/einstein-1915a/">https://classicsreview.org/r/einstein-1915a/</a></li>
<li><strong>Einstein, A. (1916).</strong> &ldquo;Die Grundlage der allgemeinen Relativit&auml;tstheorie.&rdquo; <em>Annalen der Physik</em>, 354(7), 769&ndash;822.</li>
<li><strong>Hilbert, D. (1915/1916).</strong> &ldquo;Die Grundlagen der Physik.&rdquo; <em>Nachrichten von der K&ouml;niglichen Gesellschaft der Wissenschaften zu G&ouml;ttingen</em>, hlm. 395&ndash;407 (disampaikan 20 November 1915; versi revisi Maret 1916). Salinan MPIWG: <a href="https://pure.mpg.de/rest/items/item_2273751_3/component/file_2273749/content">https://pure.mpg.de/rest/items/item_2273751_3/component/file_2273749/content</a></li>
<li><strong>Schwarzschild, K. (1916).</strong> &ldquo;&Uuml;ber das Gravitationsfeld eines Massenpunktes nach der Einsteinschen Theorie.&rdquo; <em>Sitzungsberichte der Preu&szlig;ischen Akademie der Wissenschaften zu Berlin</em>, hlm. 189&ndash;196 (disampaikan 13 Januari 1916). Terjemahan/ulasan arXiv: <a href="https://arxiv.org/pdf/1411.7370">https://arxiv.org/pdf/1411.7370</a></li>
<li><strong>Misner, C. W., Thorne, K. S., &amp; Wheeler, J. A. (1973).</strong> <em>Gravitation</em>. W. H. Freeman and Company.</li>
<li><strong>Wald, R. M. (1984).</strong> <em>General Relativity</em>. University of Chicago Press.</li>
<li><strong>Planck Collaboration (2020).</strong> &ldquo;Planck 2018 results. I. Overview and the cosmological legacy of Planck.&rdquo; <em>Astronomy &amp; Astrophysics</em>, 641, A1. Salinan HAL: <a href="https://cea.hal.science/cea-02936946/file/aa33880-18.pdf">https://cea.hal.science/cea-02936946/file/aa33880-18.pdf</a></li>
<li><strong>GRAVITY Collaboration (2020).</strong> &ldquo;Detection of the Schwarzschild precession in the orbit of the star S2 near the Galactic centre massive black hole.&rdquo; <em>Astronomy &amp; Astrophysics</em>, 636, L5.</li>
<li><strong>Classics Review (2026).</strong> Arsip anotasi &amp; terjemahan ringkas makalah Einstein (1915) tentang persamaan medan gravitasi: <a href="https://classicsreview.org/r/einstein-1915a/">https://classicsreview.org/r/einstein-1915a/</a></li>
</ol>
</details>
