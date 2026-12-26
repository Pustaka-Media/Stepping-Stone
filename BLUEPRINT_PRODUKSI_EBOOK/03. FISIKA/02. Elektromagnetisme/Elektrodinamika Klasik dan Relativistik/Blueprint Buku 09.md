<h1>Studi Kasus Elektrodinamika: Merancang Antena Transmitter</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
  <li><strong>Bidang:</strong> 03. FISIKA</li>
  <li><strong>Cabang:</strong> 02. Elektromagnetisme</li>
  <li><strong>Rumpun:</strong> Elektrodinamika Klasik dan Relativistik</li>
  <li><strong>Nomor Buku:</strong> Buku 09 (Baris 71, No 64 Master Tracker)</li>
  <li><strong>Judul:</strong> Studi Kasus Elektrodinamika: Merancang Antena Transmitter</li>
  <li><strong>Level Pembaca:</strong> Mahasiswa Fisika/Teknik tingkat lanjut (S1 akhir–S2 awal), perancang pemancar RF pemula, serta praktisi rekayasa elektromagnetika yang membutuhkan jembatan kuantitatif dari persamaan Maxwell ke antena nyata.</li>
  <li><strong>Prasyarat:</strong> Persamaan Maxwell dan gelombang bidang (Buku 01–02), potensial terlambat (Buku 03–04), dasar kalkulus vektor, bilangan kompleks, dan sistem satuan SI.</li>
  <li><strong>Konvensi Fasor:</strong> Buku ini menggunakan konvensi waktu-harmonik rekayasa <code>e<sup>+jωt</sup></code> (standar Balanis, Pozar, dan IEEE Std 145-2013), dengan pemetaan langsung <code>j ↔ −i</code> dari konvensi fisika <code>e<sup>−iωt</sup></code> pada Buku 01–08.</li>
  <li><strong>Status &amp; Struktur:</strong> 18 bab, 96 subbab (pola 5–5–6 berulang enam siklus), siap audit menyeluruh.</li>
</ul>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Studi integrasi yang menghubungkan hukum elektrodinamika klasik dengan perancangan fisika antena pemancar dipole resonan (λ/2): medan dekat–jauh, efek panjang gelombang, daya terpancar dan efisiensi konduktor, impedansi masukan (EMF terinduksi &amp; MoM), pencocokan saluran transmisi dan balun, efek tanah nyata, keselamatan radiasi RF (ICNIRP 2020, IEEE C95.1-2019, FCC OET 65), dua studi kasus kuantitatif lengkap (dipole siaran FM 100 MHz 1 kW dan dipole pita HF 14,1 MHz 100 W), verifikasi pengukuran (IEEE Std 149-2021), serta sintesis penutup cabang Elektrodinamika Klasik dan Relativistik. TIDAK membahas detail fabrikasi mekanik, instalasi menara lapangan, atau perakitan elektronik penguat daya (Bidang 04 KELISTRIKAN); TIDAK membahas taksonomi menyeluruh semua jenis antena (milik Buku 35 cabang Elektromagnetisme); serta TIDAK mengulang derivasi penuh tensor kovarian relativistik (milik Buku 07) maupun ekspansi multipol umum (milik Buku 06).</p>

<ol>
  <li>Bab 1: Peta Integrasi Studi Kasus &amp; Spesifikasi Fisika Antena Pemancar (5 subbab)</li>
  <li>Bab 2: Dari Persamaan Maxwell ke Potensial Terlambat Dipole Arus (5 subbab)</li>
  <li>Bab 3: Dipole Hertzian (Pendek Elektrik) &amp; Patokan Dasar Radiasi (6 subbab)</li>
  <li>Bab 4: Dipole Setengah Panjang Gelombang (λ/2): Distribusi Arus &amp; Faktor Resonansi (5 subbab)</li>
  <li>Bab 5: Medan Radiasi Jauh, Polarisasi, dan Pola Radiasi Dipole λ/2 (5 subbab)</li>
  <li>Bab 6: Efek Panjang Gelombang, Dipole Panjang (L melebihi λ/2), dan Batas Ruang Medan (6 subbab)</li>
  <li>Bab 7: Daya Terpancar, Resistansi Radiasi, dan Efisiensi Konduktor (5 subbab)</li>
  <li>Bab 8: Direktivitas, Gain, Area Efektif, dan Terminologi IEEE 145-2013 (5 subbab)</li>
  <li>Bab 9: Reaktansi Medan Dekat, Impedansi Diri (Metode EMF Terinduksi), &amp; Impedansi Masukan (6 subbab)</li>
  <li>Bab 10: Efek Ketebalan Kawat, Pemendekan End-Effect, &amp; Resonansi Nyata Dipole (5 subbab)</li>
  <li>Bab 11: Metode Momen (MoM) &amp; Solusi Numerik Kawat Tipis (Harrington 1993) (5 subbab)</li>
  <li>Bab 12: Saluran Transmisi, Koefisien Refleksi, VSWR, dan Pencocokan Impedansi (Pozar) (6 subbab)</li>
  <li>Bab 13: Balun, Transformator λ/4, Jaringan-L, dan Stabilitas Arus Common-Mode (5 subbab)</li>
  <li>Bab 14: Pengaruh Tanah Nyata, Tinggi Pemasangan, &amp; Teori Citra Fresnel (5 subbab)</li>
  <li>Bab 15: Keselamatan Radiasi RF: Standar ICNIRP 2020, IEEE C95.1-2019, &amp; FCC OET 65 (6 subbab)</li>
  <li>Bab 16: Studi Kasus I: Merancang Antena Pemancar Dipole Pita FM (100 MHz, 1 kW) (5 subbab)</li>
  <li>Bab 17: Studi Kasus II: Merancang Antena Pemancar Dipole Pita HF (14,1 MHz, 100 W) (5 subbab)</li>
  <li>Bab 18: Verifikasi Pengukuran (IEEE 149-2021) &amp; Sintesis Cabang Elektrodinamika (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Integrasi Studi Kasus &amp; Spesifikasi Fisika Antena Pemancar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi Buku 09 sebagai studi kasus penutup rumpun Elektrodinamika Klasik dan Relativistik, sekaligus menerjemahkan spesifikasi pemancar FM 100 MHz dan HF 14,1 MHz menjadi parameter elektrodinamika terukur.</p>
  <details>
  <summary><h3>A. Posisi Buku 09 dalam Rumpun Elektrodinamika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan perancangan antena pemancar dipole resonan sebagai sintesis praktis dari Buku 01 hingga Buku 08.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana potensial terlambat, radiasi multipol, dan konservasi momentum menyatu dalam pemodelan satu antena dipole pemancar.</p>
  <h4>Poin bahasan</h4><p>Peta ketergantungan Buku 01 (Maxwell) sampai Buku 08 (simulasi/sintesis); peran antena sebagai transduser energi terpandu ke gelombang ruang bebas; pembagian peran antara fisika radiasi (Bidang 03) dan rekayasa instalasi/fabrikasi (Bidang 04).</p>
  <h4>Definisi &amp; notasi</h4><p>Antena pemancar (IEEE Std 145-2013): struktur pasif linier resiprokal yang mengubah gelombang terpandu saluran transmisi menjadi gelombang elektromagnetik bebas; transduser medan; efisiensi radiasi e_cd.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai konversi: P_tx → P_in = P_tx(1 − |Γ|²) → P_rad = e_cd P_in → S(r,θ) = P_rad D(θ)/(4πr²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pemancar FM P_tx = 1.000 W dengan |Γ| = 0,1879 (tanpa pencocokan ke kabel 50 Ω) dan e_cd = 0,999, diperoleh P_in = 1.000(1 − 0,0353) = 964,7 W dan P_rad = 963,7 W (rugi pantul 35,3 W). Latihan: hitung P_rad bila pemancar yang sama dicocokkan hingga |Γ| = 0,05.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan alur fisis antena linier tunggal; tidak membahas rancang bangun menara, tata letak studio siaran, atau fabrikasi mekanik (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Merangkum prasyarat dari Buku 01–08 dan menetapkan spesifikasi acuan bagi Bab 16 (FM) dan Bab 17 (HF). <em>Sumber:</em> Balanis (2016, Bab 1); IEEE Std 145-2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap antena menciptakan energi sendiri, padahal antena hanya membentuk ulang arah dan impedansi energi dari pemancar.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Kerja: Pita Siaran FM (100 MHz) dan Pita HF (14,1 MHz)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan alasan fisika pemilihan dua pita studi kasus dengan skala panjang gelombang berbeda tujuh kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan panjang gelombang, ukuran fisik resonan, dan rezim propagasi dominan antara frekuensi 100 MHz dan 14,1 MHz.</p>
  <h4>Poin bahasan</h4><p>Hubungan f·λ = c; perbedaan dimensi fisik λ/2 pada 100 MHz (~1,5 m) dan 14,1 MHz (~10,6 m); gelombang ruang langsung (line-of-sight) pada VHF vs pantulan ionosfer pada HF; konsekuensi jarak medan jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>λ = c/f [m]; VHF (30–300 MHz); HF (3–30 MHz); c = 2,99792458 × 10⁸ m/s (definisi SI eksak).</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = c/f; L_res ≈ 0,95(λ/2) sebagai estimasi awal dipole setengah gelombang berkawat tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 100 MHz diperoleh λ = 2,998 m dan L_res ≈ 1,424 m; pada f = 14,1 MHz diperoleh λ = 21,262 m dan L_res ≈ 10,099 m (rasio panjang 7,09 kali). Latihan: hitung λ dan L_res untuk pemancar pita amatir 7,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Perambatan ionosfer (F2/E layer) dan redaman troposfer tidak dimodelkan secara rinci; dibatasi pada karakterisasi antena pemancar.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan dimensi awal bagi Bab 10 (efek end-effect), Bab 16 (studi FM), dan Bab 17 (studi HF). <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 1); Griffiths (2024, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan c = 3 × 10⁸ m/s tanpa mengecek dampaknya saat memotong elemen VHF hingga presisi milimeter.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi Spesifikasi Pemancar ke Parameter Medan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan lembar spesifikasi daya, impedansi saluran, dan bandwidth menjadi target matematis elektrodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar parameter target (Z_in, VSWR, D, e_cd, EIRP, BW, r_aman) beserta hubungan analitis satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Target impedansi saluran Z₀ = 50 Ω; ambang pantul VSWR ≤ 1,5 (RL ≥ 14 dB); bandwidth fraksional Δf/f₀; batas aman radiasi publik dan pekerja sebagai kendala desain aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Z₀ [Ω] impedansi karakteristik koaksial; VSWR tak-berdimensi; RL = −20 log₁₀|Γ| [dB]; EIRP = P_in G [W].</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ = (Z_in − Z₀)/(Z_in + Z₀); VSWR = (1 + |Γ|)/(1 − |Γ|); BW_fraksional = (f_atas − f_bawah)/f₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika spesifikasi mensyaratkan RL ≥ 14 dB, maka |Γ|_maks = 10^(−14/20) = 0,1995 dan VSWR_maks = (1 + 0,1995)/(1 − 0,1995) = 1,498 ≈ 1,50 (daya pantul ≤ 3,98%). Latihan: tentukan |Γ|_maks dan persentase daya pantul untuk target RL = 20 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distorsi modulasi non-linier penguat daya akhir (PA) atau manajemen panas pemancar.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontrak spesifikasi yang diverifikasi kembali pada Bab 12, Bab 16, Bab 17, dan Bab 18. <em>Sumber:</em> Pozar (2012, Bab 2); IEEE Std 145-2013.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan target VSWR = 1,0 di satu titik frekuensi dengan kinerja baik di seluruh pita kerja pemancar.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Fasor Waktu-Harmonik dan Tata Notasi SI</h3></summary>
  <p><strong>Catatan:</strong> Mengunci konvensi tanda eksponensial waktu agar seluruh rumus impedansi, fasor medan, dan potensial konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi persamaan Maxwell dan besaran impedansi antar konvensi fisika e^{−iωt} dan konvensi rekayasa e^{+jωt} tanpa kesalahan tanda.</p>
  <h4>Poin bahasan</h4><p>Penggunaan konvensi e^{+jωt} (standar literatur antena Balanis/Pozar/IEEE) pada seluruh buku ini; padanan ∂/∂t ↔ +jω; pemetaan j ↔ −i dari Buku 01–08; aturan nilai puncak vs RMS pada rapat daya Poynting.</p>
  <h4>Definisi &amp; notasi</h4><p>E(r,t) = Re[Ẽ(r) e^{+jωt}]; E_rms = |Ẽ|/√2; ω = 2πf [rad/s]; k = ω/c = 2π/λ [rad/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>∇ × Ẽ = −jωμ₀H̃; ∇ × H̃ = J̃ + jωε₀Ẽ; ⟨S⟩ = ½ Re[Ẽ × H̃*] (jika Ẽ, H̃ adalah amplitudo puncak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konvensi e^{+jωt}, induktansi L = 54,12 nH di 100 MHz memiliki reaktansi Z_L = +jωL = +j(2π×10⁸)(54,12×10⁻⁹) = +j34,00 Ω; sedangkan gelombang maju sepanjang +r berfasa e^{−jkr}. Latihan: ubah ekspresi A_z = C e^{i(kr−ωt)}/r dari konvensi fisika ke konvensi e^{+jωt}.</p>
  <h4>Batas Cakupan</h4><p>Dikhususkan bagi rezim keadaan tunak sinusoidal; analisis pulsa transien ultra-lebar pita memerlukan transformasi Fourier.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan tanda bagi seluruh derivasi Bab 2 hingga Bab 18. <em>Sumber:</em> Balanis (2016, Bab 2); Jackson (1999, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mencampur faktor ½ pada ⟨S⟩ = Re[E_rms × H_rms*] sehingga daya terpancar meleset tepat faktor dua.</p>
  </details>
  <details>
  <summary><h3>E. Alur Pemodelan Analitis–Numerik–Eksperimental</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan hierarki metode penyelesaian masalah antena dari perkiraan tangan hingga pengukuran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tingkat ketelitian model (dipole Hertzian, distribusi sinusoidal, MoM kawat tipis, pengukuran lapangan) sesuai kebutuhan akurasi.</p>
  <h4>Poin bahasan</h4><p>Empat lapis pemodelan: estimasi orde magnitudo (Bab 3), solusi analitis arus sinusoidal (Bab 4–9), koreksi numerik MoM (Bab 11), dan validasi VNA/lapangan (Bab 18); trade-off kompleksitas vs kesalahan prediksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Error relatif impedansi δZ = |Z_model − Z_ukur|/|Z_ukur|; rezim kawat tipis (a/λ ≪ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan desain: Spesifikasi → Analitis Awal → Koreksi Ketebalan &amp; Tanah → Pencocokan → Audit Aman RF → Validasi Ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole λ/2 di ruang bebas dengan a/λ = 0,002, model arus sinusoidal memprediksi R_in ≈ 73,1 Ω sedangkan model MoM memberi R_in ≈ 71,0 Ω (selisih relatif ~3%), cukup dekat untuk estimasi awal jaringan pencocokan. Latihan: identifikasi parameter mana (R_in atau X_in) yang paling sensitif terhadap asumsi arus sinusoidal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode FDTD atau FEM rongga 3D penuh (dibahas lintas buku komputasi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 2–10 dengan Bab 11 (MoM) dan Bab 18 (IEEE 149-2021). <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 3); Harrington (1993, Bab 1).</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan simulasi numerik tanpa memeriksa apakah model analitis memberikan orde magnitudo masuk akal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dari Persamaan Maxwell ke Potensial Terlambat Dipole Arus</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan kembali persamaan Maxwell waktu-harmonik ke dalam potensial vektor magnetik A dengan gauge Lorenz sebagai mesin hitung utama seluruh radiasi dipole.</p>
  <details>
  <summary><h3>A. Persamaan Maxwell Harmonik dan Syarat Batas Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sistem persamaan diferensial parsial bagi medan radiasi bebas di luar volume sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan empat persamaan Maxwell harmonik beserta syarat batas Sommerfeld di tak hingga.</p>
  <h4>Poin bahasan</h4><p>Persamaan Faraday dan Ampère–Maxwell dalam bentuk fasor di ruang bebas (ε₀, μ₀); persamaan kontinuitas muatan ∇·J̃ = −jωρ̃; syarat radiasi Sommerfeld agar gelombang hanya merambat keluar menuju r → ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>ε₀ = 8,8541878128 × 10⁻¹² F/m; μ₀ = 4π × 10⁻⁷ H/m; η₀ = √(μ₀/ε₀) = 376,7303 Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>lim_{r→∞} r(∇ × Ẽ + jk r̂ × Ẽ) = 0; ∇·J̃ = −jωρ̃.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelombang bidang keluar Ẽ = E₀(e^{−jkr}/r)θ̂, evaluasi syarat Sommerfeld menghasilkan ∇ × Ẽ ≈ −jk r̂ × Ẽ + O(r⁻²), sehingga limit r→∞ bernilai nol. Latihan: tunjukkan mengapa suku gelombang masuk e^{+jkr}/r melanggar syarat radiasi Sommerfeld.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada medium ruang bebas linier, homogen, dan isotropik tanpa sumber di tak hingga.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari Buku 01–02 dan mendasari penurunan persamaan Helmholtz potensial pada Bab 2B. <em>Sumber:</em> Jackson (1999, Bab 9); Balanis (2016, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan solusi gelombang masuk saat menurunkan fungsi Green ruang bebas tanpa alasan kausalitas.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Helmholtz Potensial Vektor pada Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan medan vektor menjadi persamaan gelombang skalar untuk tiap komponen potensial vektor magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan Helmholtz vektor untuk Ã dan menyatakan Ẽ serta H̃ hanya dari Ã.</p>
  <h4>Poin bahasan</h4><p>Definisi B̃ = ∇ × Ã; pemilihan gauge Lorenz ∇·Ã = −jωμ₀ε₀Ṽ; pemisahan Ṽ sehingga Ẽ dapat dihitung langsung dari ∇(∇·Ã) tanpa mencari integral muatan ρ̃ terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ã [T·m = Wb/m] potensial vektor magnetik; Ṽ [V] potensial skalar listrik; k² = ω²μ₀ε₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>(∇² + k²)Ã = −μ₀J̃; H̃ = (1/μ₀)(∇ × Ã); Ẽ = −jωÃ + (1/(jωμ₀ε₀))∇(∇·Ã).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 100 MHz, bilangan gelombang k = 2π(10⁸)/c = 2,0958 rad/m sehingga k² = 4,3926 m⁻²; di luar kawat (J̃ = 0), suku curl-curl mereduksi Ẽ = (1/jωε₀)(∇ × H̃). Latihan: buktikan identitas ∇·Ã = −jωμ₀ε₀Ṽ kompatibel dengan persamaan kontinuitas muatan.</p>
  <h4>Batas Cakupan</h4><p>Derivasi tidak mengulang perbandingan lintas gauge (Coulomb/Weyl) yang telah tuntas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teori potensial Buku 03 dan menyiapkan integral solusi terlambat pada Bab 2C. <em>Sumber:</em> Balanis (2016, Bab 3); Griffiths (2024, Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai Ẽ = −jωÃ saja di medan dekat sehingga suku gradien ∇(∇·Ã) yang dominan pada r ≪ λ hilang.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Green Ruang Bebas dan Solusi Potensial Terlambat</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan Helmholtz via superposisi gelombang bola kausal yang keluar dari elemen arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan integral potensial terlambat harmoni-waktu untuk distribusi arus filamen 1D sepanjang sumbu z.</p>
  <h4>Poin bahasan</h4><p>Fungsi Green G(r,r&#x27;) = e^{−jk|r−r&#x27;|}/(4π|r−r&#x27;|); penundaan fasa −jkℛ akibat waktu tempuh ℛ/c; penyederhanaan integral volume J̃ d³r&#x27; menjadi integral garis I(z&#x27;) dz&#x27; untuk kawat tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>ℛ = |r − r&#x27;| jarak sumber–pengamat; I(z&#x27;) [A] arus kompleks sepanjang kawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_z(r) = (μ₀/4π) ∫_{−L/2}^{L/2} I(z&#x27;) (e^{−jkℛ}/ℛ) dz&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak r = 10 m dari sumber titik di asal pada f = 100 MHz (λ = 2,998 m), waktu tunda τ = r/c = 33,36 ns yang setara pergeseran fasa kr = 20,96 rad (≈ 3,34 siklus penuh). Latihan: hitung beda fasa antara pusat dipole (z&#x27; = 0) dan ujungnya (z&#x27; = +λ/4) jika pengamat berada di sumbu +z.</p>
  <h4>Batas Cakupan</h4><p>Valid jika jari-jari kawat a ≪ λ sehingga arus dapat dianggap terpusat di sumbu (atau di permukaan silinder seragam).</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan induk bagi Bab 3 (dipole Hertzian) dan Bab 4 (dipole λ/2). <em>Sumber:</em> Jackson (1999, Bab 9); Balanis (2016, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan fasa z&#x27; cosθ pada pembilang eksponensial meski mengabaikan z&#x27; pada penyebut ℛ.</p>
  </details>
  <details>
  <summary><h3>D. Aproksimasi Medan Jauh (Fraunhofer) pada Amplitudo dan Fasa</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi jarak radial r dari pola sudut θ pada jarak jauh dari antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan penyederhanaan ℛ ≈ r − z&#x27; cosθ pada fasa dan ℛ ≈ r pada amplitudo serta menurunkan syarat berlakunya.</p>
  <h4>Poin bahasan</h4><p>Ekspansi binomial |r − r&#x27;| = r − r&#x27;·r̂ + [r&#x27;² − (r&#x27;·r̂)²]/(2r) + …; mengapa error fasa maksimum ≤ π/8 rad menuntut r ≥ 2L²/λ; reduksi medan jauh menjadi gelombang sferis TEM lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>r_ff = 2L²/λ batas medan jauh Fraunhofer; r̂ vektor satuan radial; E_θ/H_φ = η₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_z(r,θ) ≈ (μ₀ e^{−jkr}/(4πr)) ∫ I(z&#x27;) e^{+jkz&#x27; cosθ} dz&#x27;; E_θ ≈ −jωA_θ = jω A_z sinθ; H_φ ≈ E_θ/η₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole FM (L = 1,424 m, λ = 2,998 m), batas Fraunhofer r_ff = 2(1,424)²/2,998 = 1,35 m, sedangkan untuk dipole HF (L = 10,10 m, λ = 21,26 m) diperoleh r_ff = 9,60 m. Latihan: hitung galat fasa maksimum kL²/(8r) jika pengamat berdiri tepat pada r = 2L²/λ.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk r ≥ 2L²/λ dan r ≫ λ; di dekat kawat diperlukan integral penuh (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk menghitung pola radiasi Bab 5 dan batas aman far-field Bab 15. <em>Sumber:</em> Balanis (2016, Bab 4); Stutzman &amp; Thiele (2012, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus S = EIRP/(4πr²) pada jarak r &lt; λ/2π sehingga memprediksi rapat daya tidak realistis.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Poynting Kompleks dan Pemisahan Daya Aktif–Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan aliran daya yang benar-benar lepas ke tak hingga dari energi yang berosilasi bolak-balik di sekitar antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi daya aktif terpancar P_rad dan energi reaktif medan dekat dari teorema Poynting kompleks.</p>
  <h4>Poin bahasan</h4><p>Identitas ∇·(Ẽ × H̃*) = −jω(μ₀|H̃|² − ε₀|Ẽ|²) − Ẽ·J̃*; arti fisis bagian real (daya terpancar + rugi ohmik) dan bagian imajiner (energi listrik–magnetik tersimpan); asal mula reaktansi masukan X_in.</p>
  <h4>Definisi &amp; notasi</h4><p>S_c = ½(Ẽ × H̃*) [W/m²] vektor Poynting kompleks; W_m = ¼μ₀|H̃|²; W_e = ¼ε₀|Ẽ|².</p>
  <h4>Rumus &amp; prosedur</h4><p>P_sumber = P_loss + P_rad + j2ω(W_m − W_e); R_rad = 2P_rad/|I₀|²; X_in = 4ω(W_m − W_e)/|I₀|².</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah antena menyuplai arus puncak I₀ = 2 A dan memancarkan daya P_rad = 146,3 W dengan W_m − W_e = 1,35 × 10⁻⁷ J pada f = 100 MHz, maka R_rad = 2(146,3)/4 = 73,15 Ω dan X_in = 4(2π×10⁸)(1,35×10⁻⁷)/4 = +84,8 Ω (bersifat induktif). Latihan: tentukan apakah antena bersifat kapasitif atau induktif bila W_e &gt; W_m.</p>
  <h4>Batas Cakupan</h4><p>Integral volume mengasumsikan sumber terbatas dalam ruang dan tanpa rugi dielektrik eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan R_rad (Bab 7) dan metode EMF terinduksi untuk Z_in (Bab 9). <em>Sumber:</em> Balanis (2016, Bab 8); Jackson (1999, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai rata-rata waktu ⟨S⟩ = 0 pada suku reaktif berarti tidak ada tegangan/arus reaktif besar pada feedpoint.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Dipole Hertzian (Pendek Elektrik) &amp; Patokan Dasar Radiasi</h2></summary>
<p><strong>Catatan:</strong> Dipole Hertzian berfungsi sebagai solusi eksak paling sederhana untuk membedah struktur medan dekat (1/r³), induksi (1/r²), dan radiasi (1/r) sebelum beralih ke dipole resonan.</p>
  <details>
  <summary><h3>A. Model Arus Seragam dan Potensial Vektor Dipole Infinitesimal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan geometri elemen arus I₀ dl di pusat koordinat sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi eksak potensial vektor Ã(r,θ) dalam koordinat bola (r, θ, φ).</p>
  <h4>Poin bahasan</h4><p>Asumsi dl ≪ λ dan arus konstan I₀ di sepanjang dl; transformasi vektor satuan ẑ = r̂ cosθ − θ̂ sinθ; komponen A_r, A_θ, dan A_φ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>dl [m] panjang elemen dipole; p₀ = I₀ dl/(jω) momen dwikutub listrik kompleks [C·m].</p>
  <h4>Rumus &amp; prosedur</h4><p>A_r = (μ₀ I₀ dl / 4πr) e^{−jkr} cosθ; A_θ = −(μ₀ I₀ dl / 4πr) e^{−jkr} sinθ; A_φ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 14,1 MHz (λ = 21,26 m), elemen kawat dl = 0,425 m (λ/50) yang dialiri arus I₀ = 1 A memiliki |p₀| = (1×0,425)/(2π×14,1×10⁶) = 4,80 × 10⁻⁹ C·m. Latihan: nyatakan vektor Ã dalam koordinat Kartesius lalu verifikasi komponennya identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan syarat arus nol di ujung fisik kawat terbuka (harus dikoreksi pada dipole pendek riil segitiga).</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi dasar untuk menghitung medan penuh pada Bab 3B. <em>Sumber:</em> Balanis (2016, Bab 4); Griffiths (2024, Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memakai arus seragam I₀ pada dipole nyata tanpa ujung kapasitif (*top-hat*) sehingga melebih-lebihkan R_rad empat kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Medan Eksak Penuh (E_r, E_θ, H_φ) pada Semua Jarak</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan semua suku orde 1/r, 1/r², dan 1/r³ sekaligus tanpa aproksimasi jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ketiga komponen medan tak-nol dipole Hertzian dari curl dan divergensi potensial vektor Ã.</p>
  <h4>Poin bahasan</h4><p>Turunan bola untuk H̃ = (1/μ₀)∇ × Ã menghasilkan hanya H_φ; evaluasi Ẽ menghasilkan komponen radial E_r (tidak meradiasi) dan komponen tangensial E_θ.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor radial: 1/(jkr), 1/(jkr)², 1/(jkr)³; fase merambat e^{−jkr}.</p>
  <h4>Rumus &amp; prosedur</h4><p>H_φ = j(k I₀ dl sinθ / 4πr)[1 + 1/(jkr)]e^{−jkr}; E_r = (η₀ I₀ dl cosθ / 2πr²)[1 + 1/(jkr)]e^{−jkr}; E_θ = j(η₀ k I₀ dl sinθ / 4πr)[1 + 1/(jkr) + 1/(jkr)²]e^{−jkr}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kr = 1 (r = λ/2π) dan θ = 90°, rasio amplitudo |E_θ|/|η₀H_φ| = |1 − j − 1|/|1 − j| = 1/√2 = 0,707, membuktikan impedansi gelombang bukan lagi η₀ = 376,7 Ω. Latihan: periksa apakah komponen E_r tetap ada pada kr ≫ 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku di luar titik singular r &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan analisis rezim medan dekat (Bab 3C) dan medan jauh (Bab 3D). <em>Sumber:</em> Balanis (2016, Bab 4); Jackson (1999, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menghitung |E_θ|/|H_φ| di medan dekat lalu menganggap nilainya tetap 377 Ω saat menilai keamanan RF.</p>
  </details>
  <details>
  <summary><h3>C. Rezim Medan Dekat Reaktif (kr ≪ 1) dan Impedansi Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap perilaku elektrostatik dan magnetostatik murni di sekeliling antena pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran fasa 90° antara E dan H serta tingginya impedansi gelombang listrik di dekat dipole.</p>
  <h4>Poin bahasan</h4><p>Dominasi suku 1/r³ pada E_θ dan 1/r² pada H_φ saat kr ≪ 1; beda fasa kuadratur (π/2) sehingga ⟨S⟩ → 0; sifat impedansi gelombang tinggi Z_w = E_θ/H_φ ≈ −jη₀/(kr).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_w(r) = E_θ/H_φ [Ω]; batas transisi reaktif r_reaktif = λ/(2π) (kr = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kr ≪ 1: E_r ≈ (p₀ cosθ / 2πε₀r³); E_θ ≈ (p₀ sinθ / 4πε₀r³); H_φ ≈ (I₀ dl sinθ / 4πr²); Z_w ≈ −j/(ωε₀r).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 14,1 MHz (λ = 21,26 m), batas kr = 1 berada di r = 3,38 m; pada jarak r = 0,5 m (kr = 0,148), impedansi gelombang |Z_w| ≈ 376,7/0,148 ≈ 2.550 Ω (dominan medan listrik). Latihan: hitung |Z_w| pada r = 0,2 m dari dipole FM 100 MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi tanah atau keberadaan tubuh manusia yang dapat menggeser kapasitansi lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci pemahaman keselamatan paparan medan dekat HF pada Bab 15. <em>Sumber:</em> Balanis (2016, Bab 4); Stutzman &amp; Thiele (2012, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya medan E di medan dekat dipole lalu mengonversi H = E/377 Ω.</p>
  </details>
  <details>
  <summary><h3>D. Rezim Medan Jauh (kr ≫ 1) dan Struktur Gelombang TEM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pelepasan diri medan elektromagnetik menjadi gelombang bidang lokal yang merambat mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi medan jauh, vektor Poynting, dan pola radiasi sin θ dipole Hertzian.</p>
  <h4>Poin bahasan</h4><p>Peluruhan 1/r pada E_θ dan H_φ; hilangnya E_r terhadap 1/r; kesefasaan E_θ dan H_φ; polarisasi linier vertikal sepanjang θ̂.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola medan ternormalisasi F(θ) = |sin θ|; HPBW (half-power beamwidth).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_θ ≈ jη₀(k I₀ dl / 4πr) sinθ e^{−jkr}; H_φ = E_θ/η₀; ⟨S_r⟩ = |E_θ|²/(2η₀) ∝ sin²θ / r².</p>
  <h4>Contoh &amp; latihan</h4><p>Titik setengah daya (sin²θ = ½) berada pada θ = 45° dan θ = 135°, sehingga HPBW dipole Hertzian tepat 90° (nol radiasi sepanjang sumbu z, θ = 0° dan 180°). Latihan: hitung rapat daya pada θ = 30° dibanding maksimum di θ = 90° dalam dB.</p>
  <h4>Batas Cakupan</h4><p>Hanya sahih pada kr ≫ 1 (umumnya r &gt; λ).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur pembanding bagi pola radiasi lebih tajam dipole λ/2 di Bab 5. <em>Sumber:</em> Griffiths (2024, Bab 11); Balanis (2016, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menyangka antena dipole memancarkan daya paling kuat ke arah ujung kawatnya.</p>
  </details>
  <details>
  <summary><h3>E. Resistansi Radiasi dan Direktivitas Dipole Hertzian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa antena yang jauh lebih kecil dari λ/2 sangat tidak efisien untuk memancarkan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_rad dan direktivitas D = 1,5 dipole Hertzian serta membandingkannya dengan rugi konduktor.</p>
  <h4>Poin bahasan</h4><p>Integrasi ⟨S_r⟩ pada bola penuh; ketergantungan kuadratik R_rad ∝ (dl/λ)²; direktivitas maksimum 1,5 (1,76 dBi); implikasi buruk efisiensi antena terlalu pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>R_rad = 2P_rad/|I₀|² [Ω]; D₀ = U_maks/U_rerata [tak-berdimensi]; D_dBi = 10 log₁₀ D₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_rad = (η₀π/3)(dl/λ)² |I₀|²; R_rad = 80π²(dl/λ)² Ω; D₀ = 3/2 = 1,5 (1,76 dBi).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dl = λ/50 = 0,02λ, R_rad = 80π²(0,02)² = 0,3158 Ω; jika resistansi ohmik konduktor dan koil penyesuai R_loss = 2 Ω, maka efisiensi radiasi hanya 0,3158/(0,3158 + 2) = 13,6%. Latihan: hitung R_rad dipole pendek riil berdistribusi arus segitiga (faktor ¼ dari rumus Hertzian) untuk total panjang L = λ/10.</p>
  <h4>Batas Cakupan</h4><p>Rumus 80π²(dl/λ)² berlaku hanya untuk arus seragam dan dl/λ ≲ 0,05.</p>
  <h4>Keterkaitan</h4><p>Memotivasi transisi ke dipole resonan λ/2 pada Bab 4 dan perhitungan efisiensi Bab 7. <em>Sumber:</em> Balanis (2016, Bab 4); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus 80π²(L/λ)² untuk kawat L = λ/2 yang menghasilkan prediksi keliru ~197 Ω.</p>
  </details>
  <details>
  <summary><h3>F. Transisi ke Dipole Pendek Riil (Arus Segitiga)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani idealisasi Hertzian ke kawat terbuka nyata di mana arus wajib bernilai nol di kedua ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh profil arus segitiga terhadap momen dwikutub efektif dan R_rad dipole pendek.</p>
  <h4>Poin bahasan</h4><p>Syarat batas ujung terbuka I(±L/2) = 0; profil I(z) = I₀(1 − 2|z|/L); reduksi momen efektif menjadi ½ sehingga R_rad turun menjadi seperempat (20π²(L/λ)²).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang efektif l_e = (1/I₀) ∫ I(z) dz = L/2 untuk profil segitiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_rad,segitiga = 20π²(L/λ)² Ω (untuk L ≤ λ/10); X_in sangat kapasitif (−j besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Dipole kawat pendek L = λ/10 = 0,1λ memiliki arus segitiga dengan R_rad = 20π²(0,1)² = 1,97 Ω (dibanding 7,90 Ω jika arus seragam). Latihan: tentukan berapa persen daya hilang di sambungan dengan resistansi kontak 0,5 Ω.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk L/λ ≤ 0,1; di atas batas ini lengkungan fungsi sinus mulai penting.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan model distribusi arus sinusoidal pada Bab 4. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 3); Balanis (2016, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa arus puncak tidak seragam sepanjang kawat pendek terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dipole Setengah Panjang Gelombang (λ/2): Distribusi Arus &amp; Faktor Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa panjang L ≈ λ/2 merupakan titik emas fisika antena pemancar: arus membentuk gelombang berdiri sinusoidal dengan R_rad tinggi dan efisiensi mendekati 100%.</p>
  <details>
  <summary><h3>A. Geometri Center-Fed Dipole dan Analogi Saluran Transmisi Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan dipole sebagai saluran dua kawat sejajar berujung terbuka yang dibentangkan 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal mula profil gelombang berdiri arus dan tegangan pada dipole yang dicatu di tengah.</p>
  <h4>Poin bahasan</h4><p>Pembentangan saluran transmisi ujung terbuka λ/4 tiap lengan; maksimum arus di titik catu z = 0; maksimum tegangan di ujung terbuka z = ±L/2; pemisahan fasa 90° antara I dan V pada gelombang berdiri ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>L = 2h panjang total dipole (h panjang tiap lengan); feed gap g ≪ λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk L = λ/2 (kh = π/2): I(z) = I₀ sin[k(L/2 − |z|)] = I₀ cos(kz).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole FM ideal L = 1,499 m, z = 0 membawa I = I₀ dan V minimum (Z_in rendah ~73 Ω), sedangkan ujung z = ±0,749 m membawa I = 0 dan tegangan RF puncak sangat tinggi (perlu isolator ujung bertegangan tembus memadai). Latihan: hitung posisi |z| di mana arus bernilai tepat I₀/2.</p>
  <h4>Batas Cakupan</h4><p>Analogi saluran transmisi hanya kualitatif karena radiasi menyebabkan redaman kontinu sepanjang lengan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi penurunan medan jauh Bab 4B dan pertimbangan isolator ujung Bab 16–17. <em>Sumber:</em> Balanis (2016, Bab 4); Kraus &amp; Marhefka (2002, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memasang isolator berbahan rugi tinggi tepat di ujung dipole tanpa menyadari di situlah kuat medan E terbesar.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi Distribusi Arus Sinusoidal &amp; Integral Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Memakai I(z&#x27;) = I₀ sin[k(L/2 − |z&#x27;|)] untuk memodelkan superposisi elemen Hertzian sepanjang dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor ruang integral distribusi arus sinusoidal pada arah sudut polar θ.</p>
  <h4>Poin bahasan</h4><p>Integrasi ∫_{−L/2}^{L/2} sin[k(L/2 − |z&#x27;|)] e^{+jkz&#x27; cosθ} dz&#x27; secara analitis; penyederhanaan dengan rumus Euler; kemunculan faktor pola [cos((kL/2)cosθ) − cos(kL/2)]/sinθ.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor elemen dipole umum f(θ) = [cos((kL/2)cosθ) − cos(kL/2)]/sinθ.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_z(r,θ) = (μ₀ I₀ e^{−jkr}/(2πkr)) · [cos((kL/2)cosθ) − cos(kL/2)] / sin²θ.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat L = λ/2, nilai kL/2 = π/2 sehingga cos(kL/2) = 0, dan integral fasa menyederhana menjadi faktor pola cos((π/2)cosθ)/sinθ. Latihan: evaluasi batas limit fungsi ini saat θ → 0° dengan aturan L&#x27;Hôpital dan pastikan nilainya nol.</p>
  <h4>Batas Cakupan</h4><p>Asumsi sinusoidal paling akurat untuk kawat tipis (a/λ &lt; 0,001) dan L ≈ λ/2; menyimpang nyata untuk L ≈ λ.</p>
  <h4>Keterkaitan</h4><p>Diteruskan langsung ke Bab 5 untuk ekspresi penuh E_θ, H_φ, dan pola radiasi. <em>Sumber:</em> Balanis (2016, Bab 4); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor sin θ saja tanpa cos((π/2)cosθ) sehingga salah memprediksi lebar berkas (HPBW).</p>
  </details>
  <details>
  <summary><h3>C. Panjang Efektif Dipole Setengah Panjang Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran kawat seragam setara yang memberikan tegangan induksi atau medan jauh ekuivalen di ekuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan panjang efektif l_e = λ/π untuk dipole λ/2 dan mengaitkannya dengan penerimaan/pemancaran.</p>
  <h4>Poin bahasan</h4><p>Definisi l_e = (1/I₀) ∫ I(z) dz; nilai l_e = 2/k = λ/π ≈ 0,318λ dibanding panjang fisik 0,5λ; hubungan V_oc = E·l_e pada modus terima resiprokal.</p>
  <h4>Definisi &amp; notasi</h4><p>l_e [m] panjang efektif antena; V_oc [V] tegangan rangkaian terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>l_e = ∫_{−λ/4}^{λ/4} cos(kz) dz = (2/k) sin(π/2) = λ/π ≈ 0,3183 λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipole FM 100 MHz (λ = 2,998 m) memiliki l_e = 2,998/π = 0,954 m; saat disinari medan E_rms = 0,222 V/m (dari pemancar 1 kW pada 1 km), tegangan terbuka di terminalnya V_oc = 0,222 × 0,954 = 0,212 V_rms. Latihan: hitung l_e dipole HF 14,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada arah maksimum (θ = 90°) dan polarisasi sejajar kawat.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan konsep area efektif A_e pada Bab 8. <em>Sumber:</em> IEEE Std 145-2013; Balanis (2016, Bab 2 &amp; 4).</p>
  <h4>Kesalahan umum</h4><p>Memakai panjang fisik L = λ/2 alih-alih l_e = λ/π saat mengonversi medan listrik ke tegangan terminal.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Resonansi Listrik versus Resonansi Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan bahwa resonansi antena terjadi saat reaktansi masukan X_in = 0, bukan saat L tepat λ/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan panjang setengah gelombang ideal (L = 0,5λ) dari panjang resonan riil (X_in = 0).</p>
  <h4>Poin bahasan</h4><p>Pada L = 0,500λ ideal, dipole memiliki X_in = +42,55 Ω (induktif); memendekkan L ke ~0,47–0,48λ menggeser arus sehingga X_in = 0; peran kapasitansi ujung dan diameter kawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi resonansi antena: Im[Z_in(f_0)] = 0; faktor pemendekan k_f = L_res/(λ/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_in(0,5λ) ≈ 73,13 + j42,55 Ω; Z_in(0,475λ) ≈ 67–71 + j0 Ω (tergantung a/λ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 100 MHz, dipole ideal L = 1,499 m menunjukkan reaktansi induktif +j42,5 Ω; memendekkan menjadi L = 1,424 m (k_f = 0,95) menurunkan X_in mendekati 0 Ω sehingga cocok dengan beban resistif murni. Latihan: jelaskan ke arah mana antena harus dipotong bila hasil ukur di frekuensi kerja menunjukkan X_in = −j25 Ω.</p>
  <h4>Batas Cakupan</h4><p>Nilai faktor k_f eksak untuk berbagai rasio L/2a dibahas kuantitatif di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju analisis impedansi diri (Bab 9) dan efek ketebalan (Bab 10). <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memotong kawat antena tepat 0,5λ lalu bingung mengapa VNA menunjukkan X_in ≈ +40 Ω dan frekuensi resonan terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Dekomposisi Arus: Arus Diferensial (Radiasi) vs Arus Common-Mode</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jenis arus yang memang diinginkan vs arus bocor di perisai luar kabel koaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kontribusi arus diferensial I_d dan arus common-mode I_cm terhadap pola radiasi dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Definisi I₁ = I_d + I_cm dan I₂ = −I_d + I_cm; ketidakseimbangan saat koaksial (unbalanced) langsung mencatu dipole (balanced); dampak I_cm meradiasi dari kabel umpan sehingga menggeser pola dan menaikkan paparan RF.</p>
  <h4>Definisi &amp; notasi</h4><p>I_d = ½(I₁ − I₂) arus diferensial; I_cm = ½(I₁ + I₂) arus common-mode.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_luar_perisai ≈ I_cm; rasio penolakan common-mode CMRR = 20 log₁₀|I_d/I_cm|.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua lengan dipole membawa arus masing-masing 1,2 A dan −0,9 A (sefase), maka I_d = 1,05 A dan I_cm = 0,15 A (rasio kebocoran 14,3% yang dapat meradiasikan daya dari kabel koaksial). Latihan: hitung CMRR dalam dB untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi praktis menggunakan balun dijelaskan lengkap pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Memotivasi kebutuhan balun 1:1 pada Bab 13 dan desain FM/HF Bab 16–17. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 6); Pozar (2012, Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kabel koaksial selalu bersifat &#x27;terlindung sempurna&#x27; saat langsung disambung ke dipole simetris tanpa balun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Medan Radiasi Jauh, Polarisasi, dan Pola Radiasi Dipole λ/2</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif bentuk berkas tiga dimensi, polarisasi gelombang, serta parameter pola radiasi dipole setengah gelombang.</p>
  <details>
  <summary><h3>A. Ekspresi Eksak Medan Jauh E_θ dan H_φ Dipole λ/2</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus utama medan jauh yang menjadi fondasi seluruh anggaran tautan buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo dan fasa medan jauh E_θ serta H_φ dari arus puncak I₀ pada dipole λ/2.</p>
  <h4>Poin bahasan</h4><p>Substitusi kL/2 = π/2 ke persamaan integral Bab 4B; hubungan proporsionalitas 1/r dan I₀; perhitungan koefisien numerik jη₀/(2π) ≈ j60 Ω.</p>
  <h4>Definisi &amp; notasi</h4><p>η₀/(2π) = 59,9585 Ω ≈ 60 Ω; F(θ) = cos((π/2)cosθ)/sinθ.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_θ ≈ j(η₀ I₀ / 2πr) · [cos((π/2)cosθ) / sinθ] e^{−jkr}; H_φ = E_θ / η₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 90° (ekuator), untuk arus puncak I₀ = 5,23 A (setara P_rad = 1.000 W pada R_rad = 73,13 Ω) di r = 1.000 m, |E_θ,puncak| = 59,96 × 5,23 / 1.000 = 0,3136 V/m atau E_rms = 0,2217 V/m (identik dengan √(30·EIRP)/r). Latihan: hitung |E_θ,rms| pada θ = 45° di jarak 1.000 m.</p>
  <h4>Batas Cakupan</h4><p>Sahih pada r ≥ 2L²/λ dan di ruang bebas tanpa pantulan tanah.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada anggaran daya Bab 7 dan studi kasus Bab 16–17. <em>Sumber:</em> Balanis (2016, Bab 4); Griffiths (2024, Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi √2 saat mengubah amplitudo puncak I₀ ke arus RMS atau E_puncak ke E_rms.</p>
  </details>
  <details>
  <summary><h3>B. Potongan Pola Radiasi Bidang-E dan Bidang-H</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan penampang donat 3D dipole λ/2 dalam dua bidang utama ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan dan menganalisis potongan bidang-E (mengandung sumbu dipole) dan bidang-H (bidang ekuator).</p>
  <h4>Poin bahasan</h4><p>Bentuk angka-8 pipih pada bidang-E (θ bervariasi); bentuk lingkaran omnidireksional pada bidang-H (θ = 90°, φ bervariasi); posisi nol radiasi pada θ = 0° dan 180°.</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang-E: bidang yang memuat E dan arah rambat; Bidang-H: bidang yang memuat H dan arah rambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_E(θ) = |cos((π/2)cosθ)/sinθ|; F_H(φ) = 1 (konstan untuk segala sudut azimut φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang-E sudut θ = 60° (cosθ = 0,5, sinθ = 0,866), F_E(60°) = cos(π/4)/0,866 = 0,8165 (−1,76 dB di bawah maksimum). Latihan: hitung nilai F_E(30°) dalam skala linier dan desibel.</p>
  <h4>Batas Cakupan</h4><p>Pola bidang-H menjadi tidak bulat apabila ada tiang logam atau kabel penopang di dekat dipole.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan cakupan azimut FM horizontal vs vertikal di Bab 16. <em>Sumber:</em> Balanis (2016, Bab 2 &amp; 4); Stutzman &amp; Thiele (2012, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengira &#x27;omnidireksional&#x27; berarti meradiasi sama kuat ke segala arah 3D (itu adalah antena isotropik).</p>
  </details>
  <details>
  <summary><h3>C. Lebar Berkas Setengah Daya (HPBW = 78°) dan Perbandingan dengan Hertzian</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penyempitan berkas akibat interferensi sepanjang lengan λ/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut setengah daya dipole λ/2 secara numerik dan menjelaskan mengapa lebih sempit dari dipole Hertzian (90°).</p>
  <h4>Poin bahasan</h4><p>Syarat daya setengah: |F(θ)|² = ½ atau |F(θ)| = 0,7071; penyelesaian numerik θ ≈ 51° dan 129° menghasilkan HPBW = 78°; korelasi antara HPBW lebih sempit dan direktivitas naik dari 1,5 ke 1,64.</p>
  <h4>Definisi &amp; notasi</h4><p>HPBW [°]: selisih sudut antara dua arah berintensitas ½ U_maks pada berkas utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>cos((π/2)cosθ_hp) / sinθ_hp = 1/√2 ⇒ θ_hp ≈ 51°, HPBW = 180° − 2θ_hp ≈ 78°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 51°, cos(51°) = 0,6293 sehingga cos(0,9885 rad)/sin(51°) = 0,5500/0,7771 = 0,7077 (−3,00 dB); membuktikan HPBW = 180° − 102° = 78°. Latihan: cek nilai F(θ) pada θ = 45° untuk memastikan daya sudah turun di bawah −3 dB.</p>
  <h4>Batas Cakupan</h4><p>Nilai 78° berlaku di ruang bebas; keberadaan tanah pada Bab 14 akan memodifikasi sudut elevasi efektif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri arus Bab 4 dengan direktivitas Bab 8. <em>Sumber:</em> Balanis (2016, Bab 4); Kraus &amp; Marhefka (2002, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan HPBW = 90° milik dipole Hertzian untuk dipole resonan λ/2.</p>
  </details>
  <details>
  <summary><h3>D. Polarisasi Linier, Orientasi Pemasangan, dan Rugi Ketidakcocokan Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan orientasi fisik kawat dengan arah vektor medan listrik di penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor rugi polarisasi (PLF) antara antena pemancar dan penerima dengan sudut kemiringan χ.</p>
  <h4>Poin bahasan</h4><p>Dipole vertikal (polarisasi vertikal), dipole horizontal (polarisasi horizontal di ekuator); hukum Malus elektromagnetik PLF = cos²χ; rugi teoretis 3 dB antara gelombang melingkar dan dipole linier.</p>
  <h4>Definisi &amp; notasi</h4><p>PLF = |ρ̂_w · ρ̂_a|² faktor rugi polarisasi (0 ≤ PLF ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>PLF = cos²χ; L_pol = −10 log₁₀(PLF) [dB].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penerima siaran FM memakai antena vertikal sedangkan pemancar dipole dipasang miring χ = 45°, maka PLF = cos²(45°) = 0,5 atau rugi L_pol = 3,01 dB (kehilangan separuh daya terima). Latihan: hitung L_pol untuk ketidaksesuaian sudut χ = 80°.</p>
  <h4>Batas Cakupan</h4><p>Di lingkungan perkotaan padat, pantulan multipath dapat memutar sebagian polarisasi.</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan orientasi dipole FM (Bab 16) dan HF (Bab 17). <em>Sumber:</em> Balanis (2016, Bab 2); IEEE Std 145-2013.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi polarisasi saat menguji kekuatan sinyal lapangan dengan antena uji linier.</p>
  </details>
  <details>
  <summary><h3>E. Representasi Densitas Daya dan Pola dalam Skala Desibel (dBi)</h3></summary>
  <p><strong>Catatan:</strong> Membakukan konversi intensitas radiasi U(θ,φ) ke satuan desibel yang umum dipakai lembar data antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi intensitas radiasi, rapat daya, dan pola medan antar skala linier dan dB/dBi.</p>
  <h4>Poin bahasan</h4><p>Definisi U(θ,φ) = r²⟨S_r⟩ [W/sr]; hubungan 20 log₁₀|F| = 10 log₁₀|F|²; normalisasi terhadap antena isotropik U_iso = P_rad/(4π).</p>
  <h4>Definisi &amp; notasi</h4><p>U(θ,φ) [W/sr] intensitas radiasi; 0 dBd = 2,15 dBi.</p>
  <h4>Rumus &amp; prosedur</h4><p>U(θ) = (η₀ |I₀|² / 8π²) [cos((π/2)cosθ)/sinθ]²; D(θ)[dBi] = 10 log₁₀[D₀ |F(θ)|²].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ekuator θ = 90° untuk P_rad = 100 W, U_maks = 100 × 1,6409 / (4π) = 13,06 W/sr (2,15 dBi); pada θ = 60° diperoleh U = 13,06 × 0,6667 = 8,71 W/sr (+0,39 dBi). Latihan: konversikan U = 1,0 W/sr dari pemancar P_rad = 100 W ke dBi.</p>
  <h4>Batas Cakupan</h4><p>Konversi 0 dBd = 2,15 dBi hanya valid untuk dipole λ/2 di ruang bebas.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 8 (Gain &amp; Direktivitas) dan anggaran tautan Bab 16–17. <em>Sumber:</em> IEEE Std 145-2013; Stutzman &amp; Thiele (2012, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan dBd (relatif terhadap dipole λ/2) dan dBi (relatif terhadap isotropik) dalam anggaran tautan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Efek Panjang Gelombang, Dipole Panjang (L melebihi λ/2), dan Batas Ruang Medan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji apa yang terjadi saat rasio listrik L/λ diperbesar melewati λ/2 hingga 3λ/2, serta memetakan tiga wilayah ruang di sekeliling antena pemancar.</p>
  <details>
  <summary><h3>A. Evolusi Pola Radiasi untuk L = λ/2, λ, 5λ/4, dan 3λ/2</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan penyempitan berkas utama diikuti pemecahan menjadi cuping samping (*sidelobes*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pola bidang-E dan jumlah cuping utama dipole saat panjang listrik L/λ dinaikkan.</p>
  <h4>Poin bahasan</h4><p>L = λ/2 (1 berkas maksimum di θ = 90°); L = λ (berkas lebih sempit, D ≈ 2,41); L = 1,25λ (direktivitas puncak ~3,28 sebelum terbelah); L = 1,5λ (fasa arus berbalik di tengah sehingga berkas pecah menjadi cuping miring).</p>
  <h4>Definisi &amp; notasi</h4><p>L/λ panjang listrik antena; sidelobe level (SLL) [dB].</p>
  <h4>Rumus &amp; prosedur</h4><p>F(θ) = [cos((πL/λ)cosθ) − cos(πL/λ)] / sinθ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada L = 1,5λ (πL/λ = 3π/2), di θ = 90° diperoleh F(90°) = [1 − 0]/1 = 1, namun di θ = 47° diperoleh cos(47°) = 0,682 sehingga cos(3,21 rad)/sin(47°) = −0,998/0,731 = −1,365 (lebih kuat +2,7 dB dibanding arah ekuator!). Latihan: evaluasi F(90°) untuk dipole L = 2λ (gelombang penuh ganda) dan jelaskan mengapa muncul null di ekuator.</p>
  <h4>Batas Cakupan</h4><p>Profil arus tetap diidealisasikan sinusoidal untuk memetakan tren kualitatif–semi-kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas mengapa pemancar omnidireksional horizontal tidak memakai dipole L &gt; 1,25λ. <em>Sumber:</em> Balanis (2016, Bab 4); Kraus &amp; Marhefka (2002, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan memperpanjang kawat antena terus-menerus akan selalu menaikkan sinyal ke arah horizontal.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Resonansi Harmonik Ganjil vs Anti-Resonansi Genap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku impedansi tinggi pada L = λ (full-wave) vs impedansi rendah pada harmonik ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mode resonansi seri (L = λ/2, 3λ/2, ...) dan mode anti-resonansi paralel (L = λ, 2λ, ...).</p>
  <h4>Poin bahasan</h4><p>Pada L = λ/2 dan 3λ/2, titik catu tengah berada di perut arus (Z_in rendah, 73–105 Ω); pada L = λ dan 2λ, titik catu tengah berada di simpul arus (Z_in sangat tinggi, ribuan ohm, sensitif terhadap ketebalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Harmonik ganjil (n = 1, 3, 5...); anti-resonansi (n = 2, 4...); bandwidth SWR.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_res,n ≈ n · f₀ (untuk n = 1, 3, 5, ... dengan koreksi ketebalan kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Dipole HF 7,05 MHz (λ/2 ≈ 20,2 m) juga dapat beresonansi seri pada harmonik ketiga n = 3 di ~21,15 MHz (pita 15 m, L ≈ 3λ/2, R_rad ≈ 105 Ω) tanpa tuner berat, namun sulit dicatu di 14,1 MHz (L = λ, Z_in &gt; 2.000 Ω). Latihan: tentukan mode resonansi dipole 20 m jika dioperasikan pada f = 28,2 MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kerugian kawat nyata pada anti-resonansi.</p>
  <h4>Keterkaitan</h4><p>Menjadi informasi operasi pita ganda untuk studi kasus HF Bab 17. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 3); Balanis (2016, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dipole setengah gelombang 7 MHz pada 14 MHz dengan kabel 50 Ω tanpa jaringan transformasi impedansi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Tiga Wilayah Medan: Reaktif, Fresnel, dan Fraunhofer</h3></summary>
  <p><strong>Catatan:</strong> Memetakan batas jarak kuantitatif dari permukaan kawat ke ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedua batas jarak wilayah medan untuk sebarang dimensi maksimum D_ant dan frekuensi f.</p>
  <h4>Poin bahasan</h4><p>Medan dekat reaktif: r &lt; 0,62√(D_ant³/λ); medan dekat radiasi (Fresnel): 0,62√(D_ant³/λ) ≤ r &lt; 2D_ant²/λ; medan jauh (Fraunhofer): r ≥ 2D_ant²/λ; konsekuensi bentuk muka gelombang dan rasio E/H.</p>
  <h4>Definisi &amp; notasi</h4><p>D_ant [m] dimensi linier terbesar antena; R₁ = 0,62√(D_ant³/λ); R₂ = 2D_ant²/λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>R₁ = 0,62√(D_ant³/λ); R₂ = 2D_ant²/λ (syarat galat fasa ≤ π/8 = 22,5°).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole FM (D_ant = L = 1,424 m, λ = 2,998 m): R₁ = 0,62√(1,424³/2,998) = 0,609 m dan R₂ = 2(1,424)²/2,998 = 1,353 m. Untuk dipole HF (D_ant = 10,10 m, λ = 21,26 m): R₁ = 4,32 m dan R₂ = 9,60 m. Latihan: hitung R₁ dan R₂ untuk dipole 2 m pada 144 MHz (L = 0,99 m).</p>
  <h4>Batas Cakupan</h4><p>Kriteria R₁ dan R₂ diasumsikan untuk D_ant ≥ λ/2; untuk antena sangat kecil batas jauh tetap ditentukan oleh r ≫ λ (umumnya r ≥ 2λ hingga 5λ).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada audit keselamatan RF (Bab 15) dan tata letak pengukuran lapangan (Bab 18). <em>Sumber:</em> Balanis (2016, Bab 2); IEEE Std 149-2021.</p>
  <h4>Kesalahan umum</h4><p>Memakai hanya rumus 2D²/λ pada antena sangat pendek (D ≪ λ) yang memberi angka keliru lebih kecil dari λ/(2π).</p>
  </details>
  <details>
  <summary><h3>D. Efek Skala Elektromagnetik (Scaling Theorem)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana desain dipole 100 MHz dapat diskalakan secara eksak ke frekuensi mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum skala ruang–frekuensi Maxwell untuk menurunkan model uji skala kecil.</p>
  <h4>Poin bahasan</h4><p>Transformasi r&#x27; = r/s, f&#x27; = s·f, σ&#x27; = s·σ menjaga konstanta produk k·r dan σ/(ωε); implikasi bahwa model kuningan skala 1:10 pada 1 GHz memodelkan geometri dipole FM 100 MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>s faktor skala tak-berdimensi; produk tanpa dimensi L/λ dan a/λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika L&#x27; = L/s, a&#x27; = a/s, dan f&#x27; = s·f, maka Z_in&#x27;(f&#x27;) = Z_in(f) dan D&#x27;(θ) = D(θ) (untuk konduktor sempurna).</p>
  <h4>Contoh &amp; latihan</h4><p>Model uji skala s = 10 dari dipole FM 100 MHz (L = 1,424 m, a = 6 mm) menjadi dipole 1 GHz berukuran L&#x27; = 14,24 cm dan jari-jari a&#x27; = 0,6 mm. Latihan: berapa konduktivitas σ&#x27; yang idealnya dibutuhkan model agar rugi ohmik juga identik?</p>
  <h4>Batas Cakupan</h4><p>Skala konduktivitas σ&#x27; = s·σ sulit dipenuhi di alam nyata; oleh sebab itu rugi tembaga perlu dikoreksi terpisah.</p>
  <h4>Keterkaitan</h4><p>Mendukung uji laboratorium pada ruang anechoic skala kecil (Bab 18). <em>Sumber:</em> Balanis (2016, Bab 17); Jackson (1999, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menskala panjang dipole namun lupa menskala diameter kawat sehingga rasio a/λ berubah dan menggeser bandwidth.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Panjang Gelombang terhadap Bandwidth Fraksional</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa dipole lebih tebal (a/λ besar) memiliki faktor Q lebih rendah dan pita kerja lebih lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara rasio kelangsingan L/(2a), faktor kualitas Q, dan bandwidth impedansi.</p>
  <h4>Poin bahasan</h4><p>Dipole kawat tipis (L/2a &gt; 1000) punya energi reaktif lokal tinggi sehingga BW sempit (~2–5%); dipole tabung VHF tebal (L/2a ≈ 100) punya BW jauh lebih lebar (~8–15%); komparasi pita FM 100 MHz (200 kHz/kanal) vs pita amatir HF 14,0–14,35 MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas Q = ω(W_m + W_e)/P_rad; L/(2a) rasio kelangsingan (slenderness ratio).</p>
  <h4>Rumus &amp; prosedur</h4><p>BW_{VSWR≤2} ≈ (VSWR − 1) / (Q √VSWR) = 0,707/Q (pendekatan resonator tunggal).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole FM dengan L = 1,424 m dan diameter 12 mm (2a = 0,012 m), L/(2a) = 119 (relatif tebal, mudah mencakup beberapa MHz dengan VSWR &lt; 1,5). Sebaliknya dipole HF 14,1 MHz dari kawat 2 mm memiliki L/(2a) = 5.050 (lebih sempit). Latihan: hitung Q maksimum yang diizinkan jika pita kerja 14,0–14,35 MHz (Δf = 350 kHz) harus ber-VSWR ≤ 2.</p>
  <h4>Batas Cakupan</h4><p>Rumus 0,707/Q akurat untuk resonansi terisolasi dengan Q ≳ 3.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemodelan ketebalan kawat Bab 10. <em>Sumber:</em> Balanis (2016, Bab 9); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua dipole λ/2 memiliki persentase bandwidth yang sama tanpa memperhatikan diameter konduktor.</p>
  </details>
  <details>
  <summary><h3>F. Batas Fundamental Chu untuk Antena Kecil Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas bawah fisika faktor Q bagi upaya memperkecil antena di bawah λ/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas Q Chu–Harrington dan implikasi trade-off ukuran vs bandwidth.</p>
  <h4>Poin bahasan</h4><p>Bola Chu berjari-jari a_s melingkupi antena; lonjakan tajam Q_min ∝ 1/(ka_s)³ saat ukuran menyusut; mengapa memperpendek dipole HF ke 1/10 panjang gelombang menyebabkan bandwidth super sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>a_s [m] jari-jari bola terkecil yang melingkupi antena; ka_s ukuran elektrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_min ≈ 1/(ka_s)³ + 1/(ka_s) (batas bawah mode TM₁ dasar tanpa rugi).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dipole HF 14,1 MHz (λ = 21,26 m) dipendekkan hingga L = 2 m (a_s = 1 m, ka_s = 0,295), maka Q_min ≈ 1/0,0258 + 1/0,295 = 42,2 sehingga BW_{VSWR≤2} maksimum hanya ~0,707/42,2 ≈ 1,68% (236 kHz). Latihan: hitung Q_min jika antena dipendekkan lagi menjadi ka_s = 0,1.</p>
  <h4>Batas Cakupan</h4><p>Batas Chu mengasumsikan antena pasif linier invarian-waktu tanpa rugi (efisiensi 100%).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan efek panjang gelombang dengan menegaskan mengapa ukuran λ/2 tetap standar. <em>Sumber:</em> Balanis (2016, Bab 11); Stutzman &amp; Thiele (2012, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah bandwidth sempit pada antena mini dapat diatasi penuh hanya dengan jaringan pencocokan pasif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Daya Terpancar, Resistansi Radiasi, dan Efisiensi Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung total daya yang dilepaskan dipole λ/2 ke ruang bebas, merumuskan rugi kulit (skin-effect loss) pada tembaga dan aluminium, serta mengaudit efisiensi radiasi pemancar.</p>
  <details>
  <summary><h3>A. Integrasi Vektor Poynting untuk Daya Total Terpancar Dipole λ/2</h3></summary>
  <p><strong>Catatan:</strong> Menghitung integral permukaan pada bola jauh guna memperoleh nilai klasik R_rad = 73,13 Ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan P_rad dan R_rad dipole λ/2 dari integral cosinus C_in(2π).</p>
  <h4>Poin bahasan</h4><p>P_rad = ∬ ⟨S_r⟩ r² sinθ dθ dφ; substitusi u = cosθ; kemunculan integral cosinus termodifikasi C_in(2π) ≈ 2,4377; hubungan eksak R_rad = (η₀/4π) C_in(2π).</p>
  <h4>Definisi &amp; notasi</h4><p>C_in(x) = ∫₀^x (1 − cos t)/t dt integral cosinus termodifikasi; C_in(2π) ≈ 2,43765.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_rad = (η₀ |I₀|² / 8π) C_in(2π); R_rad = 2P_rad/|I₀|² = (η₀/4π) C_in(2π) = 73,079 Ω (dengan η₀ eksak = 376,7303 Ω) atau ≈ 73,130 Ω (pendekatan standar literatur η₀ ≈ 120π Ω = 376,991 Ω; dipakai seragam 73,13 Ω pada buku ini agar selaras dengan Balanis dan Stutzman &amp; Thiele).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemancar FM P_rad = 1.000 W dengan R_rad = 73,13 Ω, arus puncak di titik catu I₀ = √(2×1.000/73,13) = 5,230 A (setara I_rms = 3,698 A). Latihan: hitung arus puncak dan arus RMS untuk pemancar HF P_rad = 100 W.</p>
  <h4>Batas Cakupan</h4><p>Nilai 73,13 Ω berlaku untuk kawat sangat tipis (a → 0) sepanjang tepat L = λ/2 di ruang bebas.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis daya Bab 2E ke kasus dipole resonan nyata. <em>Sumber:</em> Balanis (2016, Bab 4); Jackson (1999, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus RMS langsung pada rumus P_rad = ½ I² R_rad sehingga hasil terhitung setengah dari sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Efek Kulit (Skin Effect) dan Resistansi Permukaan Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menentukan seberapa dalam arus RF mengalir pada tabung aluminium FM dan kawat tembaga HF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman kulit δ dan resistansi permukaan R_s konduktor pada frekuensi radio.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi arus eksponensial pada lapisan tipis permukaan konduktor; perbandingan σ_Cu = 5,8 × 10⁷ S/m vs σ_Al = 3,5 × 10⁷ S/m; mengapa tabung aluminium berongga memiliki rugi RF yang setara batang pejal.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = 1/√(πfμ₀σ) [m] kedalaman kulit; R_s = 1/(σδ) = √(πfμ₀/σ) [Ω/sq].</p>
  <h4>Rumus &amp; prosedur</h4><p>R&#x27; = R_s / (2πa) [Ω/m] untuk kawat berjari-jari a ≫ δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 100 MHz dengan tabung aluminium (σ = 3,5 × 10⁷ S/m), δ = 8,51 μm dan R_s = 3,36 mΩ; pada f = 14,1 MHz dengan kawat tembaga (σ = 5,8 × 10⁷ S/m), δ = 17,60 μm dan R_s = 0,98 mΩ. Latihan: hitung δ untuk kawat baja berlapis tembaga jika lapisan tembaga hanya setebal 5 μm pada 14,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Rumus R&#x27; = R_s/(2πa) mengasumsikan permukaan mulus dan ketebalan dinding konduktor ≥ 3δ.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan perhitungan rugi total R_loss pada Bab 7C. <em>Sumber:</em> Pozar (2012, Bab 1); Balanis (2016, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memakai resistansi DC kawat (L/(σπa²)) untuk menghitung efisiensi antena pada frekuensi megahertz.</p>
  </details>
  <details>
  <summary><h3>C. Resistansi Rugi Ohmik R_loss dan Efisiensi Radiasi e_cd</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan distribusi arus sinusoidal dengan resistansi permukaan untuk menilai mutu radiasi dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_loss dan efisiensi radiasi konduksi–dielektrik e_cd dipole λ/2.</p>
  <h4>Poin bahasan</h4><p>Integrasi daya rugi ½ ∫ R&#x27; |I₀ cos(kz)|² dz sepanjang dipole; faktor ½ akibat rata-rata kuadrat arus sinusoidal; pengaruh oksidasi sambungan dan rugi isolator terhadap e_cd.</p>
  <h4>Definisi &amp; notasi</h4><p>e_cd = R_rad / (R_rad + R_loss); dalam desibel η_dB = 10 log₁₀(e_cd).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_loss = (L / (4πa)) R_s; P_loss = ½ |I₀|² R_loss; e_cd = R_rad / (R_rad + R_loss).</p>
  <h4>Contoh &amp; latihan</h4><p>Dipole FM aluminium (L = 1,424 m, a = 6 mm, R_s = 3,36 mΩ) menghasilkan R_loss = 0,0634 Ω dan e_cd = 73,13/(73,13 + 0,0634) = 99,91%. Dipole HF tembaga (L = 10,10 m, a = 1 mm, R_s = 0,98 mΩ) memberi R_loss = 0,787 Ω dan e_cd = 98,93%. Latihan: hitung efisiensi dipole HF jika sambungan berkarat menambah resistansi kontak 3 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi dielektrik penyangga atau rugi tanah induktif (dibahas pada Bab 14).</p>
  <h4>Keterkaitan</h4><p>Dipakai pada perhitungan Gain Bab 8 dan anggaran daya Bab 16–17. <em>Sumber:</em> Balanis (2016, Bab 2 &amp; 4); Stutzman &amp; Thiele (2012, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor ½ dari integral cos²(kz) sehingga menghitung R_loss dua kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Total Antena e_0 dengan Faktor Pantul Mismatch</h3></summary>
  <p><strong>Catatan:</strong> Membedakan efisiensi radiasi intrinsik antena dari efisiensi sistem keseluruhan termasuk pantulan saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung e_0 = e_r · e_cd dan daya efektif terpancar saat antena tidak cocok sempurna ke kabel.</p>
  <h4>Poin bahasan</h4><p>Faktor efisiensi refleksi e_r = 1 − |Γ|²; hubungan berantai daya dari port keluaran pemancar ke ruang bebas; perbedaan rugi disipasi panas (R_loss) vs daya pantul kembali ke pemancar.</p>
  <h4>Definisi &amp; notasi</h4><p>e_r = 1 − |Γ|² efisiensi refleksi; e_0 = e_r · e_cd efisiensi total.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_rad = e_0 P_tx = (1 − |Γ|²) · [R_rad/(R_rad + R_loss)] · P_tx.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus FM 100 MHz tanpa matching (73,13 Ω ke kabel 50 Ω, |Γ| = 0,1879), e_r = 1 − 0,0353 = 0,9647; dikalikan e_cd = 0,9991 menghasilkan e_0 = 96,38% (P_rad = 963,8 W dari 1.000 W). Latihan: hitung berapa watt rugi total apabila |Γ| = 0,5 (VSWR = 3,0).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kabel koaksial tanpa rugi redaman (rugi kabel ditambahkan pada Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7C dengan pencocokan impedansi Bab 12. <em>Sumber:</em> IEEE Std 145-2013; Balanis (2016, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya yang dipantulkan (1 − e_r) selalu hilang berubah jadi panas di dalam kawat antena.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Rugi Saluran Umpan (Coax Attenuation) pada Daya Puncak</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan redaman kabel koaksial antara gedung pemancar dan titik catu antena di atas menara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya yang benar-benar sampai di terminal antena setelah melewati kabel koaksial beredaman α.</p>
  <h4>Poin bahasan</h4><p>Redaman per 100 m meningkat sebagai √f (efek kulit); peningkatan rugi tambahan akibat VSWR tinggi di saluran; alasan menara FM tinggi memakai kabel heliks berdiameter besar (7/8″ atau 1-5/8″).</p>
  <h4>Definisi &amp; notasi</h4><p>α [dB/m] konstanta redaman saluran; L_matched = α · l_kabel [dB].</p>
  <h4>Rumus &amp; prosedur</h4><p>P_ant = P_tx · 10^{−L_matched/10} (jika cocok); tambahan rugi mismatch L_m = 10 log₁₀[(1 − |Γ|² e^{−2α_N l})/(e^{−2α_N l}(1 − |Γ|²))].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kabel koaksial sepanjang 50 m menuju dipole FM 100 MHz memiliki redaman α = 0,04 dB/m (total 2,0 dB pada kondisi cocok), maka P_ant = 1.000 × 10^{−0,2} = 631,0 W (hilang 369 W di kabel). Latihan: hitung P_ant jika kabel diganti heliks beredaman 0,013 dB/m (total 0,65 dB).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kenaikan suhu maksimum dielektrik atau kapasitas daya puncak kabel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi neraca daya riil untuk studi kasus FM (Bab 16) dan HF (Bab 17). <em>Sumber:</em> Pozar (2012, Bab 2); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengukur daya keluar pemancar 1 kW lalu mengira seluruh 1 kW tersebut benar-benar keluar dari antena di puncak menara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Direktivitas, Gain, Area Efektif, dan Terminologi IEEE 145-2013</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan metrik pengarahan daya sesuai standar IEEE Std 145-2013 agar tidak terjadi salah tafsir antara direktivitas, gain, realized gain, dan EIRP.</p>
  <details>
  <summary><h3>A. Direktivitas Dipole λ/2 dan Sudut Ruang Berkas (Beam Solid Angle)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa D₀ = 1,6409 (2,15 dBi) merupakan sifat geometri pola semata tanpa rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan direktivitas maksimum D₀ = 4π/Ω_A untuk dipole setengah gelombang.</p>
  <h4>Poin bahasan</h4><p>Definisi Ω_A = ∬ |F(θ)|² dΩ; hubungan langsung D₀ = 4π/Ω_A = 4/C_in(2π) ≈ 1,6409; perbandingan 1,5 (Hertzian) vs 1,641 (λ/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Ω_A [sr] sudut ruang berkas; D₀ = U_maks/U_rerata = 4π U_maks/P_rad.</p>
  <h4>Rumus &amp; prosedur</h4><p>D₀ = 4 / C_in(2π) = 4 / 2,43765 = 1,6409 (2,15 dBi); Ω_A = 4π / 1,6409 = 7,658 sr.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari C_in(2π) = 2,43765, diperoleh tepat D₀ = 4/2,43765 = 1,6409 dan Ω_A = 7,658 sr (sekitar 61% dari bola penuh 4π = 12,566 sr). Latihan: bandingkan Ω_A dipole λ/2 dengan Ω_A dipole Hertzian (4π/1,5 = 8,378 sr).</p>
  <h4>Batas Cakupan</h4><p>Direktivitas murni bergantung pada bentuk pola radiasi, tidak memuat informasi rugi ohmik maupun pantul.</p>
  <h4>Keterkaitan</h4><p>Memasok nilai D₀ ke perhitungan Gain Bab 8B dan EIRP Bab 8E. <em>Sumber:</em> Balanis (2016, Bab 4); IEEE Std 145-2013.</p>
  <h4>Kesalahan umum</h4><p>Menyebut direktivitas sebagai &#x27;penguatan energi aktif&#x27; yang melanggar kekekalan energi.</p>
  </details>
  <details>
  <summary><h3>B. Gain, Realized Gain, dan Pohon Definisi IEEE Std 145-2013</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas tiga angka yang sering tertukar dalam lembar data dan simulasi antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung D, G, dan G_realized secara berurutan dari data rugi ohmik dan koefisien refleksi.</p>
  <h4>Poin bahasan</h4><p>Diagram alur IEEE Std 145-2013: Direktivitas (D, tanpa rugi) → Gain (G = e_cd D, memuat rugi ohmik) → Realized Gain (G_r = (1 − |Γ|²) G, memuat rugi pantul).</p>
  <h4>Definisi &amp; notasi</h4><p>G = e_cd D; G_r = e_r e_cd D = e_0 D; dinyatakan dalam dBi atau dBd.</p>
  <h4>Rumus &amp; prosedur</h4><p>G_dBi = D_dBi + 10 log₁₀(e_cd); G_r,dBi = G_dBi + 10 log₁₀(1 − |Γ|²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole HF tembaga dengan D = 2,15 dBi, e_cd = 0,9893 (−0,047 dB), dan |Γ| = 0,188 (1 − |Γ|² = 0,9647, −0,156 dB), diperoleh G = 2,10 dBi dan G_r = 1,95 dBi. Latihan: hitung G_r bila terjadi mismatch parah |Γ| = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk antena pasif linier tanpa penguat aktif terintegrasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi terminologi baku untuk seluruh evaluasi Bab 16–18. <em>Sumber:</em> IEEE Std 145-2013; Balanis (2016, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;Gain&#x27; padahal yang dihitung dari integral pola medan jauh murni sebenarnya adalah &#x27;Direktivitas&#x27;.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Resiprositas dan Area Efektif (A_em) Antena Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kemampuan antena memancar dengan luas tangkap efektifnya saat menerima gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas tangkap efektif maksimum A_em dipole λ/2 dari panjang gelombang dan direktivitasnya.</p>
  <h4>Poin bahasan</h4><p>Teorema resiprositas Lorentz pada media linier isotropik; mengapa pola terima identik dengan pola pancar; hubungan universal A_em = (λ²/4π) G.</p>
  <h4>Definisi &amp; notasi</h4><p>A_em = (λ²/4π) G [m²] area efektif maksimum; A_em,iso = λ²/(4π).</p>
  <h4>Rumus &amp; prosedur</h4><p>A_em(λ/2) = 1,6409 λ²/(4π) = 0,1306 λ² (untuk e_cd = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 MHz (λ = 2,998 m), dipole λ/2 menangkap daya setara luasan A_em = 0,1306 × 2,998² = 1,174 m²; pada 14,1 MHz (λ = 21,26 m), A_em melonjak menjadi 59,0 m²! Latihan: hitung daya yang diterima dipole FM dari gelombang berkerapatan S = 10⁻⁶ W/m².</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi pencocokan konjugat dan polarisasi sejajar (PLF = 1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan persamaan Friis pada Bab 8D. <em>Sumber:</em> Balanis (2016, Bab 2); Jackson (1999, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira luas tangkap efektif antena kawat tipis sama dengan luas penampang fisik logamnya.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Transmisi Friis dan Anggaran Tautan Ruang Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya terima teoretis antara dipole pemancar dan penerima pada jarak garis pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan transmisi Friis dalam skala linier dan dB beserta Free-Space Path Loss (FSPL).</p>
  <h4>Poin bahasan</h4><p>Kombinasi rapat daya pancar dan area efektif terima; ketergantungan 1/r² dan λ²; definisi FSPL = (4πr/λ)²; batasan tidak berlaku bila ada pantulan tanah kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>FSPL [dB] = 20 log₁₀(4πr/λ) = 32,44 + 20 log₁₀(f_MHz) + 20 log₁₀(r_km).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_r/P_t = G_t G_r (λ / 4πr)²; P_r[dBm] = P_t[dBm] + G_t[dBi] + G_r[dBi] − FSPL[dB].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tautan FM 100 MHz jarak r = 10 km, FSPL = 32,44 + 20 log₁₀(100) + 20 log₁₀(10) = 92,44 dB (eksak 92,45 dB). Dengan P_t = 1 kW (+60 dBm) dan dua dipole λ/2 (G_t = G_r = 2,15 dBi), diperoleh P_r = 60 + 2,15 + 2,15 − 92,45 = −28,15 dBm (1,53 μW). Latihan: hitung FSPL untuk jarak 1.000 km pada 14,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid di ruang bebas tanpa halangan Fresnel, redaman hujan, atau propagasi ionosfer.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada estimasi jangkauan awal FM (Bab 16) dan pembanding ruang bebas HF (Bab 17). <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 4); Balanis (2016, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta 32,44 dengan jarak dalam meter sehingga hasil meleset 60 dB.</p>
  </details>
  <details>
  <summary><h3>E. Daya Radiasi Isotropik Efektif (EIRP) dan ERP Regulasi Siaran</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan besaran daya pancar efektif yang diwajibkan regulasi spektrum dan standar keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan mengonversi antara EIRP (berbasis dBi) dan ERP (berbasis dBd).</p>
  <h4>Poin bahasan</h4><p>EIRP = P_ant · G_lin (isotropik); ERP = P_ant · G_d (relatif terhadap dipole λ/2); faktor konversi eksak EIRP = 1,6409 × ERP (+2,15 dB); peran EIRP dalam perhitungan kuat medan E = √(30·EIRP)/r.</p>
  <h4>Definisi &amp; notasi</h4><p>EIRP [W atau dBm]; ERP [W atau dBm]; 1 W ERP ≈ 1,641 W EIRP.</p>
  <h4>Rumus &amp; prosedur</h4><p>EIRP = P_ant · G_lin; E_rms(r) = √(30 · EIRP) / r [V/m] di arah maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemancar FM 100 MHz dengan P_ant = 1.000 W ke dipole λ/2 (e_cd = 99,91%), ERP ≈ 999 W sedangkan EIRP = 1.639,5 W; di jarak 1 km, E_rms = √(30×1.639,5)/1.000 = 0,2218 V/m. Latihan: jika izin siaran membatasi maksimum 1 kW EIRP, berapa daya masuk maksimum ke dipole λ/2?</p>
  <h4>Batas Cakupan</h4><p>Rumus E_rms hanya berlaku di medan jauh dan arah maksimum berkas utama (θ = 90°).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter utama pada audit keselamatan Bab 15 dan Bab 16. <em>Sumber:</em> IEEE Std 145-2013; ICNIRP (2020).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka ERP pada izin siaran dengan EIRP saat memasukkan ke persamaan batas aman paparan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Reaktansi Medan Dekat, Impedansi Diri (Metode EMF Terinduksi), &amp; Impedansi Masukan</h2></summary>
<p><strong>Catatan:</strong> Untuk merancang jaringan pencocokan, kita tidak cukup tahu R_rad = 73 Ω; kita wajib menghitung komponen reaktansi X_in = +42,55 Ω melalui metode EMF terinduksi.</p>
  <details>
  <summary><h3>A. Mengapa Medan Jauh Gagal Menghitung Reaktansi Masukan X_in</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa integral bola jauh hanya melihat daya aktif keluar dan buta terhadap energi reaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kebutuhan medan tangensial E_z di permukaan kawat untuk memperoleh bagian imajiner Z_in.</p>
  <h4>Poin bahasan</h4><p>Poynting medan jauh selalu real (⟨S_r⟩ = |E|²/2η₀); reaktansi X_in berasal dari ketidakseimbangan energi magnetik dan listrik tersimpan di dekat kawat; pendekatan kawat tipis radius a.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_in = R_in + jX_in = −(1/|I₀|²) ∫_{−L/2}^{L/2} E_z(a, z&#x27;) I*(z&#x27;) dz&#x27;.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_in = −∫ E_z(a, z&#x27;) dz&#x27; (pada celah feedpoint); Z_in = V_in/I₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole λ/2 ideal, metode Poynting jauh memberi R_in = 73,13 Ω namun tidak dapat menghasilkan angka X_in = +42,55 Ω; energi reaktif harus dihitung di permukaan r = a. Latihan: sebutkan dampak kesalahan jika perancang merancang matching untuk beban 73 Ω murni padahal beban sebenarnya 73 + j42,5 Ω.</p>
  <h4>Batas Cakupan</h4><p>Metode EMF mengasumsikan distribusi arus tetap sinusoidal meski dipengaruhi medan dekat.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke penurunan medan dekat E_z pada Bab 9B. <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira antena sepanjang tepat λ/2 pasti memiliki X_in = 0.</p>
  </details>
  <details>
  <summary><h3>B. Medan Listrik Tangensial E_z Eksak di Permukaan Dipole Kawat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan rumus tertutup klasik yang luar biasa rapi untuk E_z dari arus sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspresi eksak E_z(ρ, z) dari dua gelombang bola yang berasal dari ujung dan pusat dipole.</p>
  <h4>Poin bahasan</h4><p>Reduksi ajaib integral Helmholtz ketika arus berbentuk sinusoidal; tiga sumber titik ekuivalen di z&#x27; = +L/2, 0, dan −L/2; jarak R₁, R₂, dan r.</p>
  <h4>Definisi &amp; notasi</h4><p>R₁ = √(ρ² + (z − L/2)²); R₂ = √(ρ² + (z + L/2)²); r = √(ρ² + z²).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_z(ρ,z) = −j(η₀ I₀/4π)[e^{−jkR₁}/R₁ + e^{−jkR₂}/R₂ − 2 cos(kL/2) e^{−jkr}/r].</p>
  <h4>Contoh &amp; latihan</h4><p>Tepat pada L = λ/2, nilai cos(kL/2) = 0 sehingga suku pusat hilang dan E_z hanya berasal dari dua gelombang bola di kedua ujung dipole! Evaluasi di z = 0, ρ = a = 6 mm, λ = 2,998 m memberi R₁ = R₂ = 0,7495 m. Latihan: periksa apakah rumus E_z memenuhi kondisi simetri genap E_z(ρ, −z) = E_z(ρ, z).</p>
  <h4>Batas Cakupan</h4><p>Berlaku tepat hanya jika distribusi arus sinusoidal sempurna dan feed gap sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada integral EMF terinduksi di Bab 9C. <em>Sumber:</em> Balanis (2016, Bab 8); Schelkunoff &amp; Friis (1952).</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku 2 cos(kL/2) tetap nol ketika panjang dipole digeser sedikit dari λ/2 untuk penyetelan.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Tertutup R_m dan X_m dengan Integral Sinus–Cosinus (Si, Ci)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagian real dan imajiner impedansi diri menggunakan fungsi khusus Si dan Ci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi Z_in = 73,13 + j42,55 Ω untuk dipole λ/2 menggunakan fungsi Si dan Ci.</p>
  <h4>Poin bahasan</h4><p>Definisi integral sinus Si(x) dan integral cosinus Ci(x); rumus tertutup Balanis untuk R_m dan X_m pada L = λ/2; sifat konvergensi nilai X_m ≈ 30[2Si(2π) − Si(4π)] ≈ +42,55 Ω.</p>
  <h4>Definisi &amp; notasi</h4><p>Si(x) = ∫₀^x (sin t)/t dt; Ci(x) = −∫_x^∞ (cos t)/t dt; C_in(x) = γ + ln x − Ci(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk L = λ/2: R_m = 30 C_in(2π) ≈ 73,13 Ω; X_m = 30 Si(2π) ≈ 30(1,4182) ≈ +42,55 Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai tabel Si(2π) = 1,41815 dan C_in(2π) = 2,43765 menghasilkan secara langsung R_m = 30 × 2,43765 = 73,13 Ω dan X_m = 30 × 1,41815 = +42,55 Ω (sifat induktif pada L tepat 0,5λ!). Latihan: hitung besar magnitudo |Z_in| dan sudut fasa θ_Z untuk dipole 0,5λ.</p>
  <h4>Batas Cakupan</h4><p>Pada metode EMF standar, X_m tidak sensitif terhadap jari-jari a untuk L = λ/2 tepat; pengaruh a muncul nyata saat L bergeser dari λ/2.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan terhadap solusi MoM (Bab 11) dan koreksi ketebalan (Bab 10). <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara definisi Ci(x) yang bernilai negatif untuk x kecil dan C_in(x) yang selalu positif.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Z_in terhadap Panjang Dipole di Sekitar Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan betapa cepatnya reaktansi X_in berubah terhadap sedikit pemotongan kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kemiringan dX_in/dL di sekitar L = 0,47–0,50λ untuk memandu penyetelan fisik.</p>
  <h4>Poin bahasan</h4><p>Perubahan R_in lambat (~65–73 Ω) di dekat λ/2; perubahan X_in sangat curam (tipikal 1.500–3.000 Ω per λ tergantung ketebalan); implikasi sensitivitas panjang saat memotong elemen FM atau HF.</p>
  <h4>Definisi &amp; notasi</h4><p>Slope reaktansi dX_in/dL [Ω/m]; sensitivitas frekuensi dX_in/df [Ω/Hz].</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔX_in ≈ (dX_in/dL)·ΔL; dipole sedikit terlalu panjang → induktif (+X), terlalu pendek → kapasitif (−X).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole tipis (L/2a ≈ 500) dengan kemiringan dX/dL ≈ 1.800 Ω/λ, pemendekan sebesar 0,024λ (dari 0,500λ ke 0,476λ) mengubah X_in sekitar −43 Ω sehingga X_in jatuh dari +42,5 Ω menjadi ≈ 0 Ω. Latihan: pada FM 100 MHz (λ = 2,998 m), berapa milimeter perubahan panjang ΔL yang menggeser X_in sebesar 10 Ω?</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linier hanya akurat dalam rentang ±5% di sekitar λ/2.</p>
  <h4>Keterkaitan</h4><p>Memandu prosedur potong-uji (*trim-and-tune*) pada Bab 16–18. <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memotong elemen dipole terlalu pendek sekaligus sehingga reaktansi melompat jauh ke wilayah kapasitif (−j besar).</p>
  </details>
  <details>
  <summary><h3>E. Impedansi Masukan versus Impedansi Diri pada Feedpoint Off-Center</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan transformasi impedansi jika titik catu digeser dari tengah (z = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan R_in saat titik catu digeser sejauh z₀ dari pusat dipole λ/2.</p>
  <h4>Poin bahasan</h4><p>Kekekalan daya terpancar P_rad = ½|I(z₀)|² R_in(z₀) = ½|I₀|² R_m; implikasi bahwa titik catu off-center menaikkan resistansi masukan seperti 1/cos²(kz₀).</p>
  <h4>Definisi &amp; notasi</h4><p>I(z₀) = I₀ cos(kz₀); R_in(z₀) resistansi masukan di titik z₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_in(z₀) ≈ R_m / cos²(kz₀) = 73,13 / cos²(πz₀/L).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika titik catu digeser ke z₀ = L/6 dari pusat (kz₀ = π/6 = 30°, cos 30° = 0,866), maka R_in(z₀) ≈ 73,13/0,75 = 97,5 Ω (sekitar 100 Ω). Latihan: hitung posisi z₀/L agar R_in mencapai 200 Ω (umum untuk balun arus 4:1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku akurat selama pergeseran tidak mendekati ujung kawat tempat efek kapasitif dan rugi dominan.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi alternatif pencocokan impedansi selain jaringan-L di Bab 13. <em>Sumber:</em> Balanis (2016, Bab 4 &amp; 8); Kraus &amp; Marhefka (2002, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menggeser feedpoint tanpa memasang balun arus sehingga timbul arus common-mode besar akibat ketidaksimetrian.</p>
  </details>
  <details>
  <summary><h3>F. Batasan Metode EMF Terinduksi dan Pengantar Solusi Integral</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan di mana metode EMF gagal sehingga diperlukan metode numerik seperti MoM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kasus-kasus di mana asumsi arus sinusoidal EMF menghasilkan kesalahan besar.</p>
  <h4>Poin bahasan</h4><p>Kegagalan pada L ≈ λ (titik nol arus tengah), kawat tebal (a/λ &gt; 0,005), geometri berdekatan/tertekuk, dan dipole V-terbalik (inverted-V).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi arus tetap (forced current) vs arus terpecahkan swa-konsisten (self-consistent).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat validitas EMF: a/λ ≪ 0,005 dan |L − λ/2| ≤ 0,1λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole L = 1,0λ tepat, model arus sinusoidal memprediksi I(0) = 0 sehingga R_in → ∞ (tak hingga), padahal kenyataan fisis terukur maupun simulasi MoM berada di kisaran 1.500–3.500 Ω tergantung diameter kawat. Latihan: jelaskan mengapa arus nyata di titik catu L = λ tidak pernah benar-benar nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya mendiagnosis batas metode; penyelesaian penuh dilakukan di Bab 11 (MoM).</p>
  <h4>Keterkaitan</h4><p>Memotivasi langsung penggunaan Metode Momen (Harrington 1993) pada Bab 11. <em>Sumber:</em> Harrington (1993, Bab 4); Balanis (2016, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai prediksi R_in → ∞ dari rumus sederhana ketika memodelkan dipole panjang penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Efek Ketebalan Kawat, Pemendekan End-Effect, &amp; Resonansi Nyata Dipole</h2></summary>
<p><strong>Catatan:</strong> Di dunia nyata, tabung aluminium 12 mm pada FM 100 MHz dan kawat tembaga 2 mm pada HF 14,1 MHz tidak pernah beresonansi tepat pada L = λ/2; bab ini memodelkan koreksi fisik yang membuat potongan kawat langsung tepat sasaran.</p>
  <details>
  <summary><h3>A. Faktor Pemendekan Ujung (End-Effect) dan Kapasitansi Tepi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sebab fisis mengapa panjang resonan listrik selalu 3–8% lebih pendek dari λ/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi faktor pemendekan k_f dari rasio kelangsingan L/(2a).</p>
  <h4>Poin bahasan</h4><p>Akumulasi muatan berlebih dan medan tepi (fringing) di ujung fisik kawat; bertambahnya kapasitansi efektif ke ruang bebas membuat kecepatan rambat gelombang arus sedikit turun; kurva empiris k_f terhadap L/d (d = 2a).</p>
  <h4>Definisi &amp; notasi</h4><p>d = 2a diameter konduktor; rasio K_s = L/d; k_f = L_res/(λ/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat resonansi pertama: k_f ≈ 0,98 − 0,04 / log₁₀(L/d) (pendekatan praktis 50 &lt; L/d &lt; 10.000) atau grafik Balanis/ARRL.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole FM (L ≈ 1,42 m, d = 12 mm, L/d = 119), log₁₀(119) = 2,075 sehingga k_f ≈ 0,98 − 0,04/2,075 ≈ 0,961 (praktis desain awal memakai 0,95 dengan isolator ujung). Untuk kawat tipis HF (L/d = 5.050, log₁₀ = 3,70), k_f ≈ 0,969 (praktis 0,95–0,97). Latihan: bandingkan L_res dipole 100 MHz bila kawat 1 mm diganti pipa 25 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perubahan pemendekan akibat selubung PVC atau dielektrik penopang (dibahas pada Bab 10C).</p>
  <h4>Keterkaitan</h4><p>Menentukan ukuran potong fisik pada studi kasus Bab 16 dan Bab 17. <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor pemendekan tunggal 0,95 untuk semua diameter pipa tanpa memeriksa ulang saat memakai tabung VHF tebal.</p>
  </details>
  <details>
  <summary><h3>B. Model Dipole Silindris (Teori Hallén–King) secara Kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana diameter tabung kawat mengubah impedansi karakteristik rata-rata Z_0a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan parameter ketebalan Ω = 2 ln(L/a) dalam memprediksi bandwidth dan penurunan Q.</p>
  <h4>Poin bahasan</h4><p>Definisi parameter ketebalan Hallén–King Ω = 2 ln(L/a); semakin kecil Ω (pipa makin tebal), semakin rendah impedansi karakteristik Z_0a ≈ 60(Ω − 2) dan semakin landai kemiringan kurva X_in(f).</p>
  <h4>Definisi &amp; notasi</h4><p>Ω = 2 ln(L/a) parameter ketebalan tak-berdimensi; Z_0a [Ω] impedansi karakteristik ekuivalen dipole.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ω = 2 ln(L/a); Z_0a ≈ 120 [ln(L/a) − 1] Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipole FM (L = 1,424 m, a = 6 mm) memberi Ω = 2 ln(237) = 10,94 dan Z_0a ≈ 536 Ω; dipole HF (L = 10,10 m, a = 1 mm) memberi Ω = 2 ln(10.100) = 18,44 dan Z_0a ≈ 986 Ω. Latihan: jelaskan mengapa dipole pipa tebal FM hampir dua kali lebih lebar pita (dalam %) dibanding kawat tipis HF.</p>
  <h4>Batas Cakupan</h4><p>Formula Z_0a adalah aproksimasi garis transmisi bikonikal untuk estimasi kecenderungan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan bandwidth antara Bab 16 (FM) dan Bab 17 (HF). <em>Sumber:</em> Balanis (2016, Bab 9); Jackson (1999, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira parameter Ω hanya relevan untuk frekuensi gelombang mikro.</p>
  </details>
  <details>
  <summary><h3>C. Efek Pelapis Dielektrik (Kawat Terisolasi PVC/PE) pada Kecepatan Fase</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pemendekan tambahan bila kawat dipole HF diberi jaket pelindung cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan persentase pemendekan ekstra akibat lapisan dielektrik tipis ε_r pada kawat antena.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi medan E kuat di dekat permukaan kawat; keberadaan lapisan PVC (ε_r ≈ 3–4) memperlambat kecepatan gelombang permukaan (velocity factor VF ≈ 0,95–0,97 relatif terhadap kawat telanjang); akibat frekuensi resonan turun 2–5%.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_r permitivitas relatif isolasi; VF faktor kecepatan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_res,berisolasi ≈ VF_isolasi · L_res,telanjang (dengan tipikal VF_isolasi ≈ 0,95–0,98 untuk jaket tipis).</p>
  <h4>Contoh &amp; latihan</h4><p>Kawat tembaga HF 14,1 MHz telanjang yang resonan pada L = 10,30 m dapat bergeser turun resonansinya ~3% ketika dibungkus jaket PVC tipis (VF ≈ 0,97), sehingga perlu dipotong menjadi L ≈ 9,99 m. Latihan: hitung pergeseran frekuensi resonan (dalam kHz) akibat penurunan panjang 3% tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan eksak lapis dielektrik memerlukan konstanta ε_r dan tan δ material pada frekuensi radio terkait.</p>
  <h4>Keterkaitan</h4><p>Pertimbangan praktis penting untuk kabel kawat HF luar ruang (Bab 17). <em>Sumber:</em> Balanis (2016, Bab 9); Stutzman &amp; Thiele (2012, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memotong kawat tembaga berisolasi menggunakan tabel kawat telanjang lalu mengeluhkan resonansi jatuh di luar pita.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Celah Catu (Feed Gap) dan Kapasitansi Parasit Terminal</h3></summary>
  <p><strong>Catatan:</strong> Menilai efek fisik kotak sambungan atau konektor di tengah dipole terhadap reaktansi terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan efek kapasitansi paralel parasit C_p pada kotak sambung terhadap pergeseran impedansi.</p>
  <h4>Poin bahasan</h4><p>Celah kecil g ≪ λ antara dua ujung tengah membentuk kapasitor pelat/silinder mini C_p; pada 100 MHz kapasitansi beberapa pF sudah menurunkan reaktansi cukup besar.</p>
  <h4>Definisi &amp; notasi</h4><p>C_p [pF] kapasitansi parasit feedpoint; admitansi Y_total = 1/Z_ant + jωC_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_ukur = Z_ant / (1 + jω C_p Z_ant).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dipole FM memiliki Z_ant = 73 + j0 Ω pada 100 MHz dan kotak konektor menambah C_p = 2,0 pF (X_Cp = −795,8 Ω), maka Z_ukur = 73/(1 + j73/795,8) ≈ 72,4 − j6,6 Ω (terlihat sedikit kapasitif). Latihan: hitung Z_ukur jika C_p membesar menjadi 10 pF akibat desain sambungan buruk.</p>
  <h4>Batas Cakupan</h4><p>Dihitung sebagai elemen terpusat (lumped) selama ukuran konektor ≪ λ/20.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan verifikasi perbedaan simulasi MoM vs pengukuran VNA (Bab 18). <em>Sumber:</em> Pozar (2012, Bab 4); Balanis (2016, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh kapasitansi parasit konektor koaksial dan dudukan dielektrik pada frekuensi VHF/UHF.</p>
  </details>
  <details>
  <summary><h3>E. Geometri Alternatif: Dipole V-Terbalik (Inverted-V) di Ruang Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perubahan impedansi dan pola ketika kedua lengan dipole HF dimiringkan ke bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan resistansi masukan dan polarisasi dipole horizontal lurus vs inverted-V.</p>
  <h4>Poin bahasan</h4><p>Pemasangan satu tiang tengah dengan sudut puncak α = 90°–120°; penurunan R_in dari 73 Ω menjadi ~50 Ω (mendekati kabel koaksial!); komponen polarisasi vertikal tambahan dan berkas agak naik.</p>
  <h4>Definisi &amp; notasi</h4><p>α [°] sudut bukaan antar kedua lengan (180° = dipole datar lurus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tren empiris pada ketinggian λ/2: R_in(180°) ≈ 73 Ω → R_in(120°) ≈ 55–60 Ω → R_in(90°) ≈ 45–50 Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah dipole HF 14,1 MHz inverted-V dengan sudut puncak 90° sering menunjukkan R_in ≈ 50 Ω sehingga VSWR terhadap kabel koaksial 50 Ω turun dari 1,46 (datar) menjadi ≈ 1,05 tanpa transformator tambahan. Latihan: sebutkan konsekuensi panjang fisik ujung kawat mendekati tanah pada bentuk inverted-V.</p>
  <h4>Batas Cakupan</h4><p>Nilai impedansi pastinya bergantung pada ketinggian puncak di atas tanah dan konduktivitas tanah.</p>
  <h4>Keterkaitan</h4><p>Opsi praktis untuk studi kasus HF (Bab 17). <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 6); Balanis (2016, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ujung inverted-V menggantung kurang dari 2 m dari tanah karena tegangan ujung RF sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Metode Momen (MoM) &amp; Solusi Numerik Kawat Tipis (Harrington 1993)</h2></summary>
<p><strong>Catatan:</strong> Saat kita ingin keluar dari asumsi arus sinusoidal, Metode Momen (MoM) mengubah persamaan integral medan listrik menjadi sistem matriks linier [Z][I] = [V] yang diselesaikan secara swa-konsisten.</p>
  <details>
  <summary><h3>A. Persamaan Integral Pocklington dan Hallén untuk Kawat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat batas E_z,total = 0 di permukaan konduktor sempurna sebagai persamaan integral terhadap I(z&#x27;).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bentuk operator integral Pocklington dan Hallén beserta kelebihan numeriknya.</p>
  <h4>Poin bahasan</h4><p>Syarat batas PEC: E_z^scat + E_z^inc = 0 pada ρ = a; bentuk diferensial-integral Pocklington vs bentuk bebas-turunan Hallén; kernel tereduksi K(z − z&#x27;) = e^{−jkR}/(4πR) dengan R = √(a² + (z − z&#x27;)²).</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel tipis R = √(a² + (z − z&#x27;)²); E_z^inc(z) medan sumber eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pocklington: (d²/dz² + k²) ∫_{−L/2}^{L/2} I(z&#x27;) K(z − z&#x27;) dz&#x27; = −jωε₀ E_z^inc(z).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole λ/2 dengan a = 0,002λ, pada z = z&#x27; nilai kernel tereduksi tetap berhingga R = a = 0,002λ sehingga menghindari singularitas 1/0. Latihan: tuliskan syarat batas arus di kedua ujung terbuka I(±L/2) = 0.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi kernel tipis berlaku jika a/λ ≤ 0,01 dan L/a ≥ 10.</p>
  <h4>Keterkaitan</h4><p>Merupakan dasar operator linier bagi diskretisasi Bab 11B. <em>Sumber:</em> Harrington (1993, Bab 4); Balanis (2016, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Memakai kernel dengan a = 0 pada saat z = z&#x27; sehingga integral meledak menjadi tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Diskretisasi Segmentasi, Fungsi Basis, dan Bobot Galerkin</h3></summary>
  <p><strong>Catatan:</strong> Memecah panjang dipole menjadi N segmen kecil untuk mengubah persamaan integral menjadi matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana ekspansi arus I(z&#x27;) = Σ I_n f_n(z&#x27;) dan uji bobot w_m(z) membentuk sistem [Z][I] = [V].</p>
  <h4>Poin bahasan</h4><p>Pilihan fungsi basis (pulse, segitiga/piecewise-linear, piecewise-sinusoidal); metode collocation (point-matching) vs metode Galerkin (w_m = f_m); aturan konvergensi jumlah segmen Δz ≤ λ/20.</p>
  <h4>Definisi &amp; notasi</h4><p>Δz = L/N panjang segmen; Z_mn elemen matriks impedansi timbal balik [Ω].</p>
  <h4>Rumus &amp; prosedur</h4><p>Σ_{n=1}^N Z_mn I_n = V_m (m = 1, ..., N); Z_in = V_feed / I_feed.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole FM (L = 1,424 m, λ = 2,998 m), aturan Δz ≤ λ/20 = 0,15 m membutuhkan minimal N = 11 segmen ganjil (agar ada 1 segmen tepat di pusat catu), namun untuk konvergensi halus X_in lazim dipakai N = 41–101 segmen (ukuran matriks 41×41 sangat ringan). Latihan: mengapa jumlah segmen N sebaiknya dipilih ganjil untuk dipole center-fed?</p>
  <h4>Batas Cakupan</h4><p>Rasio aspek segmen Δz/a sebaiknya dijaga ≥ 2 agar kernel tipis tetap stabil.</p>
  <h4>Keterkaitan</h4><p>Menjadi arsitektur dasar perangkat lunak simulasi antena kawat (seperti NEC-2/NEC-4). <em>Sumber:</em> Harrington (1993, Bab 1 &amp; 4); Balanis (2016, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Memilih segmen terlalu pendek sehingga Δz &lt; a yang melanggar asumsi kernel kawat tipis.</p>
  </details>
  <details>
  <summary><h3>C. Model Sumber Catu: Delta-Gap vs Magnetic Frill Generator</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua cara idealisasi pembangkit tegangan V₀ di tengah celah dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan eksitasi delta-gap dan magnetic frill beserta dampaknya pada konvergensi reaktansi X_in.</p>
  <h4>Poin bahasan</h4><p>Model delta-gap: E_z^inc = V₀ δ(z) (sederhana, namun suseptansi kapasitif divergen perlahan jika N → ∞); model magnetic frill: arus magnetik melingkar di bukaan koaksial (lebih realistis secara fisis).</p>
  <h4>Definisi &amp; notasi</h4><p>V₀ [V] tegangan sumber; b/a rasio jari-jari luar/dalam saluran koaksial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta-gap: V_m = V₀ jika m = segmen tengah, dan 0 untuk lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 51 segmen, sumber delta-gap memberi Z_in ≈ 71 − j2 Ω pada dipole L = 0,475λ, tetapi jika N dinaikkan ke 501 segmen, kapasitansi celah sempit sedikit menggeser X_in beberapa ohm. Latihan: sebutkan keunggulan magnetic frill dibanding delta-gap saat memodelkan konektor koaksial VHF.</p>
  <h4>Batas Cakupan</h4><p>Keduanya tetap mengidealisasikan geometri celah; simulasi FEM/FDTD dibutuhkan untuk detail konektor 3D kompleks.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan bahasan kapasitansi parasit feedpoint Bab 10D. <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji konvergensi mesh delta-gap tanpa batas sambil mengharapkan reaktansi berhenti berubah sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi Distribusi Arus MoM dan Pembanding terhadap Model Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Melihat seberapa dekat asumsi sinus sederhana terhadap solusi matriks swa-konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan profil amplitudo dan fasa arus hasil MoM vs arus sinusoidal pada dipole λ/2 dan λ.</p>
  <h4>Poin bahasan</h4><p>Pada dipole λ/2: amplitudo MoM hampir identik dengan cos(kz), hanya komponen kuadratur kecil yang bergeser fasa; pada dipole λ: arus minimum di pusat tetap tak-nol (sehingga R_in berhingga!).</p>
  <h4>Definisi &amp; notasi</h4><p>I(z) = I_real(z) + j I_imag(z) arus kompleks terpecahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Error relatif arus δI = ‖I_MoM − I_sin‖₂ / ‖I_MoM‖₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole tipis L = 0,5λ (a/λ = 0,001), distribusi arus MoM menghasilkan I(0) kompleks dengan komponen kuadratur kecil yang langsung menurunkan R_in dari 73,1 Ω (EMF) menjadi ≈ 71–72 Ω (lebih akurat terhadap eksperimen). Latihan: jelaskan mengapa arus di ujung terbuka tetap wajib bernilai nol pada kedua model.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada kawat lurus tunggal tanpa beban terpusat (*loading coil*).</p>
  <h4>Keterkaitan</h4><p>Memvalidasi pemakaian metode analitis pada Bab 4–9. <em>Sumber:</em> Harrington (1993, Bab 4); Balanis (2016, Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap distribusi arus di seluruh kawat antena selalu sefase 0° sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Impedansi, Pola, dan Bandwidth dari Sapuan Frekuensi MoM</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja pasca-proses untuk menghasilkan kurva VSWR dan resonansi siap cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara mengekstrak Z_in(f), VSWR(f), serta D(θ) dari solusi vektor arus [I] di tiap titik frekuensi.</p>
  <h4>Poin bahasan</h4><p>Ulangi [Z(f)][I(f)] = [V] sepanjang pita kerja; hitung |Γ(f)| dan VSWR(f) terhadap 50 Ω; verifikasi kekekalan daya P_in = P_rad + P_loss sebagai sanity check internal.</p>
  <h4>Definisi &amp; notasi</h4><p>P_in = ½ Re[V_feed I_feed*]; selisih keseimbangan daya ε_p = |P_in − P_rad|/P_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_in(f) = V_feed / I_feed(f); Γ(f) = (Z_in(f) − Z₀)/(Z_in(f) + Z₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi sapuan FM 90–110 MHz dengan langkah 1 MHz (21 titik frekuensi), model MoM dengan N = 41 segmen hanya membutuhkan penyelesaian 21 matriks 41×41 (&lt; 0,1 detik di komputer modern) dan lulus cek keseimbangan daya ε_p &lt; 0,1%. Latihan: apa yang ditunjukkan jika ε_p &gt; 5% dalam hasil simulasi tanpa rugi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas percepatan matriks skala besar seperti Fast Multipole Method (FMM).</p>
  <h4>Keterkaitan</h4><p>Memberikan kerangka numerik yang dapat direplikasi untuk studi FM/HF Bab 16–17. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 14); Harrington (1993, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai grafik gain simulasi tanpa mengecek keseimbangan daya dan peringatan rasio segmen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Saluran Transmisi, Koefisien Refleksi, VSWR, dan Pencocokan Impedansi (Pozar)</h2></summary>
<p><strong>Catatan:</strong> Antena yang efisien sekalipun tidak akan menyalurkan daya penuh apabila terjadi ketidakcocokan impedansi antara Z_in antena (~73 Ω) dan kabel koaksial standar (50 Ω).</p>
  <details>
  <summary><h3>A. Gelombang Tegangan–Arus pada Kabel Koaksial &amp; Transformasi Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana panjang kabel mengubah impedansi yang &#x27;dilihat&#x27; oleh pemancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung impedansi masukan saluran Z_in(l) dari beban antena Z_L dan panjang listrik βl.</p>
  <h4>Poin bahasan</h4><p>Persamaan telegrafir harmonik; impedansi karakteristik Z₀ = 50 Ω atau 75 Ω; periodisitas transformasi setiap λ_kabel/2; peran faktor kecepatan kabel VF_kabel (umumnya 0,66 untuk PE pejal, 0,82–0,88 untuk busa).</p>
  <h4>Definisi &amp; notasi</h4><p>β = 2π/λ_kabel = 2π/(VF_kabel · λ₀) [rad/m]; Z_L impedansi antena.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_in(l) = Z₀ [Z_L + j Z₀ tan(βl)] / [Z₀ + j Z_L tan(βl)].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kabel koaksial 50 Ω tanpa rugi dengan VF = 0,66 pada 100 MHz, λ_kabel = 0,66 × 2,998 = 1,979 m; panjang fisik l = 0,989 m (λ_kabel/2) mengulang tepat impedansi Z_in = Z_L = 73,13 + j42,55 Ω. Latihan: hitung Z_in(l) bila l = λ_kabel/4 dan Z_L = 73,13 Ω murni.</p>
  <h4>Batas Cakupan</h4><p>Formula tanpa rugi sahih selama α·l ≪ 1 Np.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penggunaan transformator λ/4 pada Bab 13B. <em>Sumber:</em> Pozar (2012, Bab 2); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang kabel λ/2 memakai λ₀ ruang bebas tanpa mengalikan velocity factor koaksial.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Refleksi Γ, Return Loss (RL), dan VSWR</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tiga bahasa pengukuran pantulan daya yang paling sering muncul di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi bolak-balik antara |Γ|, VSWR, Return Loss (dB), dan persentase daya pantul.</p>
  <h4>Poin bahasan</h4><p>Definisi Γ = V⁻/V⁺; mengapa |Γ| tetap konstan di sepanjang saluran tanpa rugi meski fasa berubah; hubungan daya pantul P_ref/P_inc = |Γ|².</p>
  <h4>Definisi &amp; notasi</h4><p>RL = −20 log₁₀|Γ| [dB]; ML = −10 log₁₀(1 − |Γ|²) mismatch loss [dB].</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ = (Z_L − Z₀)/(Z_L + Z₀); VSWR = (1 + |Γ|)/(1 − |Γ|); P_ref = |Γ|² P_inc.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole resonan Z_L = 73,13 Ω pada kabel 50 Ω, diperoleh Γ = +0,1879, VSWR = 1,463, RL = 14,52 dB, dan daya pantul hanya 3,53% (mismatch loss 0,156 dB). Bandingkan bila X_in = +42,55 Ω belum dihilangkan: Γ = (23,13 + j42,55)/(123,13 + j42,55) memberi |Γ| = 0,372 dan VSWR = 2,18! Latihan: hitung RL dan mismatch loss saat VSWR = 2,0.</p>
  <h4>Batas Cakupan</h4><p>Dihitung di port antena tanpa memperhitungkan redaman bolak-balik kabel panjang.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada evaluasi Bab 16–18. <em>Sumber:</em> Pozar (2012, Bab 2); IEEE Std 149-2021.</p>
  <h4>Kesalahan umum</h4><p>Mengira VSWR = 1,5 berarti kehilangan separuh daya pemancar (nyatanya hanya 4% daya yang dipantulkan).</p>
  </details>
  <details>
  <summary><h3>C. Peta Smith (Smith Chart) sebagai Alat Visual Pencocokan Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh setengah bidang kanan impedansi kompleks ke dalam satu lingkaran satuan |Γ| ≤ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memplot impedansi ternormalisasi z_L = Z_L/Z₀ pada peta Smith dan membaca rute pencocokan ke pusat (1 + j0).</p>
  <h4>Poin bahasan</h4><p>Lingkaran resistansi konstan r dan busur reaktansi konstan x; rotasi searah jarum jam (toward generator) sejauh βl; konversi impedansi–admitansi dengan pencerminan 180° melewati pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>z_L = r + jx = Z_L/Z₀; lingkaran VSWR konstan berpusat di (0,0) berjari-jari |Γ|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ = (z_L − 1)/(z_L + 1); y_L = 1/z_L ↔ Γ_y = −Γ_z.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Z₀ = 50 Ω, dipole ideal Z_L = 73,13 + j42,55 Ω ternormalisasi menjadi z_L = 1,463 + j0,851 (terletak di lingkaran VSWR = 2,18 di kuadran atas/induktif). Jika diputar menuju generator hingga memotong sumbu real kiri, terbaca titik minimum resistansi r_min = 1/2,18 = 0,459. Latihan: tentukan nilai admitansi ternormalisasi y_L = 1/z_L secara aljabar.</p>
  <h4>Batas Cakupan</h4><p>Peta Smith tunggal hanya merepresentasikan satu frekuensi per titik; kurva pita membentuk lintasan lengkung.</p>
  <h4>Keterkaitan</h4><p>Menjadi instrumen grafis utama bagi perancangan jaringan-L pada Bab 13C. <em>Sumber:</em> Pozar (2012, Bab 2 &amp; 5).</p>
  <h4>Kesalahan umum</h4><p>Berputar berlawanan arah jarum jam saat bergerak dari antena menuju pemancar (*toward generator*).</p>
  </details>
  <details>
  <summary><h3>D. Rugi Tambahan Mismatch pada Saluran Beredaman &amp; Tegangan Puncak Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menilai risiko lonjakan tegangan dan pemanasan kabel ketika VSWR tinggi pada pemancar berdaya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan maksimum V_maks dan daya rata-rata hilang ekstra di saluran transmisi.</p>
  <h4>Poin bahasan</h4><p>Lokasi tegangan puncak V_maks = V⁺(1 + |Γ|) setiap λ_kabel/2; bahaya busur api (*arc-over*) di konektor pemancar 1 kW bila VSWR melonjak akibat es atau sambungan lepas; mengapa redaman kabel yang tinggi bisa &#x27;menipu&#x27; pembacaan VSWR di ruang pemancar.</p>
  <h4>Definisi &amp; notasi</h4><p>V⁺ = √(2 Z₀ P_inc) tegangan puncak gelombang maju.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_maks = √(2 Z₀ P_inc) (1 + |Γ|); RL_ukur = RL_ant + 2 α l [dB].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemancar FM 1 kW (Z₀ = 50 Ω), gelombang maju memiliki V⁺ = √(2×50×1.000) = 316,2 V puncak. Jika cocok sempurna, V_maks = 316,2 V; namun jika VSWR melonjak ke 3,0 (|Γ| = 0,5), V_maks naik ke 474,3 V puncak (arus naik 1,5×, rugi panas lokal di titik maksimum naik 2,25×). Latihan: hitung RL terukur di ruang pemancar jika RL_ant = 6 dB dan redaman kabel satu arah 3 dB.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan lonjakan tegangan akibat faktor puncak modulasi (PEP vs carrier).</p>
  <h4>Keterkaitan</h4><p>Dasar pengamanan daya pemancar pada Bab 16–17. <em>Sumber:</em> Pozar (2012, Bab 2); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kabel koaksial beredaman besar &#x27;memperbaiki&#x27; antena hanya karena pembacaan VSWR di dekat pemancar tampak lebih rendah.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Pencocokan Konjugat dan Batas Bode–Fano</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat transfer daya maksimum sekaligus batas fundamental bandwidth jaringan pencocokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pencocokan tanpa pantul (Z_L = Z₀) dari pencocokan konjugat (Z_L = Z_s*) serta menjelaskan trade-off Q vs bandwidth.</p>
  <h4>Poin bahasan</h4><p>Transfer daya maksimum saat Z_L = Z_s*; batas Bode–Fano menyatakan luas ∫ ln(1/|Γ|) dω terbatas oleh konstanta RC atau RL beban; artinya mencocokkan lebih ketat di pita sempit akan memperburuk pantulan di luar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Γ_maks target koefisien refleksi pita kerja; τ = RC atau L/R konstanta waktu beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas Bode–Fano beban RC seri: ∫₀^∞ ln(1/|Γ(ω)|) dω ≤ π/(RC).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban yang memiliki X_in tetap, menurunkan target |Γ| dari 0,3 (RL = 10,5 dB) menjadi 0,1 (RL = 20 dB) menaikkan nilai ln(1/|Γ|) dari 1,20 menjadi 2,30, sehingga lebar pita teoritis maksimum menyempit hampir separuhnya! Latihan: jelaskan implikasi batas Bode–Fano bagi antena HF yang jauh lebih pendek dari λ/2.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk jaringan pencocokan pasif tanpa rugi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Chu (Bab 6F) dengan pencocokan praktis (Bab 13). <em>Sumber:</em> Pozar (2012, Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Berusaha membuat jaringan pencocokan pasif yang sekaligus memberikan VSWR = 1,05 di rentang pita ultra-lebar pada beban ber-Q tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Parameter Hamburan (S₁₁) dan Pengenalan Pengukuran Port Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan teori Γ ke bahasa standar Vector Network Analyzer (VNA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengartikan parameter S₁₁ dan korelasi langsungnya terhadap Γ(f), RL(f), dan VSWR(f).</p>
  <h4>Poin bahasan</h4><p>Definisi matriks hamburan port tunggal S₁₁ = b₁/a₁ = Γ; format tampilan Log Mag (dB), VSWR, dan Smith Chart pada VNA; pentingnya kalibrasi SOL (Short–Open–Load) di ujung kabel uji.</p>
  <h4>Definisi &amp; notasi</h4><p>S₁₁ [tak-berdimensi atau dB] parameter pantul port 1; bidang referensi kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>S₁₁(dB) = 20 log₁₀|S₁₁| = −RL(dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika layar VNA menampilkan nilai minimum S₁₁ = −14,52 dB pada f = 100 MHz, itu tepat sesuai dengan |Γ| = 0,1879 dan VSWR = 1,463 milik dipole resonan 73,13 Ω yang disambung ke port 50 Ω. Latihan: tentukan nilai S₁₁ (dalam dB) yang setara dengan batas spesifikasi VSWR = 1,50.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada pengukuran 1-port pasif; uji pola radiasi 2-port masuk ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prosedur verifikasi lapangan dengan VNA pada Bab 18A. <em>Sumber:</em> Pozar (2012, Bab 4); IEEE Std 149-2021.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai S₁₁ pada VNA tanpa memindahkan bidang referensi kalibrasi ke ujung konektor antena.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Balun, Transformator λ/4, Jaringan-L, dan Stabilitas Arus Common-Mode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori impedansi Bab 12 menjadi empat rangkaian pencocokan fisik yang paling sering dipakai pada dipole FM dan HF beserta mekanisme penekanan arus common-mode.</p>
  <details>
  <summary><h3>A. Balun Arus 1:1 (Choke Koaksial &amp; Ferit) untuk Menekan I_cm</h3></summary>
  <p><strong>Catatan:</strong> Memaksa arus di kedua lengan dipole seimbang persis sama besar dan berlawanan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan induktansi dan reaktansi common-mode minimum yang dibutuhkan balun arus 1:1.</p>
  <h4>Poin bahasan</h4><p>Perbedaan balun arus (guanella/choke) vs balun tegangan; mengapa balun arus tetap efektif meski Z_in sedikit tidak tepat 50 Ω; aturan praktis X_cm ≥ 10 Z₀ = 500 Ω (≈ 20 dB penolakan).</p>
  <h4>Definisi &amp; notasi</h4><p>X_cm = ω L_cm [Ω] reaktansi jalur luar perisai koaksial; CMRR [dB].</p>
  <h4>Rumus &amp; prosedur</h4><p>L_cm,min ≥ 10 Z₀ / (2π f) = 500 / (2π f).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pita HF 14,1 MHz, target X_cm = 500 Ω menuntut L_cm ≥ 500/(2π×14,1×10⁶) = 5,64 μH (dapat dicapai dengan gulungan koaksial pada inti ferit toroid); pada FM 100 MHz hanya butuh L_cm ≥ 0,80 μH (sering memakai lengan selongsong λ/4 / bazooka). Latihan: hitung X_cm pada 14,1 MHz jika inti ferit memberikan L_cm = 15 μH.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas saturasi termal material ferit khusus (termasuk ranah rekayasa material RF Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah arus bocor common-mode dari Bab 4E. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 6); Balanis (2016, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memakai balun koaksial gulung udara di 14 MHz dengan hanya 2–3 lilitan sehingga X_cm terlalu kecil untuk menahan arus perisai.</p>
  </details>
  <details>
  <summary><h3>B. Transformator Impedansi Seperempat Panjang Gelombang (λ/4)</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan dipole resonan 73,13 Ω ke saluran 50 Ω hanya dengan satu potongan saluran transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung impedansi karakteristik Z_T dan panjang fisik transformator λ/4 beserta batas pita kerjanya.</p>
  <h4>Poin bahasan</h4><p>Substitusi βl = π/2 pada persamaan saluran transmisi menghasilkan Z_in = Z_T²/Z_L; syarat beban murni resistif (X_in = 0); variasi impedansi saat frekuensi bergeser dari f₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_T = √(Z₀ R_L) [Ω]; panjang fisik l_T = (λ₀/4) · VF_kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_T = √(Z₀ R_L); l_T = c · VF_kabel / (4 f₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencocokkan dipole FM resonan 73,13 Ω ke kabel 50 Ω pada 100 MHz, dibutuhkan Z_T = √(50 × 73,13) = 60,47 Ω (dapat disusun paralel dua saluran atau tabung seimbang 60 Ω); dengan VF = 0,82 panjang fisik l_T = 0,615 m. Latihan: hitung Z_T dan VSWR sisa di 100 MHz bila dipakai kabel 75 Ω yang tersedia di pasaran sebagai substitusi kasar (75²/73,13 = 76,9 Ω).</p>
  <h4>Batas Cakupan</h4><p>Sangat akurat pada frekuensi tunggal f₀ dan beban resistif murni; pita kerja menyempit bila rasio R_L/Z₀ besar.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung persamaan transformasi saluran Bab 12A. <em>Sumber:</em> Pozar (2012, Bab 2); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira potongan transformator λ/4 juga dapat menghilangkan reaktansi X_in tanpa menambah panjang atau stub.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Jaringan Pencocokan-L (L-Network) Komponen Terpusat</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan impedansi resistif maupun kompleks menggunakan tepat satu induktor dan satu kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai L dan C jaringan-L untuk transformasi impedansi 73,13 Ω → 50 Ω pada 100 MHz.</p>
  <h4>Poin bahasan</h4><p>Dua topologi jaringan-L (shunt di sisi R tinggi vs shunt di sisi R rendah); faktor kualitas Q_L = √(R_L/R_S − 1); pemilihan topologi lolos-rendah (menekan harmonik pemancar!) vs lolos-tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_L faktor kualitas jaringan pencocokan; X_s reaktansi seri; X_p reaktansi paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_L = √(R_L/R_S − 1); |X_s| = Q_L R_S; |X_p| = R_L / Q_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 100 MHz untuk R_L = 73,13 Ω ke R_S = 50 Ω, diperoleh Q_L = √(73,13/50 − 1) = 0,680, X_s = 34,01 Ω (L = 54,12 nH seri di sisi 50 Ω), dan X_p = 107,52 Ω (C = 14,80 pF paralel di sisi 73,13 Ω). Topologi ini sekaligus bersifat filter lolos-rendah! Latihan: hitung ulang nilai L dan C jika dipakai untuk dipole HF 14,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Pada VHF (&gt;100 MHz), induktansi dan kapasitansi parasit kaki komponen wajib dikompensasi.</p>
  <h4>Keterkaitan</h4><p>Alternatif kompak saat saluran transformator λ/4 terlalu panjang. <em>Sumber:</em> Pozar (2012, Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor paralel di sisi resistansi rendah (50 Ω) alih-alih di sisi tinggi (73 Ω) sehingga gagal mencapai titik pusat peta Smith.</p>
  </details>
  <details>
  <summary><h3>D. Gamma-Match dan Beta-Match untuk Dipole Terpasang pada Tiang Logam</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode pencocokan mekanis-listrik pada dipole tabung FM yang titik tengahnya dibumikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja batang paralel gamma-match dalam menaikkan resistansi masukan dan meniadakan induktansi batang.</p>
  <h4>Poin bahasan</h4><p>Keunggulan proteksi petir DC (titik tengah dipole langsung terhubung ke tiang logam ground); pembagian arus transformasi langkah-naik oleh batang gamma; kapasitor seri C_γ untuk membatalkan reaktansi induktif loop.</p>
  <h4>Definisi &amp; notasi</h4><p>L_γ panjang batang gamma; s jarak pusat-ke-pusat tabung; C_γ kapasitor kompensasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Impedansi transformasi Z_in ≈ n² (R_d + jX_d) + jωL_loop + 1/(jωC_γ); resonansi dicapai saat ωL_loop = 1/(ωC_γ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole tabung FM 100 MHz dengan R_d ≈ 65 Ω di dekat tiang, pengaturan batang gamma dengan nisbah impedansi dan kompensasi C_γ (tipikal 15–40 pF bertegangan tinggi) langsung menyetel Z_in tepat ke 50 + j0 Ω tanpa memutus batang utama. Latihan: mengapa sambungan gamma-match tetap aman secara DC terhadap sambaran statis?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas gambar fabrikasi klem dan seal kedap air (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk implementasi stasiun pemancar FM Bab 16. <em>Sumber:</em> Balanis (2016, Bab 9); Stutzman &amp; Thiele (2012, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa gamma-match menghasilkan sedikit ketidaksimetrian arus karena hanya dipasang di satu lengan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Trade-Off Jaringan Pencocokan untuk FM dan HF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria keputusan objektif memilih balun dan matching network sesuai pita kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pencocokan langsung (50 Ω), transformator λ/4, jaringan-L, dan balun arus 1:1 pada 5 kriteria.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan: VSWR tercapai, lebar pita, kehilangan sisipan (insertion loss), ketahanan daya 1 kW, dan kerumitan perakitan pada FM 100 MHz vs HF 14,1 MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Insertion loss IL = −10 log₁₀(P_keluar/P_masuk) [dB].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika IL = 0,2 dB pada pemancar 1 kW, daya berubah jadi panas di rangkaian matching sebesar P_panas = 1.000(1 − 10^{−0,02}) = 45,0 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole HF 14,1 MHz berdaya 100 W, koneksi langsung via balun arus 1:1 menghasilkan VSWR ≈ 1,46 tanpa matching tambahan (rugi pantul hanya 3,5%), lebih andal dan broadband daripada jaringan-L ber-Q tinggi. Sebaliknya, pada pemancar FM 1 kW, matching ke VSWR ≤ 1,10 (RL ≥ 26 dB) menguntungkan kestabilan PA. Latihan: pilih opsi pencocokan paling tepat untuk pemancar darurat HF portable 20 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan analisis biaya pengadaan komponen industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar keputusan desain pada Bab 16 dan Bab 17. <em>Sumber:</em> Pozar (2012, Bab 5); Stutzman &amp; Thiele (2012, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memaksa VSWR turun dari 1,45 ke 1,02 menggunakan rangkaian pencocokan rugi 0,5 dB yang justru membuang lebih banyak daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengaruh Tanah Nyata, Tinggi Pemasangan, &amp; Teori Citra Fresnel</h2></summary>
<p><strong>Catatan:</strong> Di lapangan tidak ada dipole di ruang hampa; keberadaan bumi pada jarak beberapa meter hingga satu panjang gelombang mengubah pola elevasi, impedansi masukan, dan efisiensi radiasi secara drastis.</p>
  <details>
  <summary><h3>A. Teori Citra (Image Theory) untuk Dipole Horizontal di Atas Konduktor Sempurna</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pantulan penuh tanah sebagai dipole kembaran berfasa 180° pada kedalaman −h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan faktor larik tanah AF(θ) = 2 sin(kh cosθ) dan pola elevasi maksimum untuk dipole horizontal.</p>
  <h4>Poin bahasan</h4><p>Syarat batas E_tangensial = 0 pada bidang tanah z = 0; arus citra berlawanan arah (−I₀); interferensi konstruktif dan destruktif berdasarkan tinggi h/λ; sudut elevasi maksimum berkas utama (take-off angle).</p>
  <h4>Definisi &amp; notasi</h4><p>h [m] tinggi dipole di atas tanah; ψ = 90° − θ sudut elevasi dari cakrawala.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_total(ψ) = F_dipole · |2 sin(kh sinψ)|; puncak pertama di sinψ_maks = λ/(4h) (untuk h ≥ λ/4).</p>
  <h4>Contoh &amp; latihan</h4><p>Dipole HF 14,1 MHz (λ = 21,26 m) dipasang pada tinggi h = λ/2 = 10,63 m menghasilkan sinψ_maks = 1/2 sehingga berkas utama memuncak tajam pada sudut elevasi ψ = 30° (ideal untuk komunikasi jarak jauh ionosfer!) dengan penguatan puncak mendekati +6 dB terhadap ruang bebas. Latihan: tentukan sudut elevasi puncak jika dipole diturunkan ke h = λ/4 (5,32 m).</p>
  <h4>Batas Cakupan</h4><p>Asumsi konduktor sempurna (PEC) mengabaikan penyerapan daya oleh tanah nyata (diperbaiki di Bab 14C).</p>
  <h4>Keterkaitan</h4><p>Menentukan rekomendasi tinggi menara/tiang HF pada Bab 17. <em>Sumber:</em> Balanis (2016, Bab 4); Griffiths (2024, Bab 3 &amp; 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira memasang dipole horizontal semakin dekat ke tanah akan selalu menembakkan sinyal lebih jauh ke cakrawala.</p>
  </details>
  <details>
  <summary><h3>B. Dipole Vertikal di Atas Tanah dan Sudut Radiasi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dipole/monopole vertikal menghasilkan arus citra sefase dan cocok untuk cakrawala datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan faktor larik tanah dipole vertikal (2 cos(kh sinψ)) terhadap dipole horizontal.</p>
  <h4>Poin bahasan</h4><p>Arus citra vertikal berarah sama (+I₀); penguatan konstruktif tepat di cakrawala ψ = 0° (tanah PEC); sensitivitas tinggi terhadap kualitas sistem pentanahan/radial di bawah antena.</p>
  <h4>Definisi &amp; notasi</h4><p>E_z,citra = +E_z,asli pada bidang PEC z = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_total,vert(ψ) ∝ cosψ · |2 cos(kh sinψ)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipole vertikal FM 100 MHz dengan pusat pada tinggi h = 3 m (h = λ), ψ = 0° memberi faktor maksimum |2 cos 0| = 2, sedangkan muncul nol interferensi saat kh sinψ = π/2 yaitu sinψ = 0,25 (ψ = 14,5°). Latihan: bandingkan perbedaan sudut nol interferensi pertama untuk dipole vertikal vs horizontal pada tinggi h = λ/2.</p>
  <h4>Batas Cakupan</h4><p>Pada tanah nyata dengan sudut miring Brewster/grazing, amplitudo pantulan vertikal turun drastis di ψ → 0°.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan trade-off polarisasi vertikal vs horizontal pada Bab 16. <em>Sumber:</em> Balanis (2016, Bab 4); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan monopole atau dipole vertikal tetap menghasilkan penguatan +6 dB tepat di cakrawala ψ = 0° di atas tanah kering.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Refleksi Fresnel Tanah Nyata (ε_r dan σ_tanah)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti asumsi tanah sempurna dengan konstanta permitivitas dan konduktivitas bumi riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung permitivitas kompleks tanah ε_c dan koefisien refleksi Fresnel Γ_⊥ (horizontal) serta Γ_∥ (vertikal).</p>
  <h4>Poin bahasan</h4><p>Nilai tipikal tanah rata-rata (ε_r ≈ 13, σ ≈ 0,005 S/m) vs tanah basah (σ ≈ 0,02 S/m) vs air laut (ε_r ≈ 81, σ ≈ 4 S/m); berkurangnya kedalaman null interferensi; peran sudut pseudo-Brewster pada gelombang vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_c = ε_r − j σ/(ωε₀) permitivitas kompleks relatif tanah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ_⊥ = [sinψ − √(ε_c − cos²ψ)] / [sinψ + √(ε_c − cos²ψ)].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 14,1 MHz di atas tanah rata-rata (ε_r = 13, σ = 0,005 S/m), suku imajiner σ/(ωε₀) = 0,005/(2π×14,1×10⁶×8,854×10⁻¹²) = 6,38 sehingga ε_c = 13 − j6,38; pada sudut elevasi ψ = 30° diperoleh |Γ_⊥| ≈ 0,77 (0,769; fasa 176,3°, bukan 1,0 seperti PEC!). Latihan: hitung suku imajiner σ/(ωε₀) pada f = 100 MHz untuk tanah yang sama dan jelaskan mengapa tanah lebih bersifat dielektrik di VHF.</p>
  <h4>Batas Cakupan</h4><p>Dihitung untuk permukaan tanah rata tanpa kontur bukit atau vegetasi rapat.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan estimasi gain realistis pada studi kasus HF Bab 17. <em>Sumber:</em> Balanis (2016, Bab 4); Jackson (1999, Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap konduktivitas tanah bernilai sama dominannya pada frekuensi VHF (100 MHz) seperti pada MF/HF.</p>
  </details>
  <details>
  <summary><h3>D. Osilasi Impedansi Masukan terhadap Ketinggian di Atas Tanah</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana kopling timbal balik (mutual impedance) dengan citra mengayunkan R_in.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva osilasi R_in(h/λ) di sekitar nilai ruang bebas 73,13 Ω saat tinggi pemasangan diubah.</p>
  <h4>Poin bahasan</h4><p>Model dua elemen: dipole asli dan citra berjarak 2h dengan impedansi mutual Z₁₂(2h); Z_in(h) = Z₁₁ − Z₁₂(2h) untuk horizontal; lonjakan hingga ~95 Ω di h ≈ 0,35λ dan penurunan tajam ke &lt; 50 Ω di h &lt; 0,2λ.</p>
  <h4>Definisi &amp; notasi</h4><p>Z₁₂(d) impedansi timbal balik antara dua dipole sejajar berjarak d = 2h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dipole horizontal di atas PEC: Z_in(h) = Z₁₁ − Z₁₂(2h).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole HF 14,1 MHz horizontal, saat dipasang sangat rendah di h = 0,1λ (2,1 m) impedansi R_in jatuh mendekati 25 Ω (plus rugi tanah besar!), pada h = 0,25λ (5,3 m) mendekati 95 Ω, dan pada h = 0,5λ (10,6 m) berayun dekat ~60 Ω sebelum perlahan konvergen ke 73 Ω untuk h &gt; λ. Latihan: mengapa efek ini hampir dapat diabaikan pada dipole FM 100 MHz yang dipasang di menara setinggi 20 m?</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak pada tanah nyata memiliki amplitudo osilasi lebih teredam akibat |Γ_⊥| &lt; 1.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan Z_in ukur di halaman rumah vs prediksi ruang bebas. <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memotong ulang panjang dipole HF hanya karena VSWR tinggi saat masih diuji 1 meter di atas tanah.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Rugi Tanah Medan Dekat pada Efisiensi &amp; Zona Tinggi Minimum</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan drastis efisiensi radiasi bila dipole HF dipasang terlalu dekat dengan bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa peningkatan tinggi h dari 0,1λ ke 0,5λ menaikkan sinyal HF secara nyata.</p>
  <h4>Poin bahasan</h4><p>Arus induksi Eddy di tanah langsung di bawah dipole yang menyerap daya sebagai panas (R_ground); aturan tinggi minimum praktis untuk dipole horizontal HF (h ≥ 0,25λ–0,5λ); trade-off mekanis tiang.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ground [Ω] resistansi rugi tanah efektif; e_total = R_rad/(R_rad + R_loss + R_ground).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika R_ground = 15 Ω ditambahkan pada dipole rendah (R_rad = 35 Ω, R_loss = 0,8 Ω), efisiensi turun menjadi 35/(35 + 0,8 + 15) = 68,9% (rugi 1,6 dB ke pemanasan tanah!).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghindari pemasangan h &lt; 0,2λ pada dipole HF 14,1 MHz berarti menempatkan kawat minimal setinggi ~4,3–5,3 m (ideal ~10,6 m untuk DX sudut rendah); bagi dipole FM 100 MHz ketinggian minimal 3 m sudah setara 1,0λ penuh. Latihan: hitung penghematan daya rugi tanah dalam watt pada pemancar 100 W jika efisiensi naik dari 68,9% ke 98%.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran langsung R_ground membutuhkan pemodelan Sommerfeld penuh (tidak dibahas di sini).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju standar keselamatan paparan RF manusia di permukaan tanah (Bab 15). <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 4); Balanis (2016, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi 99% ruang bebas tetap berlaku ketika kawat dipole HF dibentangkan hanya setinggi kepala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keselamatan Radiasi RF: Standar ICNIRP 2020, IEEE C95.1-2019, &amp; FCC OET 65</h2></summary>
<p><strong>Catatan:</strong> Merancang pemancar tidak berhenti di VSWR; setiap antena pemancar wajib dilengkapi perhitungan zona eksklusi keselamatan paparan medan elektromagnetik non-ionisasi berdasarkan standar internasional mutakhir.</p>
  <details>
  <summary><h3>A. Mekanisme Biofisika: Radiasi Non-Ionisasi, Efek Termal, dan SAR</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan frekuensi FM/HF secara ilmiah sebagai radiasi non-ionisasi yang batas utamanya dikendalikan oleh pemanasan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme interaksi RF thermal (100 kHz–300 GHz) dan elektrostimulasi (&lt;5 MHz) serta mendefinisikan SAR.</p>
  <h4>Poin bahasan</h4><p>Energi foton hf pada 100 MHz hanya ~0,41 μeV (jauh di bawah ambang ionisasi ~12 eV); batas efek kesehatan terbukti pada HF/VHF adalah kenaikan suhu inti 1°C akibat daya terserap (ambang operasional 4 W/kg selama 30 menit); faktor pengaman 10× (pekerja: 0,4 W/kg) dan 50× (publik: 0,08 W/kg).</p>
  <h4>Definisi &amp; notasi</h4><p>SAR = σ|E_rms|² / ρ_jaringan [W/kg] laju absorpsi spesifik; frekuensi resonansi seluruh tubuh manusia (~30–300 MHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_foton = h·f; SAR = σ|E_in|² / ρ (rata-rata seluruh tubuh 30 menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Energi foton pemancar FM 100 MHz adalah (4,136 × 10⁻¹⁵ eV·s)(10⁸ Hz) = 4,14 × 10⁻⁷ eV—sekitar 30 juta kali lebih kecil dari energi ionisasi DNA (~12 eV), sehingga tidak menyebabkan ionisasi atom langsung. Namun pada jaringan (σ ≈ 0,7 S/m, ρ ≈ 1.000 kg/m³), kuat medan dalam jaringan E_in = 10 V/m memberi SAR lokal = 0,7×100/1.000 = 0,07 W/kg. Latihan: hitung energi foton pada frekuensi HF 14,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Standar berfokus pada efek kesehatan terverifikasi jangka pendek; perlindungan perangkat medis implan memerlukan evaluasi khusus terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisika bagi batas referensi numerik pada Bab 15B–15C. <em>Sumber:</em> ICNIRP (2020); IEEE Std C95.1-2019.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan gelombang radio FM/HF dengan radiasi pengion seperti sinar-X atau sinar gamma.</p>
  </details>
  <details>
  <summary><h3>B. Batas Referensi ICNIRP 2020 untuk Pita HF (0,1–30 MHz) dan FM (30–400 MHz)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel ambang batas paparan tidak terganggu (unperturbed RMS) dari pedoman ICNIRP (2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas E_inc, H_inc, dan S_inc yang berlaku tepat pada f = 14,1 MHz dan f = 100 MHz.</p>
  <h4>Poin bahasan</h4><p>Pembedaan paparan masyarakat umum (general public) vs pekerja terlatih (occupational); waktu perata-rataan 30 menit (whole-body); mengapa pita 30–400 MHz memiliki batas kerapatan daya paling ketat (2 W/m² publik, 10 W/m² pekerja) akibat resonansi seluruh tubuh manusia.</p>
  <h4>Definisi &amp; notasi</h4><p>f_M frekuensi dalam MHz; S_inc [W/m²]; E_inc [V/m]; H_inc [A/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>ICNIRP 2020 Publik (whole-body 30 min): 0,1–30 MHz → E_inc = 300/f_M^{0,7} V/m; 30–400 MHz → S_inc = 2 W/m² (E_inc ≈ 27,5 V/m, H_inc ≈ 0,073 A/m). Pekerja 30–400 MHz → S_inc = 10 W/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 14,1 MHz (HF), batas publik E_inc = 300 / (14,1)^{0,7} = 47,06 V/m (setara S_eq = 47,06²/376,73 = 5,88 W/m² di medan jauh). Pada f = 100 MHz (FM), batas publik turun ketat ke S_inc = 2,0 W/m² (dan batas pekerja 10,0 W/m²). Latihan: hitung batas E_inc publik ICNIRP 2020 pada frekuensi 7,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Pada rentang 0,1–30 MHz, kepatuhan wajib mengecek E_inc dan H_inc secara terpisah (bukan hanya S_inc).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada perhitungan jarak aman Bab 15D dan Bab 16–17. <em>Sumber:</em> ICNIRP (2020); IEEE Std C95.1-2019.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas 10 W/m² (milik pita &gt;2 GHz) untuk mengevaluasi pemancar siaran FM 100 MHz yang batasnya 2 W/m².</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Lintas Standar: ICNIRP 2020, IEEE C95.1-2019, dan FCC OET 65</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan pedoman Eropa/internasional (ICNIRP) dengan standar Amerika Serikat (IEEE/FCC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi satuan mW/cm² (FCC) ke W/m² (SI) dan menunjukkan titik kesepakatan ketiga standar utama.</p>
  <h4>Poin bahasan</h4><p>Konversi 1 mW/cm² = 10 W/m²; kesesuaian nilai pita FM 30–300 MHz: FCC OET 65 (0,2 mW/cm² publik = 2 W/m²; 1,0 mW/cm² pekerja = 10 W/m²) selaras dengan ICNIRP 2020; perbedaan istilah MPE (FCC) vs ERL/DRL (IEEE C95.1-2019).</p>
  <h4>Definisi &amp; notasi</h4><p>ERL (Exposure Reference Level); DRL (Dosimetric Reference Limit); MPE (Maximum Permissible Exposure).</p>
  <h4>Rumus &amp; prosedur</h4><p>S[W/m²] = 10 × S[mW/cm²]; 0,2 mW/cm² = 2,0 W/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pita siaran FM 100 MHz, batas publik FCC (0,2 mW/cm²), ICNIRP 2020 (2 W/m²), dan batas unrestricted IEEE C95.1-2019 menghasilkan angka ambang rapat daya yang praktis setara sehingga perhitungan jarak aman kompatibel lintas regulasi. Latihan: konversikan batas pekerja FCC 1,0 mW/cm² ke W/m² dan ke E_rms medan jauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi peraturan nasional setempat (misalnya regulasi KOMINFO/SNI jika berlaku pada instalasi komersial).</p>
  <h4>Keterkaitan</h4><p>Memastikan studi kasus dapat dirujuk secara internasional. <em>Sumber:</em> ICNIRP (2020); IEEE Std C95.1-2019; FCC OET Bulletin 65 (1997).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 10 saat mengonversi mW/cm² ke W/m² (mengira 0,2 mW/cm² = 0,2 W/m²).</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Jarak Aman Medan Jauh (S = EIRP / 4πr²)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus cepat radius eksklusi aman di ruang bebas dan memeriksa validitasnya terhadap r_ff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak kepatuhan publik (r_pub) dan pekerja (r_occ) serta menguji syarat r ≥ r_ff.</p>
  <h4>Poin bahasan</h4><p>Inversi rumus S = EIRP/(4πr²) → r = √(EIRP/(4πS_lim)); faktor penguatan pantulan tanah (hingga 4× daya pada pemodelan konservatif FCC OET 65 untuk bangunan datar/tanah); uji wajib apakah r &gt; r_ff.</p>
  <h4>Definisi &amp; notasi</h4><p>r_pub [m] jarak aman publik; r_occ [m] jarak aman pekerja; F_pantul faktor pengali pantulan tanah.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_min = √(EIRP · F_duty / (4π S_lim)) (tanpa pantulan); dengan pantulan medan penuh konservatif kalikan E sebesar 1,6 (S sebesar 2,56).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemancar FM 100 MHz (P_t = 1 kW, EIRP = 1.639,5 W, duty cycle 100%), diperoleh r_pub = √(1.639,5/(4π×2,0)) = 8,08 m dan r_occ = √(1.639,5/(4π×10,0)) = 3,61 m. Karena r_ff = 1,35 m, kedua jarak aman sahih di medan jauh! Latihan: hitung ulang r_pub bila faktor pantulan tanah konservatif 2,56 dimasukkan.</p>
  <h4>Batas Cakupan</h4><p>Rumus tidak berlaku jika hasil r_min jatuh lebih kecil dari r_ff atau λ/(2π).</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung untuk zona eksklusi menara FM pada Bab 16. <em>Sumber:</em> FCC OET Bulletin 65 (1997); ICNIRP (2020).</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor pantulan tanah 1,0 di dekat atap logam datar sehingga meremehkan rapat daya aktual hingga lebih dari dua kali.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Bahaya Medan Dekat pada Pita HF (r &lt; λ/2π)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa rumus far-field gagal total untuk jarak aman dipole HF 14,1 MHz berdaya 100 W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan protokol evaluasi terpisah medan E dan H di dalam zona reaktif HF.</p>
  <h4>Poin bahasan</h4><p>Pada HF 14,1 MHz (EIRP = 162,3 W), rumus jauh memberi r_pub = 1,48 m, padahal λ/(2π) = 3,38 m dan r_ff = 9,60 m; tegangan ujung kawat terbuka sangat tinggi (bahaya luka bakar RF/contact burn!); evaluasi E_inc dan H_inc langsung dari simulasi MoM/pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan kontak RF; batas luka bakar RF dan arus induksi anggota tubuh (ICNIRP 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib HF: max(E_rms/E_lim, H_rms/H_lim) ≤ 1 (bukan dari S = EIRP/4πr²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipole HF 14,1 MHz 100 W, angka naif r_pub = 1,48 m berada di dalam zona reaktif (r &lt; 3,38 m) sehingga tidak sahih sebagai jaminan aman. Evaluasi aman dilakukan dengan memasang kawat tinggi di luar jangkauan sentuh (&gt;4 m) dan mengecek E_rms, H_rms lewat probe isotropik atau MoM. Latihan: jelaskan mengapa ujung dipole terbuka justru memiliki E_rms tertinggi walau arusnya nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan dosimetri SAR voxel 3D tubuh manusia.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada audit keselamatan Bab 17. <em>Sumber:</em> ICNIRP (2020); IEEE Std C95.1-2019.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan jarak 1,5 m dari kawat dipole HF 100 W pasti aman hanya dari rumus far-field.</p>
  </details>
  <details>
  <summary><h3>F. Pemasangan Rambu, Jarak Sentuh, dan Faktor Siklus Kerja (Duty Cycle)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah mitigasi praktis dan etika rekayasa keselamatan radiasi bagi operator pemancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reduksi paparan rata-rata 30 menit akibat siklus kerja modulasi SSB/CW dibanding pembawa FM kontinu.</p>
  <h4>Poin bahasan</h4><p>FM siaran: duty cycle = 100% kontinu; CW/SSB amatir HF: duty cycle rata-rata tipikal 20–40%; penggunaan pembatas fisik, isolasi ujung, dan prosedur *lock-out/tag-out* sebelum memanjat menara.</p>
  <h4>Definisi &amp; notasi</h4><p>D_c = T_aktif / T_total faktor siklus kerja (0 &lt; D_c ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_avg = P_peak · D_c; r_aman(D_c) = r_aman(100%) · √D_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pemancar HF 100 W dioperasikan dalam mode SSB suara (duty cycle rata-rata ≈ 20% dalam jendela perata-rataan), daya rata-rata termal turun menjadi 20 W sehingga jarak eksposur ekuivalen berkurang sebesar √0,2 = 0,447×. Sebaliknya, pemancar siaran FM 1 kW beroperasi 100% sehingga wajib dihitung penuh 1.000 W. Latihan: hitung daya rata-rata mode FT8 digital dengan siklus transmisi 50% pada pemancar 100 W.</p>
  <h4>Batas Cakupan</h4><p>Mode digital kontinu (mis. RTTY, FM) harus dihitung pada duty cycle 100%.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keselamatan untuk keseluruhan desain Bab 16–17. <em>Sumber:</em> FCC OET Bulletin 65 (1997); ICNIRP (2020).</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor pengurang duty cycle SSB saat pemancar justru sedang menyalurkan pembawa nada uji kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus I: Merancang Antena Pemancar Dipole Pita FM (100 MHz, 1 kW)</h2></summary>
<p><strong>Catatan:</strong> Bab integrasi penuh pertama: menggabungkan seluruh bab sebelumnya untuk merancang, mencocokkan, mengaudit efisiensi, serta memetakan zona aman satu antena pemancar siaran FM 100 MHz berdaya 1 kW.</p>
  <details>
  <summary><h3>A. Spesifikasi Proyek &amp; Dimensi Fisik Dipole Tabung Aluminium</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter masukan lengkap serta menghitung panjang potong fisik dipole FM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan panjang potong total L_res dan dimensi elemen untuk dipole FM 100 MHz dari tabung aluminium 12 mm.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: f₀ = 100 MHz, P_tx = 1.000 W kontinu, Z₀ = 50 Ω, target VSWR ≤ 1,25; panjang gelombang λ = 2,9979 m; L_ideal = 1,4990 m; pemilihan tabung aluminium d = 12 mm (a = 6 mm); koreksi faktor pemendekan 0,95 → L_res = 1,424 m (masing-masing lengan 71,2 cm dikurangi setengah celah catu).</p>
  <h4>Definisi &amp; notasi</h4><p>L_lengan = (L_res − g)/2; celah feedpoint g = 20 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = c/f₀ = 2,9979 m; L_res = 0,95(λ/2) = 1,424 m; L_lengan = (1.424 − 20)/2 = 702 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f₀ = 100 MHz, dengan dua tabung aluminium diameter 12 mm dipotong masing-masing 702 mm dan dipasang terpisah celah 20 mm, diperoleh total rentang ujung-ke-ujung 1.424 mm (tepat 0,475λ) dengan rasio kelangsingan L/d = 119. Latihan: hitung ulang panjang lengan jika frekuensi siaran digeser ke 88,0 MHz (ujung bawah pita FM).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci gambar baut tahan karat, dudukan isolator UV, atau penangkal petir tiang (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Memakai rumus Bab 1B, Bab 4D, dan Bab 10A dalam satu desain utuh. <em>Sumber:</em> Balanis (2016, Bab 4 &amp; 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memotong masing-masing lengan 750 mm tepat λ/4 sehingga antena resonan di ~94 MHz alih-alih 100 MHz.</p>
  </details>
  <details>
  <summary><h3>B. Neraca Daya, Efisiensi Radiasi, dan Pemilihan Kabel Umpan</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit setiap watt daya dari keluaran penguat pemancar 1 kW sampai benar-benar lepas ke udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel neraca daya lengkap (rugi kabel, rugi pantul, rugi kulit aluminium, dan P_rad akhir).</p>
  <h4>Poin bahasan</h4><p>Rugi kulit aluminium δ = 8,51 μm, R_s = 3,36 mΩ → R_loss = 0,0634 Ω → e_cd = 99,91%; pembandingan kabel koaksial 50 m standar (2,0 dB rugi → sisa 631 W) vs kabel heliks 7/8″ (0,65 dB rugi → sisa 861 W).</p>
  <h4>Definisi &amp; notasi</h4><p>P_ant [W] daya masuk terminal antena; P_rad [W] daya terpancar.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_rad = P_tx · 10^{−αl/10} · (1 − |Γ|²) · e_cd.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kabel heliks beredaman total 0,65 dB (efisiensi 86,1%), pencocokan hingga |Γ| = 0,05 (e_r = 99,75%), dan e_cd = 99,91%, dari P_tx = 1.000 W diperoleh P_ant = 861,0 W dan P_rad = 858,1 W (EIRP = 1.408 W). Bila dihitung ideal tanpa rugi kabel, EIRP puncak adalah 1.639,5 W. Latihan: hitung penghematan listrik per hari (kWh) jika rugi kabel turun dari 369 W ke 139 W pada operasi siaran 24 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung konsumsi daya PLN oleh penguat akhir (efisiensi DC-to-RF PA).</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 7B–7E dan Bab 8E. <em>Sumber:</em> Pozar (2012, Bab 2); Balanis (2016, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan EIRP menggunakan 1.000 W langsung di terminal pemancar tanpa mengurangkan rugi kabel menara.</p>
  </details>
  <details>
  <summary><h3>C. Pencocokan 73 Ω → 50 Ω dan Balun Arus pada 100 MHz</h3></summary>
  <p><strong>Catatan:</strong> Memilih solusi matching paling andal untuk daya kontinu 1 kW di puncak menara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dan memilih antara jaringan-L, transformator λ/4, dan gamma-match untuk pemancar FM 1 kW.</p>
  <h4>Poin bahasan</h4><p>Evaluasi jaringan-L (L = 54,12 nH, C = 14,80 pF; kompak namun sensitif kapasitansi parasit dan tegangan puncak C); evaluasi transformator λ/4 (Z_T = 60,47 Ω); evaluasi balun selongsong bazooka 1:1 (l ≈ 0,75 m × VF) untuk menekan arus common-mode pada kabel luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan puncak di terminal resonan V_maks = √(2 × 50 × 1.000) = 316,2 V (saat cocok).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek arus puncak pada matching seri L = 54,12 nH: I_maks = √(2×1.000/50) = 6,32 A puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dipole dihubungkan langsung ke kabel 50 Ω melalui balun arus 1:1 (tanpa matching), diperoleh VSWR = 1,463 (daya pantul 3,53% = 35,3 W). Dengan menambahkan jaringan-L ber-Q rendah (L = 54,12 nH, C = 14,80 pF tegangan rating ≥ 1 kV RF), VSWR turun ke ≤ 1,10 (RL ≥ 26 dB) dan menekan harmonik ke-2 (200 MHz). Latihan: hitung reaktansi induktor 54,12 nH pada harmonik ke-2 (200 MHz).</p>
  <h4>Batas Cakupan</h4><p>Desain selungkup tahan cuaca dan pendinginan komponen RF masuk ke ranah Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 12 dan Bab 13A–13E. <em>Sumber:</em> Pozar (2012, Bab 5); Stutzman &amp; Thiele (2012, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor keramik tegangan rendah biasa pada jaringan matching pemancar 1 kW sehingga langsung terbakar saat menyala.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Medan Jauh, Cakupan Garis Pandang, dan Anggaran Tautan FM</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kuat medan E_rms di kota penerima dan jarak garis pandang radio berdasarkan tinggi menara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi kuat medan E_rms pada jarak 1 km dan 10 km serta daya terima di antena penerima standar.</p>
  <h4>Poin bahasan</h4><p>EIRP konservatif (1.408 W dengan kabel heliks) vs ideal (1.639,5 W); kuat medan E_rms(1 km) = 0,206 V/m (1.408 W) vs 0,222 V/m (1.639,5 W); pada jarak 10 km, E_rms ≈ 20,6 mV/m (86,3 dBμV/m); batas cakrawala radio d_LOS ≈ 4,12(√h_t + √h_r) km.</p>
  <h4>Definisi &amp; notasi</h4><p>E[dBμV/m] = 20 log₁₀(E[V/m] × 10⁶); d_LOS [km] jarak garis pandang dengan faktor k = 4/3.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_rms(r) = √(30 · EIRP) / r; d_LOS = 4,12 (√h_t + √h_r) km (h dalam meter).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada menara pemancar setinggi h_t = 60 m dan antena penerima h_r = 2 m, jarak cakrawala radio d_LOS = 4,12(7,75 + 1,41) = 37,7 km. Di jarak 10 km (ruang bebas), EIRP = 1.408 W menghasilkan E_rms = √(30×1.408)/10.000 = 0,0206 V/m (+86,3 dBμV/m), jauh di atas ambang penerima FM mono/stereo (~48–60 dBμV/m). Latihan: hitung kuat medan di jarak 30 km (dBμV/m).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan difraksi bukit, redaman gedung beton, atau *fading* multipath perkotaan.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 5A, Bab 8D, dan Bab 8E. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 4); Balanis (2016, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kuat medan ruang bebas tetap terpenuhi di balik bukit tinggi tanpa mengecek garis pandang radio.</p>
  </details>
  <details>
  <summary><h3>E. Audit Zona Keselamatan Radiasi Stasiun Pemancar FM 1 kW</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan radius pagar peringatan dan prosedur kerja aman bagi teknisi menara FM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta jarak aman publik dan pekerja terhadap ICNIRP 2020 dan FCC OET 65.</p>
  <h4>Poin bahasan</h4><p>Evaluasi dengan EIRP penuh 1.639,5 W (batas konservatif tanpa rugi kabel): r_pub = 8,08 m (2 W/m²), r_occ = 3,61 m (10 W/m²); verifikasi r_occ = 3,61 m &gt; r_ff = 1,35 m sehingga rumus far-field valid penuh; penerapan faktor pantul atap datar konservatif (2,56× pada S) menaikkan r_pub ke 12,9 m.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona eksklusi terkendali (khusus pekerja terlatih dengan prosedur LOTO); zona umum tak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_pub,atap = √(1.639,5 × 2,56 / (4π × 2,0)) = 12,93 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dipole FM dipasang di puncak menara setinggi 60 m (di atas permukaan tanah), jarak vertikal ke publik di tanah jauh melampaui 8,08 m (S di tanah &lt; 0,04 W/m²). Namun teknisi yang berada dalam radius 3,6 m dari antena aktif wajib mematikan pemancar terlebih dahulu. Latihan: hitung rapat daya di permukaan tanah tepat 10 m di bawah dipole bila arah bawah merupakan null pola (|F(0°)| ≈ 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan survei ukur wajib dengan probe RF terkalibrasi bila ada beberapa antena pemancar lain di menara yang sama.</p>
  <h4>Keterkaitan</h4><p>Integrasi langsung standar keselamatan Bab 15B–15D. <em>Sumber:</em> ICNIRP (2020); FCC OET Bulletin 65 (1997).</p>
  <h4>Kesalahan umum</h4><p>Lupa menjumlahkan kontribusi paparan dari pemancar lain (mis. TV/seluler) yang menumpang di menara yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus II: Merancang Antena Pemancar Dipole Pita HF (14,1 MHz, 100 W)</h2></summary>
<p><strong>Catatan:</strong> Bab integrasi penuh kedua: merancang dipole kawat tembaga HF 20 meter yang tujuh kali lebih panjang, sangat dipengaruhi oleh tanah nyata, dan memiliki risiko medan dekat reaktif.</p>
  <details>
  <summary><h3>A. Spesifikasi Proyek &amp; Dimensi Fisik Dipole Kawat Tembaga HF 20 m</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran potong kawat dan mengevaluasi efek isolasi cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang fisik dipole 14,1 MHz untuk kawat tembaga telanjang vs berisolasi PVC tipis.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: f₀ = 14,1 MHz (pita 14,0–14,35 MHz, BW = 350 kHz = 2,48%), P_tx = 100 W, Z₀ = 50 Ω; λ = 21,262 m; L_ideal = 10,631 m; kawat tembaga diameter 2 mm (a = 1 mm, L/d = 5.050); koreksi end-effect 0,95 → L_res = 10,099 m (5,05 m tiap lengan).</p>
  <h4>Definisi &amp; notasi</h4><p>L_ekstra = 0,25 m cadangan lipatan kawat tiap ujung untuk penyetelan lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_res = 0,95(c / 2f₀) = 10,099 m; dengan jaket PVC (VF ≈ 0,97) → L_PVC ≈ 9,80 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemotongan awal kawat tembaga 2 mm, setiap lengan dipotong 5,30 m lalu dilipat balik 25 cm pada isolator ujung (panjang aktif 5,05 m) sehingga memudahkan pemanjangan atau pemendekan saat penyetelan dengan VNA tanpa memotong ulang. Latihan: berapa cm perubahan panjang total agar frekuensi resonansi bergeser dari 14,00 MHz ke 14,175 MHz?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas beban tarik mekanis, sag kawat (*catenary curve*), atau beban angin es (Bidang 04/10).</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 1B, Bab 10A, dan Bab 10C. <em>Sumber:</em> Balanis (2016, Bab 8); Stutzman &amp; Thiele (2012, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memotong kawat pas tanpa menyisakan ujung lipat untuk koreksi efek tanah dan pohon di sekitar lokasi.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Efek Tanah Nyata dan Ketinggian Pemasangan Ideal (h = 10,6 m)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pola elevasi dan rugi tanah pada ketinggian h = λ/4 (5,3 m) vs h = λ/2 (10,6 m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tinggi pemasangan optimal dipole HF sesuai target komunikasi jarak menengah vs jarak jauh (DX).</p>
  <h4>Poin bahasan</h4><p>Pada h = 5,3 m (λ/4), puncak radiasi mengarah hampir tegak lurus ke atas (NVIS, sudut elevasi tinggi ~70–90°, cocok jangkauan 0–500 km); pada h = 10,6 m (λ/2), puncak berkas turun ke sudut elevasi ψ = 30° (ideal pantulan ionosfer jarak jauh &gt; 1.500 km!).</p>
  <h4>Definisi &amp; notasi</h4><p>NVIS (Near Vertical Incidence Skywave) vs DX sudut rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>sinψ_maks = λ/(4h): h = λ/2 → ψ_maks = 30°; h = λ/4 → ψ_maks = 90° (zenith).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tanah rata-rata (ε_r = 13, σ = 0,005 S/m, |Γ_⊥| ≈ 0,77 di ψ = 30°), menaikkan dipole 14,1 MHz dari 5 m ke 10,6 m menurunkan sudut elevasi puncak secara drastis sekaligus memangkas rugi tanah medan dekat sehingga menaikkan efisiensi radiasi praktis mendekati 95%+. Latihan: tentukan sudut elevasi puncak bila tiang hanya sanggup setinggi 7,1 m (h = λ/3).</p>
  <h4>Batas Cakupan</h4><p>Sudut lompatan optimum aktual juga bergantung pada ketinggian lapisan ionosfer F2 (musim &amp; aktivitas matahari).</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 14A, 14C, dan 14E. <em>Sumber:</em> Balanis (2016, Bab 4); Stutzman &amp; Thiele (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengeluhkan dipole HF 20 m &#x27;tuli untuk DX&#x27; padahal kawatnya hanya digantung setinggi 3 meter di atas tanah.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Konduktor, Bandwidth 20 m, dan Sistem Pencatu Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit kecukupan bandwidth 350 kHz pita 20 m dan merancang balun arus 1:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa dipole kawat 2 mm cukup lebar untuk mencakup seluruh pita 14,0–14,35 MHz dengan VSWR ≤ 1,5.</p>
  <h4>Poin bahasan</h4><p>Rugi kulit tembaga δ = 17,60 μm, R_s = 0,98 mΩ → R_loss = 0,787 Ω → e_cd = 98,93%; pencatuan langsung via balun arus 1:1 (L_cm ≥ 5,64 μH, X_cm ≥ 500 Ω) dan kabel koaksial 50 Ω beredaman rendah (mis. 0,018 dB/m × 30 m = 0,54 dB).</p>
  <h4>Definisi &amp; notasi</h4><p>EIRP_hf = P_ant · D_half · e_cd [W].</p>
  <h4>Rumus &amp; prosedur</h4><p>P_ant = 100 × 10^{−0,054} = 88,3 W; P_rad = 88,3 × 0,9647 × 0,9893 = 84,3 W (EIRP ≈ 138 W; ideal tanpa rugi kabel 162,3 W).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ujung pita 14,00 MHz dan 14,35 MHz (±175 kHz = ±1,24% dari f₀), dipole kawat 2 mm yang ditala tepat di tengah 14,175 MHz tetap memiliki VSWR &lt; 1,6 di seluruh pita tanpa perlu antenna tuner eksternal. Latihan: hitung arus puncak RF di feedpoint pada P_rad = 84,3 W dan R_rad = 73,1 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas operasi multiband dengan trap atau koil beban.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 6E, Bab 7C, Bab 12B, dan Bab 13A. <em>Sumber:</em> Balanis (2016, Bab 8); Pozar (2012, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel koaksial tipis RG-58 sepanjang 50 m pada 14 MHz atau memasang konektor tak tahan air di titik catu.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Tegangan Ujung RF dan Jarak Aman Sentuh pada HF 100 W</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya fisik nyata berupa tegangan tinggi di kedua ujung isolator kawat dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan tegangan puncak RF di ujung dipole terbuka dan menyusun langkah aman medan dekat HF.</p>
  <h4>Poin bahasan</h4><p>Impedansi karakteristik ekuivalen dipole Z_0a ≈ 986 Ω (dari Bab 10B); arus puncak di tengah I₀ = 1,65 A (untuk 100 W); taksiran tegangan puncak di ujung terbuka V_ujung ≈ I₀ · Z_0a ≈ 1.600 V puncak (bisa memicu luka bakar RF seketika bila tersentuh!); evaluasi keamanan ICNIRP 2020 (E_lim = 47,06 V/m).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan ujung gelombang berdiri V_ujung; jarak reaktif λ/(2π) = 3,38 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ujung ≈ I₀ · Z_0a (orde magnitudo pada ujung terbuka berfaktor Q tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemancar 100 W kontinu (I₀ = √(2×100/73,13) = 1,65 A), tegangan ujung kawat diperkirakan mencapai orde ~1,5–1,6 kV puncak. Oleh karena rumus far-field ICNIRP (r_pub = 1,48 m) berada di dalam zona reaktif (3,38 m), penempatan aman mewajibkan kedua ujung kawat berada minimal &gt; 4 m di atas jangkauan orang. Latihan: taksir tegangan ujung apabila daya dinaikkan ke 1.000 W.</p>
  <h4>Batas Cakupan</h4><p>Taksiran I₀·Z_0a bersifat orde magnitudo; nilai eksak tergantung rugi corona dan kapasitansi isolator.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 10B dan Bab 15E. <em>Sumber:</em> ICNIRP (2020); Balanis (2016, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira daya &#x27;hanya 100 W&#x27; tidak mungkin menimbulkan tegangan berbahaya atau luka bakar RF di ujung kawat.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Lintas Studi Kasus: Dipole FM (100 MHz) vs Dipole HF (14,1 MHz)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum dalam satu matriks kuantitatif bagaimana perbedaan skala panjang gelombang 7,09× mengubah semua keputusan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sebab fisis di balik perbedaan ukuran, bandwidth, matching, pengaruh tanah, dan audit aman kedua sistem.</p>
  <h4>Poin bahasan</h4><p>Perbandingan simetris: λ (3,0 m vs 21,3 m), L_res (1,42 m vs 10,1 m), L/d (119 vs 5.050), δ kulit (8,5 μm Al vs 17,6 μm Cu), e_cd (99,9% vs 98,9%), r_ff (1,35 m vs 9,60 m), EIRP ideal (1.640 W vs 162 W), dan batas dominan aman RF (medan jauh 8,08 m vs medan dekat/kontak).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks sintesis desain elektrodinamika terpadu.</p>
  <h4>Rumus &amp; prosedur</h4><p>FSPL perbandingan: FM 10 km = 92,45 dB vs HF 1.000 km = 115,43 dB (ruang bebas).</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun jarak HF 100 kali lebih jauh (1.000 km vs 10 km), FSPL HF hanya 22,98 dB lebih besar karena faktor λ² (keuntungan 17,0 dB akibat λ tujuh kali lebih panjang!). Latihan: hitung perbandingan luas area efektif A_em dipole HF terhadap dipole FM.</p>
  <h4>Batas Cakupan</h4><p>FSPL HF 1.000 km adalah pembanding ruang bebas, belum memasukkan pantulan dan redaman D-layer ionosfer.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak integrasi sebelum verifikasi ukur dan sintesis cabang di Bab 18. <em>Sumber:</em> Balanis (2016, Bab 2 &amp; 4); Stutzman &amp; Thiele (2012, Bab 3 &amp; 4).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan intuisi desain mekanis dan keselamatan VHF secara mentah-mentah ke instalasi kawat HF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Verifikasi Pengukuran (IEEE 149-2021) &amp; Sintesis Cabang Elektrodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguraikan prosedur validasi hasil rancangan dengan alat ukur nyata sesuai IEEE Std 149-2021 sekaligus merangkum seluruh perjalanan sembilan buku cabang Elektrodinamika Klasik dan Relativistik.</p>
  <details>
  <summary><h3>A. Pengukuran Impedansi, VSWR, dan Frekuensi Resonansi dengan VNA</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa antena nyata hasil pemotongan memenuhi spesifikasi S₁₁ dan bandwidth.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan prosedur kalibrasi dan pengukuran S₁₁ lapangan menggunakan VNA portabel.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi SOL di ujung kabel uji; sapuan frekuensi ±15% di sekitar f₀; pencatatan f_res (saat Im[Z_in] = 0), R_in(f_res), dan bandwidth VSWR ≤ 1,5; pencegahan efek kopling tubuh operator saat mengukur antena VHF/HF.</p>
  <h4>Definisi &amp; notasi</h4><p>f_res terukur; Δf_VSWR≤1,5 bandwidth terukur; standar kalibrasi Short–Open–Load.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan koreksi panjang: L_baru = L_lama × (f_res,ukur / f_target).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dipole FM dipotong L_lama = 1,424 m namun hasil ukur VNA menunjukkan resonansi di f_res,ukur = 96,5 MHz (terlalu panjang), maka panjang baru yang tepat adalah L_baru = 1,424 × (96,5/100) = 1,374 m (potong 2,5 cm per lengan!). Latihan: tentukan apakah dipole HF yang beresonansi di 14,4 MHz harus diperpanjang atau dipotong agar tepat di 14,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>VNA hanya mengonfirmasi kecocokan impedansi (bukan menjamin tidak ada rugi ohmik tinggi — sebuah dummy load 50 Ω juga ber-VSWR 1,0!).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus desain Bab 1E dan Bab 12F. <em>Sumber:</em> IEEE Std 149-2021; Pozar (2012, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan antena &#x27;pasti efisien memancar&#x27; hanya karena VNA menunjukkan VSWR = 1,05.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Pola Radiasi dan Metode Perbandingan Gain (IEEE 149-2021)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan arah pancaran dan gain aktual sesuai prediksi teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat jarak uji medan jauh, penekanan pantulan tanah, dan metode gain-comparison dengan antena standar.</p>
  <h4>Poin bahasan</h4><p>Jarak minimal rentang uji r ≥ 2D_ant²/λ; metode tiga antena atau metode substitusi dipole referensi (0 dBd); pemilihan ruang anechoic (untuk VHF/UHF) vs *open-area test site* (OATS) untuk HF.</p>
  <h4>Definisi &amp; notasi</h4><p>Autotest AUT (Antenna Under Test); antena referensi standar (standard gain antenna).</p>
  <h4>Rumus &amp; prosedur</h4><p>G_AUT[dBi] = G_ref[dBi] + (P_r,AUT[dBm] − P_r,ref[dBm]).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila antena referensi memiliki G_ref = 2,15 dBi dan menghasilkan daya terima −30,0 dBm sedangkan AUT menghasilkan −30,3 dBm pada daya pancar serta posisi identik, maka G_AUT = 2,15 − 0,3 = +1,85 dBi. Latihan: sebutkan dua sumber ketidakpastian utama pada pengujian pola di ruang terbuka.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran pola HF secara penuh sulit dilakukan di permukaan tanah dan sering membutuhkan pemetaan penerbangan drone atau validasi simulasi MoM.</p>
  <h4>Keterkaitan</h4><p>Menutup verifikasi teoretis Bab 5 dan Bab 8. <em>Sumber:</em> IEEE Std 149-2021; Balanis (2016, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengukur pola radiasi dipole FM pada jarak 1 m (di dalam Fresnel) atau dekat dinding beton reflektif.</p>
  </details>
  <details>
  <summary><h3>C. Survei Medan Keselamatan RF Lapangan dengan Probe Isotropik</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi perhitungan zona eksklusi keselamatan Bab 15 dengan pengukuran instrumen aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur survei probe E dan H isotropik beserta anggaran ketidakpastian alat.</p>
  <h4>Poin bahasan</h4><p>Penggunaan probe isotropik 3-sumbu (menjumlahkan √(E_x² + E_y² + E_z²)); pengukuran terpisah probe E dan probe H di medan dekat HF (&lt;30 MHz); perata-rataan spasial (tinggi badan) dan temporal (30 menit untuk ICNIRP 2020); penambahan margin ketidakpastian alat (tipikal ±1–3 dB).</p>
  <h4>Definisi &amp; notasi</h4><p>E_iso = √(E_x² + E_y² + E_z²); faktor ketidakpastian U_ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_konservatif = S_ukur × 10^{U_ukur/10}.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika probe di dekat pagar stasiun FM membaca S_ukur = 1,4 W/m² dengan ketidakpastian kalibrasi U = ±1,5 dB (faktor 1,41), maka batas atas konservatif adalah 1,4 × 1,41 = 1,98 W/m²—nyaris menyentuh ambang publik 2,0 W/m² sehingga pagar perlu dimundurkan! Latihan: hitung rasio S_konservatif/S_lim untuk pembacaan 1,0 W/m² dengan U = ±2,0 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi resmi otoritas keselamatan radiasi setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup verifikasi keselamatan Bab 15–17. <em>Sumber:</em> ICNIRP (2020); IEEE Std C95.1-2019; FCC OET Bulletin 65 (1997).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan antena penerima terarah tunggal tanpa memperhitungkan polarisasi saat melakukan survei keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Diagnostik: Menangani Anomali Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gejala penyimpangan alat ukur ke akar penyebab fisik di dalam teori elektrodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis empat masalah lapangan klasik antena pemancar berdasarkan gejala impedansi dan pola.</p>
  <h4>Poin bahasan</h4><p>Gejala 1: f_res bergeser turun tajam saat hujan (penyerapan air/perubahan ε_r isolator); Gejala 2: VSWR berubah saat menyentuh atau menggulung kabel koaksial (arus common-mode akibat balun gagal!); Gejala 3: R_in tinggi tak wajar disertai panas lokal (sambungan korosi); Gejala 4: interferensi ke peralatan audio terdekat (medan dekat kuat/I_cm).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik sebab-akibat berbasis gejala terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tes cepat arus common-mode: geser tangan atau cincin ferit sepanjang kabel koaksial; jika Δf_res ≈ 0 dan ΔVSWR ≈ 0 maka I_cm terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila VSWR pemancar HF melompat dari 1,3 menjadi 2,1 hanya karena kabel koaksial dipindah posisinya 1 meter di lantai, itu bukti pasti adanya arus common-mode tinggi di luar perisai kabel (solusi: perkuat reaktansi balun arus 1:1 sesuai Bab 13A). Latihan: diagnosis kemungkinan penyebab jika antena FM tiba-tiba menunjukkan R_in ≈ 150 Ω dan memicu proteksi VSWR hanya saat hujan deras.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala fisik antena dan saluran umpan, bukan kerusakan sirkuit internal radio pemancar.</p>
  <h4>Keterkaitan</h4><p>Mengikat teori Bab 4E, Bab 7C, Bab 10C, dan Bab 13A ke praktik pemecahan masalah. <em>Sumber:</em> Stutzman &amp; Thiele (2012, Bab 6); Balanis (2016, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Langsung memotong ulang panjang kawat ketika masalah sebenarnya adalah kegagalan balun atau kebocoran air di konektor.</p>
  </details>
  <details>
  <summary><h3>E. Peta Sintesis Cabang Elektrodinamika Klasik dan Relativistik (Buku 01–09)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan benang merah utuh sembilan buku dalam rumpun ini agar pembaca melihat kesatuan teori medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kontribusi tiap buku (Buku 01 hingga Buku 09) ke dalam satu struktur logika utuh dari hukum Maxwell hingga pemancar nyata.</p>
  <h4>Poin bahasan</h4><p>Buku 01 (Arus pergeseran &amp; persamaan Maxwell lengkap); Buku 02 (Gelombang bidang, polarisasi, &amp; Poynting); Buku 03 (Potensial skalar/vektor &amp; gauge); Buku 04 (Potensial terlambat); Buku 05 (Radiasi muatan bergerak Liénard–Wiechert); Buku 06 (Radiasi multipol &amp; hamburan); Buku 07 (Elektrodinamika relativistik kovarian A^μ, F^{μν}); Buku 08 (Radiasi sinkrotron &amp; batas klasik); Buku 09 (Studi kasus integrasi antena pemancar dipole).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesatuan medan–materi–relativitas dalam fisika klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai konseptual: (E, B) Maxwell → (V, A) Gauge Lorenz → Potensial Terlambat → Pola &amp; Impedansi Dipole → Sistem Pemancar Aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu antena dipole FM 100 MHz, keempat pilar muncul sekaligus: arus bolak-balik memancarkan gelombang (Buku 01–02), dihitung via potensial vektor terlambat (Buku 03–04), didominasi suku radiasi dipole listrik (Buku 06), diselaraskan dengan saluran transmisi, dan diaudit keselamatannya terhadap tubuh manusia (Buku 09). Latihan: sebutkan buku mana yang harus dibuka bila pembaca ingin menurunkan gaya Lorentz dalam bentuk kovarian 4-vektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan rumus buku-buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rumpun Elektrodinamika Klasik dan Relativistik secara konseptual. <em>Sumber:</em> Jackson (1999, Bab 6–12); Griffiths (2024, Bab 7–12).</p>
  <h4>Kesalahan umum</h4><p>Memandang setiap buku dalam rumpun sebagai topik terpisah tanpa kaitan kausal satu sama lain.</p>
  </details>
  <details>
  <summary><h3>F. Jembatan ke Rumpun Berikutnya: Bahan Dielektrik/Magnetik &amp; Antena Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas akhir model ruang bebas dan mengantar pembaca menuju buku-buku rumpun berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topik lanjutan di luar cakupan Buku 09 dan memetakannya ke buku tujuan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Interaksi gelombang dengan bahan dispersif, dielektrik, dan ferit (rumpun berikut: Buku 10 dst., *Elektromagnetisme dalam Bahan Dielektrik dan Magnetik*); analisis mendalam taksonomi antena lengkap (Buku 35: antena array, Yagi-Uda, patch mikrostrip, horn, dan reflektor parabola); metode komputasi penuh FDTD/FEM.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi ruang bebas (ε₀, μ₀) ke medium material (ε(ω), μ(ω)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada medium linear: D = ε(ω)E dan B = μ(ω)H menggantikan ε₀, μ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Inti ferit yang kita pakai sebagai balun arus pada Bab 13A sebenarnya memiliki permeabilitas kompleks μ*(ω) = μ&#x27;(ω) − jμ&#x27;&#x27;(ω) yang membuang energi common-mode sebagai panas; penjelasan mikroskopik domain magnetik dan rugi histeresisnya diserahkan ke rumpun *Elektromagnetisme dalam Bahan Dielektrik dan Magnetik* (Buku 10+). Latihan: sebutkan dua antena lanjut di luar dipole yang dibahas di Buku 35.</p>
  <h4>Batas Cakupan</h4><p>Menjadi penunjuk arah bacaan lanjutan tanpa membuka derivasi baru.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 09 ke Buku 10 dan Buku 35 (cabang Elektromagnetisme). <em>Sumber:</em> Balanis (2016, Bab 1); Jackson (1999, Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan permeabilitas inti ferit balun bernilai konstan tanpa rugi di seluruh rentang HF hingga VHF.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Balanis, C. A. (2016). <em>Antenna Theory: Analysis and Design</em> (4th ed.). John Wiley &amp; Sons. ISBN 978-1-118-64206-1.</li>
  <li>FCC Office of Engineering and Technology. (1997). <em>OET Bulletin 65: Evaluating Compliance with FCC Guidelines for Human Exposure to Radiofrequency Electromagnetic Fields</em> (Ed. 97-01). Federal Communications Commission.</li>
  <li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge University Press.</li>
  <li>Harrington, R. F. (1993). <em>Field Computation by Moment Methods</em>. IEEE Press Series on Electromagnetic Waves.</li>
  <li>ICNIRP. (2020). Guidelines for limiting exposure to electromagnetic fields (100 kHz to 300 GHz). <em>Health Physics</em>, 118(5), 483–524. https://www.icnirp.org/cms/upload/publications/ICNIRPrfgdl2020.pdf</li>
  <li>IEEE Antennas and Propagation Society. (2013). <em>IEEE Std 145-2013: IEEE Standard for Definitions of Terms for Antennas</em>. IEEE.</li>
  <li>IEEE Antennas and Propagation Society. (2021). <em>IEEE Std 149-2021: IEEE Recommended Practice for Antenna Measurement</em>. IEEE.</li>
  <li>IEEE International Committee on Electromagnetic Safety. (2019). <em>IEEE Std C95.1-2019: IEEE Standard for Safety Levels with Respect to Human Exposure to Electric, Magnetic, and Electromagnetic Fields, 0 Hz to 300 GHz</em>. IEEE.</li>
  <li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (3rd ed.). John Wiley &amp; Sons.</li>
  <li>Kraus, J. D., &amp; Marhefka, R. J. (2002). <em>Antennas for All Applications</em> (3rd ed.). McGraw-Hill.</li>
  <li>Pozar, D. M. (2012). <em>Microwave Engineering</em> (4th ed.). John Wiley &amp; Sons.</li>
  <li>Schelkunoff, S. A., &amp; Friis, H. T. (1952). <em>Antennas: Theory and Practice</em>. John Wiley &amp; Sons.</li>
  <li>Stutzman, W. L., &amp; Thiele, G. A. (2012). <em>Antenna Theory and Design</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-470-57664-9.</li>
</ul>
