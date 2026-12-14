<h1>Sistem Geotermal: Dry Steam, Flash, dan Binary Cycle</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Termodinamika konversi energi geotermal, sistem <em>dry steam</em>, <em>single-flash</em>, <em>double-flash</em>, <em>triple-flash</em>, siklus biner (ORC dan Kalina), pemilihan fluida kerja, sistem hibrida (<em>flash-binary</em>, geotermal-surya, CHP), pemanfaatan langsung (diagram Lindal dan pompa kalor geotermal), pengendalian kerak serta korosi, dan studi kasus sistem konversi PLTP Indonesia. TIDAK membahas potensi sumber daya secara umum (Buku 07), eksplorasi geologi-geokimia-geofisika (Buku 09), konstruksi mekanikal-elektrikal turbin-generator serta sistem kelistrikan PLN/IPP (Buku 10), maupun regulasi UU 21/2014 dan AMDAL (Buku 11).</p>

<details>
<summary><h2>Bab 1: Kerangka Termodinamika Sistem Konversi Energi Geotermal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada landasan termodinamika fluida geotermal, peta efisiensi energi dan eksergi, serta klasifikasi sistem konversi berdasarkan suhu dan entalpi reservoir, tanpa membahas metode eksplorasi geologi maupun detail desain mekanikal turbin.</p>

  <details>
  <summary><h3>A. Hukum Pertama dan Kedua Termodinamika pada Fluida Geotermal</h3></summary>

  <p><strong>Catatan:</strong> Membahas neraca energi dan entropi fluida panas bumi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun neraca aliran tunak dan menentukan kerja maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum I: perubahan entalpi; Hukum II: produksi entropi; T₀ memengaruhi kerja maksimum; bedakan kerja bersih dan rugi panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ = laju massa; h, s = entalpi, entropi; q, w = kalor, kerja spesifik; T₀ = suhu acuan; σ̇ = produksi entropi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>q − w = Δh; turbin adiabatik: w_t = h₁ − h₂; σ̇ = ṁ(s₂ − s₁) − Σ(Q̇_k/T_k) ≥ 0; w_rev = (h₁ − h₀) − T₀(s₁ − s₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uap geotermal masuk turbin pada h₁ = 2.790 kJ/kg dan s₁ = 6,42 kJ/kg·K, keluar ke kondensor pada h₂ = 2.250 kJ/kg dan s₂ = 6,75 kJ/kg·K dengan laju massa ṁ = 40 kg/s pada T₀ = 298,15 K (h₀ = 104,9 kJ/kg, s₀ = 0,367 kJ/kg·K). Kerja turbin w_t = 2.790 − 2.250 = 540 kJ/kg; daya turbin Ẇ_t = 40 × 540 = 21.600 kW = 21,6 MW. Laju pembangkitan entropi σ̇ = 40 × (6,75 − 6,42) = 13,2 kW/K. Latihan: hitung kerja reversibel maksimum w_rev dari keadaan masuk yang sama dan bandingkan dengan w_t.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran tunak air/uap bersih; NCG di Bab 3, komponen di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar diagram T-s/h-s dan efisiensi Subbab 1.B dan 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Efisiensi geotermal bukan efisiensi Carnot bersuhu tunggal.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 4; Çengel & Boles, Thermodynamics (2019), Bab 5, 7.</p>

  </details>

  <details>
  <summary><h3>B. Diagram T-s dan h-s Air-Uap serta Kualitas Uap</h3></summary>

  <p><strong>Catatan:</strong> Membaca diagram T-s dan h-s untuk proses air-uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan fase, kualitas uap, dan keadaan ekspansi.</p>
  <h4>Poin bahasan</h4>
  <p>Kubah: x=0 cair jenuh, x=1 uap jenuh; titik kritis 373,95 °C, 22,06 MPa; throttling isentalpik; turbin isentropik pada diagram Mollier.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x = fraksi massa uap; h_f, s_f = cair jenuh; h_g, s_g = uap jenuh; h_fg=h_g−h_f; s_fg=s_g−s_f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>x=(h−h_f)/h_fg; s=s_f+xs_fg; ekspansi ideal: s₂s=s₁, x₂s=(s₁−s_f2)/s_fg2, h₂s=h_f2+x₂s h_fg2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fluida dua fasa berada pada tekanan 0,5 MPa (T_sat = 151,86 °C; h_f = 640,2 kJ/kg; h_fg = 2.108,5 kJ/kg; s_f = 1,8607 kJ/kg·K; s_fg = 4,9606 kJ/kg·K) dengan entalpi terukur h = 1.272,75 kJ/kg. Kualitas uap x = (1.272,75 − 640,2) / 2.108,5 = 632,55 / 2.108,5 = 0,300 (30% uap). Entropi campuran s = 1,8607 + 0,300 × 4,9606 = 3,3489 kJ/kg·K. Latihan: jika campuran tersebut mengalami ekspansi isentropik ke tekanan 0,1 MPa (s_f = 1,3026; s_fg = 6,0568), tentukan kualitas x₂s.</p>
  <h4>Batas Cakupan</h4>
  <p>Air murni IAPWS-95; brine hipersalin di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.A dan mendukung hitungan separator Bab 2 dan 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan gunakan gas ideal untuk uap jenuh dekat kubah basah.</p>

  <p><strong>Sumber:</strong> Moran et al., Fundamentals of Engineering Thermodynamics (2018), Bab 3; IAPWS-IF97.</p>

  </details>

  <details>
  <summary><h3>C. Konsep Eksergi dan Kerja Tersedia Maksimum Fluida Geotermal</h3></summary>

  <p><strong>Catatan:</strong> Mengukur potensi kerja fluida geotermal dengan eksergi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung eksergi spesifik dan lajunya di kepala sumur.</p>
  <h4>Poin bahasan</h4>
  <p>Eksergi fisik terhadap keadaan mati; energi termal berbeda dari kerja tersedia; eksergi air/uap bergantung suhu; brine injeksi membawa eksergi terbuang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>e = eksergi spesifik; Ė=ṁe; T₀, P₀ = keadaan mati; h₀, s₀ = properti air pada keadaan mati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil T₀=298,15 K, P₀=101,325 kPa, h₀=104,9 kJ/kg, s₀=0,367 kJ/kg·K; e=(h−h₀)−T₀(s−s₀); Ė=ṁe.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cairan jenuh dari sumur geotermal bersuhu 240 °C (h = 1.037,3 kJ/kg; s = 2,7015 kJ/kg·K) mengalir dengan laju ṁ = 60 kg/s. Dengan T₀ = 298,15 K, h₀ = 104,9 kJ/kg, dan s₀ = 0,367 kJ/kg·K: e = (1.037,3 − 104,9) − 298,15 × (2,7015 − 0,367) = 932,4 − 696,03 = 236,37 kJ/kg. Laju eksergi masuk Ė_masuk = 60 × 236,37 = 14.182,2 kW (14,18 MW_ex). Latihan: hitung penurunan eksergi spesifik bila suhu fluida hanya 150 °C (h_f = 632,2 kJ/kg; s_f = 1,8418 kJ/kg·K).</p>
  <h4>Batas Cakupan</h4>
  <p>Eksergi fisik saja; kimiawi tidak dihitung, analisis komponen di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Hukum II Subbab 1.A dengan efisiensi Subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>T₀ harus konsisten agar efisiensi eksergi tidak melebihi 100%.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 4; Dincer & Rosen, Exergy (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Efisiensi Termal vs Efisiensi Pemanfaatan Eksergi (η_u)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan efisiensi termal dan pemanfaatan eksergi PLTP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan efisiensi sistem geotermal.</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi bruto dan bersih; PLTP 10–20%, PLTU batu bara 35–42%; η_u mengukur pemanfaatan eksergi; hitung beban pompa dan kipas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_th, η_u = efisiensi termal, pemanfaatan; Ẇ_net = daya bersih; Q̇_masuk = kalor masuk; Ė_geo = eksergi geofluida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ẇ_net=Ẇ_turbin−ΣẆ_pompa−Ẇ_kipas; η_th=Ẇ_net/[ṁ_geo(h_masuk−h_injeksi)]; η_u=Ẇ_net/Ė_geo=Ẇ_net/(ṁ_geo e_masuk).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PLTP menerima laju eksergi kepala sumur Ė_geo = 14.182,2 kW (dari contoh Subbab 1.C) dan melepas panas dari ṁ = 60 kg/s brine dengan penurunan entalpi (h_masuk − h_injeksi) = 1.037,3 − 503,7 = 533,6 kJ/kg, sehingga Q̇_masuk = 60 × 533,6 = 32.016 kW. Jika daya bersih terukur Ẇ_net = 5.400 kW, maka η_th = 5.400 / 32.016 = 16,87%, sedangkan η_u = 5.400 / 14.182,2 = 38,08%. Latihan: hitung ulang η_u jika beban parasitik menara pendingin naik sebesar 450 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas wellhead-to-busbar; rugi sumur dan transmisi dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan dry steam Bab 3, flash Bab 4–5, dan biner Bab 7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan bandingkan sumber 130 °C dan 280 °C hanya lewat η_th.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 4; Kanoglu et al., Fundamentals and Applications of Renewable Energy (2020), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Peta Pemilihan Teknologi Konversi Berdasarkan Suhu dan Entalpi</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan teknologi konversi menurut kondisi fluida.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih teknologi berdasarkan suhu, entalpi, dan fase sumber.</p>
  <h4>Poin bahasan</h4>
  <p>Langsung &lt;150 °C; ORC/Kalina 90–180 °C; single-flash 180–260 °C; multi-flash &gt;230 °C; dry steam sekitar 240 °C; NCG dan silika memengaruhi pilihan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_res = suhu reservoir; h_res = entalpi reservoir; fase dominan = uap atau cair; NCG = gas tak terkondensasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur T_res, h_res, dan fase; x≈1: dry steam; cair &lt;180 °C: biner; cair ≥180 °C: kaji flash, silika, dan NCG (&gt;3–5% berat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lapangan geotermal memiliki data: Lapangan X bersuhu 155 °C (dominasi cair, h = 654 kJ/kg, NCG rendah), sedangkan Lapangan Y bersuhu 265 °C (dominasi cair, h = 1.160 kJ/kg, silika moderat). Lapangan X masuk zona siklus biner ORC karena suhu &lt; 180 °C menghasilkan fraksi flash terlalu kecil (&lt;10%), sedangkan Lapangan Y layak untuk sistem double-flash guna mengekstrak daya ekstra ~20% dari brine sisa. Latihan: tentukan pilihan awal untuk Lapangan Z yang memproduksi uap jenuh kering pada 235 °C dengan NCG 1,2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyaringan termodinamika saja; finansial/regulasi di luar buku ini (lihat Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Peta prinsip Bab 1 menuju aliran dua fase Bab 2 dan sistem Bab 3–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Single-flash pada 140 °C menghasilkan sedikit uap dan umumnya tidak ekonomis.</p>

  <p><strong>Sumber:</strong> Gupta & Roy, Geothermal Energy (2007), Bab 6; DiPippo, Geothermal Power Plants (2016), Bab 1, 5–8.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan Metrik Kinerja Siklus: Konsumsi Uap Spesifik dan Efisiensi Pemanfaatan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum SSC, WSC, efisiensi termal, dan eksergi PLTP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kinerja dry steam, flash, dan biner.</p>
  <h4>Poin bahasan</h4>
  <p>SSC = uap per kWh; WSC = fluida per kWh; SSC dry steam 6,8–7,5, single-flash 7,5–9,0, double-flash 6,0–7,2 kg/kWh; konsumsi terkait efisiensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SSC=3.600ṁ_uap/Ẇ_net; WSC=3.600ṁ_total/Ẇ_net (kg/kWh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>SSC=3.600/w_net,uap; single-flash: WSC=SSC/x_sep.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah unit single-flash menghasilkan Ẇ_net = 50.000 kW dari ṁ_total = 450 kg/s fluida dua fasa dengan kualitas separator x_sep = 0,25 (ṁ_uap = 112,5 kg/s). Maka SSC = 3.600 × 112,5 / 50.000 = 8,10 kg uap/kWh, sedangkan WSC = 3.600 × 450 / 50.000 = 32,40 kg fluida/kWh. Latihan: jika sistem ditingkatkan ke double-flash sehingga daya naik menjadi 60.000 kW pada ṁ_total tetap 450 kg/s, hitung WSC baru dan persen penghematan fluida sumur per kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Metrik siklus permukaan; biaya sumur di Buku 09, tarif PLN di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 1.D untuk teknologi Bab 2–8 dan 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan samakan SSC turbin dengan WSC sumur tanpa memperhitungkan x_sep.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 4–6; Zarrouk & Moon, Efficiency of Geothermal Power Plants (2014).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Dinamika Aliran Dua Fasa dari Kepala Sumur ke Pemisah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada sistem pengumpulan fluida permukaan (gathering system) dari kepala sumur hingga unit pemisah uap-brine, tidak mencakup aliran di dalam sumur bor maupun teknik pemboran.</p>

  <details>
  <summary><h3>A. Karakteristik Aliran Dua Fasa dalam Pipa Alir Permukaan</h3></summary>

  <p><strong>Catatan:</strong> Membahas rezim aliran dua fasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kenali rezim dan hitung kecepatan superfisial.</p>
  <h4>Poin bahasan</h4>
  <p>Rezim: stratified, wavy, slug, plug, annular; slug memicu getaran dan beban separator; kecepatan uap desain 20–40 m/s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>j_f, j_g = kecepatan superfisial cairan dan uap; A = luas pipa; ρ_f, ρ_g = densitas; x = fraksi massa uap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>A = πD²/4; j_g = ṁx/(ρ_gA); j_f = ṁ(1−x)/(ρ_fA); cek peta Mandhane atau Baker.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa pengumpul berdiameter dalam D = 0,40 m (A = 0,1257 m²) mengalirkan campuran dua fasa dengan ṁ = 75 kg/s, kualitas x = 0,25, ρ_g = 3,65 kg/m³, dan ρ_f = 898 kg/m³. Kecepatan superfisial uap j_g = (75 × 0,25) / (3,65 × 0,1257) = 18,75 / 0,4588 = 40,87 m/s. Kecepatan superfisial cairan j_f = (75 × 0,75) / (898 × 0,1257) = 56,25 / 112,88 = 0,498 m/s. Latihan: hitung diameter pipa baru jika j_g ingin diturunkan menjadi sekitar 28 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran tunak 1D; palu air tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat rugi tekanan pada 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kecepatan rata-rata saja tak cukup untuk mencegah slug.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Grant & Bixley, Geothermal Reservoir Engineering (2011), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Tekanan Pipa dan Koreksi Kualitas Uap</h3></summary>

  <p><strong>Catatan:</strong> Membahas rugi tekanan pipa dua fasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Perkirakan rugi tekanan dan perubahan kualitas uap.</p>
  <h4>Poin bahasan</h4>
  <p>Rugi terdiri dari gesekan, elevasi, percepatan; gunakan model homogen atau Lockhart-Martinelli/Friedel; kehilangan kalor dapat mengondensasikan uap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_total = rugi tekanan; φ_f² = pengali dua fasa; f_f = faktor Darcy cairan; L = panjang; g = 9,81 m/s².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(dP/dL)_f = f_f[ṁ(1−x)]²/(2Dρ_fA²); tentukan X_tt dan φ_f²; (dP/dL)_tp = φ_f²(dP/dL)_f; tambahkan ρ_tp gΔz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu pipa horizontal sepanjang L = 600 m memiliki gradien gesekan fasa cair murni (dP/dL)_f = 0,045 kPa/m. Jika dari korelasi Lockhart-Martinelli diperoleh pengali dua fasa rata-rata φ_f² = 12,0, maka penurunan tekanan gesekan dua fasa adalah ΔP_f = 12,0 × 0,045 × 600 = 324 kPa (3,24 bar). Jika tekanan kepala sumur adalah 1,10 MPa, tekanan masuk separator turun menjadi 0,776 MPa. Latihan: hitung perubahan ΔP_f jika diameter pipa diperbesar sehingga (dP/dL)_f turun menjadi 0,018 kPa/m.</p>
  <h4>Batas Cakupan</h4>
  <p>CFD elbow dan tegangan termal tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan tekanan masuk untuk 2.C dan 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan elevasi pada medan bergunung meremehkan rugi tekanan.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Wallis, One-Dimensional Two-Phase Flow (1969), Bab 2–3.</p>

  </details>

  <details>
  <summary><h3>C. Kurva Kemampuan Sumur dan Pemilihan Tekanan Kepala Sumur</h3></summary>

  <p><strong>Catatan:</strong> Membahas kurva deliverabilitas dan tekanan kepala sumur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan WHP yang memaksimalkan laju uap.</p>
  <h4>Poin bahasan</h4>
  <p>Laju massa umumnya turun saat WHP mendekati MDP; WHP memengaruhi kualitas uap; sumur dapat berbagi header.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WHP = tekanan kepala sumur; MDP = tekanan buang maksimum; ṁ_uap = xṁ_total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurva ṁ_total(WHP); tentukan x; hitung ṁ_uap = xṁ_total; pilih WHP untuk maksimum uap atau daya bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumur memiliki data uji produksi: pada WHP = 6 bar abs, ṁ_total = 82 kg/s dengan kualitas pemisah x = 0,24; pada WHP = 9 bar abs, ṁ_total = 68 kg/s dengan x = 0,21; pada WHP = 12 bar abs, ṁ_total = 45 kg/s dengan x = 0,18. Laju uap masing-masing: pada 6 bar = 82 × 0,24 = 19,68 kg/s; pada 9 bar = 68 × 0,21 = 14,28 kg/s; pada 12 bar = 45 × 0,18 = 8,10 kg/s. Operasi pada 6 bar menghasilkan uap tertinggi asalkan tekanan tersebut cukup untuk mengalirkan fluida ke separator dan melewati ambang silika. Latihan: bandingkan daya potensial jika entalpi spesifik uap pada 6 bar dan 9 bar masing-masing 2.756 kJ/kg dan 2.774 kJ/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi wellbore tidak dibahas; deliverabilitas menjadi masukan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait pencekikan 2.D dan separator 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Header tanpa pencekik dapat memicu aliran balik.</p>

  <p><strong>Sumber:</strong> Grant & Bixley, Geothermal Reservoir Engineering (2011), Bab 7; DiPippo, Geothermal Power Plants (2016), Bab 5 dan 7.</p>

  </details>

  <details>
  <summary><h3>D. Proses Pencekikan (Throttling) Isentalpik pada Katup Kontrol</h3></summary>

  <p><strong>Catatan:</strong> Membahas pencekikan isentalpik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung keadaan hilir dan fraksi uap hasil flashing.</p>
  <h4>Poin bahasan</h4>
  <p>Katup bekerja pada h konstan; cairan dapat flashing; throttling uap jenuh dapat menghasilkan superheat ringan; proses menghancurkan eksergi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h₁ = h₂; P₁, P₂ = tekanan masuk dan keluar; Δe = T₀(s₂−s₁).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada P₂, ambil h_f, h_g, s_f, s_fg; jika h_f&lt;h₂&lt;h_g, x₂=(h₂−h_f)/h_fg; s₂=s_f+x₂s_fg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cairan jenuh bertekanan P₁ = 2,5 MPa (T_sat = 223,99 °C; h₁ = h_f1 = 962,1 kJ/kg; s₁ = 2,5547 kJ/kg·K) dicekik hingga P₂ = 0,6 MPa (T_sat = 158,85 °C; h_f2 = 670,6 kJ/kg; h_fg2 = 2.086,3 kJ/kg; s_f2 = 1,9312 kJ/kg·K; s_fg2 = 4,8288 kJ/kg·K). Karena h₂ = 962,1 kJ/kg, fraksi uap terbentuk x₂ = (962,1 − 670,6) / 2.086,3 = 291,5 / 2.086,3 = 0,1397 (13,97%). Entropi s₂ = 1,9312 + 0,1397 × 4,8288 = 2,6058 kJ/kg·K. Pada T₀ = 298,15 K, eksergi hilang Δe = 298,15 × (2,6058 − 2,5547) = 15,24 kJ/kg. Latihan: hitung x₂ jika tekanan hilir diturunkan lagi ke 0,3 MPa (h_f = 561,5; h_fg = 2.163,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Abaikan kalor katup dan efek Joule-Thomson pada uap superheated.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar separator 2.E dan siklus flash Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Throttling bukan proses isentropik atau bersuhu konstan.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Çengel & Boles, Thermodynamics (2019), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Prinsip Kerja Cyclone Separator dan Scrubber Uap</h3></summary>

  <p><strong>Catatan:</strong> Membahas separator siklon dan scrubber uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan pemisahan dan hitung laju keluaran.</p>
  <h4>Poin bahasan</h4>
  <p>Masukan tangensial membentuk pusaran; uap keluar atas dan brine bawah; efisiensi tetesan &gt;99,9%; scrubber mencegah carry-over dan erosi turbin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_sep = efisiensi; ṁ_uap=xṁ_total; ṁ_brine=(1−x)ṁ_total; TDS_uap = padatan terlarut dalam uap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_total=ṁ_uap+ṁ_brine; pada P_sep, ṁ_uap=x_sepṁ_total; ṁ_brine=(1−x_sep)ṁ_total; kecepatan siklon 25–45 m/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Separator menerima ṁ_total = 120 kg/s campuran dua fasa dengan kualitas x_sep = 0,22 pada P_sep = 0,6 MPa. Laju alir uap bersih ke scrubber dan turbin adalah ṁ_uap = 0,22 × 120 = 26,4 kg/s, sedangkan laju alir brine yang menuju tangki injeksi atau flash tahap kedua adalah ṁ_brine = (1 − 0,22) × 120 = 93,6 kg/s. Jika carry-over kelembapan dibatasi 0,05% dari ṁ_uap, massa air terbawa ke turbin maksimal 0,0132 kg/s. Latihan: hitung ulang ṁ_uap jika x_sep meningkat menjadi 0,28 akibat penurunan tekanan pemisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain bejana ASME dan penyangga tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; memasok turbin Bab 3–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Kecepatan berlebih dapat membawa brine ke turbin.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Kruger & Otte, Geothermal Energy (1973), Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sistem Dry Steam pada Reservoir Dominasi Uap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada siklus konversi langsung uap kering (dry steam), mekanika ekspansi turbin uap basah, dan penanganan gas NCG di dalam kondensor, tanpa membahas konstruksi mekanikal rotor turbin secara rinci (Buku 10).</p>

  <details>
  <summary><h3>A. Karakteristik Fluida Reservoir Dominasi Uap</h3></summary>

  <p><strong>Catatan:</strong> Reservoir uap dominan langka dan efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bedakan uap jenuh kering dan superheated serta kaitkan dengan siklus pembangkit.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: Larderello, The Geysers, Kamojang, Darajat; Kondisi khas 235–245 °C, 2.780–2.810 kJ/kg; Penurunan tekanan dapat menghasilkan uap superheated; Hampir tanpa brine, sistem pengumpulan lebih sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_sh = T_uap − T_sat(P); h₁ = entalpi kepala sumur; P_res = tekanan reservoir; air kepala sumur ≈ 0%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan T_wh dengan T_sat(P_wh); jika lebih tinggi, ΔT_sh = T_wh − T_sat(P_wh), lalu cari h₁ pada tabel superheated.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumur uap kering beroperasi pada P_wh = 1,2 MPa (T_sat = 187,99 °C; h_g = 2.784,8 kJ/kg) dengan suhu uap terukur T_wh = 200 °C. Derajat superheat adalah ΔT_sh = 200 − 187,99 = 12,01 °C. Dari interpolasi tabel uap superheated pada 1,2 MPa dan 200 °C, diperoleh h₁ ≈ 2.816 kJ/kg dan s₁ ≈ 6,59 kJ/kg·K. Latihan: cek apakah proses throttling ringan ke 0,8 MPa (T_sat = 170,43 °C) meningkatkan derajat superheat pada entalpi konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Genesis steam cap dirujuk ke Buku 07 dan 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar siklus dry steam pada Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Uap kering tetap dapat mengandung partikel atau kondensat pipa; demister tetap diperlukan.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 7; Grant & Bixley, Geothermal Reservoir Engineering (2011), Bab 9.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi dan Termodinamika Siklus Dry Steam Kondensasi</h3></summary>

  <p><strong>Catatan:</strong> Siklus dry steam memakai turbin kondensasi bertekanan rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung daya turbin, efisiensi termal, dan konsumsi uap spesifik.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen utama: sumur, penghilang partikel/air, turbin, kondensor, pompa, menara pendingin, sumur injeksi; P_cond umumnya 0,08–0,12 bar abs; Vakum meningkatkan entalpi jatuh; Dibandingkan dengan turbin back-pressure.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SSC = ṁ_uap/Ẇ_t; Ẇ_t = ṁ_uap(h₁ − h₂); P_cond dalam kPa abs; η_t = efisiensi isentropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada P_cond, cari h₂s dengan s₂s = s₁; h₂ = h₁ − η_t(h₁ − h₂s); Ẇ_t = ṁ_uap(h₁ − h₂); SSC = 3.600ṁ_uap/Ẇ_t kg/kWh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLTP dry steam menerima ṁ_uap = 105 kg/s uap pada P₁ = 0,8 MPa (h₁ = 2.769,1 kJ/kg; s₁ = 6,6628 kJ/kg·K) dan berekspansi ke kondensor pada P_cond = 10 kPa (h_f2 = 191,8 kJ/kg; h_fg2 = 2.392,8 kJ/kg; s_f2 = 0,6493 kJ/kg·K; s_fg2 = 7,5009 kJ/kg·K). Kualitas isentropik x₂s = (6,6628 − 0,6493) / 7,5009 = 0,8017, sehingga h₂s = 191,8 + 0,8017 × 2.392,8 = 2.110,1 kJ/kg. Dengan efisiensi turbin η_t = 0,80: h₂ = 2.769,1 − 0,80 × (2.769,1 − 2.110,1) = 2.241,9 kJ/kg. Daya turbin Ẇ_t = 105 × (2.769,1 − 2.241,9) = 55.356 kW (55,36 MW). SSC = (3.600 × 105) / 55.356 = 6,83 kg/kWh. Latihan: hitung Ẇ_t jika tekanan kondensor naik menjadi 15 kPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi generator dan rugi transformator dirujuk ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan koreksi ekspansi basah Baumann pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tekanan keluar turbin kondensasi bukan tekanan atmosfer, melainkan tekanan vakum kondensor.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 7; Moran et al., Fundamentals of Engineering Thermodynamics (2018), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Baumann dan Penurunan Efisiensi akibat Uap Basah</h3></summary>

  <p><strong>Catatan:</strong> Tetesan air saat ekspansi menurunkan efisiensi dan dapat mengikis sudu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Koreksi efisiensi turbin dua fasa dengan aturan Baumann.</p>
  <h4>Poin bahasan</h4>
  <p>Di bawah garis saturasi, tetesan menambah rugi aerodinamis; Baumann memakai kualitas rata-rata; Kualitas keluar umumnya dijaga x₂ ≥ 0,85–0,88 untuk membatasi erosi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_td = efisiensi kering (~0,85); η_tw = efisiensi terkoreksi; x₁, x₂ = kualitas masuk dan keluar; α = faktor Baumann, umumnya 1,0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk α = 1: η_tw = η_td(x₁ + x₂)/2; gunakan h₂ = h₁ − η_tw(h₁ − h₂s) dan x₂ = (h₂ − h_f2)/h_fg2; iterasi hingga konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan kasus Subbab 3.B dengan h₁ = 2.769,1 kJ/kg (x₁ = 1,0), h₂s = 2.110,1 kJ/kg, h_f2 = 191,8 kJ/kg, h_fg2 = 2.392,8 kJ/kg, dan η_td = 0,85. Misalkan tebakan awal η_tw = 0,78, maka h₂ = 2.769,1 − 0,78 × 659,0 = 2.255,1 kJ/kg, menghasilkan x₂ = (2.255,1 − 191,8) / 2.392,8 = 0,8623. Koreksi Baumann memberi η_tw_baru = 0,85 × (1,0 + 0,8623) / 2 = 0,7915. Setelah iterasi kedua: h₂ = 2.769,1 − 0,7915 × 659,0 = 2.247,5 kJ/kg; x₂ = 0,8591; η_tw = 0,7901 (konvergen). Kualitas keluar x₂ = 0,859 memenuhi batas aman &gt; 0,85. Latihan: uji ulang perhitungan jika η_td = 0,82.</p>
  <h4>Batas Cakupan</h4>
  <p>Drainase antar-tingkat dan pelapisan sudu dirujuk ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoreksi kerja turbin 3.B dan berlaku pula untuk turbin single-flash Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Efisiensi kering tetap saat ekspansi basah dapat melebihkan daya 5–8%.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5 dan 7; Jonsson, Geothermal Power Conversion Systems (2004).</p>

  </details>

  <details>
  <summary><h3>D. Dampak Gas Tak Terkondensasi (NCG) dan Sistem Ekstraksi Gas</h3></summary>

  <p><strong>Catatan:</strong> NCG menaikkan tekanan kondensor dan kebutuhan energi ekstraksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung NCG dan tekanan kondensor serta pilih sistem ekstraksi.</p>
  <h4>Poin bahasan</h4>
  <p>NCG didominasi CO₂ (85–95%), disertai H₂S, N₂, CH₄, H₂; Hukum Dalton menentukan tekanan total; Lapisan gas menghambat perpindahan kalor; Bandingkan SJE, LRVP, dan sistem hibrida menurut kadar NCG.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_NCG = fraksi massa NCG; ṁ_NCG = f_NCGṁ_uap; P_total = P_uap(T_cond) + P_NCG.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_NCG = f_NCGṁ_uap; SJE dua tingkat memakai uap penggerak sekitar 2–4% per 1% NCG; Ẇ_LRVP = (ṁ_NCG R_NCG T_c/η_komp) ln(P_atm/P_cond).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin menerima ṁ_uap = 90 kg/s dengan kandungan NCG sebesar f_NCG = 2,0% massa (90% CO₂, berat molekul rata-rata M ≈ 42 kg/kmol, sehingga R_NCG = 8,314 / 42 = 0,198 kJ/kg·K). Laju massa gas ṁ_NCG = 0,02 × 90 = 1,80 kg/s. Jika gas didinginkan ke 35 °C (308,15 K) dan diekstrak dari kondensor P_cond = 12 kPa ke tekanan atmosfer 101,3 kPa dengan efisiensi LRVP η_komp = 0,65: Ẇ_LRVP = (1,80 × 0,198 × 308,15 / 0,65) × ln(101,3 / 12) = 168,97 × 2,133 = 360,4 kW. Latihan: bandingkan daya parasitik tersebut dengan pemakaian steam jet ejector yang menyedot 4% uap turbin (3,6 kg/s) jika entalpi jatuh turbin adalah 520 kJ/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian kimiawi emisi H₂S dirujuk ke Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Tekanan balik aktual membatasi optimasi tekanan masuk pada Subbab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>SJE pada NCG &gt;4% dapat menghabiskan &gt;15% uap produksi.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 7; Sanyal, Geothermal Power Plant Design Considerations (2004).</p>

  </details>

  <details>
  <summary><h3>E. Optimasi Tekanan Masuk Turbin pada Lapangan Dry Steam</h3></summary>

  <p><strong>Catatan:</strong> Tekanan masuk optimum menyeimbangkan laju alir dan entalpi jatuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan P_in yang memaksimalkan daya bruto dan bersih sumur.</p>
  <h4>Poin bahasan</h4>
  <p>P_in lebih tinggi dapat menurunkan laju massa; Gunakan kurva deliverabilitas eliptis atau polinomial; Maksimalkan Ẇ = ṁΔh; Drawdown dapat menggeser tekanan optimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_in = tekanan masuk turbin; ṁ_max = laju maksimum; P_shut = tekanan penutupan; Δh_t = h₁ − h₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ(P) = ṁ_max√[1 − (P/P_shut)²]; pada tiap P_in, hitung Δh_t dengan P_cond tetap, lalu pilih P_in yang memaksimalkan Ẇ = ṁ(P_in)Δh_t(P_in).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumur uap kering memiliki ṁ_max = 35 kg/s dan P_shut = 2,5 MPa dengan entalpi masuk konstan h₁ ≈ 2.790 kJ/kg ke kondensor 10 kPa. Pada P_in = 0,6 MPa: ṁ = 35 × √(1 − 0,24²) = 33,98 kg/s, Δh_t ≈ 495 kJ/kg, sehingga Ẇ = 16,82 MW. Pada P_in = 1,0 MPa: ṁ = 35 × √(1 − 0,40²) = 32,08 kg/s, Δh_t ≈ 545 kJ/kg, sehingga Ẇ = 17,48 MW. Pada P_in = 1,4 MPa: ṁ = 35 × √(1 − 0,56²) = 29,00 kg/s, Δh_t ≈ 578 kJ/kg, sehingga Ẇ = 16,76 MW. Titik optimum berada di sekitar P_in = 1,0 MPa. Latihan: ulangi evaluasi untuk P_in = 1,1 MPa (Δh_t ≈ 554 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi satu waktu; make-up wells termasuk manajemen reservoir.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan mengantar optimasi tekanan pemisah Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>P_in awal terlalu tinggi dapat memperparah penurunan produksi saat tekanan reservoir turun 20–30% dalam 10 tahun.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 7; Grant & Bixley, Geothermal Reservoir Engineering (2011), Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sistem Single-Flash Steam dan Optimasi Tekanan Pemisah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada termodinamika siklus single-flash pada reservoir dominasi cair, perhitungan daya bersih, dan perumusan suhu pemisah optimum, tanpa membahas tahap flash kedua (Bab 5).</p>

  <details>
  <summary><h3>A. Konfigurasi Dasar Sistem Single-Flash untuk Reservoir Dominasi Air</h3></summary>

  <p><strong>Catatan:</strong> Memetakan proses dan keadaan 1–8.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali aliran dan komponen sistem single-flash.</p>
  <h4>Poin bahasan</h4>
  <p>1: cairan reservoir; 2–3: aliran ke separator; 4: uap jenuh; 5: brine; 6: keluaran turbin; 7: kondensat; 8: air pendingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x₄ = 1: uap jenuh; x₅ = 0: brine jenuh; h₆: entalpi keluaran turbin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>h₁ = h_f(T_res); throttling: h₂ = h₃ = h₁; separator pada P_sep menghasilkan h₄ = h_g dan h₅ = h_f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reservoir dominasi air berada pada suhu T₁ = 250 °C (cairan jenuh, h₁ = 1.085,7 kJ/kg). Setelah naik melalui sumur dan pipa pengumpul ke separator pada P_sep = 0,6 MPa (T_sep = 158,85 °C), entalpi total tetap h₃ ≈ 1.085,7 kJ/kg dengan h₅ = h_f = 670,6 kJ/kg dan h₄ = h_g = 2.756,8 kJ/kg. Maka fraksi uap di separator adalah x₃ = (1.085,7 − 670,6) / (2.756,8 − 670,6) = 415,1 / 2.086,2 = 0,1990 (19,9%). Sisanya 80,1% menjadi brine yang langsung diinjeksikan kembali. Latihan: hitung fraksi brine yang harus diinjeksikan jika laju alir total sumur adalah 150 kg/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan panas brine dibahas di Bab 5 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan throttling dan separator Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya sekitar 15–25% massa sumur menjadi uap penggerak turbin.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Gupta & Roy, Geothermal Energy (2007), Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Termodinamika Proses Flashing dan Neraca Massa-Energi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kerja spesifik geofluida single-flash.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya bruto, parasitik, dan konsumsi geofluida.</p>
  <h4>Poin bahasan</h4>
  <p>w_uap = h₄ − h₆; w_geo = x₃w_uap; hitung rugi tekanan dan beban pompa; Ẇ_net ialah daya bruto dikurangi parasitik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ẇ_t = ṁ_total·w_geo; SGC = 3.600/w_geo (kg/kWh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>x₃ = (h₁ − h₅)/(h₄ − h₅); tentukan h₆ dengan aturan Baumann; w_geo = x₃(h₄ − h₆); Ẇ_net ≈ Ẇ_t(1 − 0,06–0,10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Subbab 4.A (T₁ = 250 °C, x₃ = 0,1990 pada P_sep = 0,6 MPa, h₄ = 2.756,8 kJ/kg, s₄ = 6,7600 kJ/kg·K). Uap diekspansi ke kondensor 10 kPa (h_f = 191,8; h_fg = 2.392,8; s_f = 0,6493; s_fg = 7,5009). Kualitas isentropik x₆s = (6,7600 − 0,6493) / 7,5009 = 0,8147; h₆s = 191,8 + 0,8147 × 2.392,8 = 2.141,2 kJ/kg. Dengan koreksi Baumann (η_td = 0,85), diperoleh η_tw ≈ 0,795 dan h₆ = 2.756,8 − 0,795 × (2.756,8 − 2.141,2) = 2.267,4 kJ/kg. Kerja per kg uap = 489,4 kJ/kg; kerja per kg geofluida w_geo = 0,1990 × 489,4 = 97,39 kJ/kg. Untuk ṁ_total = 200 kg/s, Ẇ_t = 19,48 MW dan SGC = 3.600 / 97,39 = 36,96 kg/kWh. Latihan: hitung Ẇ_net bila beban parasitik 8%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tekanan separator–turbin konstan; rugi pipa dapat dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Model ini dipakai untuk optimasi pada Subbab 4.C–4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>SGC memakai massa total geofluida, sedangkan SSC memakai massa uap.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Çengel & Boles, Thermodynamics (2019), Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi Numerik Tekanan dan Suhu Pemisah Tunggal</h3></summary>

  <p><strong>Catatan:</strong> Mencari tekanan separator yang memaksimalkan w_geo.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan P_sep untuk daya per kilogram geofluida.</p>
  <h4>Poin bahasan</h4>
  <p>P_sep rendah menaikkan x₃ tetapi menurunkan kerja turbin; P_sep tinggi memberi efek sebaliknya; kurva w_geo berpuncak; kondisi reservoir dan kondensor menggeser optimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_sep,opt: tekanan optimum; T_sep,opt: suhu saturasi terkait; w_geo,max: kerja spesifik maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan T_res dan P_cond; variasikan T_sep tiap 10 °C; hitung x₃, η_tw, dan w_geo = x₃(h₄ − h₆); pilih nilai maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan entalpi total sumur h₁ = 1.085,7 kJ/kg (reservoir air jenuh T_res = 250 °C), tekanan kondensor 10 kPa (h_f = 191,8 kJ/kg), dan koreksi Baumann: pada T_sep = 120 °C (0,1985 MPa), x₃ = 0,264 dan Δh_t ≈ 360,2 kJ/kg memberi w_geo ≈ 95,1 kJ/kg; pada T_sep = 150 °C (0,476 MPa), x₃ = 0,214 dan Δh_t ≈ 461,3 kJ/kg memberi w_geo ≈ 98,7 kJ/kg; pada T_sep = 180 °C (1,002 MPa), x₃ = 0,160 dan Δh_t ≈ 542,2 kJ/kg memberi w_geo ≈ 86,8 kJ/kg. Kurva w_geo (95,1 menjadi 98,7 lalu 86,8 kJ/kg) menunjukkan puncak daya berada di sekitar T_sep ≈ 140–148 °C. Latihan: gunakan aturan pembagian rata-rata geometrik antara T_res = 250 °C dan T_cond = 45,8 °C untuk menaksir T_sep,opt awal dan bandingkan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi laju alir sumur konstan; deliverabilitas sumur dapat menggeser optimum.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil numerik dibandingkan dengan pendekatan analitik di 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa risiko pengendapan silika amorf pada saluran brine.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Kanoglu, Geothermics 31 (2002).</p>

  </details>

  <details>
  <summary><h3>D. Formulasi Pendekatan Suhu Pemisah Optimum (T_sep ≈ T_rata-rata)</h3></summary>

  <p><strong>Catatan:</strong> Mengulas estimasi suhu separator optimum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan T_sep,opt ≈ (T_res + T_cond)/2 dan menilai akurasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi: siklus segitiga, cairan berpanas jenis konstan, ekspansi ideal; bandingkan rata-rata aritmetika dan geometrik; entalpi penguapan serta efisiensi turbin menyebabkan penyimpangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_res: suhu reservoir; T_cond: suhu kondensasi; T_sep,est: estimasi suhu separator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_sep,est = (T_res + T_cond)/2 dalam °C; bandingkan dengan T_sep,geom = √(T_res,K·T_cond,K); tentukan P_sep dari suhu saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reservoir T_res = 250 °C (523,15 K) dan kondensor T_cond = 45,8 °C (318,95 K): pendekatan aritmetika memberi T_sep,est = (250 + 45,8) / 2 = 147,9 °C (P_sat ≈ 4,50 bar abs). Pendekatan geometrik memberi T_sep,geom = √(523,15 × 318,95) = 408,48 K = 135,3 °C (P_sat ≈ 3,16 bar abs). Nilai optimasi termodinamika eksak biasanya berada di antara kedua angka ini (~142 °C). Latihan: hitung T_sep,est dan T_sep,geom untuk reservoir 280 °C dengan kondensor 40 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk cairan jenuh tanpa entalpi berlebih dari tudung uap.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan optimasi 4.C; aturan sepertiga dibahas di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menghitung rata-rata geometrik memakai suhu Celsius.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Valdimarsson, Geothermal Power Plant Cycles (2011).</p>

  </details>

  <details>
  <summary><h3>E. Manajemen Brine Sisa dan Sistem Injeksi Balik</h3></summary>

  <p><strong>Catatan:</strong> Membahas brine separator dan aliran injeksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju injeksi dan kebutuhan tekanan pompa.</p>
  <h4>Poin bahasan</h4>
  <p>Brine mencakup ~75–85% massa sumur; menara basah menguapkan ~70–80% uap; injeksi menjaga tekanan reservoir; desain mencegah silika menyumbat sumur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ_inj: laju injeksi; ṁ_evap: penguapan menara; f_inj = ṁ_inj/ṁ_total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_brine = (1 − x₃)ṁ_total; ṁ_blowdown = ṁ_uap − ṁ_evap (~20–30% ṁ_uap); ṁ_inj = ṁ_brine + ṁ_blowdown.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Subbab 4.B (ṁ_total = 200 kg/s, x₃ = 0,1990), diperoleh ṁ_uap = 39,8 kg/s dan ṁ_brine = 160,2 kg/s. Jika menara pendingin basah menguapkan 75% dari massa uap (ṁ_evap = 0,75 × 39,8 = 29,85 kg/s), sisa kondensat blowdown sebesar 9,95 kg/s dicampur dengan brine untuk diinjeksikan kembali: ṁ_inj = 160,2 + 9,95 = 170,15 kg/s (fraksi pengembalian 85,1%). Latihan: hitung fraksi pengembalian jika pembangkit menggunakan air-cooled condenser (ṁ_evap = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran bawah tanah dan perizinan lingkungan tidak dibahas (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengantar flash kedua pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Pencampuran kondensat 40 °C dan brine bersilika dapat memicu polimerisasi silika.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; Gupta & Roy, Geothermal Energy (2007), Bab 6–7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem Double-Flash dan Triple-Flash Steam</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada peningkatan daya melalui pemisahan uap bertingkat (double-flash dan triple-flash) serta perbandingan teknis-ekonomisnya terhadap single-flash.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Sistem Double-Flash Steam</h3></summary>

  <p><strong>Catatan:</strong> Brine sisa HP di-flash ulang pada tekanan LP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan alur double-flash dan kenaikan daya bersih 15–25%.</p>
  <h4>Poin bahasan</h4>
  <p>Brine jenuh HP dicekik ke flasher LP; uap LP menambah daya; brine lebih dingin sebelum injeksi; tekanan injeksi rendah dapat menambah beban pompa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_HP, P_LP = tekanan pemisah (MPa); x_HP, x_LP = fraksi uap tiap tahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>x_HP=(h₁−h_f,HP)/h_fg,HP; x_LP=(h_f,HP−h_f,LP)/h_fg,LP; y_LP=(1−x_HP)x_LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fluida reservoir 260 °C (h₁ = 1.134,8 kJ/kg) dipisah pada HP P_HP = 0,8 MPa (T = 170,43 °C; h_f,HP = 721,1 kJ/kg; h_fg,HP = 2.048,0 kJ/kg) dan brine-nya di-flash lagi pada LP P_LP = 0,18 MPa (T = 116,93 °C; h_f,LP = 490,7 kJ/kg; h_fg,LP = 2.210,8 kJ/kg). Fraksi uap HP: x_HP = (1.134,8 − 721,1) / 2.048,0 = 0,2020. Fraksi uap LP terhadap brine: x_LP = (721,1 − 490,7) / 2.210,8 = 0,1042. Massa uap LP per kg geofluida total: y_LP = (1 − 0,2020) × 0,1042 = 0,0832 (8,32%). Latihan: hitung laju massa uap HP dan LP jika sumur mengalirkan 150 kg/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemulihan panas organik tak dibahas; flash-binary hybrid di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan Subbab 4.E dan dasar turbin Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan x_LP dengan laju total, bukan brine sisa, melebihkan uap LP.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 6; C. R. Chamorro et al., World Geothermal Power Production Status, Energy 42 (2012).</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Turbin Dual-Admission vs Dua Turbin Terpisah</h3></summary>

  <p><strong>Catatan:</strong> Dibahas dua konfigurasi ekspansi uap HP dan LP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan turbin dual-admission dan dua turbin terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Uap HP masuk tahap awal; uap LP masuk saat tekanan mencapai P_LP; pencampuran adiabatik menggabungkan uap HP basah dan LP jenuh; dua turbin memberi fleksibilitas, tetapi menambah biaya modal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_HP,out, h_LP, h_mix = entalpi uap HP keluar, uap LP, dan campuran (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>h_HP,out=h_g,HP−η_HP(h_g,HP−h_s,LP); h_mix=(x_HP·h_HP,out+y_LP·h_LP)/(x_HP+y_LP); w_LP=(x_HP+y_LP)(h_mix−h_cond).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Subbab 5.A (x_HP = 0,2020 pada 0,8 MPa dengan h_g,HP = 2.769,1 kJ/kg; y_LP = 0,0832 pada 0,18 MPa dengan h_LP = 2.701,5 kJ/kg). Misalkan setelah berekspansi dari 0,8 MPa ke 0,18 MPa, uap HP keluar pada h_HP,out = 2.525,0 kJ/kg (kerja tahap HP: w_HP = 0,2020 × (2.769,1 − 2.525,0) = 49,31 kJ/kg). Entalpi campuran masuk seksi LP adalah h_mix = (0,2020 × 2.525,0 + 0,0832 × 2.701,5) / (0,2020 + 0,0832) = 734,81 / 0,2852 = 2.576,5 kJ/kg. Latihan: jika seksi LP mengekspansi campuran ke kondensor dengan h_cond = 2.210,0 kJ/kg, hitung kerja tahap LP dan kerja total per kg geofluida.</p>
  <h4>Batas Cakupan</h4>
  <p>Katup dan sudu pencampur tak dibahas; lihat Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Kerja total dipakai untuk optimasi tekanan di Subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kualitas uap mengubah sifat campuran masuk seksi LP.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 6; Kruger & Otte, Geothermal Energy (1973), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi Tekanan Pemisah Pertama dan Kedua</h3></summary>

  <p><strong>Catatan:</strong> Optimasi pasangan suhu pemisah HP dan LP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan suhu optimum dengan aturan sepertiga dan evaluasi parametrik.</p>
  <h4>Poin bahasan</h4>
  <p>Optimasi mencakup T_HP dan T_LP; ΔT=(T_res−T_cond)/3; estimasi T_HP≈T_cond+2ΔT dan T_LP≈T_cond+ΔT; kevakuman atau silika dapat menggeser T_LP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_HP,opt, T_LP,opt = suhu pemisah optimum; ΔT=(T_res−T_cond)/3 (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_HP,est=(2T_res+T_cond)/3; T_LP,est=(T_res+2T_cond)/3; evaluasi numerik w_total di sekitar pasangan estimasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reservoir T_res = 260 °C dan suhu kondensor T_cond = 45,8 °C: ΔT = (260 − 45,8) / 3 = 71,4 °C. Maka estimasi awal T_HP,est = 260 − 71,4 = 188,6 °C (P_sat ≈ 1,22 MPa) dan T_LP,est = 45,8 + 71,4 = 117,2 °C (P_sat ≈ 0,18 MPa). Perhatikan bahwa T_LP,est = 117,2 °C sangat dekat dengan titik 0,18 MPa (116,93 °C) yang dipakai pada Subbab 5.A. Latihan: hitung T_HP,est dan T_LP,est untuk reservoir 290 °C dan kondensor 40 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya pipa LP dekat tekanan atmosfer tak dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aturan Subbab 4.D dan mendasari Subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>P_LP&lt;101,3 kPa pada flasher terbuka berisiko menyedot udara dan menambah beban ekstraktor gas.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 6; Valdimarsson, Geothermal Power Plant Cycles (2011).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Kinerja dan Ekonomi Teknis Single-Flash vs Double-Flash</h3></summary>

  <p><strong>Catatan:</strong> Dibandingkan daya, biaya, kompleksitas, dan risiko kerak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Nilai kelayakan teknis-ekonomis double-flash dibanding single-flash.</p>
  <h4>Poin bahasan</h4>
  <p>Double-flash menaikkan daya spesifik 15–25%; perlu flasher LP, pipa besar, turbin dual-admission, kondensor dan menara pendingin lebih besar; brine lebih dingin memengaruhi risiko silika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔẆ%=[(Ẇ_double−Ẇ_single)/Ẇ_single]×100%; LCOE=$/MWh; rasio beban pendingin=ΔQ̇_rej/Q̇_rej,single.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung w_single dan w_double optimum; ΔẆ% dari selisih daya; ΔQ̇_rej=(ṁ_uap,double−ṁ_uap,single)h_fg,cond.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reservoir 260 °C (ṁ_total = 150 kg/s, kondensor 10 kPa), optimasi single-flash pada T_sep = 153 °C memberi w_single ≈ 114,5 kJ/kg (Ẇ_single = 17,18 MW), sedangkan double-flash pada 188 °C / 117 °C memberi w_double ≈ 139,8 kJ/kg (Ẇ_double = 20,97 MW). Kenaikan daya adalah ΔẆ_% = [(20,97 − 17,18) / 17,18] × 100% = +22,1%, sehingga menghemat ~2–3 sumur produksi baru untuk target daya 20 MW. Latihan: hitung tambahan laju kalor yang harus dibuang menara pendingin jika laju uap total ke kondensor naik 9,5 kg/s (h_fg,cond = 2.393 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada termodinamika dan ukuran komponen, bukan pembiayaan atau tarif PPA.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar triple-flash di 5.E dan masalah kerak di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya tambahan menara pendingin dan pompa injeksi melebihkan keuntungan.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 6; Chamorro et al., Energy 42 (2012).</p>

  </details>

  <details>
  <summary><h3>E. Konsep Sistem Triple-Flash untuk Reservoir Entalpi Sangat Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Triple-flash memakai tiga tingkat pemisahan untuk lapangan sangat panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan kelayakan triple-flash dan fraksi uap tiap tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Cocok untuk reservoir &gt;280–320 °C atau brine hipersalin; tahap HP, IP, LP; tambahan daya di atas double-flash sekitar 4–8%; dapat dipadukan dengan crystallizer-clarifier.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_HP, P_IP, P_LP = tekanan tahap; x_HP, x_IP, x_LP = fraksi uap tiap tahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ΔT=(T_res−T_cond)/4; y_HP=x_HP; y_IP=(1−x_HP)x_IP; y_LP=(1−x_HP)(1−x_IP)x_LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reservoir bersuhu T_res = 310 °C (h₁ = 1.401,5 kJ/kg) dengan T_cond = 45 °C memiliki interval ΔT = (310 − 45) / 4 = 66,25 °C, sehingga estimasi suhu tahap adalah T_HP ≈ 243,8 °C (3,57 MPa), T_IP ≈ 177,5 °C (0,95 MPa), dan T_LP ≈ 111,3 °C (0,15 MPa). Jika x_HP = 0,192, x_IP = 0,150, dan x_LP = 0,126, maka y_HP = 19,2%, y_IP = (1 − 0,192) × 0,150 = 12,12%, dan y_LP = 0,808 × 0,850 × 0,126 = 8,65%. Total fraksi uap mencapai 39,97%. Latihan: hitung sisa massa brine yang keluar menuju sumur injeksi per 100 kg/s fluida masuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Triple-flash dengan bottoming binary tak dibahas; lihat Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus flash Bab 5 dan mengantar pengendalian kerak di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada reservoir &lt;240 °C, tambahan daya &lt;4% dapat tak menutup biaya modal.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 6; Grant & Bixley, Geothermal Reservoir Engineering (2011), Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pengendalian Kerak Silika, Kalsit, dan Korosi pada Sistem Flash</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada kimia fluida permukaan yang membatasi suhu operasi sistem flash dan cara pencegahannya pada peralatan konversi, bukan kimia eksplorasi reservoir (Buku 09).</p>

  <details>
  <summary><h3>A. Kelarutan Silika Amorf dan Indeks Saturasi Silika (SSI)</h3></summary>

  <p><strong>Catatan:</strong> Silika reservoir dapat mengendap setelah flashing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung silika brine dan SSI pada suhu brine.</p>
  <h4>Poin bahasan</h4>
  <p>Flash menaikkan konsentrasi silika; kelarutan amorf bergantung suhu; SSI ≤ 1,0 membatasi pengendapan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C_brine = silika pasca-flash; S_am(T) = kelarutan amorf; SSI = C_brine/S_am.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_brine = C_res/(1−x); log₁₀S_am = −731/T + 4,52 (T dalam K); SSI = C_brine/S_am(T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine reservoir pada 260 °C mengandung C_SiO2,res = 520 ppm. Setelah proses flashing menghasilkan fraksi uap x = 0,20 pada T_sep = 160 °C (433,15 K), konsentrasi silika di brine naik menjadi C_SiO2,brine = 520 / (1 − 0,20) = 650 ppm. Kelarutan silika amorf pada 433,15 K adalah log₁₀ S_am = −731 / 433,15 + 4,52 = 2,8324, sehingga S_am = 10^(2,8324) = 679,8 ppm. Nilai SSI = 650 / 679,8 = 0,956 (&lt; 1,0, aman). Latihan: hitung SSI jika brine didinginkan lagi ke 120 °C (393,15 K) pada flash tahap kedua dengan total uap x_tot = 0,28.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk brine salinitas rendah-menengah dan pH mendekati netral.</p>
  <h4>Keterkaitan</h4>
  <p>Membatasi suhu flash Bab 4–5 dan mendasari Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor 1−x meremehkan konsentrasi silika brine.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 6; R. O. Fournier & J. J. Rowe, The Solubility of Amorphous Silica in Water at High Temperatures and High Pressures, American Mineralogist 62 (1977).</p>

  </details>

  <details>
  <summary><h3>B. Pembatasan Suhu Flash Minimum Akibat Kendala Silika</h3></summary>

  <p><strong>Catatan:</strong> Batas SSI memengaruhi tekanan separator optimum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan suhu separator minimum akibat kendala silika.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan rendah menaikkan fraksi uap; brine harus tetap di atas batas silika; brine dapat dimanfaatkan lewat binary cycle Bab 10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_min,SiO2 = suhu minimum aman; ΔT = T_min,SiO2−T_sep,opt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari T_sep,opt (Subbab 4.C); selesaikan C_res/[1−x(T)] = S_am(T); operasi pada T ≥ T_min,SiO2 atau lakukan modifikasi pH.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine dari reservoir 280 °C membawa C_res = 650 ppm SiO₂ (h₁ = 1.236,8 kJ/kg). Jika di-flash tunggal ke T_sep = 160 °C (h_f = 675,5 kJ/kg; h_fg = 2.082,6 kJ/kg; S_amorf = 680 ppm), fraksi uap x = (1.236,8 − 675,5) / 2.082,6 = 0,270, sehingga C_brine = 650 / (1 − 0,270) = 890 ppm dan SSI = 890 / 680 = 1,31 (lewat jenuh; risiko kerak tinggi). Jika T_sep dinaikkan ke 180 °C (h_f = 763,1 kJ/kg; h_fg = 2.015,0 kJ/kg; S_amorf ≈ 807 ppm), x turun menjadi 0,235, C_brine = 650 / 0,765 = 850 ppm, dan SSI = 850 / 807 = 1,05. Latihan: tentukan batas T_sep minimum agar SSI tepat 1,00 tanpa aditif kimia.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memilih suhu operasi; modifikasi pH ada di Subbab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 6.A dengan separator Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Optimasi tanpa batas SSI berisiko menyumbat pipa injeksi.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 6; S. Arnórsson, Isotopic and Chemical Techniques in Geothermal Exploration, Development and Use, IAEA (2000), Bab 13.</p>

  </details>

  <details>
  <summary><h3>C. Presipitasi Kalsit (CaCO₃) Akibat Pelepasan CO₂ Saat Flashing</h3></summary>

  <p><strong>Catatan:</strong> Pelepasan CO₂ saat flashing memicu kerak kalsit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan kesetimbangan karbonat dan pengendalian kerak kalsit.</p>
  <h4>Poin bahasan</h4>
  <p>CaCO₃ memiliki kelarutan terbalik; CO₂ lepas, pH naik 1–2 unit dan kalsit mengendap; injeksikan inhibitor sebelum titik flash.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SI_calcite = log₁₀(IAP/K_sp); IAP = [Ca²⁺][CO₃²⁻]; K_sp = hasil kali kelarutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ca²⁺ + 2HCO₃⁻ ↔ CaCO₃(s) + CO₂(g) + H₂O; pelepasan CO₂ mendorong reaksi ke kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fluida sumur bersuhu 220 °C memiliki kalsium 180 ppm, bikarbonat 450 ppm, dan pH awal di reservoir 5,8. Saat mengalami flashing di katup kepala sumur dan separator pada 160 °C, 90% gas CO₂ berpindah ke fase uap sehingga pH brine melonjak menjadi 7,4 dan SI_calcite naik dari −0,3 menjadi +1,4. Tanpa inhibitor fosfonat (dosis 2–5 ppm), pipa hilir katup akan menyempit. Latihan: jelaskan mengapa menaikkan suhu brine justru menurunkan kelarutan CaCO₃, berlawanan dengan silika.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembersihan mekanis sumur tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kendali silika pada Subbab 6.A–6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Inhibitor setelah katup throttling terlambat mencegah kristalisasi.</p>

  <p><strong>Sumber:</strong> S. Arnórsson, Isotopic and Chemical Techniques in Geothermal Exploration, Development and Use, IAEA (2000), Bab 13; R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Inhibisi Kimiawi dan Modifikasi pH Brine</h3></summary>

  <p><strong>Catatan:</strong> Modifikasi kimia mengendalikan silika tanpa menurunkan suhu flash.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan pengasaman, pengenceran, dan inhibitor polimer.</p>
  <h4>Poin bahasan</h4>
  <p>Polimerisasi minimum pada pH 4,5–5,5; H₂SO₄ atau HCl menurunkan pH; pH &lt;4,5 meningkatkan korosi; aging pond atau dispersan dapat membantu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t_induksi = waktu tunda polimerisasi; pH_target lazimnya 5,0–5,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>t_tinggal = V_pipa/Q_brine; jika t_induksi &lt; t_tinggal, atur dosis asam agar pH sekitar 5,2 dan t_induksi &gt; t_tinggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jalur pipa brine sepanjang 1.200 m berdiameter 0,35 m (volume V = 115,45 m³) mengalirkan 0,10 m³/s brine pada 125 °C dengan SSI = 1,25. Waktu tinggal pipa adalah t_tinggal = 115,45 / 0,10 = 1.154,5 detik (~19,2 menit). Pada pH alami 7,5, t_induksi hanya 6 menit sehingga kerak terbentuk di pipa; namun setelah modifikasi pH ke 5,2 dengan injeksi H₂SO₄, t_induksi melampaui 90 menit sehingga brine selamat mencapai sumur injeksi. Latihan: hitung laju massa H₂SO₄ (kg/jam) jika dosis yang dibutuhkan adalah 25 ppm pada laju brine 95 kg/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain penyimpanan asam dan K3 bahan berbahaya tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi batas suhu 6.B dan menuntut material tahan korosi pada 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>pH &lt;4,0 dapat menekan silika, tetapi mempercepat korosi baja karbon.</p>

  <p><strong>Sumber:</strong> D. L. Gallup, Aluminum Silicate Scale Formation and Inhibition, Geothermics 25 (1996); R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Korosi H₂S, Klorida, dan Pemilihan Material Sistem Konversi</h3></summary>

  <p><strong>Catatan:</strong> Fluida geotermal dapat mengorosi komponen sistem konversi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kenali risiko korosi dan pilih material komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Cl⁻ dan pH rendah memicu pitting; H₂S memicu SSC; oksigen mempercepat korosi; pilihan material mencakup baja karbon, 316L, duplex, dan titanium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CR = laju korosi; PREN = %Cr + 3,3(%Mo) + 16(%N); SSC mengikuti NACE MR0175/ISO 15156.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pH, Cl⁻, H₂S, dan suhu; hitung PREN; untuk baja karbon/paduan rendah di H₂S, kekerasan ≤22 HRC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine geotermal bersuhu 150 °C mengandung 4.500 ppm Cl⁻ dan pH 5,0 dengan jejak H₂S digunakan pada penukar kalor pelat. Baja tahan karat SS 304 (18% Cr, 0% Mo, PREN = 18) rentan terhadap pitting di atas 60 °C pada kadar klorida tersebut. Peningkatan ke SS 316L (17% Cr, 2,2% Mo, 0,05% N) memberi PREN = 17 + 3,3(2,2) + 16(0,05) = 25,06, sementara baja duplex 2205 (22% Cr, 3,2% Mo, 0,16% N) memberi PREN = 22 + 10,56 + 2,56 = 35,12 yang jauh lebih aman. Latihan: hitung PREN untuk paduan super-austenitik 254 SMO (20% Cr, 6,1% Mo, 0,20% N).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi sudu turbin dirujuk ke Buku 10; inspeksi NDT tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kendala kimia Bab 6 dan mendukung pemilihan material Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>SS 304 pada brine kaya klorida di atas 60 °C berisiko retak korosi tegangan.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 10; D. D. Macdonald, Corrosion in Geothermal Power Systems, Corrosion (NACE) 36 (1980).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Prinsip Dasar Siklus Biner dan Organic Rankine Cycle (ORC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada arsitektur siklus biner tertutup (ORC), neraca kalor penukar panas primer, titik jepit (pinch point), serta penggunaan recuperator, tanpa membahas kimia pemilihan fluida kerja secara rinci (Bab 8).</p>

  <details>
  <summary><h3>A. Kebutuhan Siklus Biner untuk Sumber Daya Suhu Rendah-Sedang</h3></summary>

  <p><strong>Catatan:</strong> ORC cocok untuk sumber geotermal 90–180 °C.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan dasar pemilihan ORC untuk reservoir bersuhu rendah-sedang.</p>
  <h4>Poin bahasan</h4>
  <p>Flash brine 130–160 °C pada 1 bar menghasilkan uap &lt;10%; kondensor sub-atmosfer berisiko bocor udara; ORC memakai loop organik tertutup bertekanan positif; brine tak kontak turbin dan NCG tak teremisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_geo,in/out: suhu brine masuk/keluar penukar kalor (°C); loop primer: brine; loop sekunder: fluida organik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q̇_in = ṁ_brine c_p,brine(T_geo,in − T_geo,out); Ẇ_ORC = η_ORC Q̇_in, dengan η_ORC = 10–14%; h_fg air pada 1 bar ≈ 2.257 kJ/kg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sumur memproduksi ṁ_brine = 80 kg/s air bertekanan pada T_geo,in = 145 °C (c_p ≈ 4,29 kJ/kg·K). Jika didinginkan hingga T_geo,out = 75 °C di penukar kalor ORC, kalor terserap adalah Q̇_in = 80 × 4,29 × (145 − 75) = 24.024 kW. Dengan efisiensi termal bersih ORC η_ORC = 11,5%, daya bersih mencapai Ẇ_ORC = 0,115 × 24.024 = 2.762,8 kW (2,76 MW). Sebaliknya, single-flash ke 1 bar hanya memberi fraksi uap ~8,5% dengan kondisi operasi tidak stabil. Latihan: hitung Ẇ_ORC jika T_geo,out diturunkan menjadi 65 °C dengan efisiensi sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Brine dijaga di atas tekanan saturasi oleh pompa sumur.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peta teknologi Subbab 1.E dan siklus ORC Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Brine yang flashing sebelum evaporator menurunkan perpindahan panas dan memicu kerak.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Quoilin et al., Techno-economic Survey of ORC Systems (2013).</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Dasar ORC: Preheater, Evaporator, Turbin, dan Kondensor</h3></summary>

  <p><strong>Catatan:</strong> ORC dasar terdiri atas empat komponen dan empat keadaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Susun neraca ORC untuk menentukan laju alir dan daya bersih.</p>
  <h4>Poin bahasan</h4>
  <p>1–2: pompa; 2–3: preheater dan evaporator; 3–4: ekspansi adiabatik; 4–1: kondensasi; daya pompa dapat 10–20% daya turbin, dibanding &lt;2% pada siklus uap-air.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ_wf: laju massa; h₁–h₄: entalpi; Ẇ_t=ṁ_wf(h₃−h₄); Ẇ_p=ṁ_wf(h₂−h₁); BWR=Ẇ_p/Ẇ_t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>w_p=v₁(P_evap−P_cond)/η_p; h₂=h₁+w_p; ṁ_wf=Q̇_in/(h₃−h₂); h₄=h₃−η_t(h₃−h₄s); Ẇ_net=ṁ_wf[(h₃−h₄)−(h₂−h₁)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Siklus ORC isopentana menerima Q̇_in = 24.024 kW dari brine. Pada kondisi kondensor 35 °C (P₁ = 128 kPa), h₁ = 285,0 kJ/kg; setelah dipompa ke tekanan evaporator P₂ = 950 kPa (T_evap ≈ 112 °C, batas Carnot = 20,0%), h₂ = 287,2 kJ/kg. Uap jenuh masuk turbin pada h₃ = 782,2 kJ/kg (Δh_in = 495,0 kJ/kg), lalu berekspansi ke P₁ menghasilkan h₄ = 729,2 kJ/kg (w_t = 53,0 kJ/kg; w_p = 2,2 kJ/kg; w_net = 50,8 kJ/kg). Laju massa isopentana: ṁ_wf = 24.024 / 495,0 = 48,53 kg/s. Daya turbin Ẇ_t = 2.572,1 kW; daya pompa Ẇ_p = 106,8 kW (BWR = 4,15%). Daya bersih siklus = 2.465,3 kW sebelum beban kipas pendingin. Latihan: hitung efisiensi termal siklus ORC tersebut (η_th = 10,26%) dan bandingkan terhadap batas Carnot.</p>
  <h4>Batas Cakupan</h4>
  <p>Abaikan rugi tekanan; turbin aksial/radial dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi siklus superkritik 7.C dan berekuperator 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan abaikan kerja pompa; BWR ORC dapat mencapai 15–20%.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Colonna et al., Organic Rankine Cycle Power Systems (2015).</p>

  </details>

  <details>
  <summary><h3>C. Siklus Subkritik vs Siklus Superkritik pada Diagram T-s</h3></summary>

  <p><strong>Catatan:</strong> Bandingkan pemanasan subkritik dan superkritik di penukar kalor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan pengaruh ORC superkritik pada beda suhu penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Pendidihan subkritik membentuk plateau isotermal; di atas P_crit, pemanasan halus dapat lebih mengikuti pendinginan brine; ini meningkatkan efisiensi eksergi; tekanan tinggi menambah ketebalan pipa dan daya pompa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_crit,T_crit: titik kritis; P_r=P_max/P_crit; ΔT_lm: beda suhu rata-rata logaritmik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan P_operasi dengan P_crit; untuk P_max&gt;P_crit, diskretkan Q(T) karena c_p berubah dekat pseudokritis; hitung kerja pompa dengan ∫v dP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fluida kerja R245fa memiliki T_crit = 154,01 °C dan P_crit = 3,651 MPa. Untuk brine masuk pada 175 °C, siklus subkritik pada 2,0 MPa (T_sat = 121,8 °C) meninggalkan celah suhu besar antara brine dan fase uap. Jika dinaikkan ke mode superkritik pada 4,2 MPa (P_r = 1,15) hingga suhu masuk turbin 160 °C, kurva suhu fluida kerja menanjak kontinu tanpa plateau isotermal sehingga daya bersih per kg brine dapat naik 10–15% meskipun daya pompa meningkat. Latihan: identifikasi apakah isopentana (P_crit = 3,378 MPa, T_crit = 187,2 °C) cocok untuk mode superkritik pada sumber brine 160 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Properti dapat diambil dari REFPROP atau CoolProp; persamaan Helmholtz di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan siklus 7.B dengan analisis pinch point 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Asumsi v₁ tetap pada w_p=v₁ΔP dapat keliru pada tekanan superkritik tinggi.</p>

  <p><strong>Sumber:</strong> Saleh et al., Working Fluids for Low-Temperature ORCs, Energy 32 (2007); Heberle & Brüggemann, Applied Thermal Engineering 30 (2010).</p>

  </details>

  <details>
  <summary><h3>D. Analisis Titik Jepit (Pinch Point) pada Penukar Kalor Primer</h3></summary>

  <p><strong>Catatan:</strong> Pinch point membatasi suhu penguapan dan laju alir ORC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan pinch point untuk menetapkan batas desain penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>ΔT_pp lazim 5–10 °C; pada ORC subkritik pinch biasanya di awal penguapan; suhu brine di bawah T_evap+ΔT_pp menyebabkan temperature cross; ΔT_pp memengaruhi luas UA dan biaya penukar kalor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT_pp: beda suhu minimum; T_bp: suhu brine di pinch; T_evap: suhu penguapan; T_sat,f: suhu cairan jenuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ΔT_pp; T_bp=T_evap+ΔT_pp; ṁ_brine c_p(T_geo,in−T_bp)=ṁ_wf(h_g,wf−h_f,wf); T_geo,out=T_bp−ṁ_wf(h_f,wf−h₂)/(ṁ_brine c_p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine ṁ_brine = 50 kg/s (c_p = 4,25 kJ/kg·K) masuk pada T_geo,in = 150 °C untuk menguapkan isobutana pada T_evap = 100 °C (h_f,wf = 463 kJ/kg, h_g,wf = 673 kJ/kg, dan h₂ = 285 kJ/kg). Dengan ΔT_pp = 8 °C, suhu brine di titik jepit adalah T_bp = 100 + 8 = 108 °C. Dari neraca evaporator: ṁ_wf = [50 × 4,25 × (150 − 108)] / (673 − 463) = 8.925 / 210 = 42,5 kg/s. Kemudian di preheater, suhu brine keluar adalah T_geo,out = 108 − [42,5 × (463 − 285)] / (50 × 4,25) = 108 − 7.565 / 212,5 = 108 − 35,6 = 72,4 °C. Latihan: periksa apakah ΔT pada ujung masuk (150 °C vs 100 °C) dan ujung keluar (72,4 °C vs ~36 °C) melampaui 8 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>c_p brine dan fluida organik dianggap konstan per segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi recuperator 7.E dan pemilihan fluida Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Neraca kalor total saja tak mendeteksi temperature cross di dalam penukar kalor.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Quoilin et al., Renewable and Sustainable Energy Reviews 22 (2013).</p>

  </details>

  <details>
  <summary><h3>E. Peran Recuperator Internal terhadap Efisiensi Termal ORC</h3></summary>

  <p><strong>Catatan:</strong> Recuperator memulihkan panas uap turbin pada fluida kering.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung dampak recuperator pada efisiensi ORC dan suhu injeksi brine.</p>
  <h4>Poin bahasan</h4>
  <p>Uap panas lanjut keluar turbin memanaskan cairan bertekanan tinggi setelah pompa; beban kondensor berkurang; recuperator meningkatkan efisiensi termal; pada aliran brine tetap, T_geo,out dapat naik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_rec: efektivitas (0,75–0,85); T₂,T₄: suhu keluar pompa/turbin; T₂′: masuk preheater; T₄′: masuk kondensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>h₂′=h₂+ε_rec[h₄−h(T₂,P_cond)]; h₄′=h₄−(h₂′−h₂); η_th,rec=w_net/(h₃−h₂′).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Subbab 7.B (h₂ = 287,2 kJ/kg; h₃ = 782,2 kJ/kg; h₄ = 729,2 kJ/kg; w_net = 50,8 kJ/kg), tanpa recuperator η_th = 50,8 / 495,0 = 10,26% (di bawah batas Carnot 20,0%). Jika dipasang recuperator yang memindahkan Δh_rec = 45 kJ/kg dari uap keluar turbin ke cairan keluar pompa, maka h_2' = 287,2 + 45 = 332,2 kJ/kg dan h_4' = 729,2 − 45 = 684,2 kJ/kg. Efisiensi termal siklus naik menjadi η_th,rec = 50,8 / (782,2 − 332,2) = 50,8 / 450,0 = 11,29% (+10,0% relatif), sekaligus memangkas beban kondensor sebesar 45 kJ/kg. Latihan: evaluasi dampak kenaikan h_2' terhadap suhu keluar brine T_geo,out pada laju alir brine konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rugi tekanan sisi uap recuperator tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup dasar ORC Bab 7 dan terkait kurva saturasi fluida Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa batas suhu injeksi: T_geo,out lebih tinggi dapat mengurangi panas yang diekstrak.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Invernizzi, Closed Power Cycles (2013), Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pemilihan Fluida Kerja (Working Fluid) pada Siklus Biner</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada klasifikasi termodinamika fluida kerja organik, sifat fisik fluida kandidat, kriteria lingkungan-keselamatan, dan campuran zeotropik, bukan fluida amonia-air siklus Kalina (Bab 9).</p>

  <details>
  <summary><h3>A. Klasifikasi Wet, Isentropic, dan Dry Fluids dari Kemiringan Kurva Saturasi</h3></summary>

  <p><strong>Catatan:</strong> Kemiringan kurva jenuh menentukan perilaku ekspansi turbin ORC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Klasifikasikan fluida dan tentukan kebutuhan superheating atau recuperator.</p>
  <h4>Poin bahasan</h4>
  <p>ξ&lt;0: wet, misalnya air dan amonia; ξ≈0: isentropic, misalnya R134a; ξ&gt;0: dry, misalnya pentana dan siloksan; wet fluid berisiko erosi tetesan turbin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ξ=(ds/dT)_sat; wet: ξ&lt;0, isentropic: ξ≈0, dry: ξ&gt;0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ξ pada T_cond–T_evap. Untuk wet fluid, superheat hingga x₄≥0,90; dry fluid berekspansi ke daerah superheated dan cocok memakai recuperator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua fluida saat berekspansi isentropik dari uap jenuh T_evap = 120 °C ke T_cond = 40 °C: untuk air (wet fluid, s_g(120 °C) = 7,13 kJ/kg·K; s_g(40 °C) = 8,26 kJ/kg·K), karena s_g(120) &lt; s_g(40), titik keluar jatuh di dalam kubah basah (x ≈ 0,85). Sebaliknya, untuk isopentana (dry fluid, s_g(120 °C) ≈ 1,92 kJ/kg·K; s_g(40 °C) ≈ 1,75 kJ/kg·K), karena s_g(120) &gt; s_g(40), titik keluar berada jauh di kanan kurva uap jenuh sebagai uap superheated (~70 °C). Latihan: tentukan tipe fluida jika diketahui s_g(110 °C) = 1,78 kJ/kg·K dan s_g(35 °C) = 1,79 kJ/kg·K.</p>
  <h4>Batas Cakupan</h4>
  <p>Perilaku fluida dapat berubah terhadap suhu; nilai pada rentang operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemilihan fluida kering setelah recuperator Subbab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Superheating berlebih pada dry fluid menambah beban kondensor, bukan efisiensi.</p>

  <p><strong>Sumber:</strong> Colonna et al., ASME J. Eng. Gas Turbines Power 137 (2015); Invernizzi, Closed Power Cycles (2013), Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Sifat Termofisika dan Titik Kritis Fluida Kerja Geotermal Populer</h3></summary>

  <p><strong>Catatan:</strong> Data termofisika membantu menyaring fluida ORC komersial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan parameter kritis dan tekanan kondensasi kandidat fluida.</p>
  <h4>Poin bahasan</h4>
  <p>Hidrokarbon: propana (96,7 °C; 4,25 MPa), isobutana (134,7; 3,63), n-butana (152,0; 3,80), isopentana (187,2; 3,38), n-pentana (196,6; 3,37); refrigeran: R134a (101,1; 4,06), R245fa (154,0; 3,65), R1233zd(E) (166,5; 3,62); angka berurutan T_crit (°C) dan P_crit (MPa).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_crit (°C), P_crit (MPa), M (kg/kmol), T_nbp (°C), rasio volume ekspansi=v_out/v_in.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada T_cond≈35–40 °C, tekanan kondensasi &gt;0,1 MPa atau rancang vakum. Subkritik: T_crit≈0,85–1,05 T_brine,in (K); superkritik: T_crit sedikit di bawah T_geo,in.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumber brine bersuhu T_geo,in = 140 °C (413,15 K) akan dirancang dengan siklus subkritik dan kondensor pada 35 °C. Jika memilih n-pentana (T_nbp = 36,1 °C), tekanan kondensor pada 35 °C berada di bawah 1 atm (~98 kPa) sehingga rawan kebocoran udara. Jika memilih isopentana (T_nbp = 27,8 °C, T_crit = 187,2 °C), tekanan kondensor pada 35 °C adalah ~128 kPa (tekanan positif aman) dan rasio T_crit / T_geo,in (Kelvin) = 460,35 / 413,15 = 1,11. Alternatif untuk tekanan lebih kompak adalah isobutana (T_nbp = −11,7 °C, T_cond 35 °C ≈ 463 kPa). Latihan: bandingkan rasio tekanan ekspansi (P_evap/P_cond) antara isobutana dan R245fa pada rentang suhu kerja 35–110 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Stabilitas di atas 250 °C tak dibahas; brine biner umumnya di bawah 200 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penyaringan lingkungan-keselamatan 8.C dan pencocokan suhu 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Heksana (T_nbp=68,7 °C) memerlukan vakum dalam pada kondensor 35 °C.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, edisi 4 (2016), Bab 8; Saleh et al., Energy 32 (2007), 1210–1221.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria Lingkungan (ODP, GWP) dan Keselamatan ASHRAE</h3></summary>

  <p><strong>Catatan:</strong> Seleksi fluida mempertimbangkan lingkungan dan keselamatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Saring fluida menurut ODP, GWP, stabilitas termal, dan ASHRAE 34.</p>
  <h4>Poin bahasan</h4>
  <p>Montreal menghapus fluida ODP&gt;0, termasuk R11 dan R12; Kigali membatasi HFC ber-GWP tinggi seperti R245fa (≈858–1030) dan R134a (≈1430); alternatif: R1233zd(E) (GWP≈1, A1) dan hidrokarbon (GWP≈3–5, A3); kelas mencakup A1, A2L, A3, B1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ODP relatif R11=1; GWP₁₀₀ relatif CO₂=1; ASHRAE: A/B menunjukkan toksisitas rendah/tinggi, angka 1/2L/2/3 menunjukkan tingkat keterbakaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan ODP=0 dan nilai GWP serta kebocoran 1–3% inventori/tahun. Fluida A3 memerlukan zona tahan ledak, detektor gas, dan pemadam otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PLTP biner berkapasitas 10 MW menyimpan inventori fluida kerja sebesar 45.000 kg dengan laju kebocoran tahunan 1,5% (675 kg/tahun). Jika memakai R245fa (GWP = 858, kelas B1), emisi setara karbon tahunannya adalah 675 × 858 / 1.000 = 579,15 ton CO₂-eq/tahun. Jika diganti dengan R1233zd(E) (GWP = 1, kelas A1) atau isopentana (GWP ≈ 5, kelas A3), emisi kebocoran fluida turun ke 0,68–3,38 ton CO₂-eq/tahun. Latihan: hitung pengurangan ton CO₂-eq selama 25 tahun operasi jika beralih dari R245fa ke R1233zd(E).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail hukum sertifikasi kebakaran fasilitas industri tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyaring kandidat 8.B sebelum optimasi penukar kalor 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih R245fa tanpa memperhitungkan phase-down HFC dapat menaikkan biaya pengisian ulang.</p>

  <p><strong>Sumber:</strong> ASHRAE Standard 34 (2022); Calm & Hourahan, Physical, Safety, and Environmental Data for Current and Alternative Refrigerants (2011).</p>

  </details>

  <details>
  <summary><h3>D. Pencocokan Profil Suhu Brine terhadap Kurva Pemanasan Fluida Kerja</h3></summary>

  <p><strong>Catatan:</strong> Pencocokan profil suhu mengurangi kehancuran eksergi penukar kalor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pilih fluida dan tekanan penguapan dengan kehancuran eksergi minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Brine mendingin linear, sedangkan fluida murni subkritik berpatah pada titik gelembung; optimasi cocokkan kurva Q-T; pertimbangkan faktor Jakob dan luas penukar kalor ekonomis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ja=c_p,l(T_evap−T_cond)/h_fg; İ_HX=kehancuran eksergi (kW); ΔT_rata=beda suhu rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi Q-T menjadi preheater dan evaporator. İ_HX=T₀[ṁ_wf(s₃−s₂)−ṁ_brine(s_geo,in−s_geo,out)]; variasikan fluida dan P_evap untuk meminimalkan İ_HX/Q̇_in dengan ΔT_pp≥5 °C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada brine masuk 160 °C dan keluar 75 °C (Q̇_in = 18.000 kW), fluida A memiliki entalpi penguapan sangat besar pada 110 °C sehingga ΔT_rata = 28 °C dan produksi entropi penukar kalor ΔṠ_HX = 3,45 kW/K. Fluida B dengan bilangan Jakob lebih tinggi dan suhu penguapan lebih cocok menghasilkan ΔT_rata = 18 °C dan ΔṠ_HX = 2,20 kW/K. Pada T₀ = 298,15 K, kehancuran eksergi penukar kalor turun dari 1.028,6 kW menjadi 655,9 kW (menghemat 372,7 kW potensi eksergi). Latihan: jelaskan mengapa fluida bertekanan kritis sedikit di bawah suhu brine mampu menekan İ_HX lebih jauh.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis 1-D tak mencakup variasi koefisien konveksi h_conv.</p>
  <h4>Keterkaitan</h4>
  <p>Keterbatasan fluida murni memotivasi campuran zeotropik pada 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>P_evap terlalu tinggi dapat menaikkan T_geo,out dan menurunkan daya listrik.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, edisi 4 (2016), Bab 8; Quoilin et al., Energy 36 (2011).</p>

  </details>

  <details>
  <summary><h3>E. Penggunaan Campuran Zeotropik untuk Mengurangi Ireversibilitas</h3></summary>

  <p><strong>Catatan:</strong> Campuran zeotropik menghasilkan luncuran suhu saat penguapan dan kondensasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan glide dan hitung dampaknya pada titik jepit penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Azeotrop menguap pada suhu konstan; zeotrop, misalnya isobutana/isopentana, mengalami glide antara bubble dan dew; glide dapat mencocokkan suhu brine dan pendingin; kebocoran mengubah komposisi dan perpindahan massa menurunkan koefisien panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT_glide=T_dew−T_bubble pada tekanan tetap; komposisi dapat dinyatakan sebagai fraksi massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung T_bubble dan T_dew pada P_evap dan P_cond. ΔT_glide,evap=T_dew−T_bubble; cocokkan ΔT_glide,cond dengan ΔT_cool.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Air pendingin di kondensor naik suhunya dari 25 °C menjadi 35 °C (ΔT_cool = 10 °C). Jika dipakai fluida murni isobutana yang mengembun isotermal pada 40 °C, ΔT ujung masuk hanya 5 °C sedangkan ujung keluar 15 °C. Dengan memakai campuran zeotropik 65% isobutana / 35% isopentana pada tekanan kondensor tertentu yang memiliki T_dew = 45 °C dan T_bubble = 35 °C (ΔT_glide = 10 °C), seluruh panjang kondensor mempertahankan ΔT konstan 10 °C sehingga mengurangi tekanan kondensor efektif dan menaikkan daya turbin 6–9%. Latihan: identifikasi kendala perpindahan panas utama yang terjadi ketika komponen lebih volatil menguap lebih dulu di dalam evaporator.</p>
  <h4>Batas Cakupan</h4>
  <p>Difusi perpindahan massa campuran multikomponen pada penukar pelat tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fluida organik Bab 8 dan mengantar siklus Kalina amonia-air Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Glide kondensasi jauh melebihi ΔT_cool dapat memperbesar kondensor.</p>

  <p><strong>Sumber:</strong> Heberle, Preißinger & Brüggemann, Renewable Energy 37 (2012); DiPippo, Geothermal Power Plants (2016), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Siklus Kalina dan Siklus Biner Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada arsitektur siklus Kalina berbasis amonia-air, siklus ORC dua tingkat tekanan (dual-pressure), dan perbandingan kinerjanya terhadap ORC standar.</p>

  <details>
  <summary><h3>A. Prinsip Campuran Amonia-Air dan Pendidihan Non-Isotermal</h3></summary>

  <p><strong>Catatan:</strong> Dasar termodinamika campuran amonia-air.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan manfaat campuran NH₃-H₂O bagi siklus Kalina.</p>
  <h4>Poin bahasan</h4>
  <p>NH₃ larut sempurna dalam H₂O; massa molekulnya hampir sama (17,03 dan 18,02 kg/kmol); campuran mendidih dengan luncuran suhu lebar; NH₃ mengkorosi tembaga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X_NH3 ialah fraksi massa NH₃; komposisi dasar berbeda dari komposisi kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca: ṁ₁+ṁ₂=ṁ₃ dan ṁ₁X₁+ṁ₂X₂=ṁ₃X₃; tentukan h dari diagram h-X atau korelasi NH₃-H₂O.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aliran larutan dasar ṁ_1 = 20 kg/s dengan fraksi amonia X_1 = 0,45 dicampur dengan aliran uap kaya amonia ṁ_2 = 30 kg/s berkadar X_2 = 0,95. Laju alir total keluar pencampur adalah ṁ_3 = 20 + 30 = 50 kg/s, dan fraksi massa amonia campurannya adalah X_3 = (20 × 0,45 + 30 × 0,95) / 50 = (9,0 + 28,5) / 50 = 0,75 (75% NH₃). Karena kadar amonia tinggi, suhu pengembunan campuran ini turun jauh di bawah titik didih air murni. Latihan: hitung laju aliran massa lemah (weak solution) yang harus dikembalikan jika separator memisahkan aliran 50 kg/s (X = 0,75) menjadi uap X_v = 0,92 dan cairan X_l = 0,40.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tekanan &gt;10 MPa atau pendinginan absorpsi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar fluida campuran KCS-11 dan KCS-34 pada 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Pipa tembaga atau kuningan mempercepat korosi oleh amonia.</p>

  <p><strong>Sumber:</strong> Kalina, Combined Cycle System (1984); DiPippo, Geothermal Power Plants (2016), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Varian Siklus Kalina Geotermal: KCS-11 dan KCS-34</h3></summary>

  <p><strong>Catatan:</strong> Membahas konfigurasi Kalina untuk panas geotermal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bedakan KCS-11 dan KCS-34 serta fungsi komponennya.</p>
  <h4>Poin bahasan</h4>
  <p>KCS-11 cocok untuk 120–200 °C, memakai separator sebelum turbin; KCS-34 untuk &lt;120 °C, memakai HTR dan LTR; contoh: Husavik 2 MW dan Unterhaching 3,36 MW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>KCS-11/34 ialah konfigurasi Kalina; HTR/LTR ialah recuperator suhu tinggi/rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada KCS-34, uap kaya NH₃ (X_v≈0,90–0,95) masuk turbin; cairan lemah (X_l≈0,40–0,50) memanaskan aliran masuk di HTR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebuah unit KCS-34 bersumber air 121 °C (ṁ_geo = 90 kg/s, seperti pola operasi Husavik), campuran dasar X = 0,82 dipanaskan hingga kondisi dua fasa lalu dipisah di separator menghasilkan 72% fraksi uap kaya amonia (X_v = 0,93) ke turbin dan 28% cairan lemah (X_l = 0,537) ke HTR. Cairan lemah menurunkan suhunya di HTR sebelum dicampur ulang dengan keluaran turbin di tekanan kondensor sehingga komposisi kembali ke X = 0,82 dan dapat mengembun tuntas pada suhu air pendingin 5–10 °C. Latihan: verifikasi neraca massa amonia: 0,72 × 0,93 + 0,28 × 0,537.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas KCS-1/6 untuk gas buang &gt;500 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan 9.A dan menjadi dasar analisis komponen pada 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kondensor tropis tetap bertekanan tinggi; NH₃ murni pada 35 °C sekitar 1,35 MPa.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Mlcak, Husavik Plant (2002).</p>

  </details>

  <details>
  <summary><h3>C. Peran Separator, Recuperator, dan Absorber pada Siklus Kalina</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji komponen khas siklus Kalina.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Telusuri energi dan komposisi pada komponen utama Kalina.</p>
  <h4>Poin bahasan</h4>
  <p>Separator mengirim uap kaya NH₃ ke turbin; HTR memulihkan panas cairan lemah; LTR menyerap panas keluaran turbin; absorber mencampur aliran dan membuang kalor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ_v/ṁ_l ialah laju massa uap/cairan separator; Q̇_HTR, Q̇_LTR, Q̇_cond ialah laju kalor komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>HTR: ṁ_l(h_l,in−h_l,out)=ṁ_total(h_evap,in−h_LTR,out); campuran: ṁ_vh_turb,out+ṁ_lh_l,out=ṁ_totalh_mix.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam siklus KCS-34 dengan ṁ_total = 30 kg/s, separator menghasilkan ṁ_v = 21 kg/s ke turbin (keluar pada h_turb,out = 1.480 kJ/kg) dan ṁ_l = 9 kg/s cairan lemah (masuk HTR pada 480 kJ/kg dan keluar pada 310 kJ/kg). Kalor yang dipindahkan di HTR adalah Q̇_HTR = 9 × (480 − 310) = 1.530 kW, yang menaikkan entalpi aliran total masuk evaporator sebesar 1.530 / 30 = 51 kJ/kg. Saat uap turbin dan cairan lemah dicampur sebelum LTR, entalpi campurannya h_mix = (21 × 1.480 + 9 × 310) / 30 = (31.080 + 2.790) / 30 = 1.129 kJ/kg. Latihan: jika di LTR entalpi campuran turun ke 950 kJ/kg dan keluar kondensor pada 180 kJ/kg, hitung Q̇_cond.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas segel turbin atau scrubber kebocoran amonia.</p>
  <h4>Keterkaitan</h4>
  <p>Merinci 9.B dan dibandingkan dengan ORC dua tekanan pada 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Pelarutan amonia-air melepas kalor besar yang wajib dibuang absorber-kondensor.</p>

  <p><strong>Sumber:</strong> Arslan, Simav Kalina Cycle (2010); DiPippo, Geothermal Power Plants (2016), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Siklus ORC Dua Tingkat Tekanan (Dual-Pressure ORC)</h3></summary>

  <p><strong>Catatan:</strong> Membahas ORC dua tekanan tanpa campuran amonia-air.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rancang dual-pressure ORC dan nilai kinerja ekserginya.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan P_HP dan P_LP mendekati profil pendinginan brine; sistem memakai dua pompa dan penukar kalor; kehancuran eksergi penukar kalor turun 20–30%; Ormat menerapkannya secara komersial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_HP/P_LP ialah tekanan tinggi/rendah; ṁ_wf ialah laju massa fluida kerja tiap tingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Brine melewati tingkat HP lalu LP; hitung laju massa dari neraca kalor tiap tingkat. Ẇ_net=Ẇ_t,HP+Ẇ_t,LP−Ẇ_p,HP−Ẇ_p,LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine ṁ_brine = 100 kg/s (c_p = 4,30 kJ/kg·K) masuk pada 175 °C dan keluar pada 75 °C (Q̇_total = 43.000 kW). Pada sistem dual-pressure ORC, zona HP (175 °C ke 125 °C) menyerap Q̇_HP = 100 × 4,30 × 50 = 21.500 kW pada efisiensi siklus HP η_HP = 14,5%, menghasilkan Ẇ_HP = 3.117,5 kW. Zona LP (125 °C ke 75 °C) menyerap Q̇_LP = 21.500 kW pada η_LP = 9,5%, menghasilkan Ẇ_LP = 2.042,5 kW. Total daya siklus = 5.160 kW (efisiensi rata-rata 12,0%), lebih tinggi dibanding single-pressure ORC yang hanya mengekstrak ~4.550 kW pada kondisi sama. Latihan: hitung persen kenaikan daya dual-pressure ORC terhadap single-pressure ORC pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan fluida organik kedua tingkat sama; cascade dibahas konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Pesaing Kalina untuk siklus biner, dibandingkan pada 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>T_mid terlalu dekat T_geo,in membuat loop HP kurang layak secara ekonomi.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Velez et al., ORC Review (2012).</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Kinerja, Kompleksitas, dan Biaya Modal ORC vs Kalina</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan ORC dan Kalina untuk geotermal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan efisiensi, biaya, tekanan, dan keandalan kedua siklus.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan Kalina 15–25% atas ORC dasar menjadi 0–5% dibanding ORC canggih; tekanan &gt;3 MPa menambah ketebalan penukar kalor; toksisitas dan kendali komposisi menyulitkan; ORC menguasai &gt;95% kapasitas biner global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_II ialah efisiensi hukum kedua; CAPEX ialah biaya modal; O&M ialah operasi dan pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan T_geo,in, T_geo,out, T_cool, dan ΔT_pp; bandingkan ΔẆ_net, UA, serta biaya alat tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Studi perbandingan pada sumber brine 150 °C dengan suhu pendingin udara 25 °C (iklim tropis Indonesia) menunjukkan: ORC single-pressure memberi efisiensi eksergi η_u = 34%, dual-pressure ORC memberi η_u = 41%, dan Kalina KCS-11 memberi η_u = 42%. Namun, KCS-11 membutuhkan tekanan maksimum 3,2 MPa dan total luas penukar kalor UA 22% lebih besar dibanding dual-pressure ORC (tekanan maks 1,4 MPa). Akibatnya, biaya investasi spesifik dual-pressure ORC lebih rendah ~12% dengan keandalan operasi lebih teruji. Latihan: sebutkan dua kondisi lingkungan di mana siklus Kalina lebih unggul daripada ORC (misalnya suhu air pendingin sangat dingin &lt; 5 °C di wilayah sub-arktik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum lisensi paten Kalina.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus biner Bab 9 dan mengantar integrasi flash-biner Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Suhu pendingin berbeda membuat perbandingan efisiensi bias.</p>

  <p><strong>Sumber:</strong> DiPippo, Second Law Assessment (2004); Ogriseck, Kalina CHP Integration (2009).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Sistem Hibrida Flash-Binary dan Integrasi Energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada kombinasi siklus flash dengan siklus biner (integrated flash-binary & bottoming ORC), hibridisasi geotermal-surya, serta kogenerasi CHP.</p>

  <details>
  <summary><h3>A. Konfigurasi Integrated Flash-Binary dengan Bottoming ORC pada Brine</h3></summary>

  <p><strong>Catatan:</strong> Brine sisa flash memasok panas ke ORC bottoming.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung daya tambahan ORC dari brine separator.</p>
  <h4>Poin bahasan</h4>
  <p>Brine State 5 (155–180 °C) dimanfaatkan tanpa flasher kedua; mengurangi risiko silika dan kehilangan tekanan injeksi; daya total dapat naik 15–25%; cocok untuk retrofit single-flash.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ẇ_flash: daya flash; Ẇ_bottom: daya ORC; T_brine,in: suhu keluar separator; T_brine,inj: suhu menuju injeksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ẇ_flash dari Bab 4; Q̇_brine = ṁ_brine c_p (T_brine,in − T_brine,inj), dengan T_brine,inj ≥ T_min,SiO2; Ẇ_bottom = η_ORC Q̇_brine; Ẇ_total = Ẇ_flash + Ẇ_bottom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLTP single-flash memproduksi uap untuk turbin sebesar Ẇ_flash = 25.000 kW dan membuang brine ṁ_brine = 180 kg/s pada T_brine,in = 165 °C (c_p = 4,34 kJ/kg·K). Jika dipasang unit bottoming ORC yang mendinginkan brine hingga T_brine,inj = 105 °C (dalam batas aman silika setelah pengaturan pH), kalor yang diekstrak adalah Q̇_brine = 180 × 4,34 × (165 − 105) = 46.872 kW. Dengan efisiensi bersih ORC η_ORC = 12,5%, unit bottoming menambah daya Ẇ_bottom = 0,125 × 46.872 = 5.859 kW (5,86 MW), menaikkan total daya pembangkit menjadi 30,86 MW (+23,4%). Latihan: hitung total daya jika unit bottoming dibatasi hanya boleh mendinginkan brine sampai 120 °C akibat kendala silika.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tata letak retrofit dan tekanan balik pompa injeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan brine Bab 4, ORC Bab 7–8, dan Subbab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Pendinginan di bawah batas silika dapat mengerakkan tabung evaporator ORC.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 9; M. Yari, Exergetic Analysis of Various Types of Geothermal Power Plants, Renewable Energy 35 (2010).</p>

  </details>

  <details>
  <summary><h3>B. Pemanfaatan Uap Tekanan Rendah dan Brine Secara Simultan</h3></summary>

  <p><strong>Catatan:</strong> GCCU memanfaatkan panas brine dan uap buang turbin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Petakan GCCU dengan uap buang back-pressure menuju ORC.</p>
  <h4>Poin bahasan</h4>
  <p>Turbin back-pressure keluar pada 1,1–1,5 bar; uap buang memasok ORC tingkat 1; brine memasok ORC tingkat 2 atau preheater; ACC mengurangi kebutuhan air pendingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_bp: tekanan keluar turbin; T_bp: suhu kondensasi; OEC: unit ORC modular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ẇ_st = ṁ_uap(h_sep − h_bp); Q̇_vap = ṁ_uap(h_bp − h_f,bp); Q̇_br = ṁ_brine c_p(T_sep − T_inj); jumlahkan daya turbin dan ORC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Separator menghasilkan ṁ_uap = 45 kg/s uap jenuh pada 0,8 MPa (h_sep = 2.769,1 kJ/kg) dan ṁ_brine = 135 kg/s pada 170,4 °C. Uap berekspansi di turbin back-pressure hingga 0,15 MPa (T_sat = 111,4 °C; h_f = 467,1 kJ/kg; h_bp = 2.495 kJ/kg), menghasilkan Ẇ_st = 45 × (2.769,1 − 2.495) = 12.334,5 kW. Di vaporizer OEC, uap mengembun menjadi kondensat 111,4 °C dengan melepas Q̇_vap = 45 × (2.495 − 467,1) = 91.255,5 kW ke fluida organik pada efisiensi ORC 14,0%, memberi Ẇ_OEC,uap = 12.775,8 kW. Ditambah unit brine yang menyerap 28.000 kW pada η = 11%, total daya mencapai ~28,19 MW. Latihan: hitung total daya yang hilang jika uap buang 0,15 MPa dibuang langsung ke udara tanpa OEC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci penyamaan tekanan dan venting NCG kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar Sarulla pada Subbab 10.C dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>NCG tanpa venting menurunkan perpindahan panas kondensasi.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 9; L. Y. Bronicki, Organic Rankine Cycles in Geothermal Power Plants, Proceedings World Geothermal Congress (2000).</p>

  </details>

  <details>
  <summary><h3>C. Pemodelan Neraca Energi Blok GCCU 110 MW</h3></summary>

  <p><strong>Catatan:</strong> GCCU diterapkan pada pembangkit besar seperti Sarulla.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Modelkan pembagian beban dan neraca energi blok 110 MW.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga unit masing-masing 110 MW menghasilkan total 330 MW; tiap unit menggabungkan turbin back-pressure dan beberapa OEC; uap dan brine panas dimanfaatkan; operasi modular mendukung pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas: 3 × 110 MW; tiap unit terdiri atas satu turbin back-pressure dan beberapa OEC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Per blok: turbin uap ~55–65 MW dan OEC ~45–55 MW; η_u,GCCU = (Ẇ_st + ΣẆ_OEC)/Ė_geo,total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemodelan blok GCCU berkapasitas 110 MW bersih, turbin uap back-pressure menghasilkan 60 MW dan memasok uap buangnya ke modul OEC level-1 (32 MW), sementara brine separator menggerakkan modul OEC brine (18 MW), sehingga total daya blok = 60 + 32 + 18 = 110 MW. Jika satu modul OEC 16 MW dimatikan untuk pemeliharaan, daya blok turun menjadi 94 MW. Latihan: hitung persen kontribusi gabungan modul OEC terhadap total daya blok 110 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Model neraca GCCU generik; Sarulla khusus dibahas di Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 10.B dan mengantar kajian Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>GCCU bukan binary murni karena mencakup turbin uap back-pressure.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 9 dan 22; Ormat/Sarulla (2017).</p>

  </details>

  <details>
  <summary><h3>D. Hibridisasi Geotermal-Surya (Geothermal-Solar Hybrid)</h3></summary>

  <p><strong>Catatan:</strong> CSP dipadukan dengan sistem geotermal untuk menambah panas dan daya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung daya tambahan dari pemanasan surya.</p>
  <h4>Poin bahasan</h4>
  <p>ACC kurang efisien saat cuaca panas; surya dapat memanaskan brine atau fluida ORC; efisiensi termal hibrida sekitar 20–25%; perhitungkan lahan kolektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q̇_solar: kalor surya; DNI: radiasi langsung; A_col: luas kolektor; η_col: efisiensi kolektor; η_solar-to-elec: ΔẆ_net/Q̇_solar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q̇_solar = η_col DNI A_col; naikkan suhu masuk turbin T_3 menjadi T_3,hyb; ΔẆ_net = Ẇ_hyb − Ẇ_geo_saja; η_inc = ΔẆ_net/Q̇_solar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PLTP ORC 5 MW mengalami penurunan daya menjadi 4,3 MW pada siang hari terik (suhu udara 35 °C). Kolektor surya parabolik seluas A_col = 12.000 m² pada DNI = 800 W/m² dengan efisiensi kolektor η_col = 0,65 menyumbang kalor Q̇_solar = 0,65 × 0,800 × 12.000 = 6.240 kW_th ke dalam loop ORC untuk menaikkan suhu penguapan dan superheat. Jika daya listrik naik kembali ke 5,45 MW (ΔẆ_net = 1.150 kW), efisiensi konversi kalor surya menjadi listrik adalah η_inc = 1.150 / 6.240 = 18,4%. Latihan: hitung luas kolektor tambahan yang dibutuhkan jika target kenaikan daya pada siang hari adalah 1.500 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PLTS untuk memasok listrik parasitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menangani penurunan kinerja ACC yang dibahas di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Pemanasan brine sebelum separator tanpa pemeriksaan dapat memicu penguapan dini.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 9; J. D. McTigue et al., Hybridizing a Geothermal Power Plant with Concentrating Solar Power, Applied Energy 228 (2018).</p>

  </details>

  <details>
  <summary><h3>E. Integrasi Kogenerasi Panas dan Listrik (Combined Heat and Power / CHP)</h3></summary>

  <p><strong>Catatan:</strong> CHP geotermal menghasilkan listrik dan panas proses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rancang CHP seri atau paralel dan hitung EUF.</p>
  <h4>Poin bahasan</h4>
  <p>Skema seri memakai brine setelah ORC atau flash; skema paralel mengalirkan sebagian fluida langsung ke penukar kalor; panas langsung berefisiensi sekitar 70–90%, listrik 12–18%; evaluasi EUF dan eksergi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EUF = (Ẇ_net + Q̇_heat)/Q̇_geo,masuk; η_ex,CHP = (Ẇ_net + Ė_heat)/Ė_geo,masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q̇_heat = ṁ_brine c_p(T_out,ORC − T_out,heat); EUF = (Ẇ_net + Q̇_heat)/[ṁ_brine c_p(T_geo,in − T_ref)]; Ė_heat = Q̇_heat[1 − T₀/T_lm,heat].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aliran brine 60 kg/s (c_p = 4,25 kJ/kg·K) masuk pada 150 °C ke unit ORC yang mengekstrak panas hingga 85 °C (Q̇_ORC = 60 × 4,25 × 65 = 16.575 kW) dan menghasilkan listrik Ẇ_net = 2.000 kW. Brine keluar ORC bersuhu 85 °C lalu dialirkan ke pabrik pengeringan kopi/teh hingga suhu turun ke 45 °C (Q̇_heat = 60 × 4,25 × 40 = 10.200 kW). Dengan suhu acuan T_ref = 25 °C (Q̇_geo,masuk = 60 × 4,25 × 125 = 31.875 kW), EUF mencapai (2.000 + 10.200) / 31.875 = 38,3% (atau 45,6% jika dihitung terhadap panas yang benar-benar dilepas 26.775 kW, dan efisiensi termal proses gabungan terhadap kalor masuk ORC+heat mencapai 12.200 / 26.775 = 45,6%). Latihan: hitung eksergi panas berguna Ė_heat jika suhu rata-rata pemanasan T_lm,heat = 338 K dan T₀ = 298,15 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi pemanas kota jarak jauh dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup integrasi Bab 10 dan mengantar pemanfaatan langsung Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>EUF saja menyamakan nilai listrik dengan panas suhu rendah tanpa mengukur eksergi.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 9; E. Barbier, Geothermal Energy Technology and Current Status, Renewable & Sustainable Energy Reviews 6 (2002).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sistem Total-Flow, Brine Hipersalin, dan EGS Permukaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada teknologi konversi khusus di permukaan untuk aliran dua fasa langsung, brine berkadar garam ekstrem, dan sistem EGS/sCO₂, tidak membahas rekahan hidraulik bawah permukaan (Buku 09).</p>

  <details>
  <summary><h3>A. Konsep Total-Flow dengan Ekspander Dua Fasa</h3></summary>

  <p><strong>Catatan:</strong> Total-flow mengekspansikan campuran uap-brine tanpa pemisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan kerja total-flow dan flash serta kendala ekspander dua fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh fluida diekspansikan dari tekanan sumur ke kondensor; ekspander meliputi helical screw dan turbin impuls dua fasa; efisiensi aktual sekitar 50–70%, di bawah turbin uap sekitar 85%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>w_total,is = h₁ − h₂s; η_tf = efisiensi total-flow; x₂s = kualitas keluar isentropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada P_cond, x₂s = (s₁ − s_f2)/s_fg2; h₂s = h_f2 + x₂s·h_fg2; w_tf = η_tf(h₁ − h₂s), lalu bandingkan dengan w_single-flash.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cairan jenuh reservoir bersuhu 220 °C (h₁ = 943,6 kJ/kg; s₁ = 2,5178 kJ/kg·K) masuk ke ekspander total-flow dan berekspansi ke kondensor 15 kPa (T_sat = 53,97 °C; h_f2 = 225,9 kJ/kg; h_fg2 = 2.373,1 kJ/kg; s_f2 = 0,7549; s_fg2 = 7,2536). Kualitas isentropik keluar x₂s = (2,5178 − 0,7549) / 7,2536 = 0,2430, sehingga h₂s = 225,9 + 0,2430 × 2.373,1 = 802,6 kJ/kg. Kerja isentropik total = 943,6 − 802,6 = 141,0 kJ/kg. Jika efisiensi ekspander total-flow η_tf = 0,60, maka kerja aktual w_tf = 0,60 × 141,0 = 84,6 kJ/kg, sebanding dengan single-flash yang efisiensi turbinnya 0,80 namun hanya memproses sebagian uap. Latihan: hitung pada efisiensi η_tf berapa mesin total-flow menyamai double-flash (w ≈ 98 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CFD nosel dua fasa supersonik.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif pemisahan Bab 2 dan siklus flash Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai efisiensi turbin uap 85% dapat melebihkan kinerja total-flow.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, (2016), Bab 9; Austin et al., The LLL Geothermal Energy Program Status Report, (1977).</p>

  </details>

  <details>
  <summary><h3>B. Tantangan Konversi Brine Hipersalin (TDS >100.000 ppm)</h3></summary>

  <p><strong>Catatan:</strong> Brine hipersalin mengubah sifat termodinamika dan meningkatkan risiko korosi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung BPE dan dampak salinitas pada entalpi serta siklus flash.</p>
  <h4>Poin bahasan</h4>
  <p>Salinitas dapat mencapai 250.000–300.000 ppm; garam menaikkan densitas dan BPE serta menurunkan c_p; kerak silika-besi dan korosi mengancam peralatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TDS = padatan terlarut; BPE = T_sat,brine(P) − T_sat,air(P); c_p,brine &lt; c_p,air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan NaCl: c_p,brine ≈ c_p,air(1 − 0,85S_sal); suhu brine = T_sat,air(P) + BPE, sehingga fraksi uap berkurang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine hipersalin dengan salinitas 20% berat (200.000 ppm NaCl ekuivalen) mengalami proses flashing di separator pada tekanan 0,5 MPa (T_sat air murni = 151,86 °C). Akibat efek BPE sebesar +4,5 °C, keseimbangan uap-cair terjadi pada suhu brine 156,36 °C, sementara kapasitas panas efektifnya turun ~15% dibanding air murni (c_p ≈ 3,65 kJ/kg·K). Pada suhu masuk 280 °C, entalpi penguapan air murni harus dibagi terhadap energi tersedia brine yang lebih kecil, menurunkan laju produksi uap sekitar 12–16% dibanding sumur air tawar bersuhu sama. Latihan: hitung massa garam padat yang mengalir per detik jika laju alir brine 150 kg/s memiliki TDS 25% berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi litium komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kebutuhan crystallizer-clarifier pada Subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tabel air murni tanpa koreksi BPE dan entalpi garam menghasilkan desain brine yang keliru.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, (2016), Bab 9; Michaelides, Thermodynamic Properties of Geothermal Brines, (1981).</p>

  </details>

  <details>
  <summary><h3>C. Teknologi Crystallizer-Clarifier untuk Pemulihan Uap Tanpa Penyumbatan</h3></summary>

  <p><strong>Catatan:</strong> Crystallizer menumbuhkan kristal silika terkendali sebelum injeksi ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan pemisahan padatan melalui reactor-clarifier dan crystallizer.</p>
  <h4>Poin bahasan</h4>
  <p>Seed slurry memicu silika menempel pada kristal, bukan pipa; clarifier dan filter press memisahkan filter cake; brine jernih diinjeksi untuk mencegah penyumbatan batuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seed slurry = kristal silika resirkulasi; TSS = padatan tersuspensi keluaran (&lt;10–20 ppm); filter cake = ampas silika-besi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δṁ_SiO₂ = ṁ_brine(C_in − S_am(T_out)); kendalikan resirkulasi benih dan TSS sebelum injeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah unit double-flash crystallizer mengolah ṁ_brine = 200 kg/s yang didinginkan dari kadar silika terlarut C_in = 720 ppm menuju kelarutan jenuh S_am = 400 ppm pada suhu keluar 105 °C. Laju massa silika yang mengendap secara terkendali di dalam crystallizer adalah Δṁ_SiO2 = 200 × (720 − 400) × 10⁻⁶ = 0,064 kg/s = 230,4 kg/jam (atau ~5,5 ton padatan per hari). Tanpa crystallizer, 5,5 ton silika per hari ini akan menyumbat pipa dan sumur injeksi. Latihan: hitung tonase padatan tahunan (faktor kapasitas 90%) yang harus dikelola oleh unit filter press.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ekstraksi mineral di permukaan saja; pengelolaan limbah filter cake berada di luar cakupan buku ini (dirujuk ke Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi modifikasi pH Subbab 6.D untuk brine hipersalin Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan resirkulasi benih terlalu dini memicu kerak silika pada dinding.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, (2016), Bab 9; Featherstone et al., Comparison of Crystallizer Reactor Clarifier and pH Mod, (1995).</p>

  </details>

  <details>
  <summary><h3>D. Adaptasi Siklus Konversi Permukaan untuk Enhanced Geothermal Systems (EGS)</h3></summary>

  <p><strong>Catatan:</strong> EGS memakai pembangkit permukaan yang menyesuaikan penurunan suhu produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sesuaikan siklus permukaan, umumnya ORC, terhadap thermal drawdown EGS.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu produksi lazim 150–210 °C; suhu dapat turun 10–30 °C selama 10–20 tahun; ORC menghindari kehilangan air loop tertutup; peralatan harus toleran terhadap kondisi off-design.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT_draw = penurunan suhu produksi; laju injeksi ≈ produksi; off-design = operasi di luar kondisi nominal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_prod,akhir = T_prod,0 − ΔT_draw; hitung daya pada kedua suhu dan sesuaikan sliding pressure atau aliran ORC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek EGS memompa 60 kg/s air bertekanan dengan suhu awal T_prod,0 = 185 °C ke unit ORC (T_inj = 80 °C, c_p = 4,32 kJ/kg·K), menghasilkan Q̇_in,0 = 27.216 kW dan daya bersih ~3,67 MW (η = 13,5%). Setelah 15 tahun, terjadi thermal drawdown sebesar 20 °C sehingga T_prod,akhir = 165 °C. Jika suhu injeksi tetap 80 °C, Q̇_in turun ke 60 × 4,32 × (165 − 80) = 22.032 kW, dan efisiensi siklus turun ke ~11,8%, menurunkan daya bersih menjadi ~2,60 MW (−29,2%). Latihan: tentukan berapa laju alir sirkulasi yang harus dinaikkan jika ingin mempertahankan daya bersih 3,2 MW pada suhu 165 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Stimulasi dan kegempaan EGS dirujuk ke Buku 09 dan 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan EGS permukaan dengan sCO₂ pada Subbab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Flash terbuka dapat membuang sekitar 75% air sirkulasi melalui menara pendingin.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, (2016), Bab 10; Tester et al., The Future of Geothermal Energy, (2006), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Siklus CO₂ Superkritik (sCO₂) pada Sistem Panas Bumi Tertutup</h3></summary>

  <p><strong>Catatan:</strong> sCO₂ dapat menjadi fluida siklus Brayton atau pembawa panas bumi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan Brayton sCO₂ dan ORC pada sumber panas bumi.</p>
  <h4>Poin bahasan</h4>
  <p>Titik kritis CO₂: 31,1 °C dan 7,38 MPa; densitas tinggi mengurangi ukuran mesin dan kerja kompresor; skema meliputi rekuperasi dan recompression; udara tropis &gt;30 °C menyulitkan pendinginan dekat titik kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sCO₂: P &gt; 7,38 MPa dan T &gt; 31,1 °C; r_p = rasio tekanan; T_comp,in = suhu masuk kompresor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>w_net = (h₃ − h₄) − (h₂ − h₁); P₁ ≥ 7,5 MPa dan P₂ = 15–25 MPa; bandingkan BWR dengan ORC pada suhu sumber sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah siklus Brayton sCO₂ beroperasi antara P₁ = 8,0 MPa (kompresor masuk pada 35 °C, h₁ = 315 kJ/kg) dan P₂ = 20,0 MPa (keluar kompresor h₂ = 345 kJ/kg, masuk turbin setelah pemanas geotermal pada 220 °C dengan h₃ = 625 kJ/kg, keluar turbin pada 135 °C dengan h₄ = 550 kJ/kg). Kerja turbin = 625 − 550 = 75 kJ/kg; kerja kompresor = 345 − 315 = 30 kJ/kg; kerja bersih = 45 kJ/kg (BWR = 40%). Jika dipasangkan dengan rekuperator yang memulihkan Δh_rec = 80 kJ/kg dari aliran keluar turbin ke aliran masuk pemanas, kalor masuk eksternal turun dari 280 kJ/kg menjadi 200 kJ/kg, sehingga efisiensi termal naik dari 16,1% (45/280) menjadi 22,5% (45/200), wajar di bawah batas Carnot 37,51%. Latihan: jelaskan mengapa kenaikan suhu udara ambien ke 40 °C menaikkan BWR siklus sCO₂ secara tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada siklus permukaan, bukan sekuestrasi karbon reservoir.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus daya Bab 11 sebelum pemanfaatan termal langsung Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>sCO₂ tidak selalu unggul; di bawah 180 °C dan iklim tropis, ORC dapat lebih efisien.</p>

  <p><strong>Sumber:</strong> Dostál et al., A Supercritical Carbon Dioxide Cycle, (2004), Bab 2–3; Saar et al., CO₂-Plume Geothermal Systems, (2015).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemanfaatan Langsung Panas Bumi dan Diagram Lindal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada rekayasa konversi termal langsung non-listrik (direct use) pada rentang 20–150 °C beserta integrasi bertingkat (cascade), tanpa membahas aspek agronomi atau proses produksi komoditas secara terpisah.</p>

  <details>
  <summary><h3>A. Klasifikasi Suhu Pemanfaatan Langsung pada Diagram Lindal</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pemanfaatan langsung panas bumi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cocokkan suhu proses dengan Diagram Lindal dan fluida sumber.</p>
  <h4>Poin bahasan</h4>
  <p>Lindal (1973): 20 hingga &gt;180 °C; 20–50 °C: kolam, ikan, salju, pompa kalor; 50–100 °C: rumah kaca, distrik, pasteurisasi, pengeringan; 100–150 °C: pengalengan, semen, gula, pendinginan absorpsi; efisiensi global &gt;70–85%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_supply/T_return: suhu pasok/balik; Q̇_th = ṁ·c_p·(T_supply−T_return); LF: faktor beban tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_geo,min ≥ T_proc + 10 °C; ṁ_geo = Q̇_th/[c_p·(T_geo,in−T_geo,out)]; E_th = Q̇_th·8.760·LF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fasilitas pengeringan hasil perkebunan (kopi dan kakao) membutuhkan udara panas 65 °C dengan kapasitas termal Q̇_th = 1.200 kW_th dan faktor beban LF = 0,55. Sumber air panas bumi tersedia pada 90 °C dan dapat didinginkan hingga 55 °C (ΔT = 35 °C; c_p = 4,19 kJ/kg·K). Laju alir geofluida yang dibutuhkan adalah ṁ_geo = 1.200 / (4,19 × 35) = 8,18 kg/s. Konsumsi energi termal tahunan yang digantikan adalah E_th = 1,2 MW_th × 8.760 jam × 0,55 = 5.781,6 MWh_th/tahun (setara penghematan ~615.000 liter solar industri per tahun). Latihan: hitung laju alir geofluida jika sumber panas hanya bersuhu 75 °C dan suhu keluar tetap 55 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pompa kalor sumber &lt;30 °C dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan penukar kalor dan aplikasi Subbab 12.C–12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan alirkan fluida &gt;150 °C langsung ke pengguna suhu rendah.</p>

  <p><strong>Sumber:</strong> Lund & Toth, Direct Utilization of Geothermal Energy (2021); World Bank ESMAP, Direct Utilization (2023).</p>

  </details>

  <details>
  <summary><h3>B. Desain Penukar Kalor Pelat (PHE) untuk Isolasi Fluida Korosif</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemisahan fluida geotermal dari sirkuit pengguna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung luas PHE dengan metode LMTD.</p>
  <h4>Poin bahasan</h4>
  <p>Hindari kontak langsung karena kerak, korosi, H₂S, dan gas beracun; PHE titanium/SS 316L: U 3.000–6.000 W/m²·K, mudah dibersihkan, pendekatan 2–4 °C; DHE alternatif sumur dangkal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U: koefisien perpindahan panas; A_hx: luas pelat; ΔT_lm: beda suhu logaritmik; F ≈ 0,95–1,0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Counter-flow: ΔT₁=T_h,in−T_c,out; ΔT₂=T_h,out−T_c,in; ΔT_lm=(ΔT₁−ΔT₂)/ln(ΔT₁/ΔT₂); A_hx=Q̇/(U·F·ΔT_lm), tambahkan faktor pengotoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PHE titanium aliran berlawanan mengalirkan air panas bumi dari 85 °C ke 50 °C (sisi panas) untuk memanaskan air bersih sirkuit tertutup dari 40 °C ke 78 °C (sisi dingin) dengan beban kalor Q̇ = 1.500 kW = 1.500.000 W. Selisih ujung: ΔT₁ = 85 − 78 = 7 °C dan ΔT₂ = 50 − 40 = 10 °C. Maka ΔT_lm = (10 − 7) / ln(10 / 7) = 3 / 0,3567 = 8,41 °C. Dengan koefisien U bersih-terkoreksi-fouling = 3.500 W/m²·K dan F = 0,98: luas pelat dibutuhkan adalah A_hx = 1.500.000 / (3.500 × 0,98 × 8,41) = 1.500.000 / 28.846 = 52,0 m². Latihan: hitung ulang luas A_hx jika penumpukan kerak menurunkan U menjadi 2.400 W/m²·K.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain &gt;2,5 MPa atau &gt;180 °C tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan antarmuka bagi pemanas distrik dan pengeringan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari baja karbon sulit dibersihkan untuk air kaya silika atau kalsit.</p>

  <p><strong>Sumber:</strong> Lund & Lienau, Geothermal Direct-Use Equipment Overview (1997/2009); Incropera et al., Fundamentals of Heat and Mass Transfer (2017), Bab 11.</p>

  </details>

  <details>
  <summary><h3>C. Sistem Pemanasan Distrik (District Heating) dan Neraca Termal</h3></summary>

  <p><strong>Catatan:</strong> Membahas distribusi panas bumi untuk kawasan pemukiman dan komersial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung kapasitas, rugi panas pipa, dan kebutuhan boiler puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen: penukar kalor pusat, pipa praisolasi, pompa variabel, penukar kalor pelanggan; contoh: Reykjavik dan Paris Basin; geotermal memasok beban dasar, boiler memenuhi puncak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q̇_peak/base: beban puncak/kapasitas dasar; ΔT_dist: beda suhu jaringan; q_loss: rugi panas per meter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_dist=Q̇_dist/(c_p·ΔT_dist); Q̇_loss=2·L·U_pipa·(T_rata−T_tanah); ΔT_pipe=Q̇_loss,pasok/(ṁ_dist·c_p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan pemanas distrik menyuplai Q̇_dist = 4.000 kW pada suhu pasok 80 °C dan balik 50 °C (ΔT_dist = 30 °C, c_p = 4,18 kJ/kg·K), sehingga laju aliran air sirkulasi adalah ṁ_dist = 4.000 / (4,18 × 30) = 31,90 kg/s. Sepanjang jalur pipa utama L = 2.500 m dengan koefisien rugi panas pipa praisolasi 25 W/m (pasok) dan 15 W/m (balik), total rugi panas jaringan adalah Q̇_loss = 2.500 × (25 + 15) = 100.000 W = 100 kW (2,5% dari beban). Penurunan suhu di pipa pasok hanya 62,5 / (31,90 × 4,18) ≈ 0,47 °C. Latihan: hitung efisiensi distribusi jaringan jika beban pelanggan turun ke 25% pada musim panas sementara rugi panas pipa tetap konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kehilangan tekanan pompa pada jaringan bercabang tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Membahas pemanasan kawasan sebelum aplikasi agroindustri Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan rancang sumur untuk memenuhi seluruh beban puncak yang jarang terjadi.</p>

  <p><strong>Sumber:</strong> Harrison et al., Geothermal Heating (1990); World Bank ESMAP, Direct Utilization (2023), Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi Pengeringan Agroindustri dan Proses di Wilayah Tropis</h3></summary>

  <p><strong>Catatan:</strong> Membahas pengeringan komoditas dan proses industri tropis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung penguapan air, aliran udara, dan energi pengering.</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi: pengeringan teh, kopi, kopra, cengkeh, kayu, tembakau; pasteurisasi susu dan sterilisasi media jamur; koil air-ke-udara memberi panas stabil tanpa cuaca atau asap; inisiatif di Kamojang, Lahendong, Ulubelu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ_w: laju penguapan; MC_in/out: kadar air basah; ṁ_udara: aliran massa udara; h_fg,w ≈ 2.400 kJ/kg.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_w=M_in·(MC_in−MC_out)/(100−MC_out); Q̇_dryer=ṁ_w·h_fg,w/(3.600·η_dryer), η=40–60%; ṁ_udara=Q̇_dryer/[c_p,udara·(T_kering−T_amb)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit pengering kopi geotermal memproses M_in = 1.000 kg/jam biji kopi basah dari kadar air awal MC_in = 50% menjadi MC_out = 12% pada suhu udara pengering 60 °C (udara lingkungan 25 °C, c_p,udara = 1,005 kJ/kg·K). Massa air yang diuapkan adalah ṁ_w = 1.000 × (50 − 12) / (100 − 12) = 38.000 / 88 = 431,8 kg_air/jam. Dengan efisiensi termal ruang pengering η_dryer = 0,50 dan h_fg,w = 2.400 kJ/kg, kebutuhan daya termal dari penukar kalor geotermal adalah Q̇_dryer = (431,8 × 2.400) / (3.600 × 0,50) = 575,7 kW_th. Laju alir udara panas yang dibutuhkan adalah ṁ_udara = 575,7 / [1,005 × (60 − 25)] = 16,37 kg/s. Latihan: hitung berapa liter bahan bakar solar yang dihemat per hari (20 jam operasi) bila nilai kalor solar 36.000 kJ/liter pada efisiensi boiler 80%.</p>
  <h4>Batas Cakupan</h4>
  <p>Kinetika kelembapan dan kurva pengeringan tiap varietas tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Diagram Lindal dengan pemanfaatan brine di Subbab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan hitung air menguap dengan basis massa total yang berubah.</p>

  <p><strong>Sumber:</strong> World Bank ESMAP, Direct Utilization (2023), Bab 2; Lund & Toth, Geothermics (2021).</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan Bertingkat (Cascade Utilization) dari Pembangkit Listrik</h3></summary>

  <p><strong>Catatan:</strong> Membahas kaskade panas dari suhu tinggi ke rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rancang kaskade yang memaksimalkan manfaat tanpa mengganggu PLTP.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1 listrik &gt;130 °C; tahap 2 absorpsi/sterilisasi 90–130 °C; tahap 3 pengeringan/pasteurisasi 55–90 °C; tahap 4 rumah kaca/ikan/balneologi 25–55 °C; kendalikan suhu injeksi brine kaya silika; contoh Kawerau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N_tahap: jumlah tingkat; T_k: suhu tahap k; η_sistem,kaskade=Σenergi berguna/E_tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap tahap k=1..N, Q̇_k=ṁ_brine·c_p·(T_k,in−T_k,out); jaga suhu keluar di atas ambang kerak atau gunakan loop tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Brine keluar dari separator PLTP atau unit ORC berkapasitas ṁ_brine = 40 kg/s (c_p = 4,22 kJ/kg·K) bersuhu 125 °C (setelah dipastikan aman secara kimiawi atau dilewatkan ke loop air bersih tertutup). Pada Tahap A (pemanas proses 125 °C ke 90 °C), diekstrak Q̇_A = 40 × 4,22 × 35 = 5.908 kW_th untuk sterilisasi industri. Pada Tahap B (90 °C ke 55 °C), diekstrak Q̇_B = 5.908 kW_th untuk pengeringan produk pertanian. Pada Tahap C (55 °C ke 32 °C), diekstrak Q̇_C = 40 × 4,22 × 23 = 3.882,4 kW_th untuk kolam budidaya perikanan. Total pemanfaatan termal mencapai 15.698,4 kW_th dari satu aliran buangan yang semula langsung diinjeksikan pada 125 °C. Latihan: hitung faktor pemanfaatan energi total jika pembangkit utama menghasilkan 3.500 kW_e dari fluida yang sama (suhu masuk awal 180 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Model bisnis pembagian pendapatan operator dan UMKM tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar suhu &lt;25 °C ke pompa kalor Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan dinginkan brine 125 °C ke 35 °C di lapangan kaya silika tanpa isolasi atau pengolahan.</p>

  <p><strong>Sumber:</strong> Rubio-Maya et al., Cascade Utilization of Low and Medium Enthalpy Geothermal Resources (2015); Lund & Toth, Geothermics (2021).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pompa Kalor Geotermal (Geothermal Heat Pump / GHP)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada termodinamika pompa kalor bersumber tanah/air tanah (GHP), perhitungan COP, konfigurasi penukar panas tanah, dan adaptasinya untuk bangunan tropis, bukan tata cara pemboran geoteknik.</p>

  <details>
  <summary><h3>A. Prinsip Termodinamika dan COP Pompa Kalor Pemanasan vs Pendinginan</h3></summary>

  <p><strong>Catatan:</strong> GHP memindahkan kalor dengan listrik lebih sedikit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung COP pemanasan dan pendinginan.</p>
  <h4>Poin bahasan</h4>
  <p>Tanah 10–150 m bersuhu stabil; katup balik mengubah mode; COP pendinginan umumnya melebihi AC udara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>COP_H=Q̇_H/Ẇ_comp; COP_C=Q̇_L/Ẇ_comp; EER≈3,412 COP_C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemanasan: Q̇_H=Q̇_tanah+Ẇ_comp; COP_H=1+Q̇_tanah/Ẇ_comp. Pendinginan: COP_C=Q̇_L/Ẇ_comp; Carnot: COP_C,max=T_L/(T_H−T_L), suhu dalam K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gedung perkantoran menggunakan sistem GHP untuk pendinginan ruangan dengan beban Q̇_L = 120 kW_th. Suhu refrigeran di evaporator ruang adalah 5 °C (278,15 K), dan panas dibuang ke loop tanah bersuhu kondensasi 32 °C (305,15 K) dibandingkan AC konvensional yang membuang panas ke udara terik pada suhu kondensasi 48 °C (321,15 K). Dengan efisiensi aktual 55% dari Carnot: pada GHP, COP_C,max = 278,15 / (305,15 − 278,15) = 10,30 sehingga COP_C,GHP = 0,55 × 10,30 = 5,67 (daya kompresor Ẇ_comp = 120 / 5,67 = 21,16 kW). Pada AC udara biasa, COP_C,max = 278,15 / (321,15 − 278,15) = 6,47 sehingga COP_C,AC = 0,55 × 6,47 = 3,56 (daya kompresor = 33,71 kW). GHP menghemat 12,55 kW listrik (37,2%). Latihan: hitung total laju panas Q̇_tanah yang dibuang ke dalam tanah oleh GHP tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol katup ekspansi atau pemilihan refrigeran.</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan Bab 12; dasar desain penukar tanah Subbab 13.B–13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>COP 4–5,5 bukan efisiensi di atas 100%; kalor lingkungan ikut dipindahkan.</p>

  <p><strong>Sumber:</strong> Kavanaugh & Rafferty, Geothermal Heating and Cooling (2014), Bab 1–2; Çengel & Boles, Thermodynamics, edisi 9 (2019), Bab 11.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Ground-Coupled Vertikal (Borehole) vs Horizontal</h3></summary>

  <p><strong>Catatan:</strong> Membahas loop tanah tertutup vertikal dan horizontal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan kinerja, lahan, dan biaya kedua konfigurasi.</p>
  <h4>Poin bahasan</h4>
  <p>BHE memakai pipa U HDPE 25–40 mm, sedalam 50–150 m; parit horizontal sedalam 1,2–2,0 m; tanah &gt;10 m minim fluktuasi cuaca.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BHE=penukar kalor lubang bor; R_b=tahanan termal lubang bor; Slinky=pipa spiral dalam parit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan A_lahan dan L_total; jarak parit 1,5–2,0 m; jarak BHE 5–6 m; k_grout≥1,5 W/m·K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bangunan membutuhkan panjang lubang bor vertikal total L_BHE = 600 m (misalnya 6 lubang bor masing-masing sedalam 100 m dengan jarak antar lubang 6 m). Jika disusun dalam kisi 2 × 3 lubang, luas tapak lahan yang dibutuhkan hanya sekitar 12 m × 18 m = 216 m² (dan dapat diletakkan di bawah area parkir). Sebaliknya, sistem horizontal Slinky dengan kebutuhan kapasitas termal setara memerlukan panjang parit ~450 m pada jarak antar parit 2 m, sehingga menyita lahan terbuka seluas ~900 m² yang tidak boleh ditutupi bangunan permanen. Latihan: sebutkan dampak termal bila jarak antar lubang bor vertikal dipersempit menjadi hanya 2 m pada beban pendinginan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode bor atau energy piles struktural.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan loop terbuka di 13.C; panjang dihitung di 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Pasir kering atau grout berpori meningkatkan R_b.</p>

  <p><strong>Sumber:</strong> Kavanaugh & Rafferty, Geothermal Heating and Cooling (2014), Bab 3–4; Spitler, HVAC&R Research 11 (2005).</p>

  </details>

  <details>
  <summary><h3>C. Sistem Groundwater Heat Pump (GWHP) dan Surface-Water</h3></summary>

  <p><strong>Catatan:</strong> Membahas loop terbuka dengan air tanah atau air permukaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Nilai kelayakan GWHP/SWHP, hidraulik, dan sumur injeksi.</p>
  <h4>Poin bahasan</h4>
  <p>GWHP memakai PHE dan mengembalikan air ke akuifer; jarak sumur mencegah thermal breakthrough; SWHP memakai koil terendam atau air danau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ_gw=debit air tanah; ΔT_gw=beda suhu PHE; thermal breakthrough=air buangan mencapai sumur produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q̇_tanah=ṁ_gw c_p ΔT_gw; Ẇ_pompa=ρgQ_volH_total/η_p; tempatkan sumur injeksi di hilir aliran air tanah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem GWHP membutuhkan pelepasan panas ke akuifer sebesar Q̇_tanah = 141,16 kW (dari contoh Subbab 13.A). Jika suhu air tanah naik sebesar ΔT_gw = 6 °C (misalnya dari 26 °C menjadi 32 °C; c_p = 4,18 kJ/kg·K), maka laju alir air tanah yang harus dipompa adalah ṁ_gw = 141,16 / (4,18 × 6) = 5,63 kg/s (≈ 5,63 L/s). Apabila tinggi angkat pemompaan total (head statis + rugi gesekan pipa + PHE) adalah H = 25 m dengan efisiensi pompa-motor 0,65, daya pompa sumur adalah Ẇ_pompa = (1.000 × 9,81 × 0,00563 × 25) / 0,65 = 2.124 W = 2,12 kW, yang masih jauh lebih kecil daripada penghematan daya kompresor 12,55 kW. Latihan: hitung ulang rasio keuntungan bersih jika muka air tanah berada pada kedalaman 90 m (H = 105 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas izin atau regulasi pengambilan air.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi loop tertutup 13.B dan mendasari pemantauan 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang air keluaran, bukan menginjeksikannya kembali, dapat menurunkan muka air tanah.</p>

  <p><strong>Sumber:</strong> Kavanaugh & Rafferty, Geothermal Heating and Cooling (2014), Bab 5–6; Lund et al., IPCC (2011).</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Panjang Lubang Bor Berdasarkan Konduktivitas Termal Tanah</h3></summary>

  <p><strong>Catatan:</strong> Membahas panjang BHE dari TRT dan beban bangunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung panjang BHE dengan persamaan tahanan termal ASHRAE.</p>
  <h4>Poin bahasan</h4>
  <p>TRT mengukur k_s (1,2–3,2 W/m·K) dan T_g; beban meliputi pulsa per jam q_h, bulanan q_m, dan tahunan q_a; analisis 10–25 tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_c=panjang BHE; q_a,q_m,q_h=beban panas; R_b,R_ga,R_gm,R_gh=tahanan termal; T_f=suhu fluida; ΔT_p=penalti interferensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>L_c=[q_aR_ga+q_mR_gm+q_hR_gh+q_hR_b]/[T_f,max−T_g−ΔT_p]. Estimasi awal: 40–70 W/m; cek mode dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu gedung memiliki beban buang panas puncak ke tanah q_h = 140.000 W (140 kW), namun beban rata-rata tahunan terus-menerus hanya q_a = 42.000 W dan bulanan q_m = 70.000 W. Data TRT memberi T_g = 26 °C, tahanan borehole R_b = 0,10 m·K/W, serta tahanan tanah berturut-turut R_ga = 0,040, R_gm = 0,050, dan R_gh = 0,065 m·K/W. Batas suhu fluida rata-rata masuk pompa kalor ditetapkan T_f,max = 38 °C dengan penalti interferensi ΔT_p = 1,5 °C. Pembilang = (42.000 × 0,040) + (70.000 × 0,050) + (140.000 × 0,065) + (140.000 × 0,10) = 1.680 + 3.500 + 9.100 + 14.000 = 28.280 W·m·K/W. Penyebut = 38 − 26 − 1,5 = 10,5 K. Panjang lubang bor dibutuhkan adalah L_c = 28.280 / 10,5 = 2.693 m (misalnya 27 lubang bor @ 100 m). Latihan: hitung ulang L_c jika penggunaan grouting grafit menurunkan R_b menjadi 0,06 m·K/W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi fungsi-g Eskilson untuk kisi tak beraturan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur desain 13.B dan menunjukkan dampak q_a tropis di 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan q_a dan hanya memakai q_h dapat menyebabkan suhu tanah naik tahunan.</p>

  <p><strong>Sumber:</strong> Kavanaugh & Rafferty, Geothermal Heating and Cooling (2014), Bab 4; ASHRAE Handbook—HVAC Applications (2019), Bab Geothermal Energy.</p>

  </details>

  <details>
  <summary><h3>E. Adaptasi GHP pada Bangunan Komersial Tropis dan Sistem Hibrida</h3></summary>

  <p><strong>Catatan:</strong> Membahas ketidakseimbangan panas GHP di iklim tropis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cegah penumpukan panas tanah dengan sistem hibrida atau pemulihan panas.</p>
  <h4>Poin bahasan</h4>
  <p>Pendinginan tropis membuang panas ke tanah sepanjang tahun; suhu tanah dapat naik 3–6 °C dalam 5–10 tahun; desuperheater memanaskan air; menara pendingin dapat memangkas BHE 40–60%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal imbalance=beda kalor buang dan serap tahunan; desuperheater=pemanas air 50–60 °C; hybrid GHP=GHP dengan menara pendingin/dry cooler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>IR=(Q_buang−Q_serap)/Q_buang; stabilkan dengan IR mendekati nol melalui air panas atau menara pendingin; sesuaikan panjang BHE dengan beban yang dialihkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah hotel bintang empat di Jakarta memiliki beban pendinginan tahunan 2.400 MWh_th dengan panas buang ke kondensor ~2.900 MWh_th (tanpa beban pemanasan ruangan, IR = 100%). Jika seluruhnya dibuang ke lubang bor, panjang BHE membengkak dan tanah terus memanas. Dengan memasang unit desuperheater yang mengambil 20% panas buang (580 MWh_th/tahun) untuk pasokan air panas kamar mandi hotel serta menara pendingin bantu (hybrid GHP) yang bekerja pada malam hari untuk memangkas beban puncak dan membuang 50% panas tahunan (1.450 MWh_th), beban panas netto ke tanah turun menjadi hanya 870 MWh_th/tahun, memangkas jumlah lubang bor hingga lebih dari 60%. Latihan: hitung penghematan biaya pemanas air listrik jika 580 MWh_th air panas dipasok oleh desuperheater GHP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelayakan finansial tarif PLN dan biaya bor lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar penolakan panas PLTP Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan terapkan desain iklim seimbang tanpa pembuang panas tambahan di kota tropis.</p>

  <p><strong>Sumber:</strong> Man, Yang & Wang, Applied Energy 87 (2010); Kavanaugh & Rafferty, Geothermal Heating and Cooling (2014), Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Penolakan Panas (Heat Rejection) dan Sistem Pendingin Siklus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada termodinamika penolakan panas di kondensor dan menara pendingin PLTP (basah, kering/ACC, dan hibrida), bukan desain struktural menara beton atau kimia pengolahan air anti-lumut secara mendetail.</p>

  <details>
  <summary><h3>A. Menara Pendingin Basah vs Kondensor Berpendingin Udara (ACC)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan menara basah dan ACC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan prinsip, suhu pendekatan, dan kebutuhan air.</p>
  <h4>Poin bahasan</h4>
  <p>Menara basah membuang panas lewat penguapan dan mendekati T_wb; ACC membuang panas sensibel ke udara dan dibatasi T_db; menara basah umum pada flash/dry steam; ACC cocok untuk ORC di daerah minim air.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_wb = suhu bola basah; T_db = suhu bola kering; approach basah = 4–7 °C; approach ACC = 12–18 °C; ITD = T_cond − T_db.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Basah: T_cw,in = T_wb + approach; T_cond = T_cw,in + ΔT_range + TTD. ACC: T_cond = T_db + ITD. Bandingkan P_cond.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di lokasi dataran tinggi Jawa Barat pada siang hari, kondisi udara ambien memiliki T_db = 26 °C dan kelembapan relatif 70% sehingga T_wb ≈ 21,8 °C. Pada menara pendingin basah dengan Approach = 5 °C, kenaikan suhu air ΔT_range = 10 °C, dan TTD kondensor = 3 °C: suhu kondensasi adalah T_cond = 21,8 + 5 + 10 + 3 = 39,8 °C (P_sat air ≈ 7,3 kPa). Pada ACC dengan ITD = 15 °C: suhu kondensasi fluida kerja adalah T_cond = 26 + 15 = 41 °C, dan jika T_db siang hari melonjak ke 33 °C, T_cond ACC naik ke 48 °C yang menurunkan daya ORC secara signifikan. Latihan: tentukan T_cond sistem basah jika T_wb naik menjadi 24 °C pada kelembapan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendinginan sekali lewat air sungai/laut.</p>
  <h4>Keterkaitan</h4>
  <p>Suhu kondensor memengaruhi daya pada Bab 3, 4, 5, 7, dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ACC untuk flash/dry steam tanpa menilai NCG, saluran vakum, dan korosi.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 5 & 8; J. S. Maulbetsch & M. N. DiFilippo, Cost and Value of Water Use at Combined-Cycle Power Plants, CEC-500-2006-034 (2006).</p>

  </details>

  <details>
  <summary><h3>B. Dampak Suhu Bola Basah dan Bola Kering terhadap Tekanan Kondensor</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji dampak suhu ambien pada daya bersih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penalti daya saat T_wb atau T_db naik.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu pegunungan dapat berubah 16–28 °C harian; P_sat naik eksponensial terhadap T_cond; kenaikan T_cond 10 °C dapat memangkas daya ORC 10–15%; dampaknya lebih besar pada ORC bersuhu rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔẆ_ambien = perubahan daya bersih; sensitivitas termal = (dẆ_net/dT_amb) dalam % per °C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung T_cond dan P_cond pada kondisi dingin/panas; hitung ulang Δh_t; bandingkan perubahan daya bersih flash dan ORC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLTP ORC isopentana beroperasi dengan suhu penguapan T_evap = 110 °C. Pada malam hari (T_db = 18 °C, ITD = 15 °C), T_cond = 33 °C (P_cond = 120 kPa) sehingga rasio tekanan turbin P_evap/P_cond = 900 / 120 = 7,5 dan kerja bersih siklus w_net = 54 kJ/kg. Pada siang hari terik (T_db = 30 °C), T_cond naik ke 45 °C (P_cond = 178 kPa), memangkas rasio tekanan menjadi 900 / 178 = 5,06 dan kerja bersih turun menjadi w_net = 44,5 kJ/kg (−17,6% daya bersih!). Untuk PLTP flash 240 °C, kenaikan T_cond serupa (12 °C) umumnya hanya memangkas daya ~5–7%. Latihan: hitung rasio tekanan jika T_db turun ke 14 °C di dataran tinggi Dieng pada malam hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpanan energi dingin.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kajian hibrida surya Subbab 10.D dan pendinginan Subbab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suhu tahunan rata-rata tanpa profil TMY jam-jaman untuk mengestimasi produksi tahunan.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 8; Moon et al., Geothermics (2014).</p>

  </details>

  <details>
  <summary><h3>C. Konsumsi Daya Parasitik Kipas dan Pompa Sirkulasi</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji beban listrik internal sistem pendingin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya kipas dan pompa pendingin.</p>
  <h4>Poin bahasan</h4>
  <p>Beban mencakup kipas, pompa air sirkulasi, dan pompa kondensat; daya kipas sebanding dengan laju udara pangkat tiga; VFD mengatur kipas saat beban parsial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ẇ_fan = daya kipas; Ẇ_cwp = daya pompa; L/G = rasio massa air/udara; ΔP_air = rugi tekanan sisi udara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ACC: ṁ_udara = Q̇_rej/(c_p,udara·ΔT_udara). Kipas: Ẇ_fan = V̇_udara·ΔP_fan/(η_fan·η_motor). Pompa: Ẇ_cwp = ṁ_cw·g·H_cw/(η_pump·η_motor).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah unit ORC 10 MW_bruto membuang kalor Q̇_rej = 72.000 kW melalui ACC dengan kenaikan suhu udara ΔT_udara = 14 °C (c_p,udara = 1,005 kJ/kg·K; ρ_udara = 1,10 kg/m³). Laju alir massa udara adalah ṁ_udara = 72.000 / (1,005 × 14) = 5.117,3 kg/s, atau laju volume V̇_udara = 5.117,3 / 1,10 = 4.652,1 m³/s. Jika rugi tekanan udara melintasi bundel pipa sirip adalah ΔP_fan = 140 Pa dengan efisiensi gabungan kipas-motor η = 0,62, maka daya kipas ACC adalah Ẇ_fan = (4.652,1 × 140) / 0,62 = 1.050.474 W = 1.050,5 kW (10,5% dari daya bruto!). Latihan: menggunakan hukum kubik kipas (Ẇ ∝ V̇³), hitung daya kipas jika kecepatan kipas diturunkan ke 80% pada malam hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sudu atau gearbox.</p>
  <h4>Keterkaitan</h4>
  <p>Beban pendingin masuk perhitungan daya bersih Bab 4, 7, dan 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Aliran udara berlebih dapat menaikkan daya kipas pangkat tiga dan menurunkan daya bersih.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5 & 8; CTI STD-201 (2017).</p>

  </details>

  <details>
  <summary><h3>D. Kehilangan Air Penguapan pada Menara Pendingin PLTP</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji neraca air menara basah PLTP uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penguapan, drift, blowdown, dan kebutuhan make-up.</p>
  <h4>Poin bahasan</h4>
  <p>Kondensat PLTP flash/dry steam dapat menjadi make-up; penguapan tipikal 70–80% aliran uap turbin; CoC mengatur blowdown.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṁ_evap = penguapan; ṁ_blowdown = pembuangan mineral; ṁ_drift = percikan terbawa udara (&lt;0,005% sirkulasi); CoC = rasio padatan terlarut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_evap ≈ Q̇_rej/h_fg atau 0,00153·ṁ_cw·ΔT_range. ṁ_blowdown = ṁ_evap/(CoC−1). ṁ_makeup = ṁ_evap + ṁ_blowdown + ṁ_drift; bandingkan dengan ṁ_uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLTP single-flash memproses ṁ_uap = 40 kg/s ke kondensor, melepaskan panas Q̇_rej = 84.000 kW ke menara pendingin basah. Laju air sirkulasi adalah ṁ_cw = 2.000 kg/s dengan ΔT_range = 10 °C. Laju penguapan: ṁ_evap ≈ 84.000 / 2.420 = 34,71 kg/s (atau 86,8% dari uap turbin). Jika menara dioperasikan pada CoC = 5, maka ṁ_blowdown = 34,71 / (5 − 1) = 8,68 kg/s. Total air make-up yang dibutuhkan adalah 34,71 + 8,68 = 43,39 kg/s. Karena kondensat turbin hanya 40 kg/s, jika CoC terlalu rendah (5), masih ada defisit 3,39 kg/s; jika CoC dinaikkan ke 8 (ṁ_blowdown = 4,96 kg/s), total make-up turun menjadi 39,67 kg/s sehingga sistem swasembada air tanpa air sungai. Latihan: hitung sisa kondensat yang dapat diinjeksikan kembali pada CoC = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dosis biosida dan bahan kimia air.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait injeksi balik Subbab 4.E dan penghematan air Subbab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kondensat dapat diinjeksi, padahal 70–85% dapat menguap di menara.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 5; SPX, Cooling Tower Fundamentals (2009).</p>

  </details>

  <details>
  <summary><h3>E. Sistem Pendingin Hibrida Basah-Kering untuk Daerah Minim Air</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kompromi kebutuhan air dan kinerja ACC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pendinginan hibrida serta menghitung penghematan air dan pemulihan daya.</p>
  <h4>Poin bahasan</h4>
  <p>Hibrida mencakup menara basah-kering, ACC dengan menara bantu, atau semprotan evaporatif; seksi basah dapat aktif saat T_db &gt;25–30 °C; penghematan air dapat mencapai 70–90% dibanding sistem basah penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>fraksi_hibrida = porsi beban panas seksi basah; water_saving = (ṁ_evap,basah − ṁ_evap,hibrida)/ṁ_evap,basah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan T_db ambang saat ACC gagal menjaga T_cond target; operasikan mode kering di bawah ambang; di atasnya, seksi basah menanggung ΔQ̇_bantu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PLTP ORC 15 MW memiliki beban tolak panas Q̇_rej = 100 MW_th. Jika memakai 100% menara basah sepanjang tahun (8.000 jam), penguapan air adalah ~41 kg/s × 3.600 × 8.000 = 1.180.800 ton air/tahun. Jika memakai sistem hibrida (80% beban tahunan ditolak secara kering oleh ACC, sedangkan sel basah bantu hanya menanggung 40% beban selama 6 jam siang hari atau ~2.190 jam/tahun), maka penguapan tahunan turun menjadi 0,40 × 41 × 3.600 × 2.190 ≈ 129.300 ton/tahun, menghemat 89% air sekaligus menjaga daya listrik siang hari tidak anjlok. Latihan: bandingkan kelayakan sistem deluge/semprot langsung ke sirip ACC menggunakan air sumur mentah vs air kondensat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali otomatis perpindahan mode.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan memasok data eksergi kondensor untuk Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Air berkadar kesadahan atau klorida tinggi dapat mengerakkan dan mengkorosi sirip aluminium ACC.</p>

  <p><strong>Sumber:</strong> Maulbetsch & DiFilippo, Performance, Cost, and Environmental Effects of Saltwater/Hybrid Cooling Towers (2006); DiPippo (2016), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Eksergi dan Optimasi Termoekonomi Sistem Konversi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada metodologi analisis hukum kedua per komponen pembangkit, identifikasi lokasi inefisiensi terbesar, dan optimasi multi-objektif biaya-daya, tidak membahas akuntansi pajak atau struktur pembiayaan proyek.</p>

  <details>
  <summary><h3>A. Formulasi Keseimbangan Eksergi Tiap Komponen Siklus</h3></summary>

  <p><strong>Catatan:</strong> Neraca eksergi komponen PLTP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung kehancuran dan efisiensi eksergi komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Neraca tunak: ΣĖ_in−ΣĖ_out−İ=0; İ=T₀σ̇≥0; kehancuran internal berbeda dari eksergi hilang di buangan; petakan aliran dengan diagram Grassmann.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>İ: kehancuran; Ė_F: bahan bakar; Ė_P: produk; ε=Ė_P/Ė_F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turbin: İ=Ė_in−Ė_out−Ẇ; ε=Ẇ/(Ė_in−Ė_out). Katup: İ=Ė_3−Ė_4−Ė_5. Penukar kalor: İ=ΔĖ_hot−ΔĖ_cold. Pompa: İ=Ẇ−(Ė_out−Ė_in).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin single-flash dengan ṁ_uap = 39,8 kg/s (dari Subbab 4.B), kondisi masuk memiliki e₄ = 789,2 kJ/kg (Ė₄ = 31.410 kW) dan kondisi keluar memiliki e₆ = 205,4 kJ/kg (Ė₆ = 8.175 kW), sementara daya turbin aktual Ẇ_t = 19.480 kW. Kehancuran eksergi di turbin adalah İ_t = 31.410 − 8.175 − 19.480 = 3.755 kW. Efisiensi eksergetik turbin adalah ε_t = 19.480 / (31.410 − 8.175) = 19.480 / 23.235 = 83,84%. Latihan: hitung İ_sep jika fluida masuk separator pada Ė₃ = 48.500 kW dan keluar sebagai uap Ė₄ = 31.410 kW serta brine Ė₅ = 15.800 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya eksergi fisik; bukan kimiawi akibat perubahan komposisi.</p>
  <h4>Keterkaitan</h4>
  <p>Dari eksergi dasar 1.C menuju diagnosis bottleneck 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan samakan eksergi kondensor yang dibuang dengan kehancuran internal.</p>

  <p><strong>Sumber:</strong> Bejan, Tsatsaronis & Moran, Thermal Design and Optimization (1996), Bab 3; Dincer & Rosen, Exergy (2021), Bab 2, 12.</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi Sumber Kehancuran Eksergi Terbesar di Tiap Siklus</h3></summary>

  <p><strong>Catatan:</strong> Distribusi eksergi hilang dan hancur pada berbagai PLTP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan sumber kehancuran terbesar dan prioritas perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Single-flash: brine 25–35%, turbin 12–18%, kondensor 8–12%; double-flash mengurangi brine loss, sehingga turbin dan kondensor dominan; binary ORC didominasi penukar kalor dan brine keluar akibat ΔT; profil menentukan strategi siklus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>y_D,k=İ_k/Ė_geo,masuk: bagian kehancuran eksergi komponen (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung İ_k dan Ė_loss; cek Ė_geo,masuk=Ẇ_net+Σİ_k+ΣĖ_loss+Ẇ_parasitik; hitung y_D,k=100İ_k/Ė_geo,masuk dan urutkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit eksergi pada PLTP single-flash dengan eksergi kepala sumur Ė_geo = 50.000 kW menghasilkan: Ẇ_net = 17.500 kW (η_u = 35,0%), Ẇ_parasitik = 1.500 kW (3,0%), İ_turbin = 4.200 kW (8,4%), İ_kondensor = 5.100 kW (10,2%), İ_pipa+sep = 2.700 kW (5,4%), dan Ė_loss,brine = 19.000 kW (38,0%). Karena brine buang menyumbang 38% eksergi terbuang, memasang flash kedua atau unit bottoming ORC menjadi langkah paling berdampak dibanding menaikkan efisiensi turbin sebesar 1%. Latihan: hitung ulang sisa Ė_loss,brine jika unit bottoming ORC mengekstrak 4.200 kW daya listrik tambahan dari brine tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup SPECO atau matriks biaya aliran.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan efisiensi hukum kedua pada 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan abaikan brine 165 °C demi komponen yang hanya menyumbang 2%.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 4–8; Yari, Renewable Energy 35 (2010).</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi Hukum Kedua (η_II) Antar Sistem Dry Steam, Flash, dan Binary</h3></summary>

  <p><strong>Catatan:</strong> Benchmark efisiensi eksergi PLTP komersial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Nilai kinerja PLTP dengan efisiensi hukum kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Benchmark: dry steam 50–70% (puncak ~65%); double-flash 42–55%; single-flash 30–42%; binary ORC 25–45%; Kalina 35–48%; dry steam unggul karena tak membuang brine panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_II=η_u=Ẇ_net/Ė_masuk: efisiensi eksergi pembangkit (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>e_in=(h_in−h₀)−T₀(s_in−s₀); Ė_masuk=ṁ_total e_in; η_II=Ẇ_net/Ė_masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua pembangkit beroperasi di wilayah sama (T₀ = 298,15 K): Pembangkit A (dry steam, ṁ = 80 kg/s uap 235 °C, e_in = 980 kJ/kg, Ė_in = 78.400 kW) menghasilkan Ẇ_net = 44.000 kW, memberi η_II = 44.000 / 78.400 = 56,1% (masuk rentang wajar dry steam). Pembangkit B (single-flash, ṁ = 250 kg/s air 245 °C, e_in = 247 kJ/kg, Ė_in = 61.750 kW) menghasilkan Ẇ_net = 21.000 kW, memberi η_II = 21.000 / 61.750 = 34,0% (wajar untuk single-flash, dan dapat ditingkatkan ke ~43% bila ditingkatkan ke double-flash). Latihan: evaluasi apakah sebuah PLTP binary bersuhu 140 °C (e_in = 76 kJ/kg, ṁ = 120 kg/s) yang menghasilkan Ẇ_net = 3,2 MW berada pada rentang optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bandingkan dengan T₀ setempat, misalnya 5 °C di Islandia dan 25 °C di Indonesia.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinerja termodinamika dan biaya pada 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan bandingkan η_II binary suhu rendah langsung dengan dry steam.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 4, 11–22; Tester et al., Sustainable Energy (2012), Bab 11.</p>

  </details>

  <details>
  <summary><h3>D. Indikator Biaya Spesifik Energi (LCOE) Berbasis Termodinamika</h3></summary>

  <p><strong>Catatan:</strong> Estimasi biaya listrik dari biaya komponen dan produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hubungkan desain, biaya sumur, dan LCOE.</p>
  <h4>Poin bahasan</h4>
  <p>Sumur menyerap 35–50% biaya lapangan baru; pulau daya meliputi turbin, generator, kondensor, penukar kalor, dan menara pendingin; Z_k=Z_ref(X_k/X_ref)^α, α=0,6–0,8; efisiensi lebih tinggi dapat mengurangi kebutuhan sumur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CRF=i(1+i)^n/[(1+i)^n−1]; LCOE=(CRF·CAPEX+O&M)/E_tahunan; CF=0,85–0,95.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_tahunan=Ẇ_net(MW)×8.760×CF; hitung CRF, lalu LCOE termasuk sumur dan O&M; uji sensitivitas terhadap ΔẆ_%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu PLTP ORC 10 MW_net memiliki biaya sumur dan pipa $18 juta, biaya pembangkit permukaan $22 juta (CAPEX = $40 juta), O&M tahunan $1,4 juta, i = 8% (0,08), n = 25 tahun, dan CF = 0,90. CRF = [0,08 × (1,08)^25] / [(1,08)^25 − 1] = 0,5479 / 5,8485 = 0,09368. Biaya modal teranualisasi = 0,09368 × $40 juta = $3,747 juta/tahun. Total biaya tahunan = $3,747 + $1,40 = $5,147 juta/tahun. Produksi listrik tahunan E_tahunan = 10 × 8.760 × 0,90 = 78.840 MWh. LCOE = $5.147.000 / 78.840 = $65,28/MWh (6,53 sen USD/kWh). Latihan: hitung LCOE baru jika optimasi siklus dengan penambahan biaya pembangkit $2 juta mampu menaikkan Ẇ_net menjadi 11,5 MW tanpa tambahan sumur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pajak, insentif, dan feed-in tariff termasuk cakupan Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Fungsi biaya ini mendukung optimasi multiobjektif 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengecilkan ΔT_pp tanpa menghitung kenaikan luas dan biaya penukar kalor.</p>

  <p><strong>Sumber:</strong> Bejan, Tsatsaronis & Moran, Thermal Design and Optimization (1996), Bab 7–8; Quoilin et al., Energy 36 (2011), 113–122.</p>

  </details>

  <details>
  <summary><h3>E. Optimasi Multi-Objektif antara Daya Bersih dan Luas Perpindahan Panas</h3></summary>

  <p><strong>Catatan:</strong> Front Pareto menyeimbangkan daya dan ukuran penukar kalor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pilih desain seimbang dari daya bersih dan UA/Ẇ_net.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ORC dan siklus hibrida, ΔT_pp dan ITD lebih kecil menaikkan Ẇ_net, tetapi UA meningkat asimtotik; A_total/Ẇ_net menyatakan luas spesifik; titik lutut menandai kompromi ekonomis; NSGA-II dapat mencari solusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>UA_total=Σ(Q̇_HX/ΔT_lm); A_spesifik=A_total/Ẇ_net; front Pareto berisi solusi tak terdominasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Maksimalkan Ẇ_net dan minimalkan A_total terhadap P_evap, T_cond, ΔT_pp; sapu ΔT_pp=2–15 °C; pilih titik lutut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada perancangan unit ORC berkapasitas ~5 MW, pengubahan ΔT_pp evaporator dari 12 °C ke 6 °C menaikkan daya bersih sebesar +420 kW (+8,4%) dengan tambahan luas penukar kalor +650 m² (biaya tambahan ~$260.000, setara $619/kW tambahan — sangat ekonomis). Namun menurunkan ΔT_pp lebih jauh dari 6 °C ke 2 °C hanya menambah daya +180 kW sementara luas penukar kalor melonjak +1.450 m² (biaya tambahan ~$580.000, setara $3.222/kW tambahan). Titik siku Pareto berada di kisaran ΔT_pp = 5–7 °C. Latihan: hitung luas spesifik A_spesifik pada titik ΔT_pp = 6 °C jika luas awal pada 12 °C adalah 1.200 m² untuk daya awal 5.000 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi hasil Pareto, bukan rincian kode NSGA-II.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menyiapkan evaluasi PLTP Indonesia pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan pilih daya maksimum pada ΔT_pp=1 °C bila penukar kalor tak layak.</p>

  <p><strong>Sumber:</strong> Heberle & Brüggemann, Applied Thermal Engineering 30 (2010), 1326–1332; Bejan et al., Thermal Design and Optimization (1996), Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Sistem Dry Steam dan Single-Flash di Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada karakteristik termodinamika sistem konversi (dry steam & single-flash), parameter operasi fluida, dan tantangan teknis lapangan pada PLTP eksisting di Indonesia, bukan aspek sejarah korporasi atau perizinan (Buku 10 & 11).</p>

  <details>
  <summary><h3>A. Analisis Sistem Dry Steam pada PLTP Kamojang (235 MW) dan Darajat (270 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji lapangan dry steam Kamojang dan Darajat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan kapasitas, tekanan turbin, dan konsumsi uap kedua PLTP.</p>
  <h4>Poin bahasan</h4>
  <p>Kamojang 235 MW: 30, 55, 55, 60, 35 MW; Darajat 270 MW: 55, 95, 120 MW; uap 235–245 °C, kepala sumur 10–15 bar abs, NCG &lt;1–1,5% berat; keandalan &gt;90%, tanpa kerak brine silika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SSC 6,8–7,5 kg/kWh; tekanan turbin 6–10 bar abs.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_uap (kg/s) = Ẇ (MW) × 1.000 × SSC / 3.600; uap jenuh 235 °C memiliki eksergi e ≈ 980 kJ/kg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit 3 PLTP Darajat berkapasitas 120 MW beroperasi dengan uap kering pada tekanan masuk turbin ~8–10 bar abs dan konsumsi uap spesifik SSC ≈ 6,9 kg/kWh. Laju alir massa uap yang dibutuhkan ke turbin adalah ṁ_uap = (120.000 × 6,9) / 3.600 = 230 kg/s. Dengan eksergi spesifik uap masuk sekitar 980 kJ/kg, eksergi masuk mencapai Ė_in = 230 × 980 = 225.400 kW, menghasilkan efisiensi pemanfaatan η_u = 120.000 / 225.400 = 53,2%. Latihan: hitung total kebutuhan laju alir uap untuk keseluruhan kapasitas 270 MW di Darajat dengan asumsi SSC rata-rata 7,0 kg/kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Kapasitas merujuk KESDM/operator; variasi musiman tak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan siklus Bab 3 dan dibandingkan dengan Subbab 16.B–16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan anggap mayoritas lapangan Indonesia bertipe dry steam.</p>

  <p><strong>Sumber:</strong> Ditjen EBTKE KESDM, Potensi dan Pemanfaatan Panas Bumi Indonesia (2024); DiPippo, Geothermal Power Plants (2016), Bab 22.</p>

  </details>

  <details>
  <summary><h3>B. Sistem Single-Flash Suhu Tinggi: PLTP Salak (377 MW) dan Wayang Windu (227 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji lapangan single-flash Salak dan Wayang Windu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Uraikan pengumpulan fluida, tekanan separator, dan reinjeksi brine.</p>
  <h4>Poin bahasan</h4>
  <p>Salak 377 MW: 3 × 60 dan 3 × 65,5 MW; reservoir 240–300 °C, separator terpusat atau per klaster; Wayang Windu 227 MW: 117 dan 110 MW, zona transisi dua fasa/tudung uap; brine diinjeksi di tepi reservoir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi Wayang Windu 1.800–2.400 kJ/kg; unit 110–117 MW memakai turbin single-cylinder/double-flow.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kualitas uap Salak x_sep ≈ 20–28%, Wayang Windu 45–80%; ṁ_brine = ṁ_uap · (1 − x_sep) / x_sep.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebuah blok 65,5 MW single-flash di lapangan berkarakteristik Salak dengan tekanan separator 0,65 MPa (h_g = 2.759,6 kJ/kg; h_f = 684,1 kJ/kg) dan SSC turbin ~7,4 kg/kWh, laju alir uap dibutuhkan adalah ṁ_uap = (65.500 × 7,4) / 3.600 = 134,6 kg/s. Jika kualitas uap rata-rata di separator adalah x_sep = 0,26, maka laju massa total fluida dua fasa dari sumur mencapai 134,6 / 0,26 = 517,7 kg/s, dengan aliran brine sisa ke sumur injeksi sebesar 517,7 − 134,6 = 383,1 kg/s. Latihan: hitung ulang ṁ_brine jika lapangan memiliki zona entalpi lebih tinggi dengan x_sep = 0,55 (seperti beberapa sumur Wayang Windu).</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan entalpi sumur akibat rekahan lokal tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan single-flash Bab 4 dan melengkapi Subbab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Wayang Windu bukan dry steam murni karena brine dipisahkan.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 22; Sanyal et al., Reservoir Management of the Awibengkok and Wayang Windu Fields (2015).</p>

  </details>

  <details>
  <summary><h3>C. Operasi Single-Flash di Sumatera dan Sulawesi: PLTP Ulubelu (220 MW) dan Lahendong (120,5 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji Ulubelu dan Lahendong di luar Jawa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Analisis klaster unit dan pemisahan sistem sesuai kimia fluida.</p>
  <h4>Poin bahasan</h4>
  <p>Ulubelu 220 MW: 4 × 55 MW, single-flash, 260–280 °C; Lahendong 120,5 MW: 6 × 20 MW single-flash dan ORC 0,5 MW; klaster Lahendong berbeda pH, sehingga perlu pemisahan pengumpulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modul 20/55 MW menstandarkan desain, konstruksi, dan suku cadang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan ṁ_uap separator klaster pada tekanan header seragam; evaluasi daya ORC dari brine sisa Ulubelu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada PLTP Ulubelu (4 × 55 MW = 220 MW), misalkan tiap unit 55 MW membutuhkan uap ~115 kg/s pada tekanan masuk turbin ~0,6 MPa dengan fraksi uap rata-rata separator x_sep = 0,24. Maka total laju alir dua fasa per unit adalah 115 / 0,24 = 479,2 kg/s, menghasilkan brine sisa sekitar 364,2 kg/s pada suhu ~160 °C per unit (atau ~1.457 kg/s untuk seluruh 4 unit). Jika brine 1.457 kg/s tersebut didinginkan 35 °C di unit bottoming binary dengan efisiensi 11,5% (c_p = 4,32 kJ/kg·K), potensi daya tambahan tanpa pemboran baru mencapai 1.457 × 4,32 × 35 × 0,115 ≈ 25,3 MW. Latihan: hitung kebutuhan laju uap total untuk 6 unit × 20 MW di Lahendong jika SSC rata-rata adalah 8,0 kg/kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Ekspansi dan transmisi listrik termasuk cakupan Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan single-flash lintas wilayah dan pengantar bottoming binary Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan campur brine asam dan netral tanpa uji kompatibilitas kimia.</p>

  <p><strong>Sumber:</strong> PGE, Laporan Keberlanjutan Ulubelu & Lahendong (2024); Ditjen EBTKE KESDM, Sebaran PLTP Indonesia (2024).</p>

  </details>

  <details>
  <summary><h3>D. Dampak NCG Tinggi dan Pengendalian Silika pada PLTP Dieng (60 MW) dan Patuha (55 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji NCG dan silika di Dieng serta Patuha.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Evaluasi ekstraksi gas dan pengelolaan silika pada kedua PLTP.</p>
  <h4>Poin bahasan</h4>
  <p>Dieng: Unit 1 60 MW single-flash dan Small Scale 10 MW; suhu &gt;300 °C meningkatkan risiko kerak silika-sulfida; Patuha: Unit 1 55 MW, NCG 2–3% berat atau lebih; perlu ekstraktor SJE-LRVP dan suhu separator di atas ambang saturasi silika amorf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SJE-LRVP memakai Steam Jet Ejector lalu Liquid-Ring Vacuum Pump.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_NCG = f_NCG · ṁ_uap; bandingkan daya ekuivalen uap SJE dengan listrik LRVP; periksa SSI brine sesuai Subbab 6.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah unit 55 MW menyerap ṁ_uap = 115 kg/s dengan kadar NCG rata-rata 2,5% berat, sehingga sistem vakum harus mengeluarkan ṁ_NCG = 0,025 × 115 = 2,875 kg/s gas dari tekanan kondensor 10 kPa. Jika seluruh tugas dilakukan oleh SJE yang menyedot 2,8 kg uap penggerak per kg NCG, maka konsumsi uapnya adalah 8,05 kg/s (~7% dari seluruh uap pembangkit, setara kehilangan ~3,85 MW listrik). Penggunaan sistem hibrida SJE + LRVP memangkas konsumsi uap ejektor hingga separuhnya dengan kompensasi daya motor LRVP ~0,55 MW, menghasilkan penghematan daya bersih ~1,37 MW. Latihan: hitung SSI di Dieng jika suhu reservoir 310 °C memberi C_SiO2,res = 710 ppm dan separator beroperasi pada 180 °C (x = 0,30; 453,15 K).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembiayaan dan lahan ekspansi tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip NCG Subbab 3.D dan silika Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tekanan separator terlalu rendah di Dieng dapat memicu kerak silika masif.</p>

  <p><strong>Sumber:</strong> Geo Dipa Energi, Laporan Tahunan Dieng & Patuha (2023); Putro et al., Silica Scaling Mitigation Strategy in Dieng (2023).</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran Rekayasa dari Penurunan Tekanan Reservoir pada Lapangan Matang</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji adaptasi PLTP saat tekanan lapangan menurun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rumuskan modifikasi permukaan untuk lapangan matang.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah 15–30 tahun, Kamojang atau Salak dapat mengalami pressure drawdown; tekanan turbin di bawah desain menurunkan efisiensi nosel; opsi: sliding pressure dan modifikasi nosel, unit wellhead tekanan rendah atau ORC, serta optimasi reinjeksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Decline rate lazim 2–4%/tahun tanpa sumur susulan; sliding pressure mengikuti penurunan tekanan sumur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ṁ/ṁ_desain; hukum Stodola: P_in,baru ≈ P_in,desain · (ṁ_baru/ṁ_desain) · √(T_in,baru/T_in,desain); evaluasi daya dan luas nosel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin 55 MW awalnya dirancang untuk P_in,desain = 0,80 MPa (8 bar) dengan ṁ_desain = 105 kg/s. Setelah 20 tahun, laju alir uap yang tersisa dari sumur-sumur eksisting turun menjadi 84 kg/s (80% dari desain). Dengan area nosel turbin tetap (suhu hampir konstan), berdasarkan hukum Stodola tekanan masuk turbin akan merosot secara alami ke P_in,baru ≈ 0,80 × 0,80 = 0,64 MPa (6,4 bar), menurunkan entalpi jatuh turbin sekitar 4% dan menurunkan daya keluaran menjadi ~42,2 MW. Jika sebagian sumur bertekanan lemah (hanya mampu mengalir pada 0,35 MPa) dipisahkan ke header LP atau unit ORC tersendiri, sumur bertekanan tinggi dapat dipertahankan pada header 0,75 MPa. Latihan: hitung tekanan masuk baru bila aliran turun menjadi 70% dari kondisi desain.</p>
  <h4>Batas Cakupan</h4>
  <p>TOUGH2 dan jadwal sumur make-up termasuk Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum sistem Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencekik uap berlebihan dengan governor; gunakan sliding pressure.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants (2016), Bab 7 dan 11; Grant & Bixley, Geothermal Reservoir Engineering (2011), Bab 11.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Sistem Double-Flash, Binary, dan Hibrida di Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada analisis rekayasa sistem konversi non-single-flash (double-flash, GCCU, binary ORC) pada proyek PLTP modern di Indonesia serta peluang pemanfaatan langsungnya.</p>

  <details>
  <summary><h3>A. Analisis Konfigurasi Double-Flash di PLTP Muara Laboh (85 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji PLTP double-flash Muara Laboh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan alasan pemilihan double-flash dan keunggulannya atas single-flash.</p>
  <h4>Poin bahasan</h4>
  <p>Muara Laboh Unit 1 berkapasitas 85 MW sejak 2019; reservoir dominasi air bersuhu 235–260 °C; pemisahan HP-LP menyuplai turbin dual-admission; ekstraksi lebih besar dapat mengurangi kebutuhan sumur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HP dan LP ialah pemisah tekanan tinggi dan flasher tekanan rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 245 °C, h₁ = 1.061,4 kJ/kg dan T_cond = 45,8 °C, aturan sepertiga (5.C) memberi HP ~178 °C (~0,96 MPa) dan LP ~112 °C (~0,15 MPa); hitung x_HP, y_LP, lalu bandingkan daya pada aliran sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan parameter representatif fluida 245 °C (h₁ = 1.061,4 kJ/kg) pada pola double-flash dengan P_HP = 0,8 MPa (T = 170,4 °C; h_f = 721,1; h_fg = 2.048,0) dan P_LP = 0,16 MPa (T = 113,3 °C; h_f = 475,3; h_fg = 2.221,5): x_HP = (1.061,4 − 721,1) / 2.048,0 = 0,1662, dan y_LP = (1 − 0,1662) × (721,1 − 475,3) / 2.221,5 = 0,0923. Total uap HP+LP = 25,85% dari massa sumur, jauh melampaui single-flash pada 0,5 MPa (x = 20,0%). Untuk mencapai 85 MW, penghematan laju alir sumur mencapai ~18–20%. Latihan: periksa kelayakan silika pada 113,3 °C (386,45 K) bila kadar silika awal reservoir adalah 420 ppm (hitung C_brine akhir dan SSI).</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter representatif; data operasi internal tidak diklaim.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5 dan dibandingkan dengan Sarulla pada 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Muara Laboh Unit 1 memakai turbin uap double-flash, bukan siklus biner.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 22; Supreme Energy, Profil PLTP Muara Laboh (2024); Ditjen EBTKE KESDM, Laporan Kinerja Panas Bumi (2024).</p>

  </details>

  <details>
  <summary><h3>B. Sistem Combined Flash-Binary Skala Besar di PLTP Sarulla (330 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji GCCU PLTP Sarulla.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Analisis GCCU 3 × 110 MW dan pengelolaan NCG serta brine.</p>
  <h4>Poin bahasan</h4>
  <p>Sarulla berkapasitas 330 MW melalui SIL-1, NIL-1, NIL-2; GCCU memadukan turbin uap back-pressure dan OEC ORC; sistem memulihkan panas uap dan brine; ACC mengurangi kebutuhan air pendingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SIL dan NIL ialah area Silangkitang dan Namora-I-Langit; GCCU memadukan turbin uap dan modul OEC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan efisiensi GCCU dan single-flash pada NCG sedang-tinggi; hitung penghematan air ACC terhadap menara basah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 blok 110 MW dibangun sebagai turbin uap kondensasi single-flash penuh dengan menara pendingin basah, laju penguapan air di menara pendingin mencapai ~170 kg/s (~5,3 juta ton air/tahun per blok), yang mayoritas berasal dari kondensat uap turbin. Pada arsitektur GCCU 110 MW (turbin uap back-pressure + modul OEC berpendingin udara ACC), hampir seluruh kondensat uap yang keluar dari vaporizer OEC pada ~105 °C tetap berada dalam wujud cair tertutup dan dapat 100% diinjeksikan kembali ke reservoir untuk menjaga tekanan lapangan! Latihan: hitung total massa air kondensat yang berhasil dipertahankan untuk injeksi per tahun pada ketiga blok (330 MW) dengan faktor kapasitas 92%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas investor atau masalah sumur individu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 10.C dan dibandingkan dengan Sorik Marapi pada 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>GCCU tidak selalu lebih murah; keunggulannya besar saat brine melimpah atau NCG moderat-tinggi.</p>

  <p><strong>Sumber:</strong> DiPippo, Geothermal Power Plants, (2016), Bab 22; Ormat, Sarulla Technical Case Study, (2018).</p>

  </details>

  <details>
  <summary><h3>C. Pengembangan Siklus Biner Modular di PLTP Sorik Marapi (200 MW)</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji PLTP modular ORC Sorik Marapi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jelaskan cara pembangunan modular ORC mengurangi risiko investasi awal.</p>
  <h4>Poin bahasan</h4>
  <p>Sorik Marapi mencapai ~200 MW melalui Unit 1–5 pada 2019–2024; modul ORC berkapasitas ~15–25 MW; kapasitas bertahap mengikuti kesiapan sumur; loop tertutup atau injeksi terkendali menghindari emisi NCG bebas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>COD ialah tanggal operasi komersial; modular ORC memasang unit standar paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketersediaan saat satu modul gagal = (N − 1) / N × 100%; untuk blok 45 MW pada η_ORC = 13,5%, Q̇_in = 45 / 0,135 MW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menggerakkan satu blok biner ORC berkapasitas bersih 45 MW pada efisiensi bersih rata-rata 13,5%, laju kalor yang harus dipindahkan dari fluida panas bumi (uap + brine terpisah) ke dalam penukar kalor ORC adalah Q̇_in = 45.000 / 0,135 = 333.333 kW_th (333,3 MW_th). Jika blok tersebut terdiri atas 3 modul OEC identik @ 15 MW, penghentian 1 modul untuk inspeksi berkala hanya mengurangi kapasitas blok menjadi 30 MW (66,7% tetap online) dibandingkan turbin tunggal 45 MW yang turun menjadi 0 MW. Latihan: hitung total kalor yang dilepas ke atmosfer melalui kondensor ACC pada blok 45 MW tersebut (Q̇_rej = Q̇_in − Ẇ_net).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis siklus dan termodinamika konversi; K3 dan ketenagakerjaan berada di luar cakupan buku ini (dirujuk ke Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan siklus biner Bab 7–8 dan membuka bahasan bottoming pada 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>ORC tidak terbatas pada skala kecil; Sorik Marapi mencapai kapasitas ratusan MW.</p>

  <p><strong>Sumber:</strong> Putriyana et al., Binary Power Plant Potential in Indonesia, (2022); DiPippo, Geothermal Power Plants, (2016), Bab 9.</p>

  </details>

  <details>
  <summary><h3>D. Potensi Unit Bottoming Binary pada Brine Buang PLTP Eksisting di Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji bottoming binary tanpa sumur produksi baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Saring PLTP single-flash Indonesia yang prospektif untuk ORC bottoming.</p>
  <h4>Poin bahasan</h4>
  <p>Prioritaskan brine 150–185 °C di Salak, Ulubelu, Lahendong, Karaha, Lumut Balai, dan Rantau Dedap; Lahendong memiliki percontohan binary 500 kW; batas silika menuntut penukar kalor mudah dibersihkan dan mungkin modifikasi pH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensi bottoming ialah daya bersih dari pendinginan brine hingga T_min,SiO2 tanpa sumur baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan T_min,SiO2 agar SSI ≤ 1,0 (atau ≤ 1,1 dengan perlakuan); ΔT_aman = T_sep − T_min,SiO2; Ẇ_pot = ṁ_brine · c_p · ΔT_aman · η_ORC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PLTP single-flash 55 MW membuang ṁ_brine = 320 kg/s pada T_sep = 165 °C (c_p = 4,34 kJ/kg·K) dengan kadar silika C_brine = 610 ppm. Berdasarkan kelarutan silika amorf Fournier & Rowe, kadar 610 ppm mencapai kejenuhan (SSI = 1,0) pada suhu T_min,SiO2 ≈ 148 °C (421 K). Tanpa pengolahan kimia, ΔT_aman hanya 165 − 148 = 17 °C, menghasilkan Q̇ = 320 × 4,34 × 17 = 23.609 kW_th dan daya ORC hanya ~2,36 MW (η = 10%). Namun jika modifikasi pH menurunkan batas aman ke 115 °C (ΔT = 50 °C), kalor tersedia melonjak ke 69.440 kW_th dan daya bottoming ORC mencapai ~8,33 MW (η = 12%). Latihan: hitung potensi penambahan daya jika 50% dari ~3.500 kg/s brine panas PLTP single-flash Indonesia dapat didinginkan sebesar 35 °C dengan η_ORC = 11,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan PPA berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 10.A dan Bab 6 dengan PLTP Indonesia.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan asumsikan brine dapat didinginkan hingga 70 °C tanpa memperhitungkan silika.</p>

  <p><strong>Sumber:</strong> Putriyana et al., Binary Power Plant Potential in Indonesia, (2022); DiPippo, Geothermal Power Plants, (2016), Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Peluang Pemanfaatan Langsung dan Cascade di Sektor Agroindustri Nusantara</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pemanfaatan langsung panas bumi untuk agroindustri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Petakan komoditas lokal, kebutuhan suhu, dan skema penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Jawa Barat cocok untuk teh dan kopi; Dieng untuk kentang dan jamur; Sumatera untuk kopi dan kayu manis; Sulawesi Utara untuk kopra, cengkeh, dan gula aren; sumber &lt;140 °C berpeluang mengeringkan hasil laut atau menggerakkan pendingin absorpsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Agro-geothermal cluster mengolah hasil tani dekat sumur; solar-equivalent saving ialah BBM atau LPG yang tergantikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengeringan memerlukan 50–90 °C dan sterilisasi atau absorpsi 95–120 °C; gunakan loop air bersih dan PHE (12.B), lalu hitung penghematan bahan bakar tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koperasi kopi di sekitar WKP Jawa Barat atau Sumatera mengeringkan 500 ton kopi gelondong per musim (memerlukan penguapan ~220 ton air). Dengan pengering konvensional berbahan bakar gas LPG atau solar (efisiensi 55%), dibutuhkan energi masukan sekitar (220.000 × 2.400) / 0,55 = 960 GJ_th (setara ~26.700 liter solar atau ~21 ton LPG). Memanfaatkan panas sisa air hangat dari penukar kalor isolasi PHE pada suhu 75 °C (diambil dari aliran kaskade atau sumur dangkal suhu sedang) menggantikan seluruh konsumsi bahan bakar fosil tersebut dan menghilangkan risiko asap pada cita rasa biji kopi. Latihan: hitung pengurangan emisi CO₂ tahunan dari penghematan 26.700 liter solar tersebut (faktor emisi solar ≈ 2,68 kg CO₂/liter).</p>
  <h4>Batas Cakupan</h4>
  <p>Termodinamika dan neraca energi proses agroindustri saja; perizinan berada di luar cakupan buku ini (dirujuk ke Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Diagram Lindal Bab 12 dan mengantar sintesis Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan alirkan uap mentah mengandung H₂S langsung ke pengering pangan.</p>

  <p><strong>Sumber:</strong> World Bank ESMAP, Direct Utilization of Geothermal Resources (2023); Ditjen EBTKE KESDM, Pemanfaatan Langsung Panas Bumi Indonesia (2024).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Metodologi Pemilihan Teknologi Konversi dan Evaluasi Keberlanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada kerangka pengambilan keputusan pemilihan siklus konversi, jejak karbon/air/lahan siklus hidup, keberlanjutan injeksi balik, dan prospek teknologi masa depan, bukan penyusunan dokumen AMDAL formal (Buku 11).</p>

  <details>
  <summary><h3>A. Matriks Keputusan Pemilihan Siklus Berdasarkan Suhu, NCG, dan Silika</h3></summary>

  <p><strong>Catatan:</strong> Memilih arsitektur konversi dari data uji sumur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Gunakan matriks multi-kriteria untuk memilih teknologi konversi.</p>
  <h4>Poin bahasan</h4>
  <p>Input: fasa, T_res, h_res, NCG, silika/TDS, air pendingin, suhu ambien; uap kering, NCG &lt;3%: dry steam; cair 90–175 °C: ORC; cair &gt;180 °C, SSI rendah: double-flash; silika tinggi atau NCG &gt;3–5%: single-flash/GCCU.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan memberi skor terbobot; cut-off NCG ~3–5% berat uap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T &lt;175 °C, dominan cair: ORC/Kalina; T ≥180 °C: hitung SSI tahap kedua. Jika SSI &gt;1,1, gugurkan double-flash murni; bandingkan single-flash/GCCU dan penalti ekstraksi NCG.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lapangan uji X memiliki data: dominasi cair T_res = 225 °C (h₁ = 967 kJ/kg), kadar NCG dalam uap mencapai 4,5% berat, silika reservoir 390 ppm, dan lokasi berada di pulau kering dengan suhu udara siang 32 °C. Meski T_res &gt; 180 °C, kadar NCG 4,5% akan membebani turbin flash kondensasi secara berat (&gt;12% daya/uap tersedot ekstraktor gas), sementara air untuk make-up juga terbatas. Matriks keputusan mengarahkan Lapangan X ke siklus Binary ORC berpendingin udara (atau turbin back-pressure + OEC dengan kondensat 100% diinjeksikan dan NCG diinjeksi ulang/dikelola tertutup). Latihan: tentukan pilihan teknologi terbaik untuk Lapangan Y bersuhu 255 °C, dominasi cair, NCG 0,6%, dan silika awal 410 ppm.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup rekayasa konversi; cadangan terbukti dirujuk ke Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknologi konversi Bab 3–11 dan 14–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memilih teknologi tanpa mencocokkan kimia fluida dan suhu ambien.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 4–9; S. K. Sanyal, Cost of Geothermal Power and Factors that Affect It, Proceedings Stanford Geothermal Workshop (2004).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Jejak Karbon Siklus Hidup (Life-Cycle GHG) Antar Sistem</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan emisi siklus hidup PLTP dan pembangkit fosil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung emisi operasional NCG dalam g CO₂-eq/kWh.</p>
  <h4>Poin bahasan</h4>
  <p>Flash/dry steam melepas CO₂; rerata global ~122 g CO₂/kWh (15–500); biner tertutup hampir tanpa emisi operasi; pembanding: batu bara ~820–1.000 dan gas ~450–490 g CO₂/kWh; CarbFix menangkap dan menginjeksikan NCG.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EF_op: emisi operasi (g CO₂/kWh); LCA: emisi siklus hidup; NCG_CO2: fraksi CO₂ dalam NCG.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ṁ_CO₂=ṁ_uap·f_NCG·f_CO₂; EF_op=(ṁ_CO₂ [kg/s]×3.600×1.000)/Ẇ_net [kW]. Tambahkan emisi konstruksi/pemboran ~15–35 g CO₂-eq/kWh untuk LCA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLTP single-flash menghasilkan Ẇ_net = 50.000 kW dengan laju uap ṁ_uap = 105 kg/s (SSC = 7,56 kg/kWh). Kadar NCG uap adalah 1,2% berat, dan 92% dari massa NCG tersebut berupa CO₂. Laju pelepasan CO₂ adalah ṁ_CO2 = 105 × 0,012 × 0,92 = 1,1592 kg/s. Intensitas emisi operasionalnya adalah EF_op = (1,1592 × 3.600.000) / 50.000 = 83,46 g CO₂/kWh. Dengan tambahan emisi konstruksi ~25 g/kWh, total LCA-nya adalah ~108,5 g CO₂-eq/kWh (hanya sekitar seperdelapan emisi PLTU batu bara). Jika lapangan tersebut memakai siklus biner loop tertutup penuh (brine + gas diinjeksikan 100%), EF_op turun mendekati 0 g/kWh. Latihan: hitung EF_op jika kadar NCG mencapai 4,0% berat pada SSC yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Kredit karbon dan inventarisasi GRK dirujuk ke Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan NCG Subbab 3.D dan 16.D dengan dampak lingkungan.</p>
  <h4>Kesalahan umum</h4>
  <p>PLTP flash tidak otomatis beremisi nol; ukur CO₂ alami fluida reservoir.</p>

  <p><strong>Sumber:</strong> IPCC, SRREN, Bab 4 (2011); Fridriksson et al., World Bank ESMAP (2016).</p>

  </details>

  <details>
  <summary><h3>C. Kebutuhan Lahan dan Konsumsi Air Spesifik (m³/MWh) Tiap Teknologi</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan penggunaan lahan dan air sistem geotermal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan air spesifik dan intensitas lahan berbagai sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Lahan geotermal ~1–8 m²/MWh per tahun; flash basah memakai kondensat, hampir tanpa air tawar eksternal; binary ACC memakai air eksternal nol; penguapan siklus basah ~2–3 m³/MWh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WUE_ext: air tawar (m³/MWh); WUE_geo: fluida reservoir menguap; LUI: lahan (m²/MW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V̇_evap=ṁ_evap×3.600/ρ_air; WUE_geo=V̇_evap/Ẇ_net; WUE_ext=max(0,V̇_makeup−V̇_kondensat)/Ẇ_net.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Subbab 14.D, PLTP single-flash dengan daya bersih ~20 MW menguapkan ṁ_evap = 34,71 kg/s air kondensat di menara pendingin (0 kg/s air sungai eksternal). Kehilangan fluida geotermal melalui penguapan menara adalah V̇_evap = (34,71 × 3,600) / 1.000 = 124,96 m³/jam, sehingga WUE_geo = 124,96 / 20 = 6,25 m³/MWh (sementara konsumsi air tawar eksternal WUE_ext = 0 m³/MWh). Sebaliknya, pada siklus biner ORC 20 MW dengan ACC, baik WUE_ext maupun WUE_geo bernilai 0 m³/MWh karena 100% brine tetap berada dalam loop tertutup menuju sumur injeksi. Latihan: hitung total volume air reservoir yang hilang dalam 1 tahun (CF = 90%) pada kasus single-flash 20 MW tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung air sementara untuk pemboran sumur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi jejak karbon 18.B dan kebijakan injeksi balik 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan samakan uap menara pendingin dengan air tawar yang diambil dari sungai.</p>

  <p><strong>Sumber:</strong> Clark et al., Water Use in Geothermal Power Plants (2011); DiPippo (2016), Bab 5, 8.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi Desain Siklus dengan Strategi Injeksi Balik Berkelanjutan</h3></summary>

  <p><strong>Catatan:</strong> Menilai dampak desain siklus terhadap kesehatan reservoir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Nilai pengaruh suhu injeksi pada tekanan dan pendinginan dini reservoir.</p>
  <h4>Poin bahasan</h4>
  <p>Brine lebih dingin dapat menaikkan daya dan membantu termosifon, tetapi berisiko mendinginkan sumur produksi; jaga suhu injeksi di atas ambang polimerisasi silika; pemulihan massa 100% memperlambat penurunan tekanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_mass_return=ṁ_inj/ṁ_prod; T_inj: suhu injeksi; injectivity index: aliran per kenaikan tekanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f_mass_return: flash basah ~70–85%, biner ORC/GCCU ACC 100%; pastikan T_inj memenuhi SSI dan P_inj tidak melebihi tekanan rekah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah reservoir mendistribusikan laju produksi ṁ_prod = 200 kg/s. Jika dibangun sebagai double-flash dengan menara pendingin basah (total fraksi uap 28%, di mana 80% uapnya menguap di menara pendingin), laju injeksi kembali hanya 200 × (1 − 0,28 × 0,80) = 155,2 kg/s (f_mass_return = 77,6%; defisit massa reservoir = 44,8 kg/s atau ~1,4 juta ton/tahun). Jika dibangun sebagai binary ORC atau GCCU berpendingin ACC, seluruh 200 kg/s (100%) dikembalikan ke formasi, menjaga dukungan tekanan hidraulik reservoir dan memperpanjang umur produktif lapangan. Latihan: hitung defisit massa reservoir selama 25 tahun (CF = 90%) pada skema double-flash basah tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tracer test dan lokasi sumur injeksi dirujuk ke Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi brine 4.E dan neraca air 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan optimalkan daya tahun pertama tanpa memodelkan defisit injeksi hingga tahun ke-10–25.</p>

  <p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 6 & 22; S. Arnórsson, Isotopic and Chemical Techniques in Geothermal Exploration, Development and Use, IAEA (2000), Bab 13.</p>

  </details>

  <details>
  <summary><h3>E. Peta Jalan Inovasi Siklus Konversi Geotermal Masa Depan</h3></summary>

  <p><strong>Catatan:</strong> Meninjau inovasi konversi panas bumi dan fleksibilitas jaringan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kenali tren teknologi dan relevansinya bagi Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Fluida superkritik &gt;374 °C dan &gt;22 MPa berpotensi memberi daya 5–10 kali per sumur; inovasi lain: CLGS tertutup, ekstraksi litium/silika dari brine, serta operasi fleksibel dan penyimpanan panas bawah tanah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis air: 373,95 °C, 22,06 MPa; CLGS: sistem geotermal loop tertutup; DLE: ekstraksi litium langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sumur konvensional ~5 MW pada 250 °C dengan potensi superkritik ~30–50 MW, h &gt;3.000 kJ/kg; evaluasi ORC sebelum DLE pada 60–90 °C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada skema ko-produksi biner-mineral, brine bertekanan dari sumur bersuhu 175 °C (100 kg/s) terlebih dahulu masuk ke evaporator ORC untuk didinginkan hingga 85 °C dan menghasilkan ~5,2 MW_e listrik bersih. Suhu keluar ORC 85 °C tersebut tepat berada pada jendela suhu operasi optimum kolom adsorpsi Direct Lithium Extraction (DLE) sebelum brine dikembalikan ke sumur injeksi. Sinergi ini mengubah biaya pemrosesan brine menjadi sumber pendapatan ganda (listrik + mineral baterai) sekaligus menanggung biaya pengendalian kerak. Latihan: identifikasi tantangan material pipa permukaan yang timbul jika fluida sumur bersuhu 420 °C dan tekanan 25 MPa mengandung gas asam HCl.</p>
  <h4>Batas Cakupan</h4>
  <p>Superhot dan CLGS komersial skala penuh masih tahap demonstrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 08; terkait eksplorasi Buku 09, turbin Buku 10, dan kebijakan Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan anggap PLTP hanya cocok sebagai baseload; ORC dan bypass dapat membantu penyeimbangan jaringan.</p>

  <p><strong>Sumber:</strong> IEA Geothermal, Annual Report (2023/2024); Tester et al., MIT (2006); NREL GeoVision (2019).</p>

  </details>

</details>
