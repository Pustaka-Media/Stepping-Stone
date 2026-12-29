<h1>Blueprint Buku 22: Silikon Fotonik dan Integrasi Fotonik pada Chip</h1>

- **Bidang**: 03. FISIKA
- **Cabang**: 03. Fisika Atom, Molekul, dan Optik
- **Rumpun**: Fotonika dan Serat Optik
- **Nomor urut**: 124 (BP22)
- **Judul**: *Silikon Fotonik dan Integrasi Fotonik pada Chip*
- **Bahasa**: Bahasa Indonesia baku (istilah teknis asli dipertahankan bila lazim)
- **Struktur**: 21 bab, 106 subbab, setiap subbab memuat 8 label Brief berurutan (`Tujuan`, `Poin bahasan`, `Definisi & notasi`, `Rumus & prosedur`, `Contoh & latihan`, `Batas Cakupan`, `Keterkaitan`, `Kesalahan umum`).
- **Target pembaca**: Mahasiswa tingkat akhir fisika/teknik elektro, mahasiswa pascasarjana, peneliti, dan insinyur fotonik terpadu.
- **Prasyarat**: Elektromagnetika dasar, optik gelombang, fisika semikonduktor pengantar, dan materi fotonika dasar pada Buku 18–21.

<h2>Catatan Ruang Lingkup</h2>

Blueprint ini merancang buku teks komprehensif mengenai fisika dan rekayasa sirkuit terpadu fotonik berbasis silikon (*silicon photonics*), mulai dari sifat optik Silicon-on-Insulator (SOI), pandu gelombang, kopling serat-ke-chip, komponen pasif/aktif (MZI, MRR, modulator plasma-dispersion, detektor Ge-on-Si, integrasi laser III-V), platform komplementer Si₃N₄ dan heterogen (TFLN, BTO, PCM), hingga aplikasi transceiver pusat data, switch optik, komputasi fotonik/kuantum, sensor terpadu, PDK, pengujian wafer, ketidakpastian pengukuran GUM, dan peta jalan 2030+.

<h2>Daftar Pustaka Primer</h2>

- **[S-1]** Chrostowski, L., &amp; Hochberg, M. (2015). *Silicon Photonics Design: From Devices to Systems*. Cambridge University Press. DOI: `10.1017/CBO9781316084168`. URL: https://www.cambridge.org/core/books/silicon-photonics-design/BF3CF13E8542BCE67FD2BBC7104ECEAB
- **[S-2]** Soref, R. A., &amp; Bennett, B. R. (1987). *Electrooptical Effects in Silicon*. IEEE Journal of Quantum Electronics, 23(1), 123–129. DOI: `10.1109/JQE.1987.1073206`.
- **[S-3]** Reed, G. T., Mashanovich, G., Gardes, F. Y., &amp; Thomson, D. J. (2010). *Silicon optical modulators*. Nature Photonics, 4, 518–526. DOI: `10.1038/nphoton.2010.179`. URL: https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Silicon-optical-modulators/99513259402346
- **[S-4]** Miller, D. A. B. (2009). *Device Requirements for Optical Interconnects to Silicon Chips*. Proceedings of the IEEE, 97(7), 1166–1185.
- **[S-5]** Vivien, L., &amp; Pavesi, L. (2013). *Handbook of Silicon Photonics*. CRC Press.

<h2>Daftar Bab Buku 22</h2>

<details>
<summary><h2>Bab 1: Landasan Silikon Fotonik dan Platform Silicon-on-Insulator (SOI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi sifat optik silikon kristalin dan arsitektur wafer Silicon-on-Insulator (SOI) sebagai platform utama sirkuit terpadu fotonik (PIC).</p>
  <details>
  <summary><h3>A. Sifat optik silikon dan jendela transparansi inframerah dekat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa silikon buram pada cahaya tampak namun transparan di pita telekomunikasi 1.310 nm dan 1.550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas panjang gelombang transparansi silikon berdasarkan energi celah pita tidak langsung.</p>
  <h4>Poin bahasan</h4><p>Celah pita tidak langsung Si E_g = 1,12 eV (λ_g ≈ 1,11 μm); indeks bias tinggi n_Si ≈ 3,476 pada 1.550 nm; perbandingan terhadap SiO₂ (n ≈ 1,444) dan udara [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_g = 1,12 eV; h = 6,626 × 10⁻³⁴ J·s; c = 2,998 × 10⁸ m/s; n_Si ≈ 3,476; n_SiO2 ≈ 1,444; λ_c = hc / E_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: λ_g = hc / E_g (1,24 / E_g[eV] μm). Prosedur: 1. Konversi E_g ke joule. 2. Hitung λ_g silikon. 3. Bandingkan pita O (1.310 nm) dan pita C (1.550 nm) terhadap λ_g. 4. Evaluasi kontras indeks bias Δn = n_Si - n_SiO2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan E_g = 1,12 eV, diperoleh λ_g ≈ 1,107 μm; baik 1.310 nm maupun 1.550 nm berada di bawah ambang serapan pita. Latihan: hitung panjang gelombang potong germanium (E_g = 0,66 eV) dan jelaskan perannya sebagai detektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme rekayasa regangan kisi maupun paduan SiGe secara mendalam [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: dasar fotonika (BP18). Berlanjut ke arsitektur wafer SOI pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap silikon transparan untuk seluruh spektrum optik termasuk cahaya hijau 532 nm.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur wafer SOI dan lapisan Buried Oxide (BOX)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur tiga lapis standar industri 220 nm Si / 2–3 μm SiO₂ / substrat Si.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tebal minimum lapisan BOX agar mode pandu tidak bocor ke substrat silikon.</p>
  <h4>Poin bahasan</h4><p>Kontras indeks tinggi Δn ≈ 2,03; ketebalan lapisan perangkat 220 nm untuk mode tunggal pada 1.550 nm; fungsi BOX mencegah kebocoran gelombang evanesen [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_Si = 220 nm; t_BOX = 2–3 μm; γ_c = (2π/λ) √(n_eff² - n_SiO2²) koefisien peluruhan evanesen (m⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: E(y) = E_0 exp(-γ_c y). Prosedur: 1. Tentukan n_eff mode pandu TE₀. 2. Hitung γ_c di lapisan SiO₂. 3. Evaluasi pelemahan medan pada y = t_BOX. 4. Pastikan rugi kebocoran substrat kurang dari 0,01 dB/cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_eff = 2,40 pada λ = 1.550 nm dan n_SiO2 = 1,444, diperoleh γ_c ≈ 7,77 × 10⁶ m⁻¹ sehingga pada BOX setebal 2 μm amplitudo medan meluruh e^(-15,5) ≈ 1,8 × 10⁻⁷. Latihan: hitung ulang peluruhan jika BOX hanya 0,5 μm.</p>
  <h4>Batas Cakupan</h4><p>Rincian proses implantasi ion oksigen atau *wafer bonding* (Smart Cut) tidak diulas detail [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar geometri *strip waveguide* pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebocoran substrat pada mode TM yang memiliki ekor evanesen lebih panjang ke arah BOX.</p>
  </details>
  <details>
  <summary><h3>C. Efek termo-optik kuat pada silikon</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi sensitivitas indeks bias silikon terhadap perubahan suhu chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa dan panjang gelombang resonansi akibat perubahan suhu ΔT.</p>
  <h4>Poin bahasan</h4><p>Koefisien termo-optik Si dn/dT ≈ 1,86 × 10⁻⁴ K⁻¹ (sekitar 18× lebih besar dari silika!); pemanfaatan untuk pemanas *tuning* fasa vs tantangan stabilitas termal di *data center* [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>dn/dT = 1,86 × 10⁻⁴ K⁻¹; ΔT perubahan suhu (K); L panjang pandu (m); Δφ = (2π/λ) (dn_eff/dT) ΔT L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δλ / λ ≈ (1/n_g) (dn_eff/dT) ΔT. Prosedur: 1. Tentukan indeks grup n_g (sekitar 4,2 untuk Si strip). 2. Evaluasi pergeseran Δn_eff. 3. Hitung Δλ per kelvin (≈ 80–110 pm/K). 4. Tentukan daya pemanas yang dibutuhkan untuk pergeseran fasa π.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n_g = 4,2 dan dn_eff/dT ≈ 1,86 × 10⁻⁴ K⁻¹ pada λ = 1.550 nm, pergeseran resonansi cincin mencapai Δλ/ΔT ≈ 69 pm/K; kenaikan 10 K menggeser resonansi 0,69 nm. Latihan: hitung panjang minimum pandu untuk pergeseran fasa π pada ΔT = 20 K.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian kendali suhu aktif PID atau TEC tidak dibahas mendalam [S-1].</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perancangan *phase shifter* termo-optik dan stabilisasi MRR (Bab 5–6).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan indeks bias silikon stabil terhadap fluktuasi suhu ruang tanpa kompensasi.</p>
  </details>
  <details>
  <summary><h3>D. Ketiadaan efek Pockels pada silikon kristalin murni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan simetri inversi kisi berlian silikon yang meniadakan efek elektro-optik linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan simetri sentrosimetris kristal Si terhadap pemilihan mekanisme modulasi.</p>
  <h4>Poin bahasan</h4><p>Tensor suseptibilitas orde kedua χ⁽²⁾ = 0 pada kristal Si tak regang; efek Franz–Keldysh dan Kerr lemah; dominasi efek *plasma dispersion* Soref–Bennett [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>χ⁽²⁾ = 0; χ⁽³⁾ suseptibilitas orde ketiga; P_i = ε₀ χ⁽¹⁾ E_i + ε₀ χ⁽³⁾ E_i E_j E_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: 1. Identifikasi grup simetri kisi intan (Fd3m, sentrosimetris). 2. Uji transformasi polarisasi di bawah inversi ruang (E menuju -E, P menuju -P). 3. Simpulkan seluruh komponen χ⁽²⁾ bernilai nol. 4. Petakan alternatif modulasi praktis (pembawa bebas, SiGe, atau hibrida LiNbO₃).</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak adanya efek Pockels membuat modulator silikon memerlukan injeksi atau deplesi pembawa bebas dengan perubahan Δn ≈ -1,5 × 10⁻³ pada ΔN ≈ 10¹⁸ cm⁻³ [S-2]. Latihan: bandingkan keunggulan kristal tak sentrosimetris seperti LiNbO₃ terhadap Si.</p>
  <h4>Batas Cakupan</h4><p>Teknik *strained silicon* untuk memecah simetri inversi hanya dirujuk sekilas [S-3].</p>
  <h4>Keterkaitan</h4><p>Mendasari seluruh fisika modulator silikon pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencari konstanta r₃₃ Pockels pada silikon murni untuk mendesain modulator fasa linear.</p>
  </details>
  <details>
  <summary><h3>E. Kompatibilitas ekosistem CMOS dan batas resolusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan ekonomi dan skala volume silikon fotonik memanfaatkan infrastruktur pabrik mikroelektronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kompromi ukuran fitur, rugi hamburan dinding samping, dan kerapatan integrasi.</p>
  <h4>Poin bahasan</h4><p>Wafer 200 mm / 300 mm; Process Design Kit (PDK); variasi ketebalan ±2 nm dan lebar ±5–10 nm yang menggeser fasa serta resonansi; batas cakupan tidak membahas litografi EUV secara rinci [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>δw variasi lebar waveguide (nm); δn_eff sensitivitas indeks efektif terhadap geometri; dB/cm rugi rambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi PDK: 1. Identifikasi parameter kritis sel standar (lebar, tebal, doping). 2. Hitung sensitivitas δn_eff/δw. 3. Perkirakan deviasi fasa atau λ_res akibat toleransi ±5 nm. 4. Terapkan mekanisme kalibrasi atau *tuning* pasca-fabrikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pandu gelombang 500 × 220 nm, variasi lebar hanya 5 nm dapat mengubah n_eff sekitar ~0,01 sehingga menggeser resonansi cincin lebih dari 3 nm. Latihan: hitung pergeseran panjang gelombang untuk δn_eff = 0,008 pada n_g = 4,2 dan λ = 1.550 nm.</p>
  <h4>Batas Cakupan</h4><p>Proses kimia *etching* plasma dan detail masker litografi berada di luar cakupan buku ini [S-1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas proses dengan topik toleransi fabrikasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh komponen fotonik di atas satu wafer memiliki panjang gelombang resonansi identik tanpa variasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pandu Gelombang Silikon: Strip, Rib, dan Slot</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji penjalaran mode elektromagnetik terpandu dalam berbagai penampang waveguide silikon berkontras tinggi beserta kurungan optik dan rugi rambatnya.</p>
  <details>
  <summary><h3>A. Persamaan Maxwell dan metode indeks efektif pada pandu kanal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan indeks efektif n_eff dan batas operasi mode tunggal secara aproksimasi analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung n_eff dan syarat dimensi agar pandu gelombang silikon hanya mendukung mode dasar TE₀.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi pemisahan variabel (Metode Indeks Efektif / EIM); syarat n_SiO2 kurang dari n_eff kurang dari n_Si; mengapa dimensi 450–500 nm × 220 nm menjadi standar mode tunggal pita C [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>n_eff = β / k₀; k₀ = 2π / λ; w lebar pandu (nm); h tinggi pandu (nm); V bilangan frekuensi ternormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: β² = k₀² n_eff². Prosedur EIM: 1. Selesaikan persamaan dispersi *slab* vertikal setebal h untuk memperoleh n_slab. 2. Gunakan n_slab sebagai indeks inti pada *slab* horizontal selebar w. 3. Cari nilai eigen mode TE₀ dan periksa apakah mode orde pertama TE₁ masih di bawah *cutoff*. 4. Verifikasi dengan simulasi numerik FDE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1.550 nm, pandu *strip* Si 500 nm × 220 nm memiliki n_eff ≈ 2,44 untuk mode TE₀ dan n_eff ≈ 1,77 untuk mode TM₀, mendukung operasi mode tunggal yang stabil. Latihan: jelaskan mengapa mode TE₁ mulai muncul bila lebar diperluas melampaui ~600–650 nm.</p>
  <h4>Batas Cakupan</h4><p>Algoritma numerik *Finite-Difference Eigenmode* (FDE) penuh tidak diturunkan di sini [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: arsitektur SOI (Subbab 1.B). Berlanjut ke perbandingan *strip* vs *rib* (Subbab 2.B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus *weakly guiding* serat optik untuk pandu silikon berkontras tinggi Δn ≈ 2.</p>
  </details>
  <details>
  <summary><h3>B. Pandu gelombang strip versus rib (ridge)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurungan optik, jari-jari tekuk minimum, dan kemudahan kontak listrik antara geometri strip dan rib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih geometri pandu gelombang yang sesuai untuk sirkuit pasif rapat versus modulator aktif ber-doping.</p>
  <h4>Poin bahasan</h4><p>Pandu *strip* (*channel*): terkurung penuh, tekukan tajam R ≈ 5 μm, rugi ~1–2 dB/cm; pandu *rib*: etsa parsial (mis. 90 nm *slab*), memudahkan kontak logam samping untuk modulator PN, rugi lebih rendah (~0,3–1 dB/cm) tetapi jari-jari tekuk lebih besar [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>h_slab ketebalan sisa *slab* (nm); h_core tinggi inti total (nm); R jari-jari tekuk minimum (μm); α_loss rugi rambat (dB/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan geometri: 1. Cek kebutuhan kontak listrik (p-n/p-i-n) yang memerlukan *slab* penghantar. 2. Evaluasi anggaran luas chip dan jari-jari tekuk minimum. 3. Bandingkan rugi hamburan dinding samping. 4. Kombinasikan keduanya melalui transisi *taper* adiabatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah modulator MZI memakai pandu *rib* 500 nm dengan *slab* 90 nm agar elektron/lubang mengalir dari kontak logam tanpa menyentuh inti optik, sementara perutean pasif memakai *strip* bertekuk R = 5 μm. Latihan: sebutkan mengapa *strip waveguide* sulit dipakai langsung sebagai modulator deplesi PN lateral.</p>
  <h4>Batas Cakupan</h4><p>Optimasi profil *taper* transisi *strip-ke-rib* dirujuk ke Subbab 4.E [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan struktur fisik modulator PN pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membuat tekukan R = 5 μm pada pandu *rib* dangkal sehingga memicu rugi radiasi besar.</p>
  </details>
  <details>
  <summary><h3>C. Pandu gelombang slot dan kurungan medan di celah udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek diskontinuitas medan listrik normal untuk memusatkan cahaya di dalam celah sempit berindeks rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan intensitas medan listrik tegak lurus di batas Si/udara atau Si/polimer.</p>
  <h4>Poin bahasan</h4><p>Syarat batas kontinuitas D_⊥ = ε E_⊥ sehingga E_slot = (n_Si² / n_udara²) E_Si ≈ 12 × E_Si; aplikasi pada sensor kimia/biologis dan modulator polimer elektro-optik [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>w_slot lebar celah (50–150 nm); n_slot indeks bahan di celah; faktor peningkatan intensitas (n_Si / n_slot)⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: E_slot / E_Si = (n_Si / n_slot)². Prosedur: 1. Tentukan polarisasi TE agar medan listrik tegak lurus dinding vertikal celah. 2. Hitung rasio kuadrat indeks bias. 3. Evaluasi fraksi daya yang terkurung di dalam celah (umumnya 25–40%). 4. Nilai sensitivitas rugi hamburan dinding ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batas Si (n = 3,48) dan udara (n = 1,00), medan listrik melompat 12,1 kali lebih kuat di dalam celah sempit 100 nm, membuat kerapatan energi listrik sangat terkonsentrasi di luar silikon. Latihan: hitung rasio lonjakan medan jika celah diisi polimer n = 1,6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kimia fungsionalisasi permukaan untuk biosensing [S-5].</p>
  <h4>Keterkaitan</h4><p>Melengkapi variasi geometri pandu pasif untuk Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai polarisasi TM pada *vertical slot waveguide* lalu heran tidak terjadi peningkatan medan di dalam celah.</p>
  </details>
  <details>
  <summary><h3>D. Indeks grup (n_g) dan dispersi kromatik pandu silikon</h3></summary>
  <p><strong>Catatan:</strong> Membedakan indeks efektif fase n_eff dari indeks grup n_g yang mengatur kecepatan pulsa dan jarak antar-puncak resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks grup n_g dan parameter dispersi D dari kurva n_eff(λ).</p>
  <h4>Poin bahasan</h4><p>Dispersi pandu gelombang (*waveguide dispersion*) dominan melampaui dispersi material pada kontras tinggi; nilai khas n_g ≈ 4,1–4,3 untuk TE₀ strip 500×220 nm; rekayasa dispersi anomali untuk fotonika non-linier [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>n_g = n_eff - λ (dn_eff / dλ); D = -(λ / c) (d²n_eff / dλ²) dalam ps/(nm·km); v_g = c / n_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: n_g = n_eff - λ (dn_eff/dλ). Prosedur: 1. Hitung n_eff pada minimal tiga titik panjang gelombang sekitar λ₀ (mis. 1.540, 1.550, 1.560 nm). 2. Dekati turunan dn_eff/dλ dengan beda tengah. 3. Evaluasi n_g dan kecepatan grup v_g. 4. Hitung *Free Spectral Range* (FSR) interferometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika n_eff(1.540 nm) = 2,451 dan n_eff(1.560 nm) = 2,429 (n_eff(1.550) = 2,440), maka dn_eff/dλ ≈ -1,10 × 10⁶ m⁻¹ sehingga n_g = 2,440 - 1,55×10⁻⁶(-1,10×10⁶) ≈ 4,145. Latihan: hitung v_g untuk nilai n_g tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis dispersi orde tinggi (β₃, β₄) untuk sisir frekuensi mikro dibahas pada Bab 12 [S-5].</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung rumus FSR MZI dan MRR pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai indeks fase n_eff = 2,44 (bukan n_g ≈ 4,2) saat menghitung FSR cincin resonator.</p>
  </details>
  <details>
  <summary><h3>E. Rugi hamburan dinding samping, rugi tekuk, dan polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber utama atenuasi linier pandu silikon serta sifat birefringensi kuatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi rugi hamburan berdasarkan kekasaran dinding σ dan panjang korelasi L_c (model Payne–Lacey).</p>
  <h4>Poin bahasan</h4><p>Kekasaran tepi akibat etsa memicu hamburan proporsional σ² dan Δn²; kerugian *mode mismatch* dan radiasi pada tekukan tajam R kurang dari 5 μm; birefringensi geometris besar (n_eff,TE - n_eff,TM ≈ 0,6–0,7) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>α_scat rugi hamburan (dB/cm); σ deviasi kekasaran dinding (nm); R jari-jari tekuk (μm); B = n_eff,TE - n_eff,TM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi rugi: 1. Pilih lebar pandu sedikit lebih besar (mis. 500–600 nm) untuk menjauhkan ekor medan dari dinding samping. 2. Gunakan tekukan kurva Euler atau *bezier* untuk menekan *mode mismatch*. 3. Tentukan batas R ≥ 5 μm untuk strip TE₀. 4. Hitung total anggaran rugi sirkuit dalam dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Pandu *strip* 500×220 nm modern umumnya memiliki rugi rambat 1,0–2,0 dB/cm, sedangkan dengan pelebaran adiabatik ke 1,2–2,0 μm pada jalur lurus panjang rugi turun hingga di bawah 0,5 dB/cm. Latihan: hitung total rugi pada jalur sepanjang 4 cm jika α = 1,5 dB/cm.</p>
  <h4>Batas Cakupan</h4><p>Pengurangan kekasaran secara fisik melalui oksidasi termal tidak diuraikan sebagai langkah pabrik [S-1].</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan pandu rugi ultra-rendah Si₃N₄ pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan indeks efektif antara mode TE dan TM saat merancang komponen sirkuit bebas-polarisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kopling Cahaya ke Chip: Grating Coupler dan Edge Coupler</h2></summary>
<p><strong>Catatan:</strong> Tantangan klasik silikon fotonik adalah menyambungkan serat optik bermode ~10 μm ke pandu silikon ~0,5 μm. Bab ini membahas dua antarmuka utama tersebut.</p>
  <details>
  <summary><h3>A. Ketidaksesuaian ukuran mode serat optik versus pandu silikon</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi rugi kopling akibat perbedaan luas mode hingga ratusan kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi kopling tumpang tindih (*overlap integral*) Gaussian sederhana antara SMF-28 dan strip Si.</p>
  <h4>Poin bahasan</h4><p>Diameter bidang mode (MFD) SMF-28 ≈ 10,4 μm pada 1.550 nm vs mode Si ≈ 0,5 × 0,25 μm; rugi kopling langsung *butt-coupling* mencapai lebih dari 15–20 dB per antarmuka [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>w_1, w_2 jari-jari mode (μm); η_overlap = [2 w_1 w_2 / (w_1² + w_2²)]²; IL = -10 log₁₀(η_overlap) dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: IL(dB) = -10 log₁₀([2 w_1 w_2 / (w_1² + w_2²)]²). Prosedur: 1. Masukkan jari-jari mode serat w_1 ≈ 5,2 μm. 2. Masukkan aproksimasi jari-jari mode Si w_2 ≈ 0,25 μm. 3. Hitung efisiensi tumpang tindih η. 4. Konversi ke rugi dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa struktur pengubah mode, η ≈ [2(5,2)(0,25) / (5,2² + 0,25²)]² ≈ 0,0092 sehingga rugi kopling langsung mencapai IL ≈ 20,4 dB per sisi! Latihan: hitung ulang IL jika ukuran mode chip diperbesar menjadi w_2 = 2,5 μm.</p>
  <h4>Batas Cakupan</h4><p>Integrasi lensa mikro pada ujung serat lensed tidak dibahas sebagai desain optika bebas [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan mutlak dibutuhkannya *grating coupler* (Subbab 3.B) atau *edge coupler* (Subbab 3.D).</p>
  <h4>Kesalahan umum</h4><p>Menghitung pantulan Fresnel saja tanpa memperhitungkan ketidaksesuaian ukuran mode geometris.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip difraksi dan kondisi Bragg pada grating coupler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kisi periodik silikon membelokkan cahaya vertikal/miring dari atas chip masuk ke pandu horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode kisi Λ untuk panjang gelombang target 1.550 nm dan sudut serat θ.</p>
  <h4>Poin bahasan</h4><p>Syarat pencocokan fasa orde pertama difraksi; sudut miring khas θ = 8°–12° untuk menghindari pantulan balik orde kedua; efisiensi puncak standar ~35–50% (−3 hingga −4,5 dB) [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Λ periode kisi (nm); n_eff indeks efektif rata-rata kisi; n_c indeks selimut atas (SiO₂ ≈ 1,444); θ sudut datang serat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Λ = λ₀ / (n_eff - n_c sin θ). Prosedur: 1. Tentukan λ₀ = 1.550 nm dan sudut θ = 10°. 2. Taksir n_eff rata-rata kisi dari *fill factor* f ≈ 0,5. 3. Hitung Λ. 4. Uji apakah panjang gelombang masih masuk ke pita lebar 1-dB yang diinginkan (~30–40 nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ₀ = 1.550 nm, n_eff ≈ 2,80, n_c = 1,444, dan θ = 10° (sin 10° = 0,174), diperoleh Λ = 1.550 / (2,80 - 0,251) ≈ 608 nm. Latihan: hitung pergeseran sudut θ yang dibutuhkan jika Λ tetap 608 nm namun panjang gelombang berubah ke 1.580 nm.</p>
  <h4>Batas Cakupan</h4><p>Simulasi FDTD 2D/3D penuh untuk optimasi profil gigi kisi tidak dijabarkan [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat pandu SOI (Bab 2). Dilengkapi peningkatan efisiensi pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Memasang serat pada sudut θ = 0° tegak lurus sehingga pantulan orde kedua kembali kuat ke sumber laser.</p>
  </details>
  <details>
  <summary><h3>C. Peningkatan efisiensi grating coupler: apodisasi dan subwavelength</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara mengatasi dua rugi utama grating coupler standar: radiasi ke bawah substrat dan ketidaksesuaian profil eksponensial terhadap Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi *apodization*, *bottom reflector*, dan *subwavelength grating* (SWG) dalam menekan rugi hingga kurang dari 1,5 dB.</p>
  <h4>Poin bahasan</h4><p>Profil emisi kisi seragam bersifat eksponensial (overlap ~80% ke Gaussian); *apodization* memvariasikan *fill factor*; cermin logam/DBR bawah memantulkan cahaya kembali ke atas; sensitivitas polarisasi kuat (TE vs 2D *polarization-splitting grating*) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>FF = w_gigi / Λ faktor pengisian; BW_1dB lebar pita 1-dB (nm); η_dir arah pancaran ke atas (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi: 1. Tambahkan bagian *apodized* pada ujung awal kisi agar daya awal keluar lembut menyerupai Gaussian. 2. Gunakan ketebalan BOX optimal (≈ λ / 2n_SiO2 ganjil) untuk interferensi konstruktif pantulan substrat. 3. Uji lebar pita optik 1-dB. 4. Evaluasi *polarization-dependent loss* (PDL).</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi lapisan polisilikon tambahan (*overlay*) dan apodisasi dapat menurunkan rugi *grating coupler* dari ~4,5 dB menjadi sekitar 1,0–1,5 dB pada pita C dengan lebar pita 1-dB ~35 nm. Latihan: jelaskan keuntungan *grating coupler* bagi pengujian tingkat wafer dibandingkan *edge coupler*.</p>
  <h4>Batas Cakupan</h4><p>Detail desain *dual-etch* spesifik foundry tidak dibahas [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pilihan utama pengujian massal wafer (Subbab 16.B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap *grating coupler* standar 1D memiliki lebar pita sama luasnya dengan *edge coupler* untuk seluruh pita O+C+L.</p>
  </details>
  <details>
  <summary><h3>D. Edge coupler dan inverse taper (spot-size converter)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme ujung pandu meruncing terbalik (*inverse taper*) untuk memperbesar ukuran mode mendekati serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa penyempitan ujung silikon ke kurang dari 150 nm justru memperbesar bidang mode optik.</p>
  <h4>Poin bahasan</h4><p>Saat lebar Si mengecil ke ~80–150 nm, cahaya terdorong keluar membentuk mode besar yang cocok dengan serat *lensed* atau *high-NA* (UHNA); lebar pita sangat luas ( lebih dari 100 nm) dan rugi rendah (~0,5–1,5 dB); sensitivitas polarisasi rendah [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>w_tip lebar ujung *inverse taper* (nm); L_taper panjang zona meruncing (100–300 μm); NA bukaan numerik serat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: 1. Pilih lebar ujung w_tip berdasarkan batas resolusi minimum foundry (mis. 120–150 nm). 2. Tentukan panjang L_taper adiabatik untuk menekan rugi transisi ke kurang dari 0,1 dB. 3. Cocokkan ukuran mode ujung terhadap MFD serat *lensed*/UHNA (~3–5 μm). 4. Pastikan toleransi *dicing* dan pemolesan tepi die.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan lebar ujung *inverse taper* 120 nm dalam selimut SiO₂ sepanjang 200 μm, mode TE dan TM sama-sama meluas hingga ~3 μm sehingga rugi kopling ke serat UHNA dapat turun ke sekitar 1,0 dB di seluruh rentang 1.260–1.600 nm. Latihan: bandingkan keunggulan *edge coupler* terhadap *grating coupler* untuk transceiver WDM pita lebar.</p>
  <h4>Batas Cakupan</h4><p>Rincian mekanika perekat epoksi indeks cocok (*index-matching*) dibahas pada Bab 10 [S-1].</p>
  <h4>Keterkaitan</h4><p>Berperan krusial dalam pengemasan *fiber array* komersial (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira memperlebar ujung pandu silikon akan lebih baik dibanding menyempitkannya saat mencocokkan mode ke serat optik kecil.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan sistematis grating coupler versus edge coupler</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks pengambilan keputusan pemilihan metode kopling berdasarkan kebutuhan pengujian, lebar pita, dan kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antarmuka optik optimal untuk purwarupa riset, modul *data center* berdaya rendah, atau pengindraan lebar pita.</p>
  <h4>Poin bahasan</h4><p>Parameter: lokasi akses (atas wafer vs tepi chip), lebar pita (~30–40 nm vs  lebih dari 100 nm), rugi insersi, PDL, toleransi pergeseran penyelarasan (μm), dan biaya *packaging* [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>IL (dB); BW_1dB (nm); PDL (dB); toleransi lateral ±Δx (μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: 1. Periksa apakah pengujian tingkat wafer otomatis dibutuhkan (wajib *grating coupler*). 2. Periksa lebar spektrum operasi (bila pita O+C penuh, pilih *edge coupler*). 3. Hitung toleransi kesalahan posisi serat 1-dB. 4. Tinjau kepadatan jumlah kanal *fiber array*.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transceiver DR4 pita O 1.310 nm berkecepatan tinggi yang peka daya, *edge coupler* disukai karena rugi rendah (~1 dB) dan stabilitas suhu, sedangkan untuk karakterisasi riset di wafer 200 mm digunakan *grating coupler*. Latihan: susun rekomendasi antarmuka untuk spektrometer chip pita 1.500–1.650 nm.</p>
  <h4>Batas Cakupan</h4><p>Antarmuka *photonic wire bonding* disinggung terpisah di Bab 10 [S-1].</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kopling chip sebelum melangkah ke komponen pemisah dan pencampur cahaya (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu jenis kopler untuk semua proyek tanpa menyesuaikan kebutuhan pengujian wafer dan lebar pita.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Komponen Pasif Dasar: Pemisah, Pencampur, dan Transisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas balok bangunan pasif sirkuit fotonik silikon: directional coupler, Y-junction, Multimode Interference (MMI), persilangan pandu, dan taper adiabatik.</p>
  <details>
  <summary><h3>A. Directional coupler (DC) dan teori mode tergandeng</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pertukaran daya periodik antara dua pandu gelombang silikon sejajar yang berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang kopling lintas L_π dan fraksi pemisahan daya berdasarkan celah g dan panjang L.</p>
  <h4>Poin bahasan</h4><p>Tumpang tindih ekor evanesen membentuk supermode simetris (n_s) dan antisimetris (n_a); pertukaran daya sinusoidal sin²(κ L); sensitivitas panjang gelombang kuat sebagai kelemahan DC panjang [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>κ = π (n_s - n_a) / λ koefisien kopling (m⁻¹); L_π = λ / [2 (n_s - n_a)] panjang lintas penuh (μm); g jarak celah (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: T_cross = sin²(κ L); T_bar = cos²(κ L). Prosedur: 1. Hitung selisih indeks efektif supermode Δn_sa = n_s - n_a. 2. Evaluasi L_π = λ / (2 Δn_sa). 3. Untuk pembagi 50:50 (3 dB), pilih L = L_π / 2. 4. Hitung variasi rasio belah terhadap perubahan λ sebesar ±20 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua pandu 500×220 nm berjarak g = 200 nm menghasilkan Δn_sa = 0,031 pada λ = 1.550 nm, maka L_π = 1,55 / (2 × 0,031) = 25 μm dan panjang kopler 3-dB adalah L_3dB = 12,5 μm. Latihan: hitung fraksi daya *cross* jika L = 6,25 μm.</p>
  <h4>Batas Cakupan</h4><p>Efek kopling di daerah tekukan masuk/keluar (*S-bend*) perlu ditambahkan melalui simulasi 3D [S-1].</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai pembagi berkas pada MZI dan resonator cincin (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio belah *directional coupler* tetap 50:50 pada rentang lebar pita panjang gelombang lebar.</p>
  </details>
  <details>
  <summary><h3>B. Y-junction dan pembagi daya 1×2 rugi rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip percabangan simetris untuk membagi daya 50:50 secara sangat tahan lebar pita dan toleransi fabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi rugi transisi dan pantulan balik pada sambungan cabang-Y.</p>
  <h4>Poin bahasan</h4><p>Simetri menjamin pembagian 50:50 inheren; rugi utama pada ujung celah tajam akibat batas resolusi etsa; penggunaan *particle swarm optimization* (PSO) untuk menekan *excess loss* di bawah 0,2 dB [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>EL = -10 log₁₀((P_out1 + P_out2) / P_in) rugi berlebih (dB); g_min lebar minimum celah cabang (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: 1. Tetapkan batas celah minimum g_min foundry (mis. 150–200 nm). 2. Rancang profil pelebaran bertahap untuk menjaga sifat adiabatik. 3. Hitung *excess loss* dan *return loss*. 4. Verifikasi stabilitas rasio 50:50 di pita 1.500–1.600 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Y-junction klasik kerap mengalami rugi 0,5–1,0 dB di celah tumpul, sedangkan desain teroptimasi kontur halus mampu mencapai EL kurang dari 0,15 dB di seluruh pita C+L. Latihan: hitung daya tiap port keluaran jika masukan 10 mW dibagi oleh Y-junction dengan EL = 0,2 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas detail algoritma optimasi *adjoint* [S-1].</p>
  <h4>Keterkaitan</h4><p>Alternatif *directional coupler* untuk MZI lebar pita (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menggambar sudut cabang terlalu tajam sehingga cahaya memantul dan terhambur menjadi mode radiasi.</p>
  </details>
  <details>
  <summary><h3>C. Multimode Interference (MMI) coupler 1×2 dan 2×2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek pencitraan diri (*self-imaging*) mode-mode tingkat tinggi untuk menghasilkan pembagi daya tahan toleransi dan pita lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang beat L_π dan panjang rongga multimode L_MMI untuk pencitraan ganda 1×2 atau 2×2.</p>
  <h4>Poin bahasan</h4><p>Interferensi superposisi mode pada pandu lebar W_MMI; keunggulan toleransi lebar dan pita sangat luas (~60–100 nm); perbedaan *symmetric interference* (1×2) dan *paired/general interference* (2×2) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>W_e lebar efektif termasuk penetrasi evanesen; L_π = 4 n_eff W_e² / (3 λ₀); L_1×2 = 3 L_π / 8; L_2×2 = L_π / 2 (atau 3 L_π / 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_π ≈ 4 n_eff W_e² / (3 λ₀). Prosedur: 1. Hitung lebar efektif W_e dari lebar fisik W_MMI. 2. Evaluasi panjang beat L_π. 3. Tentukan panjang rongga sesuai jumlah port (N=2) dan skema interferensi. 4. Cek ketidakseimbangan daya (*imbalance*) dan *excess loss*.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk MMI silikon dengan W_e = 6,0 μm, n_eff = 2,85, dan λ₀ = 1.550 nm, diperoleh L_π ≈ (4 × 2,85 × 36) / (3 × 1,55) ≈ 88,3 μm, sehingga pembagi simetris 1×2 memerlukan panjang L ≈ 33,1 μm. Latihan: hitung panjang MMI 2×2 untuk *general interference* (3 L_π / 2) dengan parameter sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan deret eksak koefisien ekspansi Fourier semua mode orde tinggi [S-5].</p>
  <h4>Keterkaitan</h4><p>Banyak dipakai dalam penerima koheren 90° hybrid dan switch optik (Bab 8 dan 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran lebar efektif W_e (efek Goos–Hänchen) sehingga panjang MMI terhitung meleset.</p>
  </details>
  <details>
  <summary><h3>D. Persilangan pandu gelombang (waveguide crossing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara melewatkan dua berkas cahaya saling tegak lurus di satu bidang datar tanpa *crosstalk* tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran rugi dan isolasi *crosstalk* pada jaringan perutean yang memuat banyak persilangan.</p>
  <h4>Poin bahasan</h4><p>Persilangan langsung 90° memicu rugi ~1–1,5 dB akibat difraksi; perluasan berbasis MMI pendek atau blok *subwavelength* menekan rugi hingga 0,02–0,1 dB dan *crosstalk* di bawah −35 dB [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>IL_x rugi per persilangan (dB); XT isolasi *crosstalk* (dB); N jumlah persilangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: rugi total = N · IL_x. Prosedur: 1. Hitung jumlah persilangan maksimum di topologi matriks sakelar (mis. Benes 8×8). 2. Kalikan N dengan IL_x desain. 3. Uji apakah *crosstalk* terakumulasi memenuhi batas SNR penerima. 4. Gunakan *taper* MMI simetris untuk memfokuskan medan tepat di titik potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur sakelar optik yang melewati 10 persilangan, desain *crossing* langsung 1,2 dB menghabiskan 12 dB (94% cahaya hilang!), sedangkan desain teroptimasi 0,05 dB hanya membuang 0,5 dB. Latihan: berapa batas IL_x maksimum agar 20 persilangan totalnya tidak melebihi 2 dB?</p>
  <h4>Batas Cakupan</h4><p>Persilangan tiga dimensi *interlayer* Si/Si₃N₄ dibahas pada Bab 9 [S-1].</p>
  <h4>Keterkaitan</h4><p>Krusial untuk arsitektur *switch fabric* dan komputasi fotonik matriks (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan persilangan pandu silikon seperti jalur kabel logam tanpa lapisan isolasi tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Taper adiabatik dan pengubah mode</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan syarat kelandaian transisi lebar pandu agar daya mode dasar berpindah tanpa eksitasi mode orde tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang minimum *taper* adiabatik dari kriteria sudut divergensi lokal.</p>
  <h4>Poin bahasan</h4><p>Konversi dari pandu sempit (500 nm) ke lebar (2 μm) untuk menekan rugi hamburan atau masuk ke MMI; konsep sudut transisi lokal kurang dari sudut difraksi mode [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>w_1, w_2 lebar awal dan akhir (μm); L_taper panjang transisi (μm); θ_taper = (w_2 - w_1) / (2 L_taper).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: 1. Tentukan lebar awal w_1 dan akhir w_2. 2. Gunakan syarat kasar L_taper ≥ n_eff (w_2² - w_1²) / λ₀ untuk transisi linier halus. 3. Uji transmisi mode TE₀ dengan simulasi *Eigenmode Expansion* (EME). 4. Evaluasi variasi parabolik untuk memperpendek ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melebarkan pandu dari w_1 = 0,5 μm ke w_2 = 2,0 μm pada λ₀ = 1,55 μm dan n_eff ≈ 2,7, panjang *taper* adiabatik sekitar L_taper ≥ 2,7 × (4 - 0,25) / 1,55 ≈ 6,5 μm; desain konservatif memakai 15–20 μm. Latihan: hitung panjang *taper* linier untuk transisi w_1 = 0,5 μm ke w_2 = 4,0 μm.</p>
  <h4>Batas Cakupan</h4><p>Penurunan syarat adiabatik Landau–Zener di luar cakupan pengantar ini [S-5].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pandu *strip* (Bab 2) ke MMI dan modulator.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perubahan lebar bertahap mendadak (step) yang memicu pantulan Fresnel dan mode radiasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Interferometer Mach–Zehnder (MZI) dan Resonator Cincin (MRR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua struktur interferometrik paling fundamental yang mengubah pergeseran fasa menjadi modulasi intensitas dan penyaringan panjang gelombang.</p>
  <details>
  <summary><h3>A. Fungsi transfer dan Free Spectral Range (FSR) MZI</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan respon spektral transmisi interferometer Mach–Zehnder tak seimbang (*unbalanced MZI*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang puncak, *Free Spectral Range* (FSR), dan rasio ekstingsi (ER) MZI.</p>
  <h4>Poin bahasan</h4><p>Perbedaan panjang lengan ΔL menciptakan beda fasa Δφ = 2π n_eff ΔL / λ; respons kosinus terkuadrat; keunggulan kestabilan terhadap variasi suhu dibanding cincin jika ΔL = 0 (*balanced*) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔL beda panjang lengan (μm); FSR = λ² / (n_g ΔL) (nm); ER = 10 log₁₀(T_max / T_min) dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: T(λ) = cos²(π n_eff ΔL / λ) = [1 + cos(Δφ)] / 2; FSR ≈ λ² / (n_g ΔL). Prosedur: 1. Tentukan target FSR (mis. 10 nm untuk filter WDM). 2. Gunakan n_g ≈ 4,2 pada 1.550 nm. 3. Hitung ΔL = λ² / (n_g FSR). 4. Evaluasi efek ketidakseimbangan rugi kedua lengan terhadap ER.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan FSR = 10 nm pada λ = 1.550 nm dengan n_g = 4,2, dibutuhkan beda panjang lengan ΔL = (1,55)² / (4,2 × 0,01) ≈ 57,2 μm. Latihan: hitung penurunan FSR jika ΔL digandakan menjadi 114,4 μm.</p>
  <h4>Batas Cakupan</h4><p>Analisis MZI bertingkat untuk filter kotak-datar (*flat-top*) dibahas di Bab 11 [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi arsitektur inti modulator MZM berkecepatan tinggi pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks efektif n_eff (2,44) alih-alih indeks grup n_g (4,2) saat menghitung jarak FSR.</p>
  </details>
  <details>
  <summary><h3>B. Resonator cincin mikro (MRR): kondisi resonansi dan FSR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengurungan cahaya melingkar berulang yang menghasilkan puncak atau lembah spektral sangat tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keliling cincin L, nomor mode m, dan FSR suatu *microring resonator* silikon.</p>
  <h4>Poin bahasan</h4><p>Syarat interferensi konstruktif L n_eff = m λ; ukuran kompak ekstrem (jari-jari R = 5–20 μm!); konfigurasi *all-pass* (1 bus) vs *add-drop* (2 bus) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>L = 2π R keliling cincin (μm); m bilangan bulat orde resonansi; FSR = λ² / (n_g L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: λ_m = n_eff L / m; FSR ≈ λ² / (n_g L). Prosedur: 1. Tentukan jari-jari R untuk menekan rugi tekuk (R ≥ 5 μm pada strip). 2. Hitung L = 2π R. 3. Hitung FSR dengan n_g ≈ 4,2. 4. Hitung nomor mode resonansi m di sekitar 1.550 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Cincin silikon berjari-jari R = 10 μm (L = 62,83 μm) dengan n_g = 4,2 memiliki FSR ≈ (1,55)² / (4,2 × 62,83) ≈ 9,1 nm—sangat ringkas untuk kanal DWDM dan modulator berukuran mikro. Latihan: hitung jari-jari R yang menghasilkan FSR = 20 nm.</p>
  <h4>Batas Cakupan</h4><p>Efek pemisahan mode (*backscattering mode splitting*) pada Q sangat tinggi dibahas sekilas di Subbab 5.D [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat pandu tekuk (Bab 2) dan *directional coupler* (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari cincin terlalu kecil (R = 1,5 μm) sehingga rugi radiasi menghancurkan faktor kualitas resonansi.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi kopling kritis, over-coupled, dan under-coupled</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi transmisi resonator cincin *all-pass* dan syarat kepadaman penuh pada panjang gelombang resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien transmisi mandiri t dan faktor atenuasi putaran a untuk mencapai *critical coupling*.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antara daya keluar kopler dan rugi dalam cincin (t = a); perbedaan fasa respon pada *over-coupled* (t kurang dari a) vs *under-coupled* (t lebih dari a) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>t koefisien amplitudo *through* kopler (t² + κ² = 1); a = exp(-α L / 2) atenuasi medan satu putaran; T_res = [(t - a) / (1 - t a)]².</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: T(φ) = [a² - 2 t a cos φ + t²] / [1 - 2 t a cos φ + t² a²]. Prosedur: 1. Hitung rugi daya satu putaran exp(-α L) dan akar kuadratnya a. 2. Pada kondisi *critical coupling*, atur t = a sehingga T_res = 0. 3. Hitung lebar pita FWHM. 4. Verifikasi sensitivitas terhadap variasi celah kopler.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rugi satu putaran sebesar 0,2 dB (a² = 0,955, a = 0,977), kondisi kopling kritis tercapai saat t = 0,977 (κ² = 1 - t² ≈ 0,045 atau 4,5% kopling daya), menghasilkan rasio ekstingsi teoretis tak terhingga. Latihan: hitung transmisi resonansi T_res jika κ² dinaikkan menjadi 10% (over-coupled).</p>
  <h4>Batas Cakupan</h4><p>Analisis dua bus *add-drop* menambahkan satu kopler simetris t_2 [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan filter dan modulator MRR efisiensi daya tinggi (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar kopling daya κ selalu memperdalam lembah resonansi, padahal melewati *critical coupling* justru menurunkan ER.</p>
  </details>
  <details>
  <summary><h3>D. Faktor kualitas (Q), finesse, dan waktu hidup foton</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi ketajaman resonansi spektral dan lama foton terperangkap di dalam rongga cincin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q total, Q intrinsik, finesse F, dan waktu hidup foton τ_p dari pengukuran FWHM.</p>
  <h4>Poin bahasan</h4><p>Hubungan 1/Q_tot = 1/Q_int + 1/Q_c; Q tinggi memperbesar penguatan medan dan sensitivitas modulasi namun membatasi kecepatan pita modulasi (τ_p!) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Q = λ_res / Δλ_FWHM; F = FSR / Δλ_FWHM; τ_p = Q λ_res / (2π c); f_opt = 1 / (2π τ_p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Q = λ_res / Δλ_FWHM; f_opt ≈ c / (2π Q λ_res). Prosedur: 1. Ukur lebar setengah puncak Δλ_FWHM dari kurva transmisi. 2. Hitung Q = λ_res / Δλ_FWHM. 3. Hitung finesse F = FSR / Δλ_FWHM. 4. Hitung batas frekuensi potong optik f_opt modulator cincin.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cincin resonansi pada 1.550 nm dengan Δλ_FWHM = 0,05 nm memiliki Q = 31.000, waktu hidup foton τ_p ≈ 25,5 ps, dan batas pita modulasi optik f_opt ≈ 6,2 GHz. Latihan: hitung nilai Q maksimum yang masih mengizinkan operasi modulasi 50 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan Q ultra-tinggi (lebih dari 10⁶) berbasis Si₃N₄ secara rinci hingga Bab 9 [S-5].</p>
  <h4>Keterkaitan</h4><p>Menjelaskan trade-off kecepatan vs tegangan pada modulator MRR (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan faktor Q setinggi mungkin pada modulator cincin tanpa menyadari sinyal 50 GHz akan terpotong oleh waktu hidup foton.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan termo-optik dan stabilisasi fasa MZI/MRR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggunaan pemanas logam mikro TiN/W di atas pandu silikon untuk mengoreksi variasi fabrikasi dan pergeseran suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya listrik P_π yang diperlukan pemanas untuk menggeser fasa sebesar π radian.</p>
  <h4>Poin bahasan</h4><p>Arsitektur pemanas resistif terintegrasi (jarak ~1–2 μm dari inti agar tak menyerap optik); parit insulasi udara (*thermal undercut*) memangkas P_π dari ~20 mW menjadi kurang dari 2 mW; trade-off kecepatan termal (μs) vs efisiensi daya [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_π daya pergeseran fasa π (mW); τ_th konstanta waktu termal (μs); R_th resistansi termal (K/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi pemanas: 1. Tentukan ΔT yang dibutuhkan untuk menggeser fasa π sepanjang L (biasanya ~20–40 K pada L = 100 μm). 2. Ukur daya pemanas P_π. 3. Evaluasi respons waktu τ_th (≈ 10–100 μs). 4. Pastikan tidak ada *thermal crosstalk* ke cincin tetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada *phase shifter* termo-optik standar SOI sepanjang 150 μm, dibutuhkan daya P_π ≈ 20 mW dengan waktu respons ~15 μs; dengan membuat parit etsa bawah (*air undercut*), P_π turun ke ~1,5 mW namun waktu respons melambat ke ~150 μs. Latihan: hitung energi per pergantian untuk pemanas 20 mW selama 20 μs.</p>
  <h4>Batas Cakupan</h4><p>Desain umpan balik pengunci panjang gelombang elektronik (*wavelength locker*) tidak diuraikan [S-1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen aktif lambat sebelum memasuki modulator berkecepatan puluhan GHz pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan garis pemanas logam terlalu dekat ke inti silikon sehingga memicu rugi serapan plasmonik besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Modulator Optik Silikon dan Efek Plasma-Dispersion</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji inti aktif silikon fotonik: mengubah data listrik puluhan hingga ratusan Gbps menjadi pulsa cahaya memanfaatkan efek pembawa bebas Soref–Bennett.</p>
  <details>
  <summary><h3>A. Persamaan empiris Soref–Bennett untuk efek pembawa bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan indeks bias Δn dan koefisien serapan Δα akibat perubahan rapat elektron dan lubang di silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Soref–Bennett pada λ = 1.550 nm dan λ = 1.310 nm untuk memprediksi efisiensi pergeseran fasa.</p>
  <h4>Poin bahasan</h4><p>Analisis Kramers–Kronig klasik Soref &amp; Bennett (1987); ketergantungan linier untuk elektron (ΔN_e) dan pangkat 0,8 untuk lubang (ΔN_h); konsekuensi serapan pembawa bebas yang menimbulkan modulasi amplitudo parasitik (*chirp*) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔN_e, ΔN_h perubahan rapat elektron dan lubang (cm⁻³); Δn perubahan indeks bias; Δα perubahan serapan (cm⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pada λ = 1.550 nm: Δn = -8,8 × 10⁻²² ΔN_e - 8,5 × 10⁻¹⁸ (ΔN_h)^0,8; Δα = 8,5 × 10⁻¹⁸ ΔN_e + 6,0 × 10⁻¹⁸ ΔN_h (cm⁻¹). Prosedur: 1. Masukkan ΔN_e dan ΔN_h dalam cm⁻³. 2. Hitung kontribusi Δn (tanda negatif!). 3. Hitung Δα dan konversi ke dB/cm (kali 4,343). 4. Hitung produk V_π L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1.550 nm, injeksi seimbang ΔN_e = ΔN_h = 10¹⁸ cm⁻³ menghasilkan Δn ≈ -0,00088 - 0,00214 = -0,00302 dan tambahan rugi Δα ≈ 14,5 cm⁻¹ (≈ 63 dB/cm!). Latihan: hitung ulang Δn jika hanya elektron yang berubah sebesar 5 × 10¹⁷ cm⁻³.</p>
  <h4>Batas Cakupan</h4><p>Koreksi efek regangan atau pita valensi tinggi pada doping ekstrem melampaui model klasik [S-2].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: ketiadaan Pockels (Subbab 1.D). Berlanjut ke arsitektur dioda PN dan PIN (Subbab 6.B–6.C).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa setiap perubahan Δn berbasis pembawa bebas di silikon selalu disertai tambahan rugi optik Δα.</p>
  </details>
  <details>
  <summary><h3>B. Modulator deplesi pembawa (PN junction) kecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan operasi bias mundur (*reverse bias*) yang tidak dibatasi waktu hidup rekombinasi pembawa sehingga mampu menembus 50–100 Gbps.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar daerah deplesi W_dep dan kapasitansi per satuan panjang untuk mengestimasi lebar pita RC.</p>
  <h4>Poin bahasan</h4><p>Tumpukan lateral PN atau L-shaped pada pandu *rib*; bias mundur menyapu pembawa keluar dengan kecepatan hanyut tinggi; efisiensi khas V_π L ≈ 1,5–2,5 V·cm; keunggulan konsumsi daya rendah dan pita lebar 30–60 GHz [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>W_dep lebar daerah deplesi (nm); V_bi potensial bawaan (~0,8 V); V_R tegangan bias mundur (V); C_j kapasitansi sambungan (pF/m); V_π L figur mutu (V·cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: W_dep = √[(2 ε_Si / q) ((N_A + N_D)/(N_A N_D)) (V_bi + V_R)]. Prosedur: 1. Tentukan profil doping N_A dan N_D (~5 × 10¹⁷ cm⁻³). 2. Hitung perubahan W_dep saat V_R dinaikkan dari 0 V ke 3 V. 3. Hitung integral tumpang tindih dengan mode optik. 4. Tentukan nilai V_π L dan frekuensi potong RC = 1 / (2π R C_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk doping simetris N_A = N_D = 5 × 10¹⁷ cm⁻³ dan V_bi = 0,8 V, saat bias mundur berubah dari 0 V ke 4 V, lebar deplesi melebar dari ~64 nm menjadi ~158 nm, memungkinkan modulasi fasa cepat dengan efisiensi V_π L ≈ 2,0 V·cm. Latihan: hitung panjang modulator MZI yang dibutuhkan agar V_π = 5 V.</p>
  <h4>Batas Cakupan</h4><p>Detail simulasi perangkat TCAD (*drift-diffusion*) di luar lingkup pengantar ini [S-3].</p>
  <h4>Keterkaitan</h4><p>Digunakan luas pada transceiver DR4/FR4 400G dan 800G (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan doping terlalu tinggi untuk mengecilkan V_π L tanpa memperhatikan rugi optik dan kenaikan kapasitansi RC.</p>
  </details>
  <details>
  <summary><h3>C. Modulator injeksi pembawa (PIN) versus kapasitor MOS (SISCAP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua alternatif terhadap dioda PN: bias maju PIN ber-efisiensi sangat tinggi tetapi lambat, dan SISCAP ber-efisiensi tinggi dan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan trade-off kecepatan, rugi insersi, dan tegangan kemudi di antara ketiga arsitektur modulator silikon.</p>
  <h4>Poin bahasan</h4><p>PIN (bias maju): V_π L sangat kecil (~0,03 V·cm), namun terbatas waktu hidup rekombinasi τ_c (~ns → kurang dari 1 GHz tanpa *pre-emphasis*); SISCAP (Si–oksida tipis–poli-Si): V_π L ≈ 0,2–0,5 V·cm dan cocok untuk *lumped* pendek [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_c waktu hidup pembawa minoritas (ns); f_3dB = 1 / (2π τ_c); t_ox tebal oksida gerbang (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan: 1. Bandingkan nilai V_π L (PIN paling kecil, PN paling besar). 2. Bandingkan lebar pita intrinsik (PN/SISCAP puluhan GHz vs PIN ratusan MHz). 3. Bandingkan arus statis (PN nyaris nol vs PIN mA). 4. Pilih berdasarkan aplikasi (sakelar ms vs transceiver 100G+).</p>
  <h4>Contoh &amp; latihan</h4><p>Modulator PIN cocok sebagai sakelar optik matriks ber-daya statis rendah atau *variable optical attenuator* (VOA), sementara dioda PN dan SISCAP mendominasi komunikasi data berkecepatan 50–100+ Gbaud. Latihan: hitung frekuensi potong dasar dioda PIN jika τ_c = 1 ns.</p>
  <h4>Batas Cakupan</h4><p>Modulator elektro-serapan Franz–Keldysh SiGe dibahas pada Subbab 6.E [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyediakan konteks pembanding bagi sakelar optik (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memilih modulator bias maju PIN untuk tautan NRZ/PAM4 100 Gbps tanpa rangkaian *pre-emphasis*.</p>
  </details>
  <details>
  <summary><h3>D. Elektroda gelombang berjalan (traveling-wave) dan pencocokan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa modulator MZI sepanjang milimeter membutuhkan elektroda transmisi RF agar sinyal listrik berjalan serempak dengan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang batas elektroda *lumped* versus *traveling-wave* dan pengaruh ketidaksesuaian indeks RF vs optik.</p>
  <h4>Poin bahasan</h4><p>Pada panjang 2–4 mm, waktu rambat listrik setara periode sinyal 50 GHz; elektroda koplanar (GSG) berimpedansi 50 Ω; syarat pencocokan n_RF ≈ n_g,opt (~4,2) serta rugi konduktor kulit RF [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>n_RF indeks efektif gelombang mikro; n_g indeks grup optik; Z_0 = 50 Ω; f_bw batas *walk-off*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: f_walkoff ≈ c / (2 L |n_RF - n_g|). Prosedur: 1. Tentukan panjang lengan aktif L (mm). 2. Ukur n_RF elektroda GSG pada pita 20–50 GHz. 3. Hitung selisih |n_RF - n_g|. 4. Pastikan f_walkoff melampaui lebar pita target sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk panjang elektroda L = 3 mm dengan n_g = 4,2 dan n_RF = 3,8 (selisih 0,4), batas *walk-off* mencapai f_walkoff ≈ 3 × 10⁸ / (2 × 0,003 × 0,4) = 125 GHz; sehingga pembatas utama di lapangan umumnya adalah atenuasi konduktor RF. Latihan: hitung f_walkoff jika n_RF turun menjadi 2,2.</p>
  <h4>Batas Cakupan</h4><p>Analisis desain *loaded traveling-wave* T-rail rinci berada di ranah rekayasa gelombang mikro [S-3].</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep MZI (Subbab 5.A) untuk modulator 100 Gbaud.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan terminasi 50 Ω di ujung elektroda sehingga pantulan RF merusak diagram mata (*eye diagram*).</p>
  </details>
  <details>
  <summary><h3>E. Modulator elektro-serapan SiGe dan platform hibrida LiNbO₃</h3></summary>
  <p><strong>Catatan:</strong> Mengulas dua jalan keluar mutakhir ketika efisiensi V_π L atau lebar pita modulator silikon murni mencapai batas fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan modulator Franz–Keldysh SiGe dan *thin-film lithium niobate* (TFLN) hibrida terhadap modulator PN silikon.</p>
  <h4>Poin bahasan</h4><p>SiGe EAM: ultra-kompak (~40–80 μm), energi rendah (~10–30 fJ/bit), lebar pita  lebih dari 50 GHz namun pita optik sempit; TFLN hibrida: memanfaatkan efek Pockels kuat (r₃₃ ≈ 30 pm/V) untuk menembus  lebih dari 100 GHz dengan V_π rendah [S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>E_bit ≈ C V_pp² / 4 energi modulasi per bit (fJ/bit); ER rasio ekstingsi (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi teknologi: 1. Hitung energi per bit E_bit untuk ayunan tegangan V_pp. 2. Bandingkan panjang fisik dan kemudahan integrasi CMOS. 3. Periksa jendela panjang gelombang (EAM peka suhu). 4. Tentukan posisi pada peta jalan transceiver 1,6 Tbps.</p>
  <h4>Contoh &amp; latihan</h4><p>Modulator elektro-serapan SiGe berkapasitansi ~20 fF dengan V_pp = 1,5 V mengkonsumsi energi dinamis hanya sekitar 11 fJ/bit—jauh lebih hemat dibanding modulator MZI silikon standar (~pJ/bit). Latihan: bandingkan keunggulan TFLN atas silikon murni untuk modulasi linear koheren.</p>
  <h4>Batas Cakupan</h4><p>Integrasi laser III-V aktif dibahas terpisah pada Bab 8 [S-4].</p>
  <h4>Keterkaitan</h4><p>Menutup bab modulator sebelum masuk ke fotodetektor Ge-on-Si pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap modulator silikon murni pasti selalu lebih hemat energi daripada solusi hibrida atau EAM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fotodetektor Germanium-on-Silicon (Ge-on-Si)</h2></summary>
<p><strong>Catatan:</strong> Silikon tidak menyerap cahaya 1.550 nm secara efektif. Bab ini menguraikan pertumbuhan epitaksi germanium terintegrasi langsung pada pandu silikon untuk mengubah foton kembali menjadi arus listrik.</p>
  <details>
  <summary><h3>A. Penyerapan optik germanium dan responsivitas di pita O dan C</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan celah pita langsung germanium pada 0,80 eV untuk mendeteksi sinyal telekomunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung responsivitas ideal R dan efisiensi kuantum eksternal η_EQE fotodetektor Ge.</p>
  <h4>Poin bahasan</h4><p>Celah pita langsung Ge ≈ 0,80 eV (λ ≈ 1.550 nm) dan tidak langsung 0,66 eV; efek regangan tarik (*tensile strain*) akibat beda koefisien ekspansi termal Ge/Si memperluas serapan hingga 1.600 nm; responsivitas khas 0,8–1,1 A/W [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>R = η_EQE · (q λ / h c) ≈ η_EQE · λ(μm) / 1,24 (A/W); q = 1,602 × 10⁻¹⁹ C; I_p = R · P_opt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R = η_EQE · (λ / 1,24 μm). Prosedur: 1. Tentukan panjang gelombang operasi (1,31 atau 1,55 μm). 2. Evaluasi responsivitas ideal pada η_EQE = 100%. 3. Kalikan dengan fraksi cahaya yang benar-benar terserap dan terkumpul. 4. Hitung arus foto I_p untuk daya masukan P_opt.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1.550 nm, responsivitas teoretis maksimum (η_EQE = 100%) adalah R_max = 1,55 / 1,24 = 1,25 A/W; fotodetektor Ge-on-Si komersial umumnya mencapai R ≈ 0,95 A/W (η_EQE ≈ 76%). Latihan: hitung arus foto yang keluar bila daya optik masukan adalah −10 dBm (0,1 mW).</p>
  <h4>Batas Cakupan</h4><p>Detail fisika ketidaksesuaian kisi 4,2% dan dislokasi *threading* dibahas sebatas dampaknya pada arus gelap [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat pita energi (Subbab 1.A). Berlanjut ke desain pandu terintegrasi (Subbab 7.B).</p>
  <h4>Kesalahan umum</h4><p>Mengira germanium memiliki penyerapan sangat tajam sama kuatnya di 1.620 nm tanpa rekayasa regangan tarik.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi waveguide-coupled photodiode (Ge PIN)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan menyalurkan cahaya sejajar sumbu sambungan PIN dibandingkan iluminasi tegak lurus atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur penyerapan optik (panjang L) dari jalur pengumpulan pembawa (lebar w_i) yang terpisah.</p>
  <h4>Poin bahasan</h4><p>Pada fotodioda biasa terjadi konflik tebal penyerapan vs waktu transit; geometri *waveguide-coupled* memisahkan keduanya sehingga Ge cukup tipis (~300–500 nm) untuk lebar pita  lebih dari 50 GHz sekaligus panjang (~10–20 μm) untuk serapan  lebih dari 95% [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>L panjang detektor (μm); w_i lebar daerah intrinsik (μm); α_Ge koefisien serapan Ge (~4.000–5.000 cm⁻¹ di 1.550 nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: η_abs = 1 - exp(-Γ α_Ge L). Prosedur: 1. Tentukan faktor kurungan optik Γ di dalam lapisan Ge. 2. Hitung panjang minimum L agar serapan mencapai 95%. 3. Tentukan w_i untuk menyeimbangkan waktu transit dan kapasitansi RC. 4. Evaluasi respons frekuensi total.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Γ = 0,5 dan α_Ge = 4.000 cm⁻¹ (0,4 μm⁻¹), untuk menyerap 95% cahaya (exp(-0,2 L) = 0,05) hanya dibutuhkan panjang detektor L = ln(20) / 0,2 ≈ 15 μm! Latihan: hitung panjang minimum pada λ = 1.310 nm di mana α_Ge sekitar 10.000 cm⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Struktur elektroda RF khusus (*inductive peaking*) berada pada ranah rangkaian TIA [S-4].</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen penerima koheren (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang detektor Ge secara berlebihan menjadi 100 μm sehingga kapasitansi meningkat dan memangkas kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Batas kecepatan: waktu transit pembawa versus batas RC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan frekuensi potong 3-dB fotodetektor dari gabungan waktu transit elektron/lubang dan konstanta waktu RC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung f_3dB gabungan untuk desain fotodioda Ge PIN berlebar celah intrinsik w_i.</p>
  <h4>Poin bahasan</h4><p>Kecepatan jenuh pembawa di Ge v_sat ≈ 6 × 10⁴ m/s; trade-off fundamental antara kapasitansi (∝ 1/w_i) dan waktu transit (∝ w_i); target lebar pita 50–100 GHz untuk tautan 100–200G per jalur [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>f_tr ≈ 0,45 v_sat / w_i (Hz); f_RC = 1 / [2π (R_L + R_s) C_j]; 1/f_3dB² ≈ 1/f_tr² + 1/f_RC².</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: 1/f_3dB² ≈ 1/f_tr² + 1/f_RC². Prosedur: 1. Hitung f_tr dari w_i dan v_sat. 2. Hitung kapasitansi sambungan C_j = ε_Ge A / w_i ditambah kapasitansi parasitik pad. 3. Hitung f_RC untuk beban R_L = 50 Ω. 4. Gabungkan kuadratur terbalik untuk mendapatkan f_3dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk w_i = 0,5 μm (5 × 10⁻⁷ m) dan v_sat = 6 × 10⁴ m/s, diperoleh f_tr ≈ 54 GHz. Jika C_j total = 30 fF dan R_L + R_s = 60 Ω, maka f_RC ≈ 88 GHz sehingga f_3dB gabungan ≈ 46 GHz. Latihan: hitung ulang f_3dB jika kapasitansi parasitik naik menjadi 80 fF.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode *inductive peaking* pasca-deteksi [S-4].</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi kecepatan penerima *data center* pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi parasitik jalur logam dan pad kontak saat memprediksi f_3dB chip nyata.</p>
  </details>
  <details>
  <summary><h3>D. Arus gelap (dark current) dan derau termal/shot</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber arus bocor tanpa cahaya akibat cacat kisi di antarmuka Ge/Si dan pengaruhnya terhadap sensitivitas penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus derau *shot* dan membandingkannya dengan derau termal resistor beban.</p>
  <h4>Poin bahasan</h4><p>Arus gelap Ge-on-Si (umumnya 10 nA – 1 μA pada −1 V) jauh lebih tinggi dibanding InGaAs karena dislokasi antarmuka 4,2%; dominasi derau termal vs *shot* [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_dark arus gelap (A); σ_shot² = 2 q (I_p + I_dark) Δf; σ_th² = (4 k_B T / R_L) Δf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: SNR = I_p² / (σ_shot² + σ_th²). Prosedur: 1. Tentukan lebar pita penerima Δf. 2. Hitung varians derau *shot* dari I_p + I_dark. 3. Hitung varians derau termal pada T = 300 K. 4. Evaluasi rasio SNR dan sensitivitas daya minimum (BER = 10⁻¹²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_L = 50 Ω, T = 300 K, dan Δf = 30 GHz, derau termal mencapai σ_th ≈ 3,15 μA, sedangkan arus gelap 1 μA hanya menghasilkan derau *shot* σ_shot ≈ 0,10 μA—menunjukkan bahwa pada penerima standar, arus gelap μA masih jauh di bawah derau termal beban. Latihan: hitung pada arus gelap berapa σ_shot mulai menyamai σ_th.</p>
  <h4>Batas Cakupan</h4><p>Detail desain *Transimpedance Amplifier* (TIA) CMOS derau rendah berada di luar cakupan [S-1].</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke fotodetektor longsoran (APD) pada Subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan arus gelap 1 μA otomatis membuat fotodetektor Ge tidak layak untuk tautan kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Fotodetektor longsoran Ge/Si (APD) untuk sensitivitas tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemanfaatan lapisan pengali (*multiplication*) silikon yang memiliki rasio ionisasi impak jauh lebih bersih daripada germanium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor penguatan longsoran M dan produk *gain-bandwidth* (GBP) APD Ge/Si.</p>
  <h4>Poin bahasan</h4><p>Pemisahan daerah serapan (Ge) dan daerah penggandaan (Si, SACM); rasio ionisasi k_eff sangat rendah pada Si (≈ 0,02–0,1) menghasilkan faktor derau berlebih F(M) yang kecil; meningkatkan sensitivitas 6–10 dB [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>M faktor penguatan arus; k_eff = β_h / α_e rasio koefisien ionisasi; F(M) = k_eff M + (1 - k_eff)(2 - 1/M).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: F(M) = k_eff M + (1 - k_eff)(2 - 1/M). Prosedur: 1. Tentukan M target (biasanya 10–20). 2. Masukkan k_eff silikon (~0,05) vs germanium (~0,9). 3. Bandingkan faktor derau berlebih F(M). 4. Hitung produk gain-bandwidth GBP = M × f_3dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penguatan M = 10, lapisan pengganda silikon (k_eff = 0,05) hanya menghasilkan F(10) ≈ 2,31, jauh lebih rendah dibanding lapisan germanium (k_eff = 0,9 → F ≈ 9,2). Latihan: hitung sensitivitas tambahan (dalam dB) dari M = 10 dengan F = 2,31.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kendali tegangan bias tinggi terhadap suhu tidak dibahas rinci [S-4].</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan penerima Ge-on-Si sebelum beralih ke integrasi sumber cahaya (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Memakai APD dengan bias terlalu dekat tegangan tembus (*breakdown*) hingga derau berlebih menutupi keuntungan penguatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Integrasi Sumber Cahaya Laser III-V pada Silikon</h2></summary>
<p><strong>Catatan:</strong> Tantangan terbesar silikon fotonik adalah ketiadaan laser efisien di silikon murni. Bab ini menguraikan strategi hibrida, heterogen, dan transfer mikro untuk menyatukan laser InP/GaAs pada wafer SOI.</p>
  <details>
  <summary><h3>A. Mengapa silikon murni tidak efisien memancarkan cahaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konflik momentum pada celah pita tidak langsung silikon dan kerugian Auger serta serapan pembawa bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi kuantum internal emisi spontan silikon terhadap semikonduktor III-V (InP/GaAs).</p>
  <h4>Poin bahasan</h4><p>Peralihan elektron pita konduksi ke pita valensi pada Si wajib dibantu fonon (proses orde kedua lambat, τ_rad ~ ms); rekombinasi tak-radiatif cacat/Auger jauh lebih cepat (τ_nr ~ ns) sehingga efisiensi emisi hanya ~10⁻⁶ [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>η_IQE = τ_nr / (τ_rad + τ_nr); τ_rad waktu hidup radiatif; τ_nr waktu hidup tak-radiatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: η_IQE = τ_nr / (τ_rad + τ_nr). Prosedur: 1. Bandingkan orde besar τ_rad pada Si (~10⁻³ s) vs InP (~10⁻⁹ s). 2. Masukkan nilai khas τ_nr (~10⁻⁶ s pada Si murni, ~10⁻⁸ s pada InP). 3. Hitung η_IQE keduanya. 4. Tarik kesimpulan kelayakan laser kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan τ_rad = 1 ms dan τ_nr = 1 μs, silikon hanya memiliki η_IQE ≈ 10⁻³/1 ≈ 0,1% (pada prakteknya jauh lebih rendah akibat serapan pembawa bebas), sedangkan InP celah pita langsung mencapai η_IQE lebih dari 80%. Latihan: berapa orde besaran perbedaan η_IQE antara keduanya?</p>
  <h4>Batas Cakupan</h4><p>Laser Raman silikon berbasis pompa optik eksternal disinggung pada Bab 11 [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan urgensi integrasi III-V pada Subbab 8.B–8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira laser silikon listrik suhu ruang hanya tinggal menunggu peningkatan kemurnian wafer.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi hibrida (flip-chip / edge-coupled packaging)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode penggabungan mekanis chip laser InP siap pakai yang sudah diuji ke atas die silikon fotonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelebihan *known-good-die* (KGD) dibandingkan biaya penyelarasan mekanis presisi sub-mikrometer.</p>
  <h4>Poin bahasan</h4><p>Penempelan *flip-chip* memakai *solder bump* dan tiang penyetop (*standoffs*); laser diuji penuh sebelum ditempel sehingga *yield* tinggi; namun biaya pengemasan meningkat bila jumlah laser per chip besar [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Δx, Δy toleransi penyelarasan (≤ ±0,5 μm); IL_laser rugi kopling laser ke pandu Si (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: 1. Hitung jumlah saluran laser independen pada chip. 2. Periksa toleransi penyelarasan optik untuk rugi kurang dari 1,5 dB. 3. Pastikan jalur pembuangan panas aktif menuju *heat sink*. 4. Bandingkan total biaya per laser pada volume tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk modul transceiver 400G/800G yang hanya memakai 1 hingga 4 laser CW eksternal (*uncooled*), integrasi *flip-chip* atau sumber laser terpasang (*pluggable ELS*) sangat hemat dan teruji. Latihan: sebutkan satu risiko utama integrasi hibrida pada wafer berskala ribuan laser.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanik mesin *pick-and-place* tidak dibahas [S-4].</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode *wafer bonding* heterogen (Subbab 8.C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penempelan *flip-chip* dapat dilakukan secara otomatis pada toleransi ±10 μm khas elektronik.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi heterogen berbasis wafer bonding (III-V-on-Si)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pengikatan die atau wafer InP mentah ke atas wafer SOI sebelum pola laser diukir serentak oleh litografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme transisi evanesen mode optik dari lapisan aktif III-V menuju pandu silikon di bawahnya.</p>
  <h4>Poin bahasan</h4><p>Teknologi *direct O₂-plasma bonding* atau polimer BCB; tidak memerlukan penyelarasan sub-mikron saat menempel; pola litografi menentukan kopling evanesen melalui *taper* III-V tajam; terbukti sukses di produksi massal transceiver [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_bond tebal lapisan perekat/oksida antarmuka (nm); L_taper panjang zona transfer mode (μm); Γ_III-V faktor kurungan mode di *quantum wells*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain laser heterogen: 1. Rancang ketebalan Si dan lapisan antarmuka (kurang dari 50 nm) agar ekor mode merambat di III-V. 2. Buat *taper* III-V untuk menarik cahaya sepenuhnya kembali ke pandu Si. 3. Tambahkan kisi Bragg (*DFB*) di pandu Si bawah untuk umpan balik satu panjang gelombang. 4. Hitung ambang arus dan daya keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan *wafer bonding* langsung, ratusan chip laser DFB dapat diproduksi serentak pada satu wafer SOI 300 mm dengan rugi transisi ke pandu Si kurang dari 0,5 dB dan lebar garis sempit. Latihan: jelaskan keuntungan menempatkan kisi DFB pada lapisan silikon dibandingkan di dalam InP.</p>
  <h4>Batas Cakupan</h4><p>Kimia pembersihan permukaan *plasma activation* berada di ranah fabrikasi semikonduktor [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi teknologi kunci modul optik terpadu komersial (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh rongga resonator laser heterogen wajib tetap terbuat dari logam cermin terbelah.</p>
  </details>
  <details>
  <summary><h3>D. Micro-transfer printing dan penumbuhan epitaksi langsung</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua teknologi mutakhir penempatan III-V efisien material di atas silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fleksibilitas *micro-transfer printing* (μTP) dari potensi jangka panjang penumbuhan langsung *quantum dot* (QD).</p>
  <h4>Poin bahasan</h4><p>μTP: memindahkan kupon tipis III-V dari wafer donor memakai cap elastomer PDMS sehingga hemat bahan InP mahal; epitaksi langsung *quantum dot* InAs/GaAs di Si: lebih tahan dislokasi antarmuka daripada *quantum well*, menjanjikan integrasi monolitik penuh [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas dislokasi (*threading dislocation density*, TDD cm⁻²); efisiensi pemanfaatan area wafer III-V (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi masa depan: 1. Bandingkan efisiensi pemakaian luas wafer III-V (μTP lebih dari 90% vs *wafer bonding* ~20–40%). 2. Periksa ketahanan umur pakai laser terhadap kenaikan TDD. 3. Evaluasi suhu proses penumbuhan terhadap keamanan lapisan logam CMOS di bawahnya. 4. Rangkum kesiapan TRL.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser *quantum dot* yang ditumbuhkan langsung di atas wafer silikon telah menunjukkan waktu hidup ratusan ribu jam pada suhu operasi 60–80 °C berkat kemampuan titik kuantum mengisolasi pembawa dari dislokasi kisi. Latihan: mengapa *micro-transfer printing* sangat ekonomis bila chip hanya memerlukan dua area laser kecil?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kimia *epitaxial liftoff* HF secara eksperimental [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi prospek integrasi fotonik generasi mendatang (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira penumbuhan *quantum well* biasa di atas Si memiliki umur pakai sama panjang dengan *quantum dot*.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen termal dan isolasi pantulan balik (isolator)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dua masalah kritis operasi laser terpadu di atas chip: panas dari prosesor tetangga dan pantulan optik yang merusak kestabilan laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan suhu sambungan laser akibat daya listrik disipasi serta efek *back-reflection* terhadap RIN.</p>
  <h4>Poin bahasan</h4><p>Lapisan BOX SiO₂ merupakan isolator termal buruk (k ≈ 1,4 W/(m·K), ~100× lebih buruk dari Si!); kebutuhan *thermal vias* logam; ketiadaan isolator Faraday magnetik murni di CMOS menuntut minimisasi pantulan balik kurang dari −40 dB atau integrator *hybrid Ce:YIG* [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>k_SiO2 = 1,4 W/(m·K); k_Si = 148 W/(m·K); R_th resistansi termal (K/W); RIN *Relative Intensity Noise* (dB/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔT = P_diss · R_th. Prosedur: 1. Hitung daya terbuang P_diss = I·V - P_opt. 2. Evaluasi R_th melewati lapisan BOX setebal 2–3 μm. 3. Rancang *thermal shunt* atau letakkan laser di luar paket utama (*ELS*). 4. Verifikasi pantulan balik total kopler/konektor di bawah −35 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk daya disipasi laser P_diss = 100 mW pada luas 500 × 10 μm² melewati BOX 2 μm, kenaikan suhu murni melintasi SiO₂ mencapai ΔT ≈ (0,1 × 2×10⁻⁶) / (1,4 × 5×10⁻⁹) ≈ 28,6 K! Latihan: hitung pengurangan ΔT jika tebal BOX dipangkas menjadi 1 μm atau ditambah *thermal via*.</p>
  <h4>Batas Cakupan</h4><p>Teori efek Faraday non-resiprokal Ce:YIG hanya dibahas ringkas [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan arsitektural utama pada *Co-Packaged Optics* (Bab 10 &amp; 12).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan sumber laser langsung tepat di samping inti prosesor bersuhu 90 °C tanpa memperhitungkan penurunan efisiensi laser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Platform Komplementer: Silicon Nitride (Si₃N₄) dan Heterogenitas</h2></summary>
<p><strong>Catatan:</strong> Silikon murni unggul dalam modulasi aktif dan ukuran kompak, tetapi mengalami rugi rambat ~1–2 dB/cm dan serapan dua foton (TPA). Silicon nitride hadir sebagai pasangan ideal berugi ultra-rendah.</p>
  <details>
  <summary><h3>A. Sifat optik Si₃N₄ dan jendela transparansi lebar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan celah pita, indeks bias, dan efek termo-optik Si₃N₄ terhadap silikon kristalin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa Si₃N₄ transparan dari cahaya tampak (~400 nm) hingga inframerah tengah (~4 μm) tanpa serapan dua foton.</p>
  <h4>Poin bahasan</h4><p>Celah pita lebar E_g ≈ 5,0 eV (TPA nol pada 1.550 nm!); indeks bias sedang n ≈ 2,00 (kontras lebih lembut terhadap SiO₂ → rugi hamburan jauh lebih kecil!); koefisien termo-optik 7× lebih rendah dari Si (dn/dT ≈ 2,45 × 10⁻⁵ K⁻¹) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>n_SiN ≈ 2,00; E_g ≈ 5,0 eV; dn/dT ≈ 2,45 × 10⁻⁵ K⁻¹; α_loss kurang dari 0,05–0,1 dB/cm (bahkan 0,001 dB/cm pada inti tipis!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan platform: 1. Uji ambang TPA terhadap panjang gelombang 1.550 nm (E_p = 0,8 eV; 2 E_p = 1,6 eV jauh di bawah E_g Si₃N₄). 2. Bandingkan ketahanan terhadap variasi suhu. 3. Hitung jari-jari tekuk minimum (lebih besar dari Si, ~50–150 μm). 4. Tentukan fungsi terbaik masing-masing di dalam satu chip.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena dn/dT Si₃N₄ hanya 2,45 × 10⁻⁵ K⁻¹, filter spektral Si₃N₄ tujuh kali lebih stabil terhadap fluktuasi suhu dibandingkan silikon murni—sangat ideal untuk mux/demux DWDM pasif dan biosensing cahaya tampak. Latihan: hitung panjang gelombang potong serapan linear Si₃N₄.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan kimiaLPCVD stoikiometrik vs PECVD kaya-silikon diringkas pada konteks rugi [S-5].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: karakteristik Si (Bab 1–2). Menyiapkan konsep integrasi berlapis (Subbab 9.B).</p>
  <h4>Kesalahan umum</h4><p>Mengira Si₃N₄ dapat menggantikan silikon untuk semua fungsi termasuk modulator PN cepat dan detektor 1.550 nm.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi monolitik multi-lapis Si dan Si₃N₄</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggabungan pandu silikon aktif di lapisan bawah dengan jaringan perutean pasif Si₃N₄ di lapisan atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang transisi adiabatik vertikal (*interlayer escalator*) untuk memindahkan cahaya antar-lapisan.</p>
  <h4>Poin bahasan</h4><p>Struktur lapisan ganda dipisahkan SiO₂ tipis (~100–300 nm); *inverse taper* Si menggeser cahaya naik ke lapisan Si₃N₄ dengan rugi kurang dari 0,1 dB; menggabungkan yang terbaik dari dua dunia (kecepatan aktif Si + rugi rendah/stabilitas suhu Si₃N₄) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>d_sep jarak vertikal Si–Si₃N₄ (nm); L_trans panjang *escalator* (μm); IL_trans rugi transisi (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain *escalator*: 1. Pilih jarak vertikal d_sep agar kopling hanya terjadi di zona *taper*. 2. Runcingkan ujung Si ke ~100–120 nm sambil melebarkan Si₃N₄. 3. Verifikasi transfer daya adiabatik pada kedua polarisasi. 4. Hitung total rugi perutean chip multi-lapis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan *interlayer taper* sepanjang 50–100 μm, cahaya dapat naik dari modulator silikon ke jaringan *delay line* Si₃N₄ berugi 0,1 dB/cm dan kembali lagi ke fotodetektor Ge dengan rugi transisi total di bawah 0,3 dB. Latihan: sebutkan satu keunggulan jaringan *arrayed waveguide grating* (AWG) jika dibuat pada lapisan Si₃N₄ dibanding Si.</p>
  <h4>Batas Cakupan</h4><p>Detail perataan CMP antar-lapisan oksida berada di ranah manufaktur [S-1].</p>
  <h4>Keterkaitan</h4><p>Mendukung aplikasi Lidar (BP25) dan komputasi fotonik skala besar (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Memisahkan Si dan Si₃N₄ terlalu jauh ( lebih dari 1 μm) sehingga mode tidak pernah berhasil berpindah antar-lapisan.</p>
  </details>
  <details>
  <summary><h3>C. Resonator Q ultra-tinggi dan jalur tunda meteran pada chip</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana rugi rambat sangat rendah pada Si₃N₄ membuka kemampuan rongga mikro Q jutaan dan *optical delay line* panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fisik maksimum jalur tunda untuk anggaran rugi 3 dB pada Si vs Si₃N₄.</p>
  <h4>Poin bahasan</h4><p>Pada ketebalan inti tipis (50–100 nm), mode meluas jauh ke SiO₂ sehingga nyaris tidak terserang kekasaran dinding; rugi terendah mencapai kurang dari 0,1 dB/m (Q lebih dari 10⁷!); memungkinkan laser berlebar garis sub-kilohertz pada chip [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>L_max = 3 dB / α_loss; τ_delay = n_g L / c; Q_int = 2π n_g / (α_lin λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: τ_delay = n_g L / c; L_max(3 dB) = 3 / α_dB/cm. Prosedur: 1. Tentukan α platform (Si: ~1,5 dB/cm; Si₃N₄ tebal: ~0,05 dB/cm; Si₃N₄ tipis: ~0,001 dB/cm). 2. Hitung panjang L_max pada batas rugi 3 dB. 3. Hitung waktu tunda optik τ_delay. 4. Nilai luas chip yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk anggaran rugi 3 dB, pandu Si standar (1,5 dB/cm) hanya sepanjang 2 cm (τ ≈ 0,28 ns), sedangkan Si₃N₄ tipis (0,001 dB/cm) dapat membentang sepanjang **30 meter** (τ ≈ 150 ns) dalam spiral ringkas! Latihan: hitung Q intrinsik untuk rugi rambat α = 0,05 dB/cm (konversi ke m⁻¹: kali 23,03) pada n_g = 2,0 dan λ = 1.550 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur pemanasan *annealing* suhu ekstrem lebih dari 1.100 °C [S-5].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar *microcomb* Kerr pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan jari-jari tekuk 5 μm dari Si ke Si₃N₄ tipis sehingga seluruh cahaya langsung bocor keluar.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan daya optik tinggi tanpa serapan dua foton (TPA)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas daya optik di dalam pandu silikon versus kemampuan Si₃N₄ menangani daya ratusan miliwatt hingga watt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa serapan dua foton (TPA) di silikon membangkitkan pembawa bebas (FCA) yang menghentikan efisiensi proses non-linier.</p>
  <h4>Poin bahasan</h4><p>Pada 1.550 nm, dua foton (2 × 0,8 = 1,6 eV) melampaui celah pita Si (1,12 eV) sehingga memicu TPA dan FCA besar pada daya beberapa puluh miliwatt; pada Si₃N₄ (E_g = 5 eV), TPA tidak mungkin terjadi bahkan hingga puncak daya tinggi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>β_TPA koefisien TPA Si (~0,5–0,8 cm/GW pada 1.550 nm); I intensitas optik (GW/cm²); α_eff = α_0 + β_TPA I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: α_TPA = β_TPA · I. Prosedur: 1. Hitung luas mode efektif A_eff pandu silikon (~0,1–0,2 μm²). 2. Untuk daya P = 50 mW, hitung intensitas I = P / A_eff. 3. Hitung tambahan rugi β_TPA · I. 4. Bandingkan hasil dengan kondisi Si₃N₄ yang bebas TPA.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pandu strip Si (A_eff = 0,1 μm²), daya rata-rata 50 mW menghasilkan intensitas sangat tinggi I = 5 × 10⁷ W/cm² (0,05 GW/cm²), menyebabkan efek TPA dan pembangkitan pembawa bebas yang menghambat penguatan parametrik. Latihan: berapa daya rata-rata yang menghasilkan intensitas yang sama bila A_eff diperbesar menjadi 1,0 μm²?</p>
  <h4>Batas Cakupan</h4><p>Pendalaman aplikasi sisir frekuensi Kerr diulas pada Bab 11 [S-5].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas daya Si ke fotonika non-linier terpadu (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengira daya optik dapat dinaikkan tak terbatas di pandu silikon seperti di dalam serat kaca kuarsa.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pemilihan platform: SOI, Si₃N₄, atau InP monolitik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan strategis memetakan kebutuhan proyek fotonik ke platform material terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan platform tunggal atau hibrida yang paling tepat untuk transceiver data, sensor biosains, atau laser presisi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kekuatan inti: SOI (kecepatan modulasi/deteksi CMOS &amp; biaya volume), Si₃N₄ (rugi ultra-rendah, daya tinggi, spektrum tampak–IR), InP monolitik (integrasi laser/penguat aktif penuh tanpa *bonding*) [S-1][S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya/mm², rugi rambat (dB/cm), jendela λ, ketersediaan sumber aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: 1. Tentukan apakah sumber cahaya harus monolitik terintegrasi. 2. Tetapkan rentang panjang gelombang (tampak vs 1.310/1.550 nm). 3. Periksa kebutuhan rugi rambat dan stabilitas termal. 4. Evaluasi volume produksi dan ekosistem foundry.</p>
  <h4>Contoh &amp; latihan</h4><p>Transceiver DR4 *data center* memilih platform SOI + laser hibrida/heterogen; jam atom optik dan Lidar FMCW lebih mengandalkan platform Si₃N₄ rugi rendah; sementara chip pemancar WDM jarak jauh historis mengandalkan InP monolitik. Latihan: rekomendasikan platform untuk biosensing fluorensensi pada panjang gelombang 635 nm.</p>
  <h4>Batas Cakupan</h4><p>Platform baru seperti BTO dan AlN hanya disinggung sebagai riset masa depan pada Bab 16 [S-4].</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan platform sebelum masuk ke pengemasan optik dan listrik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memilih satu platform karena tren tanpa menilai kesesuaian celah pita dan rugi rambat aplikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengemasan Fotonik, Elektronik, dan Co-Packaged Optics (CPO)</h2></summary>
<p><strong>Catatan:</strong> Salah satu porsi terbesar biaya modul silikon fotonik (sering 60–80%) berasal dari pengemasan optik, listrik, dan termal. Bab ini membedah teknik penyambungan chip ke dunia luar.</p>
  <details>
  <summary><h3>A. Pengemasan serat optik array (FAU) dan toleransi penyelarasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyambungan puluhan kanal serat paralel secara simultan memakai *V-groove* kaca presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan kopling akibat pergeseran lateral Δx pada sambungan *fiber array*.</p>
  <h4>Poin bahasan</h4><p>Jarak pitch standar 127 μm atau 250 μm; penyelarasan aktif (sambil memantau daya) vs pasif (menggunakan *fiducial* mekanis); perekat epoksi optik yang mengeras UV; keandalan siklus suhu −40 °C hingga +85 °C [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Δx pergeseran lateral (μm); w jari-jari bidang mode (μm); IL_misalign(dB) ≈ 4,34 (Δx / w)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: IL_misalign(dB) ≈ 4,34 · (Δx / w)². Prosedur: 1. Tentukan jari-jari mode w (≈ 5,2 μm untuk *grating coupler* ke SMF-28; ≈ 2,0 μm untuk *edge coupler* ke UHNA). 2. Tetapkan batas tambahan rugi 1 dB. 3. Hitung toleransi pergeseran Δx maksimum. 4. Rancang prosedur penyelarasan aktif atau pasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk toleransi tambahan rugi 1 dB, *grating coupler* (w = 5,2 μm) mentoleransi pergeseran lateral hingga Δx ≈ 5,2 √(1/4,34) ≈ ±2,5 μm, sedangkan *edge coupler* UHNA (w = 2,0 μm) hanya mentoleransi ±0,96 μm! Latihan: hitung tambahan rugi jika terjadi pergeseran 1,5 μm pada mode w = 2,0 μm.</p>
  <h4>Batas Cakupan</h4><p>Rincian komposisi kimia perekat tahan lembab standar Telcordia GR-468 tidak dibahas [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: karakteristik kopler pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemuaian termal perekat epoksi saat mendesain *packaging* chip yang akan bekerja pada suhu 70 °C.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi elektronik–fotonik: wirebond, flip-chip 2,5D, dan 3D</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara menghubungkan driver modulator dan TIA elektronik CMOS dengan chip silikon fotonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung induktansi parasitik sambungan dan dampaknya terhadap batas kecepatan sinyal 50–100 Gbaud.</p>
  <h4>Poin bahasan</h4><p>*Wirebonding* (induktansi ~0,5–1 nH/mm, murah namun membatasi di bawah ~25–50 Gbps); *flip-chip micro-bump* / *interposer* 2,5D (induktansi ~10–50 pH, mendukung 100+ Gbps); integrasi 3D *copper-to-copper hybrid bonding* (kapasitansi sangat rendah) [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_p induktansi parasitik (nH); X_L = 2π f L_p reaktansi induktif (Ω); Z_0 = 50 Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: X_L = 2π f L_p. Prosedur: 1. Tentukan frekuensi dasar atau Nyquist sinyal (mis. 50 GHz). 2. Hitung reaktansi parasitik dari kawat *wirebond* sepanjang 0,5 mm (~0,5 nH). 3. Bandingkan dengan impedansi karakteristik 50 Ω. 4. Pilih opsi *flip-chip* bila X_L melebihi 20–30 Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kawat *wirebond* pendek berinduktansi L_p = 0,5 nH memiliki reaktansi X_L = 2π × 50×10⁹ × 0,5×10⁻⁹ ≈ **157 Ω** pada 50 GHz—melumpuhkan kualitas sinyal! Melalui *micro-bump* 30 pH, X_L merosot tajam menjadi hanya ~9,4 Ω. Latihan: hitung X_L pada 25 GHz untuk *wirebond* 1,0 nH.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain tata letak PCB dan *substrate* organik di luar cakupan fisika fotonik [S-4].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas RC fotodetektor (Bab 7) dan modulator (Bab 6) ke performa paket nyata.</p>
  <h4>Kesalahan umum</h4><p>Menguji chip 100 Gbps menggunakan *wirebond* panjang lalu mengira kesalahan kualitas sinyal berasal dari pandu silikon.</p>
  </details>
  <details>
  <summary><h3>C. Co-Packaged Optics (CPO) dan pergeseran dari pluggable</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan motivasi energi memindahkan mesin optik dari panel depan sakelar langsung ke substrat yang sama dengan ASIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan energi per bit (pJ/bit) dengan memperpendek jalur tembaga elektrik sebelum konversi ke cahaya.</p>
  <h4>Poin bahasan</h4><p>Jalur tembaga 20–30 cm di papan sakelar memerlukan *retimer* dan penguat *equalizer* boros daya; CPO memotong jalur tembaga menjadi kurang dari ~10 mm; penurunan daya sistem dari ~15–20 pJ/bit (*pluggable*) menuju target ~3–5 pJ/bit; penerapan *external laser source* (ELS) agar mudah diganti [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>E_total (pJ/bit); L_trace panjang jalur tembaga (mm); T_pack suhu paket (65–95 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi sistem: 1. Hitung total kehilangan sinyal tembaga (dB/cm pada frekuensi Nyquist) menuju panel depan. 2. Bandingkan konsumsi daya ASIC + SerDes + *retimer* + modul optik pada skema *pluggable* vs CPO. 3. Periksa dampak panas ASIC terhadap keandalan laser (solusi: ELS terpisah). 4. Hitung total penghematan watt pada sakelar 51,2 Tbps.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sakelar pusat data 51,2 Tbps, memangkas energi interkoneksi sebesar 10 pJ/bit menghemat daya listrik sekitar **512 watt** per satu unit sakelar saja—penghematan pendinginan yang sangat masif untuk klaster AI raksasa! Latihan: hitung penghematan daya untuk klaster yang berisi 1.000 sakelar 51,2 Tbps.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas standar protokol Ethernet IEEE 802.3 secara menyeluruh (dirujuk ke BP23) [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 12 tentang fotonik *data center* dan HPC.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CPO selalu lebih murah untuk semua jarak kecil tanpa memperhitungkan kerumitan perbaikan jika satu mesin optik rusak.</p>
  </details>
  <details>
  <summary><h3>D. Photonic wire bonding dan interkoneksi antar-chip</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik penulisan polimer 3D langsung (*direct laser writing*) untuk menyambungkan pandu optik antar-chip berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan fleksibilitas geometri *photonic wire bonding* (PWB) dibandingkan *fiber array* kaku.</p>
  <h4>Poin bahasan</h4><p>Litografi dua foton menulis inti pandu polimer bebas bentuk dari ujung chip InP menuju chip Si lalu ke serat optik; mengkompensasi variasi posisi hasil *pick-and-place* secara adaptif; rugi kopling kurang dari ~1 dB per sambungan [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>n_polimer indeks inti polimer (~1,5–1,6); Δr kompensasi salah posisi (μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan: 1. Letakkan chip laser, chip Si, dan serat di atas submount dengan toleransi standar. 2. Pindai posisi eksak setiap ujung pandu menggunakan kamera mikroskop. 3. Hitung lintasan kurva 3D optimal. 4. Tulis inti polimer memakai laser femtodetik dan lapisi *cladding* indeks rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>PWB mampu menyambungkan laser III-V ke chip silikon yang bergeser beberapa mikrometer secara otomatis dengan rugi ~0,7–1,2 dB tanpa menuntut penyelarasan aktif fisik chip laser yang berat. Latihan: sebutkan satu tantangan ketahanan lingkungan jangka panjang dari pandu polimer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme fotopolimerisasi resin dua foton secara kimiawi [S-1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi integrasi hibrida pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PWB sudah sepenuhnya menggantikan *fiber array* standar pada seluruh jalur produksi massal saat ini.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen termal paket terpadu dan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan risiko perbedaan koefisien ekspansi termal (CTE) antara silikon, kaca, tembaga, dan substrat organik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih regangan termal ΔL/L akibat siklus suhu operasi 0 °C hingga 85 °C.</p>
  <h4>Poin bahasan</h4><p>CTE Si (~2,6 ppm/K) vs kaca silika (~0,55 ppm/K) vs substrat PCB (~14–17 ppm/K); tegangan geser mekanis memicu retaknya perekat serat atau pergeseran kopling; pemisahan sumber panas ASIC dari zona modulator peka suhu [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔL = L · (α_1 - α_2) · ΔT; α_CTE koefisien ekspansi termal (ppm/K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔL = L · |α_1 - α_2| · ΔT. Prosedur: 1. Hitung selisih CTE antara *fiber array* dan die silikon. 2. Kalikan panjang array L (mis. 4 mm) dan ΔT = 60 K. 3. Bandingkan ΔL terhadap toleransi pergeseran kopling 1 dB (±1 μm). 4. Pilih material *glass/quartz block* ber-CTE dekat silikon.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk *fiber array* sepanjang L = 4 mm dengan perbedaan CTE antara silikon (2,6 ppm/K) dan PCB organik (16 ppm/K), perubahan suhu ΔT = 60 K memicu pergeseran ujung sebesar ΔL ≈ 4×10⁻³ × 13,4×10⁻⁶ × 60 ≈ **3,2 μm**—cukup untuk memutus efisiensi kopling *edge coupler*! Latihan: hitung ΔL bila substrat diganti kaca kuarsa (α ≈ 0,55 ppm/K).</p>
  <h4>Batas Cakupan</h4><p>Simulasi elemen hingga (FEA) tegangan termomekanis penuh berada di luar lingkup buku ini [S-4].</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengemasan sebelum memasuki aplikasi dan sistem lanjutan (Bab 11–15).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji chip optik di meja laboratorium bersuhu stabil 23 °C tanpa memeriksa pergeseran pada siklus panas 0–85 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fotonika Non-Linier dan Filter Optik Terpadu pada Chip</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kemampuan silikon dan Si₃N₄ memproses serta memfilter spektrum optik secara pasif maupun non-linier langsung di dalam chip.</p>
  <details>
  <summary><h3>A. Filter kisi Bragg (Bragg grating) dan filter MZI kaskade</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perancangan cermin selektif panjang gelombang dengan memodulasi lebar dinding samping pandu silikon secara periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode kisi Λ_B dan lebar pita henti (*stopband*) filter Bragg silikon.</p>
  <h4>Poin bahasan</h4><p>Modulasi periodik Δw dinding samping menciptakan pantulan Bragg terdistribusi; struktur *phase-shifted Bragg grating* membentuk filter lewat sempit; kaskade MZI menghasilkan respons *flat-top* untuk kanal WDM [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Λ_B = λ_B / (2 n_eff); Δλ_stop = (λ_B² / (π n_g)) √(κ² + (π/L)²); κ koefisien kopling kisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Λ_B = λ_B / (2 n_eff). Prosedur: 1. Tentukan panjang gelombang pantul λ_B (mis. 1.550 nm). 2. Gunakan n_eff rata-rata pandu (≈ 2,44). 3. Hitung periode kisi Λ_B. 4. Sesuaikan amplitudo modulasi Δw untuk mengatur lebar pita henti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ_B = 1.550 nm dan n_eff = 2,44, periode kisi Bragg silikon sangat kecil yaitu Λ_B ≈ 1.550 / (2 × 2,44) ≈ **317,6 nm** (memerlukan modulasi tepi ~159 nm yang menuntut resolusi litografi presisi). Latihan: hitung Λ_B untuk pandu Si₃N₄ dengan n_eff = 1,65.</p>
  <h4>Batas Cakupan</h4><p>Simulasi matriks transfer (*Transfer Matrix Method*/TMM) lengkap dirujuk ke buku teks Chrostowski &amp; Hochberg [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat pandu (Bab 2) dan MZI (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira modulasi lebar dinding samping sangat besar (mis. ±100 nm) tetap menghasilkan filter pita sempit.</p>
  </details>
  <details>
  <summary><h3>B. Arrayed Waveguide Grating (AWG) dan Echelle grating pada chip</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip demultiplekser panjang gelombang berkanal banyak (8 hingga 64 kanal) pada luas beberapa milimeter persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih panjang lintasan ΔL antar-lengan AWG berdasarkan jarak kanal frekuensi Δf.</p>
  <h4>Poin bahasan</h4><p>Zona *free propagation region* (FPR) dan sekumpulan pandu gelombang dengan beda panjang tetap ΔL; pembandingan AWG terhadap Echelle grating (cermin lengkung kisi) untuk memisahkan kanal CWDM/DWDM [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>m = n_eff ΔL / λ₀ orde difraksi kisi; ΔL beda panjang antar pandu berurutan; N jumlah lengan array.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔL = m λ₀ / n_eff; FSR = λ₀ / m (aproksimasi tanpa dispersi, dibagi faktor n_g/n_eff pada pandu dispersif). Prosedur: 1. Pilih orde difraksi m dari target FSR. 2. Hitung ΔL. 3. Rancang lebar zona FPR untuk menekan *crosstalk* antar-kanal di bawah −25 dB. 4. Cek sensitivitas suhu AWG silikon.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memisahkan 8 kanal DWDM berjarak 200 GHz (1,6 nm) dengan FSR = 16 nm pada 1.550 nm (n_eff = 2,44, n_g = 4,2), diperlukan orde m ≈ (λ₀ / FSR) · (n_eff / n_g) ≈ 56 sehingga ΔL ≈ 56 × 1,55 / 2,44 ≈ 35,6 μm. Latihan: hitung nilai ΔL jika platform diganti Si₃N₄ (n_eff = 1,65, n_g = 2,0).</p>
  <h4>Batas Cakupan</h4><p>Prosedur optimasi rugi insersi *taper* antarmuka FPR tidak diulas rinci [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pemisah WDM terpadu untuk tautan *data center* (Bab 12) dan komunikasi serat (BP23).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan n_eff dan n_g pada perhitungan FSR AWG silikon.</p>
  </details>
  <details>
  <summary><h3>C. Pencampuran empat gelombang (FWM) dan batas TPA silikon</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan interaksi non-linier orde ketiga χ⁽³⁾ untuk konversi panjang gelombang dan pembangkitan foton berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter non-linier efektif γ pandu gelombang berdasarkan indeks non-linier n_2 dan luas mode A_eff.</p>
  <h4>Poin bahasan</h4><p>Persamaan pencocokan fasa 2ω_p = ω_s + ω_i; luas mode super-kecil silikon (~0,1 μm²) dan n_2 tinggi membuat γ ribuan kali lebih besar dari serat silika; namun serapan dua foton (TPA) di 1.550 nm membatasi efisiensi konversi [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>γ = 2π n_2 / (λ A_eff) dalam W⁻¹·m⁻¹; n_2 Si ≈ 4,5 × 10⁻¹⁸ m²/W; n_2 Si₃N₄ ≈ 2,4 × 10⁻¹⁹ m²/W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: γ = 2π n_2 / (λ A_eff). Prosedur: 1. Tentukan n_2 bahan dan λ. 2. Hitung A_eff mode TE₀. 3. Evaluasi γ (dalam W⁻¹·m⁻¹). 4. Uji apakah panjang gelombang pompa berada di atas 2,2 μm (bebas TPA di Si) atau beralih ke Si₃N₄.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1.550 nm, pandu strip Si (A_eff = 0,1 μm², n_2 = 4,5 × 10⁻¹⁸ m²/W) memiliki γ ≈ 182 W⁻¹·m⁻¹—lebih dari **100.000 kali lebih kuat** dibanding serat SMF-28 standar (γ ≈ 0,0013 W⁻¹·m⁻¹)! Latihan: hitung nilai γ untuk pandu Si₃N₄ dengan A_eff = 0,8 μm².</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan FWM untuk foton terbelit kuantum dibahas terpisah pada Bab 14 [S-5].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: ketiadaan TPA Si₃N₄ (Subbab 9.D).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan efisiensi konversi FWM tinggi di pandu silikon pada daya pompa 100 mW di 1.550 nm tanpa menekan efek TPA.</p>
  </details>
  <details>
  <summary><h3>D. Sisir frekuensi optik mikro (Kerr microcomb) pada Si₃N₄</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembangkitan puluhan hingga ratusan garis frekuensi laser terkunci fasa dari satu pompa CW menggunakan resonator Q tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang daya pompa P_th pembangkitan osilasi parametrik optik di dalam cincin Si₃N₄.</p>
  <h4>Poin bahasan</h4><p>Rezim dispersi anomali (D lebih dari 0) pada pandu Si₃N₄ tebal (~700–800 nm) menyeimbangkan efek non-linier Kerr untuk membentuk pulsa soliton disipatif (DKS); aplikasi masif sebagai sumber multi-panjang gelombang WDM di *data center* dan spektroskopi presisi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_th ≈ 1,54 (π / 2) · (Q_c / 2 Q_tot) · (n² V_eff / (n_2 λ Q_tot²)) · (ω_0 / c); V_eff volume mode efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi *microcomb*: 1. Pastikan profil dispersi pandu bernilai anomali (β₂ kurang dari 0) di panjang gelombang pompa. 2. Hitung faktor Q intrinsik dan kopling. 3. Perkirakan ambang daya P_th (bisa serendah beberapa miliwatt pada Q lebih dari 10⁶). 4. Atur jarak FSR sesuai kisi DWDM (mis. 50 atau 100 GHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena P_th berbanding terbalik dengan **Q²**, menaikkan faktor kualitas Q resonator Si₃N₄ sebesar 3 kali lipat memangkas daya ambang laser pompa yang dibutuhkan hampir **9 kali lipat**—membuka peluang *microcomb* terintegrasi langsung dengan laser dioda chip! Latihan: berapa keliling cincin Si₃N₄ (n_g = 2,05) agar FSR tepat 100 GHz?</p>
  <h4>Batas Cakupan</h4><p>Teori dinamika persamaan Lugiato–Lefever (LLE) berada di tingkat riset lanjut [S-5].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan resonator Q tinggi (Subbab 9.C) dengan aplikasi *data center* WDM (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memilih geometri pandu ber-dispersi normal lalu berharap soliton terang *microcomb* muncul otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Efek Raman dan modulasi fasa silang (XPM) dalam silikon</h3></summary>
  <p><strong>Catatan:</strong> Mengulas interaksi hamburan Raman terstimulasi di silikon untuk penguatan optik dan pergeseran fasa optik-ke-optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran frekuensi Stokes Raman pada silikon kristalin.</p>
  <h4>Poin bahasan</h4><p>Pergeseran frekuensi fonon optik silikon Δν_R = 15,6 THz (sekitar 125 nm pada 1.550 nm); koefisien penguatan Raman ~10⁴× lebih besar dari serat silika; tetap terbatasi oleh akumulasi pembawa bebas TPA kecuali diekstrak dengan dioda PIN bias mundur [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Δν_R = 15,6 THz; λ_Stokes = 1 / (1/λ_pump - Δν_R / c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: λ_Stokes = [λ_pump⁻¹ - Δν_R / c]⁻¹. Prosedur: 1. Masukkan panjang gelombang pompa λ_pump. 2. Ubah Δν_R = 15,6 × 10¹² Hz menjadi bilangan gelombang Δν/c ≈ 520 cm⁻¹. 3. Hitung λ_Stokes. 4. Evaluasi kebutuhan ekstraksi pembawa bebas TPA agar penguatan bersih positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pompa Raman ditembakkan pada λ_pump = 1.550 nm (6.452 cm⁻¹), sinyal Stokes muncul pada 6.452 - 520 = 5.932 cm⁻¹ atau λ_Stokes ≈ **1.686 nm**! Latihan: hitung panjang gelombang pompa jika diinginkan penguatan Raman tepat di 1.550 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam aplikasi laser Raman pulsa [S-4].</p>
  <h4>Keterkaitan</h4><p>Menutup blok fisika piranti sebelum masuk ke aplikasi sistem besar pada Bab 12–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira penguatan Raman silikon bekerja kontinu tanpa adanya struktur bias mundur penyapu pembawa bebas TPA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transceiver Optik Pusat Data dan Interkoneksi HPC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur transceiver silikon fotonik untuk pusat data hiperskala dan komputasi kinerja tinggi (HPC), mencakup anggaran daya, modulasi PAM4, koheren jarak pendek, serta standar IEEE 802.3.</p>
  <details>
  <summary><h3>A. Arsitektur transceiver 400G-DR4 dan 800G-DR8 berbasis silikon fotonik</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan jalur optik paralel pada pita O (1.310 nm) untuk sambungan jarak hingga 500 m dan 2 km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok diagram transceiver paralel DR4/DR8 dan menghitung anggaran rugi optik ujung-ke-ujung.</p>
  <h4>Poin bahasan</h4><p>Empat atau delapan jalur paralel 100 Gbps PAM4 per serat SMF-28; laser CW eksternal dibagi oleh splitter 1×4; susunan MZM dan Ge-PD [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>λ_O ≈ 1.310 nm; P_TX (dBm); S_RX (dBm); IL_total = IL_coupler + IL_MZM + IL_mux + IL_konektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: M_link = P_TX - IL_jalur - S_RX - P_penalti. Prosedur: 1. Inventarisasi rugi setiap komponen pasif dan aktif. 2. Bandingkan margin terhadap spesifikasi IEEE 802.3bs/ck. 3. Tentukan daya laser CW minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila P_TX = +2 dBm, S_RX = −8,5 dBm, IL_total = 6,5 dB, dan penalti dispersi 1,5 dB, margin tautan M_link = 2,5 dB. Latihan: hitung ulang daya laser CW bila splitter 1×4 menambah rugi sisipan 6,4 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol lapisan MAC atau Forward Error Correction (FEC) secara rinci; fokus pada lapisan fisik optik.</p>
  <h4>Keterkaitan</h4><p>Menjembatani blok piranti Bab 1–11 menuju implementasi sistem komunikasi jarak pendek.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi pembagian daya intrinsik 10·log10(N) saat berbagi satu laser CW untuk N jalur paralel.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi energi per bit dan batas termal interkoneksi chip-ke-chip</h3></summary>
  <p><strong>Catatan:</strong> Analisis anggaran daya pJ/bit dan hambatan disipasi panas pada paket berdensitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi energi per bit dari laser, penggerak modulator, TIA, dan DSP.</p>
  <h4>Poin bahasan</h4><p>Energi per bit η_E = P_total / R_b; target interkoneksi dalam paket di bawah 1–5 pJ/bit menurut analisis fisika Miller [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>η_E (pJ/bit); P_laser,wallplug = P_opt / η_WPE; R_b (Gbps); C_load (fF); V_pp (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: η_E = (P_laser,e + P_mod + P_TIA + P_DSP) / R_b. Prosedur: 1. Bagi daya setiap blok terhadap laju bit total. 2. Identifikasi kontributor dominan pada laju 100–200 Gbps/jalur. 3. Evaluasi kenaikan suhu paket.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu jalur 100 Gbps dengan P_laser,e = 80 mW, P_mod = 45 mW, P_TIA = 35 mW, dan P_DSP = 190 mW, diperoleh η_E = 3,5 pJ/bit. Latihan: tentukan efisiensi jika P_DSP ditekan 50% pada arsitektur LPO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain heat sink atau pendinginan cairan di tingkat rak server.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis energi tautan dengan pengemasan CPO pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan hanya daya optik keluaran laser tanpa memperhitungkan efisiensi konversi dinding-ke-optik (WPE).</p>
  </details>
  <details>
  <summary><h3>C. Linear-drive Pluggable Optics (LPO) versus arsitektur berbasis DSP</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan trade-off linearitas modulator silikon, daya, latensi, dan jangkauan transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kriteria pemilihan arsitektur LPO dibanding transceiver retimed berbasis DSP.</p>
  <h4>Poin bahasan</h4><p>Transceiver retimed memakai DSP ADC/DAC berlatensi tinggi; LPO meniadakan DSP dengan mengandalkan linearitas penggerak, MZM, dan TIA [S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>THD (dB); TDECQ (dB); latensi_LPO (ns); ΔP_DSP (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔP = P_DSP - ΔP_driver. Prosedur: 1. Bandingkan TDECQ terhadap batas standar. 2. Evaluasi dispersi kromatik kanal pendek. 3. Bandingkan total daya dan latensi sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghapusan DSP menghemat sekitar 6–8 W per modul 800G dan menurunkan latensi dari sekitar 100 ns menjadi di bawah 10 ns. Latihan: tentukan jarak maksimum sebelum penalti dispersi memaksa pemakaian equalizer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrosesan sinyal digital koheren pada tautan jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan modulasi MZM Bab 6 dengan keputusan arsitektur transceiver AI cluster.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh modulator silikon memiliki linearitas identik tanpa memperhitungkan kurva sinus MZM.</p>
  </details>
  <details>
  <summary><h3>D. Transceiver koheren kompak untuk Data Center Interconnect (DCI)</h3></summary>
  <p><strong>Catatan:</strong> Integrasi hibrid 90°, pemisah polarisasi, dan modulator IQ silikon untuk 400G-ZR/800G-ZR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan fungsi subkomponen fotonik dalam pemancar dan penerima koheren terpadu.</p>
  <h4>Poin bahasan</h4><p>Hibrid optik 90° berbasis MMI 4×4; polarization splitter-rotator (PSR); modulator IQ kembar I/Q dengan kontrol fasa termal [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>OSNR (dB); CMRR (dB); sudut fasa θ_IQ = π/2 rad; kecepatan simbol (GBaud).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: E_sig = E_I + j E_Q. Prosedur: 1. Hitung deviasi fasa dari 90° pada MMI. 2. Evaluasi rasio penolakan polarisasi PER. 3. Periksa keseimbangan rugi kedua lengan IQ.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketidakseimbangan fasa 5° pada hibrid 90° menimbulkan crosstalk I/Q terukur yang menurunkan EVM dan membutuhkan kompensasi DSP. Latihan: hitung toleransi perbedaan panjang lengan ΔL pada Si (n_g = 4,2) untuk kesalahan fasa 2° pada 1.550 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas manajemen amplifikasi EDFA di seluruh jaringan metro antar-kota.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip MZI Bab 5 dan MMI Bab 4 ke tingkat sistem koheren.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketergantungan polarisasi serat SMF saat merancang penerima koheren.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur CWDM4 dan LAN-WDM pada chip silikon</h3></summary>
  <p><strong>Catatan:</strong> Multiplexing panjang gelombang kasar dan rapat untuk memperbesar kapasitas per helai serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan toleransi termal dan grid panjang gelombang CWDM4 versus LAN-WDM.</p>
  <h4>Poin bahasan</h4><p>CWDM4 memiliki spasi kanal 20 nm di pita O (1.271–1.331 nm); LAN-WDM memiliki spasi 800 GHz (~4,5 nm) [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Δλ_CWDM = 20 nm; Δf_LAN = 800 GHz; dn/dT_Si ≈ 1,86 × 10⁻⁴ K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δλ/ΔT ≈ (λ / n_g)(dn_eff/dT). Prosedur: 1. Hitung pergeseran panjang gelombang akibat variasi suhu ΔT = 40 °C. 2. Bandingkan terhadap setengah lebar pita kanal. 3. Tentukan kebutuhan TEC atau heater.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pandu gelombang Si di 1.310 nm, pergeseran termal sekitar 0,08 nm/°C menghasilkan Δλ ≈ 3,2 nm untuk ΔT = 40 °C—cukup aman untuk CWDM4 tetapi kritis untuk LAN-WDM. Latihan: bandingkan dengan pandu gelombang Si₃N₄.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik DWDM 100 GHz jaringan tulang punggung nasional.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 9 mengenai kompensasi termal menggunakan Si₃N₄.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter silikon tanpa stabilisasi suhu pada grid kanal sempit.</p>
  </details>
  <details>
  <summary><h3>F. Anggaran crosstalk, pantulan balik (back-reflection), dan keandalan tautan</h3></summary>
  <p><strong>Catatan:</strong> Dampak pantulan Fresnel dan kopling bocor terhadap noise intensitas relatif (RIN) laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ambang pantulan balik yang dapat menggoyahkan kestabilan laser sumber.</p>
  <h4>Poin bahasan</h4><p>Pantulan balik dari grating coupler atau konektor datar memicu ketidakstabilan laser DFB; isolator optik dan sudut poles APC dipakai untuk meredamnya [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>RL (dB); RIN (dB/Hz); isolasi optik (dB); BER (bit error rate).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: RL = −10·log10(P_ref/P_in). Prosedur: 1. Jumlahkan pantulan koheren/inkoheren sepanjang jalur. 2. Bandingkan terhadap ambang toleransi laser (mis. −30 dB). 3. Tetapkan kebutuhan isolator eksternal atau transisi meruncing.</p>
  <h4>Contoh &amp; latihan</h4><p>Konektor berujung datar (PC) dengan return loss −14 dB dapat memicu umpan balik terlarang bila tanpa isolator; sudut poles APC 8° memperbaiki RL hingga lebih baik dari −60 dB. Latihan: tentukan redaman pantulan minimum bila dua muka menyumbang −28 dB masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis keandalan mekanis konektor serat MPO pada lingkungan bergetar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi sistem transceiver sebelum melangkah ke switch optik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pantulan mikro pada antarmuka chip-ke-serat ketika menghitung budget daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Switch Optik Fotonik dan Perutean pada Chip</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas topologi matriks sakelar silikon fotonik (MZI dan MRR), waktu pensaklaran, crosstalk kumulatif, serta arsitektur Optical Circuit Switching (OCS) di pusat data.</p>
  <details>
  <summary><h3>A. Topologi matriks sakelar: Banyan, Beneš, dan Switch-and-Select</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan jumlah elemen 2×2, sifat blocking, serta keseragaman rugi sisipan antar-jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih topologi matriks sakelar N×N yang paling sesuai dengan kendala rugi dan crosstalk.</p>
  <h4>Poin bahasan</h4><p>Jaringan Beneš bersifat rearrangeably non-blocking dengan N·log2(N) − N/2 sakelar 2×2; Switch-and-Select menekan crosstalk orde pertama [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>N (jumlah port); K_Beneš = N·log2(N) − N/2; IL_max (dB); crosstalk orde pertama (XT₁).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Jumlah tahap Beneš = 2·log2(N) − 1. Prosedur: 1. Hitung jumlah elemen sakelar 2×2. 2. Evaluasi panjang jalur maksimum dan jumlah persilangan waveguide. 3. Pilih topologi sesuai target XT₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 16, jaringan Beneš membutuhkan 56 elemen sakelar 2×2 dalam 7 tahap. Jika rugi per tahap 0,6 dB, rugi jalur puncak mencapai 4,2 dB di luar rugi persilangan. Latihan: hitung jumlah elemen untuk N = 32.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma penjadwalan perangkat lunak bidang kendali SDN pusat data.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan elemen MZI Bab 5 menjadi matriks sakelar berskala besar.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh jalur dalam matriks Banyan memiliki panjang optik dan rugi identik.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme aktuasi: termo-optik, elektro-optik, dan MEMS terpadu</h3></summary>
  <p><strong>Catatan:</strong> Trade-off kecepatan pensaklaran, konsumsi daya statis, dan rugi sisipan pada tiga mekanisme utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan spesifikasi waktu alih dan daya pemegang state antara heater, carrier-injection, dan MEMS.</p>
  <h4>Poin bahasan</h4><p>Aktuator termo-optik TiN/W lambat (μs) namun rugi rendah; injeksi pembawa p-i-n cepat (ns) namun rugi FCA tinggi; MEMS fotonik sangat hemat daya statis [S-1][S-3][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_sw (ns atau μs); P_π (mW); IL_aktuator (dB); V_act (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: τ_th ≈ C_th·R_th. Prosedur: 1. Tentukan kebutuhan kecepatan alih (paket vs sirkuit). 2. Evaluasi disipasi daya total saat seluruh N sakelar aktif. 3. Perhitungkan drift termal lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanas termo-optik silikon dengan P_π = 20 mW dan τ_sw = 15 μs cocok untuk OCS statis, namun 1.000 elemen akan menyerap 20 W jika seluruhnya di bias π. Latihan: hitung daya bila 100 elemen disetel menggunakan MEMS 10 μW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aktuator fasa bahan berubah wujud (PCM) secara terperinci; dirujuk ke Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyambung fisika plasma-dispersion Bab 6 dengan desain sel sakelar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aktuator injeksi pembawa tanpa menghitung panas Joule dan redaman pembawa bebas.</p>
  </details>
  <details>
  <summary><h3>C. Crosstalk kumulatif dan kalibrasi otomatis matriks sakelar</h3></summary>
  <p><strong>Catatan:</strong> Sumber kebocoran daya pada MZI tidak ideal serta skema pemantauan fotodioda terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti daya akibat crosstalk orde pertama dan merancang lup kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Variasi lebar waveguide menyebabkan ketidakseimbangan rasio split directional coupler; monitor CLIPP atau Ge-tap photodiode dipakai untuk penalaan lup tertutup [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>XT_elemen (dB); XT_total (dB); SNR (dB); resolusi DAC (bit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: XT_total ≈ 10·log10(Σ 10^(XT_i/10)). Prosedur: 1. Ukur rasio padam (extinction ratio) tiap elemen. 2. Jumlahkan bocoran inkoheren jalur lintas. 3. Jalankan algoritma pencarian titik gelap (nulling).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 7 tahap masing-masing menyumbang kebocoran −25 dB pada kondisi terburuk, crosstalk total naik menjadi −16,5 dB yang menurunkan integritas sinyal PAM4. Latihan: tentukan XT minimum per elemen agar XT_total tetap di bawah −20 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur jaringan saraf tiruan berbasis MZI; fokus pada switching telekomunikasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan detektor Ge-on-Si Bab 7 sebagai sensor pemantau kalibrasi internal.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi sakelar hanya satu kali di pabrik tanpa kompensasi drift suhu operasi.</p>
  </details>
  <details>
  <summary><h3>D. Perutean panjang gelombang (AWGR dan MRR switch) pada chip</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan resonator cincin ter-kopling selektif untuk perutean tanpa persilangan berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara Free Spectral Range (FSR), finesse, dan kapasitas kanal perutean.</p>
  <h4>Poin bahasan</h4><p>MRR switch membelokkan satu kanal λ_i ke port drop sementara kanal lain diteruskan ke port through; susunan matriks cross-bar menekan area chip [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>FSR = λ² / (n_g·L); Q_load; BW_3dB; kerapatan kanal (kanal/mm²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: FSR = λ² / (n_g·2πR). Prosedur: 1. Pilih jari-jari cincin R agar FSR melebihi rentang WDM. 2. Pastikan Q tidak memotong spektrum sinyal kecepatan tinggi. 3. Hitung toleransi detuning termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk router WDM 16 kanal berjarak Δλ = 1,6 nm (~200 GHz di pita C), diperlukan FSR minimum sedikitnya 16 × 1,6 = 25,6 nm agar kanal ujung tidak saling bertumpang tindih; dengan finesse F = 50, lebar pita resonansi Δλ_FWHM = 25,6 / 50 ≈ 0,51 nm sehingga isolasi antar-kanal tetangga melampaui 20 dB. Latihan: hitung jumlah kanal maksimum bila Δλ_spasi = 3,2 nm (~400 GHz) dan FSR cincin dibatasi 19,2 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas multiplexer AWG berbasis silika di luar platform SOI.</p>
  <h4>Keterkaitan</h4><p>Memperluas pembahasan MRR Bab 5 menuju arsitektur router WDM.</p>
  <h4>Kesalahan umum</h4><p>Mendesain cincin ber-Q terlalu tinggi untuk sinyal 100 Gbps sehingga terjadi pemotongan sisi pita.</p>
  </details>
  <details>
  <summary><h3>E. Optical Circuit Switching (OCS) untuk klaster komputasi AI</h3></summary>
  <p><strong>Catatan:</strong> Peran sakelar optik berkapasitas besar dalam rekonfigurasi topologi pelatihan model AI terdistribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan topologi OCS yang agnostik laju data dan hemat daya di tingkat klaster.</p>
  <h4>Poin bahasan</h4><p>OCS menjaga sinyal tetap di domain optik tanpa konversi O-E-O berulang sehingga biaya energi tidak naik linier terhadap laju bit [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Radix port (N×N); daya per port (mW/port); waktu rekonfigurasi (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: E_hemat = P_OEO − P_OCS. Prosedur: 1. Hitung daya sakelar elektrik untuk radix sama. 2. Bandingkan waktu alih OCS terhadap durasi iterasi sinkronisasi AllReduce. 3. Evaluasi skalabilitas kabel serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Transisi topologi OCS skala 128×128 dapat menurunkan daya interkoneksi tulang punggung klaster dibanding switch elektrik berkapasitas sama saat trafik antar-rak stabil selama ratusan milidetik. Latihan: analisis batas efisiensi OCS pada trafik paket acak sub-mikrodetik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas penjadwalan tensor parallelism pada perangkat lunak pembelajaran mesin.</p>
  <h4>Keterkaitan</h4><p>Menyambung kebutuhan bandwidth pusat data Bab 12 ke aplikasi komputasi fotonik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan OCS termo-optik atau MEMS lambat untuk melayani switching paket berdurasi nanodetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Komputasi Fotonik dan Fotonik Kuantum Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan sirkuit silikon fotonik sebagai akselerator perkalian matriks-vektor analog serta prosesor optik kuantum berbasis foton tunggal pada chip.</p>
  <details>
  <summary><h3>A. Perkalian matriks-vektor (MVM) optik menggunakan jejaring MZI</h3></summary>
  <p><strong>Catatan:</strong> Dekomposisi matriks uniter (Reck dan Clements) untuk komputasi linier berkecepatan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan matriks uniter N×N ke konfigurasi fasa θ dan φ pada jejaring MZI segitiga atau persegi.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi Clements menyamakan kedalaman optik antar-jalur sehingga lebih tahan terhadap rugi tidak seragam dibanding skema Reck [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>U ∈ U(N); jumlah MZI = N(N−1)/2; φ, θ (rad); kedalaman optik (tahap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: T_MZI = e^(jφ)[cos(θ/2), −sin(θ/2); sin(θ/2), cos(θ/2)]. Prosedur: 1. Lakukan SVD terhadap matriks bobot W = UΣV†. 2. Terapkan dekomposisi Clements pada U dan V†. 3. Atur atenuator untuk Σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks uniter 4×4 memerlukan 6 blok MZI dengan kedalaman optik 4 tahap pada topologi Clements. Latihan: hitung jumlah total pemindah fasa untuk mengimplementasikan matriks bobot 8×8 penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pelatihan backpropagation di luar simulasi numerik komputer digital.</p>
  <h4>Keterkaitan</h4><p>Menggunakan matriks sakelar Bab 13 dengan sudut fasa kontinu untuk komputasi analog.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakseimbangan rugi sisipan antar-jalur yang merusak sifat ortogonal matriks uniter.</p>
  </details>
  <details>
  <summary><h3>B. Presisi bit efektif, noise tembakan, dan batas ADC/DAC</h3></summary>
  <p><strong>Catatan:</strong> Mengapa daya komputasi fotonik sering dibatasi oleh antarmuka konversi digital-ke-analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ENOB (Effective Number of Bits) sistem fotonik berdasarkan SNR dan noise detektor.</p>
  <h4>Poin bahasan</h4><p>Noise tembakan (shot noise), noise termal TIA, dan kesalahan kalibrasi membatasi presisi efektif komputasi optik analog sekitar 4–8 bit [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>ENOB = (SNR[dB] − 1,76)/6,02; P_ADC; I_shot = √(2qI_ph·BW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: SNR_max = P_opt / (P_shot + P_th). Prosedur: 1. Hitung daya optik masuk detektor. 2. Tentukan batas SNR sistem. 3. Konversi ke ENOB dan bandingkan terhadap kebutuhan inferensi INT8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai ENOB = 8 bit (SNR ≈ 50 dB) pada lebar pita 10 GHz, daya sinyal optik minimum harus melampaui batas noise tembakan dan termal yang membebani efisiensi pJ/MAC. Latihan: hitung SNR jika daya optik turun 3 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur kuantisasi jaringan saraf tiruan tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas fisika Miller Bab 12 dengan realitas komputasi fotonik analog.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan efisiensi energi komputasi optik hanya dari daya laser tanpa memasukkan daya ADC/DAC.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan pasangan foton terbelit melalui SFWM pada silikon</h3></summary>
  <p><strong>Catatan:</strong> Proses pencampuran empat gelombang spontan (SFWM) untuk sumber foton tunggal terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi konservasi energi dan momentum pada sumber pasangan foton signal-idler.</p>
  <h4>Poin bahasan</h4><p>Dua foton pompa pada ω_p musnah menghasilkan foton signal ω_s dan idler ω_i melalui kerentanan χ⁽³⁾ silikon; cincin mikro meningkatkan laju pembangkitan [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>2ω_p = ω_s + ω_i; Δβ = 2β_p − β_s − β_i − 2γP_p ≈ 0; g⁽²⁾(0); CAR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R_pair ∝ (γ·P_p·L)² · F_Purcell². Prosedur: 1. Rancang dispersi pandu gelombang mendekati nol di sekitar λ_p. 2. Hitung rasio koinsidensi terhadap kebetulan (CAR). 3. Saring sisa pompa di atas 100 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan faktor kualitas cincin Q = 50.000 dapat melipatgandakan laju pembangkitan pasangan foton hingga beberapa orde magnitudo pada daya pompa miliwatt. Latihan: hitung frekuensi idler bila λ_p = 1.550 nm dan λ_s = 1.545 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sumber titik kuantum III-V atau kristal PPLN bulk.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan efek non-linier χ⁽³⁾ Bab 11 ke ranah informasi kuantum.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan emisi fonon spontan dan kehilangan dua foton (TPA) yang menurunkan kemurnian sumber.</p>
  </details>
  <details>
  <summary><h3>D. Pengkodean qubit dual-rail dan gerbang optik kuantum</h3></summary>
  <p><strong>Catatan:</strong> Representasi status |0⟩ dan |1⟩ menggunakan dua mode pandu gelombang serta interferensi HOM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang gerbang satu-qubit dan menjelaskan keterbatasan gerbang dua-qubit probabilistik.</p>
  <h4>Poin bahasan</h4><p>Pengkodean dual-rail tahan terhadap kehilangan foton deteksi-terhapus; efek Hong-Ou-Mandel (HOM) pada beam splitter 50:50 memvalidasi ketidakterbedaan foton [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>|ψ⟩ = α|1,0⟩ + β|0,1⟩; visibilitas HOM V = (C_max − C_min)/C_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Gerbang 1-qubit diwujudkan oleh MZI(θ, φ). Prosedur: 1. Atur MZI menjadi 50:50 (Hadamard). 2. Ukur visibilitas HOM dua foton identik. 3. Hitung fidelitas gerbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Visibilitas HOM di atas 98% menandakan tingkat keterpisahan spektral dan polarisasi foton yang sangat tinggi pada chip SOI. Latihan: tuliskan matriks transfer MZI untuk mewujudkan gerbang Pauli-X.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode koreksi kesalahan kuantum skala besar secara matematis mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung pengkodean kuantum terpadu dengan detektor foton tunggal di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gerbang CNOT fotonik linear bersifat deterministik tanpa foton ancilla dan feedforward.</p>
  </details>
  <details>
  <summary><h3>E. Detektor foton tunggal superkonduktor terpadu (SNSPD)</h3></summary>
  <p><strong>Catatan:</strong> Integrasi kawat nano NbN/WSi pada pandu gelombang silikon untuk efisiensi deteksi di atas 90%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan parameter kinerja kunci SNSPD dan kendala pendinginan kriogenik.</p>
  <h4>Poin bahasan</h4><p>Waveguide-integrated SNSPD menyerap foton secara evanescent sepanjang kawat nano superkonduktor pada suhu di bawah 4 K dengan dark count rate sangat rendah [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>η_det (%); DCR (Hz); jitter waktu (ps); T_op (K); waktu reset (ns).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: η_abs = 1 − exp(−α_ev·L_nano). Prosedur: 1. Tentukan panjang kawat nano untuk absorpsi 99%. 2. Evaluasi rugi kopling dari chip ke serat kriogenik. 3. Hitung rasio sinyal terhadap DCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan absorpsi evanescent 0,2 dB/μm, panjang kawat nano sekitar 100 μm sudah mencukupi untuk absorpsi 99% foton di 1.550 nm. Latihan: hitung laju hitung maksimum bila waktu pemulihan detektor 25 ns.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi kriostat pengenceran atau pendinginan ruang angkasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus generasi–manipulasi–deteksi pada chip fotonik kuantum.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan detektor Ge-on-Si mode linear dengan detektor foton tunggal ber-efisiensi kuantum tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sensor Terpadu Silikon Fotonik untuk Biomedis dan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemanfaatan gelombang evanescent pada pandu gelombang silikon untuk deteksi biokimia tanpa label, spektroskopi gas inframerah tengah, serta LiDAR terpadu.</p>
  <details>
  <summary><h3>A. Biosensor resonator cincin (MRR) berbasis pergeseran indeks bias</h3></summary>
  <p><strong>Catatan:</strong> Prinsip deteksi interaksi molekul pada permukaan fungsionalisasi tanpa pewarna fluoresen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas permukaan dan limit deteksi (LOD) biosensor MRR.</p>
  <h4>Poin bahasan</h4><p>Ikatan analit ke antibodi pada cladding atas menaikkan n_eff dan menggeser panjang gelombang resonansi Δλ_res; sifat sensitivitas tinggi diperoleh dari slot waveguide [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>S = Δλ_res / Δn_clad (nm/RIU); LOD = R_min / S (RIU); RIU (Refractive Index Unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δλ/λ = Γ_clad·Δn_clad / n_g. Prosedur: 1. Hitung faktor kurungan evanescent Γ_clad. 2. Estimasi sensitivitas S. 3. Konversi resolusi spektrometer ke LOD.</p>
  <h4>Contoh &amp; latihan</h4><p>Biosensor MRR strip SOI umumnya memiliki sensitivitas S ≈ 70–100 nm/RIU, sedangkan pandu gelombang slot dapat melampaui 200 nm/RIU. Latihan: jika resolusi puncak 1 pm dan S = 100 nm/RIU, hitung LOD.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kimia permukaan pengikatan antibodi atau uji klinis regulasi BPOM/FDA.</p>
  <h4>Keterkaitan</h4><p>Menggunakan karakteristik Q dan FSR MRR Bab 5 untuk tujuan pengukuran biofisika.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan drift suhu larutan biologis yang meniru sinyal ikatan analit bila tanpa cincin referensi.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi mikrofluidika dan pemrosesan referensi diferensial</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan saluran PDMS/kaca di atas wafer fotonik untuk mengurangi noise lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang saluran referensi diferensial guna menghilangkan drift suhu dan variasi buffer.</p>
  <h4>Poin bahasan</h4><p>Dua resonator identik berdekatan di mana satu difungsikan untuk analit dan satu lagi terlindungi sebagai referensi termal [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Δλ_net = Δλ_sensor − Δλ_ref; Q_flow (μL/min); τ_diff (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: CMRR_termal = 20·log10(Δλ_tanpa_ref / Δλ_net). Prosedur: 1. Tempatkan sensor dan referensi dalam satu sel mikrofluidika. 2. Ukur respon keduanya pada langkah perubahan suhu. 3. Kurangkan sinyal diferensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Rancangan referensi diferensial yang rapat dapat menekan drift suhu sebesar 10–20 dB dibandingkan sensor tunggal tanpa referensi. Latihan: jelaskan efek jarak pisah 500 μm terhadap kesalahan gradien termal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur massal kartrid injeksi mikrofluidika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan deteksi biosensor pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan saluran fluida menutupi grating coupler tanpa kompensasi indeks bias larutan.</p>
  </details>
  <details>
  <summary><h3>C. Spektroskopi absorpsi gas mid-IR menggunakan silikon dan germanium</h3></summary>
  <p><strong>Catatan:</strong> Perluasan transparansi silikon hingga 8 μm untuk memantau gas CO₂, CH₄, dan NH₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum Beer–Lambert pada pandu gelombang evanescent untuk estimasi konsentrasi gas.</p>
  <h4>Poin bahasan</h4><p>Transparansi silikon membentang dari 1,1 hingga ~8 μm; pada gas rumah kaca, pita absorpsi rotasional-vibrasional sangat kuat sehingga meminimalkan panjang interaksi [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>I = I_0·exp(−Γ·α_gas·C·L); ppm; λ_CH4 ≈ 3,3 μm; λ_CO2 ≈ 4,26 μm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: A = −ln(I/I_0) = Γ·ε·C·L. Prosedur: 1. Pilih panjang gelombang bebas gangguan uap air. 2. Evaluasi rugi cladding SiO₂ pada mid-IR (perlu suspended Si atau Si-on-Sapphire). 3. Hitung panjang spiral optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 4,26 μm, pandu gelombang suspended Si sepanjang 2 cm dengan Γ = 0,25 mampu mendeteksi konsentrasi CO₂ skala puluhan ppm. Latihan: mengapa SiO₂ konvensional tidak cocok di atas 3,6 μm?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain laser QCL eksternal berdaya tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas transparansi bawah dan atas silikon yang berbeda dari Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan wafer SOI standar dengan BOX SiO₂ tebal di atas panjang gelombang 3,6 μm tanpa memperhitungkan absorpsi silika.</p>
  </details>
  <details>
  <summary><h3>D. LiDAR solid-state berbasis Optical Phased Array (OPA)</h3></summary>
  <p><strong>Catatan:</strong> Pengarahan berkas optik tanpa komponen bergerak melalui susunan antena fotonik terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut pengarah berkas, lebar lobus utama, dan jarak bebas aliasing sudut.</p>
  <h4>Poin bahasan</h4><p>Susunan pemancar berjarak seragam d dengan beda fasa linier Δφ mengarahkan sinar ke sudut θ; aliasing (grating lobes) muncul bila d lebih besar dari λ/2 [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>sin(θ) = (λ·Δφ) / (2π·d); θ_FWHM ≈ 0,886·λ / (N·d); FOV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: FOV_alias = 2·arcsin(λ / (2d)). Prosedur: 1. Tentukan jarak antar-elemen d. 2. Hitung sudut grating lobe pertama. 3. Tentukan jumlah elemen N untuk resolusi sudut target.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 2 μm dan λ = 1.550 nm, grating lobes membatasi FOV bebas aliasing sekitar ±22,8°; dengan N = 128 elemen, lebar berkas θ_FWHM ≈ 0,3°. Latihan: hitung Δφ per elemen untuk mengarahkan sinar ke θ = 10°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemetaan awan titik 3D (SLAM) untuk kendaraan otonom.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke Buku 25 mengenai aplikasi fotonik LiDAR secara luas.</p>
  <h4>Kesalahan umum</h4><p>Merancang jarak elemen d terlalu besar tanpa kontrol aliasing lalu berharap pengarah penuh ±60°.</p>
  </details>
  <details>
  <summary><h3>E. Giroskop optik Sagnac terpadu pada silikon dan Si₃N₄</h3></summary>
  <p><strong>Catatan:</strong> Prinsip interferensi dua gelombang berlawanan arah dalam kumparan spiral untuk navigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa Sagnac akibat kecepatan sudut rotasi.</p>
  <h4>Poin bahasan</h4><p>Efek Sagnac menghasilkan selisih fasa proporsional terhadap luas kumparan total dan kecepatan sudut; pandu gelombang Si₃N₄ rugi rendah unggul untuk panjang lintasan meter [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Δφ_S = (8π·A_tot / (λ·c))·Ω = (2π·L·D / (λ·c))·Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: A_eff = N_turn·A_ring. Prosedur: 1. Hitung luas total spiral. 2. Evaluasi rugi propagasi total untuk panjang L optimal. 3. Hitung batas noise ARW (Angle Random Walk).</p>
  <h4>Contoh &amp; latihan</h4><p>Kumparan spiral Si₃N₄ berdiameter efektif 2 cm dan panjang 10 m menghasilkan faktor skala sekitar 2,70 × 10⁻³ rad/(rad/s) pada 1.550 nm. Latihan: hitung rugi sisipan total jika α = 0,05 dB/cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas giroskop mekanis MEMS atau integrasi unit pengukuran inersia (IMU).</p>
  <h4>Keterkaitan</h4><p>Menerapkan keunggulan rugi propagasi rendah Si₃N₄ dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai pandu gelombang strip Si konvensional untuk kumparan panjang multi-meter tanpa mengontrol rugi propagasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Toleransi Fabrikasi, PDK, dan Pengujian Tingkat Wafer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas realitas manufaktur semikonduktor di foundry silikon fotonik: variasi lebar dan ketebalan, Process Design Kit (PDK), pemodelan compact, serta uji otomatis wafer.</p>
  <details>
  <summary><h3>A. Variasi proses manufaktur: lebar, ketebalan, dan kekasaran dinding samping</h3></summary>
  <p><strong>Catatan:</strong> Dampak deviasi skala nanometer pada pergeseran panjang gelombang resonansi dan indeks grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas optik pandu gelombang terhadap toleransi litografi DUV/EUV.</p>
  <h4>Poin bahasan</h4><p>Variasi lebar Δw = ±10 nm dan ketebalan silikon Δh = ±3 nm lintas wafer 200/300 mm menyebabkan pergeseran resonansi MRR beberapa nanometer [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>∂λ_res/∂w (nm/nm); ∂λ_res/∂h (nm/nm); σ_LER (nm); L_c (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δλ ≈ (∂λ/∂w)Δw + (∂λ/∂h)Δh. Prosedur: 1. Ambil distribusi σ_w dan σ_h dari foundry. 2. Lakukan simulasi sudut proses (process corners). 3. Evaluasi yield fungsional chip.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pandu gelombang strip Si 500×220 nm, ∂n_eff/∂w ≈ 2×10⁻³/nm dan ∂n_eff/∂h ≈ 4×10⁻³/nm sehingga variasi ketebalan 2 nm menggeser resonansi cincin hampir 3 nm. Latihan: bandingkan sensitivitas terhadap pandu gelombang rib lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas fisika kimia etsa plasma reaktif (DRIE/ICP) tingkat mesin pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan akar fisis dari kebutuhan kalibrasi aktif pada Bab 12–14.</p>
  <h4>Kesalahan umum</h4><p>Menguji desain hanya pada ukuran nominal simulasi tanpa menjalankan analisis corner atau Monte Carlo.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Process Design Kit (PDK) dan sel tervalidasi foundry</h3></summary>
  <p><strong>Catatan:</strong> Isi PDK fotonik mulai dari lapisan GDSII, aturan DRC, model compact, hingga tabel variasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menavigasi alur kerja desain-ke-pabrik (tape-out) menggunakan blok terverifikasi.</p>
  <h4>Poin bahasan</h4><p>PDK menyediakan blok bangunan terkarakterisasi (grating coupler, MMI, MZM, Ge-PD) bersama aturan desain layout (DRC) dan lapisan optik/elektrik [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>DRC (Design Rule Check); LVS (Layout vs Schematic); GDSII/OASIS; MPW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Rasio pemanfaatan area die η_area = A_sel / A_die. Prosedur: 1. Pilih blok PDK yang telah dikualifikasi. 2. Periksa aturan kelengkungan minimum dan jarak logam. 3. Jalankan DRC dan LVS sebelum pengiriman tape-out.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbagi biaya melalui program Multi-Project Wafer (MPW) memangkas ongkos prototipe riset dari ratusan ribu dolar menjadi pecahan kecil untuk area tipikal 5×5 mm². Latihan: identifikasi tiga aturan DRC khas fotonik yang tidak ada di CMOS murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi kontrak atau perlindungan kekayaan intelektual dengan foundry.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar operasional praktis dari teori desain Bab 1–9.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jalur logam listrik terlalu dekat ke inti pandu gelombang silikon sehingga memicu rugi serapan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan compact dan simulasi sirkuit fotonik–elektronik bersama</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan simulasi FDTD/EME penuh menjadi model matriks-S untuk simulasi sirkuit sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model compact berbasis matriks hamburan dan mengintegrasikannya dengan SPICE.</p>
  <h4>Poin bahasan</h4><p>Model compact mempercepat simulasi jutaan kali dibanding FDTD penuh sehingga transceiver kompleks dengan driver CMOS dapat disimulasikan bersama (co-simulation) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks S(ω); Verilog-A; responsivitas impuls h(t); passivity &amp; causality.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: b = S(ω)a. Prosedur: 1. Ekstrak parameter S dari simulasi FDTD atau hasil ukur. 2. Periksa sifat pasif dan kausalitas model. 3. Sambungkan ke skematik TIA/driver di lingkungan EDA.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi FDTD 3D untuk satu MMI dapat memakan waktu beberapa menit, sedangkan evaluasi matriks-S untuk 100 komponen terhubung selesai dalam kurang dari satu detik. Latihan: sebutkan risiko jika model S melanggar prinsip kausalitas pada simulasi domain waktu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan lisensi perangkat lunak EDA komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori elektromagnetik dengan praktik perancangan transceiver Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model tanpa data variasi suhu saat mensimulasikan diagram mata transceiver.</p>
  </details>
  <details>
  <summary><h3>D. Struktur uji (test structures) dan metode ekstraksi parameter cut-back</h3></summary>
  <p><strong>Catatan:</strong> Desain pola uji khusus untuk memisahkan rugi kopling dari rugi propagasi dan rugi belokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai rugi propagasi α (dB/cm) secara akurat menggunakan metode regresi cut-back.</p>
  <h4>Poin bahasan</h4><p>Rangkaian pandu gelombang dengan panjang bertingkat L₁, L₂, ..., L_k memungkinkan ekstraksi kemiringan rugi propagasi tanpa dipengaruhi variasi grating coupler [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>IL_tot(L) = IL_GC + α·L; R² (koefisien determinasi); IL_belok (dB/90°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: α = (IL_2 − IL_1) / (L_2 − L_1). Prosedur: 1. Ukur transmisi spektral pada minimal 4 panjang berbeda. 2. Lakukan regresi linier terhadap panjang L. 3. Periksa R² untuk mendeteksi anomali kopling.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika empat spiral sepanjang 0,5; 1,0; 2,0; dan 4,0 cm menunjukkan rugi 10,8; 11,6; 13,2; dan 16,4 dB, kemiringan memberikan α = 1,6 dB/cm dan rugi pasangan GC sekitar 10,0 dB. Latihan: hitung ulang jika satu titik rusak dan beri evaluasi R².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pencitraan cacat dengan mikroskop elektron transmisi (TEM).</p>
  <h4>Keterkaitan</h4><p>Memberikan basis data empiris untuk umpan balik model Bab 16C dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rugi propagasi dari satu panjang pandu gelombang tunggal tanpa mengisolasi rugi kopling.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian otomatis tingkat wafer (Wafer-Scale Testing) dan KGD</h3></summary>
  <p><strong>Catatan:</strong> Penyaringan chip bagus yang diketahui (Known Good Die) sebelum proses pengemasan mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak pad RF/DC dan array grating coupler agar kompatibel dengan probe otomatis.</p>
  <h4>Poin bahasan</h4><p>Pengujian massal di wafer memakai probe optik tetap 127/250 μm dan kartu probe RF untuk membuang die cacat sebelum biaya pengemasan CPO/3D meningkat [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>UPH (Units Per Hour); waktu alignment (s); pitch array serat (μm); yield_die (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Biaya_die_akhir = (C_wafer / Y_w + C_uji) + C_paket / Y_pkg. Prosedur: 1. Standarisasi pitch GC dan pad DC/RF. 2. Gunakan loop alignment aktif otomatis. 3. Tandai peta wafer (wafer map) untuk die gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila biaya pengemasan mencakup 70% total biaya modul, menyaring 15% die cacat di tingkat wafer sebelum dikemas memberikan penghematan biaya produksi yang masif. Latihan: jelaskan mengapa struktur loopback internal penting pada uji wafer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logistik pabrik perakitan dan uji burn-in jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pengemasan Bab 10 menuju pengendalian mutu produksi.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan grating coupler pada lokasi acak di chip sehingga memperlambat atau memblokir pengujian wafer otomatis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Integrasi Heterogen Lanjutan: TFLN, BTO, dan Material Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas kinerja efek plasma-dispersion silikon murni dan bagaimana platform heterogen seperti Thin-Film Lithium Niobate (TFLN), Barium Titanate (BTO), dan material perubahan fasa memperluas kemampuan chip.</p>
  <details>
  <summary><h3>A. Batas fisik efek plasma-dispersion silikon versus efek Pockels linier</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan kecepatan, rugi sisipan, linearitas, dan efisiensi tegangan-panjang (V_π·L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa modulator silikon menghadapi batas dasar pada laju simbol di atas 200 GBaud.</p>
  <h4>Poin bahasan</h4><p>Modulator silikon berbasis pembawa bebas dibatasi waktu RC, mobilisasi pembawa, dan serapan FCA inheren; efek Pockels linier murni (χ⁽²⁾) bebas FCA [S-2][S-3][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Δn_Pockels = −½ n³ r_eff E; r₃₃(LN) ≈ 30 pm/V; V_π·L (V·cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: V_π·L = (λ·g) / (n³·r_eff·Γ_opt). Prosedur: 1. Evaluasi indeks bias dan koefisien elektro-optik r_eff. 2. Bandingkan lebar pita 3 dB akibat kesesuaian kecepatan fasa RF–optik. 3. Bandingkan rugi sisipan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada modulator TFLN, nilai r₃₃ sekitar 30 pm/V menghasilkan modulasi linier murni dengan lebar pita melampaui 100 GHz dan V_π·L ≈ 1,5–2,5 V·cm tanpa rugi pembawa bebas tambahan. Latihan: hitung rasio Δn untuk E = 5 V/μm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pertumbuhan kristal tunggal Czochralski secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memberikan solusi atas keterbatasan modulator silikon Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira silikon kristalin massal memiliki efek Pockels orde pertama alami meski simetrinya sentrosimetris.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Thin-Film Lithium Niobate (TFLN) dengan silikon dan Si₃N₄</h3></summary>
  <p><strong>Catatan:</strong> Teknik pengikatan wafer (wafer bonding) dan pemandu gelombang hibrid supermode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan transfer mode optik adiabatik dari pandu gelombang silikon/Si₃N₄ ke lapisan TFLN.</p>
  <h4>Poin bahasan</h4><p>Silikon atau Si₃N₄ menangani perutean pasif padat, sedangkan lapisan TFLN di atasnya menangani modulasi Pockels berkecepatan tinggi melalui transisi meruncing [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>n_LN ≈ 2,21; η_transisi (%); t_LN (300–600 nm); Δn_mismatch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_taper memastikan kopling adiabatik  lebih dari 98%. Prosedur: 1. Rancang profil lebar meruncing pada Si/Si₃N₄. 2. Pastikan rugi transisi antar-lapisan di bawah 0,2 dB. 3. Cocokkan indeks grup gelombang RF dan optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur transisi meruncing sepanjang 50–100 μm dapat mentransfer mode optik antara Si₃N₄ dan lapisan tipis TFLN dengan efisiensi lebih dari 95%. Latihan: jelaskan keunggulan Si₃N₄ dibanding Si sebagai mitra TFLN pada daya tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isu kontaminasi ion litium pada lini CMOS murni secara administratif.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi platform komplementer Si₃N₄ Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Merancang elektroda RF terlalu rapat pada TFLN sehingga timbul rugi konduktor yang membatasi lebar pita.</p>
  </details>
  <details>
  <summary><h3>C. Barium Titanate (BTO) sebagai material elektro-optik ultra-tinggi</h3></summary>
  <p><strong>Catatan:</strong> Potensi koefisien Pockels BTO yang melampaui 100–900 pm/V untuk modulator kriogenik dan ultra-kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kompromi antara konstanta elektro-optik raksasa BTO dan permitivitas dielektrik RF-nya.</p>
  <h4>Poin bahasan</h4><p>BTO epitaksi pada Si memiliki koefisien r_eff sangat besar, tetapi permitivitas relatif tinggi dan sifat domain feroelektrik menuntut rekayasa elektroda dan bias DC [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>r_eff(BTO)  lebih dari  100 pm/V; ε_r,RF; C_j (fF/μm); operasi 4 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: τ_RC = R·C(ε_r). Prosedur: 1. Bandingkan pengurangan V_π·L akibat r_eff tinggi. 2. Evaluasi kenaikan kapasitansi RC akibat ε_r. 3. Uji kestabilan bias pada suhu ruang dan kriogenik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r_eff sekitar 300 pm/V, modulator BTO dapat menekan panjang piranti hingga sub-milimeter dengan V_π·L mendekati 0,2 V·cm. Latihan: analisis bagaimana ε_r tinggi memengaruhi pencocokan impedansi saluran transmisi 50 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aplikasi kapasitor keramik MLCC dari bahan BTO.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan platform modulator lanjut dengan aplikasi antarmuka kuantum kriogenik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sifat histeresis domain feroelektrik saat mengoperasikan modulator BTO tanpa kalibrasi bias.</p>
  </details>
  <details>
  <summary><h3>D. Material perubahan fasa (PCM) non-volatil untuk fotonik terprogram</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan GST dan GSST untuk menciptakan pemindah fasa tanpa konsumsi daya statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontras indeks bias antara fasa amorf dan kristalin serta daya tahan siklus tulis-hapus.</p>
  <h4>Poin bahasan</h4><p>Paduan chalcogenide seperti Ge₂Sb₂Te₅ (GST) atau Ge₂Sb₂Se₄Te₁ (GSST) berubah indeks bias secara drastis saat dipanaskan pulsa listrik atau optik dan mempertahankan keadaannya tanpa daya [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Δn_PCM ≈ 1–3; κ_loss (dB/μm); siklus ketahanan; P_switch (mW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δφ = (2π/λ)·Δn_eff·L_PCM. Prosedur: 1. Bandingkan figur kualitas Δn/κ antara GST dan GSST. 2. Hitung panjang sel untuk pergeseran π. 3. Evaluasi energi pulsa set/reset.</p>
  <h4>Contoh &amp; latihan</h4><p>GSST menawarkan rugi absorpsi jauh lebih rendah di pita telekomunikasi 1.550 nm dibanding GST klasik, memungkinkan sakelar non-volatil dengan rugi sisipan di bawah 1 dB. Latihan: sebutkan dua keunggulan dan satu kendala utama PCM dibanding pemanas termo-optik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas memori elektronik PCM non-volatil seperti 3D XPoint.</p>
  <h4>Keterkaitan</h4><p>Menawarkan alternatif nol-daya-statis bagi matriks sakelar Bab 13 dan bobot MVM Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh material PCM cocok untuk modulasi kecepatan GHz padahal siklus termalnya terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Material 2D (graphene) dan polimer elektro-optik terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan ceruk aplikasi graphene sebagai modulator/detektor pita ultra-lebar dan polimer EO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan integrasi back-end-of-line (BEOL) dengan tantangan keandalan jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Graphene memberikan absorpsi merata lintas panjang gelombang dan mobilitas pembawa tinggi; polimer EO menawarkan V_π·L rendah tetapi rentan degradasi suhu tinggi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Absorpsi lapisan tunggal ≈ 2,3%; μ_carrier; T_g (suhu transisi kaca polimer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: IL_graphene ∝ ∫ |E_∥|² dx. Prosedur: 1. Tentukan posisi graphene terhadap medan listrik tangensial maksimum. 2. Evaluasi batas suhu pemrosesan BEOL. 3. Bandingkan terhadap standar keandalan Telcordia.</p>
  <h4>Contoh &amp; latihan</h4><p>Penempatan dua lapis graphene terisolasi dielektrik tipis di atas pandu gelombang Si memungkinkan modulator elektro-absorpsi kompak dengan pita lebar melampaui 50 GHz. Latihan: jelaskan mengapa polimer EO menuntut pengemasan kedap udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika kuantum tingkat lanjut dari kerucut Dirac graphene.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum material heterogen sebelum melangkah ke evaluasi ketidakpastian Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proses pemindahan graphene skala kecil siap langsung masuk ke lini produksi wafer 300 mm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Ketidakpastian, Pengukuran, dan Validasi Model Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metodologi karakterisasi eksperimental sirkuit fotonik terpadu, pemodelan ketidakpastian pengukuran sesuai standar GUM, serta validasi silang antara simulasi dan data laboratorium.</p>
  <details>
  <summary><h3>A. Arsitektur meja uji optik: sumber laser tunable, pengontrol polarisasi, dan detektor</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan instrumen laboratorium untuk pengukuran transmisi spektral beresolusi pikometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur kalibrasi awal untuk menghilangkan respon spektral sistem uji.</p>
  <h4>Poin bahasan</h4><p>Sumber TLS (Tunable Laser Source), pengontrol polarisasi (PC), dan power meter tersinkronisasi dipakai untuk memindai respon spektral komponen pasif maupun resonansi [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi Δλ (pm); rentang dinamis (dB); extinction ratio polarisasi (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: T_DUT(λ) = P_DUT(λ) − P_ref(λ) [dB]. Prosedur: 1. Lakukan sapuan referensi (through-waveguide) tanpa DUT. 2. Optimalkan polarisasi TE/TM pada puncak transmisi. 3. Rekam sapuan resolusi halus di sekitar resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rentang dinamis instrumen 70 dB dan noise floor −80 dBm, pengukuran pita tolak filter hingga 45 dB dapat dilakukan dengan margin keamanan 25 dB. Latihan: jelaskan dampak sapuan TLS terlalu cepat terhadap distorsi puncak resonator ber-Q tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengujian getaran mekanis optik besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan metodologis pengukuran untuk seluruh klaim kinerja Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bentuk spektrum resonansi tanpa melakukan pengurangan respon spektral grating coupler referensi.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi responsivitas dan lebar pita modulator/detektor dengan VNA</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran parameter elektro-optik S₂₁ dan S₁₁ hingga frekuensi di atas 67 GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan de-embedding kabel RF dan probe agar kurva lebar pita 3 dB mencerminkan piranti murni.</p>
  <h4>Poin bahasan</h4><p>Vector Network Analyzer (VNA) mengukur respon frekuensi modulator menggunakan detektor referensi terkalibrasi, sementara kalibrasi SOLT/LRRM menyingkirkan rugi kabel dan probe [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>f_3dB,EO (GHz); S₂₁(f); S₁₁(f); standar kalibrasi SOLT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: S₂₁,DUT = S₂₁,ukur − S₂₁,PD_ref − S₂₁,kabel. Prosedur: 1. Kalibrasi probe RF pada substrat standar. 2. Rekam S₂₁ dan pantulan S₁₁. 3. Ekstrak frekuensi saat amplitudo turun 3 dB dari nilai frekuensi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kabel RF menyumbang rugi 3,5 dB pada 50 GHz dan tidak dide-embed, lebar pita modulator terukur akan tampak jauh lebih rendah daripada performa intrinsiknya. Latihan: sebutkan perbedaan antara kurva drop 3 dB optik dan 3 dB elektrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain PCB papan uji kecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi parameter lebar pita modulator Bab 6 dan detektor Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan definisi lebar pita 3 dB elektrik (20·log10) dengan 3 dB optik (10·log10).</p>
  </details>
  <details>
  <summary><h3>C. Anggaran ketidakpastian pengukuran sesuai pedoman GUM</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan ketidakpastian tipe A (statistik) dan tipe B (sistematik) pada hasil ukur optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketidakpastian gabungan u_c dan ketidakpastian diperluas U = k·u_c (k = 2).</p>
  <h4>Poin bahasan</h4><p>Fluktuasi daya laser, pengulangan kontak serat, ketidakpastian panjang gelombang TLS, dan resolusi power meter digabung secara kuadratur menurut pedoman JCGM/GUM [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>u_A = s/√n; u_B = a/√3; u_c = √(u_A² + u_B²); U = k·u_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: u_c² = Σ (∂f/∂x_i)² u(x_i)². Prosedur: 1. Identifikasi seluruh sumber galat pengukuran. 2. Kuantifikasi deviasi baku tipe A dan batas tipe B. 3. Hitung U pada tingkat kepercayaan ~95% (k = 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila pengukuran rugi propagasi memiliki u_A = 0,08 dB/cm dan u_B = 0,06 dB/cm, diperoleh u_c = 0,10 dB/cm sehingga hasil dilaporkan sebagai α ± 0,20 dB/cm (k = 2). Latihan: tentukan sumber dominan bila u_A diperkecil dengan mengulang ukur 16 kali.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi statistik metrologi laboratorium tersertifikasi ISO/IEC 17025 secara administratif.</p>
  <h4>Keterkaitan</h4><p>Menjaga standar kejujuran ilmiah dan pelaporan angka pada riset fisika.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka presisi lima desimal padahal ketidakpastian pengulangan kopling serat mencapai 0,3 dB.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang antara simulasi numerik (FDTD/EME) dan data eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Teknik rekonsiliasi selisih antara kurva prediksi dan pengukuran akibat dispersi material atau bias fabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan studi konvergensi mesh dan ekstraksi parameter geometri aktual sebelum menyalahkan model.</p>
  <h4>Poin bahasan</h4><p>Selisih antara simulasi dan eksperimen sering berasal dari ukuran dinding samping miring (sidewall angle 85°–88°), kekasaran permukaan, atau indeks bias film deposisi [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>RMSE; Δn_g; sudut dinding samping θ_sw; resolusi mesh (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: RMSE = √(Σ (y_sim − y_exp)² / M). Prosedur: 1. Jalankan uji konvergensi grid simulasi. 2. Perbarui geometri model berdasarkan SEM aktual. 3. Kalibrasi ulang tabel indeks bias film.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyimpangan sudut dinding samping sebesar 4° pada pandu gelombang 500×220 nm dapat mengubah rasio kopling directional coupler hingga 8–12% dibanding model persegi panjang ideal. Latihan: sebutkan data SEM minimum yang diperlukan untuk koreksi model.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan inverse-design berbasis adjoint secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus umpan balik desain–fabrikasi–ukur dari Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke penyesuaian parameter fitting tidak fisis tanpa memeriksa ukuran geometri chip di bawah SEM.</p>
  </details>
  <details>
  <summary><h3>E. Reprodusibilitas data, dokumentasi metadata, dan arsip laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Praktik standar penyimpanan data mentah spektral, kondisi suhu ruang, dan identitas wafer/die.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun skema pencatatan metadata yang menjamin eksperimen dapat diulang pihak ketiga.</p>
  <h4>Poin bahasan</h4><p>Data spektral tanpa catatan polarisasi, suhu chuck, seri alat, dan skema referensi sulit divalidasi atau dipakai membangun model compact terpercaya [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>JSON/HDF5 metadata; ID wafer/retikel/die; T_chuck (°C); timestamp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Checklist kelengkapan metadata ≥ 100%. Prosedur: 1. Simpan berkas mentah tanpa kompresi merusak. 2. Catat lokasi koordinat die dan suhu tahap uji. 3. Tautkan skrip analisis beserta versinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan data ukur dalam format HDF5 bersama berkas JSON berisi konfigurasi TLS, posisi probe, dan nomor lot wafer memungkinkan regresi cepat saat analisis kegagalan beberapa bulan kemudian. Latihan: buat daftar 6 kolom metadata wajib.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata kelola basis data perusahaan manufaktur besar.</p>
  <h4>Keterkaitan</h4><p>Memastikan mutu ilmiah hasil riset sebelum dirangkum pada sintesis Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hanya gambar tangkapan layar grafik tanpa data numerik mentah atau kondisi kalibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Arsitektur Sistem Lanjut dan Studi Kasus Integrasi Penuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis konsep piranti hingga pengemasan melalui tiga studi kasus sistem nyata: transceiver hiperskala, akselerator komputasi AI optik, dan sensor terpadu kompak.</p>
  <details>
  <summary><h3>A. Studi kasus 1: perancangan menyeluruh modul 800G-DR8 berbasis SOI</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan anggaran rugi, anggaran daya, skema laser CW, kontrol termal, dan pengemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun spesifikasi teknis lengkap dari tingkat pandu gelombang hingga konektor MPO-16.</p>
  <h4>Poin bahasan</h4><p>Delapan jalur 100 Gbps PAM4 pita O (1.310 nm) pada satu die silikon fotonik terpadu dengan dua laser CW eksternal terbagi 1×4 dan driver/TIA flip-chip [S-1][S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_modul_max ≤ 16 W; IL_total; BER pre-FEC ≤ 2,4×10⁻⁴; jarak 500 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_total = P_laser + P_PIC + P_EIC + P_DSP. Prosedur: 1. Tentukan daya optik laser per blok 4 jalur. 2. Evaluasi rugi setiap komponen pasif/aktif. 3. Verifikasi kecukupan margin suhu 0–70 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan budget 16 W total (2 W/100G), alokasi realistis adalah ~8 W untuk DSP, ~4 W untuk laser (termasuk WPE), ~2,5 W untuk driver/TIA, dan ~1,5 W untuk heater kontrol fasa. Latihan: hitung penghematan jika DSP diganti LPO.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun gambar mekanis penutup modul QSFP-DD/OSFP secara detail.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali materi Bab 3, 6, 7, 10, dan 12 dalam satu sistem terpadu.</p>
  <h4>Kesalahan umum</h4><p>Merancang tiap komponen secara terpisah hingga memicu konflik ruang fisik pad RF dan jalur serat.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: akselerator inferensi optik berbasis jejaring MZI 16×16</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara kerapatan komponen, disipasi panas heater, dan konversi ADC/DAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai performa puncak TOPS/W serta tantangan penskalaan matriks dari 16×16 ke 64×64.</p>
  <h4>Poin bahasan</h4><p>Jaringan Clements 16×16 memerlukan 120 MZI; apabila tiap pemindah fasa mengonsumsi rata-rata 10 mW, daya statis termal sudah mencapai 2,4 W hanya untuk menahan bobot [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>N_MZI = 120; P_statis (W); TOPS/W; T_chip_rise (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_MZI_array = 2·N_MZI·P_avg_ps. Prosedur: 1. Hitung jumlah pemindah fasa untuk N×N. 2. Estimasi daya total dan kepadatan panas W/cm². 3. Evaluasi overhead daya ADC/DAC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 64, N_MZI melonjak menjadi 2.016 blok (lebih dari 40 W hanya untuk pemanas termo-optik), menunjukkan urgensi penggantian ke pemindah fasa non-volatil PCM atau aktuator MEMS. Latihan: hitung energi per MAC pada laju clock 10 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur compiler pembelajaran mesin untuk pemetaan lapisan model.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 13, 14, dan 17 menjadi evaluasi rekayasa kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kinerja TOPS/W dari daya optik semata dengan mengabaikan overhead pemanas dan konverter digital.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: chip sensor gas CH₄ kompak untuk pemantauan emisi</h3></summary>
  <p><strong>Catatan:</strong> Integrasi sumber cahaya, pandu gelombang spiral, detektor terpadu, dan pemrosesan referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi panjang spiral optimum dan batas deteksi pada pita serapan inframerah.</p>
  <h4>Poin bahasan</h4><p>Pemantauan metana pada pita 1.653 nm (overtone) atau 3,3 μm (fundamental) memperlihatkan trade-off antara ketersediaan komponen telekomunikasi vs kuatnya serapan gas [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>α_CH4(3,3 μm) ≫ α_CH4(1,653 μm); L_opt; LOD (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_opt = 1 / α_prop. Prosedur: 1. Pilih panjang gelombang sesuai target LOD dan biaya laser. 2. Hitung panjang spiral optimum L_opt = 1/α_prop. 3. Tambahkan saluran referensi tertutup untuk kalibrasi drift.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rugi propagasi α_prop = 0,5 dB/cm (≈ 0,115 cm⁻¹), panjang spiral optimum secara teoritis sekitar 8,7 cm sebelum atenuasi waveguide meredam kenaikan sinyal serapan gas. Latihan: hitung L_opt jika rugi ditekan ke 0,1 dB/cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi keselamatan lingkungan industri migas (ATEX/IECEx).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan materi Bab 15 dengan analisis batas optimasi panjang interaksi.</p>
  <h4>Kesalahan umum</h4><p>Memanjangkan spiral melebihi batas L_opt sehingga sinyal optik habis terserap oleh pandu gelombang sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Analisis mode kegagalan (FMEA) pada sistem silikon fotonik terpadu</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi risiko kegagalan termal, delaminasi lem optik, pergeseran laser, dan kerusakan ESD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks RPN (Risk Priority Number) untuk memprioritaskan mitigasi desain.</p>
  <h4>Poin bahasan</h4><p>Kegagalan umum sistem fotonik meliputi degradasi perekat indeks optik akibat kelembapan, delaminasi bump solder, dan kerusakan elektrostatik (ESD) pada dioda Ge [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>RPN = Severity × Occurrence × Detection; ESD (HBM kV); MTTF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Prioritaskan mitigasi pada komponen dengan RPN tertinggi. Prosedur: 1. Daftar mode kegagalan optik, elektrik, termal, mekanis. 2. Nilai S, O, dan D berdasarkan data foundry. 3. Terapkan mitigasi seperti enkapsulasi dan perlindungan ESD.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan dioda proteksi ESD pada jalur bias Ge-PD dan menggunakan perekat epoksi kelas otomotif/telekomunikasi memangkas risiko kegagalan lapangan secara signifikan. Latihan: identifikasi satu risiko kritis pada transisi chip-ke-serat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen audit mutu pabrik berstandar Telcordia GR-468.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian wafer Bab 16 dengan keandalan produk nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen optik pasif kebal terhadap kegagalan mekanis atau siklus suhu panjang.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis komparatif arsitektur: SOI murni, Si₃N₄, hibrid III-V, dan heterogen</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan pemilihan platform berdasarkan metrik rugi, kecepatan, integrasi laser, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan panduan pemilihan platform yang rasional bagi perancang sistem baru.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu platform yang unggul di semua metrik: SOI unggul pada integrasi padat dan biaya, Si₃N₄ pada rugi ultra-rendah, III-V pada sumber cahaya, dan TFLN/BTO pada modulasi ultra-cepat [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>IL (dB/cm); f_3dB (GHz); integrasi sumber; biaya MPW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Skor = Σ w_i·S_i. Prosedur: 1. Beri bobot metrik sesuai kebutuhan aplikasi. 2. Nilai tiap platform berdasarkan literatur primer. 3. Pilih platform hibrid bila satu material gagal memenuhi seluruh target.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk giroskop optik jarak panjang, Si₃N₄ mendominasi; untuk transceiver 800G hemat biaya, SOI+Ge tetap pilihan industri utama; untuk modulator di atas 200 GBaud, hibrid TFLN semakin dipilih. Latihan: susun tabel bobot untuk chip kuantum.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas proyeksi harga pasar komersial secara spekulatif.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan platform dari Bab 1–17 menuju peta jalan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memilih platform termahal untuk seluruh blok padahal sebagian besar jalur pasif cukup dilayani oleh Si₃N₄ atau SOI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Standarisasi, Ekosistem Foundry, dan Peta Jalan 2030+</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arah evolusi teknologi silikon fotonik menuju era 1,6T/3,2T, ekosistem terbuka, standarisasi industri (OIF, IEEE, IPSR), serta dampak rantai pasok global.</p>
  <details>
  <summary><h3>A. Evolusi standar interkoneksi optik: menuju 1,6T, 3,2T, dan Co-Packaged Optics</h3></summary>
  <p><strong>Catatan:</strong> Transisi laju jalur dari 100G menuju 200G/jalur dan 400G/jalur serta standar OIF CPO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tonggak standar komunikasi optik terhadap kendala daya dan kepadatan faceplate.</p>
  <h4>Poin bahasan</h4><p>Peningkatan kapasitas switch ASIC dari 51,2 Tbps menuju 102,4 Tbps dan lebih tinggi mendorong adopsi OIF 3,2T Co-Packaged Optics dan Optical I/O langsung ke soket prosesor [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju jalur (200G/400G PAM4/koheren); kapasitas switch (Tbps); kepadatan tepi (Tbps/mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kepadatan tepi D_edge = Kapasitas_total / Keliling_chip. Prosedur: 1. Bandingkan batas listrik SerDes tembaga 224G. 2. Hitung ruang tepi yang dibutuhkan array serat. 3. Pilih arsitektur pluggable, LPO, atau CPO.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan kapasitas ASIC ke 102,4 Tbps dengan modul pluggable konvensional akan menghabiskan lebih dari separuh daya sistem hanya untuk mengatasi atenuasi jalur tembaga PCB. Latihan: jelaskan peran laser eksternal (ELSFP) pada standar OIF CPO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prediksi harga saham perusahaan semikonduktor atau vendor peralatan.</p>
  <h4>Keterkaitan</h4><p>Menyambung studi kasus transceiver Bab 19 ke arah peta jalan jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CPO akan langsung menggantikan seluruh modul pluggable tanpa masa transisi bertahap.</p>
  </details>
  <details>
  <summary><h3>B. Konvergensi fotonik dan elektronik melalui kemasan 2.5D/3D (UCIe-Optical)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan standar die-to-die antar-chiplet untuk menyatukan prosesor, memori HBM, dan mesin optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan arsitektur chiplet fotonik dalam mengatasi batas ukuran retikel.</p>
  <h4>Poin bahasan</h4><p>Standar interkoneksi chiplet seperti UCIe memungkinkan mesin optik silikon fotonik dipasang sebagai chiplet terpisah di samping XPU atau memori menggunakan interposer silikon/organik [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Bandwidth/mm; latensi die-to-die (ns); efisiensi energi (pJ/bit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas_chiplet = D_shoreline × L_tepi. Prosedur: 1. Tentukan lebar pantai (shoreline) chiplet optik. 2. Hitung kerapatan bump hybrid bonding. 3. Verifikasi manajemen termal antarmuka 3D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan chiplet memisahkan proses node CMOS mutakhir (3 nm/2 nm) untuk logika dari proses fotonik matang (45 nm/90 nm) sehingga mengoptimalkan yield dan biaya. Latihan: jelaskan mengapa fabrikasi fotonik tidak selalu membutuhkan node litografi terkecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi protokol lapisan transaksi PCIe/CXL secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Memperluas arsitektur CPO Bab 10 ke era ekosistem chiplet multi-vendor.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh sirkuit optik dan logika digital optimal jika dicetak dalam satu die monolitik raksasa.</p>
  </details>
  <details>
  <summary><h3>C. Ekosistem terbuka, interoperabilitas PDK, dan standar pengemasan</h3></summary>
  <p><strong>Catatan:</strong> Peran konsorsium industri dalam menyatukan antarmuka optik, listrik, dan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi hambatan interoperabilitas yang masih menghambat adopsi massal fotonik.</p>
  <h4>Poin bahasan</h4><p>Upaya konsorsium seperti AIM Photonics, JePPIX, dan IPSR mendorong standarisasi aturan PDK terbuka, pitch array serat, serta metode pengujian otomatis lintas foundry [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch serat (127/250 μm); format layout (GDSII/OASIS); openPDK.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kesiapan interoperabilitas dinilai dari kepatuhan antarmuka mekanis, optik, dan termal. Prosedur: 1. Periksa kompatibilitas modul uji antar-foundry. 2. Dokumentasikan batasan proses proprietary. 3. Pilih mitra OSAT yang mendukung standar terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa standar kemasan dan pitch array serat yang seragam, setiap proyek silikon fotonik harus menanggung biaya rekayasa ulang pengemasan non-berulang (NRE) yang sangat tinggi. Latihan: sebutkan dua keuntungan utama PDK terbuka bagi peneliti universitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi perdagangan internasional atau kebijakan tarif semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan PDK Bab 16 dari sudut pandang ekosistem global.</p>
  <h4>Kesalahan umum</h4><p>Memilih desain khusus non-standar yang mengunci produk pada satu vendor kemasan tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Keberlanjutan lingkungan dan jejak karbon manufaktur fotonik</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan konsumsi energi operasional pusat data versus energi produksi wafer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penghematan emisi operasional interkoneksi optik terhadap jejak manufaktur semikonduktor.</p>
  <h4>Poin bahasan</h4><p>Pengurangan daya interkoneksi di pusat data skala gigawatt dapat memangkas emisi karbon operasional secara nyata, tetapi manufaktur wafer membutuhkan air ultra-murni dan gas proses khusus [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>PUE (Power Usage Effectiveness); E_ops vs E_embodied; penghematan TWh/tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: E_total = E_embodied + (P_ops × PUE × t_pakai). Prosedur: 1. Hitung daya operasional yang dihemat per tautan. 2. Kalikan dengan PUE dan masa pakai 5 tahun. 3. Bandingkan dengan emisi produksi chip.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila penggantian tautan tembaga/retimed ke interkoneksi optik hemat energi memangkas 5 W per port di pusat data PUE 1,2, selama 5 tahun satu port saja menghemat sekitar 263 kWh energi listrik. Latihan: hitung untuk 100.000 port.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas audit daur ulang limbah elektronik e-waste tingkat negara.</p>
  <h4>Keterkaitan</h4><p>Menambahkan perspektif keberlanjutan pada analisis energi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menilai teknologi sebagai ramah lingkungan semata-mata dari konsumsi watt chip tanpa memperhitungkan PUE dan energi tertanam.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan teknologi 2030+: tantangan terbuka dan peluang riset</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman persoalan fisika dan rekayasa yang belum terselesaikan hingga dekade mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan prioritas riset strategis di bidang sumber cahaya, pengemasan, dan platform kuantum.</p>
  <h4>Poin bahasan</h4><p>Tantangan utama 2030+ meliputi epitaksi langsung laser III-V reliabel pada wafer Si 300 mm, stabilisasi termal nol-daya untuk jutaan komponen, serta pengemasan optik otomatis skala masal [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>TRL (Technology Readiness Level); WPE laser; IL_total; daya/bit  kurang dari  1 pJ/bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Evaluasi kesenjangan = Target_2030 − Capaian_saat_ini. Prosedur: 1. Kelompokkan tantangan berdasarkan TRL 1–9. 2. Bedakan hambatan fisika dasar dari hambatan biaya manufaktur. 3. Tetapkan indikator kuantitatif keberhasilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Membandingkan capaian komersial transceiver ~3–5 pJ/bit dengan batas fisika ideal  kurang dari 1 pJ/bit menyoroti bahwa inovasi terbesar dekade depan berada pada ko-desain optik–elektronik–termal dan integrasi laser hemat daya. Latihan: pilih satu tantangan terbuka dan usulkan eksperimen pembuktian konsep.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat ramalan tanggal komersialisasi pasti untuk teknologi TRL rendah.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan buku dengan mengarahkan pembaca menuju sintesis akhir Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan demonstrasi laboratorium tunggal pada kondisi ideal dengan kesiapan produksi massal (TRL 9).</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Glosarium Teknis, Panduan Rujukan, dan Latihan Integratif</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menghimpun referensi istilah kunci silikon fotonik, tabel parameter fisis standar untuk perhitungan cepat, daftar pustaka primer lengkap, serta latihan integratif lintas bab.</p>
  <details>
  <summary><h3>A. Tabel parameter fisis standar silikon, SiO₂, Si₃N₄, dan germanium</h3></summary>
  <p><strong>Catatan:</strong> Rujukan cepat konstanta optik, termal, dan elektronik pada panjang gelombang 1.310 nm dan 1.550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel konstanta fisis yang konsisten dalam seluruh derivasi dan latihan desain.</p>
  <h4>Poin bahasan</h4><p>Nilai indeks bias n, indeks grup n_g, koefisien termo-optik dn/dT, celah pita E_g, dan koefisien non-linier n₂/β_TPA untuk material utama SOI [S-1][S-2][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>n_Si(1550) ≈ 3,476; n_SiO2 ≈ 1,444; n_Si3N4 ≈ 1,996; dn/dT_Si ≈ 1,86×10⁻⁴ K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δn(T) = (dn/dT)·ΔT. Prosedur: 1. Pilih baris material dan panjang gelombang yang tepat. 2. Pastikan satuan SI konsisten. 3. Catat ketergantungan suhu dan kristalografi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1.550 nm, kontras indeks Si/SiO₂ adalah 2,032 (lebih tinggi dari Si₃N₄/SiO₂ sebesar 0,552), menjelaskan mengapa radius belok minimum Si jauh lebih kecil. Latihan: hitung deviasi n_Si bila suhu naik 50 K dari 300 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan lembar data spesifik deposisi dari masing-masing foundry.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan tunggal yang konsisten dengan notasi Bab 1–20.</p>
  <h4>Kesalahan umum</h4><p>Mencampur indeks bias fasa (n_eff) dengan indeks bias grup (n_g) saat menghitung FSR atau dispersi.</p>
  </details>
  <details>
  <summary><h3>B. Indeks rumus inti dan konversi satuan dalam fotonik terpadu</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi persamaan paling sering dipakai beserta jembatan satuan dB, dBm, nm, dan GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan konversi cepat dan benar antara satuan linier dan logaritmik serta panjang gelombang–frekuensi.</p>
  <h4>Poin bahasan</h4><p>Konversi dB ke persen rugi, dBm ke mW, Δλ ke Δf (c/λ²·Δλ), serta faktor konversi eV ke μm (1,24/E_g) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Δf ≈ (c/λ²)·Δλ; P(dBm) = 10·log10(P[mW]); λ[μm] = 1,2398 / E[eV].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: 3 dB ≈ faktor 2×; 0,1 dB ≈ 2,3% rugi. Prosedur: 1. Pastikan besaran daya vs amplitudo medan (10·log10 vs 20·log10). 2. Periksa panjang gelombang acuan sebelum konversi Δλ ke Δf. 3. Verifikasi tanda positif/negatif rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1.550 nm, spasi spektral Δλ = 0,8 nm setara dengan Δf ≈ 100 GHz; pada 1.310 nm, 0,8 nm setara dengan ~140 GHz. Latihan: konversikan daya +3,5 dBm ke mW dan rugi 0,25 dB ke efisiensi transmisi persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulus vektor elektromagnetik tensor penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengerjaan seluruh latihan numerik pada Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor 1,24 untuk λ dalam nanometer alih-alih mikrometer.</p>
  </details>
  <details>
  <summary><h3>C. Daftar istilah kunci dan padanan Bahasa Indonesia baku</h3></summary>
  <p><strong>Catatan:</strong> Glosarium ringkas istilah teknis silikon fotonik untuk konsistensi terminologi penulisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan istilah serapan dan asli Inggris agar mudah dirujuk mahasiswa dan praktisi.</p>
  <h4>Poin bahasan</h4><p>Pasangan istilah penting seperti pandu gelombang (waveguide), pengarah fasa (phase shifter), rugi sisipan (insertion loss), indeks grup (group index), dan pemisah polarisasi [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>PIC; SOI; MZI; MRR; FBG; CPO; PDK; TPA; FCA; WPE; ENOB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Tidak ada rumus; prosedur editorial: 1. Gunakan padanan baku Indonesia saat pertama kali muncul. 2. Sertakan istilah Inggris dalam tanda kurung untuk keterlacakan literatur internasional. 3. Pertahankan singkatan baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Penulisan konsisten: 'pandu gelombang strip (strip waveguide)' dan 'efek sebaran plasma (plasma-dispersion effect)' menjaga keterbacaan akademik tanpa kehilangan ketepatan pencarian literatur. Latihan: verifikasi konsistensi lima istilah di seluruh draft.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kamus standar KBBI atau glosarium resmi IEEE.</p>
  <h4>Keterkaitan</h4><p>Menjamin keseragaman bahasa di seluruh 21 bab Blueprint ini.</p>
  <h4>Kesalahan umum</h4><p>Menerjemahkan singkatan baku industri seperti SOI atau MZI secara paksa hingga membingungkan pembaca.</p>
  </details>
  <details>
  <summary><h3>D. Latihan proyek integratif lintas bab: desain konsep chip optik lengkap</h3></summary>
  <p><strong>Catatan:</strong> Tugas desain akhir untuk menguji kemampuan sintesis mahasiswa dari fisika hingga pengemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang proposal arsitektur satu chip silikon fotonik lengkap lengkap dengan budget daya dan uji.</p>
  <h4>Poin bahasan</h4><p>Pilihan tiga skenario proyek: tautan 400G-DR4 pita O, biosensor MRR diferensial dual-saluran, atau matriks sakelar 4×4 termo-optik [S-1][S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Budget IL (dB); budget daya (mW/pJ per bit); daftar blok PDK; skema uji wafer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Verifikasi margin M_link ≥ 2 dB dan estimasi yield. Prosedur: 1. Pilih satu skenario dan tetapkan spesifikasi target. 2. Gambar diagram blok beserta ukuran kasar komponen. 3. Susun anggaran rugi, daya, dan rencana uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek matriks sakelar 4×4 Beneš (6 MZI), peserta wajib menghitung rugi jalur puncak, daya total P_π, crosstalk kumulatif, serta tata letak 8 grating coupler pada pitch 127 μm. Latihan: serahkan laporan 3 halaman beserta daftar referensi [S-1]–[S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak mensyaratkan biaya tape-out aktual ke foundry semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kompetensi analitis dan desain sistem dari seluruh bab buku.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan skema blok tanpa angka rugi sisipan, daya, atau verifikasi batas fisik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar pustaka primer dan panduan pendalaman lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan rujukan ilmiah terverifikasi yang menjadi tulang punggung seluruh klaim pada buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan daftar pustaka terstruktur untuk menelusuri artikel jurnal dan buku teks primer.</p>
  <h4>Poin bahasan</h4><p>Buku teks Chrostowski &amp; Hochberg (2015) [S-1], artikel fondasi Soref &amp; Bennett (1987) [S-2], tinjauan Reed et al. (2010) [S-3], analisis Miller (2009) [S-4], dan Handbook Vivien &amp; Pavesi (2013) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>DOI; ISBN; IEEE; Nature Photonics; Cambridge University Press; CRC Press.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Tidak ada rumus; prosedur verifikasi: 1. Cocokkan kode [S-x] di dalam teks terhadap daftar pustaka. 2. Pastikan DOI dan tautan penerbit aktif. 3. Utamakan sumber primer saat memeriksa persamaan atau angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi: persamaan koefisien plasma-dispersion silikon selalu ditelusuri kembali ke makalah klasik Soref &amp; Bennett (1987) [S-2], bukan dari ringkasan blog sekunder. Latihan: telusuri satu sitasi turunan di dalam Reed et al. (2010) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan daftar bacaan spekulatif yang belum diverifikasi keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Blueprint Buku 22 dengan keterlacakan sumber penuh.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan sumber di daftar pustaka yang tidak pernah dirujuk oleh satu pun subbab di dalam buku.</p>
  </details>
</details>
