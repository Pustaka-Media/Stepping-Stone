<h1>Studi Kasus Radiasi: Mendeteksi Sinyal dari Langit</h1>

<h2>Daftar Bab Buku 39</h2>

<p><strong>Batas Cakupan:</strong> Studi integrasi cabang Gelombang Elektromagnetik dan Radiasi: jendela radio atmosfer, skala Jansky dan pendekatan Rayleigh–Jeans, antena parabola (luas efektif, FWHM, spillover, formula Ruze), arsitektur penerima radio dan derau Johnson–Nyquist, anggaran derau (noise budget) dan rumus kaskade Friis, persamaan radiometer dan SNR, polarisasi Stokes, mitigasi RFI, efek Doppler, propagasi plasma (dispersi DM, rotasi Faraday RM, sintilasi), deteksi pulsar dan garis HI 21 cm, pengantar interferometri (koordinat u-v, VLBI), emisi sinkrotron, CMB, serta tiga studi kasus terpadu. TIDAK membahas rekayasa instrumental radio astronomi mekanik penuh (rumpun Astronomi Observasional), tidak membahas evolusi bintang/kosmologi inflasi mendalam (cabang Astrofisika, Kosmologi, dan Relativitas), dan tidak mengulang penurunan persamaan Maxwell dasar.</p>

<p>Ringkasan arsitektur buku: 18 bab dan 91 subbab (Bab 1: 6 subbab; Bab 2–18: 5 subbab), merujuk Condon &amp; Ransom (2016), Griffiths (2024), dan Purcell &amp; Morin (2013).</p>

<ol>
<li>Bab 1: Jendela Radio Bumi dan Peta Deteksi Sinyal Langit (6 subbab)</li>
<li>Bab 2: Antena Parabola, Luas Efektif, dan Pola Berkas (5 subbab)</li>
<li>Bab 3: Arsitektur Penerima Radio dan Derau Johnson–Nyquist (5 subbab)</li>
<li>Bab 4: Anggaran Derau (Noise Budget) dan Rumus Kaskade Friis (5 subbab)</li>
<li>Bab 5: Persamaan Radiometer dan Signal-to-Noise Ratio (SNR) (5 subbab)</li>
<li>Bab 6: Polarisasi Gelombang, RFI, dan Efek Doppler (5 subbab)</li>
<li>Bab 7: Propagasi Gelombang EM dalam Plasma Antarbintang (5 subbab)</li>
<li>Bab 8: Deteksi Pulsar: Sinyal Periodik dari Langit (5 subbab)</li>
<li>Bab 9: Garis Hidrogen Netral 21 cm dan Pengamatan Spektral (5 subbab)</li>
<li>Bab 10: Pengantar Interferometri Radio dan Baseline Dua Elemen (5 subbab)</li>
<li>Bab 11: Bidang (u, v) dan Teorema van Cittert–Zernike (5 subbab)</li>
<li>Bab 12: Radiasi Sinkrotron dan Mekanisme Emisi Kosmik (5 subbab)</li>
<li>Bab 13: Radiasi Latar Gelombang Mikro Kosmik (CMB) (5 subbab)</li>
<li>Bab 14: Studi Kasus 1: Perancangan Noise Budget Teleskop 1,4 GHz (5 subbab)</li>
<li>Bab 15: Studi Kasus 2: Pencarian Pulsar Baru di Pita 400–800 MHz (5 subbab)</li>
<li>Bab 16: Studi Kasus 3: Deteksi Sinyal Terbatas Teknologi (SETI) &amp; Transien (5 subbab)</li>
<li>Bab 17: Kalibrator Langit Terang: Matahari, Jupiter, dan Cassiopeia A (5 subbab)</li>
<li>Bab 18: Rekapitulasi Rumus, Kesalahan Umum, dan Peta Cabang Gelombang EM (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Jendela Radio Bumi dan Peta Deteksi Sinyal Langit</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menghubungkan teori gelombang EM dengan tantangan mendeteksi sinyal astronomis ultra-lemah dalam satuan Jansky.</p>
  <details>
  <summary><h3>A. Jendela Frekuensi Radio pada Atmosfer Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rentang frekuensi yang menembus ionosfer dan troposfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang gelombang batas jendela radio dan menjelaskan peran ionosfer serta uap air.</p>
  <h4>Poin bahasan</h4><p>Batas bawah ~10–30 MHz (pantulan plasma ionosfer); batas atas ~100–300 GHz (serapan H₂O dan O₂); jendela cm–m.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan fundamental: λ = c / f, dengan c = 2,998 × 10⁸ m/s (Griffiths, 2024; Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi frekuensi ke panjang gelombang sebelum memilih jenis antena (Condon &amp; Ransom, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis HI 1420,40575 MHz memiliki λ = 21.11 cm. Pada 100 MHz, λ = 3.00 m sehingga butuh antena dipol besar. Latihan: Hitung λ pada 10 GHz dan 30 MHz.</p>
  <h4>Batas Cakupan</h4><p>Model kimia atmosfer atas rinci berada di rumpun Fisika Atmosfer.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan bagi Bab 2 (antena), Bab 9 (garis 21 cm), dan Bab 10 (interferometri).</p>
  <h4>Kesalahan umum</h4><p>Menganggap atmosfer Bumi transparan penuh untuk seluruh frekuensi radio.</p>
  </details>
  <details>
  <summary><h3>B. Skala Kerapatan Fluks Jansky (Jy) dan Daya Ultra-Lemah</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kecilnya daya radiasi kosmik dibanding telekomunikasi sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi Jansky ke W m⁻² Hz⁻¹ dan menghitung daya terima.</p>
  <h4>Poin bahasan</h4><p>1 Jy = 10⁻²⁶ W m⁻² Hz⁻¹; perbandingan sumber terang (ribuan Jy) vs lemah (mJy–µJy).</p>
  <h4>Definisi &amp; notasi</h4><p>P = S · A_eff · B dalam Watt (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversi kerapatan fluks dari Jy ke SI: S_SI = S_Jy × 10⁻²⁶ W m⁻² Hz⁻¹; 2) Kalikan dengan luas efektif A_eff (m²) untuk memperoleh daya per Hz; 3) Kalikan dengan lebar pita B (Hz) sehingga diperoleh daya terima P dalam Watt (Condon &amp; Ransom, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber 1 Jy pada B = 100 MHz membawa F = 1.0e-18 W/m². Pada A_eff = 200 m², daya masuk hanya 2,0 × 10⁻¹⁶ W. Latihan: Hitung daya dari sumber 5 mJy pada A_eff = 500 m² dan B = 20 MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fotometri optik skala magnitudo.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam SNR radiometer Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 10⁻²⁶ saat memasukkan nilai fluks Jansky.</p>
  </details>
  <details>
  <summary><h3>C. Kecerahan Spesifik (Brightness) dan Transfer Radiasi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fluks terintegrasi S_ν dari intensitas spesifik I_ν.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan hubungan S_ν dengan integral I_ν dan menjelaskan kedalaman optik τ.</p>
  <h4>Poin bahasan</h4><p>Kecerahan I_ν (W m⁻² Hz⁻¹ sr⁻¹); I = I₀ e⁻τ + S_ν(1−e⁻τ); tipis vs tebal optis.</p>
  <h4>Definisi &amp; notasi</h4><p>S_ν = ∫ I_ν cos θ dΩ; sumber titik: S_ν ≈ I_ν · Ω_src (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi τ: τ ≪ 1 tipis optis; τ ≫ 1 tebal optis mendekati benda hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Awan homogen bersuhu kecerahan sumber 100 K dan τ = 0,2 tanpa latar menghasilkan T_B = 100(1 − e⁻⁰·²) = 18,1 K. Latihan: Hitung T_B jika τ = 5,0.</p>
  <h4>Batas Cakupan</h4><p>Transfer radiasi relativistik dibahas di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Mendasari suhu kecerahan Bab 2 dan emisi sinkrotron.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan fluks S_ν (Jy) dengan kecerahan I_ν (Jy/sr).</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Rayleigh–Jeans untuk Gelombang Radio</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan linier intensitas–suhu pada frekuensi radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat hν ≪ k_B T dan menghitung kecerahan Rayleigh–Jeans.</p>
  <h4>Poin bahasan</h4><p>Fungsi Planck vs hν/(k_B T) ≪ 1; suhu kecerahan T_B = (λ² / 2k_B) I_ν.</p>
  <h4>Definisi &amp; notasi</h4><p>B_ν(T) ≈ 2 k_B T / λ², dengan k_B = 1,3806 × 10⁻²³ J/K (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi r = hν/(k_B T) ≪ 1 sebelum memakai Rayleigh–Jeans.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 1,4 GHz (λ = 0,214 m) dan T = 100 K, B_ν = 6.02e-20 W m⁻² Hz⁻¹ sr⁻¹. Latihan: Hitung hν/(k_B T) untuk CMB (2,73 K) pada 100 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi Bose–Einstein penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan derau benda hitam ke suhu antena Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai Rayleigh–Jeans pada sinar-X atau inframerah dingin.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum Radio: Sumber Termal vs Non-Termal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan indeks spektral α emisi bremsstrahlung dan sinkrotron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung α dari fluks dua frekuensi.</p>
  <h4>Poin bahasan</h4><p>S_ν ∝ ν^α; free-free datar (α ≈ −0,1); sinkrotron curam (α ≈ −0,7 hingga −0,8).</p>
  <h4>Definisi &amp; notasi</h4><p>α = ln(S₂/S₁) / ln(ν₂/ν₁) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pada dua frekuensi berjauhan lalu hitung α untuk identifikasi asal fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S₁ = 1,2 Jy (1,4 GHz) dan S₂ = 0,49 Jy (5,0 GHz) memberi α = -0.70 (sinkrotron). Latihan: Taksir fluks 10 GHz bila α = −0,1 dan S(1,4 GHz) = 2,0 Jy.</p>
  <h4>Batas Cakupan</h4><p>Populasi elektron energi tinggi AGN dibahas di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Acuan karakteristik sumber Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sumber radio mengikuti hukum Planck.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Terhadap Astronomi Instrumental dan Astrofisika</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan fokus buku pada fisika gelombang EM dan deteksi sinyal lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah topik cakupan buku dari rekayasa teleskop besar atau kosmologi.</p>
  <h4>Poin bahasan</h4><p>Fokus: noise budget, radiometer, pulsar/dispersi plasma, interferometri dasar; bukan desain mekanik parabola atau kosmologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis konsep medan EM, polarisasi, dan derau termal (Griffiths, 2024; Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku ini untuk verifikasi SNR; rujuk Astrofisika untuk evolusi bintang/galaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dispersi pulsa pulsar akibat plasma masuk propagasi EM di buku ini; interior bintang neutron di Astrofisika. Latihan: Pilah 3 topik (LNA noise, magnetosfer pulsar, pondasi parabola) ke disiplin tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan persamaan Maxwell dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka Bab 2 (antena radio).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan analisis derau penerima dengan interpretasi kosmologi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Antena Parabola, Luas Efektif, dan Pola Berkas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana reflektor parabola mengumpulkan foton lemah ke titik fokus beserta efisiensi dan resolusi sudutnya.</p>
  <details>
  <summary><h3>A. Luas Efektif (A_eff) dan Efisiensi Apertur (η_A)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa daya tertangkap selalu lebih kecil dari luas geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung A_eff dan gain direktivitas G.</p>
  <h4>Poin bahasan</h4><p>A_g = π(D/2)²; iluminasi, spillover, blokade, akurasi permukaan; η_A ≈ 0,5–0,7.</p>
  <h4>Definisi &amp; notasi</h4><p>A_eff = η_A π(D/2)²; G = 4π A_eff / λ² (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung luas geometris A_g = π(D/2)² dalam m²; 2) Kalikan dengan efisiensi apertur η_A untuk memperoleh A_eff; 3) Substitusikan A_eff dan panjang gelombang λ (m) ke rumus gain direktivitas G = 4π A_eff / λ² (Condon &amp; Ransom, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: D = 25 m, η_A = 0,60 → A_eff = 294.5 m². Pada λ = 0,214 m, G = 8.07e+04. Latihan: Hitung A_eff untuk D = 100 m, η_A = 0,65.</p>
  <h4>Batas Cakupan</h4><p>Distribusi arus feed horn corrugate dibahas di teknik gelombang mikro.</p>
  <h4>Keterkaitan</h4><p>Parameter utama SEFD Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai luas geometris penuh tanpa faktor η_A.</p>
  </details>
  <details>
  <summary><h3>B. Lebar Berkas Setengah Daya (FWHM) dan Resolusi Sudut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resolusi sudut akibat difraksi gelombang pada bukaan melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FWHM dalam derajat dan menit busur.</p>
  <h4>Poin bahasan</h4><p>Batas Rayleigh θ ≈ 1,22 λ / D; kompromi diameter piringan vs bidang pandang.</p>
  <h4>Definisi &amp; notasi</h4><p>FWHM (rad) ≈ 1,22 λ / D untuk iluminasi seragam (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi radian ke derajat dengan 180/π.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: D = 25 m, λ = 0,214 m → θ_FWHM = 0.60° (35.9 menit busur). Latihan: Berapa D untuk resolusi 1 menit busur pada λ = 21 cm?</p>
  <h4>Batas Cakupan</h4><p>Aberasi off-axis sekunder dibahas ringkas terpisah.</p>
  <h4>Keterkaitan</h4><p>Motivasi interferometri Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan piringan kecil ber-resolusi setara teleskop optik.</p>
  </details>
  <details>
  <summary><h3>C. Suhu Antena (T_A) dan Efisiensi Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi daya sinyal antena menjadi suhu derau ekivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_A dari fluks sumber titik S.</p>
  <h4>Poin bahasan</h4><p>T_A = P_ν / k_B; faktor 1/2 untuk polarisasi tunggal; sensitivitas Γ = A_eff / (2 k_B).</p>
  <h4>Definisi &amp; notasi</h4><p>T_A = (A_eff · S) / (2 k_B) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sensitivitas K/Jy untuk konversi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A_eff = 294.5 m² → Γ = 0.107 K/Jy. Sumber 10 Jy menaikkan T_A = 1.07 K. Latihan: Hitung T_A untuk S = 2,5 Jy, A_eff = 2000 m².</p>
  <h4>Batas Cakupan</h4><p>Polarisasi matriks Stokes penuh dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Input anggaran derau Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 1/2 pada polarisasi tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Sidelobe, Spillover, dan Derau Termal Tanah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebocoran radiasi termal bumi 300 K ke penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_spill terhadap T_sys.</p>
  <h4>Poin bahasan</h4><p>Edge taper −10 hingga −14 dB; radiasi 300 K dari tanah lewat spillover.</p>
  <h4>Definisi &amp; notasi</h4><p>T_spill ≈ f_spill · T_tanah (T_tanah ≈ 300 K) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih edge taper seimbang antara A_eff tinggi dan T_spill rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_spill = 0,05 pada T_tanah = 300 K memberi T_spill = 15 K. Latihan: Hitung T_spill jika f_spill ditekan ke 0,015.</p>
  <h4>Batas Cakupan</h4><p>Simulasi MoM strut subreflektor di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Masuk ke total T_sys Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengejar iluminasi tepi maksimal sambil mengabaikan T_spill.</p>
  </details>
  <details>
  <summary><h3>E. Toleransi Akurasi Permukaan Reflektor (Formula Ruze)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerugian fase akibat kekasaran panel parabola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi Ruze η_s dari σ dan λ.</p>
  <h4>Poin bahasan</h4><p>η_s = exp[−(4πσ/λ)²]; aturan σ ≤ λ/16.</p>
  <h4>Definisi &amp; notasi</h4><p>σ kesalahan permukaan rms (mm), λ panjang gelombang (mm) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan σ ≤ λ/16 agar efisiensi permukaan terjaga di atas ~54%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: σ = 5 mm pada λ = 210 mm memberi η_s = 0.914; pada λ = 30 mm anjlok ke 0.012. Latihan: Hitung σ maksimum agar η_s ≥ 0,80 pada λ = 30 mm.</p>
  <h4>Batas Cakupan</h4><p>Kontrol aktuator aktif panel tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai parabola jaring kasar pada pengamatan gelombang milimeter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Penerima Radio dan Derau Johnson–Nyquist</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rantai penerima dari feed horn, LNA, hingga pencampur heterodin dan derau termal dasarnya.</p>
  <details>
  <summary><h3>A. Derau Termal Johnson–Nyquist pada Resistor Hangat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya derau dasar akibat gerak termal elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung P_N = k_B T B dalam Watt dan dBm.</p>
  <h4>Poin bahasan</h4><p>Tegangan derau rms √(4 k_B T R B); daya maksimum sepadan P_N = k_B T B; −174 dBm/Hz (290 K).</p>
  <h4>Definisi &amp; notasi</h4><p>P_N = k_B · T · B; P(dBm) = 10 log₁₀(P/10⁻³) (Condon &amp; Ransom, 2016; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_N tidak bergantung pada R pada beban sepadan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T = 300 K, B = 10 MHz → P_N = 4.14e-14 W = -103.8 dBm. Pada 30 K turun 10 dB menjadi -113.8 dBm. Latihan: Hitung P_N untuk B = 50 MHz pada T = 77 K.</p>
  <h4>Batas Cakupan</h4><p>Derau 1/f dan shot noise semikonduktor dibahas di elektronika analog.</p>
  <h4>Keterkaitan</h4><p>Pondasi suhu derau Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira menurunkan R menghilangkan daya derau beban sepadan.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Penerima Superheterodin: LNA, Mixer, dan Filter IF</h3></summary>
  <p><strong>Catatan:</strong> Melacak konversi frekuensi RF ke IF dan menolak frekuensi bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung f_IF dan f_img dari f_RF dan f_LO.</p>
  <h4>Poin bahasan</h4><p>Peran LNA tahap pertama; mixer f_IF = |f_RF − f_LO|; image rejection filter.</p>
  <h4>Definisi &amp; notasi</h4><p>f_img = 2 f_LO − f_RF (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang filter RF sebelum mixer agar f_img tidak terlipat ke IF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_RF = 1420 MHz, f_LO = 1270 MHz → f_IF = 150 MHz dan f_img = 1120 MHz. Latihan: Hitung f_img jika f_LO = 1570 MHz.</p>
  <h4>Batas Cakupan</h4><p>Topologi direct-conversion SDR hanya disinggung.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan blok RF dengan Friis Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan filter rugi tinggi tepat di depan LNA.</p>
  </details>
  <details>
  <summary><h3>C. Pendinginan Kriogenik Front-End dan Penurunan Suhu Derau</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan waktu integrasi kuadratis dari LNA dingin 15–20 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan waktu pengamatan pada dua nilai T_sys berbeda.</p>
  <h4>Poin bahasan</h4><p>HEMT InP/GaAs kriogenik; hubungan τ ∝ T_sys².</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk SNR konstan, τ₂ / τ₁ = (T_sys,2 / T_sys,1)² (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penghematan jam teleskop kuadratis sebelum membangun dewar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan T_sys dari 120 K ke 30 K (4× lebih kecil) memangkas waktu integrasi menjadi 1/16 semula! Latihan: Hitung τ baru jika τ₁ = 16 jam, T₁ = 80 K, dan T₂ = 40 K.</p>
  <h4>Batas Cakupan</h4><p>Siklus kriogenik Gifford–McMahon di luar lingkup fisika EM.</p>
  <h4>Keterkaitan</h4><p>Memperkuat noise budget Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan gain amplifier saja meningkatkan SNR.</p>
  </details>
  <details>
  <summary><h3>D. Penguatan (Gain), Saturasi, dan Rentang Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kliping nonlinier LNA akibat interferensi radio kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas masukan IP1dB dari OP1dB dan gain.</p>
  <h4>Poin bahasan</h4><p>Linearitas, IP3, kompresi 1 dB, ancaman sinyal radar/seluler.</p>
  <h4>Definisi &amp; notasi</h4><p>IP1dB = OP1dB − G (semua dalam dBm/dB) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan daya RFI lokal jauh di bawah IP1dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: G = 35 dB, OP1dB = +10 dBm → IP1dB = −25 dBm. Sinyal −15 dBm membuat LNA saturasi. Latihan: Hitung daya keluar jika sinyal −50 dBm masuk ke penguat linier G = 42 dB.</p>
  <h4>Batas Cakupan</h4><p>Desain rangkaian bias RF berada di teknik elektro.</p>
  <h4>Keterkaitan</h4><p>Mendasari mitigasi RFI Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengejar gain LNA setinggi mungkin di area padat RFI.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Sampling Nyquist dan Detektor Daya Kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sinyal tegangan IF analog ke spektrum digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung f_s minimum dan resolusi kanal Δν = B/N_FFT.</p>
  <h4>Poin bahasan</h4><p>Nyquist f_s ≥ 2B (riil) vs f_s ≥ B (I/Q kompleks); anti-aliasing; daya P ∝ ⟨V²⟩.</p>
  <h4>Definisi &amp; notasi</h4><p>Δν = B / N_FFT (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang filter anti-aliasing sebelum ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pita riil B = 20 MHz memerlukan f_s ≥ 40 MS/s; dengan N_FFT = 1024 diperoleh Δν = 19,5 kHz. Latihan: Hitung N_FFT agar Δν ≤ 5 kHz pada B = 10 MHz.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur FPGA real-time tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sampling kurang dari 2B pada sinyal riil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Anggaran Derau (Noise Budget) dan Rumus Kaskade Friis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhitungan suhu derau sistem total T_sys dari langit hingga digitizer.</p>
  <details>
  <summary><h3>A. Persamaan Kaskade Friis untuk Suhu Derau</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dominasi mutlak tahap pertama (LNA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_rx untuk tiga tahap penguat berurutan.</p>
  <h4>Poin bahasan</h4><p>Tahap 1 menentukan hampir seluruh T_rx; tahap 2–3 ditekan oleh gain tahap sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>T_rx = T₁ + T₂/G₁ + T₃/(G₁ G₂) (G linier!) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi dB ke linier: G_lin = 10^(G_dB/10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T₁ = 20 K (G₁ = 30 dB = 1000), T₂ = 100 K (G₂ = 20 dB = 100), T₃ = 500 K → T_rx = 20.105 K. Latihan: Hitung T_rx jika G₁ turun menjadi 10 dB.</p>
  <h4>Batas Cakupan</h4><p>Korelasi derau impedansi kompleks tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Dasar anggaran derau Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka dB langsung ke penyebut rumus Friis.</p>
  </details>
  <details>
  <summary><h3>B. Kontribusi Suhu Derau Kabel Rugi Sebelum LNA</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan derau akibat komponen pasif rugi di depan LNA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_total untuk kabel rugi L di suhu T_0.</p>
  <h4>Poin bahasan</h4><p>L = 10^(IL/10) ≥ 1; injeksi derau (L−1) T_0.</p>
  <h4>Definisi &amp; notasi</h4><p>T_total = (L − 1) T_0 + L T_rx (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan LNA sedekat mungkin dengan feed horn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel rugi 0,5 dB (L = 1,122) pada 300 K sebelum LNA 20 K menambah 36,6 K → T_total = 59,0 K. Latihan: Hitung T_total jika rugi naik menjadi 2,0 dB.</p>
  <h4>Batas Cakupan</h4><p>Pandu gelombang superkonduktor tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel koaksial panjang sebelum LNA.</p>
  </details>
  <details>
  <summary><h3>C. Noise Figure (NF) vs Suhu Derau Ekivalen (T_e)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi NF (dB) ke Kelvin (T_e).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu konversi bolak-balik NF, F, dan T_e.</p>
  <h4>Poin bahasan</h4><p>T_0 = 290 K; F = 10^(NF/10); T_e = (F − 1)·290 K.</p>
  <h4>Definisi &amp; notasi</h4><p>NF(dB) = 10 log₁₀(1 + T_e / 290) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah NF (dB) menjadi faktor derau linier F = 10^(NF/10); 2) Hitung suhu derau ekivalen T_e = (F − 1) × 290 K; 3) Gunakan skala Kelvin (T_e) saat membandingkan performa amplifier kriogenik yang ber-NF &lt; 0,5 dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: NF = 0,8 dB → F = 1.202, T_e = 58.7 K. Latihan: Hitung NF untuk T_e = 12 K.</p>
  <h4>Batas Cakupan</h4><p>Variasi T_e terhadap impedansi tak optimum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Jembatan bahasa RF dan astronomi.</p>
  <h4>Kesalahan umum</h4><p>Mengira NF = 0,5 dB setara T_e &lt; 10 K.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Noise Budget Lengkap (T_sys)</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh komponen derau langit dan instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel T_sys lengkap untuk satu pita frekuensi.</p>
  <h4>Poin bahasan</h4><p>T_CMB (2,73 K), T_gal (~ν⁻²·⁶), T_atm, T_spill, T_loss, T_rx.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sys = T_sky + T_spill + T_loss + T_rx (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi komponen dominan sebelum mengoptimalkan alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pita 408 MHz langit sedang: T_CMB 2,7 + T_gal 28,0 + T_atm 1,5 + T_spill 8,0 + T_loss 2,8 + T_rx 22,0 = 65,0 K. Latihan: Mengapa pendinginan LNA pada 50 MHz (T_gal ≈ 5000 K) kurang berdampak?</p>
  <h4>Batas Cakupan</h4><p>Peta Haslam 408 MHz detail dirujuk ke literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi SEFD Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan T_gal pada frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Teknik Pengukuran Suhu Derau: Metode Y-Factor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur T_rx dengan beban panas (300 K) dan dingin (77 K).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_rx dari rasio Y = P_hot / P_cold.</p>
  <h4>Poin bahasan</h4><p>Absorber 300 K dan nitrogen cair 77 K; Y = (T_hot + T_rx)/(T_cold + T_rx).</p>
  <h4>Definisi &amp; notasi</h4><p>T_rx = (T_hot − Y T_cold) / (Y − 1) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pencocokan impedansi penuh selama uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T_hot = 300 K, T_cold = 77 K, Y = 3,0 → T_rx = (300 − 231)/2 = 34,5 K. Latihan: Hitung T_rx jika Y = 2,5.</p>
  <h4>Batas Cakupan</h4><p>Noise diode ENR otomatis tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira Y lebih besar berarti derau lebih besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Persamaan Radiometer dan Signal-to-Noise Ratio (SNR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan sensitivitas, SEFD, dan waktu integrasi pengamatan.</p>
  <details>
  <summary><h3>A. Persamaan Radiometer Ideal (ΔT_rms)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan derau sebagai fungsi √(B·τ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ΔT_rms untuk n_p = 1 atau 2.</p>
  <h4>Poin bahasan</h4><p>Pengurangan derau lambat √τ; peran polarisasi ganda n_p = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_rms = T_sys / √(n_p B τ) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan SI: B (Hz), τ (s), T_sys (K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T_sys = 30 K, B = 50 MHz, τ = 60 s, n_p = 2 → ΔT_rms = 0.387 mK. Latihan: Berapa τ agar ΔT_rms turun setengahnya?</p>
  <h4>Batas Cakupan</h4><p>Korelasi antar-kanal windowing tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dasar SEFD Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan τ memangkas derau setengahnya.</p>
  </details>
  <details>
  <summary><h3>B. System Equivalent Flux Density (SEFD) dan SNR</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan A_eff dan T_sys ke satuan standar Jy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SEFD dan SNR deteksi.</p>
  <h4>Poin bahasan</h4><p>SEFD = 2 k_B T_sys / A_eff (Jy); SNR = (S/SEFD) √(n_p B τ).</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin kecil SEFD, semakin peka teleskop (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung SEFD satu kali untuk semua proyeksi waktu teleskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T_sys = 30 K, A_eff = 294.5 m² → SEFD = 281.3 Jy. Sumber 50 mJy, B = 50 MHz, τ = 60 s, n_p = 2 → SNR = 13.8σ. Latihan: Cari τ agar S = 10 mJy mencapai SNR = 5σ.</p>
  <h4>Batas Cakupan</h4><p>Asumsi derau Gaussian tanpa drift/RFI.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang di Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan A_eff saat membandingkan dua teleskop.</p>
  </details>
  <details>
  <summary><h3>C. Radiometer Total-Power vs Dicke Switching</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi drift penguatan ΔG/G pada pengamatan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan Dicke switching diperlukan.</p>
  <h4>Poin bahasan</h4><p>(ΔT/T_sys)² = 1/(Bτ) + (ΔG/G)²; sakelar referensi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Drift gain membatasi integrasi panjang bila ΔG/G &gt; 1/√(Bτ) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan laju switching lebih cepat dari drift termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: B = 50 MHz, τ = 10 s → 1/√(Bτ) = 4,5 × 10⁻⁵. Jika ΔG/G = 10⁻³, drift mendominasi 22× lipat. Latihan: Mengapa Dicke klasik memberi penalti faktor 2 pada ΔT_rms?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi noise diode cepat disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas praktis Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Mengamati total-power 10 jam tanpa kalibrasi gain.</p>
  </details>
  <details>
  <summary><h3>D. Ambang Deteksi Statistik dan False Alarm Rate</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ambang σ dengan faktor percobaan (trials factor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ambang SNR sesuai N percobaan bebas.</p>
  <h4>Poin bahasan</h4><p>Gaussian: +3σ (1,35×10⁻³), +5σ (2,87×10⁻⁷); efek look-elsewhere.</p>
  <h4>Definisi &amp; notasi</h4><p>P_total ≈ N · P(SNR &gt; ambang) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 5σ–7σ untuk survei buta ribuan kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N = 100.000 kanal pada 3σ menghasilkan ~135 puncak palsu; pada 5σ hanya ~0,029. Latihan: Mengapa puncak 3,5σ di koordinat terarah lebih meyakinkan dari 4σ pencarian buta?</p>
  <h4>Batas Cakupan</h4><p>Teori Neyman–Pearson penuh berada di statistika.</p>
  <h4>Keterkaitan</h4><p>Validasi kandidat pulsar Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim penemuan dari puncak 3σ tunggal pencarian buta.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kebingungan Sumber (Confusion Limit)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan plafon sensitivitas akibat tumpang tindih galaksi redup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan confusion limit dari derau termal.</p>
  <h4>Poin bahasan</h4><p>FWHM besar pada frekuensi rendah menumpuk banyak sumber redup.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya dapat ditembus dengan memperbesar resolusi (D besar / interferometer) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kepadatan sumber latar sebelum menjadwalkan integrasi panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Piringan 25 m pada 400 MHz memiliki FWHM ~2,1° sehingga galaksi redup saling bertindih. Latihan: Sebutkan 2 cara teknis menembus confusion limit.</p>
  <h4>Batas Cakupan</h4><p>Model logN–logS ekstragalaktik dirujuk ke Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Motivasi interferometri Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menambah jam pengamatan piringan kecil di bawah confusion limit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Polarisasi Gelombang, RFI, dan Efek Doppler</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan vektor polarisasi dan spektrum frekuensi untuk mengkarakterisasi sinyal langit sekaligus membuang RFI.</p>
  <details>
  <summary><h3>A. Parameter Stokes (I, Q, U, V) sebagai Pengukur Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Mendeskripsikan polarisasi linier dan sirkuler gelombang radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung p_L dan sudut posisi χ.</p>
  <h4>Poin bahasan</h4><p>I, Q, U, V; syarat I² ≥ Q² + U² + V².</p>
  <h4>Definisi &amp; notasi</h4><p>p_L = √(Q²+U²)/I; χ = 0,5 arctan2(U, Q) (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan feed dual-polarisasi untuk merekam keempat Stokes.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: I = 10 Jy, Q = 1,2 Jy, U = 1,6 Jy → p_L = 20%. Latihan: Hitung sudut χ dalam derajat.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi matriks Mueller tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Dasar rotasi Faraday Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur polarisasi dengan satu dipol tetap.</p>
  </details>
  <details>
  <summary><h3>B. RFI Pita Sempit vs Pita Lebar dan Impuls</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gangguan buatan manusia dari sinyal kosmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola RFI pada plot waktu–frekuensi.</p>
  <h4>Poin bahasan</h4><p>Pita sempit konstan; impulsif vertikal tak berdispersi (DM = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal pulsar asli berdispersi ν⁻² (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan flagging kanal RFI sebelum merata-ratakan pita.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Puncak tajam di 1425 MHz yang tetap ada saat mengarah ke tanah jelas RFI lokal. Latihan: Sebutkan 1 RFI yang menyerupai pulsa tunggal.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi ML otomatis RFI tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjaga kebersihan data Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan kanal tanpa membuang RFI kuat.</p>
  </details>
  <details>
  <summary><h3>C. Zona Tenang Radio dan Manajemen Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pita pasif astronomi seperti 1400–1427 MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut alokasi pita terlindung utama.</p>
  <h4>Poin bahasan</h4><p>Alokasi ITU; perisai alam; larangan pemancar dekat observatorium.</p>
  <h4>Definisi &amp; notasi</h4><p>Menjaga LNA bebas saturasi (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pita pasif ITU dan pasang filter RF selektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengamatan HI memakai 1419–1422 MHz di dalam blok ITU 1400–1427 MHz. Latihan: Sebutkan 2 sumber bocoran lokal pita 1420 MHz.</p>
  <h4>Batas Cakupan</h4><p>Regulasi hukum ITU penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menaruh router Wi-Fi tepat di dekat feed horn.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi Bandpass dan Fluks Sumber Standar</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi counts digital mentah ke Jansky.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung S_target dari kalibrator.</p>
  <h4>Poin bahasan</h4><p>S_target = (P_target / P_cal) · S_cal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumber referensi terang (Cas A, Cyg A) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati kalibrator pada elevasi serupa target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S_cal = 50 Jy, P_cal = 1000, P_target = 15 → S_target = 0,75 Jy. Latihan: Mengapa gain per kanal dibagi bandpass kalibrator?</p>
  <h4>Batas Cakupan</h4><p>Skala Baars absolut penuh dirujuk ke literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup kalibrasi sebelum Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu kalibrasi siang hari untuk malam hari.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Efek Doppler pada Spektrum Radio</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi pergeseran frekuensi ke kecepatan radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung v_r dalam km/s dari Δν.</p>
  <h4>Poin bahasan</h4><p>v_r / c ≈ (ν₀ − ν_obs)/ν₀; koreksi LSR/barycentric.</p>
  <h4>Definisi &amp; notasi</h4><p>v_r = c (ν₀ − ν_obs) / ν₀ (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ν₀ = 1420,40575 MHz untuk HI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ν_obs = 1420,100 MHz → v_r = 64.5 km/s. Latihan: Hitung ν_obs untuk v_r = −100 km/s.</p>
  <h4>Batas Cakupan</h4><p>Redshift relativistik tinggi z &gt; 0,1 dibahas di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gerak orbit Bumi (~30 km/s).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Propagasi Gelombang EM dalam Plasma Antarbintang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dispersi, rotasi Faraday, dan sintilasi akibat elektron bebas ruang antarbintang.</p>
  <details>
  <summary><h3>A. Frekuensi Plasma dan Indeks Bias Medium Terionisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ambang f_p dan kecepatan grup vs fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung f_p dari n_e dan n(f).</p>
  <h4>Poin bahasan</h4><p>f_p ≈ 8,98 √n_e (n_e m⁻³); v_g = c·n &lt; c.</p>
  <h4>Definisi &amp; notasi</h4><p>ω² = ω_p² + c²k² (Griffiths, 2024; Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan f ≫ f_p agar gelombang menembus plasma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n_e = 3×10⁴ m⁻³ → f_p = 1555 Hz. Latihan: Hitung f_p ionosfer n_e = 10¹² m⁻³.</p>
  <h4>Batas Cakupan</h4><p>Tensor magnetoplasma dingin penuh tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Dasar dispersi Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan v_φ &gt; c dengan kecepatan informasi.</p>
  </details>
  <details>
  <summary><h3>B. Dispersi Pulsa Pulsar dan Dispersion Measure (DM)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keterlambatan Δt ∝ DM ν⁻² antar-frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Δt antara ν_low dan ν_high.</p>
  <h4>Poin bahasan</h4><p>DM = ∫ n_e dl (pc cm⁻³); Δt = 4148,8 DM (ν_low⁻² − ν_high⁻²).</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan ν dalam MHz menghasilkan Δt dalam detik (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu koreksi Δt sebelum menjumlahkan pita lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: DM = 30 pc cm⁻³, 400–800 MHz → Δt = 0.583 s. Latihan: Hitung Δt pada pita 1400–1450 MHz.</p>
  <h4>Batas Cakupan</h4><p>Efek dispersi relativistik diabaikan.</p>
  <h4>Keterkaitan</h4><p>Kunci dedispersion Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlah pita lebar tanpa dedispersion.</p>
  </details>
  <details>
  <summary><h3>C. Rotasi Faraday pada Polarisasi Linier</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perputaran sudut polarisasi Δχ = RM λ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan RM dari dua panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>RM = 0,81 ∫ n_e B_∥ dl (rad m⁻²).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan indeks bias RCP vs LCP dalam magnetoplasma (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pada ≥ 3 frekuensi untuk hindari ambiguitas nπ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RM = 50 rad/m², λ₁ = 0,21 m, λ₂ = 0,10 m → Δχ = 1.705 rad (97.7°). Latihan: Taksir B_∥ bila RM = 40, DM = 25.</p>
  <h4>Batas Cakupan</h4><p>Depolarisasi internal nebula padat tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Stokes Bab 6.A ke medan magnet galaksi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rotasi Faraday pada &lt; 500 MHz.</p>
  </details>
  <details>
  <summary><h3>D. Sintilasi Antarbintang dan Pelebaran Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ekor hamburan τ_s ∝ ν⁻⁴.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan τ_s saat frekuensi dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Hamburan multi-jalur akibat turbulensi elektron.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_s ∝ DM² ν⁻⁴ (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati pulsar DM tinggi di frekuensi ≥ 1,4 GHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: τ_s = 16 ms pada 400 MHz turun menjadi ~1,0 ms pada 800 MHz. Latihan: Mengapa pencarian pulsar pusat galaksi memakai &gt; 1,4 GHz?</p>
  <h4>Batas Cakupan</h4><p>Spektrum Kolmogorov penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencari pulsar bidang galaksi pada 100 MHz.</p>
  </details>
  <details>
  <summary><h3>E. Jeda Grup Ionosfer dan Efek Siang vs Malam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan variasi gangguan ionosfer Δt_ion ∝ f⁻².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efek ionosfer di 150 MHz vs 1500 MHz.</p>
  <h4>Poin bahasan</h4><p>TEC siang tinggi; pengamatan frekuensi rendah lebih stabil malam.</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_ion ∝ TEC / f² (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan pengamatan &lt; 100 MHz di malam hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pindah dari 150 MHz ke 1500 MHz menurunkan gangguan ionosfer 100×. Latihan: Sebutkan 2 dampak ionosfer pada interferometer frekuensi rendah.</p>
  <h4>Batas Cakupan</h4><p>Cuaca ruang geomagnetik dirujuk ke fisika tata surya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua dispersi berasal dari luar galaksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Deteksi Pulsar: Sinyal Periodik dari Langit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan radiometer dan dedispersion untuk mendeteksi sinyal periodik bintang neutron.</p>
  <details>
  <summary><h3>A. Sifat Dasar Pulsar dan Penguatan Duty Cycle</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keuntungan √((P−W)/W) untuk pulsa sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SNR pulsar dari S_mean, P, dan W.</p>
  <h4>Poin bahasan</h4><p>Duty cycle W/P ~1–10%; resolusi δt ≤ W.</p>
  <h4>Definisi &amp; notasi</h4><p>SNR_pulsar = (S_mean/SEFD)√(n_p B τ)√((P−W)/W) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga waktu pencuplikan lebih pendek dari lebar pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P = 100 ms, W = 4 ms → faktor penguatan √24 = 4.90×. Latihan: Hitung faktor bila W = 10 ms.</p>
  <h4>Batas Cakupan</h4><p>Akselerasi kutub bintang neutron dibahas di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fluks puncak dengan S_mean.</p>
  </details>
  <details>
  <summary><h3>B. Dedispersion Inkoheren vs Koheren</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pergeseran daya kanal vs invers fase tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung smearing Δt_chan dalam satu kanal.</p>
  <h4>Poin bahasan</h4><p>Δt_chan ≈ 8300 DM Δν / ν³ (s).</p>
  <h4>Definisi &amp; notasi</h4><p>Kanal lebih sempit menekan pelebaran pulsa (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih koheren untuk timing presisi; inkoheren untuk survei cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: DM = 30, ν = 400 MHz, Δν = 0,1 MHz → Δt_chan = 0.389 ms. Latihan: Hitung bila Δν = 1,0 MHz.</p>
  <h4>Batas Cakupan</h4><p>Implementasi GPU FFT tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dispersion smearing di kanal lebar.</p>
  </details>
  <details>
  <summary><h3>C. Epoch Folding dan Pencarian Periodisitas FFT</h3></summary>
  <p><strong>Catatan:</strong> Menumpuk ribuan pulsa untuk meningkatkan SNR sebesar √N_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan SNR dari jumlah pulsa N_p = τ/P.</p>
  <h4>Poin bahasan</h4><p>FFT pencarian buta; folding fase; kurva DM.</p>
  <h4>Definisi &amp; notasi</h4><p>SNR_lipat ∝ √(τ / P) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi puncak SNR selalu pada DM &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P = 0,5 s, τ = 500 s → N_p = 1000; SNR 0,3 melonjak ke 9,5σ. Latihan: Cari τ agar N_p = 2500 pada P = 0,2 s.</p>
  <h4>Batas Cakupan</h4><p>Koreksi percepatan biner dibahas di riset lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak FFT kuat otomatis pulsar.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Verifikasi Deteksi Pulsar (DM = 0 vs DM &gt; 0)</h3></summary>
  <p><strong>Catatan:</strong> Menyaring gangguan listrik 50/60 Hz dari kandidat asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan 4 ciri plot diagnostik pulsar.</p>
  <h4>Poin bahasan</h4><p>Puncak DM &gt; 0; konsisten di sub-pita; konsisten di waktu; harmonisa benar.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter DM = 0 menyingkirkan RFI lokal (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib konfirmasi pengamatan ulang sebelum publikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal 50 Hz SNR = 25 memuncak tepat di DM = 0 → ditolak sebagai RFI AC. Latihan: Mengapa pulsa asli stabil di seluruh sub-integrasi?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi neural network tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.B dan Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sinyal 50 Hz sebagai pulsar.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Pulsar Timing dan Stabilitas Jam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan presisi waktu tiba σ_TOA ≈ W / (2 SNR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketidakpastian TOA mikrodetik.</p>
  <h4>Poin bahasan</h4><p>Koreksi SSB; jam atom GPS/maser hidrogen.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_TOA ≈ W / (2 SNR) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinkronkan stempel waktu ke jam atom standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: W = 200 µs, SNR = 50 → σ_TOA ≈ 2,0 µs. Latihan: Hitung σ_TOA jika SNR = 200.</p>
  <h4>Batas Cakupan</h4><p>Array waktu pulsar (PTA) berada di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan membuka Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai jam internal PC untuk timing milidetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Garis Hidrogen Netral 21 cm dan Pengamatan Spektral</h2></summary>
<p><strong>Catatan:</strong> Garis hiperhalus 1420,40575 MHz menghubungkan fisika atom, gelombang EM, dan pemetaan gas galaksi.</p>
  <details>
  <summary><h3>A. Asal Fisika Garis 21 cm (Transisi Hiperhalus)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi foton pembalikan spin elektron–proton HI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ΔE = hν₀ dalam Joule dan µeV.</p>
  <h4>Poin bahasan</h4><p>ν₀ = 1420,40575 MHz; waktu hidup ~11 juta tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE = h ν₀ (h = 6,626 × 10⁻³⁴ J·s) (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke eV dengan membagi 1,602 × 10⁻¹⁹.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ΔE = 5.87 µeV. Latihan: Hitung T* = hν₀ / k_B.</p>
  <h4>Batas Cakupan</h4><p>Hamiltonian hiperhalus dibahas di Fisika Atom.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan garis 21 cm dengan deret Balmer.</p>
  </details>
  <details>
  <summary><h3>B. Kerapatan Kolom Hidrogen (N_HI) dari Integral Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung N_HI awan tipis optis dari luas kurva T_B(v).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N_HI (cm⁻²) dari integral K·km/s.</p>
  <h4>Poin bahasan</h4><p>N_HI ≈ 1,823 × 10¹⁸ ∫ T_B(v) dv.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat tipis optis τ ≪ 1 (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengurangan garis dasar sebelum integrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Luas integral 800 K·km/s → N_HI = 1,46 × 10²¹ cm⁻². Latihan: Hitung N_HI untuk 250 K·km/s.</p>
  <h4>Batas Cakupan</h4><p>Self-absorption optik tebal tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Doppler Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memotong T_sys sebelum integrasi.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Frekuensi vs Resolusi Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi Δν (kHz) menjadi Δv (km/s) pada 1420,4 MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jumlah kanal FFT memadai.</p>
  <h4>Poin bahasan</h4><p>1 km/s ≈ 4,74 kHz pada ν₀ = 1420,4 MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Δv / c = Δν / ν₀ (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan minimal 5–10 kanal per puncak spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Δν = 10 kHz → Δv = 2.11 km/s. Latihan: Cari Δν agar Δv ≤ 0,5 km/s.</p>
  <h4>Batas Cakupan</h4><p>Pustaka koreksi barycentric penuh di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Nyquist Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai kanal 100 kHz untuk awan dingin sempit.</p>
  </details>
  <details>
  <summary><h3>D. Sidelobe Stray Radiation pada Pengamatan HI</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bocoran bidang galaksi terang lewat sidelobe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pencegahan stray radiation.</p>
  <h4>Poin bahasan</h4><p>Sidelobe −30 dB tetap menangkap emisi kuat bidang Bima Sakti.</p>
  <h4>Definisi &amp; notasi</h4><p>Butuh kalibrasi pola berkas penuh (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai puncak lemah dekat 0 km/s di langit tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Puncak 0,5 K pada v = −10 km/s berasal dari sidelobe −28 dB ke bidang galaksi. Latihan: Sebutkan 1 desain antena penekan stray radiation.</p>
  <h4>Batas Cakupan</h4><p>Koreksi konvolusi langit penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira bocoran sidelobe sebagai awan baru.</p>
  </details>
  <details>
  <summary><h3>E. Eksperimen Teleskop Radio Mini 21 cm (Piringan 2 m)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelayakan deteksi HI memakai piringan 2 m + SDR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan lebar berkas dan suhu antena T_A.</p>
  <h4>Poin bahasan</h4><p>Piringan 2 m (η_A = 0,6), LNA 50 K, kalibrasi on–off.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksperimen terapan terbaik noise budget (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan spektrum langit dingin dari target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A_eff = 1,88 m², FWHM ≈ 7,5° menghasilkan T_A ~15–30 K dari bidang galaksi. Latihan: Hitung FWHM eksak D = 2 m pada λ = 21 cm.</p>
  <h4>Batas Cakupan</h4><p>Perakitan solder SDR berada di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum interferometri Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang filter bandpass 1420 MHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar Interferometri Radio dan Baseline Dua Elemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana dua antena terpisah sejauh B menghasilkan resolusi sudut tajam setara cermin raksasa.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Interferometer dan Fringe Spasial</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jarak garis dasar (baseline) B dengan selisih fase gelombang datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keterlambatan geometris τ_g dan jarak rumbai (fringe spacing) λ/B.</p>
  <h4>Poin bahasan</h4><p>Dua antena terpisah B; τ_g = (B sin θ)/c; korelasi perkalian sinyal kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi sudut interferometer: θ_res ≈ λ / B (rad) (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan meter untuk λ dan B, lalu konversi ke detik busur (× 206.265).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua antena terpisah B = 10 km pada λ = 0,21 m memberi resolusi θ ≈ 4.33 detik busur. Pada sudut datang θ = 30°, τ_g = 16.68 µs. Latihan: Hitung θ_res untuk B = 1 km pada λ = 6 cm.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi fase penuh aperture synthesis dirujuk ke Astrofisika Observasional.</p>
  <h4>Keterkaitan</h4><p>Menjawab batas confusion limit Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap interferometer memperbesar luas kumpul sama dengan luas lingkaran berdiameter B.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah Pasangan Baseline pada Array N-Antena</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pertumbuhan kuadratis data korelator saat jumlah antena bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah pasangan independen N_pair = N(N−1)/2.</p>
  <h4>Poin bahasan</h4><p>Skalabilitas N²; contoh array VLA (27 antena) vs ALMA (66 antena).</p>
  <h4>Definisi &amp; notasi</h4><p>N_pair = N (N − 1) / 2 (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan baseline sebelum memperkirakan beban komputasi korelator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Array dengan N = 27 antena (seperti VLA) membentuk N_pair = 27×26/2 = 351 pasangan baseline serentak. Latihan: Hitung N_pair jika jumlah antena ditingkatkan ke N = 64.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat keras FX korelator di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah jumlah antena hanya menambah jumlah korelasi secara linier.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Array vs Resolusi Sudut</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran total A_eff (mengatur sensitivitas) dari jarak B (mengatur ketajaman).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan SNR array N antena identik.</p>
  <h4>Poin bahasan</h4><p>SEFD_array ≈ SEFD_1 / √(N(N−1)) untuk korelasi lintas antena (Condon &amp; Ransom, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas array bergantung pada total luas kumpul N·A_eff, bukan pada panjang baseline B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan banyak antena rapat untuk sumber difus lemah; lebarkan baseline untuk sumber titik kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Array N = 27 antena identik memiliki SNR sekitar √(27×26) ≈ 26,5× lebih tinggi daripada satu pasangan baseline tunggal (untuk polarisasi sama). Latihan: Bandingkan peran N dan B dalam menentukan SNR sumber titik.</p>
  <h4>Batas Cakupan</h4><p>Pembobotan natural vs uniform dijelaskan singkat di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5.B dengan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka melebarkan baseline tanpa menambah jumlah piringan menaikkan SNR.</p>
  </details>
  <details>
  <summary><h3>D. Efek Dekorelasi Pita Lebar (Bandwidth Smearing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kanal frekuensi terlalu lebar mengurangi amplitudo korelasi jauh dari pusat berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu koherensi τ_c ≈ 1/B dan syarat τ_g ≪ τ_c.</p>
  <h4>Poin bahasan</h4><p>Koreksi delay tracking di pusat pandang; smearing radial di tepi FOV.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_c ≈ 1 / Δν_chan (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah pita lebar menjadi kanal sempit sebelum mengorelasikan sumber medan pandang luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pita Δν = 50 MHz, waktu koherensi hanya τ_c = 20 ns. Bila selisih keterlambatan tak terkoreksi mencapai 20 ns, sinyal langsung teredam parah. Latihan: Hitung τ_c untuk kanal sempit 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Time-average smearing akibat rotasi Bumi disinggung sebagai pasangan radialnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Nyquist Bab 3.E dengan korelasi Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengorelasikan pita lebar ratusan MHz tanpa mengoreksi keterlambatan geometris.</p>
  </details>
  <details>
  <summary><h3>E. Very Long Baseline Interferometry (VLBI) Lintas Benua</h3></summary>
  <p><strong>Catatan:</strong> Mencapai resolusi mikrodetik busur dengan jam atom independen tanpa kabel penghubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi sudut VLBI skala diameter Bumi.</p>
  <h4>Poin bahasan</h4><p>Baseline B ≈ 10.000 km; perekaman data lokal berstempel maser hidrogen; contoh citra lubang hitam M87*.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_VLBI ≈ λ / B_Bumi (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan panjang gelombang pendek (mm) untuk memaksimalkan ketajaman sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada λ = 1,3 mm dan B = 10.000 km (10⁷ m), resolusi teoritis VLBI adalah θ ≈ 26.8 mikrodetik busur! Latihan: Hitung resolusi VLBI pada λ = 3,5 mm dan B = 8.000 km.</p>
  <h4>Batas Cakupan</h4><p>Sintesis citra CLEAN/RML penuh dirujuk ke Astrofisika Observasional.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar interferometri Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap VLBI modern selalu mengirim sinyal analog waktu-nyata lewat kabel koaksial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bidang (u, v) dan Teorema van Cittert–Zernike</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum bagaimana interferometer mengukur komponen transformasi Fourier langit untuk merekonstruksi citra.</p>
  <details>
  <summary><h3>A. Koordinat (u, v) dalam Satuan Panjang Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Memetakan proyeksi fisik garis dasar ke bidang langit tegak lurus arah pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang koordinat u = B_x/λ dan v = B_y/λ.</p>
  <h4>Poin bahasan</h4><p>Rotasi Bumi menyapu lintasan elips di bidang (u, v) (Earth-rotation synthesis).</p>
  <h4>Definisi &amp; notasi</h4><p>q = √(u² + v²) = B_proj / λ (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan konversi meter ke satuan λ yang sama untuk semua frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: B_proj = 500 m pada λ = 0,21 m memberi jarak spasial q = 2381 λ. Latihan: Hitung q pada λ = 0,06 m untuk B_proj yang sama.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi suku w untuk medan pandang sangat lebar diabaikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan meter dan sentimeter saat menghitung koordinat (u, v).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Visibilitas V(u, v) dan Transformasi Fourier 2D</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran korelator dengan kecerahan langit I(l, m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan hubungan Fourier antara visibilitas V dan citra langit I.</p>
  <h4>Poin bahasan</h4><p>Teorema van Cittert–Zernike: V(u, v) = ∬ I(l, m) e^(−2πi(ul+vm)) dl dm.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumber titik di pusat memberi V konstan real; sumber simetris tergeser memberi rotasi fase (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekonstruksi citra dilakukan melalui transformasi Fourier balik atas data (u, v) tersampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber titik S = 5 Jy tepat di pusat fase menghasilkan |V| = 5 Jy konstan di semua baseline. Bila bergeser kecil, |V| tetap 5 Jy namun fasenya berubah linier. Latihan: Bagaimana bentuk |V(q)| untuk sumber berbentuk cincin tipis atau piringan seragam?</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal koherensi parsial optik dirujuk ke buku optika lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung pencitraan radio.</p>
  <h4>Kesalahan umum</h4><p>Mengira keluaran interferometer langsung berupa gambar piksel tanpa transformasi Fourier.</p>
  </details>
  <details>
  <summary><h3>C. Dirty Beam, Dirty Image, dan Masalah Lubang (u, v)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya sidelobe akibat keterbatasan jumlah pasangan antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dirty image dari citra bersih hasil dekonvolusi.</p>
  <h4>Poin bahasan</h4><p>Pengambilan sampel diskrit S(u, v); konvolusi langit asli dengan PSF (dirty beam).</p>
  <h4>Definisi &amp; notasi</h4><p>I_dirty = I_asli * B_dirty (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan jam pengamatan (rotasi Bumi) untuk mengisi celah lintasan (u, v) sepadat mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Array 2 antena yang hanya diam 10 menit menghasilkan dirty beam bergaris periodik kuat yang menyamarkan struktur sumber di sekitarnya. Latihan: Mengapa citra interferometer pada jarak baseline terpendek B_min kehilangan struktur langit yang sangat lebar?</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma iteratif CLEAN/MEM berada di perangkat lunak astronomi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan cincin sidelobe dirty beam sebagai struktur fisik di sekitar galaksi.</p>
  </details>
  <details>
  <summary><h3>D. Skala Sudut Terbesar (Largest Angular Scale / LAS)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran maksimum objek yang masih bisa dilihat interferometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung LAS ≈ λ / B_min dan menjelaskan efek 'missing short spacing'.</p>
  <h4>Poin bahasan</h4><p>B_min ditentukan oleh jarak fisik minimum dua piringan tanpa tabrakan (≥ D).</p>
  <h4>Definisi &amp; notasi</h4><p>LAS (rad) ≈ λ / B_min (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan data teleskop piringan tunggal (zero spacing) bila objek lebih lebar daripada LAS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Array dengan B_min = 35 m pada λ = 0,21 m hanya peka struktur hingga LAS ≈ 0,21/35 rad = 20,6 menit busur. Latihan: Hitung LAS untuk B_min = 15 m pada λ = 1,3 mm.</p>
  <h4>Batas Cakupan</h4><p>Teknik feathering kombinasi data tunggal–array tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan saling melengkapinya Bab 2 (tunggal) dan Bab 10 (array).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan hilangnya fluks total akibat objek lebih luas daripada LAS.</p>
  </details>
  <details>
  <summary><h3>E. Pembobotan Visibilitas: Natural vs Uniform vs Briggs</h3></summary>
  <p><strong>Catatan:</strong> Mengatur kompromi antara sensitivitas maksimum dan resolusi paling tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih skema pembobotan sesuai tujuan ilmiah citra.</p>
  <h4>Poin bahasan</h4><p>Natural weighting: SNR tertinggi, berkas lebih lebar; Uniform weighting: resolusi tertinggi, SNR sedikit turun; Briggs: jembatan terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan bobot menentukan bentuk akhir B_dirty dan ΔS_rms (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan natural untuk mencari sumber titik redup; gunakan uniform/Briggs untuk memisah inti ganda rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindah dari pembobotan natural ke uniform dapat mempertajam berkas 30% namun menaikkan noise latar 25–40%. Latihan: Skema mana yang dipilih bila tujuan utama hanya mendeteksi apakah ada sumber lemah di posisi tertentu?</p>
  <h4>Batas Cakupan</h4><p>Detail parameter robust Briggs (−2 hingga +2) dirujuk ke manual CASA.</p>
  <h4>Keterkaitan</h4><p>Menutup segmen pencitraan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resolusi maksimal selalu menjadi pilihan terbaik untuk semua target lemah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Radiasi Sinkrotron dan Mekanisme Emisi Kosmik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara singkat mekanisme elektromagnetik muatan dipercepat yang menghasilkan mayoritas sinyal radio non-termal di langit.</p>
  <details>
  <summary><h3>A. Daya Radiasi Larmor untuk Muatan Dipercepat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori radiasi dipol listrik Griffiths ke emisi radio astronomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya radiasi Larmor P dari muatan q dan percepatan a.</p>
  <h4>Poin bahasan</h4><p>P = q² a² / (6π ε₀ c³); tidak ada radiasi pada kecepatan konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Larmor SI klasik (Griffiths, 2024; Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi percepatan ke satuan m/s² sebelum mengkuadratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron (q = 1,602×10⁻¹⁹ C) dengan percepatan a = 10¹² m/s² memancarkan daya P = 5.71e-30 W. Latihan: Apa yang terjadi pada daya Larmor bila percepatan diperbesar 3× lipat?</p>
  <h4>Batas Cakupan</h4><p>Rumus Liénard–Wiechert penuh dibahas di buku awal cabang ini.</p>
  <h4>Keterkaitan</h4><p>Mendasari emisi sinkrotron Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektron berkecepatan konstan di ruang hampa tetap meradiasikan gelombang EM.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Siklotron vs Sinkrotron Relativistik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran spektrum dari satu garis sempit menjadi kontinum lebar pada elektron relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi siklotron dasar ν_c = eB/(2π m_e).</p>
  <h4>Poin bahasan</h4><p>Faktor Lorentz γ = E/(m_e c²); pancaran terfokus kerucut sudut 1/γ; puncak sinkrotron ~γ² ν_c.</p>
  <h4>Definisi &amp; notasi</h4><p>ν_c (Hz) ≈ 2,8 × 10⁶ · B (Gauss) (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan Gauss (1 T = 10⁴ G) bila memakai konstanta 2,8 MHz/G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam medan magnet B = 10 µG (10⁻⁵ G), frekuensi siklotron hanya 28 Hz; namun elektron relativistik γ = 10⁴ memancarkan puncak sinkrotron di pita ratusan MHz–GHz! Latihan: Hitung ν_c untuk medan magnet B = 1 Gauss.</p>
  <h4>Batas Cakupan</h4><p>Integral fungsi Bessel sinkrotron penuh dibahas di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan spektrum curam negatif Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi emisi sinkrotron sama dengan frekuensi siklotron non-relativistik.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Spektral Populasi Elektron dan Luminositas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kemiringan spektrum energi elektron p dengan indeks spektral radio α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung α = (1 − p) / 2 dari hukum pangkat energi elektron.</p>
  <h4>Poin bahasan</h4><p>N(E) dE ∝ E^(−p) menghasilkan S_ν ∝ ν^α dengan α = −(p−1)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai tipikal percepatan kejut supernova p ≈ 2,4 → α ≈ −0,7 (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus invers p = 1 − 2α untuk menaksir indeks energi elektron dari pengamatan radio.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah sisa supernova teramati dengan α = −0,65, maka indeks energi elektronnya adalah p = 1 − 2(−0,65) = 2,30. Latihan: Hitung α bila p = 2,6.</p>
  <h4>Batas Cakupan</h4><p>Batas pendinginan sinkrotron usia lanjut tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.E dan Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda negatif saat menghitung p dari α.</p>
  </details>
  <details>
  <summary><h3>D. Penyerapan Diri Sinkrotron (Synchrotron Self-Absorption)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa spektrum sumber kompak melengkung turun (ν^(+5/2)) di frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan spektrum tipis optis vs tebal optis pada sumber sinkrotron.</p>
  <h4>Poin bahasan</h4><p>Titik puncak (turnover frequency); batas suhu kecerahan elektron relativistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim tebal optis: S_ν ∝ ν^(+2,5) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi frekuensi turnover untuk memperkirakan ukuran sudut kompak sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah quasar kompak terang memiliki S_ν ∝ ν^(+2,5) di bawah 500 MHz lalu berubah menjadi ν^(−0,7) di atas 1 GHz. Latihan: Mengapa kemiringannya +2,5, bukan +2,0 seperti benda hitam Rayleigh–Jeans?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ekspansi jet relativistik AGN berada di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum transfer radiasi Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua sumber sinkrotron terus semakin terang tanpa batas di frekuensi sangat rendah.</p>
  </details>
  <details>
  <summary><h3>E. Luminositas Monokromatik Radio dari Fluks dan Jarak</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi kerapatan fluks teramati (Jy) ke daya instrinsik sumber (W/Hz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung L_ν = 4π d² S_ν dengan satuan SI yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Hukum kuadrat terbalik; konversi 1 pc = 3,086 × 10¹⁶ m.</p>
  <h4>Definisi &amp; notasi</h4><p>L_ν = 4π d² S_ν (W/Hz) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah jarak parsec ke meter dan Jansky ke W m⁻² Hz⁻¹ sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber 1 Jy pada jarak d = 1 kpc (3,086 × 10¹⁹ m) memiliki luminositas L_ν = 1.20e+14 W/Hz. Latihan: Berapa kali lipat luminositas meningkat jika jarak sebenarnya 10 kpc untuk fluks teramati yang sama?</p>
  <h4>Batas Cakupan</h4><p>Jarak luminositas kosmologi D_L untuk z tinggi dibahas di Kosmologi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke studi kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kuadrat jarak atau faktor 4π saat menghitung L_ν.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Radiasi Latar Gelombang Mikro Kosmik (CMB)</h2></summary>
<p><strong>Catatan:</strong> CMB adalah sinyal benda hitam paling sempurna yang pernah diukur manusia — contoh historis tak tertandingi dari deteksi sinyal kosmik di tengah derau penerima.</p>
  <details>
  <summary><h3>A. Spektrum Benda Hitam 2,725 K dan Puncak Wien</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang gelombang dan frekuensi puncak emisi CMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi puncak ν_max dan menjelaskan mengapa CMB jatuh di pita gelombang mikro.</p>
  <h4>Poin bahasan</h4><p>T_CMB ≈ 2,725 K; puncak di ν_max ≈ 160 GHz (λ ≈ 1,87 mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Wien frekuensi: ν_max (Hz) ≈ 5,879 × 10¹⁰ · T (K) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan Kelvin untuk T guna menemukan frekuensi puncak CMB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk T_CMB = 2,725 K, frekuensi puncaknya adalah ν_max ≈ 160.2 GHz (λ ≈ 1.87 mm). Latihan: Hitung ν_max untuk benda hitam bersuhu 300 K (ruang).</p>
  <h4>Batas Cakupan</h4><p>Sejarah rekombinasi kosmik z ≈ 1100 dibahas penuh di cabang Kosmologi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hukum benda hitam Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak CMB berada di frekuensi radio FM 100 MHz.</p>
  </details>
  <details>
  <summary><h3>B. Penemuan Penzias–Wilson dan Eliminasi Derau 3,5 K</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari studi kasus sejarah paling terkenal dalam audit noise budget.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa kelebihan suhu 3,5 K tidak bisa dijelaskan oleh derau alat maupun langit galaksi.</p>
  <h4>Poin bahasan</h4><p>Antena horn 20 kaki Bell Labs pada 4,08 GHz; pengujian beban cair helium; eliminasi gangguan burung merpati, atmosfer, dan kota.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa derau isotropik tak dapat dijelaskan (~3,5 K saat itu) terbukti sebagai fosil radiasi Big Bang (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu audit semua sumber derau sistematis (spillover, rugi pandu gelombang, atmosfer) sebelum mengklaim sinyal kosmik baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran di 4,08 GHz mengurangkan T_rx, T_atm, dan T_loss dari total T_sys dan tetap menyisakan ~3,5 K yang identik di segala arah langit siang maupun malam. Latihan: Sebutkan 2 uji sederhana untuk membuktikan sinyal datang dari luar atmosfer Bumi.</p>
  <h4>Batas Cakupan</h4><p>Deteksi anisotropi µK satelit COBE/WMAP/Planck berada di Kosmologi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi langsung noise budget Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kelebihan derau kecil konstan sebagai 'error kalibrasi' tanpa investigasi sistematis.</p>
  </details>
  <details>
  <summary><h3>C. Skala Fluktuasi Anisotropi (µK) dan Tantangan SNR</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan sensitivitas ekstrem untuk mengukur variasi suhu ΔT/T ~ 10⁻⁵.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu integrasi yang dibutuhkan agar ΔT_rms ≤ 10 µK.</p>
  <h4>Poin bahasan</h4><p>ΔT ≈ 30 µK di atas latar 2,725 K; dominasi foreground debu galaksi dan sinkrotron.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_rms = T_sys / √(n_p B τ) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lebar pita sangat lebar (GHz) dan derau kriogenik super-rendah untuk mencapai µK.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T_sys = 20 K, B = 10 GHz, n_p = 2, untuk mencapai ΔT_rms = 10 µK dibutuhkan τ = (20/1e-5)² / (2×10¹⁰) = 200.0 detik! Latihan: Berapa τ jika B hanya 100 MHz?</p>
  <h4>Batas Cakupan</h4><p>Spektrum daya angular C_ℓ CMB dibahas di Kosmologi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan persamaan radiometer Bab 5.A pada rezim ekstrem.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal 2,7 K mudah diamati tanpa memisahkan emisi atmosfer 10–30 K.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan Foreground Langit pada Pengamatan CMB</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perbedaan indeks spektral α untuk membersihkan peta langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pengamatan CMB membutuhkan banyak frekuensi sekaligus.</p>
  <h4>Poin bahasan</h4><p>Sinkrotron kuat di frekuensi rendah (&lt; 30 GHz); debu termal kuat di tinggi (&gt; 150 GHz); jendela bersih ~70–100 GHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks spektral berbeda memungkinkan ekstraksi komponen murni CMB (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva kecerahan terhadap frekuensi untuk memisahkan CMB datar dari debu dan sinkrotron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengamatan hanya pada 1,4 GHz dipenuhi emisi sinkrotron galaksi; memadukan 30 GHz, 70 GHz, dan 353 GHz memungkinkan pengurangan foreground akurat. Latihan: Mengapa jendela paling bersih CMB berada di sekitar ~70–100 GHz?</p>
  <h4>Batas Cakupan</h4><p>Metode statistika pemisahan komponen ILC/SMICA di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengukur langit pada satu frekuensi tunggal lalu langsung menganggap seluruh suhu ekstra adalah CMB.</p>
  </details>
  <details>
  <summary><h3>E. Polarisasi E-mode dan B-mode sebagai Batas Riset Masa Kini</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan skala ultra-lemah polarisasi CMB tanpa masuk ke kosmologi inflasi mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan orde besaran intensitas total CMB (K), anisotropi suhu (µK), dan polarisasi (nK–µK).</p>
  <h4>Poin bahasan</h4><p>Rasio skala ekstrem: 2,7 K → 30 µK → &lt; 100 nK.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran polarisasi B-mode membutuhkan stabilitas polarisasi dan isolasi sidelobe luar biasa (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka perbandingan orde besaran saat mengevaluasi kebutuhan teknis eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal B-mode 100 nK lebih lemah 27 juta kali dibanding suhu rata-rata CMB 2,725 K — setara mencari satu butir pasir di pantai penuh! Latihan: Mengapa gangguan RFI dan polarisasi silang antena menjadi penghalang utama deteksi B-mode?</p>
  <h4>Batas Cakupan</h4><p>Teori inflasi kosmik gelombang gravitasi primordial berada di Kosmologi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka studi kasus terpadu Bab 14–18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sensitivitas deteksi suhu total dengan sensitivitas deteksi polarisasi lemah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 1: Perancangan Noise Budget Teleskop 1,4 GHz</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan Bab 2–5 ke dalam satu rancangan anggaran derau lengkap ujung-ke-ujung untuk mendeteksi sumber 5 mJy pada 1,4 GHz.</p>
  <details>
  <summary><h3>A. Spesifikasi Misi dan Parameter Target</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan frekuensi, lebar pita, resolusi, dan ambang SNR 5σ sebagai target desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel kebutuhan misi deteksi sinyal radio lemah.</p>
  <h4>Poin bahasan</h4><p>Target S = 5 mJy pada f = 1,4 GHz, SNR ≥ 5σ, B = 64 MHz, n_p = 2, D = 25 m.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keberhasilan: σ_S ≤ 1,0 mJy dalam waktu integrasi wajar (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis seluruh batasan misi sebelum memilih spesifikasi antena dan LNA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk target S = 5 mJy dan SNR = 5σ, ketidakpastian fluks maksimum yang diizinkan adalah σ_S = 5 / 5 = 1,0 mJy. Latihan: Tentukan σ_S maksimum jika target dinaikkan ke SNR = 7σ.</p>
  <h4>Batas Cakupan</h4><p>Anggaran biaya konstruksi teleskop tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1–5.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemilihan alat tanpa menetapkan target SNR dan fluks minimum.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Antena, Efisiensi, dan Spillover</h3></summary>
  <p><strong>Catatan:</strong> Menghitung A_eff, FWHM, dan kontribusi T_spill sistem D = 25 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_spill dan sensitivitas Γ (K/Jy).</p>
  <h4>Poin bahasan</h4><p>η_A = 0,60 → A_eff = 294,5 m²; FWHM ≈ 0,60°; f_spill = 0,02 → T_spill = 6 K.</p>
  <h4>Definisi &amp; notasi</h4><p>Γ = A_eff / (2 k_B) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah FWHM jauh lebih lebar dari ukuran sudut sumber target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: D = 25 m, η_A = 0,60 menghasilkan A_eff = 294.5 m² dan Γ = 0.107 K/Jy. T_spill = 0,02 × 300 = 6,0 K. Latihan: Hitung kenaikan T_spill bila antena diarahkan terlalu rendah dekat ufuk (f_spill = 0,08).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis angin terhadap struktur parabola.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek elevasi rendah terhadap naiknya T_atm dan T_spill.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Kaskade LNA, Kabel, dan Total T_sys</h3></summary>
  <p><strong>Catatan:</strong> Menghitung T_rx dan menjumlahkan seluruh kontribusi langit hingga penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel lengkap T_sys dari enam komponen utama.</p>
  <h4>Poin bahasan</h4><p>T_CMB = 2,7 K, T_gal = 1,3 K, T_atm = 2,0 K, T_spill = 6,0 K, T_loss = 3,0 K, T_rx = 15,0 K → T_sys = 30,0 K.</p>
  <h4>Definisi &amp; notasi</h4><p>Total T_sys = 30,0 K; SEFD = 2 k_B T_sys / A_eff (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa komponen terbesar (T_rx = 50% total) untuk prioritas optimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T_sys = 30,0 K dengan A_eff = 294.5 m² menghasilkan SEFD = 281.3 Jy. Bila LNA diletakkan di belakang kabel 1 dB (L = 1,26), T_sys melonjak &gt; 100 K! Latihan: Hitung SEFD baru bila T_rx ditekan dari 15 K menjadi 5 K.</p>
  <h4>Batas Cakupan</h4><p>Perubahan musiman kelembapan atmosfer diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tambahan rugi sakelar kalibrasi di depan LNA.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Waktu Integrasi Total dan Efisiensi Pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu on-source τ dan waktu jam dinding termasuk overhead kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung τ dari SEFD, S, SNR, B, dan n_p.</p>
  <h4>Poin bahasan</h4><p>τ = (SNR · SEFD / S)² / (n_p · B); faktor overhead kalibrasi on–off (~1,5–2×).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan satuan Hz untuk B dan Jy untuk S/SEFD (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan overhead kalibrasi dan slew antena ke dalam jadwal teleskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk S = 5 mJy (0,005 Jy), SNR = 5, SEFD = 281.3 Jy, n_p = 2, B = 64 MHz → τ = (5×281.3/0,005)² / (2×64e6) = 618.0 detik (~10,3 menit!). Latihan: Hitung τ untuk target lebih lemah S = 1 mJy.</p>
  <h4>Batas Cakupan</h4><p>Efek flagging RFI 20% dapat ditambahkan sebagai faktor keamanan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menjadwal waktu observasi hanya sebesar τ on-source tanpa waktu kalibrator.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sensitivitas: Mana yang Paling Menguntungkan Diperbaiki?</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak menggandakan D, menggandakan B, atau memangkas T_sys separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeringkat investasi peningkatan performa secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>τ ∝ T_sys², τ ∝ B⁻¹, τ ∝ D⁻⁴! (karena A_eff ∝ D² dan SEFD ∝ D⁻²).</p>
  <h4>Definisi &amp; notasi</h4><p>Memperbesar diameter piringan atau mendinginkan LNA memberi dampak jauh lebih besar daripada sekadar memperlebar pita sedikit (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio penghematan τ sebelum menyetujui anggaran modifikasi teleskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggandakan D (2×) memangkas waktu integrasi sebesar faktor 2⁴ = 16×; memangkas T_sys separuh (0,5×) memangkas τ sebesar 4×; menggandakan B hanya memangkas τ sebesar 2×! Latihan: Jika B dinaikkan 4× lipat, berapa faktor penurunan waktu integrasi?</p>
  <h4>Batas Cakupan</h4><p>Biaya kapital peningkatan D vs LNA tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 1 dan membuka Studi Kasus 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan lebar pita B sama dampaknya dengan menggandakan diameter piringan D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 2: Pencarian Pulsar Baru di Pita 400–800 MHz</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan fisika plasma, dedispersion, dan radiometer pulsar untuk merancang strategi survei pencarian bintang neutron.</p>
  <details>
  <summary><h3>A. Pilihan Pita Frekuensi dan Kompromi Fluks vs Hamburan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan spektrum curam pulsar (α ≈ −1,6) terhadap pelebaran hamburan (τ_s ∝ ν⁻⁴).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pita frekuensi optimum untuk target bidang galaksi vs lintang tinggi.</p>
  <h4>Poin bahasan</h4><p>Fluks pulsar jauh lebih terang di frekuensi rendah, tetapi dispersi dan hamburan jauh lebih parah di bidang galaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>S_ν ∝ ν^(−1,6) vs τ_s ∝ DM² ν^(−4) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 350–800 MHz untuk lintang tinggi (DM kecil); gunakan 1,4 GHz untuk bidang galaksi (DM besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pulsar rata-rata memiliki fluks (400/1400)^(−1,6) ≈ 7,4× lebih terang pada 400 MHz dibanding 1,4 GHz, namun waktu hamburannya (1400/400)⁴ ≈ 150× lebih lebar! Latihan: Mengapa survei pulsar dekat pusat galaksi dilakukan pada ≥ 2 GHz?</p>
  <h4>Batas Cakupan</h4><p>Model distribusi populasi pulsar galaksi dirujuk ke Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1.E dan Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi rendah tanpa memeriksa batas pelebaran pulsa.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Jumlah Kanal Spektrometer (N_chan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar kanal Δν maksimum agar smearing dalam satu kanal tidak melampaui lebar pulsa W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N_chan = B / Δν untuk survei DM target.</p>
  <h4>Poin bahasan</h4><p>Syarat Δt_chan = 8300 DM Δν / ν³ ≤ W_min.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas minimum jumlah kanal meningkat tajam pada frekuensi rendah (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Δν pada frekuensi terendah pita pengamatan (worst-case).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk DM_max = 100, ν = 400 MHz, target smearing ≤ 0,5 ms → Δν_max = 0,0005×400³ / (8300×100) = 0.039 MHz (~38,6 kHz). Pada B = 400 MHz butuh ≥ 10.375 kanal! Latihan: Hitung Δν_max bila target adalah pulsar periode panjang W = 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Biaya komputasi FFT kanalisasi tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi tengah pita saat menghitung batas terburuk dispersion smearing.</p>
  </details>
  <details>
  <summary><h3>C. Pengambilan Data, Pencuplikan Waktu, dan Ukuran File</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju data mentah survei radio astronomi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran data (GB/jam) dari N_chan, n_p, dan δt.</p>
  <h4>Poin bahasan</h4><p>Laju data = N_chan × n_p × (bit/8) / δt (Byte/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi waktu δt ≤ W_min/2 mencegah kehilangan puncak pulsa (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi Byte/s × 3600 / 10⁹ untuk mendapatkan GB per jam pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N_chan = 4096, n_p = 1 (Stokes I), 8-bit (1 B), δt = 100 µs → laju = 40,96 MB/s = 147,5 GB/jam! Latihan: Berapa GB data dihasilkan oleh survei 10 jam pada konfigurasi yang sama?</p>
  <h4>Batas Cakupan</h4><p>Kompresi lossless data astronomi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Nyquist Bab 3.E dengan logistik pengamatan.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan survei jutaan sampel tanpa menghitung kapasitas penyimpanan disk.</p>
  </details>
  <details>
  <summary><h3>D. Pipeline Pencarian: Flagging RFI → Dedispersion → FFT/Folding</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pengolahan sinyal dari data mentah hingga kandidat terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan wajib tiap tahap pipeline pulsar.</p>
  <h4>Poin bahasan</h4><p>Flagging RFI (waktu &amp; kanal) → bank ratusan nilai uji DM → FFT/folding tiap DM → penyaringan DM=0 → peringkat kandidat.</p>
  <h4>Definisi &amp; notasi</h4><p>Melewati flagging RFI awal akan mengotori ribuan uji DM dengan puncak palsu (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan inspeksi visual plot diagnostik pada seluruh kandidat SNR ≥ 7σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu lonjakan radar singkat di 5% pita frekuensi tanpa flagging dapat memicu 50 kandidat palsu di berbagai DM. Flagging awal langsung memangkas kandidat palsu hingga &gt; 90%. Latihan: Mengapa pencarian FFT lebih cepat daripada epoch folding langsung pada semua periode?</p>
  <h4>Batas Cakupan</h4><p>Implementasi perangkat lunak PRESTO dirujuk ke dokumentasinya.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6.B dan Bab 8.C–D.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan pipeline secara terbalik (melakukan FFT sebelum membuang RFI).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Konfirmasi dan Batas Klaim Deteksi Baru</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan standar pembuktian ilmiah sebelum mengumumkan sinyal periodik langit baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol konfirmasi minimal dua pengamatan independen.</p>
  <h4>Poin bahasan</h4><p>Konfirmasi pada hari berbeda (bukan satu malam); verifikasi DM &gt; 0 konsisten; posisi langit selaras FWHM; pengecekan katalog pulsar dikenal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal yang hanya muncul sekali diklasifikasikan sebagai transien/RFI sampai terbukti ulang (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan koordinat RA/Dec, P, dan DM terhadap katalog ATNF sebelum menyimpulkan penemuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kandidat pulsar berperiode 1,234 s dan DM = 42,1 pc cm⁻³ ditemukan pada 12 Mei; pengamatan ulang 20 Mei pada posisi langit sama berhasil menangkap kembali pulsa tepat pada P dan DM identik → terkonfirmasi! Latihan: Mengapa pengamatan konfirmasi kedua sebaiknya dilakukan saat orientasi langit dan RFI lokal berbeda?</p>
  <h4>Batas Cakupan</h4><p>Prosedur penerbitan makalah astronomi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 2.</p>
  <h4>Kesalahan umum</h4><p>Mengumumkan temuan baru hanya dari satu deteksi tunggal tanpa konfirmasi ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 3: Deteksi Sinyal Terbatas Teknologi (SETI) &amp; Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana konsep yang sama persis (noise budget, RFI, Doppler drift) dipakai untuk mencari sinyal pita ultra-sempit buatan.</p>
  <details>
  <summary><h3>A. Sinyal Pita Ultra-Sempit (Hz) vs Lebar Pita Astronomis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ciri fisika sinyal buatan ber-lebar pita beberapa Hz dari awan gas ribuan Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keunggulan SNR bila lebar pita penerima disesuaikan dengan lebar pita sinyal Δν_sig.</p>
  <h4>Poin bahasan</h4><p>Awan gas termal tidak mampu memancarkan garis lebih sempit dari ~1 kHz (pelebaran termal Doppler); sinyal buatan dapat ber-lebar ≤ 1 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>SNR pita sempit maksimal saat Δν_kanal ≈ Δν_sig (matched filter) (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan resolusi FFT ultra-tinggi (resolusi Hz) untuk memaksimalkan SNR sinyal koheren sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan lebar kanal dari 1 kHz ke 1 Hz pada sinyal koheren 1 Hz menaikkan SNR sebesar √(1000/1) = 31,6× lipat! Latihan: Mengapa kanal terlalu sempit (0,01 Hz) justru dapat merugikan bila sinyal mengalami drift frekuensi?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi probabilitas astrobiologi persamaan Drake berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip resolusi Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mencari sinyal koheren 1 Hz menggunakan kanal spektrometer lebar 1 MHz.</p>
  </details>
  <details>
  <summary><h3>B. Laju Pergeseran Doppler (Drift Rate) Akibat Rotasi Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran frekuensi Hz/s yang dialami sinyal luar angkasa akibat gerak relatif Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung drift maksimum ν_dot = ν₀ (a/c) akibat percepatan rotasi Bumi.</p>
  <h4>Poin bahasan</h4><p>Percepatan sentripetal ekuator Bumi a ≈ 0,034 m/s²; menghasilkan drift frekuensi konstan bagi sinyal diam di luar Bumi — berbeda dari RFI lokal statis (drift ≈ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>ν_dot ≈ ν₀ · (a_rel / c) (Hz/s) (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan koreksi de-drift pada bidang waktu–frekuensi seperti dedispersion pada pulsar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ν₀ = 1420 MHz, percepatan rotasi Bumi ekuator a = 0,034 m/s² menghasilkan drift |ν_dot| ≈ 0.16 Hz/s. Selama 5 menit (300 s), sinyal bergeser ~48 Hz! Latihan: Mengapa sinyal dengan drift eksak 0,000 Hz/s hampir pasti RFI dari Bumi?</p>
  <h4>Batas Cakupan</h4><p>Koreksi rotasi planet target asing tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efek Doppler Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan drift Doppler saat mengintegrasikan sinyal 1 Hz selama berjam-jam.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Pengamatan ON–OFF untuk Eliminasi RFI</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pengamatan bergantian antara target dan langit kosong terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan logika penyaringan ABACAD untuk membuktikan sinyal berasal dari arah target.</p>
  <h4>Poin bahasan</h4><p>Pola A (target) → B (langit kosong) → A → C → A → D; sinyal asli HANYA muncul di A dan hilang total di B/C/D.</p>
  <h4>Definisi &amp; notasi</h4><p>RFI yang masuk sidelobe biasanya muncul pada seluruh pemindaian A, B, C, dan D secara bersamaan (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib pastikan jeda perpindahan antena singkat dan ambang SNR konsisten di semua sesi ON.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sinyal sempit 1420,8 MHz muncul terang di A₁, A₂, A₃, namun hilang sempurna di B, C, dan D → kandidat kuat lolos filter lokal (meski tetap butuh cek katalog satelit!). Latihan: Mengapa pola ON–OFF bergantian lebih aman dibanding mengamati 1 jam ON diikuti 1 jam OFF?</p>
  <h4>Batas Cakupan</h4><p>Algoritma pencarian turboSETI penuh dirujuk ke repositorinya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.B dan Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengamati target saja tanpa referensi langit kosong OFF.</p>
  </details>
  <details>
  <summary><h3>D. Fast Radio Bursts (FRB): Pulsa Tunggal Ekstragalaktik</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan sifat unik pulsa milidetik tunggal ber-DM sangat tinggi yang tak berulang secara periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana nilai DM FRB yang jauh melampaui batas galaksi membuktikan asal ekstragalaktik.</p>
  <h4>Poin bahasan</h4><p>DM galaksi Bima Sakti tipikal beberapa puluh hingga ratusan pc cm⁻³; FRB memiliki DM ratusan hingga ribuan pc cm⁻³; deteksi real-time single-pulse.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tiba terdispersi Δt ∝ DM ν⁻² tetap menjadi penanda fisik utama keaslian FRB (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teleskop medan pandang lebar (seperti CHIME) untuk memaksimalkan peluang menangkap ledakan langka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika model galaksi hanya menyumbang DM_gal = 40 pc cm⁻³ di arah tertentu, tetapi pulsa milidetik tunggal terukur DM = 850 pc cm⁻³, maka kelebihan 810 pc cm⁻³ membuktikan asalnya dari ruang antargalaksi! Latihan: Mengapa FRB jauh lebih sulit dikonfirmasi ulang dibandingkan pulsar periodik?</p>
  <h4>Batas Cakupan</h4><p>Model magnetar sumber FRB dibahas di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7.B pada fenomena transien modern.</p>
  <h4>Kesalahan umum</h4><p>Menolak pulsa tunggal ber-DM ekstrem hanya karena tidak muncul pada pengamatan kedua.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Sinyal Anomali Secara Skeptis dan Ilmiah</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan hierarki pembuktian fisika untuk menghindari klaim sensasional prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun 5 daftar periksa sebelum menyatakan suatu anomali sebagai sinyal astronomis asli.</p>
  <h4>Poin bahasan</h4><p>5 cek: (1) bukan interferensi lokal/satelit; (2) lolos ON–OFF; (3) memiliki drift Doppler atau DM fisik; (4) teramati dua stasiun/waktu berbeda; (5) perhitungan SNR dan trials factor bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip ilmiah: klaim luar biasa menuntut verifikasi luar biasa di atas noise budget dan RFI (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu hipotesis nol (RFI atau artefak alat) terlebih dahulu sampai benar-benar gugur oleh bukti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal 'BLC1' terkenal yang sempat lolos penyaringan awal akhirnya teridentifikasi sebagai harmonisa intermodulasi lokal setelah analisis lintas pita frekuensi lengkap. Latihan: Sebutkan 1 tes independen terbaik dengan dua teleskop berbeda untuk menggugurkan RFI lokal.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sejarah detail SETI dirujuk ke publikasi jurnal aslinya.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji harmonisa/satelit ketika menemukan puncak sempit aneh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kalibrator Langit Terang: Matahari, Jupiter, dan Cassiopeia A</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pengukuran radio astronomi nyata memakai tiga sumber terkuat di langit sebelum masuk ke sintesis penutup cabang.</p>
  <details>
  <summary><h3>A. Radiasi Radio Matahari Tenang vs Ledakan Surya</h3></summary>
  <p><strong>Catatan:</strong> Membedakan emisi bremsstrahlung korona tenang dari burst non-termal kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan suhu antena akibat piringan Matahari tenang.</p>
  <h4>Poin bahasan</h4><p>Fluks Matahari tenang ~10⁴–10⁵ Jy pada cm–dm (berubah terhadap frekuensi); flare/burst naik hingga jutaan Jy.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran sudut Matahari ~0,5° sehingga dapat teresolusi sebagian oleh piringan besar (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor pengisian berkas f_fill = (θ_src / θ_beam)² saat sumber lebih kecil dari FWHM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan FWHM = 1,0° dan diameter sudut Matahari 0,5°, faktor pengisian berkasnya adalah f_fill ≈ (0,5/1,0)² = 0,25. Jika T_B ≈ 10⁴ K, kenaikan T_A ≈ 2500 K! Latihan: Mengapa mengamati Matahari dengan piringan parabola logam mengilap dapat membakar feed horn bila tak berpelindung?</p>
  <h4>Batas Cakupan</h4><p>Fisika medan magnet corona aktif dibahas di Fisika Matahari.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan sumber terang Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan teleskop sensitif ber-LNA langsung ke Matahari tanpa atenuator.</p>
  </details>
  <details>
  <summary><h3>B. Emisi Siklotron dan Dekameter Jupiter (10–30 MHz)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinyal radio planet paling kuat di bawah 40 MHz akibat interaksi magnetosfer Jupiter–Io.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi siklotron maksimum dari medan magnet kutub Jupiter (~14 Gauss).</p>
  <h4>Poin bahasan</h4><p>ν_c = 2,8 MHz/G × B; medan kutub ~14 G memberi batas atas emisi ~39 MHz; sangat peka posisi orbit satelit Io.</p>
  <h4>Definisi &amp; notasi</h4><p>Pita dekameter (15–30 MHz) menembus ionosfer terutama pada malam hari saat f_p ionosfer turun (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan antena dipol setengah gelombang λ/2 pada 20 MHz (panjang ~7,5 m) untuk percobaan deteksi Jupiter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan medan magnet Jupiter B ≈ 14 G, frekuensi siklotron elektron maksimumnya adalah ν_c = 2,8 × 14 = 39,2 MHz — cocok dengan pengamatan cutoff radio dekameter Jupiter! Latihan: Hitung panjang dipol setengah gelombang untuk frekuensi 20,1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme instabilitas siklotron maser berada di Astrofisika Planet.</p>
  <h4>Keterkaitan</h4><p>Menerapkan frekuensi siklotron Bab 12.B pada planet nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengamati ledakan dekameter Jupiter menggunakan piringan parabola 1,4 GHz.</p>
  </details>
  <details>
  <summary><h3>C. Cassiopeia A (Cas A) sebagai Kalibrator Fluks Utama</h3></summary>
  <p><strong>Catatan:</strong> Memahami sifat sisa supernova muda yang fluksnya menurun perlahan akibat ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi fluks kalibrator Cas A terhadap perubahan tahun pengamatan.</p>
  <h4>Poin bahasan</h4><p>Cas A (~2400 Jy pada 1,4 GHz) meluruh ~0,6–0,8%/tahun akibat pendinginan adiabatik; standar skala Baars.</p>
  <h4>Definisi &amp; notasi</h4><p>S(t) = S(t₀) · (1 − r)^(t − t₀), dengan r laju penurunan tahunan (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu perbarui nilai S_cal Cas A sesuai tahun pengamatan saat melakukan kalibrasi absolut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Cas A memiliki S(2015) = 2400 Jy dan laju peluruhan r = 0,007/tahun, setelah 10 tahun (2025) fluksnya turun menjadi 2400 × (0,993)¹⁰ ≈ 2237 Jy. Latihan: Hitung perkiraan fluks setelah 20 tahun dengan laju peluruhan sama.</p>
  <h4>Batas Cakupan</h4><p>Peta morfologi X-ray Chandra Cas A berada di Astrofisika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kalibrasi bandpass Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka katalog Cas A tahun 1980 tanpa koreksi ekspansi tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Bulan sebagai Kalibrator Termal dan Uji Pola Berkas</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan Bulan (~220 K) yang mudah dilacak untuk mengukur efisiensi apertur dan FWHM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_A Bulan untuk memverifikasi akurasi pointing dan gain teleskop.</p>
  <h4>Poin bahasan</h4><p>Suhu kecerahan termal Bulan ~200–250 K pada gelombang cm; variasi fase kecil di kedalaman regolit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Bulan mengisi penuh berkas utama (θ_src ≫ FWHM), T_A ≈ η_mb · T_B (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemindaian silang (cross-scan) melintasi Bulan untuk mengukur lebar FWHM dan kesalahan arah (pointing offset).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemindaian melintasi Bulan bersuhu T_B = 220 K memakai teleskop ber-η_mb = 0,70 yang ber-berkas sempit (0,2° &lt; 0,5°), puncak kenaikan suhu antena adalah T_A = 0,70 × 220 = 154 K. Latihan: Mengapa Bulan merupakan kalibrator suhu yang sangat stabil di gelombang cm dibanding Matahari?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dielektrik debu regolit lunar di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian antena Bab 2 dengan kalibrasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan ukuran sudut Bulan vs FWHM saat memakai rumus T_A.</p>
  </details>
  <details>
  <summary><h3>E. Peta Kalibrator Standar Lintas Pita (VLA/ATCA)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip memilih kalibrator titik (unresolved) yang sesuai panjang baseline array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat θ_cal ≪ λ/B agar kalibrator fase valid untuk interferometer.</p>
  <h4>Poin bahasan</h4><p>Contoh kalibrator kompak: 3C 286, 3C 48, 3C 147; stabil terhadap waktu dan terpolarisasi diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrator titik menghasilkan amplitudo visibilitas konstan di seluruh baseline array (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kalibrator teresolusi sebagian pada baseline terpanjang array Anda sebelum mengunci skala fluks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada array ber-resolusi 1 detik busur, sebuah sumber berdiameter 10 detik busur (seperti Cas A) akan teresolusi penuh sehingga gagal menjadi kalibrator fase; sebaliknya quasar kompak 3C 286 (&lt; 0,1″) ideal. Latihan: Sebutkan 2 syarat ideal sebuah kalibrator bandpass dan fase interferometer.</p>
  <h4>Batas Cakupan</h4><p>Katalog koordinat penuh seluruh kalibrator VLA dirujuk ke situs resmi NRAO.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan mengantar ke Bab 18 (rekapitulasi akhir).</p>
  <h4>Kesalahan umum</h4><p>Memakai sumber lebar teresolusi seperti Cas A sebagai kalibrator fase baseline panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rekapitulasi Rumus, Kesalahan Umum, dan Peta Cabang Gelombang EM</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mensintesis seluruh buku menjadi daftar periksa desain pengamatan radio serta peta keterkaitan menuju cabang Astrofisika dan buku lain.</p>
  <details>
  <summary><h3>A. Ringkasan Alur Kerja End-to-End Deteksi Sinyal Langit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tujuh tahap dari pemilihan frekuensi hingga konfirmasi ilmiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan ketujuh tahap rancangan deteksi sinyal radio lemah secara berurutan.</p>
  <h4>Poin bahasan</h4><p>1. Pilih frekuensi &amp; jendela atmosfer; 2. Hitung A_eff &amp; FWHM; 3. Susun T_sys (Friis + langit); 4. Hitung SEFD &amp; τ; 5. Bersihkan RFI &amp; kalibrasi bandpass; 6. Koreksi plasma (DM/RM/Doppler); 7. Uji statistik &amp; konfirmasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketujuh tahap saling mengunci: satu kesalahan kecil di Tahap 3 (misal kabel rugi sebelum LNA) menggagalkan seluruh jadwal Tahap 4 (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadikan 7 tahap ini checklist wajib di awal setiap proposal praktikum atau eksperimen radio.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada eksperimen HI 21 cm kampus, alur 7 tahap membantu mendeteksi sejak awal bahwa LNA harus dipasang di fokus parabola (bukan di ujung kabel 15 m). Latihan: Di tahap manakah perhitungan formula Ruze σ ≤ λ/16 harus diverifikasi?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengajuan waktu observatorium internasional tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyatu dengan seluruh Bab 1–16.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli komponen SDR mahal sebelum menyusun anggaran derau Tahap 3.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Rumus Inti yang Wajib Dikuasai</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan satu halaman seluruh persamaan operasional buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih persamaan yang tepat dan memeriksa konsistensi satuan SI/Jansky.</p>
  <h4>Poin bahasan</h4><p>λ = c/f; A_eff = η_A π(D/2)²; FWHM ≈ 1,22 λ/D; T_rx (Friis); ΔT_rms = T_sys/√(n_p B τ); SEFD = 2 k_B T_sys/A_eff; Δt = 4148,8 DM(ν₁⁻² − ν₂⁻²); θ_int ≈ λ/B.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan konversi wajib: 1 Jy = 10⁻²⁶ W m⁻² Hz⁻¹; G_lin = 10^(G_dB/10) (Condon &amp; Ransom, 2016; Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan pemeriksaan dimensi satuan sebelum memasukkan angka akhir ke laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memastikan satuan B dalam Hz, τ dalam detik, dan S/SEFD sama-sama dalam Jy membuat perhitungan SNR bebas kesalahan faktor 10⁶ atau 10²⁶. Latihan: Periksa dimensi satuan dari 2 k_B T_sys / A_eff untuk membuktikan hasilnya W m⁻² Hz⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Penurunan teoretis lengkap persamaan Maxwell tetap berada di buku awal cabang ini.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat lintas Bab 1–15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan MHz dengan Hz atau dB dengan rasio linier.</p>
  </details>
  <details>
  <summary><h3>C. Sepuluh Kesalahan Konseptual Paling Sering Terjadi</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan jebakan klasik yang membingungkan mahasiswa fisika maupun penghobi radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan menghindari seluruh 10 jebakan perhitungan dan observasi radio.</p>
  <h4>Poin bahasan</h4><p>Meliputi: lupa faktor 1/2 polarisasi tunggal; gain dB masuk Friis; kabel panjang sebelum LNA; lupa trials factor 3σ; mengira D kecil cukup untuk resolusi tinggi; mengabaikan DM=0; lupa T_gal frekuensi rendah; menyamakan FWHM dengan resolusi array; lupa koreksi Doppler Bumi; mengabaikan filter RF.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar ini bertindak sebagai audit mandiri sebelum menerbitkan laporan eksperimen (Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap butir yang relevan pada desain praktikum Anda dan verifikasi satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan klasik paling mahal adalah menaruh 5 m kabel koaksial biasa sebelum LNA 30 K — langsung melipatgandakan suhu derau sistem hingga beberapa kali lipat. Latihan: Pilih 2 kesalahan dari daftar dan hitung dampak numeriknya.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan elektronik soldering berada di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh bagian Kesalahan umum Bab 1–16.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hasil eksperimen tanpa memeriksa ulang efek kabel rugi dan filter anti-aliasing.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis Cabang Gelombang Elektromagnetik dan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh buku dalam cabang Gelombang EM menuju praktik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melihat benang merah antara persamaan gelombang vakum, pandu gelombang, antena, polarisasi, dan deteksi langit.</p>
  <h4>Poin bahasan</h4><p>Perjalanan lengkap cabang: propagasi vakum/medium → batas &amp; pemantulan → pandu gelombang → radiasi dipol Larmor → aplikasi nyata mendeteksi sinyal langit (Buku 39).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh hukum elektrodinamika klasik Griffiths (2024) dan Purcell &amp; Morin (2013) bekerja serentak pada satu piringan parabola radio.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemahaman terpadu ini sebagai batu loncatan sebelum mempelajari mekanika kuantum atau astrofisika lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran garis HI 21 cm sekaligus memvalidasi teori kuantisasi spin atom, hukum radiasi benda hitam, gelombang EM, polarisasi, dan statistik derau termal. Latihan: Sebutkan 3 konsep dari buku awal cabang Gelombang EM yang langsung terpakai di dalam Buku 39 ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang daftar isi cabang lain secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup cabang Gelombang Elektromagnetik dan Radiasi.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari persamaan Maxwell secara matematis terpisah tanpa melihat wujud eksperimentalnya.</p>
  </details>
  <details>
  <summary><h3>E. Peta Rujukan Lanjutan Menuju Magnetostatika dan Astrofisika</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku berikutnya dalam estafet bidang Fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan referensi lanjutan sesuai minat: teori medan EM atau astronomi observasional.</p>
  <h4>Poin bahasan</h4><p>Untuk kelanjutan teori medan magnet, gaya Lorentz, dan Hukum Biot–Savart → Buku 40 &amp; 41 (Magnetostatika dan Induksi); untuk evolusi pulsar, quasar, dan CMB → cabang Astrofisika, Kosmologi, dan Relativitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 39 adalah jembatan terapan antara Elektromagnetisme dasar dan Astronomi Observasional modern (Griffiths, 2024; Condon &amp; Ransom, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan buku ini dengan katalog dan perangkat lunak terbuka radio astronomi saat melanjutkan ke proyek riset nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mahasiswa yang ingin mendalami kumparan magnet penunjuk arah dan medan B lanjut dapat langsung melanjutkan ke Buku 40 (*Gaya Magnet dan Medan B*), sedangkan yang ingin mendalami kosmologi inflasi beralih ke cabang Astrofisika. Latihan: Susun rencana belajar 2 langkah lanjutan sesuai proyek Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat panduan teknis pemrograman Python/CASA lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup tuntas Blueprint Buku 39 dan menyerahkan estafet ke Buku 40.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selesainya pengantar radiasi ini menggantikan studi mendalam elektrostatika dan magnetostatika.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Condon, J. J., &amp; Ransom, S. M. (2016). <em>Essential Radio Astronomy</em>. Princeton, NJ: Princeton University Press. ISBN 978-0-691-13779-7.</li>
<li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (ed. ke-5). Cambridge: Cambridge University Press. ISBN 978-1-009-39775-9. https://doi.org/10.1017/9781009397735.</li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (ed. ke-3). Cambridge: Cambridge University Press. ISBN 978-1-107-01402-2.</li>
</ul>
