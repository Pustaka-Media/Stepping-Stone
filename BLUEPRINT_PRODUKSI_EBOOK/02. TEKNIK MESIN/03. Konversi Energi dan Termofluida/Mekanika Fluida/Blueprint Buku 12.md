<h1>Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN — Cabang 03. Konversi Energi dan Termofluida — Rumpun Mekanika Fluida — Blueprint Buku 12 (Slot #173).</p>
<p><strong>Tingkat Pembaca &amp; Cakupan:</strong> Sarjana tingkat akhir/magister teknik mesin, teknik kimia, dan praktisi proses. Berkas ini memuat cetak biru 18 bab (91 subbab) mencakup reologi dan model konstitutif non-Newtonian, aliran pipa laminar dan turbulen lumpur (slurry), aliran dua fasa gas–cair, persamaan Ergun dan fluidisasi Geldart, pengadukan (mixing), metode beda hingga (FDM) dan analisis stabilitas von Neumann, dasar metode volume hingga (FVM/CFD), kopling SIMPLE, turbulensi RANS, pemodelan multifasa CFD, validasi V&amp;V, serta studi kasus terpadu.</p>

<h2>Daftar Bab Buku 12</h2>
<ol>
  <li>Bab 1: Peta Fluida Kompleks, Aliran Multifasa, dan Pemodelan Numerik (6 subbab)</li>
  <li>Bab 2: Model Konstitutif Fluida Non-Newtonian (5 subbab)</li>
  <li>Bab 3: Aliran Pipa Laminar Fluida Non-Newtonian (5 subbab)</li>
  <li>Bab 4: Aliran Turbulen Non-Newtonian dan Pemompaan Lumpur (Slurry) (5 subbab)</li>
  <li>Bab 5: Aliran Dua Fasa Gas–Cair: Peta Rezim dan Variabel Dasar (5 subbab)</li>
  <li>Bab 6: Model Penurunan Tekanan Gas–Cair (5 subbab)</li>
  <li>Bab 7: Aliran Cair–Padat, Sedimentasi, dan Persamaan Ergun (5 subbab)</li>
  <li>Bab 8: Fluidisasi Partikel dan Klasifikasi Geldart (5 subbab)</li>
  <li>Bab 9: Pengantar Pencampuran (Mixing) Fluida Newtonian dan Non-Newtonian (5 subbab)</li>
  <li>Bab 10: Metode Beda Hingga (FDM) untuk Konduksi 1D (5 subbab)</li>
  <li>Bab 11: Analisis Stabilitas Numerik von Neumann dan Konsistensi (5 subbab)</li>
  <li>Bab 12: Dasar Metode Volume Hingga (FVM) dan Persamaan Konservasi CFD (5 subbab)</li>
  <li>Bab 13: Skema Diskritisasi Konveksi–Difusi dalam CFD (5 subbab)</li>
  <li>Bab 14: Kopling Tekanan–Kecepatan dan Algoritma SIMPLE (5 subbab)</li>
  <li>Bab 15: Simulasi CFD untuk Fluida Non-Newtonian dan Aliran Dua Fasa (5 subbab)</li>
  <li>Bab 16: Studi Kasus Terpadu: Reologi, Fluidisasi, dan CFD (5 subbab)</li>
  <li>Bab 17: Validasi, Kesalahan Umum, dan Praktik Terbaik CFD (5 subbab)</li>
  <li>Bab 18: Sintesis Akhir Rumpun Mekanika Fluida (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Fluida Kompleks, Aliran Multifasa, dan Pemodelan Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan empat pilar Buku 12: reologi fluida non-Newtonian, aliran dua fasa dan fluidisasi, pencampuran, serta dasar diskritisasi beda hingga dan CFD.</p>
  <details>
  <summary><h3>A. Batasan asumsi fluida Newtonian dan aliran fasa tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan persamaan klasik Navier–Stokes berviskositas konstan mulai tidak memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sistem industri yang memerlukan model reologi non-Newtonian atau multifasa.</p>
  <h4>Poin bahasan</h4><p>Hukum viskositas Newton τ = μ·γ̇; contoh fluida kompleks (lumpur, polimer, cat, darah, susu); perbedaan aliran fasa tunggal vs gas–cair dan cair–padat.</p>
  <h4>Definisi &amp; notasi</h4><p>τ tegangan geser [Pa]; γ̇ laju geser [s⁻¹]; μ viskositas dinamik [Pa·s]; η(γ̇) = τ/γ̇ viskositas tampak [Pa·s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji awal fluida: plot τ terhadap γ̇ dari uji reometer. Jika kurva tidak linear melalui titik asal (0,0) atau bergantung waktu, gunakan model non-Newtonian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cat lateks, viskositas tampak turun dari 2,5 Pa·s pada γ̇ = 1 s⁻¹ menjadi 0,08 Pa·s pada γ̇ = 1.000 s⁻¹. Memakai satu angka μ tunggal menghasilkan kesalahan rugi tekan pompa lebih dari 10× lipat. Latihan: klasifikasikan air murni 20 °C dan pasta gigi sebagai fluida Newtonian atau non-Newtonian (jawaban: air = Newtonian; pasta gigi = non-Newtonian dengan tegangan luluh).</p>
  <h4>Batas Cakupan</h4><p>Buku ini membahas pemodelan rekayasa dasar untuk fluida tak termampatkan isotermal, bukan teori polimer kuantum atau relaksasi molekular tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 01–08 rumpun Mekanika Fluida. Lanjut ke 1B (taksonomi perilaku reologi). Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluida kental secara otomatis berarti non-Newtonian (gliserin dan oli mineral murni kental tetapi tetap Newtonian).</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi fluida non-Newtonian: independen dan dependen waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan perilaku aliran berdasarkan hubungan τ–γ̇ dan riwayat geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fluida pseudoplastik, dilatan, Bingham, tiksotropik, reopektik, dan viskoelastik.</p>
  <h4>Poin bahasan</h4><p>Independen waktu (shear-thinning, shear-thickening, viscoplastic); dependen waktu (thixotropic, rheopectic); viskoelastik (mengingat deformasi elastis seperti adonan roti atau lelehan polimer).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_y tegangan luluh [Pa]; t_geser durasi pemaparan laju geser [s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram alir klasifikasi: (1) Ada tegangan luluh τ_y? (2) Viskositas tampak turun atau naik terhadap γ̇? (3) Viskositas berubah terhadap waktu pada γ̇ konstan?</p>
  <h4>Contoh &amp; latihan</h4><p>Pasta saus tomat mengalami penurunan viskositas saat dikocok lalu pulih perlahan saat didiamkan (tiksotropik sekaligus memiliki tegangan luluh). Latihan: tentukan perbedaan kunci antara pseudoplastik murni dan tiksotropik (jawaban: pseudoplastik bergantung laju geser saja; tiksotropik juga bergantung durasi/riwayat geser).</p>
  <h4>Batas Cakupan</h4><p>Sebagian besar model perpipaan sederhana pada Bab 2–4 memfokuskan analisis tunak independen waktu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A. Dasar model Power-Law dan Bingham pada Bab 2. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sifat pengenceran geser (shear-thinning) dengan tiksotropi tanpa memeriksa uji pemulihan waktu.</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan reometri dan teknik pengukuran kurva alir</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori reologi dengan instrumen uji laboratorium: kapiler, silinder koaksial, dan cone-and-plate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan data mentah torsi–putaran menjadi kurva viskositas tampak η(γ̇).</p>
  <h4>Poin bahasan</h4><p>Prinsip viskometer rotasional Couette; reometer kerucut-pelat (laju geser seragam); reometer kapiler untuk γ̇ tinggi; koreksi Rabinowitsch pada dinding pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Ω kecepatan sudut putaran [rad/s]; M torsi terukur [N·m]; γ̇ = Ω/α_cone untuk kerucut sudut kecil α_cone [rad].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada cone-and-plate radius R: τ = 3M/(2πR³), γ̇ = Ω/α_cone, η = τ/γ̇. Ukur minimal 10 titik merata pada skala logaritmik γ̇.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk reometer cone-and-plate R = 0,025 m, α_cone = 0,035 rad (2°), bila Ω = 3,5 rad/s dan M = 0,002 N·m, maka γ̇ = 100 s⁻¹, τ = 3(0,002)/(2π×0,025³) = 61,1 Pa, dan η = 0,611 Pa·s. Latihan: hitung γ̇ jika Ω dinaikkan menjadi 14 rad/s (jawaban: 400 s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Data dari gelas ukur sederhana atau cangkir viskositas Ford hanya valid sebagai indeks kontrol kualitas satu titik, bukan input desain pipa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B. Data uji menjadi input parameter Bab 2–3. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data viskositas satu titik spindle Brookfield pada laju geser tidak diketahui untuk desain sistem pipa industri.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran umum aliran dua fasa dan fluidisasi partikel</h3></summary>
  <p><strong>Catatan:</strong> Memetakan keragaman fenomena antarmuka gas–cair, cair–padat, dan unggun terfluidisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakter aliran tercampur homogen, terpisah, dan bergelembung dalam peralatan proses.</p>
  <h4>Poin bahasan</h4><p>Konsep fraksi ruang (void fraction/holdup); kecepatan superfisial; aplikasi industri (boiler, slurry tambang, reaktor fluidized bed, kolom pengering).</p>
  <h4>Definisi &amp; notasi</h4><p>α_g fraksi ruang gas [-]; j_g = Q_g/A kecepatan superfisial gas [m/s]; j_l = Q_l/A kecepatan superfisial cairan [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan total campuran j = j_g + j_l; rasio debit gas β = j_g / (j_g + j_l).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa D = 0,10 m (A = 7,854×10⁻³ m²) membawa Q_l = 0,010 m³/s dan Q_g = 0,005 m³/s: j_l = 1,27 m/s, j_g = 0,64 m/s, dan j = 1,91 m/s. Latihan: hitung rasio debit volumetrik gas β (jawaban: 0,333).</p>
  <h4>Batas Cakupan</h4><p>Fraksi ruang aktual α_g umumnya tidak sama dengan β karena adanya selip kecepatan antar-fasa (gas bergerak lebih cepat daripada cairan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A. Dikembangkan pada Bab 5–8 (aliran dua fasa &amp; fluidisasi). Rujukan: Geldart (1973), hlm. 285–292, hlm. 285–292; Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan superfisial gas j_g dengan kecepatan fasa gas aktual u_g = j_g/α_g.</p>
  </details>
  <details>
  <summary><h3>E. Peran pencampuran, beda hingga, dan pengantar CFD dalam teknik mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterkaitan antara fisika fluida kompleks dengan metode komputasi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui batas solusi analitik dan alasan industri beralih ke metode numerik FDM/FVM.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan desain tangki pengaduk (mixing); metode beda hingga (FDM) sebagai latihan stabilitas numerik 1D; metode volume hingga (FVM) sebagai inti perangkat lunak CFD komersial.</p>
  <h4>Definisi &amp; notasi</h4><p>FDM (Finite Difference Method); FVM (Finite Volume Method); bilangan Fourier jaring Fo = α·Δt/Δx²; bilangan Courant CFL = u·Δt/Δx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemodelan: persamaan konservasi diferensial → diskritisasi jaring (mesh) → solusi sistem aljabar iteratif → verifikasi dan validasi terhadap data eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan konduksi transien 1D sederhana dapat diselesaikan dengan 20 baris Python via FDM sebagai latihan awal sebelum menjalankan solver Navier–Stokes 3D komersial. Latihan: sebutkan satu keunggulan utama FVM atas FDM untuk aliran fluida (jawaban: menjamin konservasi massa dan momentum secara ketat di setiap sel kontrol).</p>
  <h4>Batas Cakupan</h4><p>Pengantar CFD di buku ini tidak menggantikan pelatihan penuh kode OpenFOAM atau ANSYS Fluent tingkat mahir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A. Menjadi jembatan ke Bab 9–17. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 1 dan 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil simulasi CFD selalu benar hanya karena kontur warnanya terlihat halus dan simetris.</p>
  </details>
  <details>
  <summary><h3>F. Peta batas cakupan terhadap Buku 08, 09, dan 10</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan batas kurikulum rumpun Mekanika Fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilah persoalan yang termasuk cakupan Buku 12 dari aliran pipa Newtonian dan saluran terbuka.</p>
  <h4>Poin bahasan</h4><p>Pipa Newtonian tunggal (Buku 08); lapisan batas dan drag eksternal benda padat (Buku 09); saluran terbuka permukaan bebas (Buku 10); reologi, dua fasa, fluidisasi, pencampuran, dan CFD dasar (Buku 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas domain: viskositas fungsi laju geser / kehadiran dua fasa / diskritisasi numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika fluida adalah air fasa tunggal di pipa bertekanan → gunakan Buku 08. Jika ada polimer/lumpur atau gas+cair → gunakan Buku 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan head loss pompa air bersih masuk Buku 08; perhitungan head loss pompa lumpur bauksit (Bingham plastic) dan pemodelan numerik FVM masuk Buku 12. Latihan: buku mana yang membahas rumus Manning untuk sungai trapesium? (jawaban: Buku 10).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perpindahan kalor radiasi atau pembakaran kimia terperinci (cabang Termodinamika/Motor Bakar).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menuju Bab 2 (Model Konstitutif Non-Newtonian). Rujukan: White &amp; Xue (2021), Bab 1; Chhabra &amp; Richardson (2008), Bab 1–4, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mencampur persamaan Darcy–Weisbach Newtonian standar untuk aliran lumpur kental bertipe Bingham.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Konstitutif Fluida Non-Newtonian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan membandingkan model matematis paling penting untuk menggambarkan hubungan tegangan geser terhadap laju geser.</p>
  <details>
  <summary><h3>A. Model Hukum Pangkat (Ostwald–de Waele)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan model dua parameter paling populer untuk fluida pengenceran geser dan penebalan geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser dan viskositas tampak dari parameter K dan n.</p>
  <h4>Poin bahasan</h4><p>Persamaan τ = K·γ̇ⁿ; perilaku pseudoplastik (n &lt; 1), Newtonian (n = 1), dan dilatan (n &gt; 1); batas asimtotik pada γ̇ → 0 dan γ̇ → ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>K indeks konsistensi [Pa·sⁿ]; n indeks perilaku aliran [-]; η(γ̇) = K·γ̇^(n−1) [Pa·s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Logaritma linier: ln(τ) = ln(K) + n·ln(γ̇). Regresi linier pada data uji menghasilkan kemiringan n dan intersep ln(K).</p>
  <h4>Contoh &amp; latihan</h4><p>Fluida polimer memiliki K = 2,5 Pa·s^0,6 dan n = 0,60. Pada γ̇ = 10 s⁻¹: τ = 2,5 × 10^0,6 = 9,95 Pa, η = 0,995 Pa·s. Pada γ̇ = 1.000 s⁻¹: τ = 2,5 × 1000^0,6 = 157,7 Pa, η = 0,158 Pa·s (turun lebih dari 6×!). Latihan: hitung η pada γ̇ = 100 s⁻¹ (jawaban: 0,396 Pa·s).</p>
  <h4>Batas Cakupan</h4><p>Model memprediksi viskositas tampak tak hingga saat γ̇ → 0 untuk n &lt; 1; gunakan hanya pada rentang laju geser uji.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B–1C. Digunakan untuk profil kecepatan pipa pada Bab 3. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §1.3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai K memiliki satuan Pa·s untuk semua nilai n (satuannya berubah menjadi Pa·sⁿ).</p>
  </details>
  <details>
  <summary><h3>B. Model Plastik Bingham (tegangan luluh)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan fluida yang berperilaku seperti padatan kaku di bawah tegangan luluh kritis τ_y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser, viskositas plastik, dan kriteria mulai mengalir fluida Bingham.</p>
  <h4>Poin bahasan</h4><p>Persamaan τ = τ_y + μ_B·γ̇ untuk |τ| &gt; τ_y dan γ̇ = 0 untuk |τ| ≤ τ_y; contoh pasta gigi, lumpur pengeboran, dan beton segar.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_y tegangan luluh Bingham [Pa]; μ_B viskositas plastik [Pa·s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kondisi: bila tegangan dinding τ_w ≤ τ_y, aliran berhenti total (V = 0). Bila τ_w &gt; τ_y, η(γ̇) = τ_y/γ̇ + μ_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Lumpur memiliki τ_y = 12 Pa dan μ_B = 0,04 Pa·s. Pada γ̇ = 50 s⁻¹, τ = 12 + 0,04(50) = 14,0 Pa dan η = 0,28 Pa·s. Pada γ̇ = 500 s⁻¹, τ = 32,0 Pa dan η = 0,064 Pa·s. Latihan: tentukan viskositas tampak saat γ̇ = 100 s⁻¹ (jawaban: 0,160 Pa·s).</p>
  <h4>Batas Cakupan</h4><p>Di dalam pipa bundar selalu terbentuk inti sumbat (plug flow core) di pusat dengan radius r_p = (τ_y/τ_w)·R yang bergerak seragam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Dasar persamaan Buckingham–Reiner pada Bab 3C. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §1.3.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira fluida Bingham dapat mengalir dengan laju kecil ketika gradien tekanan menghasilkan τ_w &lt; τ_y.</p>
  </details>
  <details>
  <summary><h3>C. Model Herschel–Bulkley (gabungan tegangan luluh dan power-law)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kelebihan Bingham dan Power-Law menjadi model tiga parameter yang sangat akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan pencocokan kurva untuk fluida berluluh sekaligus melengkung (pseudoplastik).</p>
  <h4>Poin bahasan</h4><p>Persamaan τ = τ_y + K·γ̇ⁿ; kasus khusus n = 1 kembali ke Bingham, dan τ_y = 0 kembali ke Power-Law.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_y [Pa], K [Pa·sⁿ], n [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan regresi nonlinier kuadrat terkecil terhadap data uji reometer pada minimal tiga dekade laju geser.</p>
  <h4>Contoh &amp; latihan</h4><p>Saus coklat dengan τ_y = 8 Pa, K = 1,2 Pa·s^0,7, n = 0,70 menghasilkan tegangan geser pada γ̇ = 10 s⁻¹ sebesar τ = 8 + 1,2 × 10^0,7 = 14,01 Pa. Latihan: hitung τ pada γ̇ = 100 s⁻¹ (jawaban: ≈ 38,14 Pa).</p>
  <h4>Batas Cakupan</h4><p>Lebih sulit diselesaikan secara analitik daripada Power-Law murni; sering memerlukan integrasi numerik pada geometri rumit.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A–2B. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §1.3.2.</p>
  <h4>Kesalahan umum</h4><p>Melakukan over-fitting 3 parameter pada hanya 3–4 titik data reometer yang bising.</p>
  </details>
  <details>
  <summary><h3>D. Model Carreau dan Cross untuk viskositas plateau rendah dan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi singularitas model Power-Law pada laju geser mendekati nol dan tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran plateau Newtonian nol-geser (η₀) dan tak-hingga-geser (η_∞).</p>
  <h4>Poin bahasan</h4><p>Kurva S-shape pada plot log–log viskositas; model Carreau η = η_∞ + (η₀ − η_∞)[1 + (λγ̇)²]^((n−1)/2); arti fisis waktu relaksasi λ.</p>
  <h4>Definisi &amp; notasi</h4><p>η₀ viskositas plateau laju geser nol [Pa·s]; η_∞ viskositas plateau tinggi [Pa·s]; λ konstanta waktu [s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat λγ̇ &lt;&lt; 1, fluida mendekati Newtonian dengan η ≈ η₀. Saat λγ̇ &gt;&gt; 1, perilaku mengikuti hukum pangkat kemiringan n − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Lelehan polimer memiliki η₀ = 1.000 Pa·s, η_∞ = 0,1 Pa·s, λ = 0,5 s, n = 0,4. Pada γ̇ = 0,01 s⁻¹ (λγ̇ = 0,005), η ≈ 1.000 Pa·s (Newtonian!). Pada γ̇ = 100 s⁻¹ (λγ̇ = 50), η turun drastis menuju daerah power-law. Latihan: berapa nilai λγ̇ yang menandai transisi dari plateau nol ke power-law? (jawaban: sekitar λγ̇ ≈ 1).</p>
  <h4>Batas Cakupan</h4><p>Banyak perangkat lunak CFD industri (Fluent/Star-CCM+) lebih menyukai Carreau daripada Power-Law demi stabilitas konvergensi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Dipakai sebagai opsi model reologi di Bab 15 (CFD). Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §1.3.1.</p>
  <h4>Kesalahan umum</h4><p>Memakai Power-Law di daerah stagnasi simulasi CFD sehingga viskositas membengkak ke nilai astronomis dan memicu divergensi.</p>
  </details>
  <details>
  <summary><h3>E. Model fluida bergantung waktu (tiksotropi) dan efek viskoelastik dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengulas parameter waktu yang membedakan loop histeresis tiksotropik dan angka Deborah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan efek elastisitas (efek Weissenberg/die swell) tidak boleh diabaikan.</p>
  <h4>Poin bahasan</h4><p>Loop histeresis pada siklus naik–turun laju geser; bilangan Deborah De = λ/t_proses; perbedaan cairan elastis vs padat elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>De = λ/t_proses bilangan Deborah [-]; λ waktu relaksasi fluida [s]; t_proses waktu karakteristik aliran [s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika De &lt;&lt; 1, perilaku didominasi viskos (model inelastis cukup). Jika De ≈ 1 atau &gt; 1, efek elastis seperti die swell menjadi signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat lelehan polimer (λ = 0,5 s) diekstruksi cepat melewati nosel (t_proses = 0,05 s), De = 0,5/0,05 = 10 &gt;&gt; 1 sehingga terjadi pembengkakan diameter ekstrudat (die swell) yang besar. Latihan: jika waktu tinggal di tangki pengaduk lambat adalah 50 s dengan λ = 0,5 s, hitung De (jawaban: 0,01, dominan viskos).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan viskoelastik penuh (Maxwell, Oldroyd-B) memerlukan kalkulus tensor tingkat lanjut di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1B dan 2D. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §1.4–1.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh cairan kental memiliki efek elastisitas tinggi tanpa mengukur waktu relaksasi λ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aliran Pipa Laminar Fluida Non-Newtonian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan profil kecepatan, rugi tekanan, dan bilangan Reynolds termodifikasi untuk pemompaan fluida Power-Law dan Bingham di pipa lingkaran.</p>
  <details>
  <summary><h3>A. Profil kecepatan dan laju alir fluida Power-Law dalam pipa</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum Hagen–Poiseuille untuk indeks perilaku aliran sembarang n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung profil kecepatan u(r), rasio u_maks/V, dan penurunan tekanan laminar Power-Law.</p>
  <h4>Poin bahasan</h4><p>Integrasi τ_rz = K(−du/dr)ⁿ dengan kondisi batas tanpa gelincir; bentuk profil tumpul (plug-like) saat n &lt; 1 dan runcing saat n &gt; 1.</p>
  <h4>Definisi &amp; notasi</h4><p>n indeks aliran [-]; R jari-jari pipa [m]; V kecepatan rata-rata [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>u(r) = V·[(3n+1)/(n+1)]·[1 − (r/R)^((n+1)/n)]. Tegangan dinding τ_w = K·[(3n+1)/(4n)·(8V/D)]ⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 1 (Newtonian), u_maks/V = (3+1)/(1+1) = 2,0. Untuk pseudoplastik n = 0,5, u_maks/V = 2,5/1,5 = 1,67 (profil lebih datar!). Untuk dilatan n = 2,0, u_maks/V = 7/3 = 2,33 (lebih runcing). Latihan: hitung rasio u_maks/V untuk fluida pseudoplastik n = 0,33 (jawaban: 1,50).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada aliran laminar berkembang penuh tanpa efek selip dinding.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A. Menjadi dasar bilangan Reynolds Metzner–Reed pada 3B. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §3.2.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor kecepatan maksimum u_maks = 2V untuk seluruh aliran laminar tanpa memeriksa nilai n.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Reynolds Metzner–Reed dan faktor gesekan laminar</h3></summary>
  <p><strong>Catatan:</strong> Menyamaratakan kriteria laminar sehingga rumus f = 64/Re tetap berlaku universal untuk fluida Power-Law.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Re_MR, faktor gesekan Darcy f, dan kehilangan head h_f.</p>
  <h4>Poin bahasan</h4><p>Definisi tegangan dinding dan laju geser nominal 8V/D; penurunan Re_MR = ρV^(2−n)Dⁿ / [K·8^(n−1)·((3n+1)/(4n))ⁿ]; ambang transisi bergeser naik saat n &lt; 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Re_MR bilangan Reynolds Metzner–Reed [-]; f = 64/Re_MR faktor gesekan Darcy [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung V = 4Q/(πD²); 2) Hitung Re_MR; 3) Cek batas laminar kritis Re_c ≈ 2.100 + 875(1 − n); 4) f = 64/Re_MR → Δp = f(L/D)(ρV²/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Fluida Power-Law (ρ = 1.000 kg/m³, K = 1,0 Pa·s^0,6, n = 0,6) mengalir V = 1,0 m/s pada D = 0,05 m: (3n+1)/(4n) = 2,8/2,4 = 1,167; 8^(−0,4) = 0,435; D^0,6 = 0,1657; sehingga Re_MR = 1.000 × 0,1657 / (1,0 × 0,435 × 1,167^0,6) = 347,3 (laminar). Faktor Darcy f = 64/347,3 = 0,184. Latihan: cek batas transisi Re_c untuk n = 0,6 (jawaban: ≈ 2.450).</p>
  <h4>Batas Cakupan</h4><p>Pastikan memakai f Darcy (64/Re_MR), bukan f Fanning (16/Re_MR).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3A. Terhubung dengan Buku 08 Bab 12D. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §3.2.1.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan angka 16 (Fanning) dari teks teknik kimia Chhabra langsung ke rumus Darcy tanpa faktor 4.</p>
  </details>
  <details>
  <summary><h3>C. Aliran pipa fluida Bingham dan persamaan Buckingham–Reiner</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis aliran berlapis inti sumbat (plug flow) di tengah pipa dengan selubung geser di dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius inti sumbat r_p dan kehilangan tekanan fluida Bingham laminar.</p>
  <h4>Poin bahasan</h4><p>Radius sumbat r_p = (τ_y/τ_w)·R; rasio dimensi ξ = τ_y/τ_w = r_p/R; persamaan implisit Buckingham–Reiner.</p>
  <h4>Definisi &amp; notasi</h4><p>ξ = τ_y/τ_w rasio tegangan luluh terhadap tegangan dinding (0 ≤ ξ &lt; 1); Re_B = ρVD/μ_B; He = ρD²τ_y/μ_B² bilangan Hedström.</p>
  <h4>Rumus &amp; prosedur</h4><p>8V/D = (τ_w/μ_B)·[ 1 − (4/3)·ξ + (1/3)·ξ⁴ ]. Jika nilai ξ ≥ 1, tidak ada aliran sama sekali.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila τ_w = 2·τ_y (sehingga ξ = 0,5), separuh jari-jari tengah pipa bergerak seperti silinder padat (plug flow), dan faktor koreksi laju alir [1 − 4(0,5)/3 + (0,5)⁴/3] = 1 − 0,667 + 0,021 = 0,354 dari fluida Newtonian murni berviskositas μ_B. Latihan: hitung fraksi luas penampang pipa yang bergerak sebagai plug flow saat ξ = 0,5 (jawaban: 0,5² = 25%).</p>
  <h4>Batas Cakupan</h4><p>Persamaan bersifat implisit dalam τ_w; penyelesaian praktis paling rapi memakai iterasi numerik atau korelasi Swamee–Aggarwal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2B. Dasar perhitungan pompa lumpur pada Bab 4. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §3.2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan tekanan fluida Bingham menjadi nol saat laju alir Q → 0 (tetap ada gradien minimum 4τ_y/D!).</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Hedström (He) dan kriteria transisi Bingham</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi kapan aliran lumpur/pasta beralih dari laminar ke turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Hedström dan membaca kurva ambang transisi Hanks untuk fluida Bingham.</p>
  <h4>Poin bahasan</h4><p>Definisi He = ρD²τ_y/μ_B²; kenaikan drastis Re kritis seiring bertambahnya He (lumpur kental menunda turbulensi).</p>
  <h4>Definisi &amp; notasi</h4><p>He bilangan Hedström [-]; Re_B,c bilangan Reynolds Bingham kritis [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung He = ρD²τ_y/μ_B²; pada He = 0 (Newtonian) Re_c ≈ 2.100–2.300; pada He = 10⁴, Re_B,c melonjak di atas 5.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Lumpur (ρ = 1.200 kg/m³, τ_y = 5 Pa, μ_B = 0,02 Pa·s) di pipa D = 0,10 m memiliki He = 1.200 × 0,01 × 5 / 0,0004 = 150.000. Nilai He besar ini membuat aliran tetap laminar jauh di atas Re_B = 2.300. Latihan: hitung He jika diameter pipa digandakan menjadi D = 0,20 m (jawaban: 600.000, naik 4×).</p>
  <h4>Batas Cakupan</h4><p>Kriteria transisi Hanks berlaku untuk pipa melingkar mulus; getaran pompa atau katup dapat mempercepat transisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3C. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan aliran lumpur selalu turbulen begitu Re_B melewati 2.300 tanpa menghitung bilangan Hedström.</p>
  </details>
  <details>
  <summary><h3>E. Efek selip dinding (wall slip) pada suspensi padat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena lapisan cairan tipis rendah-partikel yang melumasi dinding pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala wall slip dari uji kapiler berbagai diameter.</p>
  <h4>Poin bahasan</h4><p>Deplesi partikel di dekat dinding (efek Fahraeus–Lindqvist pada darah dan suspensi semen); penurunan Δp tampak secara artifisial di pipa berdiameter kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>V_s kecepatan selip dinding [m/s]; β_slip koefisien selip Navier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_total = Q_tanpa_selip + V_s·(πD²/4). Plot 8V/D terhadap 1/D pada τ_w konstan; kemiringan positif menandakan adanya wall slip.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transportasi pasta beton atau bubur semen, lapisan tipis air–semen di dinding pipa bertindak sebagai pelumas sehingga tekanan pemompaan aktual jauh lebih rendah daripada prediksi tanpa selip. Latihan: apa dampak jika hasil uji viskometer yang mengalami wall slip langsung dipakai mendesain pipa besar? (jawaban: kehilangan tekanan pada pipa besar akan kurang hitung karena kontribusi relatif selip mengecil seiring D membesar).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kuantitatif selip dinding wajib memakai minimal tiga diameter pipa kapiler berbeda.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1C dan 3A. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §2.3.2.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan penurunan viskositas akibat selip dinding sebagai sifat pengenceran geser murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aliran Turbulen Non-Newtonian dan Pemompaan Lumpur (Slurry)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode prediksi rugi gesek turbulen Dodge–Metzner, transportasi hidrolik padatan, dan pemilihan pompa lumpur.</p>
  <details>
  <summary><h3>A. Persamaan Dodge–Metzner untuk turbulen Power-Law</h3></summary>
  <p><strong>Catatan:</strong> Memperluas persamaan pipa halus Prandtl ke aliran turbulen fluida pengenceran geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor gesekan turbulen Dodge–Metzner secara iteratif.</p>
  <h4>Poin bahasan</h4><p>Bentuk implisit dalam f_F (Fanning): 1/√f_F = (4/n^0,75)·log₁₀[Re_MR·f_F^(1−n/2)] − 0,4/n^1,2; reduksi ke hukum Prandtl saat n = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>f_F faktor gesekan Fanning [-]; f_D = 4·f_F faktor gesekan Darcy [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi 1/√f_F dimulai dari tebakan f_F = 0,005; setelah konvergen, kalikan 4 untuk mendapatkan f_D Darcy–Weisbach.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat n = 1,0, persamaan Dodge–Metzner kembali menjadi 1/√f_F = 4,0·log₁₀(Re√f_F) − 0,4, identik dengan hukum pipa halus Prandtl. Untuk n &lt; 1, faktor gesekan turbulen berada jauh di bawah kurva Newtonian. Latihan: mengapa fluida pseudoplastik menunjukkan pengurangan drag turbulen? (jawaban: viskositas rendah di dinding dan peredaman pusaran kecil).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pipa halus secara hidraulik dan fluida Power-Law inelastis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §3.4.1.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi f_F Fanning ke f_D Darcy saat menghitung Δp menggunakan rumus h_f = f(L/D)V²/(2g).</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Darcy untuk aliran turbulen dan transisi fluida Bingham</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur praktis merancang pipa lumpur tambang berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan metode Darby–Melson untuk menggabungkan rezim laminar dan turbulen Bingham.</p>
  <h4>Poin bahasan</h4><p>Pendekatan gabungan f_B = (f_L^m + f_T^m)^(1/m) dengan m = 1,7 + 40.000/Re_B; penentuan kecepatan operasi aman.</p>
  <h4>Definisi &amp; notasi</h4><p>f_L faktor gesekan laminar Buckingham–Reiner; f_T faktor gesekan turbulen empiris Bingham.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_L dan f_T pada debit target, lalu gabungkan dengan eksponen m untuk memperoleh transisi mulus tanpa diskontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan praktis pada pipa lumpur bauksit menunjukkan bahwa melompat dari zona laminar ke turbulen dapat mendadak menaikkan Δp apabila kecepatan berada tepat di atas kecepatan kritis. Latihan: sebutkan satu risiko utama jika aliran slurry tambang dioperasikan terlalu lambat (jawaban: pengendapan partikel padat dan penyumbatan pipa).</p>
  <h4>Batas Cakupan</h4><p>Untuk slurry partikel kasar mengendap (settling slurry), gunakan model heterogen Durand (Bab 4C), bukan model Bingham tunggal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3C–3D. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, §3.4.2.</p>
  <h4>Kesalahan umum</h4><p>Merancang kecepatan pipa lumpur sangat rendah demi hemat energi tanpa memperhatikan kecepatan pengendapan partikel.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi slurry: mengendap (settling) vs tidak mengendap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan transportasi suspensi halus homogen dari pasir/kerikil kasar heterogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah campuran cair–padat memerlukan perhitungan kecepatan kritis deposisi V_c.</p>
  <h4>Poin bahasan</h4><p>Ukuran partikel halus (&lt; 40 μm, dominan homogen/non-Newtonian) vs kasar (&gt; 100 μm, cenderung mengendap); peran kecepatan deposisi kritis Durand.</p>
  <h4>Definisi &amp; notasi</h4><p>C_v konsentrasi volume padatan [-]; d_50 diameter median partikel [m]; S_s massa jenis relatif padatan ρ_s/ρ_l [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan deposisi kritis Durand: V_c = F_L·√[2gD(S_s − 1)]. Operasikan pipa pada V ≥ 1,2·V_c untuk mencegah bed deposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasir silika (S_s = 2,65) dalam air di pipa D = 0,20 m dengan F_L ≈ 1,0: V_c = 1,0 × √[2 × 9,81 × 0,20 × (2,65 − 1)] = 2,54 m/s. Kecepatan operasi aman minimal ~3,05 m/s. Latihan: hitung V_c jika D diperbesar menjadi 0,40 m dengan data sama (jawaban: 3,60 m/s).</p>
  <h4>Batas Cakupan</h4><p>Nilai F_L bergantung pada konsentrasi C_v dan distribusi ukuran partikel d_50; verifikasi dengan grafik Durand asli.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4B. Jembatan menuju aliran cair–padat Bab 7. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memompa pasir kasar pada kecepatan air bersih biasa 1,2 m/s sehingga bagian bawah pipa cepat tersumbat endapan.</p>
  </details>
  <details>
  <summary><h3>D. Derating kinerja pompa sentrifugal akibat fluida kental</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan head, debit, dan efisiensi pompa saat memompa fluida non-air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor koreksi viskositas C_Q, C_H, dan C_η (konsep Hydraulic Institute).</p>
  <h4>Poin bahasan</h4><p>Kurva pompa standar selalu diuji pabrikan memakai air bersih 20 °C; viskositas tinggi menaikkan gesekan internal impeler dan menurunkan efisiensi drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>C_Q, C_H, C_η faktor koreksi debit, head, dan efisiensi (semuanya ≤ 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_vis = C_Q·Q_air; H_vis = C_H·H_air; η_vis = C_η·η_air. Hitung daya poros baru P_vis = ρ_vis·g·Q_vis·H_vis / η_vis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa air yang memiliki η_air = 0,78 dan H_air = 40 m pada Q_air = 0,03 m³/s ketika memompa minyak kental (C_Q = 0,90, C_H = 0,92, C_η = 0,70) hanya menghasilkan Q_vis = 0,027 m³/s, H_vis = 36,8 m, dengan efisiensi turun ke 0,546. Latihan: hitung kenaikan kebutuhan daya motor bila fluida memiliki ρ = 900 kg/m³ (jawaban: P_vis ≈ 16,1 kW dibanding air 15,1 kW).</p>
  <h4>Batas Cakupan</h4><p>Jika fluida sangat kental (&gt; 500–1.000 cP), pertimbangkan pompa perpindahan positif (progressive cavity, gear, atau piston) daripada sentrifugal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3B dan 4B. Rujukan: White &amp; Xue (2021), §11.2; Chhabra &amp; Richardson (2008), Bab 1–4, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor pompa minyak kental berdasarkan efisiensi air bersih 80% sehingga motor terbakar karena overload.</p>
  </details>
  <details>
  <summary><h3>E. Risiko abrasi, start-up ulang, dan desain keselamatan jalur slurry</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti tantangan operasional praktis pada jalur pipa lumpur industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur flushing dan perhitungan lonjakan tekanan start-up ulang setelah pompa berhenti.</p>
  <h4>Poin bahasan</h4><p>Erosi belokan akibat partikel keras (rasio erosi meningkat ~V³); keharusan pipa drainase/flushing sebelum shut-down; tekanan breakaway untuk memecahkan gel/endapan.</p>
  <h4>Definisi &amp; notasi</h4><p>p_breakaway = 4L·τ_y,gel / D tekanan awal pemecahan gel diam [Pa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum start-up pipa lumpur sepanjang L yang sempat berhenti, bandingkan p_breakaway terhadap tekanan maksimum casing pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa lumpur sepanjang 1.000 m, D = 0,15 m dengan tegangan gel saat diam τ_y,gel = 25 Pa membutuhkan tekanan awal p_breakaway = 4 × 1.000 × 25 / 0,15 = 666,7 kPa (6,67 bar) hanya untuk memulai gerakan! Latihan: hitung p_breakaway jika L = 500 m dan D = 0,20 m (jawaban: 250 kPa = 2,5 bar).</p>
  <h4>Batas Cakupan</h4><p>Untuk fluida tiksotropik, nilai τ_y,gel dapat meningkat berlipat kali lipat setelah diam selama 12–24 jam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2E dan 4C. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa lumpur berhenti tanpa flushing sehingga padat mengendap dan tidak dapat dinyalakan kembali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Aliran Dua Fasa Gas–Cair: Peta Rezim dan Variabel Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan parameter pokok aliran gas–cair dalam pipa, rasio selip, serta peta rezim aliran horizontal dan vertikal.</p>
  <details>
  <summary><h3>A. Fraksi ruang (void fraction), kualitas aliran, dan rasio selip</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan variabel dasar untuk mendeskripsikan proporsi gas dan cairan di dalam pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kualitas aliran massa x, fraksi ruang α_g, dan kecepatan fasa sejati u_g, u_l.</p>
  <h4>Poin bahasan</h4><p>Kualitas massa x = ṁ_g/(ṁ_g + ṁ_l); perbedaan antara kualitas aliran x dan fraksi volumetrik β; rasio selip S = u_g/u_l.</p>
  <h4>Definisi &amp; notasi</h4><p>x kualitas aliran [-]; α_g fraksi luas penampang gas [-]; S = u_g/u_l rasio selip [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>α_g = 1 / [ 1 + ((1−x)/x)·(ρ_g/ρ_l)·S ]. Pada model homogen tanpa selip (S = 1), α_g = β.</p>
  <h4>Contoh &amp; latihan</h4><p>Campuran uap–air (ρ_g = 2,0 kg/m³, ρ_l = 950 kg/m³) memiliki kualitas massa x = 0,10. Bila diasumsikan S = 1 (homogen), α_g = 1 / [1 + (0,9/0,1)(2/950)] = 0,981 (98,1% ruang pipa sudah terisi uap!). Latihan: hitung α_g bila S = 3,0 (jawaban: 0,946).</p>
  <h4>Batas Cakupan</h4><p>Kualitas massa kecil (x = 1–5%) sudah menghasilkan fraksi volume uap yang sangat besar karena rasio densitas ρ_l/ρ_g tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1D. Dasar penurunan model homogen dan Lockhart–Martinelli di Bab 6. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira x = 10% uap berarti hanya 10% luas penampang pipa yang berisi gas.</p>
  </details>
  <details>
  <summary><h3>B. Peta rezim aliran gas–cair horizontal (Baker / Mandhane)</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan pola antarmuka gas–cair yang sangat memengaruhi rugi tekan dan getaran pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali enam rezim aliran horizontal utama dari kecepatan superfisial j_g dan j_l.</p>
  <h4>Poin bahasan</h4><p>Stratified (berlapis), wavy (bergelombang), plug/elongated bubble, slug (sumbat cair–gas bergantian), annular (cairan di dinding, gas di inti), dan dispersed bubble.</p>
  <h4>Definisi &amp; notasi</h4><p>j_g, j_l kecepatan superfisial [m/s] sebagai sumbu peta rezim Mandhane.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung j_g = Q_g/A dan j_l = Q_l/A, lalu plot pada peta rezim Mandhane (1974) untuk mengidentifikasi pola aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa air–udara horizontal, jika j_l = 0,5 m/s dan j_g = 5,0 m/s, pola aliran umumnya masuk rezim slug; bila j_g dinaikkan ke 25 m/s, pola berpindah ke annular. Latihan: mengapa rezim slug dihindari pada pipa pembangkit dan minyak–gas? (jawaban: karena menimbulkan getaran mekanis hebat dan fluktuasi tekanan besar pada separator).</p>
  <h4>Batas Cakupan</h4><p>Batas antar-rezim tidak berupa garis tajam, melainkan pita transisi yang dipengaruhi diameter D dan kemiringan pipa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5A. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model penurunan tekanan lapisan tipis (annular) pada aliran slug yang berdenyut.</p>
  </details>
  <details>
  <summary><h3>C. Peta rezim aliran gas–cair vertikal ke atas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efek gravitasi dan daya apung pada pipa vertikal versus pipa horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rezim bubbly, slug (Taylor bubble), churn, dan annular pada riser vertikal.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan segregasi atas–bawah akibat gravitasi radial; pembentukan gelembung peluru (Taylor bubble); aliran churn yang sangat kacau sebelum beralih ke annular.</p>
  <h4>Definisi &amp; notasi</h4><p>u_TB kecepatan naik gelembung Taylor ≈ 0,35√(gD) [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta rezim Taitel–Bornea–Dukler untuk memprediksi peralihan bubbly → slug → churn → annular.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada riser vertikal berdiameter D = 0,10 m, kecepatan naik bebas gelembung Taylor di air diam ≈ 0,35√(9,81×0,10) = 0,35 m/s. Latihan: hitung kecepatan naik gelembung Taylor bila D = 0,25 m (jawaban: ≈ 0,55 m/s).</p>
  <h4>Batas Cakupan</h4><p>Perubahan kemiringan sekecil 1–2° dari horizontal sudah mampu menggeser batas transisi stratified–slug secara signifikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5B. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta aliran horizontal secara langsung untuk mendesain pipa riser vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Tiga komponen penurunan tekanan total dua fasa</h3></summary>
  <p><strong>Catatan:</strong> Memecah gradien tekanan total menjadi suku hidrostatik, gesekan, dan akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis dan mengevaluasi persamaan (−dp/dz)_total pada pipa miring atau vertikal dengan penguapan.</p>
  <h4>Poin bahasan</h4><p>Suku gravitasi ρ_m·g·sinθ; suku gesekan τ_w·P/A; suku akselerasi d(G²/ρ_m)/dz (penting pada boiler/evaporator saat x naik).</p>
  <h4>Definisi &amp; notasi</h4><p>G = ṁ_total/A fluks massa total [kg/(m²·s)]; ρ_m = α_g·ρ_g + (1−α_g)·ρ_l massa jenis campuran [kg/m³].</p>
  <h4>Rumus &amp; prosedur</h4><p>(−dp/dz)_tot = (−dp/dz)_g + (−dp/dz)_f + (−dp/dz)_acc.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa vertikal ke atas tanpa penguapan (x konstan, ρ_g konstan), suku akselerasi bernilai nol. Namun di evaporator boiler tempat x naik dari 0 ke 1, kecepatan campuran melonjak tajam sehingga suku akselerasi menjadi signifikan. Latihan: jika α_g = 0,60, ρ_l = 1.000 kg/m³, dan ρ_g = 5 kg/m³, hitung ρ_m (jawaban: 403 kg/m³).</p>
  <h4>Batas Cakupan</h4><p>Pada tekanan sangat tinggi mendekati titik kritis, perbedaan ρ_l dan ρ_g mengecil sehingga suku akselerasi menurun.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5A. Digunakan pada model homogen dan Lockhart–Martinelli Bab 6. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku gravitasi pada pipa naik dua fasa atau lupa suku akselerasi pada pipa penguapan berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena flooding dan batas kecepatan erosi API RP 14E</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan batas operasi kecepatan tinggi pada sistem gas–cair industri migas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan erosi maksimum v_e untuk mencegah pengikisan pipa akibat tetesan cair berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Konsep kecepatan kritis erosi API RP 14E v_e = C / √ρ_m; batas korosi/erosi; fenomena flooding pada aliran lawan-arah gas–cair vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>C konstanta empiris (100 untuk aliran kontinu tanpa pasir, satuan imperial ft/s &amp; lb/ft³; ≈ 122 untuk SI m/s &amp; kg/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_e (m/s) ≈ 122 / √ρ_m (kg/m³). Pastikan kecepatan campuran aktual V_m = j_g + j_l &lt; v_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk campuran gas–minyak dengan massa jenis campuran ρ_m = 64 kg/m³, batas kecepatan erosi API 14E (C_SI = 122) adalah v_e = 122 / √64 = 15,25 m/s. Latihan: hitung v_e bila ρ_m = 100 kg/m³ (jawaban: 12,2 m/s).</p>
  <h4>Batas Cakupan</h4><p>Aturan API RP 14E bersifat empiris kasar dan tidak memasukkan keberadaan pasir erosif; dengan pasir, nilai C harus diturunkan drastis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5D. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta C = 100 (satuan imperial) langsung pada massa jenis satuan kg/m³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Model Penurunan Tekanan Gas–Cair</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan dua pendekatan klasik untuk menghitung kehilangan tekanan gesekan dua fasa: model homogen dan korelasi terpisah Lockhart–Martinelli.</p>
  <details>
  <summary><h3>A. Model aliran homogen (HEM — Homogeneous Equilibrium Model)</h3></summary>
  <p><strong>Catatan:</strong> Memperlakukan campuran gas–cair seolah-olah satu fluida tunggal dengan sifat rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan tekanan gesekan menggunakan densitas homogen ρ_h dan viskositas campuran μ_h.</p>
  <h4>Poin bahasan</h4><p>Asumsi S = 1 (tidak ada selip); definisi ρ_h = [x/ρ_g + (1−x)/ρ_l]⁻¹; aturan McAdams untuk viskositas homogen 1/μ_h = x/μ_g + (1−x)/μ_l.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_h massa jenis homogen [kg/m³]; μ_h viskositas homogen [Pa·s]; G = ṁ/A [kg/(m²·s)].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ρ_h dan μ_h; 2) Hitung Re_h = GD/μ_h; 3) Hitung f_h via Colebrook; 4) (−dp/dz)_f,h = f_h·G²/(2·D·ρ_h).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk uap–air (x = 0,20, ρ_g = 5 kg/m³, ρ_l = 950 kg/m³): 1/ρ_h = 0,20/5 + 0,80/950 = 0,04084 → ρ_h = 24,5 kg/m³. Dengan f_h = 0,020, G = 500 kg/(m²·s), D = 0,10 m: (−dp/dz)_f = 0,020 × 250.000 / (2 × 0,10 × 24,5) = 1.020 Pa/m. Latihan: hitung ρ_h jika x = 0,50 dengan data ρ sama (jawaban: 9,92 kg/m³).</p>
  <h4>Batas Cakupan</h4><p>Model homogen paling akurat pada aliran dispersed bubble atau tekanan tinggi (ρ_l/ρ_g &lt; 10); cenderung meremehkan rugi tekan pada aliran annular/slug.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5A dan 5D. Dibandingkan dengan Lockhart–Martinelli pada 6B. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ρ_h dengan rata-rata aritmetika x·ρ_g + (1−x)·ρ_l alih-alih rata-rata harmonik berbasis kualitas massa.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi aliran terpisah Lockhart–Martinelli (1949)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan gas dan cairan sebagai dua fasa yang mengalir terpisah dengan interaksi antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengali dua fasa Φ_L² dan penurunan tekanan gesekan menggunakan parameter Martinelli X.</p>
  <h4>Poin bahasan</h4><p>Definisi (−dp/dz)_L (seolah cairan mengalir sendiri) dan (−dp/dz)_G (seolah gas mengalir sendiri); parameter X² = (dp/dz)_L / (dp/dz)_G; empat kombinasi rezim (tt, tv, vt, vv).</p>
  <h4>Definisi &amp; notasi</h4><p>X parameter Lockhart–Martinelli [-]; Φ_L² = (dp/dz)_tp / (dp/dz)_L pengali dua fasa [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung Re_L dan Re_G terpisah untuk menetapkan rezim (turbulen/viscous); 2) Hitung (dp/dz)_L dan (dp/dz)_G; 3) X = √[(dp/dz)_L/(dp/dz)_G]; 4) Korelasi Chisholm: Φ_L² = 1 + C/X + 1/X² (C = 20 untuk tt).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran dua fasa turbulen–turbulen (C = 20), jika (dp/dz)_L = 400 Pa/m dan (dp/dz)_G = 1.600 Pa/m, maka X = √(400/1.600) = 0,50. Pengali Φ_L² = 1 + 20/0,50 + 1/0,25 = 45, sehingga (dp/dz)_tp = 45 × 400 = 18.000 Pa/m! Latihan: hitung Φ_L² untuk rezim tt jika X = 2,0 (jawaban: 11,25).</p>
  <h4>Batas Cakupan</h4><p>Korelasi Lockhart–Martinelli klasik paling baik untuk pipa horizontal berdiameter kecil (&lt; 50–100 mm) pada tekanan rendah–sedang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6A. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai C = 20 untuk seluruh kombinasi rezim tanpa mengecek apakah fasa gas atau cair sebenarnya laminar (C = 5, 10, atau 12).</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi fraksi ruang α_g dari korelasi Martinelli</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter X langsung dengan fraksi ruang gas untuk suku gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi α_g pada pipa miring/vertikal ketika rasio selip S tidak sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Bentuk korelasi sederhana α_g = 1 − 1/Φ_L atau korelasi Armand/Zivi; penurunan galat suku hidrostatik dibanding model homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>α_g fraksi ruang gas terpisah [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada korelasi praktis Lockhart–Martinelli: α_g ≈ 1 / (1 + 0,28·X^0,71) untuk aliran turbulen–turbulen (C = 20) tekanan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X = 1,0, korelasi di atas memberi α_g ≈ 1/1,28 = 0,781. Bandingkan dengan X = 0,1 (didominasi gas): α_g ≈ 0,948. Latihan: cek kecenderungan α_g saat X → ∞ (cairan murni) (jawaban: α_g → 0).</p>
  <h4>Batas Cakupan</h4><p>Pada aliran slug berdenyut atau pipa vertikal besar, korelasi drift-flux Zuber–Findlay lebih disarankan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6B. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai pengali Φ_L² untuk menghitung suku gravitasi alih-alih memakai α_g.</p>
  </details>
  <details>
  <summary><h3>D. Kehilangan minor dua fasa pada belokan dan katup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penguatan rugi tekanan dua fasa lokal pada fitting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi rugi minor dua fasa menggunakan pengali Chisholm B-parameter.</p>
  <h4>Poin bahasan</h4><p>Kecenderungan rugi minor dua fasa lebih tinggi dari prediksi homogen karena pemisahan sentrifugal di belokan; nilai B tipikal untuk siku dan katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_m,LO penurunan tekanan fitting seolah seluruh aliran berupa cairan [Pa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Δp_m,tp = Δp_m,LO · [ 1 + (Y² − 1)·(B·x(1−x) + x²) ], dengan Y² = Δp_m,GO / Δp_m,LO.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada belokan tajam, gaya sentrifugal mendorong cairan yang berat ke dinding luar sementara gas terpisah ke dalam, meningkatkan turbulensi antarmuka dan rugi tekanan lokal. Latihan: apa yang terjadi pada persamaan Chisholm saat x = 0 (cairan murni)? (jawaban: Δp_m,tp = Δp_m,LO).</p>
  <h4>Batas Cakupan</h4><p>Untuk desain katup pengatur dua fasa (control valve flashing), selalu ikuti prosedur ISA-75.01.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6B dan Buku 08 Bab 7. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan K_L tunggal dengan kecepatan homogen tanpa memperhitungkan separasi fasa di belokan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi dan batasan ketidakpastian prediksi dua fasa</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan margin realistis untuk korelasi aliran gas–cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tingkat keyakinan hasil model homogen vs terpisah dalam proyek nyata.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian inheren prediksi rugi tekan dua fasa umumnya ±25–40% (jauh lebih lebar dari pipa fasa tunggal ±5–10%); perlunya margin pompa/kompresor yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang galat tipikal: ±30% pada korelasi empiris dua fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perhitungan batas bawah (HEM) dan batas atas (Lockhart–Martinelli) untuk membungkus ketidakpastian desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika model homogen memberi 20 kPa/100 m dan Lockhart–Martinelli memberi 35 kPa/100 m pada jalur uap–kondensat, desain insinyur harus mengambil skenario konservatif atau memvalidasi dengan simulator multifasa (OLGA/PipeSim). Latihan: mengapa akurasi dua fasa lebih buruk dibanding fasa tunggal? (jawaban: karena geometri antarmuka gas–cair berubah-ubah dan sulit dimodelkan secara deterministik).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aliran tiga fasa (minyak–air–gas) di pipa lepas pantai.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6A–6D. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–4, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan penurunan tekanan dua fasa hingga empat angka desimal seolah memiliki ketelitian setara fasa tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aliran Cair–Padat, Sedimentasi, dan Persamaan Ergun</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas interaksi gaya drag terhadap partikel tunggal, kecepatan terminal pengendapan, serta penurunan tekanan melewati unggun diam (packed bed).</p>
  <details>
  <summary><h3>A. Kecepatan terminal partikel tunggal dan hukum Stokes</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan keseimbangan gaya berat, gaya apung, dan gaya drag pada partikel bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan endap terminal u_t pada rezim Stokes dan memeriksa validitas Re_p.</p>
  <h4>Poin bahasan</h4><p>Gaya apung F_b = ρ_f·V_p·g; gaya drag Stokes F_d = 3πμd_p u_t; kriteria Re_p = ρ_f·u_t·d_p/μ &lt; 0,1.</p>
  <h4>Definisi &amp; notasi</h4><p>d_p diameter partikel [m]; ρ_s massa jenis padatan [kg/m³]; ρ_f massa jenis fluida [kg/m³].</p>
  <h4>Rumus &amp; prosedur</h4><p>u_t = [ g·d_p²·(ρ_s − ρ_f) ] / (18·μ) untuk Re_p &lt; 0,1.</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel pasir halus (d_p = 50 μm = 5×10⁻⁵ m, ρ_s = 2.650 kg/m³) mengendap di air 20 °C (ρ_f = 998, μ = 1,002×10⁻³ Pa·s): u_t = 9,81 × 25×10⁻¹⁰ × 1.652 / (18 × 1,002×10⁻³) = 2,25×10⁻³ m/s = 2,25 mm/s. Cek Re_p = 998 × 0,00225 × 5×10⁻⁵ / 1,002×10⁻³ = 0,11 (tepat di batas atas Stokes). Latihan: berapa kali lebih cepat u_t jika diameter partikel digandakan (tetap laminar)? (jawaban: 4× lipat).</p>
  <h4>Batas Cakupan</h4><p>Untuk Re_p &gt; 1, pakai korelasi drag Schiller–Naumann atau Newton (C_D ≈ 0,44 untuk 10³ &lt; Re_p &lt; 2×10⁵).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4C. Menjadi dasar kecepatan fluidisasi minimum dan elutriasi di Bab 8. Rujukan: Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Stokes untuk batu kerikil besar yang menghasilkan nilai u_t melampaui kecepatan fisik sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Pengendapan terhalang (hindered settling) pada suspensi pekat</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi penurunan kecepatan endap akibat interaksi aliran balik dan tabrakan antar-partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan endap kelompok partikel memakai korelasi Richardson–Zaki.</p>
  <h4>Poin bahasan</h4><p>Efek crowding pada konsentrasi padatan tinggi; persamaan u_s/u_t = ε^n_RZ; nilai eksponen n_RZ ≈ 4,65 pada laminar dan ≈ 2,4 pada turbulen.</p>
  <h4>Definisi &amp; notasi</h4><p>ε = 1 − C_v fraksi kosong cairan [-]; u_s kecepatan pengendapan terhalang [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>u_s = u_t · ε^(n_RZ), dengan ε = 1 − C_v.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika partikel halus laminar (n_RZ = 4,65) memiliki konsentrasi volume C_v = 20% (ε = 0,80), maka kecepatan endapnya turun menjadi u_s/u_t = 0,80^4,65 = 0,354 (hanya 35,4% dari partikel tunggal!). Latihan: hitung rasio u_s/u_t saat C_v = 10% (ε = 0,90) pada n_RZ = 4,65 (jawaban: 0,613).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan efek flokulasi kimia atau pembentukan struktur gel pada suspensi tanah liat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A. Rujukan: Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Merancang bak pengendap (clarifier) hanya dengan u_t partikel tunggal untuk suspensi berlumpur pekat.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan tekanan unggun diam (packed bed): Persamaan Ergun</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan suku rugi viskos Blake–Kozeny dan suku rugi inersia Burke–Plummer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan tekanan Δp melewati tumpukan partikel berpori.</p>
  <h4>Poin bahasan</h4><p>Suku pertama proporsional terhadap u_0 (laminar/viscous); suku kedua proporsional terhadap u_0² (turbulen/inertial); peran besar porositas ε⁻³.</p>
  <h4>Definisi &amp; notasi</h4><p>ε fraksi rongga unggun [-]; φ_s faktor kebulatan partikel (sphericity = 1 untuk bola); u_0 kecepatan superfisial [m/s]; L tinggi unggun [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Δp/L = 150·[(1−ε)²/ε³]·[μ·u_0 / (φ_s·d_p)²] + 1,75·[(1−ε)/ε³]·[ρ·u_0² / (φ_s·d_p)].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unggun bola kaca (φ_s = 1, d_p = 0,005 m, ε = 0,40, L = 1,0 m) dengan air 20 °C (u_0 = 0,05 m/s): suku viskos = 150(0,36/0,064)(1,002×10⁻³×0,05/25×10⁻⁶) = 1.691 Pa/m; suku inersia = 1,75(0,60/0,064)(998×0,0025/0,005) = 8.187 Pa/m; total Δp = 9.878 Pa ≈ 9,88 kPa. Latihan: cek sensitivitas Δp jika porositas turun sedikit dari 0,40 ke 0,35! (jawaban: rasio ε⁻³ saja melonjak +49%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi unggun homogen dan bebas saluran pintas (channeling) di dekat dinding kolom.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A. Pondasi perhitungan titik fluidisasi minimum pada Bab 8A. Rujukan: Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor porositas ε atau membulatkan ε = 0,40 ke 0,50 sehingga Δp meleset lebih dari 2× lipat.</p>
  </details>
  <details>
  <summary><h3>D. Konsep faktor sphericity φ_s untuk partikel tak beraturan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan diameter bola setara untuk kerikil, pelet, dan katalis silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung φ_s dari rasio luas permukaan bola bervolume sama terhadap luas permukaan aktual partikel.</p>
  <h4>Poin bahasan</h4><p>Definisi Wadell φ_s = (luas permukaan bola sevolume) / (luas permukaan aktual); nilai tipikal bola (1,0), kubus (0,806), pasir tajam (0,6–0,7), serpih tipis (0,2–0,4).</p>
  <h4>Definisi &amp; notasi</h4><p>φ_s sphericity (0 &lt; φ_s ≤ 1) [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi d_eff = φ_s·d_p ke dalam persamaan Ergun (suku viskos memakai φ_s², suku inersia memakai φ_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kubus bersisi a: V = a³, diameter bola sevolume d_p = a·(6/π)^(1/3) = 1,241a, luas bola = πd_p² = 4,836a², luas kubus = 6a², sehingga φ_s = 4,836 / 6 = 0,806. Latihan: bila pasir bersudut memiliki φ_s = 0,70, berapa kali lebih besar suku viskos Ergun dibanding bola berdiameter sama? (jawaban: 1/0,70² ≈ 2,04×).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran luas permukaan aktual partikel mikroskopis memerlukan teknik BET atau analisis citra.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7C. Rujukan: Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan φ_s = 1,0 untuk batu pecah tajam atau serbuk serpih pipih.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena channeling dan efek dinding pada kolom berdiameter kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi penyimpangan aliran di dekat dinding silinder ketika rasio D_kolom/d_p kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rasio D_kolom/d_p minimum agar aliran merata melintasi unggun.</p>
  <h4>Poin bahasan</h4><p>Porositas lokal meningkat tajam di dekat dinding wadah (jarak &lt; 1–2 d_p); aliran cenderung menerobos di pinggir dinding; aturan praktis D_kolom/d_p ≥ 10–15.</p>
  <h4>Definisi &amp; notasi</h4><p>D_kolom diameter dalam kolom [m]; rasio D_kolom/d_p [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meminimalkan efek dinding pada uji laboratorium, rancang rasio D_kolom/d_p ≥ 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kolom uji D_kolom = 0,05 m yang diisi pelet katalis 10 mm memiliki D/d_p = 5 (sangat rentan efek dinding dan Δp lebih rendah dari prediksi Ergun). Latihan: tentukan diameter kolom minimum untuk partikel d_p = 4 mm agar rasio D/d_p ≥ 15 (jawaban: 60 mm = 0,06 m).</p>
  <h4>Batas Cakupan</h4><p>Distributor aliran bawah yang buruk memperparah channeling sekalipun rasio D/d_p sudah besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7C. Rujukan: Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi hasil kolom uji sempit D/d_p = 4 langsung ke reaktor industri D/d_p = 500.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fluidisasi Partikel dan Klasifikasi Geldart</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah peralihan unggun diam menjadi unggun terfluidisasi, perhitungan kecepatan fluidisasi minimum u_mf, serta klasifikasi serbuk Geldart (1973).</p>
  <details>
  <summary><h3>A. Keseimbangan gaya fluidisasi dan kecepatan fluidisasi minimum (u_mf)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik tepat ketika gaya seret fluida mampu mengangkat seluruh berat apung unggun partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Δp_fluidisasi dan kecepatan superfisial minimum u_mf menggunakan persamaan Ergun.</p>
  <h4>Poin bahasan</h4><p>Pada fluidisasi, Δp = (1−ε_mf)(ρ_s − ρ_f)·g·L_mf (konstan terhadap kenaikan laju alir!); penurunan persamaan kuadratik u_mf dari Ergun.</p>
  <h4>Definisi &amp; notasi</h4><p>u_mf kecepatan fluidisasi minimum [m/s]; ε_mf porositas tepat pada titik awal fluidisasi [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Setarakan persamaan Ergun dengan (1−ε_mf)(ρ_s − ρ_f)g. Untuk Re_mf = ρ_f·u_mf·d_p/μ &lt; 20, abaikan suku inersia: u_mf ≈ [d_p²(ρ_s − ρ_f)g / (150μ)] · [ε_mf³φ_s² / (1−ε_mf)].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk partikel halus bola (φ_s = 1, d_p = 200 μm = 2×10⁻⁴ m, ρ_s = 2.500 kg/m³, ε_mf = 0,45) dalam udara (ρ_f = 1,2, μ = 1,8×10⁻⁵ Pa·s): u_mf ≈ [(4×10⁻⁸)(2.499)(9,81)/(150×1,8×10⁻⁵)] × [0,45³/0,55] = 0,363 × 0,166 = 0,060 m/s. Cek Re_mf = 1,2×0,06×2×10⁻⁴/1,8×10⁻⁵ = 0,80 &lt; 20 (valid!). Latihan: hitung Δp konstan untuk tinggi unggun L_mf = 0,80 m pada kasus sama (jawaban: 0,55 × 2.499 × 9,81 × 0,80 ≈ 10,8 kPa).</p>
  <h4>Batas Cakupan</h4><p>Rumus sederhana di atas tidak memperhitungkan gaya kohesif antar-partikel sangat halus (Geldart C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7C. Dasar klasifikasi Geldart pada 8B. Rujukan: Geldart (1973), hlm. 285–292, hlm. 285–292; Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira Δp terus naik secara kuadratik melewati titik fluidisasi minimum seperti pada unggun diam.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi serbuk Geldart (Grup A, B, C, dan D)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perilaku fluidisasi gas berdasarkan ukuran partikel d_p dan selisih densitas (ρ_s − ρ_f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi apakah suatu serbuk akan mengembang halus, bergelembung, menggumpal, atau membentuk semburan.</p>
  <h4>Poin bahasan</h4><p>Grup A (aeratable — mengembang sebelum bergelembung, misal katalis FCC); Grup B (sandlike — langsung bergelembung pada u_mf, misal pasir); Grup C (cohesive — sulit terfluidisasi, membentuk retakan/saluran, misal tepung/semen); Grup D (spoutable — partikel besar/berat, misal biji-bijian).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram Geldart: sumbu horizontal d_p [μm], sumbu vertikal (ρ_s − ρ_f) [g/cm³ atau kg/m³].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur d_p dan (ρ_s − ρ_f), lalu plot pada diagram Geldart (1973) untuk memilih desain distributor dan strategi operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasir kuarsa berdiameter 300 μm dengan ρ_s = 2.650 kg/m³ berada di Grup B (langsung bergelembung saat u_0 &gt; u_mf). Tepung terigu sangat halus d_p &lt; 20 μm berada di Grup C (menggumpal kohesif, butuh pengaduk atau vibrasi mekanis). Latihan: kelompokkan katalis FCC (d_p ≈ 60 μm, ρ_s ≈ 1.500 kg/m³) dalam klasifikasi Geldart (jawaban: Grup A).</p>
  <h4>Batas Cakupan</h4><p>Diagram Geldart dikembangkan untuk fluidisasi gas pada kondisi atmosfer; pada tekanan tinggi, batas grup dapat bergeser.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8A. Rujukan utama: Geldart (1973), hlm. 285–292, hlm. 285–292.</p>
  <h4>Kesalahan umum</h4><p>Merancang reaktor unggun terfluidisasi gas untuk bubuk kohesif Grup C tanpa pengadukan mekanis atau aditif anti-gumpal.</p>
  </details>
  <details>
  <summary><h3>C. Fluidisasi partikulat (cair–padat) vs agregatif (gas–padat)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ekspansi mulus cairan dari pembentukan gelembung keras pada fluidisasi gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran rasio densitas ρ_s/ρ_f terhadap kestabilan unggun terfluidisasi.</p>
  <h4>Poin bahasan</h4><p>Rasio ρ_s/ρ_f rendah (cair–padat ~2–3) menghasilkan ekspansi homogen tanpa gelembung besar; rasio ρ_s/ρ_f tinggi (gas–padat ~1.000–2.000) memicu gelembung naik cepat (aggregative bubbling).</p>
  <h4>Definisi &amp; notasi</h4><p>H/H_mf = (1 − ε_mf)/(1 − ε) rasio ekspansi tinggi unggun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada fluidisasi cair–padat halus, gunakan hukum Richardson–Zaki u_0/u_t = ε^(n_RZ) untuk menghitung tinggi ekspansi H pada berbagai debit.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila porositas unggun naik dari ε_mf = 0,40 menjadi ε = 0,60, maka rasio ekspansi tinggi unggun H/H_mf = (1 − 0,40)/(1 − 0,60) = 1,50 (tinggi unggun bertambah 50%). Latihan: hitung porositas baru bila tinggi unggun berlipat ganda dari H_mf = 1,0 m menjadi H = 2,0 m (jawaban: ε = 0,70).</p>
  <h4>Batas Cakupan</h4><p>Pada gas–padat, tinggi unggun berfluktuasi akibat gelembung pecah di permukaan sehingga butuh ruang bebas (freeboard).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7B dan 8A–8B. Rujukan: Chhabra &amp; Richardson (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tinggi ruang bebas (freeboard) di atas unggun gas–padat sehingga banyak partikel halus ikut terbawa keluar.</p>
  </details>
  <details>
  <summary><h3>D. Pelat distributor dan batas operasi maksimum (elutriasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin distribusi gas merata di dasar kolom dan mencegah seluruh unggun terbang keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Δp pelat distributor minimum serta rentang jendela kecepatan u_mf &lt; u_0 &lt; u_t.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis Δp_distributor ≥ 0,30 × Δp_unggun; kecepatan elutriasi/pengangkutan u_t; penentuan jendela operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>TDR (Turndown Ratio) = u_t / u_mf rasio fleksibilitas laju alir unggun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain pelat distributor memiliki hambatan cukup tinggi agar tidak terjadi zona mati (defluidization); jaga u_0 di bawah u_t untuk partikel terkecil yang ingin dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Δp_unggun = 10 kPa, maka pelat distributor berlubang idealnya dirancang dengan Δp_dist ≥ 3,0 kPa (sekitar 30% Δp unggun). Latihan: mengapa jendela u_mf &lt; u_0 &lt; u_t menyempit pada serbuk berdistribusi ukuran sangat lebar? (jawaban: karena partikel halus memiliki u_t lebih kecil dari u_mf partikel kasar sehingga mudah terbawa keluar).</p>
  <h4>Batas Cakupan</h4><p>Δp distributor yang terlalu tinggi akan memboroskan daya blower secara permanen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A dan 8A. Rujukan: Geldart (1973), hlm. 285–292, hlm. 285–292.</p>
  <h4>Kesalahan umum</h4><p>Membuat lubang pelat distributor terlalu besar sehingga udara hanya keluar dari satu sisi dan sebagian unggun tidak terfluidisasi.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi industri: pembakaran fluidized bed dan pengeringan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori fluidisasi dengan efisiensi perpindahan kalor dan reaksi kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keunggulan operasional unggun terfluidisasi dibanding unggun diam.</p>
  <h4>Poin bahasan</h4><p>Keseragaman suhu tinggi akibat pencampuran padat intensif; koefisien perpindahan kalor dinding sangat besar; contoh CFB boiler batubara, catalytic cracking (FCC), dan pengering kopi/gula.</p>
  <h4>Definisi &amp; notasi</h4><p>CFB (Circulating Fluidized Bed) unggun terfluidisasi sirkulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan keseragaman suhu, waktu tinggal padatan, dan tekanan blower untuk memilih antara unggun diam, bubbling bed, atau CFB.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada boiler pembakaran CFB, suhu ruang bakar dapat dikontrol seragam pada 850–900 °C sehingga menekan emisi NOx secara drastis dibanding pembakaran api terbuka bersuhu tinggi. Latihan: sebutkan satu komponen pemisah kunci yang wajib ada pada CFB untuk mengembalikan padatan terbawa gas (jawaban: cyclone separator).</p>
  <h4>Batas Cakupan</h4><p>Desain termal dan kinetika pembakaran CFB dibahas khusus pada cabang Pembangkit Daya Termal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8A–8D. Rujukan: Geldart (1973), hlm. 285–292, hlm. 285–292.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua ukuran partikel di boiler CFB tetap diam melayang tanpa perlu siklon pengembalian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Pencampuran (Mixing) Fluida Newtonian dan Non-Newtonian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar mekanika tangki pengaduk berpenggerak impeler, bilangan daya N_p, dan masalah pencampuran fluida kental.</p>
  <details>
  <summary><h3>A. Geometri standar tangki pengaduk dan fungsi sekat (baffle)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran geometri standar Rushton dan mengapa baffle mencegah pusaran gerak benda kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi rasio geometri baku tangki pengaduk agar korelasi daya dapat diterapkan.</p>
  <h4>Poin bahasan</h4><p>Rasio standar D_i/T ≈ 1/3, H/T = 1,0, C/T = 1/3, lebar 4 baffle W_b = T/10–T/12; fungsi baffle memutus vortex sentral dan mengubah gerak putar menjadi sirkulasi aksial–radial.</p>
  <h4>Definisi &amp; notasi</h4><p>T diameter dalam tangki [m]; D_i diameter impeler [m]; H tinggi cairan [m]; C jarak impeler dari dasar [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Riksa geometri tangki: pastikan 4 sekat vertikal terpasang bila cairan berviskositas rendah agar terbentuk pencampuran efektif tanpa udara terjebak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tangki berdiameter T = 1,50 m dengan rasio standar memakai impeler D_i = 0,50 m, tinggi cairan H = 1,50 m, dan empat baffle selebar 0,125 m (T/12). Latihan: apa yang terjadi bila cairan encer diaduk kencang tanpa baffle? (jawaban: cairan berputar seperti benda kaku membentuk vortex dalam yang menarik udara masuk dan menurunkan kualitas pencampuran).</p>
  <h4>Batas Cakupan</h4><p>Pada cairan sangat kental (Re_imp &lt; 10–20), baffle justru dapat menimbulkan zona mati di belakang sekat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1A. Dasar perhitungan daya impeler pada 9B. Rujukan: Chhabra &amp; Richardson (2008), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai grafik daya impeler berpenggerak standar pada tangki tinggi-langsing tanpa baffle.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan daya (Power Number N_p) dan bilangan Reynolds impeler</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri impeler, putaran N, dan sifat fluida dengan daya poros pengaduk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya pengadukan P pada rezim laminar maupun turbulen penuh.</p>
  <h4>Poin bahasan</h4><p>Re_i = ρ·N·D_i²/μ; N_p = P/(ρ·N³·D_i⁵); perilaku N_p ∝ 1/Re_i pada laminar (Re_i &lt; 10) dan N_p konstan pada turbulen (Re_i &gt; 10⁴).</p>
  <h4>Definisi &amp; notasi</h4><p>N putaran impeler [rps, putaran/detik!]; N_p bilangan daya/Newton [-]; P daya poros [W].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah rpm ke rps (N = rpm/60); 2) Hitung Re_i = ρND_i²/μ; 3) Baca N_p dari kurva impeler (misal turbin Rushton N_p ≈ 5,0 turbulen; hydrofoil ≈ 0,3); 4) P = N_p·ρ·N³·D_i⁵.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin Rushton (N_p = 5,0) berdiameter D_i = 0,50 m berputar 120 rpm (N = 2,0 rps) di dalam air (ρ = 998 kg/m³): P = 5,0 × 998 × (2,0)³ × (0,50)⁵ = 5,0 × 998 × 8 × 0,03125 = 1.247,5 W ≈ 1,25 kW. Latihan: hitung kenaikan daya jika putaran dinaikkan 50% menjadi 180 rpm (N = 3,0 rps) pada turbulen penuh (jawaban: 1,5³ = 3,375× → 4,21 kW).</p>
  <h4>Batas Cakupan</h4><p>Ingat N dalam satuan putaran per detik (s⁻¹), bukan radian/detik ataupun rpm.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9A. Rujukan: Chhabra &amp; Richardson (2008), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka rpm langsung ke rumus P = N_pρN³D_i⁵ sehingga daya meleset sebesar 60³ = 216.000×!</p>
  </details>
  <details>
  <summary><h3>C. Metode Metzner–Otto untuk pengadukan fluida non-Newtonian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung viskositas efektif di sekitar impeler yang berputar dalam fluida pengenceran geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konstanta k_s Metzner–Otto untuk mencari laju geser efektif dan Re_i.</p>
  <h4>Poin bahasan</h4><p>Prinsip laju geser rata-rata γ̇_eff = k_s·N; nilai k_s tipikal ≈ 11,5 untuk Rushton/turbine dan ≈ 10 untuk paddle; penentuan η_eff dari kurva alir.</p>
  <h4>Definisi &amp; notasi</h4><p>k_s konstanta Metzner–Otto [-]; γ̇_eff laju geser efektif [s⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung γ̇_eff = k_s·N; 2) Evaluasi η_eff = K·(k_s·N)^(n−1); 3) Hitung Re_i = ρND_i²/η_eff; 4) Baca N_p dan hitung P.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fluida Power-Law (K = 10 Pa·s^0,5, n = 0,5) diaduk turbin Rushton (k_s = 11,5) pada N = 1,0 rps: γ̇_eff = 11,5 s⁻¹, sehingga η_eff = 10 × (11,5)^(−0,5) = 2,95 Pa·s. Nilai ini jauh lebih rendah daripada viskositas diam! Latihan: hitung η_eff bila putaran dinaikkan ke N = 4,0 rps (jawaban: 1,47 Pa·s).</p>
  <h4>Batas Cakupan</h4><p>Paling akurat pada rezim laminar–transisi awal (Re_i &lt; 100); kurang tepat di daerah sangat turbulen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A dan 9B. Rujukan: Chhabra &amp; Richardson (2008), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka viskositas diam untuk menghitung daya motor pengaduk cat atau polimer.</p>
  </details>
  <details>
  <summary><h3>D. Waktu pencampuran (mixing time) dan daerah stagnan (cavern)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masalah rongga gerak terbatas di sekitar impeler pada fluida bertegangan luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pencampuran global fluida encer dari terbentuknya cavern pada fluida Bingham.</p>
  <h4>Poin bahasan</h4><p>Pada fluida bertipe Bingham/Herschel–Bulkley, fluida di dekat dinding tangki dapat diam membeku jika τ &lt; τ_y sementara hanya area sekitar impeler yang bergerak (cavern).</p>
  <h4>Definisi &amp; notasi</h4><p>D_c diameter cavern [m]; t_m waktu pencampuran hingga homogen 95% [s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan tegangan geser impeler terhadap τ_y; untuk fluida sangat kental, ganti impeler kecil berputar cepat ke impeler pita heliks (helical ribbon) atau jangkar (anchor) berdiameter besar mendekati dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencampur pasta saus kental bertegangan luluh tinggi dengan baling-baling kecil hanya memutar kantong cairan di tengah sementara sisa pasta menempel diam di sudut tangki. Latihan: jenis impeler apa yang disarankan untuk fluida sangat kental ber-Re_i &lt; 50? (jawaban: helical ribbon atau anchor yang menyapu dekat dinding).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan diameter cavern presisi membutuhkan geometri 3D spesifik dan validasi CFD (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2B dan 9C. Rujukan: Chhabra &amp; Richardson (2008), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar putaran turbin kecil untuk menghilangkan zona mati dinding pada lumpur kental.</p>
  </details>
  <details>
  <summary><h3>E. Aturan peningkatan skala (scale-up) tangki pengaduk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menyamakan rpm tidak pernah berhasil saat memperbesar tangki dari lab ke pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kriteria scale-up P/V konstan, kecepatan ujung (tip speed) konstan, dan waktu campur konstan.</p>
  <h4>Poin bahasan</h4><p>Kecepatan ujung U_tip = πND_i; daya per volume P/V ∝ N³D_i²; konsekuensi perubahan skala 10× terhadap kebutuhan daya motor.</p>
  <h4>Definisi &amp; notasi</h4><p>P/V daya per satuan volume [W/m³]; skala geometris R_s = T_pabrik/T_lab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mempertahankan P/V konstan pada turbulen penuh: N₂/N₁ = (D₁/D₂)^(2/3). Ukur efek samping naiknya tip speed terhadap gaya geser sensitif sel/polimer.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diameter tangki diperbesar 8× (R_s = 8) pada P/V konstan, maka rasio putaran turun ke 8^(−2/3) = 0,25 (seperempat rpm lab!), namun kecepatan ujung U_tip = πND_i tetap naik 2× lipat! Latihan: berapa kali lipat volume dan total daya naik saat semua dimensi linier diperbesar 4× pada P/V konstan? (jawaban: 4³ = 64×).</p>
  <h4>Batas Cakupan</h4><p>Tidak mungkin mempertahankan semua parameter (Re, U_tip, P/V, t_m) tetap konstan secara bersamaan saat scale-up geometris.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 9B. Rujukan: Chhabra &amp; Richardson (2008), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kecepatan putar rpm yang sama persis dari gelas beaker lab ke tangki pabrik berdiameter 3 meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Metode Beda Hingga (FDM) untuk Konduksi 1D</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan persamaan difusi panas 1D sebagai wahana pedagogis untuk menguasai konsep diskritisasi, skema eksplisit–implisit, dan analisis stabilitas numerik.</p>
  <details>
  <summary><h3>A. Analogi persamaan difusi panas dan difusi momentum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan persamaan konduksi Fourier 1D dengan aliran laminar impulsif (masalah Stokes).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa penguasaan metode numerik persamaan difusi 1D menjadi fondasi CFD.</p>
  <h4>Poin bahasan</h4><p>Persamaan ∂T/∂t = α·∂²T/∂x² identik secara matematis dengan ∂u/∂t = ν·∂²u/∂y²; arti difusivitas termal α dan difusivitas momentum ν.</p>
  <h4>Definisi &amp; notasi</h4><p>α = k/(ρc_p) difusivitas termal [m²/s]; ν = μ/ρ viskositas kinematik [m²/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi variabel yang didifusikan (T atau u), koefisien difusi (α atau ν), serta syarat awal dan syarat batas domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi numerik yang stabil untuk penyebaran panas di batang baja juga langsung dapat dipakai menghitung pertumbuhan lapisan batas aliran laminar di atas pelat yang digerakkan tiba-tiba. Latihan: sebutkan dua jenis syarat batas standar pada konduksi 1D (jawaban: Dirichlet/suhu tetap dan Neumann/fluks panas tetap atau adiabatik).</p>
  <h4>Batas Cakupan</h4><p>Difusi murni belum mencakup suku konveksi u·∂φ/∂x yang muncul pada CFD penuh (dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1E. Jembatan ke FVM dan Navier–Stokes di Bab 12–14. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 2 dan 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan panas dan persamaan momentum membutuhkan teori stabilitas numerik yang sama sekali berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan deret Taylor dan galat pemotongan (truncation error)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aproksimasi turunan pertama dan kedua dari deret Taylor di titik grid diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan akurasi orde satu O(Δx) dan orde dua O(Δx²).</p>
  <h4>Poin bahasan</h4><p>Forward difference, backward difference, dan central difference untuk ∂T/∂x; central difference orde dua untuk ∂²T/∂x² = (T_{i+1} − 2T_i + T_{i−1})/Δx².</p>
  <h4>Definisi &amp; notasi</h4><p>Δx spasi grid [m]; Δt langkah waktu [s]; O(Δx²) laju mengecilnya galat saat grid diperhalus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika skema berorde dua, memperhalus ukuran grid menjadi setengahnya (Δx → Δx/2) memangkas galat pemotongan hingga seperempatnya (4× lebih akurat).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel dengan spasi Δx = 0,01 m dan suhu T_{i−1} = 100 °C, T_i = 80 °C, T_{i+1} = 70 °C: aproksimasi turunan kedua adalah (70 − 160 + 100) / (0,01)² = +100.000 °C/m² (cekung ke atas sehingga suhu T_i cenderung naik!). Latihan: hitung turunan pertama central difference di titik i pada data sama (jawaban: (70 − 100)/0,02 = −1.500 °C/m).</p>
  <h4>Batas Cakupan</h4><p>Akurasi teoritis orde dua dapat turun di dekat batas grid tak seragam bila tidak dirancang dengan hati-hati.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10A. Dasar pembentukan skema eksplisit 10C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan grid sangat halus tanpa memeriksa apakah galat pembulatan floating-point mulai mendominasi.</p>
  </details>
  <details>
  <summary><h3>C. Skema eksplisit FTCS (Forward-Time Central-Space)</h3></summary>
  <p><strong>Catatan:</strong> Menulis persamaan pembaruan suhu langkah waktu baru secara langsung dari nilai lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan pembaruan eksplisit langkah demi langkah dan mengenali batas kestabilannya.</p>
  <h4>Poin bahasan</h4><p>Bentuk T_i^(n+1) = Fo·T_{i+1}^n + (1 − 2Fo)·T_i^n + Fo·T_{i−1}^n; arti fisis koefisien negatif bila Fo &gt; 0,5.</p>
  <h4>Definisi &amp; notasi</h4><p>Fo = α·Δt / Δx² bilangan Fourier grid (bilangan difusi) [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan Δx dan α; 2) Pilih Δt sehingga Fo ≤ 0,5; 3) Perbarui seluruh simpul dalam secara eksplisit di setiap langkah waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat aluminium (α = 8,4×10⁻⁵ m²/s) dibagi dengan Δx = 0,01 m. Batas waktu maksimum stabilitas FTCS adalah Δt_max = 0,5 × (0,01)² / (8,4×10⁻⁵) = 0,595 s. Jika memakai Δt = 0,80 s (Fo = 0,672 &gt; 0,5), solusi akan berosilasi liar dan meledak! Latihan: hitung Δt_max jika Δx diperhalus menjadi 0,005 m (jawaban: 0,149 s, turun 4× lipat!).</p>
  <h4>Batas Cakupan</h4><p>Pada ruang 2D eksplisit, syarat stabilitas mengetat menjadi Fo_x + Fo_y ≤ 0,5 (untuk Δx = Δy, Fo ≤ 0,25).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10B. Analisis kestabilan formal dibahas pada 11A. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memperhalus grid Δx menjadi 10× lebih rapat tetapi lupa memperkecil Δt sebesar 100× sehingga simulasi langsung meledak.</p>
  </details>
  <details>
  <summary><h3>D. Skema implisit BTCS (Backward-Time Central-Space) dan matriks tridiagonal</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan batas ketat Fo ≤ 0,5 dengan mengevaluasi turunan ruang pada waktu baru (n+1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sistem persamaan linier tridiagonal dan memahami keunggulan tanpa syarat stabil.</p>
  <h4>Poin bahasan</h4><p>Bentuk −Fo·T_{i−1}^(n+1) + (1 + 2Fo)·T_i^(n+1) − Fo·T_{i+1}^(n+1) = T_i^n; solusi cepat menggunakan algoritma Thomas (TDMA) O(N).</p>
  <h4>Definisi &amp; notasi</h4><p>TDMA (Tri-Diagonal Matrix Algorithm) solver cepat khusus matriks tiga pita.</p>
  <h4>Rumus &amp; prosedur</h4><p>Meskipun stabil tanpa syarat untuk sembarang Fo &gt; 0, jaga Δt tetap cukup kecil demi akurasi transien (galat waktu tetap orde satu O(Δt)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh pelat aluminium Δx = 0,01 m, skema implisit BTCS tetap stabil penuh sekalipun Δt = 5,0 s (Fo = 4,2), tanpa ledakan osilasi. Namun jika terlalu besar, perubahan suhu awal menjadi terlalu 'terblur'. Latihan: berapa orde kompleksitas algoritma Thomas untuk N simpul? (jawaban: O(N), jauh lebih cepat dari eliminasi Gauss umum O(N³)).</p>
  <h4>Batas Cakupan</h4><p>Tidak ada osilasi meledak tidak berarti solusi otomatis akurat secara waktu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10C. Dibandingkan dengan Crank–Nicolson pada 10E. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira stabil tanpa syarat pada skema implisit membolehkan penggunaan satu langkah waktu raksasa tanpa kehilangan akurasi.</p>
  </details>
  <details>
  <summary><h3>E. Skema Crank–Nicolson (akurasi waktu orde dua)</h3></summary>
  <p><strong>Catatan:</strong> Merata-ratakan skema eksplisit dan implisit untuk mencapai akurasi O(Δt², Δx²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami trade-off akurasi orde dua vs potensi osilasi non-fisis pada Fo sangat besar.</p>
  <h4>Poin bahasan</h4><p>Bobot θ = 0,5 antara waktu n dan n+1; struktur matriks tridiagonal tetap cepat diselesaikan dengan TDMA; keunggulan akurasi untuk gelombang difusi.</p>
  <h4>Definisi &amp; notasi</h4><p>θ faktor bobot waktu (0 = eksplisit, 0,5 = Crank–Nicolson, 1 = implisit penuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks (I + 0,5·Fo·A)·T^(n+1) = (I − 0,5·Fo·A)·T^n; jaga Fo agar solusi dekat lompatan batas awal tidak berosilasi kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu ujung dinding melonjak mendadak dari 20 °C ke 200 °C, Crank–Nicolson dengan Fo = 10 dapat memunculkan sedikit osilasi undershoot (&lt; 20 °C) pada langkah awal meskipun tidak meledak. Menggunakan Fo ≤ 1–2 atau beberapa langkah implisit penuh di awal menghilangkan masalah tersebut. Latihan: sebutkan orde akurasi Crank–Nicolson dalam waktu dan ruang (jawaban: orde dua di keduanya, O(Δt², Δx²)).</p>
  <h4>Batas Cakupan</h4><p>Untuk simulasi transien CFD umum berketelitian tinggi, banyak kode juga memakai skema mundur orde dua (BDF2).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10C–10D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi Crank–Nicolson bebas dari segala osilasi di dekat diskontinuitas syarat batas awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Stabilitas Numerik von Neumann dan Konsistensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan kriteria kestabilan, konsistensi, dan konvergensi (teorema ekuivalensi Lax) bagi skema beda hingga.</p>
  <details>
  <summary><h3>A. Analisis stabilitas von Neumann (faktor amplifikasi G)</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah galat pembulatan gelombang Fourier tumbuh atau meredam di setiap langkah waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan faktor amplifikasi G untuk skema eksplisit FTCS dan membuktikan syarat Fo ≤ 0,5.</p>
  <h4>Poin bahasan</h4><p>Substitusi mode galat ε_j^n = ξ^n·e^(I·k·j·Δx); syarat stabil |G| = |ξ^(n+1)/ξ^n| ≤ 1 untuk semua bilangan gelombang θ = k·Δx.</p>
  <h4>Definisi &amp; notasi</h4><p>G faktor amplifikasi [-]; θ = k·Δx sudut fasa gelombang grid [rad].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk FTCS: G = 1 − 4·Fo·sin²(θ/2). Nilai terburuk saat sin²(θ/2) = 1 memberi 1 − 4Fo ≥ −1 → Fo ≤ 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode frekuensi tertinggi (zigzag antar-simpul θ = π), jika Fo = 0,6 maka G = 1 − 2,4 = −1,4. Karena |G| = 1,4 &gt; 1, galat 10⁻⁶ tumbuh menjadi 10⁻⁶ × (1,4)^50 ≈ 20,2 hanya dalam 50 langkah! Latihan: hitung nilai G terburuk untuk BTCS implisit 1/(1 + 4·Fo·sin²(θ/2)) (jawaban: selalu 0 &lt; G ≤ 1 untuk semua Fo &gt; 0, stabil tanpa syarat).</p>
  <h4>Batas Cakupan</h4><p>Analisis von Neumann mengasumsikan koefisien linier konstan dan syarat batas periodik; syarat batas kompleks tetap harus diuji numerik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10C–10D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira osilasi stabilitas hanya disebabkan oleh kesalahan koding tanpa memeriksa nilai Fo.</p>
  </details>
  <details>
  <summary><h3>B. Pengertian konsistensi, stabilitas, dan konvergensi (Teorema Lax)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tiga syarat matematis yang menjamin solusi numerik mendekati solusi eksak PDE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan galat pemotongan lokal, kestabilan, dan konvergensi global.</p>
  <h4>Poin bahasan</h4><p>Konsistensi (galat pemotongan → 0 saat Δx, Δt → 0); stabilitas (galat tidak meledak); konvergensi (solusi numerik → eksak); Teorema Ekuivalensi Lax.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk masalah linier well-posed: Konsisten + Stabil ⇔ Konvergen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi konsistensi lewat deret Taylor; verifikasi stabilitas lewat von Neumann; uji konvergensi empiris lewat penghalusan grid (grid refinement).</p>
  <h4>Contoh &amp; latihan</h4><p>Skema FTCS untuk difusi konsisten dan (bila Fo ≤ 0,5) stabil, sehingga dijamin konvergen. Sebaliknya, skema FTCS untuk adveksi murni justru selalu tidak stabil untuk semua Δt &gt; 0 sekalipun konsisten! Latihan: jika suatu skema konsisten tetapi tidak stabil, apakah ia konvergen? (jawaban: tidak).</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan Navier–Stokes nonlinier, Teorema Lax menjadi panduan konseptual karena pembuktian matematis global tidak selalu tersedia.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11A. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 4 dan 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap skema yang tidak meledak (stabil) pasti menghasilkan angka fisika yang benar (bisa saja tidak konsisten!).</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas adveksi 1D dan bilangan Courant (CFL)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan batas langkah waktu yang mengatur aliran berkecepatan u pada simulasi CFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Courant (CFL) dan menentukan Δt aman untuk skema eksplisit upwind.</p>
  <h4>Poin bahasan</h4><p>Persamaan adveksi murni ∂φ/∂t + u·∂φ/∂x = 0; syarat CFL = |u|·Δt/Δx ≤ 1 (gelombang informasi tidak boleh melompati lebih dari satu sel per langkah waktu).</p>
  <h4>Definisi &amp; notasi</h4><p>CFL = |u|·Δt/Δx bilangan Courant–Friedrichs–Lewy [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Δt ≤ Δx / |u|_max sehingga CFL ≤ 0,5–0,8 pada seluruh domain komputasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran CFD dengan kecepatan maksimum 20 m/s dan ukuran sel minimum Δx = 0,002 m, batas waktu CFL = 1 adalah Δt_max = 0,002 / 20 = 10⁻⁴ s (0,1 milidetik). Latihan: hitung Δt jika sel diperkecil menjadi 0,0005 m pada kecepatan sama (jawaban: 2,5×10⁻⁵ s).</p>
  <h4>Batas Cakupan</h4><p>Skema implisit melonggarkan batas stabilitas CFL, namun akurasi gelombang transien tetap paling baik bila CFL ≈ 1–5.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11A. Kunci simulasi transien CFD Bab 13–16. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengatur Δt = 1 detik pada simulasi transien aliran udara cepat bersel milimeter sehingga simulasi langsung divergen.</p>
  </details>
  <details>
  <summary><h3>D. Difusi numerik (false diffusion) dan dispersi numerik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesalahan pengaburan gradien tajam akibat skema orde satu vs riak akibat skema orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi artefak numerik yang merusak akurasi profil suhu atau konsentrasi.</p>
  <h4>Poin bahasan</h4><p>Skema upwind orde satu sangat stabil tetapi menambahkan difusi buatan Γ_num ≈ 0,5·ρ·u·Δx; central difference menimbulkan osilasi (dispersi) saat bilangan Peclet sel Pe &gt; 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pe = ρ·u·Δx / Γ bilangan Peclet sel [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Pe sel: gunakan skema orde dua terbatas (TVD / MUSCL / Quick) atau perhalus mesh agar aliran sejajar dengan arah grid.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pancaran fluida panas menyilang diagonal terhadap grid persegi kasar, upwind orde satu akan 'mengaburkan' suhu puncak secara palsu seolah fluida jauh lebih konduktif dari kenyataan. Latihan: mengapa masalah false diffusion mengecil saat mesh diperhalus? (jawaban: karena Δx mengecil sehingga Γ_num → 0).</p>
  <h4>Batas Cakupan</h4><p>Pada CFD industri modern, gunakan minimal skema upwind orde dua (Second-Order Upwind) untuk hasil laporan akhir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11C. Dibahas lebih dalam pada Bab 13 (Skema Diskritisasi CFD). Rujukan: Versteeg &amp; Malalasekera (2007), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan default skema upwind orde satu pada laporan akhir simulasi CFD karena mudah konvergen.</p>
  </details>
  <details>
  <summary><h3>E. Uji verifikasi kode dengan solusi eksak (method of manufactured solutions)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan implementasi kode numerik bebas dari bug indeks, tanda, atau syarat batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur orde konvergensi aktual p dari plot log(galat) terhadap log(Δx).</p>
  <h4>Poin bahasan</h4><p>Perbandingan galat L2 atau L_∞ terhadap solusi analitik 1D pada 3–4 tingkat mesh (N = 10, 20, 40, 80); kemiringan garis log–log menunjukkan orde skema p.</p>
  <h4>Definisi &amp; notasi</h4><p>p = log(E₁/E₂) / log(Δx₁/Δx₂) orde konvergensi teramati [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat saat Δx dipotong separuh: bila galat turun 4× maka p = 2 (sesuai teori orde dua); bila turun 2× maka ada bug orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi konduksi 1D dengan grid N = 20 (galat = 0,40 °C) dan N = 40 (galat = 0,10 °C), rasio E₁/E₂ = 4,0 sehingga orde teramati p = log₂(4) = 2,00 (terverifikasi!). Latihan: jika N = 40 memberi galat 0,20 °C (bukan 0,10 °C), berapa orde p-nya? (jawaban: p = 1,0).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi kode memastikan persamaan diselesaikan benar; validasi fisik memastikan persamaan yang dipilih mewakili realitas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10B–11D. Terkait dengan verifikasi CFD di Bab 17. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan verifikasi matematis (bebas bug) dengan validasi eksperimental (cocok dengan data dunia nyata).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dasar Metode Volume Hingga (FVM) dan Persamaan Konservasi CFD</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengalihkan fokus dari FDM ke Metode Volume Hingga (FVM) yang menjadi tulang punggung hampir seluruh perangkat lunak CFD komersial.</p>
  <details>
  <summary><h3>A. Persamaan transpor skalar umum (General Transport Equation)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kontinuitas, momentum, energi, dan spesies dalam satu bentuk konservatif baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keempat suku penyusun persamaan CFD: transien, konveksi, difusi, dan sumber.</p>
  <h4>Poin bahasan</h4><p>Bentuk ∂(ρφ)/∂t + div(ρ·φ·u) = div(Γ·grad φ) + S_φ; pemetaan φ = 1 (kontinuitas), φ = u,v,w (momentum), φ = h/T (energi).</p>
  <h4>Definisi &amp; notasi</h4><p>φ variabel skalar umum; Γ koefisien difusi; S_φ suku sumber (seperti gradien tekanan −∂p/∂x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap persamaan yang diaktifkan dalam CFD, periksa kecocokan koefisien Γ dan syarat batas masuk–keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan momentum arah-x untuk fluida inkompresibel, φ = u, Γ = μ (plus μ_t pada turbulen), dan suku sumber utama adalah −∂p/∂x + ρg_x. Latihan: sebutkan nilai φ, Γ, dan S_φ untuk persamaan kekekalan massa (kontinuitas) (jawaban: φ = 1, Γ = 0, S_φ = 0).</p>
  <h4>Batas Cakupan</h4><p>Pada aliran multifasa atau reaksi kimia, suku sumber S_φ mengandung interaksi antar-fasa atau laju panas reaksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 10A. Dasar integrasi volume kontrol FVM pada 12B. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku sumber tekanan −∂p/∂x saat menuliskan persamaan momentum fluida.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi volume kontrol dan Teorema Divergensi Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa FVM secara otomatis menjamin konservasi massa dan fluks lokal maupun global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah integral volume konveksi dan difusi menjadi jumlah fluks melalui permukaan sel.</p>
  <h4>Poin bahasan</h4><p>Integrasi ∭ div(J) dV = ∬ J·n dA; pencocokan tepat fluks keluar dari permukaan timur sel P dengan fluks masuk ke permukaan barat sel E.</p>
  <h4>Definisi &amp; notasi</h4><p>CV (Control Volume) sel komputasi; n vektor normal satuan menghadap keluar permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fluks total bersih melalui seluruh muka sel (timur, barat, utara, selatan) harus seimbang dengan laju perubahan dalam sel plus suku sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena massa yang keluar dari muka kanan sel 1 identik dengan massa yang masuk ke muka kiri sel 2, penjumlahan seluruh sel menghapus seluruh fluks dalam sehingga konservasi global terpenuhi tepat hingga presisi mesin! Latihan: mengapa konservasi lokal ini krusial pada mesh tak terstruktur segitiga/polihedral? (jawaban: mencegah timbulnya kebocoran massa palsu pada geometri melengkung rumit).</p>
  <h4>Batas Cakupan</h4><p>Sel dengan kualitas skewness atau non-orthogonality tinggi tetap menimbulkan galat interpolasi arah fluks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12A. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira FVM hanya dapat diterapkan pada sel persegi terstruktur seperti FDM klasik.</p>
  </details>
  <details>
  <summary><h3>C. Pembuatan mesh (jaring komputasi): terstruktur, tak terstruktur, dan inflasi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pilihan strategi mesh dan metrik kualitas geometris yang menentukan stabilitas solver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis sel dan mengevaluasi metrik skewness serta orthogonal quality.</p>
  <h4>Poin bahasan</h4><p>Sel heksahedral terstruktur (akurasi tinggi, jumlah sel hemat); sel tetrahedral/polihedral tak terstruktur (mudah untuk CAD kompleks); lapisan inflasi/prism layer tipis di dekat dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Skewness (0 ideal, hindari &gt; 0,95); Orthogonal quality (1 ideal, hindari &lt; 0,1); Aspect ratio.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa metrik kualitas mesh sebelum memulai solver: target skewness rata-rata &lt; 0,25 dan maksimum &lt; 0,85.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi aliran dalam katup bergeometri rumit, mesh inti polihedral yang dibungkus 5–10 lapis prism layer tipis di dinding menghasilkan keseimbangan terbaik antara jumlah sel dan akurasi lapisan batas. Latihan: mengapa sel prism layer tipis diperbolehkan memiliki aspect ratio tinggi di sepanjang dinding lurus? (jawaban: karena gradien kecepatan utama tegak lurus dinding, sedangkan sepanjang dinding gradiennya kecil).</p>
  <h4>Batas Cakupan</h4><p>Sel berelemen sangat runcing di dekat area separasi atau celah sempit dapat menghentikan konvergensi secara mendadak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12B. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 4 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lapisan prism layer di dekat dinding lalu memaksa sel tetrahedral besar membaca gradien tegangan geser dinding.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi syarat batas (boundary conditions) fisik yang konsisten</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ketidakstabilan solver akibat pasangan syarat batas yang saling bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi boundary condition yang tepat untuk aliran internal maupun eksternal.</p>
  <h4>Poin bahasan</h4><p>Velocity inlet + Pressure outlet (kombinasi paling stabil aliran internal); Mass flow inlet; Wall (no-slip / rough); Symmetry dan Periodic; menghindari dua boundary tekanan statik atau dua mass flow tanpa referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>No-slip wall: kecepatan fluida di dinding u = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ada minimal satu syarat batas tekanan tetap untuk mengunci level tekanan referensi pada aliran inkompresibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi pipa melengkung, gunakan velocity inlet di hulu (beri profil seragam atau berkembang penuh), no-slip wall di dinding pipa, dan pressure outlet (p_gauge = 0 Pa) di hilir yang ditempatkan cukup jauh (≥ 5–10D setelah belokan agar tidak terjadi backflow). Latihan: mengapa outlet tidak boleh dipasang tepat di belakang belokan atau katup? (jawaban: adanya aliran balik/backflow di bidang outlet mengganggu stabilitas numerik).</p>
  <h4>Batas Cakupan</h4><p>Pada aliran kompresibel supersonik, kombinasi syarat batas berubah mengikuti arah gelombang karakteristik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12A–12C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan velocity inlet di hulu DAN mass flow outlet di hilir sekaligus sehingga sistem over-constrained.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemantauan residual dan konvergensi solusi tunak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan residual turun semata dari konvergensi besaran teknik yang benar-benar dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tiga syarat berhenti konvergensi yang dapat dipertanggungjawabkan secara profesional.</p>
  <h4>Poin bahasan</h4><p>Residual iteratif (target ≤ 10⁻⁴ untuk momentum/turbulensi, ≤ 10⁻⁶ untuk energi); neraca massa global (|ṁ_in − ṁ_out|/ṁ_in &lt; 0,1%); kestabilan monitor fisik (Δp, C_D, T_out datar).</p>
  <h4>Definisi &amp; notasi</h4><p>Residual: ukuran seberapa jauh solusi saat ini belum memenuhi persamaan aljabar diskret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah berhenti hanya melihat grafik residual; pantau nilai Δp atau gaya drag setiap iterasi sampai mendatar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam simulasi diffuser, grafik residual kontinuitas bisa sudah turun ke 10⁻⁴ tetapi nilai Δp outlet masih naik-turun ±5%. Iterasi harus diteruskan hingga nilai Δp stabil di bawah variasi ±0,1%. Latihan: apa tanda bahwa aliran sebenarnya bersifat tak tunak (unsteady)? (jawaban: monitor gaya/tekanan berosilasi periodik stabil dan residual menolak turun meski mesh sudah baik).</p>
  <h4>Batas Cakupan</h4><p>Pada simulasi besar dengan osilasi pelepasan pusaran (vortex shedding), beralihlah ke solver transien.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12B–12D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 6 dan 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi selesai hanya karena mencapai batas default 500 iterasi meskipun residual masih tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Skema Diskritisasi Konveksi–Difusi dalam CFD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana suku konveksi diperlakukan pada FVM agar tetap stabil tanpa merusak ketajaman gradien fisik.</p>
  <details>
  <summary><h3>A. Keseimbangan fluks konveksi–difusi 1D dan bilangan Peclet sel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kekuatan aliran terarah terhadap penyebaran difusif pada satu sel FVM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Peclet sel Pe dan memilih skema diskritisasi yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Definisi F = ρu (fluks massa) dan D = Γ/Δx (konduktansi difusi); Pe = F/D = ρuΔx/Γ; perilaku solusi eksak eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Pe bilangan Peclet sel [-]; F fluks massa konvektif [kg/(m²·s)]; D konduktansi difusi [kg/(m²·s)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pe = ρ·u·Δx / Γ. Bila |Pe| &lt; 2, central difference stabil; bila |Pe| &gt; 2, central difference menghasilkan osilasi non-fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran udara (ρ = 1,2, μ = 1,8×10⁻⁵ Pa·s) dengan u = 5 m/s dan ukuran sel Δx = 0,01 m, Pe = 1,2 × 5 × 0,01 / 1,8×10⁻⁵ = 3.333 &gt;&gt; 2! Ini membuktikan hampir seluruh simulasi CFD rekayasa didominasi konveksi. Latihan: berapa ukuran sel Δx maksimum agar Pe ≤ 2 pada kasus udara tersebut? (jawaban: Δx ≤ 6 μm, mustahil untuk domain besar).</p>
  <h4>Batas Cakupan</h4><p>Pe kecil hanya tercapai pada difusi murni atau mesh super halus dekat dinding.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11D dan 12B. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai central difference murni pada seluruh domain CFD ber-Re tinggi sehingga suhu atau konsentrasi berosilasi liar.</p>
  </details>
  <details>
  <summary><h3>B. Skema Upwind Orde Satu (FUD) vs Orde Dua (SOU)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan trade-off klasik antara ketangguhan konvergensi dan ketajaman profil aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih skema upwind yang tepat untuk tahap inisialisasi iterasi versus tahap hasil akhir.</p>
  <h4>Poin bahasan</h4><p>Upwind orde satu memakai nilai sel di hulu saja (pasti bounded/positif, tapi penuh false diffusion); Upwind orde dua memakai gradien dua sel hulu (lebih tajam, dapat overshoot kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>FUD (First-Order Upwind); SOU (Second-Order Upwind); boundedness sifat tidak memunculkan ekstrem baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Praktik baku: jalankan 50–100 iterasi awal dengan FUD untuk menstabilkan medan aliran, lalu wajib ganti ke SOU untuk konvergensi hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi pencampuran dua arus air panas–dingin pada saluran miring dengan FUD menghasilkan batas lapisan pencampuran dua kali lebih kabur daripada SOU pada mesh yang sama. Latihan: mengapa FUD tidak pernah menciptakan suhu di atas T_maks atau di bawah T_min? (jawaban: karena koefisien tetangga selalu non-negatif/bounded).</p>
  <h4>Batas Cakupan</h4><p>SOU membutuhkan limiter gradien (seperti Barth–Jespersen) agar tidak memicu osilasi di sekitar gelombang kejut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13A. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengambil angka koefisien drag atau Δp akhir dari simulasi yang masih memakai FUD.</p>
  </details>
  <details>
  <summary><h3>C. Skema QUICK dan skema TVD (Total Variation Diminishing)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan skema orde tinggi berakurasi sangat baik untuk aliran laminar bergradien tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fungsi flux limiter dalam mencegah riak non-fisis pada skema orde tinggi.</p>
  <h4>Poin bahasan</h4><p>Skema QUICK (Quadratic Upstream Interpolation for Convective Kinematics, orde 3); konsep flux limiter (van Leer, Minmod, Superbee) pada skema TVD.</p>
  <h4>Definisi &amp; notasi</h4><p>TVD: variasi total solusi TV = Σ|φ_{i+1} − φ_i| tidak boleh bertambah terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan skema TVD atau QUICK pada aliran dengan gradien spesies atau antarmuka tajam (seperti simulasi dua fasa VOF).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transportasi pulsa konsentrasi persegi tajam, upwind orde satu meratakannya menjadi lonceng landai, sedangkan skema TVD dengan limiter van Leer menjaga tepi pulsa tetap curam tanpa osilasi. Latihan: apa tujuan utama limiter fluks pada skema TVD? (jawaban: memadukan akurasi orde tinggi di daerah halus dengan stabilitas orde satu di dekat gradien curam).</p>
  <h4>Batas Cakupan</h4><p>Skema QUICK asli terbatas pada mesh terstruktur atau semi-terstruktur.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 13B. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira skema berorde paling tinggi otomatis selalu paling baik meskipun menghasilkan konsentrasi negatif palsu.</p>
  </details>
  <details>
  <summary><h3>D. Diskritisasi difusi dan koreksi non-ortogonalitas mesh</h3></summary>
  <p><strong>Catatan:</strong> Menangani penyimpangan bentuk sel yang tidak tegak lurus pada geometri melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan koreksi non-ortogonal harus diaktifkan pada solver FVM.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi vektor antar-pusat sel menjadi komponen ortogonal dan koreksi silang (over-relaxed approach); dampak sudut &gt; 70° terhadap stabilitas iterasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut non-ortogonalitas θ_no: sudut antara vektor penghubung pusat sel dan vektor normal muka sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa statistik mesh: jika θ_no maksimum &lt; 70° (atau orthogonal quality &gt; 0,15), aktifkan 1–2 loop korektor non-ortogonal (seperti di OpenFOAM).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesh polihedral di sekitar belokan pipa tajam umumnya memiliki θ_no rata-rata ~15° dan maksimum ~55°, masih sangat aman untuk solver koreksi silang. Latihan: apa risiko jika θ_no &gt; 85°? (jawaban: matriks menjadi tidak dominan secara diagonal sehingga solver mudah divergen).</p>
  <h4>Batas Cakupan</h4><p>Solusi terbaik untuk sudut sangat buruk adalah memperbaiki kualitas mesh, bukan menambah jumlah korektor tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menaikkan under-relaxation tanpa memperbaiki sel mesh yang sangat miring (skewed).</p>
  </details>
  <details>
  <summary><h3>E. Faktor relaksasi bawah (under-relaxation factor α)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar pembaruan variabel nonlinier tidak melompat terlalu jauh di setiap iterasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur faktor under-relaxation secara wajar saat simulasi CFD mengalami osilasi residual.</p>
  <h4>Poin bahasan</h4><p>Pembaruan φ_baru = φ_lama + α·(φ_hitung − φ_lama); nilai tipikal α_p ≈ 0,3 (tekanan), α_u ≈ 0,7 (momentum), α_k ≈ 0,8 (turbulensi).</p>
  <h4>Definisi &amp; notasi</h4><p>α faktor under-relaxation (0 &lt; α ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika residual berosilasi liar namun kualitas mesh sudah baik, turunkan α momentum/tekanan sementara (misal α_p = 0,2, α_u = 0,5) hingga stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi aliran non-Newtonian kental yang viskositasnya berubah tajam setiap iterasi, menurunkan α viskositas ke 0,5 dan α momentum ke 0,5 mencegah lonjakan bolak-balik antar-iterasi. Latihan: apa akibatnya jika α disetel terlalu kecil (misal 0,05)? (jawaban: konvergensi menjadi sangat lambat dan residual bisa tampak datar secara semu).</p>
  <h4>Batas Cakupan</h4><p>Under-relaxation hanya memengaruhi jalur iterasi menuju solusi tunak, tidak mengubah persamaan fisik akhir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12E. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap residual datar akibat α = 0,01 berarti simulasi sudah konvergen sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kopling Tekanan–Kecepatan dan Algoritma SIMPLE</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan inti simulasi fluida tak termampatkan—ketiadaan persamaan eksplisit untuk tekanan—serta cara algoritma SIMPLE mengatasinya.</p>
  <details>
  <summary><h3>A. Masalah kopling tekanan–kecepatan pada fluida inkompresibel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tekanan tidak memiliki persamaan transpor tersendiri pada aliran ρ konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran tidak langsung tekanan sebagai pengunci agar medan kecepatan memenuhi kontinuitas.</p>
  <h4>Poin bahasan</h4><p>Pada aliran inkompresibel, kontinuitas ∇·u = 0 hanya berisi kecepatan; tekanan muncul di tiga persamaan momentum tanpa persamaan keadaan p(ρ).</p>
  <h4>Definisi &amp; notasi</h4><p>Grid tersusun selang-seling (staggered grid) vs grid kolokasi (collocated grid).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan dan kecepatan harus dipecahkan secara terkopel melalui iterasi tebakan-dan-koreksi yang memaksa ∇·u = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada grid kolokasi sederhana tanpa koreksi khusus, pola tekanan papan catur (checkerboard pressure: 100, 0, 100, 0) dapat memberi gradien tekanan pusat = 0 sehingga tidak terdeteksi oleh persamaan momentum! Latihan: sebutkan metode yang mencegah osilasi papan catur pada grid kolokasi modern (jawaban: interpolasi Rhie–Chow).</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran kompresibel berkecepatan tinggi, densitas berperan sebagai penghubung langsung melalui hukum gas ideal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12A. Dasar algoritma SIMPLE pada 14B. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira solver tekanan berbasis densitas (density-based) adalah pilihan terbaik untuk air berkecepatan rendah.</p>
  </details>
  <details>
  <summary><h3>B. Alur kerja algoritma SIMPLE (Semi-Implicit Method for Pressure-Linked Equations)</h3></summary>
  <p><strong>Catatan:</strong> Membedah enam langkah berulang yang mengonvergensikan medan tekanan dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan langkah algoritma SIMPLE mulai dari tebakan tekanan hingga koreksi kecepatan.</p>
  <h4>Poin bahasan</h4><p>Langkah: (1) tebak p*; (2) pecahkan momentum untuk u*, v*; (3) pecahkan persamaan koreksi tekanan p'; (4) perbarui p = p* + α_p·p'; (5) perbarui u, v; (6) pecahkan k, ε, T dan ulangi.</p>
  <h4>Definisi &amp; notasi</h4><p>p* tekanan tebakan; p' koreksi tekanan; α_p faktor under-relaxation tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi tekanan diturunkan dengan memasukkan persamaan koreksi kecepatan ke dalam hukum kekekalan massa sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran dalam pipa, setiap iterasi SIMPLE mendorong fluks massa yang belum seimbang keluar dari sel bertekanan tinggi ke sel bertekanan rendah hingga seluruh sel memenuhi ∇·u = 0. Latihan: mengapa algoritma SIMPLE mengabaikan kontribusi koreksi kecepatan sel tetangga dalam menurunkan persamaan p'? (jawaban: agar matriks p' tetap sederhana dan cepat dipecahkan, sehingga perlu under-relaxation α_p).</p>
  <h4>Batas Cakupan</h4><p>SIMPLE klasik agak lambat untuk aliran transien; gunakan varian PISO atau PIMPLE untuk simulasi tak tunak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14A. Rujukan: Versteeg &amp; Malalasekera (2007), §6.4.</p>
  <h4>Kesalahan umum</h4><p>Mengubah α_p menjadi 1,0 pada SIMPLE yang hampir selalu membuat koreksi tekanan berosilasi divergen.</p>
  </details>
  <details>
  <summary><h3>C. Varian algoritma: SIMPLEC, PISO, dan COUPLED</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi konvergensi algoritma modern yang tersedia di kode CFD komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih algoritma kopling tekanan–kecepatan yang optimal sesuai jenis kasus (tunak vs transien).</p>
  <h4>Poin bahasan</h4><p>SIMPLEC (koreksi konsisten, konvergensi lebih cepat dari SIMPLE); PISO (dua koreksi tekanan per langkah waktu, ideal untuk transien); Coupled solver (memecahkan p dan u bersamaan dalam satu matriks besar).</p>
  <h4>Definisi &amp; notasi</h4><p>SIMPLEC (Consistent); PISO (Pressure-Implicit with Splitting of Operators).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: (1) Tunak standar → SIMPLEC atau Coupled; (2) Transien dengan Δt kecil → PISO; (3) Transien Δt besar → PIMPLE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk simulasi aliran melewati silinder dengan mesh sedang di Fluent, solver Coupled sering kali konvergen dalam 100 iterasi dibanding 400–600 iterasi pada SIMPLE, meski memakai memori RAM lebih besar. Latihan: mengapa solver Coupled lebih haus memori RAM daripada SIMPLE? (jawaban: karena menyimpan dan memecahkan sistem matriks blok penuh untuk p, u, v, w secara serentak).</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan RAM komputer sering menjadi penentu utama kembali ke SIMPLE/SIMPLEC pada mesh puluhan juta sel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 14B. Rujukan: Versteeg &amp; Malalasekera (2007), §6.6–6.8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SIMPLE dengan 1 iterasi dalam per langkah waktu untuk simulasi transien yang cepat.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan turbulensi RANS: k–ε dan k–ω SST</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pendekatan praktis penutupan Reynolds-Averaged Navier–Stokes (RANS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model turbulensi yang tepat untuk aliran internal tertekan vs aliran dengan separasi.</p>
  <h4>Poin bahasan</h4><p>Viskositas turbulen μ_t (hipotesis Boussinesq); k–ε standar/realizable (andal untuk aliran pipa &amp; free shear); k–ω SST (memadukan akurasi k–ω di dekat dinding dan kebebasan k–ε di aliran bebas, unggul pada separasi diffuser).</p>
  <h4>Definisi &amp; notasi</h4><p>k energi kinetik turbulen [m²/s²]; ε laju disipasi [m²/s³]; ω laju disipasi spesifik [s⁻¹].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan k–ω SST sebagai pilihan bawaan paling aman untuk aerodinamika, diffuser, belokan tajam, dan drag benda tumpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam memprediksi pemisahan aliran di diffuser kerucut 12°, model k–ε standar cenderung menunda prediksi separasi sehingga pemulihan tekanan terlalu optimistis, sedangkan k–ω SST menangkap zona resirkulasi jauh lebih realistis. Latihan: dua besaran apa yang harus diberikan pada Velocity Inlet saat memakai model k–ε? (jawaban: intensitas turbulensi I [%] dan diameter hidraulik D_h atau rasio viskositas turbulen μ_t/μ).</p>
  <h4>Batas Cakupan</h4><p>RANS hanya memprediksi aliran rata-rata waktu; untuk kebisingan aeroakustik atau struktur pusaran detail diperlukan LES/DES.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12A. Terkait dengan aturan y⁺ pada 14E. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan simulasi dalam mode laminar ketika bilangan Reynolds pipa sebenarnya sudah 150.000.</p>
  </details>
  <details>
  <summary><h3>E. Persyaratan jarak sel dinding pertama (y⁺)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran sel prism layer pertama di dinding dengan model turbulensi yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tinggi sel dinding pertama Δy agar y⁺ berada di zona valid.</p>
  <h4>Poin bahasan</h4><p>Definisi y⁺ = y·u*/ν; wall function (30 ≤ y⁺ ≤ 300 untuk k–ε standar); resolved viscous sublayer (y⁺ ≤ 1 untuk k–ω SST tanpa wall function); bahaya zona buffer (5 &lt; y⁺ &lt; 30).</p>
  <h4>Definisi &amp; notasi</h4><p>y⁺ jarak tak berdimensi dinding [-]; u* = √(τ_w/ρ) kecepatan gesek [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi C_f dan τ_w = ½C_fρV²; 2) Hitung u* = √(τ_w/ρ); 3) Targetkan y = y⁺_target·ν / u*.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran air V = 2,0 m/s dengan u* ≈ 0,10 m/s dan ν = 1,0×10⁻⁶ m²/s: agar mencapai y⁺ = 1 (resolved k–ω SST), pusat sel pertama harus berjarak y = 1 × 10⁻⁶ / 0,10 = 10 μm (tinggi sel Δy = 20 μm!). Latihan: berapa jarak pusat sel pertama bila memakai wall function target y⁺ = 50? (jawaban: 0,50 mm).</p>
  <h4>Batas Cakupan</h4><p>Pada model k–ω SST modern dengan enhanced wall treatment, kode secara otomatis memadukan solusi halus dan wall function, namun y⁺ ≤ 1 tetap terbaik untuk perpindahan kalor dinding.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12C dan 14D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 3 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan sel dinding pertama sembarangan di zona buffer (y⁺ ≈ 10–15) yang membuat prediksi gesekan dan kalor paling tidak akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Simulasi CFD untuk Fluida Non-Newtonian dan Aliran Dua Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengawinkan teori Bab 1–8 ke dalam praktik pengaturan model fisik khusus di perangkat lunak CFD modern.</p>
  <details>
  <summary><h3>A. Implementasi model viskositas non-Newtonian di solver CFD</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan model Power-Law, Carreau, dan Herschel–Bulkley secara aman agar solver stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas bawah dan atas viskositas (clipping limits) untuk mencegah pembagian nol.</p>
  <h4>Poin bahasan</h4><p>Risiko viskositas membengkak ke tak hingga pada γ̇ = 0 untuk Power-Law dan Herschel–Bulkley; penggunaan batas η_min dan η_max; regulasi Papanastasiou untuk Bingham.</p>
  <h4>Definisi &amp; notasi</h4><p>η_min, η_max batas numerik viskositas [Pa·s] yang ditentukan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan model non-Newtonian dan tetapkan η_min/η_max sesuai batas data uji reometer; verifikasi tidak banyak sel yang 'mentok' di batas clipping setelah konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi ekstrusi polimer Power-Law (n = 0,4), tanpa batas η_max, daerah sudut mati berkecepatan nol memicu lonjakan matriks viskositas yang merusak residual dalam 5 iterasi. Menetapkan η_max sesuai plateau η₀ uji menyelesaikan masalah. Latihan: mengapa model Carreau lebih stabil secara numerik dibanding Power-Law? (jawaban: karena secara alami mendatar ke η₀ saat γ̇ → 0 dan η_∞ saat γ̇ → ∞).</p>
  <h4>Batas Cakupan</h4><p>Bila lebih dari 5–10% volume aliran utama menyentuh batas clipping, batas atau model reologi harus dikalibrasi ulang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A–2D dan 14B. Rujukan: Chhabra &amp; Richardson (2008), Bab 3; Versteeg &amp; Malalasekera (2007), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan model Bingham ideal tanpa regularisasi pada CFD sehingga terjadi pembagian nol di inti plug flow.</p>
  </details>
  <details>
  <summary><h3>B. Model Euler–Euler dua fasa: VOF (Volume of Fluid)</h3></summary>
  <p><strong>Catatan:</strong> Melacak batas permukaan bebas tajam antar dua fluida tak bercampur seperti air dan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan metode VOF tepat dipakai dan syarat mesh pada antarmuka.</p>
  <h4>Poin bahasan</h4><p>Satu himpunan persamaan momentum bersama; persamaan adveksi fraksi volume α; pelacakan batas tajam (free surface, sloshing, gelombang, gelembung besar tunggal).</p>
  <h4>Definisi &amp; notasi</h4><p>α_q fraksi volume fasa q (0 ≤ α_q ≤ 1; 0 = gas, 1 = cairan, 0,5 = antarmuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan ∂α/∂t + ∇·(αu) = 0 dengan skema kompresif (Geo-Reconstruct/MULES) dan jaga CFL_antarmuka ≤ 0,25–0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi pengisian tangki air atau pelimpahan air bendungan (dam break) menggunakan VOF menghasilkan bentuk gelombang permukaan yang sangat tajam bila grid di daerah antarmuka cukup rapat. Latihan: apakah VOF efisien untuk simulasi jutaan gelembung mikro di kolom aerasi? (jawaban: tidak, terlalu mahal; gunakan Eulerian–Eulerian multifluida).</p>
  <h4>Batas Cakupan</h4><p>VOF membutuhkan resolusi sel jauh lebih kecil daripada diameter gelembung terkecil yang ingin dilacak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5A dan 11C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai VOF pada mesh kasar untuk aliran kabut (spray) sehingga batas tetesan cepat hilang terdifusi.</p>
  </details>
  <details>
  <summary><h3>C. Model Mixture dan Eulerian–Eulerian multifluida</h3></summary>
  <p><strong>Catatan:</strong> Menangani aliran terdispersi padat dengan banyak gelembung atau partikel halus (slurry, fluidized bed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapabilitas model Mixture (sederhana) dan Eulerian penuh (lengkap antar-fasa).</p>
  <h4>Poin bahasan</h4><p>Model Mixture memakai satu momentum campuran dengan kecepatan selip aljabar; model Eulerian–Eulerian menyelesaikan persamaan momentum terpisah untuk tiap fasa lengkap dengan gaya drag, lift, dan virtual mass.</p>
  <h4>Definisi &amp; notasi</h4><p>K_gl koefisien pertukaran momentum (drag) antar-fasa gas–cair atau cair–padat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model Mixture untuk suspensi halus dengan rasio densitas sedang; gunakan Eulerian penuh (dengan KTGF untuk padatan) untuk fluidized bed gas–padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi unggun terfluidisasi Geldart B, model Eulerian–Eulerian Two-Fluid Model (TFM) mampu menangkap terbentuknya gelembung udara yang naik dan pecah di permukaan unggun. Latihan: sebutkan satu keunggulan utama model Mixture dibanding Eulerian penuh (jawaban: waktu komputasi dan kebutuhan memori jauh lebih ringan).</p>
  <h4>Batas Cakupan</h4><p>Ketepatan model Eulerian–Eulerian sangat bergantung pada pemilihan korelasi drag antar-fasa (Gidaspow, Syamlal–O'Brien, Schiller–Naumann).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8B dan 15B. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 11; Geldart (1973), hlm. 285–292, hlm. 285–292.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koefisien restitusi tabrakan partikel pada simulasi unggun terfluidisasi padat.</p>
  </details>
  <details>
  <summary><h3>D. Model Euler–Lagrange (DPM — Discrete Phase Model)</h3></summary>
  <p><strong>Catatan:</strong> Melacak lintasan partikel individual (tetesan semprot, debu, abu terbang) di dalam medan aliran kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kriteria fraksi volume rendah (&lt; 10%) sebelum memilih pendekatan DPM.</p>
  <h4>Poin bahasan</h4><p>Hukum kedua Newton untuk tiap partikel: m_p·du_p/dt = F_drag + F_gravitasi + F_apung; kopling satu arah (one-way) vs dua arah (two-way coupling).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_p waktu relaksasi partikel [s]; St = τ_p / τ_f bilangan Stokes [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan DPM untuk konsentrasi volume padatan C_v &lt; 10%. Aktifkan two-way coupling bila massa partikel melebihi ~10% massa fluida lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam simulasi siklon pemisah debu berbeban ringan, DPM melacak ribuan lintasan partikel untuk menghitung kurva efisiensi tangkapan (cut-off diameter d_50) terhadap kecepatan masuk gas. Latihan: apa yang terjadi jika partikel memiliki bilangan Stokes St &lt;&lt; 1? (jawaban: partikel mengikuti garis arus fluida secara sempurna).</p>
  <h4>Batas Cakupan</h4><p>DPM standar mengabaikan volume partikel yang mendesak fluida dan tabrakan antar-partikel (butuh DEM untuk C_v tinggi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7A dan 15C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan DPM standar tanpa tabrakan partikel (DEM) untuk memodelkan tumpukan padat di dasar silo.</p>
  </details>
  <details>
  <summary><h3>E. Strategi stabilisasi simulasi multifasa transien</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesulitan konvergensi khas aliran dua fasa akibat perbedaan densitas 1.000× lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan start-up iterasi multifasa yang stabil dari kondisi awal tenang.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi dengan aliran fasa tunggal atau kecepatan rendah; penggunaan adaptive time-stepping berbasis CFL_max; pemantauan konservasi massa kedua fasa terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>CFL_max ambang atas bilangan Courant otomatis untuk mengatur ukuran Δt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan Δt sangat kecil (misal 10⁻⁴ s) saat antarmuka mulai bergerak, lalu aktifkan adaptive time-step dengan batas CFL ≤ 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menyalakan blower di dasar unggun terfluidisasi pada simulasi TFM, menginjeksi kecepatan gas penuh dari nol pada langkah waktu pertama dengan Δt besar akan langsung memicu floating-point exception. Menaikkan kecepatan secara ramp dalam 0,1 s pertama menstabilkan simulasi. Latihan: metrik apa yang harus selalu dipantau terpisah selain residual pada simulasi VOF? (jawaban: total volume/massa fasa cair di dalam domain).</p>
  <h4>Batas Cakupan</h4><p>Simulasi multifasa 3D transien umumnya memakan waktu komputasi puluhan kali lebih lama daripada aliran fasa tunggal tunak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11C dan 15B–15D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi multifasa transien langsung dengan langkah waktu besar tanpa ramping kondisi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Reologi, Fluidisasi, dan CFD</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengikat perhitungan analitik dan pemodelan numerik dalam tiga studi kasus rekayasa nyata lintas sub-topik Buku 12.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Sizing pompa lumpur tambang (Bingham plastic)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan evaluasi tegangan luluh, bilangan Hedström, dan faktor koreksi viskositas pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan tekanan dan kebutuhan daya pompa untuk jalur pipa slurry sepanjang 400 m.</p>
  <h4>Poin bahasan</h4><p>Fluida lumpur: ρ = 1.300 kg/m³, τ_y = 10 Pa, μ_B = 0,03 Pa·s; pipa L = 400 m, D = 0,15 m, V = 1,8 m/s (turbulen atau laminar?).</p>
  <h4>Definisi &amp; notasi</h4><p>Re_B = ρVD/μ_B; He = ρD²τ_y/μ_B².</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung Re_B dan He; 2) Tentukan rezim aliran (bandingkan Re_B dengan Re_c); 3) Hitung f dan Δp; 4) Cek p_breakaway saat start-up ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan: Re_B = 1.300 × 1,8 × 0,15 / 0,03 = 11.700; He = 1.300 × 0,0225 × 10 / 0,0009 = 325.000. Tekanan start-up minimum (breakaway) p_b = 4 × 400 × 10 / 0,15 = 106,7 kPa (≈ 1,07 bar). Latihan: hitung laju alir volumetrik Q yang melewati pipa D = 0,15 m pada V = 1,8 m/s (jawaban: 0,0318 m³/s).</p>
  <h4>Batas Cakupan</h4><p>Pastikan memilih pompa slurry berlapis karet/logam keras tahan abrasi dan jalur flushing air bersih.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2B, 3C–3D, dan 4B–4E. Rujukan: Chhabra &amp; Richardson (2008), Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung Δp operasi tunak tanpa memeriksa apakah pompa mampu menembus p_breakaway saat start-up.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Desain awal pengering unggun terfluidisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan minimum u_mf, Δp unggun, Δp distributor, dan jendela operasi udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun spesifikasi blower udara dasar untuk mengeringkan serbuk partikel grup B.</p>
  <h4>Poin bahasan</h4><p>Partikel grup B (d_p = 400 μm, φ_s = 0,85, ρ_s = 1.400 kg/m³, ε_mf = 0,44, L_mf = 0,60 m); udara 60 °C (ρ_f = 1,06 kg/m³, μ = 2,0×10⁻⁵ Pa·s).</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_unggun = (1−ε_mf)(ρ_s − ρ_f)gL_mf; Δp_dist ≈ 0,30·Δp_unggun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek klasifikasi Geldart; 2) Hitung u_mf dari Ergun; 3) Hitung Δp_unggun dan Δp_dist; 4) Tambahkan margin 15% untuk daya blower.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan unggun konstan Δp_unggun = (1 − 0,44)(1.400 − 1,06)(9,81)(0,60) = 4.611 Pa ≈ 4,61 kPa. Dengan aturan 30%, Δp distributor ≥ 1,38 kPa, sehingga total tekanan statik minimum blower (tanpa duktus) ≈ 5,99 kPa. Latihan: bila rasio operasi dipilih u_0 = 2,5·u_mf dan u_mf = 0,09 m/s, hitung debit udara untuk kolom berdiameter 1,0 m (jawaban: ≈ 0,177 m³/s).</p>
  <h4>Batas Cakupan</h4><p>Perubahan kadar air selama pengeringan mengubah densitas ρ_s dan kohesivitas partikel (geser ke Grup C jika terlalu basah).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7C–7D dan 8A–8D. Rujukan: Geldart (1973), hlm. 285–292, hlm. 285–292.</p>
  <h4>Kesalahan umum</h4><p>Memilih blower hanya untuk Δp unggun tanpa menyertakan Δp pelat distributor dan siklon pengumpul debu.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Verifikasi CFD pipa belokan 90° dengan rugi minor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil simulasi RANS k–ω SST terhadap nilai tabel K_L Crane TP-410.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan siklus uji independensi grid (GCI) tiga tingkat mesh untuk satu komponen standar.</p>
  <h4>Poin bahasan</h4><p>Mesh kasar (200k sel), sedang (450k sel), halus (1 juta sel); metrik pembanding Δp dan K_L = 2Δp/(ρV²).</p>
  <h4>Definisi &amp; notasi</h4><p>GCI (Grid Convergence Index) ukuran ketidakpastian diskritisasi numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Setel syarat batas inlet berkembang penuh dan outlet ≥ 10D hilir; 2) Jalankan ketiga mesh dengan SOU dan k–ω SST; 3) Bandingkan K_L terhadap Crane TP-410.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesh kasar memberi K_L = 0,39, sedang memberi K_L = 0,34, dan halus memberi K_L = 0,33 (beda &lt; 3% dari sedang ke halus), maka mesh sedang sudah memadai (mesh-independent) untuk studi parametrik berikutnya. Latihan: mengapa outlet perlu ditarik minimal 10D ke hilir belokan? (jawaban: agar aliran sekunder Dean mereda sehingga tidak ada backflow di outlet).</p>
  <h4>Batas Cakupan</h4><p>Perbedaan kecil ±5–10% terhadap tabel Crane masih wajar karena variasi kekasaran dan model turbulensi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 12C–12E, 13B, dan 14D–14E. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggunakan satu mesh kasar tanpa menguji apakah hasil Δp berubah saat mesh diperhalus.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sensitivitas sifat fluida terhadap hasil CFD dan analitik</h3></summary>
  <p><strong>Catatan:</strong> Menilai parameter input mana yang paling menentukan akurasi output rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel sensitivitas sederhana ±10% pada input utama (K, n, ε_mf, atau y⁺).</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi indeks perilaku n pada Power-Law; sensitivitas porositas ε pada persamaan Ergun (∝ ε⁻³); sensitivitas kekasaran dinding pada CFD pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks sensitivitas S_x = (ΔY/Y) / (Δx/x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satu parameter input sebesar ±10% sementara yang lain tetap, lalu hitung perubahan persen pada Δp atau daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan Ergun, penurunan porositas sebesar 10% (misal dari 0,40 ke 0,36) menaikkan faktor ε⁻³ sebesar (0,40/0,36)³ = 1,372 (+37,2%!), jauh lebih sensitif daripada kenaikan kecepatan atau viskositas. Latihan: mana yang lebih sensitif dalam desain pompa Power-Law: kesalahan 10% pada K atau 10% pada n? (jawaban: kesalahan pada n, karena n berperan sebagai eksponen pada γ̇ⁿ).</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas lokal satu-per-satu tidak menangkap interaksi silang ekstrem antar-parameter.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2A, 7C, dan 16A–16C. Rujukan: Chhabra &amp; Richardson (2008), Bab 3 dan 5.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mengoptimalkan angka mesh hingga 0,1% sementara porositas unggun ε hanya ditebak kasar.</p>
  </details>
  <details>
  <summary><h3>E. Protokol dokumentasi dan reproduktibilitas proyek simulasi CFD</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar laporan teknis CFD agar dapat diaudit dan diulang oleh insinyur lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi metadata wajib: versi kode, gambar CAD, statistik mesh, model turbulensi, skema, dan kriteria konvergensi.</p>
  <h4>Poin bahasan</h4><p>Checklist 7 butir laporan CFD profesional (geometri/penyederhanaan, jumlah &amp; kualitas sel, model fisik &amp; reologi, boundary condition, skema diskritisasi, riwayat konvergensi &amp; neraca massa, uji independensi grid &amp; validasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Reproduktibilitas: kemampuan tim independen menghasilkan angka identik dari deskripsi laporan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan tabel metrik mesh, grafik residual, grafik monitor fisik (Δp/gaya), serta perbandingan terhadap hitung manual Buku 08 atau literatur.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan yang hanya memuat tangkapan layar kontur warna merah–biru tanpa skala satuan, nilai residual, atau statistik mesh tidak layak dipakai untuk pengambilan keputusan investasi pabrik. Latihan: sebutkan dua angka kontrol global wajib yang membuktikan konservasi massa CFD terjaga (jawaban: selisih ṁ_in dan ṁ_out dalam % serta grafik residual kontinuitas).</p>
  <h4>Batas Cakupan</h4><p>Standar audit internal spesifik industri (dirgantara/nuklir) mengikuti panduan ASME V&amp;V 20.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12E dan 16C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan laporan simulasi tanpa mencantumkan satuan sumbu legenda warna ataupun ukuran sel mesh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Validasi, Kesalahan Umum, dan Praktik Terbaik CFD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah jebakan klasik yang paling sering terjadi saat beralih dari perhitungan tangan menuju simulasi CFD industri.</p>
  <details>
  <summary><h3>A. Membedakan verifikasi (V) dan validasi (V) menurut ASME V&amp;V 20</h3></summary>
  <p><strong>Catatan:</strong> Mengunci perbedaan konseptual: 'solving the equations right' vs 'solving the right equations'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana uji verifikasi numerik dan validasi eksperimental yang terpisah.</p>
  <h4>Poin bahasan</h4><p>Verifikasi (grid independence, konvergensi iteratif, cek kode); validasi (perbandingan terhadap data uji angin/lab/lapangan dengan rentang ketidakpastian).</p>
  <h4>Definisi &amp; notasi</h4><p>V&amp;V (Verification and Validation).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan tahap verifikasi terlebih dahulu sebelum menyalahkan model turbulensi atau data eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah simulasi yang selisih 25% dari data uji pipa bisa saja murni karena mesh terlalu kasar (gagal verifikasi), bukan karena kesalahan model k–ω SST (gagal validasi). Latihan: uji independensi grid termasuk kategori verifikasi atau validasi? (jawaban: verifikasi).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran eksperimen sendiri memiliki ketidakpastian instrumen; kecocokan sempurna 0,0% tidak berarti model lebih benar dari fisika.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 11E dan 16C. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetel koefisien turbulensi secara manual (tuning) demi memaksa simulasi mesh kasar cocok dengan satu titik eksperimen.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan penyederhanaan geometri dan asumsi simetri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan memotong domain menjadi 2D atau simetri justru menghilangkan fenomena fisika utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko hilangnya pusaran 3D atau ketidakstabilan asimetris akibat asumsi simetri.</p>
  <h4>Poin bahasan</h4><p>Aliran melewati silinder pada Re &gt; 47 membentuk vortex shedding asimetris (memakai bidang simetri membekukan osilasi); belokan pipa memicu aliran sekunder 3D Dean.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi axisymmetry (simetri sumbu) vs planar symmetry (simetri bidang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan simetri hanya apabila geometri DAN fisika aliran benar-benar simetris sepanjang waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan bidang simetri tepat di garis tengah belakang silinder pada Re = 100 akan memaksa aliran tetap tunak dan memprediksi gaya angkat nol, menghapus jalan pusaran von Kármán yang sebenarnya terjadi! Latihan: apakah simulasi pipa lurus melingkar horizontal laminar cocok memakai asumsi 2D axisymmetry? (jawaban: ya, hemat komputasi luar biasa).</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan baut/flensa kecil tetap wajar bila jauh dari zona separasi atau perpindahan kalor utama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model 2D atau setengah-simetri untuk menangkap aliran sekunder berputar di dalam manifold 3D.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi ketidakstabilan dan error akibat domain terlalu pendek</h3></summary>
  <p><strong>Catatan:</strong> Menghindari gangguan pantulan batas inlet dan backflow di bidang outlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ukuran domain eksternal dan ekstensi pipa hulu–hilir yang memadai.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis pipa internal: ekstensi hulu 3–5D (bila profil belum berkembang) dan hilir 10–15D setelah fitting terakhir; domain eksternal: hulu 5L, samping/atas 5L, hilir 10–20L.</p>
  <h4>Definisi &amp; notasi</h4><p>Reversed flow / backflow: fluida masuk kembali melalui bidang outlet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika solver terus-menerus memunculkan peringatan 'reversed flow at pressure-outlet', perpanjang pipa outlet ke hilir hingga tidak ada lagi pusaran memotong bidang keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi katup kupu-kupu, menempatkan outlet hanya 2D di belakang cakram memotong zona resirkulasi sehingga memaksa distribusi tekanan yang salah dan membuat Δp meleset 15–20%. Latihan: apa alternatif terbaik jika ruang komputer terbatas untuk ekstensi pipa hulu? (jawaban: masukkan profil kecepatan berkembang penuh via UDF/persamaan).</p>
  <h4>Batas Cakupan</h4><p>Aturan 5L/10L dapat berbeda untuk benda tumpul sangat lebar dengan wake sangat panjang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memotong domain simulasi tepat di tepi geometri untuk menghemat jumlah sel.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis cepat lima penyebab divergensi solver CFD</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan troubleshooting sistematis saat simulasi crash atau residual meledak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri akar masalah divergensi dari mesh, batas, inisialisasi, hingga model fisik.</p>
  <h4>Poin bahasan</h4><p>Urutan cek: (1) kualitas mesh (skewness/negative volume); (2) satuan skala CAD (mm vs m!); (3) konsistensi boundary condition; (4) langkah waktu Δt/CFL atau α under-relaxation; (5) batas clipping sifat fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Floating point exception (FPE): angka NaN atau tak hingga saat iterasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji isolasi: jalankan mesh tersebut dengan model air Newtonian laminar sederhana; bila lancar, baru aktifkan turbulensi, panas, atau non-Newtonian satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu penyebab crash paling sepele adalah file CAD terimpor dalam satuan milimeter (1.000× lebih besar) tanpa diskalakan ke meter, sehingga bilangan Reynolds mendadak menjadi 1.000× lipat dan memicu divergensi instan! Latihan: mengapa mengaktifkan semua fisika (panas, radiasi, turbulensi, non-Newtonian, multifasa) secara serentak sejak iterasi 1 menyulitkan debugging? (jawaban: karena tidak jelas model mana yang memicu ketidakstabilan).</p>
  <h4>Batas Cakupan</h4><p>Jangan menghapus peringatan solver (warning) tanpa memahami dampak fisiknya terhadap angka akhir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12E dan 13E. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan spesifikasi komputer atau versi perangkat lunak saat simulasi meledak akibat sel berkualitas buruk.</p>
  </details>
  <details>
  <summary><h3>E. Etika pelaporan dan batas keandalan simulasi untuk keputusan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan budaya skeptisisme sehat saat menyajikan hasil CFD kepada manajemen atau klien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan asumsi, ketidakpastian, dan batasan validasi secara transparan dalam rekomendasi desain.</p>
  <h4>Poin bahasan</h4><p>CFD sebagai alat bantu pemahaman tren dan perbandingan desain A vs B, bukan pengganti mutlak uji sertifikasi fisik; kejujuran menyajikan margin galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Confidence interval simulasi (tipikal ±5–15% fasa tunggal, ±20–40% multifasa/reologi kompleks).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bandingkan minimal satu kasus dasar simulasi CFD dengan rumus analitik (Buku 08–10) atau uji lapangan sebelum menggunakannya untuk optimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam proyek modifikasi ruang bakar atau pipa minyak multifasa, hasil CFD sangat andal untuk mengurutkan mana desain paling rendah rugi tekannya (desain A lebih baik dari B), namun nilai absolut tetap memerlukan validasi uji prototipe. Latihan: sebutkan satu alasan mengapa membandingkan dua desain relatif (Δ) lebih akurat daripada satu angka absolut (jawaban: sebagian bias sistematis model turbulensi saling menghapuskan).</p>
  <h4>Batas Cakupan</h4><p>Untuk komponen keselamatan kritis (bejana tekan, katup pengaman nuklir, pesawat), hasil CFD wajib didampingi uji fisik resmi sesuai regulasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 17A–17D. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan prediksi angka tunggal CFD tanpa menyertakan asumsi dan rentang ketidakpastian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir Rumpun Mekanika Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum keterpaduan seluruh konsep reologi, aliran multifasa, dan CFD serta menutup kurikulum seri Mekanika Fluida.</p>
  <details>
  <summary><h3>A. Rangkuman matriks pemilihan model fluida kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan cepat pemilihan model dari sifat fluida dan konsentrasi fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih secara tepat model reologi atau multifasa berdasarkan data fisik awal.</p>
  <h4>Poin bahasan</h4><p>Newtonian tunggal → Darcy–Weisbach/Navier–Stokes; Power-Law/Carreau → pengenceran geser; Bingham/Herschel–Bulkley → tegangan luluh; gas–cair → HEM/Lockhart–Martinelli/VOF; cair–padat → Durand/Ergun/Geldart/TFM.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan berdasarkan dimensi jumlah fasa dan perilaku τ(γ̇).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jawab tiga pertanyaan saringan: (1) Berapa fasa hadir? (2) Apakah μ konstan terhadap γ̇ dan t? (3) Apakah ada geometri analitik baku atau butuh CFD 3D?</p>
  <h4>Contoh &amp; latihan</h4><p>Pasta gigi dalam pipa → 1 fasa, Bingham (Buckingham–Reiner); bubur pasir kasar → 2 fasa cair–padat mengendap (Durand); semprotan bahan bakar di silinder → 2 fasa encer (DPM). Latihan: model mana yang cocok untuk pengeringan biji kopi dengan hembusan udara dari bawah? (jawaban: unggun terfluidisasi gas–padat Geldart D / Ergun).</p>
  <h4>Batas Cakupan</h4><p>Topik transisi ke perpindahan panas konveksi dan pembakaran kimia dilanjutkan pada cabang Termodinamika/Motor Bakar.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–16. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–5; Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan semua persoalan fluida kompleks dengan satu model default tanpa menyaring jumlah fasa dan reologi.</p>
  </details>
  <details>
  <summary><h3>B. Alur kerja terintegrasi: hitungan tangan → FDM 1D → CFD 3D</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan strategi belajar dan kerja rekayasa bertahap yang paling efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hierarki pemodelan mulai dari estimasi analitik cepat hingga simulasi 3D berresolusi tinggi.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: hitung estimasi orde besar (order-of-magnitude) dengan rumus analitik; Tahap 2: uji sensitivitas parameter cepat via Python/FDM; Tahap 3: simulasi CFD 3D untuk geometri rumit dan optimasi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Order-of-magnitude check: verifikasi kewajaran pangkat sepuluh hasil hitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memulai simulasi CFD sebelum memiliki angka perkiraan analitik sederhana untuk dijadikan pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menjalankan simulasi CFD 3D unggun terfluidisasi selama 2 hari, insinyur menghitung u_mf dan Δp_unggun dengan persamaan Ergun dalam 5 menit sebagai patokan verifikasi. Latihan: mengapa tahap 1 (analitik) menghemat waktu proyek secara signifikan? (jawaban: langsung menangkap kesalahan satuan/asumsi besar dan memandu penentuan ukuran mesh serta rentang batas).</p>
  <h4>Batas Cakupan</h4><p>Hierarki ini tidak meniadakan kebutuhan uji laboratorium pada produk baru yang belum pernah ada presedennya.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10–17. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 1 dan 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuat geometri CAD super rinci dan mesh jutaan sel tanpa satu pun hitung tangan pembanding.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar tren modern: GPU-accelerated CFD dan surrogate modeling AI</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan arah perkembangan komputasi fluida kontemporer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran akselerasi GPU dan model pembelajaran mesin (Physics-Informed Neural Networks / Surrogate) untuk optimasi cepat.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan biaya komputasi RANS/LES tradisional; percepatan 10–50× solver CFD berbasis GPU; penggunaan data simulasi CFD untuk melatih surrogate model real-time.</p>
  <h4>Definisi &amp; notasi</h4><p>Surrogate model: model aproksimasi cepat yang dilatih dari himpunan simulasi fisika penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan AI/surrogate sebagai akselerator eksplorasi desain di dalam rentang data latih, lalu verifikasi desain pemenang dengan solver fisika penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam optimasi bentuk impeler pengaduk, 100 simulasi CFD resolusi tinggi dapat melatih model surrogate yang memprediksi bilangan daya N_p dalam milidetik untuk menguji ribuan variasi sudut bilah. Latihan: apa bahaya terbesar memakai model surrogate AI di luar rentang data latih? (jawaban: ekstrapolasi AI tidak dijamin mematuhi hukum konservasi massa atau momentum).</p>
  <h4>Batas Cakupan</h4><p>Materi mendalam pemrograman GPU/ML berada pada bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup topik CFD pengantar dengan konteks industri modern. Rujukan: Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira model AI surrogate dapat menggantikan sepenuhnya pemahaman persamaan dasar Navier–Stokes dan uji validasi.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan lintas rumpun menuju Termodinamika dan Motor Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani seri Mekanika Fluida (Buku 01–12) dengan seri cabang energi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana reologi, semprotan DPM, dan CFD menjadi modal utama cabang Motor Bakar &amp; Pembangkit Daya.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung ke Buku 13+ (Motor Bakar dan Pembakaran: semprotan bahan bakar DPM, pencampuran udara–bahan bakar CFD); Pembangkit Daya Termal (boilernya memakai aliran dua fasa dan CFB).</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan lintas rumpun dalam Cabang 03. Konversi Energi dan Termofluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan seluruh rumus kunci, konstanta tak berdimensi (Re, Fr, De, He, Fo, CFL, Pe, y⁺), dan kebiasaan verifikasi sebagai bekal cabang energi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Konsep kecepatan terminal dan semprotan DPM pada Bab 15D langsung dipakai memodelkan penguapan tetesan injektor diesel pada cabang Motor Bakar. Latihan: sebutkan satu rumpun berikutnya di cabang Konversi Energi yang membutuhkan teori aliran dua fasa uap–air dari Bab 5–6 (jawaban: Pembangkit Daya Termal dan Mesin Energi Terbarukan).</p>
  <h4>Batas Cakupan</h4><p>Fokus Buku 12 berakhir pada hidrodinamika isotermal dan pengantar CFD tanpa kinetika reaksi pembakaran.</p>
  <h4>Keterkaitan</h4><p>Penutup rumpun Mekanika Fluida dan jembatan ke Buku 13 (Motor Bakar dan Pembakaran). Rujukan: Chhabra &amp; Richardson (2008), Bab 1–8; Versteeg &amp; Malalasekera (2007), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke pemodelan CFD pembakaran sebelum menguasai dasar kopling tekanan–kecepatan dan turbulensi isotermal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan glosarium bilangan tak berdimensi Buku 12</h3></summary>
  <p><strong>Catatan:</strong> Mengonsolidasikan seluruh bilangan tak berdimensi baru yang diperkenalkan dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat arti fisik dan rumus tiap bilangan tak berdimensi utama secara cepat.</p>
  <h4>Poin bahasan</h4><p>Re_MR (laminar Power-Law), He (luluh Bingham), De (viskoelastisitas), St (inersia partikel), N_p (daya pengaduk), Fo (stabilitas difusi), CFL (stabilitas adveksi), Pe (konveksi vs difusi), y⁺ (jarak dinding turbulen).</p>
  <h4>Definisi &amp; notasi</h4><p>Sembilan bilangan tak berdimensi pengatur utama fluida kompleks dan CFD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap studi kasus baru, identifikasi bilangan tak berdimensi mana yang paling mendominasi rezim fisik dan numeriknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Fo = 0,8 pada FTCS eksplisit → pasti tidak stabil; jika CFL = 0,3 pada adveksi → stabil; jika He = 10⁵ pada lumpur → transisi turbulen tertunda jauh; jika De = 5 pada polimer → efek elastis kuat. Latihan: bilangan mana yang mengatur apakah partikel debu mampu mengikuti belokan aliran gas dengan tepat? (jawaban: bilangan Stokes St).</p>
  <h4>Batas Cakupan</h4><p>Nilai ambang setiap bilangan dapat berubah sedikit bergantung definisi panjang karakteristik L atau D pada masing-masing buku referensi.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 12. Rujukan: Chhabra &amp; Richardson (2008), Bab 1–8; Versteeg &amp; Malalasekera (2007), Bab 1–11; Geldart (1973), hlm. 285–292, hlm. 285–292.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan definisi panjang karakteristik D vs R saat mengevaluasi bilangan tak berdimensi antar-jurnal.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Chhabra, R. P., &amp; Richardson, J. F. (2008). <em>Non-Newtonian Flow and Applied Rheology: Engineering Applications</em> (2nd ed.). Butterworth-Heinemann. ISBN 978-0-7506-8532-0. https://shop.elsevier.com/books/non-newtonian-flow-and-applied-rheology/chhabra/978-0-7506-8532-0</li>
  <li>Versteeg, H. K., &amp; Malalasekera, W. (2007). <em>An Introduction to Computational Fluid Dynamics: The Finite Volume Method</em> (2nd ed.). Pearson Education Limited. ISBN 978-0-13-127498-3.</li>
  <li>Geldart, D. (1973). Types of Gas Fluidization. <em>Powder Technology</em>, 7(5), 285–292. https://doi.org/10.1016/0032-5910(73)80037-3</li>
  <li>White, F. M., &amp; Xue, H. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw Hill LLC. ISBN 978-1-260-25831-8.</li>
</ol>
