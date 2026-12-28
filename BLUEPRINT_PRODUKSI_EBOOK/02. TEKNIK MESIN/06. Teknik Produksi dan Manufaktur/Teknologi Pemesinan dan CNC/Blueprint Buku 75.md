<h1>Kecepatan, Pemakanan, dan Umur Alat: Taylor dan Temannya</h1>
<h2>Daftar Bab Buku 75</h2>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN &nbsp;|&nbsp; <strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur &nbsp;|&nbsp; <strong>Rumpun:</strong> Teknologi Pemesinan dan CNC &nbsp;|&nbsp; <strong>Identitas:</strong> Blueprint Buku 75.md</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas parameter pemotongan utama (kecepatan potong <em>v<sub>c</sub></em>, pemakanan <em>f</em>, dan kedalaman potong <em>a<sub>p</sub></em>/<em>a<sub>e</sub></em>), laju pelepasan material (MRR), daya dan torsi spindel, suhu pemotongan, mekanisme keausan pahat serta kriteria ISO 3685/ISO 8688, persamaan umur pahat Taylor klasik dan diperluas, keandalan statistik Weibull, kekasaran permukaan teoritis dan aktual (<em>R<sub>a</sub></em>, <em>R<sub>z</sub></em>, <em>R<sub>t</sub></em>), integritas permukaan dan getaran chatter, strategi fluida pendingin (dry, MQL, flood, HPC, kriogenik) beserta K3, panduan parameter per kelompok material ISO P–M–K–N–S–H, aplikasi frais/bor/alur termasuk penipisan geram radial, model ekonomi Gilbert (biaya minimum, produksi maksimum, rentang Hi-E), optimasi berbasis kendala, implementasi CNC (G96/G97/G98/G99, wear offset, tool life counter), dan pemecahan masalah lantai produksi. Materi mesin konvensional berada di Buku 73, fisika gaya pemotongan ortogonal/Merchant berada di Buku 74, metalurgi material pahat (HSS, karbida P/M/K, cermet, keramik, cBN, PCD) berada di Buku 76, dan pemesinan berkecepatan tinggi/trochoidal berada di Buku 77.</p>
<p><strong>Ringkasan Daftar Bab:</strong> Bab 1: Peta Parameter Pemotongan dan Kinerja Pemesinan; Bab 2: Suhu Pemotongan dan Beban Termal Pahat; Bab 3: Mekanisme Keausan Pahat dan Kriteria Akhir Umur; Bab 4: Persamaan Umur Pahat Taylor (VTⁿ = C); Bab 5: Prosedur Uji Umur Pahat Standar (ISO 3685 dan ISO 8688); Bab 6: Persamaan Taylor Diperluas dan Efek Feed serta Depth of Cut; Bab 7: Distribusi Statistik Umur Pahat dan Keandalan Produksi; Bab 8: Kekasaran Permukaan Teoritis dan Pengaruh Pemakanan; Bab 9: Integritas Permukaan, Getaran, dan Batas Finishing; Bab 10: Pengaruh Fluida Pendingin (Coolant) terhadap Umur Pahat; Bab 11: Pendinginan Lanjutan, Pemotongan Kering, dan Aspek K3; Bab 12: Parameter Pemotongan untuk Baja, Aluminium, dan Besi Tuang; Bab 13: Aplikasi Parameter pada Frais, Bor, dan Operasi Khusus; Bab 14: Ekonomi Pemesinan: Model Biaya Minimum dan Produksi Maksimum; Bab 15: Sensitivitas Ekonomi, Kapasitas Batch, dan Perhitungan Siklus; Bab 16: Optimasi Sederhana Berbasis Kendala (Constrained Optimization); Bab 17: Implementasi Parameter pada Mesin CNC dan Lembar Proses; Bab 18: Troubleshooting Cepat Parameter di Lantai Produksi; Bab 19: Studi Kasus Terpadu Optimasi Parameter Produksi; Bab 20: Sintesis, Tren Digital, dan Jembatan ke Buku Berikutnya.</p>

<details>
<summary><h2>Bab 1: Peta Parameter Pemotongan dan Kinerja Pemesinan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan tiga parameter utama pemesinan—kecepatan potong, pemakanan, dan kedalaman potong—serta hubungannya terhadap laju pelepasan material, daya mesin, dan umur pahat.</p>
  <details>
  <summary><h3>A. Hierarki tiga variabel pemotongan: v_c, f, dan a_p</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan peran relatif ketiga parameter dalam mengendalikan suhu, gaya, dan umur pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan sensitivitas ketiga variabel pemotongan terhadap umur pahat dan produktivitas [S-1].</p>
  <h4>Poin bahasan</h4><p>Definisi kecepatan potong v_c (m/min), pemakanan f_n (mm/rev) atau f_z (mm/tooth), dan kedalaman potong aksial a_p serta radial a_e (mm). Urutan pengaruh terhadap suhu dan umur pahat: v_c paling dominan, diikuti f, lalu a_p [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>v_c = kecepatan potong (m/min); n = putaran spindel (rpm); D = diameter benda kerja atau pahat efektif D_cap (mm); f_n = gerak makan per putaran (mm/rev); f_z = gerak makan per mata potong (mm/tooth); a_p = kedalaman potong aksial (mm); a_e = lebar potong radial (mm) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembubutan: v_c = π × D × n / 1000 dan n = 1000 × v_c / (π × D). Frais: v_f = f_z × n × Z_eff. Urutan tuas optimasi: kurangi v_c jika pahat cepat aus; naikkan a_p atau f untuk memangkas waktu siklus jika daya dan kekakuan mencukupi [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros baja berdiameter D = 80 mm dibubut dengan v_c = 200 m/min. Hitung putaran spindel: n = (1000 × 200) / (π × 80) = 200.000 / 251,33 ≈ 796 rpm [S-4]. Latihan: Hitung v_c aktual bila spindel dibatasi n = 600 rpm pada D = 100 mm (jawaban: v_c ≈ 188,5 m/min).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kinematika parameter dasar; mekanika gaya potong ortogonal dan lingkaran Merchant tetap menjadi ranah Buku 74.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan dasar mesin konvensional pada Buku 73 dan fisika pemotongan pada Buku 74 menuju analisis Taylor di Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan putaran spindel n (rpm) dengan kecepatan potong v_c (m/min) tanpa memperhitungkan diameter benda kerja.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan potong efektif pada permukaan miring dan pahat bulat</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus v_c ketika diameter kontak berbeda dari diameter nominal pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter potong efektif D_cap dan putaran spindel yang benar pada pahat ball-nose atau chamfer [S-4].</p>
  <h4>Poin bahasan</h4><p>Konsep effective cutting diameter (D_cap) pada kedalaman potong dangkal; risiko kecepatan potong nol di pusat pahat ball-nose; kompensasi sudut tilt atau offset kontak [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>D_c = diameter nominal pahat (mm); R = D_c / 2 = jari-jari bola (mm); a_p = kedalaman potong aksial (mm); D_cap = diameter efektif pada ketinggian potong (mm) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk end mill ball-nose berjari-jari R pada kedalaman a_p (dengan a_p kurang dari R): D_cap = 2 × sqrt(R² − (R − a_p)²). Putaran spindel dihitung memakai D_cap, bukan D_c [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: End mill ball-nose D_c = 12 mm (R = 6 mm) memotong dengan a_p = 1 mm. D_cap = 2 × sqrt(36 − 25) = 2 × 3,317 = 6,63 mm. Jika target v_c = 150 m/min, maka n = 1000 × 150 / (π × 6,63) ≈ 7.202 rpm (bukan 3.979 rpm) [S-4]. Latihan: Hitung D_cap untuk R = 10 mm dan a_p = 2 mm (jawaban: 12,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman lintasan 5-sumbu CAM penuh; fokus pada koreksi v_c akibat geometri kontak lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penetapan parameter frais profil pada Bab 13 dan optimasi CNC pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai diameter nominal D_c pada pemakanan dangkal ball-nose sehingga kecepatan potong aktual turun hampir setengahnya.</p>
  </details>
  <details>
  <summary><h3>C. Laju pelepasan material (MRR) pada pembubutan dan frais</h3></summary>
  <p><strong>Catatan:</strong> Mengukur produktivitas volumetrik Q dari kombinasi parameter potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju pelepasan material Q (cm³/min) serta waktu pemesinan dasar T_c untuk bubut dan frais [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Hubungan linier Q terhadap v_c, a_p, dan f pada pembubutan; hubungan Q terhadap a_p, a_e, dan v_f pada frais; arti kapasitas volumetrik sebagai indikator produktivitas pengasaran [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Q = laju pelepasan material (cm³/min); v_f = gerak makan meja (mm/min); l_m = panjang lintasan pemotongan (mm); T_c = waktu potong (min) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembubutan: Q = v_c × a_p × f_n (dengan v_c dalam m/min, a_p dan f_n dalam mm, menghasilkan cm³/min). Frais: Q = (a_p × a_e × v_f) / 1000. Waktu potong: T_c = l_m / v_f [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais muka baja memakai a_p = 3 mm, a_e = 60 mm, Z_eff = 5, f_z = 0,15 mm/tooth, n = 800 rpm. v_f = 0,15 × 800 × 5 = 600 mm/min. Q = (3 × 60 × 600) / 1000 = 108 cm³/min [S-4]. Latihan: Pada pembubutan dengan v_c = 180 m/min, a_p = 2,5 mm, f_n = 0,25 mm/rev, hitung Q (jawaban: 112,5 cm³/min).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan waktu pasang-lepas benda kerja (t_h) atau gerak cepat (rapid traverse), yang dihitung di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter dasar Subbab 1.A dengan perhitungan daya spindel pada Subbab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 1000 pada rumus frais sehingga hasil Q meleset tiga orde besaran dalam cm³/min.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan daya potong bersih dan torsi spindel</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi agar kombinasi parameter produktif tidak melampaui batas daya atau torsi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya potong bersih P_c, daya motor P_m, dan torsi M_c menggunakan gaya potong spesifik k_c [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengaruh gaya potong spesifik material k_c (N/mm²), efisiensi transmisi mekanis mesin η_mt, dan perbedaan batas daya konstan versus batas torsi konstan pada putaran rendah [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>k_c = gaya potong spesifik (N/mm²); P_c = daya potong bersih (kW); P_m = daya motor (kW); η_mt = efisiensi mesin (0,75–0,85); M_c = torsi potong (N·m) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>P_c = (a_e × a_p × v_f × k_c) / (60 × 10^6) untuk frais, atau P_c = (Q × k_c) / 60.000 (kW). Daya motor: P_m = P_c / η_mt. Torsi: M_c = (30.000 × P_c) / (π × n) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operasi frais dengan Q = 108 cm³/min memotong baja berkekuatan k_c = 2.000 N/mm² dan η_mt = 0,80. P_c = (108 × 2000) / 60.000 = 3,60 kW; P_m = 3,60 / 0,80 = 4,50 kW. Pada n = 800 rpm, M_c = (30.000 × 3,60) / (π × 800) ≈ 43,0 N·m [S-4]. Latihan: Hitung P_c jika Q = 150 cm³/min dan k_c = 1.800 N/mm² (jawaban: 4,50 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva daya-torsi spesifik satu merek motor spindel; perhitungan memakai nilai efisiensi tipikal.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas kendala keras (constraint) dalam optimasi parameter pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan torsi M_c saat membubut atau memfrais diameter besar pada rpm rendah sehingga spindel mogok meski daya cukup.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 75 terhadap peta disiplin pemesinan CNC</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas cakupan tegas agar buku tidak tumpang tindih dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara Buku 73, 74, 75, 76, dan 77 dalam rumpun Teknologi Pemesinan dan CNC [S-1].</p>
  <h4>Poin bahasan</h4><p>Pembagian fokus: Buku 73 (mesin konvensional), Buku 74 (fisika pemotongan dan gaya Merchant), Buku 75 (parameter, Taylor, umur pahat, kekasaran, coolant, optimasi Gilbert), Buku 76 (material pahat HSS–PCD), Buku 77 (HSM/trochoidal).</p>
  <h4>Definisi &amp; notasi</h4><p>T = umur pahat (min); C, n = konstanta Taylor; VB_B = keausan sisi seragam (mm); R_a = kekasaran rata-rata aritmetik (µm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur baca buku: fondasi parameter (Bab 1) → keausan dan suhu (Bab 2–3) → hukum Taylor dan perubahannya (Bab 4–7) → kekasaran permukaan (Bab 8–9) → coolant dan material benda kerja (Bab 10–13) → optimasi ekonomi dan CNC (Bab 14–20).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus batas: Ketika membahas eksponen n pada HSS vs karbida di Bab 4, buku hanya menyebut nilai tipikal n tanpa menguraikan metalurgi pelapisan CVD/PVD (ranah Buku 76) [S-5]. Latihan: Kelompokkan tiga pertanyaan teknik—perhitungan torsi frais, pemilihan grade keramik Si₃N₄, dan lintasan trochoidal—ke buku yang tepat (jawaban: Buku 75, 76, 77).</p>
  <h4>Batas Cakupan</h4><p>Seluruh rincian sintesis material pahat superkeras dan strategi lintasan dinamis HSM berada di luar cakupan Buku 75.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai peta navigasi seluruh 20 bab sekaligus jembatan dari Bab 1 ke analisis suhu pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengulang derivasi lingkaran gaya Merchant dari Buku 74 atau sifat metalurgi karbida dari Buku 76 secara panjang lebar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Suhu Pemotongan dan Beban Termal Pahat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pembangkitan panas pada zona geser dan antarmuka pahat–geram serta cara suhu mengendalikan umur pahat.</p>
  <details>
  <summary><h3>A. Tiga zona pembangkitan panas pada pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi zona geser primer, gesekan sekunder, dan keausan flank.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi proporsi energi panas pada zona primer, sekunder, dan tersier serta ke mana panas tersebut terbuang [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Deformasi geser plastis di zona primer (sekitar 60–70% energi), gesekan rake di zona sekunder (sekitar 20–30%), dan gesekan flank di zona tersier. Distribusi aliran panas: geram membawa 60–80%, benda kerja 10–20%, pahat 5–10% pada kecepatan tinggi [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_max = suhu maksimum antarmuka pahat–geram (°C); P_c = daya potong (W); v_c = kecepatan potong (m/s); R_p = fraksi panas menuju geram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi mekanis: hampir seluruh daya potong diubah menjadi kalor Q_total ≈ P_c = F_c × v_c. Peningkatan v_c menaikkan proporsi panas yang terbawa geram karena waktu kontak singkat [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daya potong P_c = 3.000 W menghasilkan 3.000 J/s kalor. Jika 75% terbawa geram, 15% masuk benda kerja, dan 10% masuk pahat, maka beban panas pahat adalah 300 W [S-1]. Latihan: Hitung laju kalor masuk benda kerja pada P_c = 4.200 W bila fraksinya 12% (jawaban: 504 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan simulasi elemen hingga (FEM) termomekanis 3D; fokus pada neraca energi analitis sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyambung kebutuhan daya pada Bab 1.D dengan korelasi suhu Cook/Trigger-Chao pada Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua panas masuk ke pahat sehingga efek pendinginan dan sifat termal geram diabaikan.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi empiris suhu potong terhadap v_c, f, dan a_p</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa kecepatan potong menaikkan suhu jauh lebih tajam dari kedalaman potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan suhu pemotongan relatif memakai eksponen empiris v_c, f, dan a_p [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Model empiris eksponensial suhu antarmuka T_c = K × v_c^α × f^β × a_p^γ dengan tipikal α ≈ 0,4–0,5, β ≈ 0,2–0,25, dan γ ≈ 0,05–0,1 [S-1]. Implikasi termal terhadap pelunakan pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = suhu rata-rata antarmuka pahat–geram (°C); K = konstanta pasangan material pahat–benda kerja; α, β, γ = eksponen sensitivitas suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio suhu: T_2 / T_1 = (v_c2 / v_c1)^α × (f_2 / f_1)^β × (a_p2 / a_p1)^γ. Gunakan model ini untuk membandingkan efek menggandakan v_c dibanding menggandakan a_p [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika α = 0,45 dan γ = 0,08, menggandakan v_c menaikkan suhu dengan faktor 2^0,45 ≈ 1,366 (+36,6%), sedangkan menggandakan a_p hanya 2^0,08 ≈ 1,057 (+5,7%). Jika T_1 = 600 °C, menggandakan v_c mengangkat suhu menjadi ≈ 820 °C [S-1]. Latihan: Hitung kenaikan suhu relatif jika f digandakan dengan β = 0,22 (jawaban: 2^0,22 ≈ 1,165 atau +16,5%).</p>
  <h4>Batas Cakupan</h4><p>Koefisien α, β, γ bergantung pasangan material dan tidak berlaku ketika terjadi transformasi fasa atau BUE parah.</p>
  <h4>Keterkaitan</h4><p>Memberikan dasar fisik bagi bentuk eksponensial persamaan umur pahat Taylor di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan v_c saat mengejar MRR padahal kenaikan a_p memberi tambahan MRR serupa dengan kenaikan suhu jauh lebih kecil.</p>
  </details>
  <details>
  <summary><h3>C. Konduktivitas termal benda kerja dan penumpukan panas lokal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku termal aluminium, baja karbon, baja tahan karat, dan superalloy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko akumulasi suhu pada antarmuka berdasarkan konduktivitas termal material benda kerja [S-2].</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal k tinggi pada aluminium (≈ 150–230 W/m·K) membuang panas cepat; konduktivitas rendah pada baja tahan karat austenitik (≈ 15 W/m·K) dan paduan titanium (≈ 7 W/m·K) mengurung panas di ujung pahat [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>k = konduktivitas termal (W/m·K); c_p = kalor jenis (J/kg·K); ρ = massa jenis (kg/m³); α_th = k / (ρ × c_p) = difusivitas termal (m²/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan angka termal relatif: semakin kecil k dan difusivitas termal benda kerja, semakin rendah v_c yang aman agar T_max tidak melampaui suhu pelunakan pahat [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ti-6Al-4V (k ≈ 6,7 W/m·K) memiliki konduktivitas kurang dari 1/20 aluminium 6061 (k ≈ 167 W/m·K), sehingga panas menumpuk tajam di tepi potong dan membatasi v_c karbida di kisaran 40–70 m/min dibanding lebih dari 300 m/min pada aluminium [S-2]. Latihan: Hitung difusivitas termal baja karbon jika k = 50 W/m·K, ρ = 7.850 kg/m³, c_p = 470 J/kg·K (jawaban: ≈ 1,36 × 10⁻⁵ m²/s).</p>
  <h4>Batas Cakupan</h4><p>Nilai k dan c_p berubah terhadap suhu; perbandingan menggunakan nilai acuan suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pemilihan parameter per keluarga material di Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Memakai parameter v_c baja karbon untuk baja tahan karat austenitik sehingga terjadi keausan kawah dan retak termal dini.</p>
  </details>
  <details>
  <summary><h3>D. Metode pengukuran suhu potong: termokopel dan inframerah</h3></summary>
  <p><strong>Catatan:</strong> Memilih instrumen ukur suhu yang realistis antara uji laboratorium dan lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan keterbatasan termokopel pahat–benda kerja, termokopel tertanam, serta kamera termal IR [S-1].</p>
  <h4>Poin bahasan</h4><p>Prinsip Seebeck pada tool-work thermocouple; penyisipan termokopel mikro pada insert; emisivitas permukaan pada pirometer/kamera IR; interferensi geram dan kabut coolant [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ε = emisivitas permukaan (0–1); E = tegangan termolistrik (mV); S_ab = koefisien Seebeck pasangan material (µV/°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi termokopel: T = T_ref + E / S_ab (untuk rentang linier) atau kurva polinomial. Pengukuran IR wajib menyetel nilai ε permukaan baja teroksidasi (≈ 0,7–0,9) versus mengilap (≈ 0,1–0,3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal termokopel terkalibrasi menunjukkan E = 9,2 mV dengan sensitivitas rata-rata S_ab = 12 µV/°C di atas suhu referensi 25 °C. Suhu antarmuka: T = 25 + (9.200 / 12) ≈ 792 °C [S-1]. Latihan: Jelaskan mengapa pembacaan kamera IR pada geram mengilap kerap lebih rendah dari suhu nyata (jawaban: emisivitas permukaan mengilap rendah sehingga refleksi lingkungan mendominasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol keselamatan laser pirometer atau rancangan akuisisi data DAQ berfrekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengujian laboratorium umur pahat ISO 3685 di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu dengan kamera IR tanpa kalibrasi emisivitas atau tanpa membersihkan semprotan coolant yang menutupi garis pandang.</p>
  </details>
  <details>
  <summary><h3>E. Kejutan termal (thermal shock) pada pemotongan terputus</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis siklus pemanasan–pendinginan cepat pada operasi frais dan pembubutan berinterupsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah retak sisir (thermal cracking) akibat fluktuasi suhu siklik pada mata potong frais [S-2].</p>
  <h4>Poin bahasan</h4><p>Siklus masuk-keluar mata potong frais; gradien tegangan tarik saat permukaan panas disiram coolant dingin; strategi pemotongan kering atau udara bertekanan untuk karbida bersalut pada baja [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT = selisih suhu puncak dan lembah per putaran (°C); E_t = modulus elastisitas pahat (GPa); α_CTE = koefisien ekspansi termal (1/°C); σ_th ≈ E_t × α_CTE × ΔT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan ΔT permukaan: hindari semprotan flood coolant terputus-putus pada frais baja dengan karbida. Bila coolant wajib, pastikan aliran penuh kontinu atau ganti ke udara/MQL [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frais muka baja dengan kecepatan tinggi, tepi potong memanas ke 750 °C saat masuk benda kerja dan turun cepat saat disiram emulsi 30 °C (ΔT ≈ 720 °C), memicu retak sejajar-tegak lurus tepi potong (*comb cracks*). Beralih ke udara bertekanan mengurangi kejutan pendinginan tajam [S-2]. Latihan: Sebutkan dua tanda visual thermal crack dibanding mechanical chipping (jawaban: retakan teratur tegak lurus tepi potong seperti gigi sisir).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji aspek beban termal; pemilihan komposisi sub-mikron karbida dibahas di Buku 76.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke klasifikasi mekanisme keausan pada Bab 3 serta pemilihan coolant di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membanjiri operasi frais kering karbida berkecepatan tinggi dengan coolant berdebit rendah yang justru memperparah thermal shock.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Mekanisme Keausan Pahat dan Kriteria Akhir Umur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan bentuk kerusakan pahat secara sistematis dan menetapkan ambang akhir umur pahat sesuai standar ISO 3685.</p>
  <details>
  <summary><h3>A. Tiga tahap kurva keausan sisi (VB terhadap waktu)</h3></summary>
  <p><strong>Catatan:</strong> Membaca dinamika keausan awal, keausan stabil, dan keausan akseleratif pada uji umur pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan zona break-in, steady-state, dan rapid failure pada grafik VB vs t [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Tahap I (initial/break-in wear) dengan laju tinggi sesaat karena ketajaman tepi mikro; Tahap II (steady-state) bergradien konstan untuk prediksi Taylor; Tahap III (accelerated wear) menuju patah mendadak [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>VB = lebar pita keausan sisi (mm); t = waktu pemotongan efektif (min); dVB/dt = laju keausan sisi (mm/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prediksi umur pahat linier pada Tahap II: T ≈ T_1 + (VB_kritis − VB_1) / (dVB/dt). Hentikan produksi sebelum kurva membelok naik ke Tahap III [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji bubut baja, VB mencapai 0,08 mm di t = 2 min dan 0,20 mm di t = 14 min (Tahap II). Laju keausan dVB/dt = (0,20 − 0,08) / (14 − 2) = 0,01 mm/min. Untuk batas VB_B = 0,30 mm, sisa waktu ≈ (0,30 − 0,20) / 0,01 = 10 min (umur total ≈ 24 min) [S-3]. Latihan: Hitung laju keausan jika VB naik dari 0,05 mm (t = 1 min) ke 0,23 mm (t = 19 min) (jawaban: 0,01 mm/min).</p>
  <h4>Batas Cakupan</h4><p>Asumsi linier hanya sah pada Tahap II dan tidak berlaku ketika terjadi chipping acak.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pengukuran terstandar ISO 3685 pada Subbab 3.B dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menunggu hingga pahat berbunyi keras atau patah (Tahap III) sebelum mengindeks insert, sehingga benda kerja rusak.</p>
  </details>
  <details>
  <summary><h3>B. Keausan sisi (flank wear), kawah (crater), dan takik (notch)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali morfologi tiga pola keausan utama dan penyebab dominannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme abrasi, difusi, dan oksidasi yang menghasilkan VB, KT, dan VB_N [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Flank wear (VB_B seragam, VB_Bmax maksimum) akibat abrasi karbida keras benda kerja; crater wear (KT, KM) akibat difusi suhu tinggi pada bidang rake; notch wear (VB_N) di garis kedalaman potong akibat oksidasi dan lapisan pengerasan kerja [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>VB_B = lebar rata-rata pita keausan sisi (mm); VB_Bmax = lebar maksimum lokal (mm); KT = kedalaman kawah (mm); VB_N = panjang takik pada garis kedalaman potong (mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang akhir umur ISO 3685 untuk karbida/HSS/keramik pada pembubutan baja: VB_B = 0,30 mm jika keausan seragam, atau VB_Bmax = 0,60 mm jika tidak seragam/takik; kriteria kawah KT = 0,06 + 0,3 × f (mm) [S-3][S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembubutan dengan pemakanan f = 0,25 mm/rev, ambang kawah ISO 3685 adalah KT = 0,06 + 0,3 × 0,25 = 0,135 mm [S-3]. Latihan: Tentukan ambang VB_B dan VB_Bmax bila keausan sisi membentuk alur tidak rata di zona kedalaman potong (jawaban: VB_Bmax = 0,60 mm).</p>
  <h4>Batas Cakupan</h4><p>Kriteria ISO 3685 ditujukan bagi pahat bubut mata tunggal; operasi frais mengacu pada ISO 8688 dengan geometri gigi jamak [S-3].</p>
  <h4>Keterkaitan</h4><p>Mendasari tabel keputusan diagnosis masalah pada Subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan batas VB_B = 0,30 mm dengan VB_Bmax = 0,60 mm saat mencatat akhir umur pahat di eksperimen.</p>
  </details>
  <details>
  <summary><h3>C. Built-up edge (BUE) pada kecepatan potong rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penempelan material benda kerja ulet pada tepi potong dan dampaknya pada kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pembentukan BUE dengan suhu/v_c rendah serta merumuskan cara menghilangkannya [S-2].</p>
  <h4>Poin bahasan</h4><p>Mekanisme adhesi mikro pada baja karbon rendah dan aluminium lunak; siklus tumbuh-lepas BUE yang menggores permukaan akhir dan membawa fragmen karbida; jendela kecepatan kritis di mana BUE menghilang [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>BUE = tepi bangun (built-up edge); γ = sudut rake (°); v_c = kecepatan potong (m/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan pencegahan berurutan: naikkan v_c melewati zona adhesi, gunakan insert berpelapis licin dengan sudut rake positif, dan perbaiki pelumasan coolant [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan baja lunak ST37 pada v_c = 60 m/min menghasilkan permukaan kusam dan robek mikro karena BUE. Menaikkan v_c ke 160 m/min meningkatkan suhu geser sehingga adhesi putus dan permukaan berubah mengilap [S-2]. Latihan: Sebutkan dua akibat buruk BUE saat terlepas mendadak (jawaban: kekasaran permukaan memburuk dan terjadi micro-chipping pada tepi potong).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji mekanisme kimia pelapis TiN/DLC secara mendalam (ranah Buku 76).</p>
  <h4>Keterkaitan</h4><p>Langsung berkaitan dengan penyimpangan kekasaran permukaan aktual terhadap rumus teoritis di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan v_c saat permukaan tampak kasar akibat BUE—langkah ini justru memperbesar pembentukan BUE.</p>
  </details>
  <details>
  <summary><h3>D. Deformasi plastis, retak termal, dan patah tepi (chipping)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan mekanis/termal mendadak dari keausan bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis akar penyebab deformasi plastis, thermal cracking, dan chipping berdasarkan bentuk patahan [S-2].</p>
  <h4>Poin bahasan</h4><p>Deformasi plastis tepi potong (ujung melengkung ke bawah karena suhu dan tekanan tinggi); retak termal sejajar tegak lurus tepi potong; chipping atau patah getas akibat benturan, getaran, atau runout spindel [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT = siklus suhu (°C); F_c = gaya potong utama (N); a_p = kedalaman potong (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan: bila tepi meleleh/melengkung → turunkan v_c dan f; bila retak sisir → stabilkan aliran coolant; bila tepi rompal → kurangi f, perkuat kekakuan cekam, atau perbesar radius ujung [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert karbida membulat dan turun posisinya 0,15 mm di area hidung setelah 4 menit membubut baja paduan keras pada v_c = 280 m/min. Pola ini menunjukkan deformasi plastis termal, bukan abrasi, sehingga solusi utamanya adalah menurunkan v_c menjadi 180–210 m/min [S-2]. Latihan: Diagnosis penyebab bila insert frais patah pada 10 detik pertama tanpa keausan flank (jawaban: beban kejut mekanis, chipping, atau overhang terlalu panjang).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji ketangguhan retak K_Ic material pahat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta kerusakan untuk pemilihan koreksi parameter pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan patah getas awal dengan umur pahat normal dalam regresi persamaan Taylor.</p>
  </details>
  <details>
  <summary><h3>E. Matriks diagnosis cepat kegagalan pahat di bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur keputusan terstruktur bagi operator dan insinyur proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tindakan korektif prioritas pertama berdasarkan gejala keausan utama [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Pemetaan gejala → penyebab dominan → tuas koreksi primer (v_c, f, a_p, coolant, kekakuan). Contoh prioritas untuk 6 pola kerusakan ISO 3685.</p>
  <h4>Definisi &amp; notasi</h4><p>VB_B, VB_N, KT, BUE, TP (thermal plastic deformation), FC (fracture/chipping).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit 3-menit: (1) periksa keausan dengan kaca pembesar minimal 10× sesuai ISO 3685 [S-3]; (2) klasifikasikan mode dominan; (3) ubah satu variabel terlebih dahulu agar efeknya terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan 10× pada insert bubut menunjukkan VB_N = 0,65 mm tepat di batas a_p = 2,0 mm, sementara VB_B di tengah tepi hanya 0,18 mm. Diagnosis: notch wear akibat oksidasi/kulit kerja keras. Koreksi: variasikan kedalaman potong (ramping/pass bertingkat) atau pakai sudut masuk κ_r lebih kecil [S-3]. Latihan: Susun urutan koreksi jika ditemukan crater wear dalam (jawaban: turunkan v_c, kurangi f, pertimbangkan pelapisan tahan difusi pada Buku 76).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup koreksi parameter proses dan setup; rekomendasi ganti grade kimia dirujuk ke Buku 76.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca memasuki model matematis umur pahat Taylor di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengubah v_c, f, dan coolant sekaligus sehingga akar keberhasilan atau kegagalan tidak dapat dilacak.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Persamaan Umur Pahat Taylor (VTⁿ = C)</h2></summary>
<p><strong>Catatan:</strong> Bab inti ini membahas sejarah, formulasi, arti fisis konstanta C dan eksponen n, serta teknik linearisasi logaritmik.</p>
  <details>
  <summary><h3>A. Formulasi klasik Taylor dan makna fisis konstanta C serta n</h3></summary>
  <p><strong>Catatan:</strong> Memahami hukum pangkat empiris yang menjadi tulang punggung rekayasa pemesinan modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur pahat T atau kecepatan potong v_c menggunakan persamaan VTⁿ = C dan menafsirkan C serta n [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Persamaan F. W. Taylor (1907): v_c × Tⁿ = C. Arti fisis C: kecepatan potong (m/min) yang menghasilkan umur pahat tepat T = 1 menit. Arti fisis n: kemiringan log-log yang mencerminkan ketahanan panas/aus material pahat [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>v_c = kecepatan potong (m/min); T = umur pahat (min); n = eksponen Taylor (tanpa dimensi); C = konstanta Taylor (m/min pada T = 1 min) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>T = (C / v_c)^(1/n) dan v_c = C / Tⁿ. Rasio sensitivitas: T_2 / T_1 = (v_c1 / v_c2)^(1/n) [S-1][S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pahat karbida memiliki n = 0,25 dan C = 350 m/min. Pada v_c = 200 m/min, umur pahat T = (350 / 200)^(1/0,25) = 1,75^4 ≈ 9,38 min. Bila v_c diturunkan 20% ke 160 m/min, T = (350 / 160)^4 ≈ 22,9 min (naik 2,44 kali!) [S-1]. Latihan: Hitung v_c yang memberi T = 45 min jika n = 0,25 dan C = 350 (jawaban: 350 / 45^0,25 ≈ 135,2 m/min).</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat di dalam rentang kecepatan eksperimen; tidak sah diekstrapolasi ke zona BUE sangat rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar eksperimen regresi pada Subbab 4.C dan optimasi ekonomi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi pangkat n menjadi v_c^n × T = C sehingga hasil perhitungan T melenceng jauh.</p>
  </details>
  <details>
  <summary><h3>B. Rentang nilai tipikal eksponen n dan konstanta C</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sensitivitas umur pahat HSS, karbida, keramik, dan cBN terhadap perubahan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan perbedaan nilai n antara HSS (0,10–0,15), karbida (0,20–0,40), dan keramik/cBN (0,40–0,60) [S-5].</p>
  <h4>Poin bahasan</h4><p>Mengapa pahat dengan n kecil sangat sensitif terhadap kenaikan kecil v_c; perbandingan tipikal C saat membubut baja karbon menengah vs baja paduan [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>n = eksponen Taylor; HSS = high-speed steel; cBN = cubic boron nitride [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sensitivitas kenaikan v_c sebesar 10% (faktor 1,1): faktor umur pahat = (1 / 1,1)^(1/n). Bandingkan untuk n = 0,125 (HSS) versus n = 0,25 (karbida) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan v_c +10% pada HSS (n = 0,125) menurunkan umur pahat menjadi 0,909^8 ≈ 46,7% (hilang 53%). Pada karbida (n = 0,25), umur turun ke 0,909^4 ≈ 68,3% (hilang 32%). Pada keramik (n = 0,50), umur hanya turun ke 0,909^2 ≈ 82,6% [S-5]. Latihan: Hitung persentase umur pahat tersisa bila v_c naik 25% pada pahat n = 0,25 (jawaban: (1/1,25)^4 = 41,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mikrostruktur sinterisasi atau pelapisan PVD/CVD yang menjadi cakupan Buku 76.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemilihan parameter realistis per material pada Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Menghafal satu angka C tunggal untuk semua kondisi pemakanan dan kedalaman potong tanpa catatan kondisi uji.</p>
  </details>
  <details>
  <summary><h3>C. Linearisasi log-log dan penentuan C, n dari dua titik uji</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hubungan pangkat Taylor menjadi garis lurus agar parameter dapat dihitung dengan mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai n dan C dari dua pasang data uji (v_c1, T_1) dan (v_c2, T_2) menggunakan logaritma [S-1].</p>
  <h4>Poin bahasan</h4><p>Transformasi ln(v_c) = ln(C) − n × ln(T); interpretasi grafik log-log dengan sumbu T horizontal dan sumbu v_c vertikal; pengecekan kewajaran kemiringan garis [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>ln = logaritma natural; log₁₀ = logaritma basis 10 (memberi nilai n yang sama).</p>
  <h4>Rumus &amp; prosedur</h4><p>n = ln(v_c1 / v_c2) / ln(T_2 / T_1). Setelah n diperoleh, hitung C = v_c1 × T_1ⁿ (atau rata-rata dari kedua titik uji) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji bubut memberi T_1 = 60 min pada v_c1 = 120 m/min dan T_2 = 10 min pada v_c2 = 185 m/min. n = ln(120/185) / ln(10/60) = (−0,4329) / (−1,7918) ≈ 0,242. C = 120 × 60^0,242 ≈ 120 × 2,693 ≈ 323 m/min [S-1]. Latihan: Hitung n dan C dari (v_c1 = 100, T_1 = 50) dan (v_c2 = 150, T_2 = 10) (jawaban: n ≈ 0,252, C ≈ 268 m/min).</p>
  <h4>Batas Cakupan</h4><p>Dua titik uji rentan terhadap noise acak; pengujian validasi ISO 3685 menyarankan lebih banyak titik dan replikasi [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju regresi kuadrat terkecil multi-titik di Subbab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda negatif saat membagi ln(v_c1/v_c2) dengan ln(T_1/T_2) sehingga mendapat n bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>D. Regresi linier kuadrat terkecil dan evaluasi koefisien R²</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konstanta Taylor secara statistik dari empat atau lebih titik kecepatan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung n, C, dan koefisien determinasi R² dari sekumpulan data eksperimen pemotongan [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Penyusunan x_i = ln(T_i) dan y_i = ln(v_ci); perhitungan gradien regresi b = −n dan intersep a = ln(C); pemeriksaan residual terhadap pencilan chipping [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>x̄, ȳ = rata-rata x_i dan y_i; b = −n = Σ((x_i − x̄)(y_i − ȳ)) / Σ(x_i − x̄)²; a = ȳ − b × x̄; C = eᵃ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) transformasi logaritma seluruh pasang data; (2) hitung a, b, dan R²; (3) periksa jika ada titik di luar tren (mis. BUE di v_c terlalu rendah atau patah dini di v_c terlalu tinggi) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Empat titik uji: (v_c, T) = (100, 95), (130, 34), (160, 15), (190, 7,5). Transformasi ln menghasilkan Σ(x−x̄)(y−ȳ) / Σ(x−x̄)² ≈ −0,252, sehingga n ≈ 0,252, ln(C) ≈ 5,751 → C ≈ 314,5 m/min dengan R² ≈ 0,998. Latihan: Jelaskan arti praktis R² = 0,72 pada data uji Taylor (jawaban: ada variasi/gangguan besar seperti getaran, BUE, atau ketidakseragaman kekerasan benda kerja).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji hipotesis multivariabel ANOVA penuh; fokus pada regresi linier sederhana 2 variabel.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke desain eksperimen standar ISO 3685 di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan data chipping mendadak ke dalam regresi tanpa menandainya sehingga kemiringan n terdistorsi.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan fisika persamaan Taylor sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kapan hukum VTⁿ = C gagal memprediksi umur pahat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan lima kondisi operasi yang menyebabkan penyimpangan signifikan dari garis lurus log-log [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Penyimpangan akibat perubahan feed/depth of cut, zona BUE kecepatan rendah, deformasi plastis/retak termal kecepatan ekstrem, pemotongan terputus (frais), dan kekerasan material tidak seragam [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>VTⁿ = C (model 1 variabel); C(f, a_p) = konstanta yang bergantung f dan a_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa kelayakan Taylor sederhana: apakah f dan a_p dijaga tetap? Apakah keausan dominan bersifat gradual (VB)? Apakah kondisi potong kontinu? Bila tidak, gunakan model diperluas di Bab 6 [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotongan baja lunak di v_c = 40 m/min, umur pahat aktual justru lebih pendek dari prediksi garis Taylor yang ditarik dari data v_c = 120–200 m/min akibat BUE hebat [S-2]. Latihan: Mengapa persamaan Taylor dasar tidak boleh dipakai untuk menghitung umur pahat saat f berubah dari 0,10 ke 0,35 mm/rev? (jawaban: karena C dipengaruhi f).</p>
  <h4>Batas Cakupan</h4><p>Belum menyajikan formulasi matematis model diperluas; pembahasan dilanjutkan pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pembahasan uji terstandar ISO 3685 (Bab 5) dan persamaan Taylor diperluas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan konstanta C berlaku universal tanpa memperhatikan perubahan pemakanan atau kedalaman potong.</p>
  </details>
  <details>
  <summary><h3>F. Satuan metrik dan imperial serta konversi cepat Taylor</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal akibat mencampur m/min dengan SFM (ft/min).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi konstanta Taylor C antara satuan metrik (m/min) dan imperial (sfm) secara tepat [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Faktor konversi 1 m/min = 3,28084 ft/min (sfm); sifat tak berdimensi eksponen n sehingga n tetap identik di kedua sistem satuan; kebiasaan katalog pabrikan AS vs Eropa/Jepang.</p>
  <h4>Definisi &amp; notasi</h4><p>C_m = konstanta Taylor dalam m/min; C_imp = konstanta Taylor dalam ft/min (sfm); T dalam menit pada kedua sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_imp = 3,28084 × C_m dan C_m = C_imp / 3,28084. Nilai n tidak berubah karena T selalu dalam menit dan faktor skala masuk ke C [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katalog menyebut C_imp = 984 sfm dan n = 0,25. Konversi ke metrik: C_m = 984 / 3,28084 ≈ 300 m/min. Cek umur pahat pada v_c = 150 m/min (492 sfm): T = (300/150)^4 = 16 min = (984/492)^4 [S-5]. Latihan: Konversikan C_m = 420 m/min ke sfm (jawaban: ≈ 1.378 sfm).</p>
  <h4>Batas Cakupan</h4><p>Konversi berlaku bila T tetap bersatuan menit; jika T dinyatakan dalam detik, C harus diskalakan ulang dengan 60ⁿ.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bab inti Taylor sebelum masuk ke prosedur eksperimen ISO 3685 pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membagi atau mengalikan eksponen n dengan 3,28 saat mengonversi satuan dari tabel buku teks Amerika.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Prosedur Uji Umur Pahat Standar (ISO 3685 dan ISO 8688)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyelenggarakan pengujian umur pahat yang dapat diulang, dapat dibandingkan, dan bebas bias eksperimental.</p>
  <details>
  <summary><h3>A. Syarat benda kerja uji dan mesin pada ISO 3685</h3></summary>
  <p><strong>Catatan:</strong> Menjamin homogenitas material dan kekakuan sistem agar variasi data berasal dari pahat, bukan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan spesifikasi batang uji acuan, pembersihan kulit terak, dan syarat stabilitas cekam-spindel menurut ISO 3685 [S-3].</p>
  <h4>Poin bahasan</h4><p>Diameter awal batang uji baja minimum 100 mm; normalisasi kekerasan 180–200 HB; penghilangan mill scale/casting skin sebelum pengujian; lubang senter 6,3 mm chamfer 120° (ISO 2540) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>HB = kekerasan Brinell; D_0 = diameter awal minimum (mm); L/D = rasio panjang terhadap diameter untuk mencegah defleksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol persiapan: (1) lakukan clean-up cut untuk membuang kulit oksida; (2) ukur dan catat kekerasan HB aktual; (3) pastikan runout dan kekakuan senter tidak menimbulkan getaran [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang baja karbon berdiameter 90 mm masih berkerak hitam tidak memenuhi syarat awal ISO 3685 (D_0 minimum 100 mm dan bebas kulit oksida), sehingga perlu batang berdiameter ≥ 105 mm lalu dibubut bersih ke ~100 mm [S-3]. Latihan: Mengapa kulit oksida (mill scale) harus dibuang sebelum uji umur pahat standar? (jawaban: sangat abrasif dan tidak merata sehingga merusak tepi potong secara acak).</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum syarat umum baja dan besi tuang referensi; material eksotis memerlukan modifikasi terdokumentasi [S-3].</p>
  <h4>Keterkaitan</h4><p>Melengkapi definisi keausan Bab 3 dan data eksperimen regresi Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai sisa batang uji berdiameter terlalu kecil sehingga rasio L/D tinggi dan getaran (*chatter*) memotong umur pahat.</p>
  </details>
  <details>
  <summary><h3>B. Syarat pahat, pemegang pahat, dan inspeksi awal 10×</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan variabel geometri mikro agar hanya kecepatan potong yang bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan toleransi sudut pahat, radius tepi r_n, kekuatan pemegang pahat, dan inspeksi visual 10× menurut ISO 3685 [S-3].</p>
  <h4>Poin bahasan</h4><p>Toleransi sudut pahat ±0,5° (30′); toleransi radius hidung ±0,1 × r_ε; kekuatan tarik baja tool holder ≥ 1.200 MPa; kerataan alas 0,1 mm; insert karbida/keramik dilarang diasah ulang; pemeriksaan cacat awal pada pembesaran minimum 10× [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>r_ε = radius hidung insert (mm); r_n = radius pengasahan mikro tepi potong (mm); σ_t = kuat tarik baja tool holder (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketentuan edge honing karbida untuk baja: bila r_ε = 0,4 mm, r_n = 0,02–0,03 mm; bila r_ε lebih dari 0,4 mm, r_n = 0,03–0,05 mm. Posisikan ujung hidung tepat di senter ±0,25 mm [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert karbida beradius r_ε = 0,8 mm wajib memiliki radius mikro r_n di kisaran 0,03–0,05 mm dan diperiksa di bawah mikroskop 10× sebelum pemotongan pertama [S-3]. Latihan: Hitung rentang toleransi radius hidung untuk r_ε = 0,8 mm menurut ISO 3685 (jawaban: 0,8 ± 0,08 mm, yaitu 0,72–0,88 mm).</p>
  <h4>Batas Cakupan</h4><p>Insert brazed atau berperekat tidak boleh dipakai sebagai pahat referensi standar ISO 3685 [S-3].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri terkendali ke keandalan nilai C dan n pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menguji insert karbida yang ujungnya pernah terbentur tipis tanpa inspeksi 10× sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Ketentuan fluida pendingin dan laju alir minimum</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perbedaan performa akibat debit coolant yang tidak memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju alir minimum coolant untuk uji umur pahat menurut rekomendasi ISO 3685 [S-3].</p>
  <h4>Poin bahasan</h4><p>Aturan debit minimum: tidak kurang dari 3 L/min atau 0,1 L/min per cm³/min MRR (pilih yang lebih besar); pencatatan diameter nosel, debit, dan suhu tangki [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_c = laju alir coolant (L/min); Q = MRR (cm³/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_c,min = max(3,0 ; 0,1 × Q) dalam L/min [S-3]. Pastikan aliran mengarah stabil ke zona potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji bubut berlangsung pada v_c = 180 m/min, a_p = 2,5 mm, f_n = 0,25 mm/rev sehingga Q = 112,5 cm³/min. Menurut ISO 3685, Q_c,min = max(3,0 ; 0,1 × 112,5) = 11,25 L/min [S-3]. Latihan: Hitung Q_c,min bila Q = 22 cm³/min (jawaban: max(3,0 ; 2,2) = 3,0 L/min).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas kimia aditif, konsentrasi emulsi, atau MQL; hal tersebut dikaji di Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Menjamin reproduksibilitas data uji sebelum memasuki perbandingan antar-laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Memakai nosel berdebit kecil (1–2 L/min) untuk operasi ber-MRR tinggi sehingga terjadi pendinginan tidak merata.</p>
  </details>
  <details>
  <summary><h3>D. Protokol pengukuran interval VB dan replikasi statistik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan cara mengambil titik ukur VB tanpa mengubah posisi insert secara berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal penghentian ukur, pencatatan VB_B, serta penentuan jumlah titik kecepatan uji [S-3].</p>
  <h4>Poin bahasan</h4><p>Minimal 4–5 titik kecepatan yang tersebar sehingga rentang T mencakup beberapa menit hingga sekitar 30–60 menit; pengukuran VB minimal 5 kali per kurva keausan menggunakan mikroskop pengukur; pencatatan suhu, getaran, dan bentuk geram [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>n_pts = jumlah tingkat kecepatan; r_rep = jumlah replikasi per tingkat kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selang waktu potong kumulatif t_k hingga VB_B memotong garis ambang 0,30 mm; gunakan interpolasi linier antar dua pembacaan terakhir pada Tahap II [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan VB_B menunjukkan 0,27 mm pada t = 22 min dan 0,32 mm pada t = 27 min. Interpolasi linier ke VB_B = 0,30 mm memberi T = 22 + ((0,30 − 0,27)/(0,32 − 0,27)) × (27 − 22) = 25,0 min [S-3]. Latihan: Cari T untuk VB_B = 0,30 mm jika pembacaan adalah 0,24 mm (t = 15 min) dan 0,33 mm (t = 19 min) (jawaban: 17,67 min).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian umur pahat menggunakan sensor getaran/akustik real-time.</p>
  <h4>Keterkaitan</h4><p>Hasil interpolasi T menjadi masukan langsung bagi regresi Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya satu titik kecepatan lalu menebak nilai n dari literatur tanpa verifikasi empiris.</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi uji umur pahat pada operasi frais (ISO 8688)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan fundamental antara uji bubut kontinu dan uji frais terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kriteria akhir umur dan perhitungan panjang potong antara ISO 3685 (bubut) dan ISO 8688 (frais) [S-3].</p>
  <h4>Poin bahasan</h4><p>ISO 8688-1 (face milling) dan ISO 8688-2 (end milling); variasi beban per gigi akibat pemotongan intermiten; pentingnya memantau keausan semua gigi atau satu insert aktif (single-tooth testing) untuk mengisolasi efek [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>L_c = total panjang lintasan meja hingga akhir umur (m); t_cut,gigi = waktu kontak efektif per gigi (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frais, bedakan waktu pemesinan meja t_m = L_c / v_f dengan waktu kontak aktual tiap mata potong t_kontak = t_m × (φ_s / 360°), dengan φ_s = sudut keterlibatan (engagement angle) [S-3][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais muka memotong alur penuh (φ_s = 180°) selama t_m = 40 min. Waktu kontak termal efektif tiap gigi hanyalah 40 × (180°/360°) = 20 min, sementara sisa 20 min adalah fase pendinginan udara [S-3]. Latihan: Hitung t_kontak jika φ_s = 90° dan t_m = 60 min (jawaban: 15 min).</p>
  <h4>Batas Cakupan</h4><p>Rincian strategi dynamic/trochoidal milling dengan φ_s sangat kecil dibahas lengkap di Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian terstandar bubut dengan parameter frais praktis pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung waktu siklus meja frais dengan umur pahat bubut kontinu tanpa memperhitungkan sudut engagement.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Persamaan Taylor Diperluas dan Efek Feed serta Depth of Cut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model satu variabel Taylor agar mencakup pengaruh pemakanan, kedalaman potong, dan kekerasan material.</p>
  <details>
  <summary><h3>A. Formulasi persamaan Taylor diperluas (v_c, T, f, a_p)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan ketergantungan pemakanan dan kedalaman potong ke dalam satu model pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur pahat T ketika v_c, f, dan a_p berubah serentak menggunakan persamaan Taylor diperluas [S-1].</p>
  <h4>Poin bahasan</h4><p>Bentuk umum: v_c × Tⁿ × fᵐ × a_p^p = K (atau T = C_T / (v_c^(1/n) × f^(m/n) × a_p^(p/n))). Hierarki eksponen khas: 1/n paling besar, diikuti m/n, lalu p/n [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>n, m, p = eksponen kecepatan, pemakanan, dan kedalaman potong; K = konstanta model diperluas; contoh tipikal n ≈ 0,25, m ≈ 0,10–0,15, p ≈ 0,04–0,08 [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio umur pahat: T_2 / T_1 = (v_c1 / v_c2)^(1/n) × (f_1 / f_2)^(m/n) × (a_p1 / a_p2)^(p/n) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan n = 0,25, m = 0,12, p = 0,05, eksponen T adalah 1/n = 4,0; m/n = 0,48; p/n = 0,20. Jika T_1 = 30 min, lalu v_c tetap, f dinaikkan 2×, dan a_p dinaikkan 2×: T_2 = 30 × (0,5)^0,48 × (0,5)^0,20 = 30 × 0,717 × 0,871 ≈ 18,7 min. Bandingkan jika v_c dinaikkan 2× (T_2 = 30 × 0,0625 = 1,88 min) [S-1]. Latihan: Hitung T_2 bila hanya a_p yang naik 2× dari T_1 = 40 min dengan p/n = 0,20 (jawaban: ≈ 34,8 min).</p>
  <h4>Batas Cakupan</h4><p>Model pangkat diperluas hanya sah dalam rentang kondisi potong yang diuji dan mengabaikan interaksi silang kompleks.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan intuisi Bab 1.A ke model kuantitatif untuk optimasi MRR di Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan a_p dan f sama berbahayanya dengan perubahan v_c terhadap umur pahat.</p>
  </details>
  <details>
  <summary><h3>B. Trade-off MRR sama: naikkan a_p, naikkan f, atau naikkan v_c?</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa v_c adalah pilihan terburuk untuk mengejar produktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dampak umur pahat ketika MRR digandakan melalui tiga strategi berbeda [S-1].</p>
  <h4>Poin bahasan</h4><p>Karena Q = v_c × f × a_p, menggandakan Q dapat dilakukan dengan menggandakan salah satu parameter. Membandingkan penurunan T menggunakan eksponen tipikal membuktikan keunggulan strategi high-a_p / high-f [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Q = laju pelepasan material (cm³/min); T = umur pahat (min); faktor umur = T_baru / T_awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila satu parameter digandakan (×2): via v_c → faktor 2^(-1/n); via f → faktor 2^(-m/n); via a_p → faktor 2^(-p/n) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (n = 0,25, m = 0,12, p = 0,05): untuk menggandakan Q: (1) gandakan v_c → umur tersisa 2⁻⁴ = 6,25%; (2) gandakan f → umur tersisa 2⁻⁰·⁴⁸ = 71,7%; (3) gandakan a_p → umur tersisa 2⁻⁰·²⁰ = 87,1% [S-1]. Jadi menaikkan a_p memberi umur pahat 13,9× lebih lama dibanding menaikkan v_c untuk Q yang sama! Latihan: Hitung rasio umur pahat menaikkan f ×2 dibanding v_c ×2 (jawaban: 71,7 / 6,25 ≈ 11,5 kali).</p>
  <h4>Batas Cakupan</h4><p>Strategi high-a_p dan high-f tetap dibatasi daya mesin, torsi, kekakuan cekam, serta persyaratan kekasaran permukaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen utama penyusunan lembar proses pengasaran di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan potong secara naluriah ketika target siklus waktu pabrik diperketat.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kekerasan benda kerja (HB/HRC) pada konstanta C</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi penyesuaian v_c saat berpindah dari baja lunak ke baja yang dikeraskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan korelasi eksponensial kekerasan terhadap kecepatan potong yang diizinkan [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Kenaikan kekerasan HB atau HRC meningkatkan energi geser spesifik k_c dan suhu antarmuka secara drastis. Model empiris v_c ∝ (HB)^(-w) dengan tipikal w ≈ 1,2–1,5 untuk baja [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>HB = kekerasan Brinell; HRC = kekerasan Rockwell C; w = eksponen kekerasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi cepat saat berpindah kekerasan baja: v_c2 ≈ v_c1 × (HB_1 / HB_2)^w (untuk kelompok paduan serupa dan umur pahat T sama) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada baja karbon 180 HB, v_c karbida untuk T = 30 min adalah 220 m/min. Jika beralih ke baja paduan 270 HB (w = 1,25): v_c2 ≈ 220 × (180 / 270)^1,25 = 220 × 0,602 ≈ 132 m/min [S-1]. Latihan: Hitung v_c2 untuk 240 HB dengan acuan sama (jawaban: 220 × (180/240)^1,25 ≈ 153,6 m/min).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini tidak berlaku saat melompat ke keluarga material berbeda (mis. baja ke aluminium atau Inconel).</p>
  <h4>Keterkaitan</h4><p>Memperkuat tabel rekomendasi parameter di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan v_c baja normalisasi untuk baja pra-keras (pre-hardened 32–40 HRC) tanpa koreksi kekerasan.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan eksponen m dan p melalui rancangan faktorial 2³</h3></summary>
  <p><strong>Catatan:</strong> Merancang matriks eksperimen ringkas untuk memodelkan v_c, f, dan a_p sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun eksperimen faktorial 2³ (8 kombinasi uji) untuk mengekstrak koefisien regresi ganda Taylor diperluas [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Penetapan tingkat rendah (−) dan tinggi (+) bagi v_c, f, a_p; replikasi titik tengah untuk memeriksa kelengkungan; transformasi logaritmik ln(T) = β_0 + β_1 ln(v_c) + β_2 ln(f) + β_3 ln(a_p).</p>
  <h4>Definisi &amp; notasi</h4><p>β_1 = −1/n; β_2 = −m/n; β_3 = −p/n; R²_adj = koefisien determinasi terkoreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja: (1) jalankan 8 kombinasi acak dengan kriteria VB_B = 0,30 mm; (2) lakukan regresi linier berganda pada nilai ln; (3) konversi balik ke n, m, p, dan K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila regresi menghasilkan β_0 = 23,4, β_1 = −3,85, β_2 = −0,50, β_3 = −0,19, maka n = 1/3,85 ≈ 0,260, m = 0,50/3,85 ≈ 0,130, dan p = 0,19/3,85 ≈ 0,049 [S-1]. Latihan: Hitung n, m, dan p bila β_1 = −4,0, β_2 = −0,60, dan β_3 = −0,20 (jawaban: n = 0,25, m = 0,15, p = 0,05).</p>
  <h4>Batas Cakupan</h4><p>Hanya memperkenalkan struktur matriks 2³; analisis varians (ANOVA) rinci dibahas pada rumpun Pengendalian Mutu dan Six Sigma.</p>
  <h4>Keterkaitan</h4><p>Memperluas prosedur ISO 3685 dari Bab 5 menjadi pemodelan multivariabel industri.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan delapan titik uji tanpa pengacakan urutan sehingga keausan mesin atau perubahan lot material menimbulkan bias.</p>
  </details>
  <details>
  <summary><h3>E. Efek ketebalan geram minimum dan batas bawah pemakanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menurunkan f terlalu kecil justru mempercepat keausan pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas bawah pemakanan f_min dan kedalaman potong a_p,min relatif terhadap radius tepi r_n [S-2].</p>
  <h4>Poin bahasan</h4><p>Fenomena rubbing/plowing saat ketebalan geram h kurang dari radius tepi mikro r_n; pengerasan kerja (work hardening) pada baja tahan karat; kenaikan gaya dorong radial dan panas gesek tanpa pemotongan bersih [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>h_min = ketebalan geram minimum (mm); r_n = radius pengasahan tepi potong (µm); tipikal h_min ≈ 0,2–0,4 × r_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan f_n (pembubutan) atau h_ex (frais) selalu lebih besar dari h_min. Untuk finishing presisi, pilih insert dengan r_n lebih tajam daripada memperkecil f secara ekstrem [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert karbida dengan r_n = 0,04 mm (40 µm) membutuhkan h_min ≈ 0,3 × 0,04 = 0,012 mm. Memakai f = 0,008 mm/rev pada baja tahan karat menyebabkan pahat hanya menggesek permukaan, mengeraskannya, dan menumpulkan tepi lebih cepat daripada f = 0,05 mm/rev [S-2]. Latihan: Hitung perkiraan h_min untuk r_n = 0,025 mm dengan faktor 0,3 (jawaban: 0,0075 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan pemesinan mikro (micromachining) di bawah skala 10 µm.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan kekasaran permukaan teoritis dan praktis di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan feed serendah mungkin saat mengejar kehalusan ekstrem pada material yang mudah mengalami work hardening.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Distribusi Statistik Umur Pahat dan Keandalan Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mengapa dua insert dari kotak yang sama memiliki umur berbeda serta cara mengelola risiko patah dini di lini produksi.</p>
  <details>
  <summary><h3>A. Sebaran acak umur pahat dan indeks dispersi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa nilai T dari persamaan Taylor adalah nilai rata-rata, bukan jaminan pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata, simpangan baku, dan koefisien variasi (CV) sekumpulan data umur pahat [S-1].</p>
  <h4>Poin bahasan</h4><p>Sumber variabilitas: inhomogenitas inklusi benda kerja, mikro-cacat sinterisasi insert, fluktuasi kekakuan cekam, dan variasi konsentrasi coolant. Tipikal CV umur pahat karbida berkisar 10–30% [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>T̄ = rata-rata umur pahat (min); s = simpangan baku (min); CV = s / T̄ × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan indeks CV untuk mengevaluasi konsistensi proses: CV kurang dari 15% menandakan proses terkendali; CV lebih dari 30% menunjukkan adanya gangguan dominan (getaran, lot buruk, atau BUE).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima insert identik menghasilkan umur T = {26, 30, 32, 28, 34} min. T̄ = 30,0 min, s ≈ 3,16 min, CV = (3,16 / 30) × 100% ≈ 10,5% (sangat stabil) [S-1]. Latihan: Hitung T̄ dan rentang untuk {18, 30, 22, 40, 25} min (jawaban: T̄ = 27,0 min, rentang 22 min).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji statistika inferensial uji-t dua sampel.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan keandalan Weibull pada Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan pergantian insert otomatis tepat di angka rata-rata T̄ sehingga sekitar 50% kasus berisiko gagal sebelum diganti.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Weibull untuk keandalan umur pahat</h3></summary>
  <p><strong>Catatan:</strong> Mengukur peluang bertahan hidup insert pada interval pergantian tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keandalan R(t) menggunakan distribusi Weibull dua parameter (η dan β) [S-1].</p>
  <h4>Poin bahasan</h4><p>Arti parameter bentuk β (β kurang dari 1 = kegagalan dini, β ≈ 1 = acak, β lebih dari 1 = keausan progresif normal, khas β ≈ 2–5 pada keausan karbida) dan umur karakteristik η.</p>
  <h4>Definisi &amp; notasi</h4><p>R(t) = exp(−(t / η)^β) = peluang pahat bertahan melampaui waktu t; F(t) = 1 − R(t) = peluang gagal sebelum t; β = parameter bentuk; η = parameter skala (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan jadwal ganti pahat dengan target keandalan R_target (mis. 95% atau 99%): t_ganti = η × (−ln(R_target))^(1/β).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji pahat karbida menghasilkan η = 32 min dan β = 3,5. Jika lini produksi menuntut keandalan R = 95% (risiko gagal 5%): t_ganti = 32 × (−ln(0,95))^(1/3,5) = 32 × (0,05129)^0,2857 = 32 × 0,428 ≈ 13,7 min [S-1]. Latihan: Hitung R(t) pada t = 25 min untuk η = 32 min dan β = 3,5 (jawaban: exp(−(25/32)^3,5) ≈ 65,6%).</p>
  <h4>Batas Cakupan</h4><p>Estimasi parameter β dan η dengan Maximum Likelihood memerlukan perangkat lunak statistik bila sampel besar.</p>
  <h4>Keterkaitan</h4><p>Mendukung penjadwalan penggantian pahat preventif pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan distribusi umur pahat selalu simetris normal padahal sebaran kegagalan industri umumnya miring.</p>
  </details>
  <details>
  <summary><h3>C. Penjadwalan pergantian pahat preventif (block replacement)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya buang sisa umur insert terhadap biaya cacat benda kerja bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval penggantian preventif T_p agar risiko scrap komponen mahal tetap terkendali [S-1].</p>
  <h4>Poin bahasan</h4><p>Perbandingan strategi ganti saat rusak (run-to-failure) vs ganti terencana berbasis jumlah komponen (parts per edge) atau waktu potong; perhitungan pengaman umur untuk komponen dirgantara/medis.</p>
  <h4>Definisi &amp; notasi</h4><p>N_edge = jumlah benda kerja aman per mata potong; t_part = waktu potong per komponen (min); t_ganti = waktu ganti terjadwal (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_edge = floor(t_ganti / t_part). Contoh faktor aman konservatif: gunakan R = 95%–99% untuk operasi finishing mahal, dan R = 80%–90% untuk pengasaran murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Subbab 7.B (t_ganti = 13,7 min pada R = 95%), jika setiap poros membutuhkan waktu potong t_part = 2,5 min, maka N_edge = floor(13,7 / 2,5) = 5 poros per mata potong [S-1]. Latihan: Hitung N_edge jika t_ganti = 28 min dan t_part = 4,5 min (jawaban: 6 komponen).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan optimasi Markov atau sensor tool-condition monitoring otomatis.</p>
  <h4>Keterkaitan</h4><p>Berintegrasi dengan pengendali CNC (tool life counter) pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka umur pahat rata-rata yang sama untuk operasi pengasaran murah dan finishing bernilai tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung sisa umur pahat dalam satuan jumlah komponen</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan rumus Taylor (menit) ke bahasa praktis operator (pcs per insert).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi umur pahat T (min) menjadi kapasitas produksi N_pcs dengan memperhitungkan waktu kontak efektif [S-1].</p>
  <h4>Poin bahasan</h4><p>Perbedaan waktu siklus total per benda kerja versus waktu potong aktual; pengaruh gerak cepat (rapid) dan pemuatan benda kerja yang tidak mengauskan pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>T = umur pahat (min); t_m = waktu potong aktual per komponen (min/pcs); L_cut = panjang potong (mm); v_f = gerak makan meja (mm/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_m = L_cut / v_f. Jumlah komponen teoritis: N_pcs = floor(T / t_m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panjang pembubutan L_cut = 120 mm dengan f_n = 0,20 mm/rev dan n = 800 rpm → v_f = 160 mm/min. Maka t_m = 120 / 160 = 0,75 min/pcs. Jika T = 24 min, N_pcs = floor(24 / 0,75) = 32 komponen per mata potong [S-1]. Latihan: Hitung N_pcs bila L_cut = 180 mm, v_f = 240 mm/min, dan T = 30 min (jawaban: t_m = 0,75 min → 40 pcs).</p>
  <h4>Batas Cakupan</h4><p>Bila terdapat 2–3 kali lintasan (pass), L_cut adalah jumlah panjang seluruh lintasan yang menyentuh material.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada perhitungan biaya per unit Gilbert di Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Membagi umur pahat T dengan waktu siklus total mesin (termasuk bongkar-pasang) sehingga kapasitas insert terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan kondisi pahat (TCM) praktis berbasis beban spindel</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kenaikan gaya potong akibat keausan VB ke sinyal arus motor spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip dasar pemantauan daya/arus spindel untuk mendeteksi akhir umur pahat secara dini [S-2].</p>
  <h4>Poin bahasan</h4><p>Kenaikan daya/torsi 10–25% saat VB mendekati 0,30 mm; batas ambang peringatan (warning) dan penghentian (alarm); keterbatasan sinyal arus pada pengasaran ringan/finishing.</p>
  <h4>Definisi &amp; notasi</h4><p>P_0 = daya awal insert baru (kW); P_warn = ambang peringatan (kW); ΔP = kenaikan daya akibat aus (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_warn ≈ P_0 × (1,10 hingga 1,15) dan P_alarm ≈ P_0 × (1,20 hingga 1,25) setelah dikalibrasi pada 5–10 komponen stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daya pemotongan bersih insert baru terukur P_0 = 4,0 kW. Ketika insert menumpul mendekati akhir umur, arus motor naik sehingga daya mencapai 4,7 kW (+17,5%), melampaui batas peringatan 4,4 kW dan memicu pemeriksaan operator [S-2]. Latihan: Mengapa sinyal arus spindel kurang peka pada finishing super-ringan P_0 = 0,15 kW? (jawaban: terbenam oleh variasi rugi-rugi gesekan bantalan spindel).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan sinyal FFT atau jaringan saraf dalam (deep learning) untuk prediksi keausan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian umur pahat sebelum beralih ke kualitas permukaan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengatur ambang alarm terlalu rapat (±2%) sehingga variasi kekerasan lot material memicu penghentian palsu terus-menerus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Kekasaran Permukaan Teoritis dan Pengaruh Pemakanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus kekasaran permukaan teoritis akibat geometri jejak pemakanan serta faktor nyata yang merusaknya.</p>
  <details>
  <summary><h3>A. Turunan geometri kekasaran maksimum (R_t) dan rata-rata (R_a)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas terbaik kekasaran permukaan yang mungkin dicapai oleh pasangan f dan r_ε.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_max (R_t) dan R_a teoritis untuk pembubutan dengan pahat beradius hidung r_ε [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Geometri lengkungan ujung insert yang tercetak berulang dengan jarak f; hubungan kuadratik terhadap pemakanan f dan berbanding terbalik dengan radius r_ε; mengapa menurunkan f jauh lebih ampuh daripada menaikkan v_c untuk kehalusan teoritis [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>R_t (atau R_max) = tinggi puncak-ke-lembah teoritis (µm); R_a = kekasaran rata-rata aritmetik (µm); f = pemakanan (mm/rev); r_ε = radius hidung insert (mm) [S-1][S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan mm (kalikan 1.000 untuk µm): R_t ≈ f² / (8 × r_ε) dan R_a ≈ f² / (32 × r_ε) (pendekatan valid bila f kurang dari r_ε) [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan finishing memakai f = 0,12 mm/rev dan r_ε = 0,8 mm. R_t = 0,12² / (8 × 0,8) = 0,0144 / 6,4 = 0,00225 mm = 2,25 µm; R_a ≈ 2,25 / 4 = 0,56 µm [S-2]. Latihan: Hitung R_a teoritis bila f dinaikkan dua kali ke 0,24 mm/rev pada r_ε sama (jawaban: 2,25 µm — naik 4 kali lipat!).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk insert bulat/beradius standar; insert wiper khusus dibahas pada Subbab 8.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas kualitas permukaan saat menetapkan f maksimum di Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kekasaran turun linier terhadap pemakanan, padahal sifatnya kuadratik (f²).</p>
  </details>
  <details>
  <summary><h3>B. Menentukan pemakanan maksimum dari target gambar teknik R_a</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus kekasaran agar insinyur langsung memperoleh f yang memenuhi spesifikasi gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung f_max untuk memenuhi batas kekasaran R_a atau R_z gambar teknik dengan faktor keamanan nyata [S-2].</p>
  <h4>Poin bahasan</h4><p>Kebutuhan menerapkan faktor pengali realistis (k_sf ≈ 1,2–1,5) karena kekasaran aktual umumnya lebih buruk daripada teoritis akibat getaran dan keausan mikro [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_a,target = batas kekasaran gambar (µm); R_a,teori = R_a,target / k_sf (µm); f_max = pemakanan maksimum (mm/rev).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_max = sqrt(32 × r_ε × (R_a,teori / 1000)) dalam mm/rev [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gambar teknik menuntut R_a ≤ 1,6 µm. Dengan faktor aman k_sf = 1,35, target teoritis R_a,teori = 1,6 / 1,35 ≈ 1,19 µm (0,00119 mm). Bila r_ε = 0,8 mm: f_max = sqrt(32 × 0,8 × 0,00119) = sqrt(0,03046) ≈ 0,175 mm/rev [S-2]. Latihan: Hitung f_max bila r_ε = 0,4 mm dengan R_a,teori = 0,8 µm (jawaban: sqrt(32 × 0,4 × 0,0008) ≈ 0,101 mm/rev).</p>
  <h4>Batas Cakupan</h4><p>Bila f_max terlalu kecil mendekati h_min, pilih radius r_ε lebih besar atau insert wiper.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gambar teknik GD&amp;T ke penetapan program CNC.</p>
  <h4>Kesalahan umum</h4><p>Mengisi f tepat di batas teoritis tanpa faktor aman sehingga sedikit keausan tepi langsung membuat produk reject.</p>
  </details>
  <details>
  <summary><h3>C. Kekasaran pada operasi frais: cusp height dan feed per tooth</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip jejak lengkungan pada frais muka dan frais ball-nose.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tinggi puncak (scallop/cusp height) akibat step-over a_e pada frais ball-nose dan gelombang f_z pada frais muka [S-4].</p>
  <h4>Poin bahasan</h4><p>Dua arah kekasaran frais: sepanjang arah gerak makan (dikendalikan f_z dan runout) dan melintang arah step-over (dikendalikan a_e dan R pada ball-nose).</p>
  <h4>Definisi &amp; notasi</h4><p>h_cusp = tinggi gelombang melintang (mm); a_e = jarak step-over (mm); R = jari-jari ball-nose (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frais ball-nose (pendekatan a_e jauh lebih kecil dari D): h_cusp ≈ a_e² / (8 × R). Frais periferal: h_feed ≈ f_z² / (8 × R_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Finishing cetakan memakai ball-nose R = 6 mm (D = 12 mm) dengan step-over a_e = 0,40 mm. h_cusp ≈ 0,40² / (8 × 6) = 0,16 / 48 ≈ 0,00333 mm = 3,33 µm [S-4]. Latihan: Berapa step-over maksimum agar h_cusp ≤ 2 µm (0,002 mm) pada R = 6 mm? (jawaban: sqrt(8 × 6 × 0,002) = 0,31 mm).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan defleksi elastis pahat panjang atau getaran harmonik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koreksi D_cap ball-nose dari Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan runout spindel yang menyebabkan hanya satu gigi terpanjang yang menyapu lantai permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Geometri insert wiper: produktivitas ganda tanpa mengorbankan R_a</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan tepi penghalus sekunder untuk melipatgandakan laju pemakanan finishing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja dan keuntungan praktis insert wiper dibanding insert standar [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Struktur multi-radius di belakang hidung insert yang meratakan puncak jejak pemakanan; kaidah praktis pabrikan: gandakan f dengan kekasaran setara, atau pertahankan f untuk kehalusan sekitar dua kali lebih baik [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>f_wiper = pemakanan dengan insert wiper (mm/rev); r_ε = radius utama; F_r = gaya dorong radial (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kondisi: insert wiper efektif pada pembubutan lurus dan muka (facing) yang kaku. Hindari wiper bila benda kerja tipis/mudah bergetar karena luas kontak tinggi menaikkan gaya radial F_r [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros kaku Ø60 mm semula difinish pada f = 0,15 mm/rev (R_a = 1,2 µm, waktu potong 1,0 min). Beralih ke insert wiper seukuran memungkinkan f = 0,30 mm/rev dengan R_a tetap ~1,2 µm dan waktu potong turun 50% menjadi 0,5 min [S-2]. Latihan: Mengapa insert wiper berisiko menimbulkan chatter pada poros ramping L/D = 8? (jawaban: gaya potong radial F_r lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas fungsi geometris dasar wiper; pemilihan kelas pelapis insert dibahas di Buku 76.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi peningkatan produktivitas finishing pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert wiper pada benda kerja berdinding tipis sehingga lendutan menghasilkan kesalahan tirus dan chatter.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa kekasaran aktual lebih buruk dari nilai teoritis</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis selisih antara rumus f²/(32r_ε) dan hasil ukur profilometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lima penyebab utama deviasi kekasaran aktual (BUE, getaran, aus, overhang, dan runout) [S-2].</p>
  <h4>Poin bahasan</h4><p>Rasio tipikal R_a,aktual / R_a,teori berkisar 1,2–3,0 pada kondisi kurang ideal; efek BUE pada v_c rendah; efek chatter; efek takik/keausan flank pada tepi hidung.</p>
  <h4>Definisi &amp; notasi</h4><p>r_dev = R_a,aktual / R_a,teori (indeks deviasi kekasaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis cepat: hitung R_a,teori lebih dulu. Bila r_dev lebih dari 1,8, akar masalah biasanya bukan f melainkan faktor fisik (BUE, chatter, keausan, atau kekakuan) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada f = 0,12 mm/rev dan r_ε = 0,8 mm, R_a,teori = 0,56 µm, tetapi profilometer membaca R_a,aktual = 2,1 µm (r_dev = 3,75!). Menurunkan f tidak efektif sebelum BUE atau chatter yang menyebabkannya dihilangkan terlebih dahulu [S-2]. Latihan: Hitung r_dev jika R_a,teori = 0,9 µm dan R_a,aktual = 1,35 µm (jawaban: 1,50 — masih wajar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filtrasi sinyal cut-off λ_c instrumen profilometer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori geometri Bab 8 dengan analisis kestabilan dan kualitas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan feed terus-menerus ketika r_dev tinggi akibat chatter atau insert tumpul.</p>
  </details>
  <details>
  <summary><h3>F. Parameter kekasaran R_a, R_z, dan R_t dalam kontrol mutu</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan tiga simbol kekasaran yang paling sering muncul di gambar manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan perbedaan sensitivitas R_a, R_z, dan R_t terhadap cacat gores lokal di permukaan [S-2].</p>
  <h4>Poin bahasan</h4><p>R_a sebagai rata-rata integral (kurang sensitif terhadap satu goresan tajam), R_z sebagai rata-rata 5 tinggi puncak-lembah tertinggi, dan R_t sebagai jarak vertikal ekstrem maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>R_a = rata-rata aritmetik (µm); R_z = rata-rata lima segmen (µm); R_t = total tinggi profil (µm); rasio kasar R_z ≈ 4–5 × R_a untuk pola bubut teratur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis pengecekan cepat: bila gambar mencantumkan R_z ≤ 6,3 µm, maka estimasi target R_a setara sekitar 1,2–1,6 µm (verifikasi akhir tetap wajib memakai definisi resmi R_z pada profilometer).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu goresan akibat serpihan BUE dalam 4 mm panjang ukur mungkin hanya menaikkan R_a dari 0,8 ke 1,0 µm (masih lolos batas 1,2 µm), tetapi melonjakkan R_t dari 3,2 ke 9,5 µm sehingga seal hidrolik bocor [S-2]. Latihan: Mengapa R_z lebih disukai daripada R_a untuk permukaan dudukan O-ring? (jawaban: lebih peka terhadap puncak tajam atau goresan dalam).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi fungsional; standar lengkap penyaringan ISO 21920 berada pada metrologi industri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan antara kekasaran, integritas permukaan, dan produktivitas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu konversi tetap R_z = 4 × R_a untuk mengganti pengukuran R_z aktual pada komponen penyegelan kritis.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Integritas Permukaan, Getaran, dan Batas Finishing</h2></summary>
<p><strong>Catatan:</strong> Bab ini melangkah melampaui kekasaran profil ke tegangan sisa, lapisan terdeformasi, serta manajemen chatter.</p>
  <details>
  <summary><h3>A. Tegangan sisa tarik vs tekan akibat suhu dan gaya potong</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tersembunyi parameter pemotongan terhadap umur fatik komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan dominasi panas versus dominasi mekanis dengan terbentuknya tegangan sisa tarik atau tekan [S-2].</p>
  <h4>Poin bahasan</h4><p>Panas tinggi akibat v_c berlebih dan insert tumpul memicu pemuaian lokal lalu pendinginan yang meninggalkan tegangan sisa tarik (merusak fatik). Pemotongan mekanis tajam pada v_c terkendali dan f wajar dapat menghasilkan tegangan tekan dangkal yang menguntungkan [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>σ_res = tegangan sisa permukaan (MPa); negatif = tekan (baik untuk fatik), positif = tarik (risiko retak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kendali integritas komponen kritis (poros engkol, bilah turbin): batasi keausan flank jauh lebih ketat (mis. VB_B ≤ 0,15–0,20 mm), hindari v_c ekstrem, dan pastikan pelumasan memadai [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membubut baja 4340 dengan insert aus VB = 0,35 mm pada v_c = 250 m/min menghasilkan lapisan putih (white layer) rapuh setebal 15 µm dan tegangan tarik +450 MPa, memangkas umur lelah poros [S-2]. Latihan: Tindakan apa yang paling efektif menurunkan tegangan sisa tarik permukaan? (jawaban: ganti insert lebih dini dan turunkan v_c).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran XRD tegangan sisa di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi kekasaran Bab 8 ke dampak ketahanan pakai komponen.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan hasil profilometer R_a yang halus untuk meloloskan komponen fatik kritis tanpa membatasi keausan VB.</p>
  </details>
  <details>
  <summary><h3>B. Pengerasan kerja (work hardening) pada baja tahan karat dan superalloy</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembentukan kulit keras akibat pemakanan terlalu tipis atau insert tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan memitigasi risiko pembentukan zona kerja keras saat pemotongan bertingkat [S-2].</p>
  <h4>Poin bahasan</h4><p>Baja tahan karat austenitik (304/316) dan nikel (Inconel 718) mengalami kenaikan kekerasan tajam jika tergesek tanpa terpotong bersih. Tanda: suara melengking, takik VB_N dalam, dan penurunan drastis umur pahat lintasan kedua [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>HV_surf = kekerasan permukaan setelah potong; HV_bulk = kekerasan bahan inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pencegahan tiga langkah: (1) gunakan tepi potong tajam (rake positif); (2) jaga a_p lebih besar dari tebal kulit kerja keras dan f lebih besar dari h_min; (3) jangan berhenti/diam (dwell) saat pahat menempel benda kerja [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemotongan baja 316L dengan a_p = 0,15 mm di lintasan pertama gagal memotong bersih dan meninggalkan kulit kerja keras 350 HV. Lintasan kedua yang memotong tepat di kedalaman 0,15 mm mengalami notch wear parah dalam 2 menit. Solusi: naikkan a_p menjadi ≥ 0,50 mm dengan insert tajam [S-2]. Latihan: Mengapa operator dilarang menunda penarikan pahat (dwell) saat finishing Inconel? (jawaban: gesekan tanpa gerak makan mengeraskan permukaan seketika).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan hukum pengerasan regangan Johnson-Cook secara numerik.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penetapan parameter material sulit pada Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan banyak lintasan tipis (0,1 mm) saat mengasari baja tahan karat karena takut mesin keberatan.</p>
  </details>
  <details>
  <summary><h3>C. Getaran chatter regeneratif: gejala dan diagnosis cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengenali perbedaan suara, pola permukaan, dan penyebab getaran paksa vs chatter regeneratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan getaran paksa dari chatter regeneratif serta menerapkan koreksi parameter segera [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Pola gelombang miring teratur pada permukaan benda kerja; frekuensi dominan dekat frekuensi natural sistem pahat–benda kerja; efek ketebalan geram bergelombang yang memperbesar amplitudo sendiri [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_n = frekuensi natural (Hz); n = putaran spindel (rpm); Z = jumlah gigi pahat; k = bilangan bulat lobus kestabilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah cepat pergeseran rpm: saat chatter terjadi, ubah putaran spindel n naik atau turun 10–15% (menuju kantong stabil) atau kurangi a_p. Perkiraan frekuensi gigi frais: f_tooth = (n × Z) / 60 [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais 4-gigi pada n = 3.000 rpm memiliki frekuensi eksitasi f_tooth = (3.000 × 4) / 60 = 200 Hz. Jika frekuensi ini mendekati mode lentur pahat 205 Hz dan memicu chatter, menggeser putaran ke 2.500 rpm (167 Hz) atau 3.600 rpm (240 Hz) dapat meredam getaran [S-4]. Latihan: Hitung frekuensi eksitasi gigi untuk pahat 5-gigi pada 1.800 rpm (jawaban: 150 Hz).</p>
  <h4>Batas Cakupan</h4><p>Diagram stability lobe analitis penuh untuk HSM dibahas mendalam pada Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kekakuan dengan penyesuaian parameter di lantai produksi.</p>
  <h4>Kesalahan umum</h4><p>Selalu menurunkan rpm saat terjadi chatter, padahal menaikkan rpm ke kantong stabil justru bisa meredam getaran dan menaikkan MRR.</p>
  </details>
  <details>
  <summary><h3>D. Rasio overhang L/D dan dampak kekakuan pada finishing</h3></summary>
  <p><strong>Catatan:</strong> Membatasi kelenturan pahat bubut dalam (boring bar) dan end mill agar toleransi tetap terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai lendutan ujung pahat secara proporsional menggunakan hubungan kubik (L³) [S-2].</p>
  <h4>Poin bahasan</h4><p>Kekakuan lentur batang kantilever berbanding terbalik dengan pangkat tiga panjang overhang (L³) dan berbanding lurus pangkat empat diameter (D⁴). Perbandingan overhang aman: baja ≤ 3–4×D, karbida solid ≤ 5–6×D, damped bar ≤ 8–10×D.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = lendutan ujung (mm); F_r = gaya dorong radial (N); L = panjang overhang (mm); E = modulus elastisitas (MPa); D = diameter batang (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (64 × F_r × L³) / (3 × π × E × D⁴). Rasio sensitivitas: mengurangi overhang 20% (0,8×) memangkas lendutan menjadi 0,8³ = 51,2% [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Boring bar baja Ø20 mm mengalami chatter pada overhang L = 100 mm (L/D = 5). Memendekkan overhang menjadi 80 mm (L/D = 4) memangkas lendutan sebesar 1 − (80/100)³ = 48,8% (hampir setengahnya!) [S-2]. Latihan: Berapa kali lebih kaku batang karbida (E ≈ 600 GPa) dibanding baja (E ≈ 200 GPa) untuk ukuran sama? (jawaban: sekitar 3 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan analisis redaman internal penyeimbang massa (tuned mass damper).</p>
  <h4>Keterkaitan</h4><p>Memandu pilihan radius r_ε kecil ketika overhang panjang pada finishing lubang dalam.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan a_p atau memakai r_ε besar pada boring bar panjang sehingga gaya radial melenturkan dinding lubang menjadi tirus.</p>
  </details>
  <details>
  <summary><h3>E. Kompromi kekasaran, ketelitian dimensi, dan waktu siklus</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pass pengasaran dan finishing agar keduanya optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan alokasi depth of cut serta pemakanan antara tahap roughing dan finishing [S-1].</p>
  <h4>Poin bahasan</h4><p>Strategi dua tahap: roughing mengejar Q maksimum (a_p besar, f tinggi, mengabaikan R_a); finishing mengejar R_a dan toleransi (a_p tipis namun di atas radius hidung/kulit kerja keras, f dihitung dari f_max, v_c lebih tinggi dengan insert tajam).</p>
  <h4>Definisi &amp; notasi</h4><p>t_rough, t_finish = waktu potong masing-masing tahap (min); a_p,stock = sisa bahan finishing (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi sisa bahan finishing bubut: a_p,finish ≈ 0,5–1,0 × r_ε (atau minimal melebihi kulit kerja keras). Total waktu potong = t_rough + t_finish.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros Ø70 mm harus dibubut menjadi Ø62 mm (tebal radial 4 mm) sepanjang 150 mm. Memakai 1 pass roughing a_p = 3,5 mm (f = 0,30 mm/rev, v_c = 180 m/min) + 1 pass finishing a_p = 0,5 mm (f = 0,12 mm/rev, v_c = 220 m/min) jauh lebih cepat daripada 2 pass seragam ber-f rendah [S-1][S-2]. Latihan: Sebutkan kerugian jika seluruh tebal 4 mm dipotong pada parameter finishing (jawaban: waktu siklus membengkak 2–3 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan allowance gerinda atau perlakuan panas lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok kualitas permukaan sebelum beralih ke fluida pendingin pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan pengasaran dan finishing dalam satu lintasan dengan feed lambat pada komponen bertoleransi ketat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Pengaruh Fluida Pendingin (Coolant) terhadap Umur Pahat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fungsi pendinginan, pelumasan, dan evakuasi geram serta perbandingan emulsi, minyak murni, MQL, dan pemotongan kering.</p>
  <details>
  <summary><h3>A. Tiga fungsi utama coolant: pendinginan, pelumasan, dan evakuasi geram</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan manfaat termal dari manfaat tribolgis fluida potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan fungsi pendinginan lebih penting daripada pelumasan atau pembilasan geram [S-2].</p>
  <h4>Poin bahasan</h4><p>Pendinginan (menurunkan suhu zona potong pada v_c tinggi); pelumasan (mengurangi gesekan rake pada v_c rendah/BUE); pembilasan geram (mencegah pemotongan ulang geram pada lubang dalam dan kantong frais) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>h_conv = koefisien perpindahan kalor konveksi; μ = koefisien gesek antarmuka pahat–geram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks prioritas: air/emulsi berkapasitas kalor tinggi unggul saat v_c tinggi; minyak murni (neat oil) unggul untuk pelumasan tekanan ekstrem pada ulir/broaching; aliran bertekanan tinggi unggul untuk evakuasi geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengeboran lubang dalam (rasio L/D = 10) di aluminium, kegagalan utama bukan panas melainkan penyumbatan serbuk geram yang mematahkan mata bor. Menaikkan tekanan coolant tembus-pahat (through-spindle) dari 5 bar ke 40 bar langsung menggandakan efisiensi evakuasi [S-2]. Latihan: Mengapa minyak murni lebih cocok untuk tapping/ulir dibanding emulsi encer? (jawaban: karena kecepatan potong rendah membutuhkan pelumasan batas ekstrem, bukan pendinginan air).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji kimia sintesis surfaktan dan biosida emulsi industri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan metode penyaluran fluida pada Subbab 10.B–D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan emulsi encer yang kehilangan daya lumas untuk operasi ulir atau reaming baja paduan ulet.</p>
  </details>
  <details>
  <summary><h3>B. Konversi parameter dan efek coolant pada konstanta Taylor</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa besar pendinginan efektif menggeser kurva VTⁿ = C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perubahan konstanta C dan umur pahat T saat beralih dari pemotongan kering ke flood coolant atau tekanan tinggi [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Penurunan suhu antarmuka menggeser kurva Taylor ke atas (nilai C naik atau T lebih panjang pada v_c sama); pengecualian pada frais karbida di mana fluktuasi suhu justru dapat menurunkan umur akibat thermal crack [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>C_dry, C_wet = konstanta Taylor kering dan basah (m/min); T_wet / T_dry = rasio peningkatan umur pahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio umur pada v_c tetap: T_wet / T_dry = (C_wet / C_dry)^(1/n). Pada operasi bubut kontinu baja dengan v_c sedang, pendinginan baik dapat menaikkan C 10–25%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pemotongan kering memiliki C_dry = 250 m/min (n = 0,25) dan flood coolant yang diarahkan tepat menaikkan C_wet ke 285 m/min (+14%), maka pada v_c = 180 m/min umur pahat naik dari (250/180)^4 = 3,72 min menjadi (285/180)^4 = 6,28 min (+69%) [S-1]. Latihan: Hitung kenaikan umur pahat jika C naik 10% pada n = 0,25 (jawaban: 1,10^4 = 1,464 atau +46,4%).</p>
  <h4>Batas Cakupan</h4><p>Angka kenaikan C sangat spesifik terhadap kombinasi material, geometri pematah geram, dan arah nosel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data suhu Bab 2 dengan kurva Taylor Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan coolant asal-asalan ke punggung geram alih-alih ke celah antarmuka flank–benda kerja.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan kering, MQL, flood, dan high-pressure coolant (HPC)</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi penyaluran pendingin berdasarkan kinerja, biaya limbah, dan risiko termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik teknis dan operasional empat strategi pendinginan utama [S-2].</p>
  <h4>Poin bahasan</h4><p>Dry machining (tanpa limbah cair, cocok frais baja karbida bersalut), MQL (5–100 mL/jam kabut minyak, unggul pada aluminium/baja struktural tertentu), flood (pendinginan massal murah), dan HPC (50–100+ bar menembus zona gesek sekunder) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>MQL = Minimum Quantity Lubrication (mL/jam); HPC = High-Pressure Coolant (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan: apakah operasi frais baja intermiten? Pertimbangkan dry/air blast. Apakah geram panjang/material lengket (Ti/Inconel)? Pertimbangkan HPC. Apakah target pabrik menekan biaya limbah emulsi? Evaluasi MQL [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemotongan paduan Inconel 718 sering memakai HPC 70 bar yang memecah geram menjadi serpihan pendek dan menekan suhu tepi potong sehingga v_c dapat naik 25–40% dibanding flood 5 bar [S-2]. Latihan: Sebutkan satu keuntungan biaya dan satu keterbatasan MQL dibanding flood (jawaban: hemat biaya pengolahan limbah cairan; daya pendinginan curah dan pembilasan geram kantong dalam lebih lemah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sistem ekstraksi kabut oli (mist collector) K3 bengkel secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen konsentrasi emulsi dan keselamatan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pemotongan kering pada pengeboran lubang dalam aluminium yang langsung menyebabkan pengelasan geram di flute.</p>
  </details>
  <details>
  <summary><h3>D. Konsentrasi emulsi, pH, dan refraktometer</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kualitas fluida pendingin agar umur pahat tidak merosot karena degradasi cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dan mengoreksi konsentrasi emulsi (%) menggunakan refraktometer Brix dan pH meter [S-2].</p>
  <h4>Poin bahasan</h4><p>Kisaran konsentrasi umum emulsi semi-sintetik (5–8% untuk baja/aluminium, 8–10% untuk material sulit); peran faktor refraktometer; bahaya konsentrasi terlalu rendah (karat dan aus cepat) atau terlalu tinggi (busa dan iritasi kulit).</p>
  <h4>Definisi &amp; notasi</h4><p>C_akt = bacaan Brix × faktor refraktometer (%); pH ideal umumnya 8,5–9,5 untuk mencegah pertumbuhan bakteri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi tambah air atau konsentrat: bila tangki volume V memiliki konsentrasi C_1 dan ingin dinaikkan ke C_2, volume konsentrat yang ditambahkan ≈ V × (C_2 − C_1) / (100 − C_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangki 200 L dibaca refraktometer 3,0 Brix dengan faktor alat 1,5 → konsentrasi aktual 4,5%. Untuk menaikkan ke 7,5%, tambah konsentrat ≈ 200 × (7,5 − 4,5) / (100 − 7,5) ≈ 6,5 L (lalu aduk dan ukur ulang) [S-2]. Latihan: Hitung konsentrasi aktual bila bacaan 4,2 Brix dan faktor refraktometer 1,4 (jawaban: 5,88%).</p>
  <h4>Batas Cakupan</h4><p>Selalu cek faktor refraktometer spesifik pada lembar data teknis (TDS) pemasok oli.</p>
  <h4>Keterkaitan</h4><p>Mendukung keberlanjutan performa pendingin sepanjang usia pakai mesin.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan air murni saat tangki menyusut karena penguapan tanpa mengecek konsentrasi aktual dengan refraktometer.</p>
  </details>
  <details>
  <summary><h3>E. Arah nosel dan tekanan efektif di zona pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perisai uap yang mencegah coolant menyentuh tepi potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi posisi, diameter, dan tekanan nosel coolant pada operasi bubut serta frais [S-2].</p>
  <h4>Poin bahasan</h4><p>Efek penghalang geram dan lapisan uap (Leidenfrost) pada suhu lebih dari 400 °C; keuntungan penyemprotan terarah ke celah flank (under-cooling) dibanding hanya menyiram atas geram.</p>
  <h4>Definisi &amp; notasi</h4><p>v_jet = kecepatan semburan coolant (m/s); P_pump = tekanan pompa (bar); ρ_f = massa jenis fluida (≈ 1.000 kg/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan semburan ideal Bernoulli: v_jet ≈ sqrt(2 × ΔP / ρ_f). Contoh pada ΔP = 10 bar (10⁶ Pa): v_jet ≈ 44,7 m/s (cukup menembus geram tipis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengarahkan nosel kedua dari bawah tepat ke celah flank insert bubut menambah penurunan suhu zona tersier jauh lebih efektif daripada menaikkan debit tangki 50% dari arah atas yang terhalang geram [S-2]. Latihan: Hitung kecepatan semburan teoritis pada pompa tekanan ΔP = 20 bar (jawaban: sqrt(2 × 2×10⁶ / 1000) ≈ 63,2 m/s).</p>
  <h4>Batas Cakupan</h4><p>Rumus Bernoulli mengabaikan rugi-rugi gesekan pipa dan koefisien debit nosel (C_d ≈ 0,85–0,95).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum memasuki masalah termal khusus dan kriogenik pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang selang coolant fleksibel jauh dari titik potong sehingga semburan terdorong keluar oleh putaran cepat spindel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Pendinginan Lanjutan, Pemotongan Kering, dan Aspek K3</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pendinginan non-konvensional (kriogenik CO₂/LN₂), keberlanjutan lingkungan, serta keselamatan kerja operator.</p>
  <details>
  <summary><h3>A. Pendinginan kriogenik (LN₂ dan CO₂) pada paduan sulit</h3></summary>
  <p><strong>Catatan:</strong> Menilai potensi pendinginan suhu sangat rendah tanpa residu limbah cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik pendinginan LN₂ (−196 °C) dan CO₂ cair (−78,5 °C) pada pemesinan Ti/Inconel [S-2].</p>
  <h4>Poin bahasan</h4><p>Penguapan instan yang menghilangkan residu oli; pengurangan tajam laju keausan difusi; risiko embrittlement benda kerja atau kontraksi termal tidak seragam bila dosis berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>LN₂ = nitrogen cair; CO₂ = karbon dioksida cair; T_boil = titik didih (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ekonomi: bandingkan kenaikan biaya gas kriogenik per menit terhadap penghematan biaya insert dan waktu siklus pada komponen bernilai tambah tinggi (aerospace/medis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji bubut Ti-6Al-4V, penggantian flood emulsi dengan LN₂ pada zona potong dapat menurunkan suhu tepi potong secara signifikan dan memungkinkan kenaikan v_c 20–40% tanpa residu pencuci part [S-2]. Latihan: Sebutkan satu keuntungan lingkungan dan satu risiko teknis LN₂ (jawaban: bebas limbah emulsi dan mudah menguap; risiko kontraksi dimensi/frostbite operator).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sistem vakum insulasi pipa kriogenik pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pendinginan standar dari Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua material baja lunak mendapat keuntungan ekonomis dari LN₂ padahal biaya gas sering melebihi harga insert.</p>
  </details>
  <details>
  <summary><h3>B. Dampak lingkungan, limbah B3, dan biaya total coolant</h3></summary>
  <p><strong>Catatan:</strong> Mengukur biaya tersembunyi coolant yang kerap melebihi biaya pembelian konsentrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung proporsi biaya pengelolaan coolant (pembelian, perawatan, filtrasi, pembuangan) terhadap total biaya produksi [S-2].</p>
  <h4>Poin bahasan</h4><p>Komponen biaya siklus hidup emulsi: air deionisasi, konsentrat, pemantauan harian, listrik pompa, filtrasi, serta pengolahan limbah B3 sesuai regulasi lingkungan setempat.</p>
  <h4>Definisi &amp; notasi</h4><p>LCC_coolant = total biaya siklus hidup coolant (USD/tahun); C_buy = beli konsentrat; C_disp = pengolahan limbah.</p>
  <h4>Rumus &amp; prosedur</h4><p>LCC_coolant = C_buy + C_maint + C_energy + C_disp. Beralih ke dry/MQL harus membandingkan penghematan LCC_coolant terhadap potensi perubahan biaya insert.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel 10 mesin CNC membelanjakan 8.000 USD/tahun untuk konsentrat, 4.000 USD perawatan/filtrasi, 3.000 USD listrik pompa, dan 15.000 USD pembuangan limbah → LCC_coolant = 30.000 USD/tahun (biaya limbah mencapai 50%) [S-2]. Latihan: Hitung persentase biaya limbah terhadap LCC_coolant pada contoh di atas (jawaban: 15.000/30.000 = 50%).</p>
  <h4>Batas Cakupan</h4><p>Tarif pengolahan limbah berbeda menurut yurisdiksi dan regulasi lingkungan masing-masing daerah.</p>
  <h4>Keterkaitan</h4><p>Memasukkan dimensi biaya non-insert ke model ekonomi total Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga beli liter konsentrat saat memilih coolant baru.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan parameter pada pemotongan kering yang aman</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan v_c, f, dan geometri agar pemotongan kering tidak merusak benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan penyesuaian parameter saat meniadakan coolant pada baja dan besi tuang [S-2].</p>
  <h4>Poin bahasan</h4><p>Mengapa besi tuang kelabu ideal dipotong kering (grafit melumasi alami); perlunya pematah geram efisien dan udara bertekanan untuk meniup geram panas dari kantong frais.</p>
  <h4>Definisi &amp; notasi</h4><p>v_c,dry = kecepatan potong kering (m/min); ΔT_part = kenaikan suhu benda kerja (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman pemotongan kering: (1) pastikan penutup mesin rapat; (2) pantau ekspansi termal benda kerja sebelum mengukur toleransi ketat; (3) utamakan evakuasi udara bertekanan untuk mencegah recutting geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais muka besi tuang kelabu GG25 secara kering menggunakan insert bersalut pada v_c = 220 m/min menghasilkan permukaan bersih tanpa retak termal dan tanpa debu basah lengket [S-2]. Latihan: Mengapa operator perlu menunggu benda kerja mendingin ke ~20 °C sebelum inspeksi mikrometer pada pemotongan kering? (jawaban: pemuaian termal membuat dimensi aktual terbaca lebih besar dari ukuran akhir).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahan bakar/bahaya kebakaran debu magnesium yang memerlukan prosedur pemadam Kelas D khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat termal benda kerja Bab 2.C dengan pemesinan besi tuang di Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai coolant pada besi tuang yang justru membuat bubuk grafit menjadi lumpur abrasif dan memicu retak termal.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan kerja (K3): kabut oli, geram panas, dan percikan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin lingkungan kerja aman saat menaikkan kecepatan potong dan tekanan coolant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bahaya utama operasional pemesinan cepat dan kontrol teknis pencegahannya [S-2].</p>
  <h4>Poin bahasan</h4><p>Risiko inhalasi kabut oli (mist) yang memerlukan ekstraktor; perlindungan mata/kaca mesin terhadap geram tajam melayang; dermatitis kontak akibat pH emulsi menyimpang; risiko kebakaran oli murni pada v_c terlalu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>PEL/OEL = batas paparan udara kabut oli (mg/m³); MSDS/SDS = lembar data keselamatan bahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol K3 minimum: (1) pastikan mist collector aktif saat memakai MQL/HPC; (2) gunakan APD kacamata pengaman; (3) cek interlock pintu mesin sebelum menaikkan rpm tinggi; (4) larang meniup geram dengan angin ke arah rekan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian flood 5 bar menjadi HPC 70 bar pada bubut CNC meningkatkan aerosol kabut oli di dalam kabin; menunggu 10–15 detik atau menjalankan ekstraktor sebelum membuka pintu menurunkan risiko paparan napas operator. Latihan: Sebutkan dua bahaya utama minyak potong murni dibanding emulsi berbasis air pada kecepatan tinggi (jawaban: titik nyala lebih rendah sehingga berisiko terbakar, serta asap lebih pekat).</p>
  <h4>Batas Cakupan</h4><p>Peraturan batas paparan spesifik mengikuti otoritas K3 nasional masing-masing.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bab pendinginan dengan tanggung jawab keselamatan industri.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan mist collector karena bising saat menjalankan pemesinan MQL sepanjang shift.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit performa coolant bulanan</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan pemeliharaan tangki agar performa umur pahat tidak turun perlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist empat indikator kesehatan coolant (konsentrasi, pH, tramp oil, kebersihan filter) [S-2].</p>
  <h4>Poin bahasan</h4><p>Indikator visual bau busuk/warna abu-abu (bakteri anaerob); lapisan oli hidraulik terapung (tramp oil); pemantauan berkala refraktometer dan strip pH.</p>
  <h4>Definisi &amp; notasi</h4><p>TO = persentase tramp oil; pH = indeks keasaman/basa cairan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus pemeliharaan: mingguan (cek Brix, pH, angkat tramp oil dengan skimmer); bulanan (uji bakteri, bersihkan saringan chip conveyor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel mencatat umur pahat bubut merosot 30% dalam dua minggu tanpa perubahan program CNC. Audit coolant menemukan lapisan tramp oil 3 mm dan pH turun ke 7,6; pembersihan dan pengembalian konsentrasi ke 7% memulihkan umur pahat normal. Latihan: Sebutkan akibat utama penurunan pH emulsi di bawah 8,0 (jawaban: pertumbuhan bakteri cepat dan risiko karat pada meja/panduan mesin).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada inspeksi bengkel harian/mingguan, bukan pengujian laboratorium mikrobiologi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pendinginan sebelum masuk ke parameter khusus per keluarga material pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian coolant berbau busuk hingga seluruh pahat cepat tumpul dan mesin berkarat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Parameter Pemotongan untuk Baja, Aluminium, dan Besi Tuang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan panduan pemilihan rentang v_c, f, a_p, dan nilai k_c acuan bagi kelompok material ISO P, M, K, N, dan S.</p>
  <details>
  <summary><h3>A. Baja karbon dan baja paduan (ISO P): parameter acuan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan titik awal yang aman untuk baja lunak, sedang, dan paduan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rentang awal v_c, f, dan k_c pada pembubutan dan frais baja ISO P dengan insert karbida bersalut [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Perbedaan pemesinan baja karbon rendah (ulet, rawan BUE dan geram panjang), baja karbon menengah (mis. AISI 1045/S45C, ideal), serta baja paduan pra-keras (mis. 4140). Tipikal k_c1 ≈ 1.800–2.400 N/mm².</p>
  <h4>Definisi &amp; notasi</h4><p>ISO P = kelompok material baja; k_c = gaya potong spesifik (N/mm²); v_c = kecepatan potong (m/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan titik awal: ambil rentang katalog pabrikan untuk grade karbida bersalut (baja 1045 ~180 HB: v_c ≈ 180–280 m/min bubut, 150–250 m/min frais), hitung n dan daya P_c, lalu uji coba dan sesuaikan [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan pengasaran baja AISI 1045 (180 HB) memakai v_c = 220 m/min, f_n = 0,28 mm/rev, a_p = 2,5 mm. Q = 220 × 0,28 × 2,5 = 154 cm³/min. Dengan k_c = 2.000 N/mm², P_c = (154 × 2.000)/60.000 ≈ 5,13 kW [S-4]. Latihan: Hitung Q jika v_c diturunkan ke 180 m/min pada f_n dan a_p yang sama (jawaban: 126 cm³/min).</p>
  <h4>Batas Cakupan</h4><p>Nilai pasti selalu bergantung sub-grade karbida, pelapisan, dan geometri chipbreaker pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus dasar Bab 1 dan koreksi kekerasan Bab 6.C ke eksekusi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memakai parameter v_c baja karbon rendah untuk baja paduan keras 35 HRC tanpa koreksi kekerasan.</p>
  </details>
  <details>
  <summary><h3>B. Aluminium dan paduan ringan (ISO N): kecepatan tinggi dan pencegahan BUE</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan daya potong spesifik rendah aluminium tanpa terjebak pengelasan geram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter aman untuk aluminium cor dan tempa (ISO N) agar bebas BUE dan penyumbatan flute [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Kekuatan geser rendah (k_c ≈ 600–900 N/mm²); sifat lunak dan konduktivitas termal tinggi; kebutuhan v_c tinggi (300–1.000+ m/min dengan karbida tajam tidak bersalut/DLC), rake positif besar, dan ruang evakuasi geram lapang [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ISO N = logam non-ferro; f_z = gerak makan per gigi (mm/tooth); v_f = kecepatan meja (mm/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek keterbatasan spindel terlebih dahulu: karena v_c ideal sangat tinggi, putaran spindel mesin standar sering menjadi pembatas utama sehingga operator memaksimalkan f_z dan evakuasi geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais slot aluminium 6061 memakai end mill karbida 3-flute Ø12 mm. Bila target v_c = 400 m/min, n_ideal = (1000 × 400)/(π × 12) ≈ 10.610 rpm. Jika mesin terbatas n_max = 8.000 rpm, maka v_c aktual = (π × 12 × 8.000)/1000 ≈ 301,6 m/min. Dengan f_z = 0,08 mm/tooth, v_f = 0,08 × 8.000 × 3 = 1.920 mm/min [S-4]. Latihan: Hitung P_c jika a_p = 6 mm, a_e = 6 mm, v_f = 1.920 mm/min, dan k_c = 700 N/mm² (jawaban: Q = 69,1 cm³/min → P_c ≈ 0,81 kW).</p>
  <h4>Batas Cakupan</h4><p>Pemesinan paduan Al-Si hipereutektik (lebih dari 12% Si) bersifat sangat abrasif dan kerap membutuhkan pahat PCD (dibahas di Buku 76).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan MRR aluminium terhadap baja pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai end mill 4–6 flute berruang geram sempit untuk alur aluminium sehingga geram tersumbat dan mematahkan pahat.</p>
  </details>
  <details>
  <summary><h3>C. Besi tuang kelabu dan ulet (ISO K): abrasi dan pemotongan kering</h3></summary>
  <p><strong>Catatan:</strong> Mengelola geram pendek rapuh, debu grafit, dan abrasi matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih parameter potong dan strategi pendingin untuk besi tuang kelabu (GCI) dan besi tuang ulet (DCI) [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Struktur serpihan grafit pada besi tuang kelabu menghasilkan geram patah-patah (pendek) dan efek pelumasan sendiri; nilai k_c ≈ 1.100–1.500 N/mm²; keunggulan pemotongan kering vs kerentanan kulit coran keras [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ISO K = besi tuang; GCI = Grey Cast Iron; DCI = Ductile Cast Iron (nodular).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal: buang kulit pasir/coran pada pass pertama dengan a_p lebih dalam dari ketebalan kulit keras (2–3 mm) menggunakan v_c konservatif; lanjutkan tanpa coolant bila memakai karbida bersalut atau keramik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais muka blok besi tuang kelabu Ø80 mm (Z = 6 gigi) memakai v_c = 250 m/min → n = 995 rpm. Dengan f_z = 0,20 mm/tooth, v_f = 0,20 × 995 × 6 = 1.194 mm/min. Untuk a_p = 3 mm dan a_e = 50 mm: Q = (3 × 50 × 1.194)/1000 ≈ 179 cm³/min [S-4]. Latihan: Hitung daya potong bersih P_c bila k_c = 1.250 N/mm² (jawaban: (179 × 1.250)/60.000 ≈ 3,73 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengecoran logam atau pengendalian struktur mikro grafit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pemotongan kering pada Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menyiram flood coolant pada operasi frais cepat besi tuang sehingga debu grafit berubah menjadi pasta abrasif lengket.</p>
  </details>
  <details>
  <summary><h3>D. Baja tahan karat (ISO M) dan superalloy (ISO S)</h3></summary>
  <p><strong>Catatan:</strong> Menangani material sulit bermasalah panas, adhesi, dan pengerasan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan strategi konservatif v_c rendah–sedang dan f positif pada ISO M (304/316) serta ISO S (Ti-6Al-4V, Inconel) [S-2].</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal rendah mengurung panas di ujung insert; kecenderungan work hardening kuat; nilai k_c tinggi (2.100–2.800 N/mm² pada superalloy). Pentingnya tepi tajam, pendinginan terarah/HPC, dan larangan dwell [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ISO M = baja tahan karat; ISO S = paduan tahan panas (HRSA) dan titanium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan v_c acuan (karbida): baja karbon ~220 m/min; stainless 304 ~120–180 m/min; Ti-6Al-4V ~40–65 m/min; Inconel 718 ~25–45 m/min. Turunkan v_c, jaga a_p lebih besar dari r_ε, dan pertahankan evakuasi geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan poros Ti-6Al-4V Ø50 mm pada v_c = 50 m/min menuntut n = (1000 × 50)/(π × 50) ≈ 318 rpm. Dengan a_p = 1,5 mm dan f_n = 0,20 mm/rev, Q = 50 × 1,5 × 0,20 = 15,0 cm³/min. Meski Q kecil, dengan k_c = 1.600 N/mm² (Ti), daya bersih P_c = 0,40 kW, namun suhu ujung sangat tinggi karena k termal rendah [S-2]. Latihan: Hitung v_c aktual bila Inconel 718 Ø40 mm dibubut pada 280 rpm (jawaban: ≈ 35,2 m/min).</p>
  <h4>Batas Cakupan</h4><p>Detail grade cBN/SiAlON untuk pembubutan cepat Inconel dibahas pada Buku 76.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip konduktivitas termal Bab 2.C dan pengerasan kerja Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai parameter v_c baja karbon saat membubut stainless 316L atau titanium sehingga tepi potong terbakar dalam hitungan detik.</p>
  </details>
  <details>
  <summary><h3>E. Baja dikeraskan (ISO H, 45–65 HRC): batas aman karbida vs cBN</h3></summary>
  <p><strong>Catatan:</strong> Memahami peralihan parameter saat kekerasan melampaui kemampuan karbida biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyesuaian v_c, a_p, dan geometri tepi pada pembubutan/frais baja keras (hard turning/milling) [S-2][S-5].</p>
  <h4>Poin bahasan</h4><p>Nilai k_c tinggi (2.800–4.000 N/mm²); gaya radial dominan akibat tepi chamfer negatif (T-land) untuk mencegah patah getas; pemotongan kering dengan v_c moderat (100–180 m/min untuk cBN).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO H = baja yang dikeraskan (45–65 HRC); T-land = chamfer mikro penguat tepi potong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kekakuan mesin dan cekam tinggi sebelum melakukan hard turning; batasi a_p kecil (0,10–0,30 mm) dan f rendah (0,05–0,15 mm/rev) untuk finishing menggantikan gerinda silindris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Finishing bantalan baja 60 HRC memakai insert cBN (n = 0,45) pada v_c = 140 m/min, a_p = 0,15 mm, f_n = 0,08 mm/rev menghasilkan Q = 1,68 cm³/min dengan R_a ~0,4–0,6 µm (setara gerinda kasar) [S-2][S-5]. Latihan: Hitung v_c bila diameter cincin 60 HRC adalah 60 mm pada n = 750 rpm (jawaban: ≈ 141,4 m/min).</p>
  <h4>Batas Cakupan</h4><p>Rincian struktur ikatan TiN/cBN berada pada Buku 76.</p>
  <h4>Keterkaitan</h4><p>Menutup peta kelompok material ISO P–M–K–N–S–H sebelum membahas penipisan geram frais di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert rake positif tajam tanpa T-land pada baja 58 HRC yang langsung rompal saat sentuhan pertama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Aplikasi Parameter pada Frais, Bor, dan Operasi Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadaptasi teori parameter pembubutan ke kinematika khusus frais (chip thinning), pengeboran, dan pembubutan alur.</p>
  <details>
  <summary><h3>A. Penipisan geram radial (radial chip thinning) pada frais</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi pemakanan f_z agar ketebalan geram aktual tidak jatuh ke zona rubbing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketebalan geram maksimum h_ex dan faktor kompensasi pemakanan f_z saat a_e kurang dari D_c/2 [S-4].</p>
  <h4>Poin bahasan</h4><p>Ketika lebar potong radial a_e lebih kecil dari jari-jari pahat (D_c/2), ketebalan geram aktual h_ex lebih tipis daripada f_z terprogram. Tanpa kompensasi f_z naik, produktivitas turun dan pahat cepat aus karena bergesek [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>h_ex = ketebalan geram maksimum (mm); f_z = pemakanan per gigi (mm/tooth); a_e = lebar potong radial (mm); D_c = diameter pahat (mm) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a_e kurang dari 0,5 × D_c: h_ex = f_z × sqrt(1 − (1 − 2 × a_e / D_c)²), sehingga f_z,terprogram = h_ex,target / (2 × sqrt((a_e/D_c) × (1 − a_e/D_c))) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: End mill Ø20 mm memotong sisi dengan a_e = 2 mm (10% D_c). Target ketebalan geram h_ex = 0,10 mm. Faktor akar: 2 × sqrt(0,10 × 0,90) = 2 × 0,30 = 0,60. Maka f_z terprogram harus dinaikkan menjadi 0,10 / 0,60 ≈ 0,167 mm/tooth (naik 67%!) [S-4]. Latihan: Hitung f_z terprogram bila a_e = 5 mm (25% D_c) dan target h_ex = 0,10 mm (jawaban: 0,10 / (2×sqrt(0,25×0,75)) ≈ 0,115 mm/tooth).</p>
  <h4>Batas Cakupan</h4><p>Penerapan ekstrem chip thinning pada lintasan trochoidal/dynamic milling dibahas tuntas di Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus dasar frais Sandvik Bab 1.C dengan optimasi MRR nyata.</p>
  <h4>Kesalahan umum</h4><p>Memprogram f_z katalog (untuk slot penuh) saat memotong sisi tipis 10% D_c sehingga produktivitas anjlok 40%.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan geram rata-rata (h_m) dan gaya potong spesifik terkoreksi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan nilai k_c katalog berdasarkan ketebalan geram sesungguhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung h_m dan koreksi k_c untuk estimasi daya frais yang realistis [S-4].</p>
  <h4>Poin bahasan</h4><p>Hukum ukuran geram: semakin tipis geram (h_m kecil), semakin besar gaya potong spesifik k_c karena proporsi deformasi radius tepi membesar. Rumus Kienzle: k_c = k_c1 × h_m^(−m_c) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>h_m = ketebalan geram rata-rata (mm); k_c1 = gaya spesifik pada h = 1 mm (N/mm²); m_c = eksponen material (tipikal 0,20–0,30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k_c = k_c1 × h_m^(−m_c), lalu masukkan ke rumus daya P_c = (Q × k_c) / 60.000 [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja memiliki k_c1 = 1.800 N/mm² dan m_c = 0,25. Jika frais menghasilkan h_m = 0,08 mm, maka k_c = 1.800 × (0,08)^(-0,25) = 1.800 × 1,880 ≈ 3.385 N/mm² (jauh lebih tinggi daripada k_c1!) [S-4]. Latihan: Hitung k_c jika h_m = 0,16 mm pada k_c1 dan m_c sama (jawaban: 1.800 × 0,16^(-0,25) ≈ 2.846 N/mm²).</p>
  <h4>Batas Cakupan</h4><p>Untuk estimasi cepat non-presisi, tabel rata-rata k_c per kelompok ISO tetap dapat dipakai sebagai patokan awal.</p>
  <h4>Keterkaitan</h4><p>Memperhalus perhitungan daya spindel pada Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap k_c adalah konstanta tetap yang tidak naik ketika ketebalan geram menipis.</p>
  </details>
  <details>
  <summary><h3>C. Parameter pengeboran (drilling): variasi v_c dari pusat ke tepi</h3></summary>
  <p><strong>Catatan:</strong> Mengelola fakta bahwa kecepatan potong di ujung tengah mata bor sama dengan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung n, v_f, dan gaya aksial perkiraan pada pengeboran baja dan aluminium [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Profil v_c linier dari 0 di chisel edge hingga maksimum di margin luar D; mengapa mata bor HSS lebih cepat aus di sudut luar; peran pemakanan f_n untuk mematahkan geram dan menghindari kerja keras.</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter mata bor (mm); f_n = gerak makan per putaran (mm/rev); v_f = f_n × n (mm/min); Q = (π × D² / 4) × v_f / 1000 (cm³/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>n = (1000 × v_c) / (π × D); v_f = f_n × n. Kaidah praktis pemakanan awal bor karbida: f_n ≈ 0,012–0,020 × D (mm/rev) untuk baja sedang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengebor baja 1045 dengan bor karbida internal-coolant Ø10 mm pada v_c = 90 m/min dan f_n = 0,18 mm/rev. n = (1000 × 90)/(π × 10) ≈ 2.865 rpm; v_f = 0,18 × 2.865 ≈ 516 mm/min; Q = (π × 100 / 4) × 516 / 1000 ≈ 40,5 cm³/min [S-4]. Latihan: Hitung v_f jika bor Ø8 mm dijalankan pada v_c = 80 m/min dan f_n = 0,15 mm/rev (jawaban: n ≈ 3.183 rpm → v_f ≈ 477 mm/min).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengeboran gun-drilling ekstrem (L/D lebih dari  20).</p>
  <h4>Keterkaitan</h4><p>Menyambung kebutuhan evakuasi geram coolant bertekanan dari Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan siklus peck-drilling berulang kali pada bor karbida coolant-tembus yang justru merusak tepi potong akibat benturan masuk-keluar.</p>
  </details>
  <details>
  <summary><h3>D. Pembubutan alur (grooving) dan potong putus (parting-off)</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan penurunan diameter potong hingga nol saat memotong putus poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan v_c di mode rpm konstan vs CSS (G96) serta menetapkan batas rpm maksimum (G50) [S-1].</p>
  <h4>Poin bahasan</h4><p>Keuntungan Constant Surface Speed (G96) yang menjaga v_c tetap saat diameter menyusut; kewajiban memasang batas n_max (G50/G92) agar spindel tidak melaju tak terkendali di pusat benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>G96 = mode v_c konstan; G97 = mode rpm konstan; G50 = batas putaran spindel maksimum (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik di mana mesin menyentuh batas n_max: D_kritis = (1000 × v_c) / (π × n_max). Di bawah D_kritis, v_c mulai turun linier menuju nol saat parting-off.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Parting-off baja pada v_c = 120 m/min dengan batas G50 S2500 rpm. D_kritis = (1000 × 120)/(π × 2500) ≈ 15,3 mm. Artinya di atas Ø15,3 mm kecepatan stabil 120 m/min, namun saat menyentuh Ø5 mm kecepatan turun ke (π × 5 × 2500)/1000 ≈ 39,3 m/min [S-4]. Latihan: Turunkan f sebesar 30–50% saat diameter mendekati D = 5 mm untuk mencegah patahnya insert tipis.</p>
  <h4>Batas Cakupan</h4><p>Sintaks spesifik dialek kontrol CNC (Fanuc/Siemens/Haas) dapat sedikit berbeda.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pemrograman parameter di CNC pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode G96 tanpa memasang batas rpm maksimum G50 sehingga cekam berputar pada kecepatan berbahaya.</p>
  </details>
  <details>
  <summary><h3>E. Penghindaran perubahan kecepatan mendadak pada sudut dan kontur</h3></summary>
  <p><strong>Catatan:</strong> Menjaga umur pahat frais saat memasuki pojok dalam yang meningkatkan sudut keterlibatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lonjakan gaya dan suhu saat end mill memasuki sudut dalam 90° serta cara menurunkannya [S-4].</p>
  <h4>Poin bahasan</h4><p>Sudut engagement melonjak dari mis. 30° pada garis lurus menjadi 180° sesaat di sudut tajam dalam; risiko patah ujung atau chatter lokal; mitigasi menggunakan radius sudut lebih besar atau penurunan feed lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>φ_s = sudut keterlibatan pahat (°); R_pocket = jari-jari sudut dalam kantong (mm); R_tool = jari-jari end mill (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: usahakan diameter pahat D_c ≤ 0,7–0,8 × diameter sudut gambar (2 × R_pocket) agar sudut keterlibatan tidak meledak di tikungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kantong memiliki sudut dalam R_pocket = 8 mm. Menggunakan end mill Ø16 mm (R_tool = 8 mm) membuat φ_s melonjak seketika ke 180° di pojok. Menggantinya ke Ø12 mm (R_tool = 6 mm, 75% dari R_pocket) mengurangi guncangan sudut dan memperpanjang umur pahat [S-4]. Latihan: Hitung ukuran end mill maksimum yang disarankan (aturan 75%) untuk sudut R_pocket = 10 mm (jawaban: Ø15 mm atau Ø14 mm standar).</p>
  <h4>Batas Cakupan</h4><p>Rincian strategi pemesinan pojok kecepatan tinggi (constant engagement) dibahas lengkap di Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi proses sebelum memasuki optimasi ekonomi Gilbert pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan feed linear penuh tanpa memperlambat atau memberi ruang radius ketika end mill berdiameter sama persis memasuki sudut 90°.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Ekonomi Pemesinan: Model Biaya Minimum dan Produksi Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara utuh model klasik W. W. Gilbert untuk menyeimbangkan waktu mesin, waktu ganti pahat, dan harga insert.</p>
  <details>
  <summary><h3>A. Empat komponen biaya total pemesinan per unit (C_u)</h3></summary>
  <p><strong>Catatan:</strong> Memecah struktur biaya produksi agar konflik antara cepat dan hemat terlihat jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi biaya per komponen C_u(v_c) yang terdiri dari biaya handling, potong, ganti pahat, dan harga mata potong [S-1][S-6].</p>
  <h4>Poin bahasan</h4><p>Biaya tetap penanganan benda kerja (C_m × t_h); biaya pemotongan yang turun jika v_c naik (C_m × t_m); biaya downtime ganti pahat yang naik tajam jika v_c naik (C_m × t_c × (t_m/T)); dan biaya mata potong insert (C_t × (t_m/T)) [S-1][S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>C_m = tarif mesin + operator (USD/min); C_t = biaya per mata potong insert (USD/edge); t_h = waktu pasang-lepas (min); t_m = waktu potong (min); t_c = waktu ganti/indeks pahat (min); T = umur pahat (min) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>C_u = C_m × t_h + C_m × t_m + (t_m / T) × (C_m × t_c + C_t). Substitusi t_m = K_m / v_c dan T = (C / v_c)^(1/n) menghasilkan kurva berbentuk huruf U [S-1][S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah insert segitiga (3 sisi aktif) berharga 9 USD, sehingga biaya per mata potong C_t = 9 / 3 = 3,00 USD/edge. Jika tarif mesin+operator 90 USD/jam, maka C_m = 90 / 60 = 1,50 USD/min. Bila t_m = 2,0 min, T = 20 min, t_h = 1,0 min, dan t_c = 1,5 min: C_u = 1,50(1) + 1,50(2) + (2/20)×(1,50×1,5 + 3,00) = 1,50 + 3,00 + 0,525 = 5,025 USD/pcs [S-6]. Latihan: Hitung biaya ganti pahat + insert per komponen bila T turun ke 5 min akibat v_c terlalu tinggi (jawaban: (2/5)×5,25 = 2,10 USD/pcs, melonjak 4×!).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup overhead penjualan, pajak, atau biaya modal bangunan pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar derivasi analitis umur pahat optimal Gilbert pada Subbab 14.B–C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan harga satu insert penuh (mis. 4 sisi) alih-alih harga per satu mata potong (C_t / jumlah sisi).</p>
  </details>
  <details>
  <summary><h3>B. Derivasi umur pahat dan kecepatan biaya minimum (T_min, v_min)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik terendah kurva biaya U melalui turunan pertama dC_u / dv_c = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur pahat T_c dan kecepatan potong v_c,min yang menghasilkan biaya terendah per komponen [S-1][S-6].</p>
  <h4>Poin bahasan</h4><p>Hasil derivasi Gilbert: umur pahat biaya minimum hanya bergantung pada n, t_c, dan rasio C_t/C_m — tidak bergantung pada ukuran benda kerja atau t_h [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>T_c (atau T_min) = umur pahat biaya minimum (min); v_min = kecepatan biaya minimum (m/min) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>T_c = (1/n − 1) × (t_c + C_t / C_m), dan v_min = C / T_cⁿ [S-1][S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (pakai data Subbab 14.A: C_m = 1,50 USD/min, C_t = 3,00 USD/edge, t_c = 1,5 min; serta Taylor n = 0,25, C = 350 m/min): T_c = (1/0,25 − 1) × (1,5 + 3,00/1,50) = 3 × 3,5 = 10,5 min. Kecepatan optimal: v_min = 350 / (10,5)^0,25 = 350 / 1,800 ≈ 194,4 m/min [S-6]. Latihan: Hitung T_c dan v_min jika C_t naik dua kali menjadi 6,00 USD/edge (jawaban: T_c = 3×5,5 = 16,5 min; v_min ≈ 173,7 m/min).</p>
  <h4>Batas Cakupan</h4><p>Valid selama persamaan Taylor sederhana VTⁿ = C berlaku di sekitar v_min dan tidak menabrak batas daya/rpm mesin.</p>
  <h4>Keterkaitan</h4><p>Membandingkan secara langsung dengan kecepatan produksi maksimum pada Subbab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap v_min selalu berubah jika panjang poros bertambah; kenyataannya t_m saling meniadakan dalam derivasi.</p>
  </details>
  <details>
  <summary><h3>C. Umur pahat dan kecepatan laju produksi maksimum (T_p, v_max)</h3></summary>
  <p><strong>Catatan:</strong> Mencari titik tercepat penyelesaian batch tanpa mempedulikan mahalnya insert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur pahat T_p dan kecepatan potong v_max yang meminimalkan waktu per unit t_u [S-1][S-6].</p>
  <h4>Poin bahasan</h4><p>Fungsi waktu total: t_u = t_h + t_m + t_c × (t_m / T). Turunan pertama terhadap v_c menghasilkan T_p yang selalu lebih pendek daripada T_c (sehingga v_max selalu lebih cepat dari v_min) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>T_p = umur pahat produksi maksimum (min); v_max = kecepatan produksi maksimum (m/min) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>T_p = (1/n − 1) × t_c, dan v_max = C / T_pⁿ [S-1][S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (lanjutkan data 14.B: n = 0,25, C = 350 m/min, t_c = 1,5 min): T_p = (4 − 1) × 1,5 = 4,5 min. v_max = 350 / (4,5)^0,25 = 350 / 1,456 ≈ 240,3 m/min (23,6% lebih cepat daripada v_min = 194,4 m/min!) [S-6]. Latihan: Hitung T_p bila waktu indeks insert cepat memakai sistem quick-change turun menjadi t_c = 0,5 min (jawaban: 1,5 min).</p>
  <h4>Batas Cakupan</h4><p>Nilai v_max tidak boleh dipaksakan bila suhu ekstrem memicu deformasi plastis/patah mendadak di luar zona Taylor.</p>
  <h4>Keterkaitan</h4><p>Membentuk batas atas rentang efisiensi tinggi (Hi-E) pada Subbab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengejar T_p secara permanen untuk order biasa sehingga biaya konsumsi insert membengkak drastis.</p>
  </details>
  <details>
  <summary><h3>D. Rentang High-Efficiency (Hi-E) dan kecepatan profit maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan zona operasi sehat di antara biaya minimum dan waktu minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jendela Hi-E (antara v_min dan v_max) serta memilih posisi kerja sesuai situasi pasar [S-6].</p>
  <h4>Poin bahasan</h4><p>Mengapa beroperasi di bawah v_min merugikan biaya sekaligus waktu; mengapa beroperasi di atas v_max merugikan biaya sekaligus waktu. Posisi profit maksimum selalu berada di dalam rentang Hi-E [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Hi-E = rentang kecepatan efisiensi tinggi [v_min , v_max] (m/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan operasional: bila kapasitas mesin berlebih (idle) → operasikan dekat v_min; bila mesin menjadi bottleneck dan pesanan mendesak → geser ke arah v_max di dalam Hi-E [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Subbab 14.B–C, jendela Hi-E berada di [194,4 ; 240,3] m/min. Bila bengkel sedang memiliki permintaan normal, pilih v_c = 195–205 m/min. Jika ada pesanan darurat dengan penalti keterlambatan, geser ke 230–240 m/min [S-6]. Latihan: Jelaskan mengapa menjalankan proses di v_c = 150 m/min (di bawah v_min) tidak efisien (jawaban: baik biaya per unit maupun waktu siklus sama-sama lebih buruk dibanding v_min).</p>
  <h4>Batas Cakupan</h4><p>Analisis profit maksimum membutuhkan harga jual per unit yang tidak selalu ditetapkan per satu operasi pemesinan.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke analisis sensitivitas tarif mesin dan harga insert pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih v_c super rendah dengan alasan 'menghemat insert' padahal waktu sewa mesin per unit justru melambung.</p>
  </details>
  <details>
  <summary><h3>E. Dampak waktu indeks t_c terhadap pergeseran titik optimum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan nilai ekonomis sistem pahat cepat-ganti (indexable vs brazed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh penurunan t_c (waktu ganti pahat) terhadap v_min, v_max, dan biaya unit [S-6].</p>
  <h4>Poin bahasan</h4><p>Semakin cepat penggantian/pengindeksan insert (t_c kecil), semakin tinggi kecepatan potong optimal yang secara ekonomi dibenarkan.</p>
  <h4>Definisi &amp; notasi</h4><p>t_c = waktu downtime ganti atau indeks satu mata potong (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan T_c dan v_min saat t_c dipangkas (mis. dari 5 menit regrind/setting manual menjadi 0,8 menit insert indexable di mesin CNC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan n = 0,25, C = 350, C_m = 1,50, C_t = 3,00: bila t_c = 5,0 min → T_c = 3×(5+2) = 21 min, v_min = 163,5 m/min. Bila memakai insert indexable cepat t_c = 0,8 min → T_c = 3×(0,8+2) = 8,4 min, v_min = 205,5 m/min (+25,7% lebih cepat!) [S-6]. Latihan: Hitung T_p untuk kedua nilai t_c tersebut (jawaban: 15 min vs 2,4 min).</p>
  <h4>Batas Cakupan</h4><p>Asumsi t_c sudah mencakup waktu pengukuran kompensasi offset pahat (tool setter/touch-off).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum memasuki analisis sensitivitas dan batasan praktis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu kalibrasi offset setelah ganti pahat sehingga nilai t_c yang dimasukkan terlalu optimistis.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Sensitivitas Ekonomi, Kapasitas Batch, dan Perhitungan Siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji kepekaan keputusan ekonomi terhadap perubahan tarif mesin, harga insert, ukuran batch, dan efisiensi OEE.</p>
  <details>
  <summary><h3>A. Pengaruh rasio C_t/C_m: negara upah tinggi vs upah rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bengkel berbeda memilih kecepatan potong berbeda untuk material yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana rasio biaya insert terhadap tarif mesin (C_t/C_m) menggeser v_min [S-6].</p>
  <h4>Poin bahasan</h4><p>Pada mesin CNC 5-sumbu mahal (C_m tinggi, C_t/C_m kecil), biaya mesin mendominasi sehingga v_min bergeser lebih cepat (umur pahat lebih pendek dibenarkan). Pada mesin manual murah (C_m rendah, C_t/C_m besar), penghematan insert menjadi prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>r_cost = C_t / C_m (menit setara harga satu mata potong).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi r_cost ke T_c = (1/n − 1) × (t_c + r_cost) [S-6]. Semakin besar r_cost, semakin panjang umur pahat ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert C_t = 4 USD dan t_c = 1 min (n = 0,25, C = 350). Pada mesin manual murah (C_m = 0,50 USD/min → r_cost = 8 min): T_c = 27 min, v_min = 153,5 m/min. Pada mesin CNC mahal (C_m = 2,50 USD/min → r_cost = 1,6 min): T_c = 7,8 min, v_min = 209,3 m/min [S-6]. Latihan: Hitung r_cost jika C_t = 6 USD dan C_m = 2,00 USD/min (jawaban: 3,0 min).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya listrik spesifik atau depresiasi per siklus aktual.</p>
  <h4>Keterkaitan</h4><p>Memperluas model Gilbert Bab 14 ke konteks keputusan investasi mesin.</p>
  <h4>Kesalahan umum</h4><p>Menyalin parameter kecepatan potong dari bengkel mesin bubut manual ke pusat pemesinan CNC mahal.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung waktu siklus total dan kapasitas produksi per shift</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan waktu potong, rapid, dan rata-rata ganti pahat ke jadwal shift pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung output per shift 8 jam (pcs/shift) dengan memperhitungkan OEE realistis [S-1].</p>
  <h4>Poin bahasan</h4><p>Komponen waktu siklus efektif: t_eff = t_h + t_m + (t_m/T)×t_c. Pengali OEE tipikal (0,75–0,85) untuk jeda inspeksi, istirahat, dan setting awal.</p>
  <h4>Definisi &amp; notasi</h4><p>N_shift = kapasitas output per shift (pcs); t_shift = waktu bersih shift (min); OEE = efisiensi peralatan keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_shift = floor((t_shift × OEE) / t_eff).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data t_h = 1,0 min, t_m = 2,0 min, T = 10,5 min, t_c = 1,5 min memberi t_eff = 1,0 + 2,0 + (2/10,5)×1,5 = 3,286 min/pcs. Untuk shift bersih 450 min dengan OEE = 0,80: N_shift = floor(360 / 3,286) = 109 pcs/shift. Latihan: Hitung kapasitas bila waktu bongkar-pasang otomatis memangkas t_h menjadi 0,3 min (jawaban: t_eff = 2,586 min → 139 pcs/shift).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan antrean multi-mesin (scheduling).</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan keputusan parameter ke target produksi PPIC harian.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas shift memakai t_m murni tanpa memasukkan t_h, t_c, dan faktor OEE.</p>
  </details>
  <details>
  <summary><h3>C. Analisis titik impas saat beralih ke insert mahal berkinerja tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan kapan investasi pahat premium (cermet/keramik/cBN) benar-benar menguntungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya per unit baru dibanding lama untuk menguji kelayakan penggantian grade insert [S-6].</p>
  <h4>Poin bahasan</h4><p>Trade-off antara kenaikan C_t dan penurunan tajam t_m (melalui v_c lebih tinggi) serta kenaikan T.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔC_u = C_u,lama − C_u,baru (USD/pcs); BEQ = volume batch impas jika ada biaya setup/holder baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>BEQ = ΔC_setup / ΔC_u (unit). Insert premium layak dipakai bila penghematan biaya mesin per unit melebihi tambahan biaya insert per unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert lama (C_t = 3 USD, t_m = 2,0 min, T = 10 min) vs insert premium (C_t = 8 USD, t_m = 1,1 min, T = 12 min), dengan C_m = 1,50 USD/min, t_h = 1 min, t_c = 1,5 min. Lama: C_u = 1,5+3,0+(0,2)(2,25+3) = 5,55 USD. Baru: C_u = 1,5+1,65+(1,1/12)(2,25+8) = 4,09 USD (hemat 1,46 USD/pcs!). Jika perlu holder baru 292 USD, BEQ = 292 / 1,46 = 200 pcs [S-6]. Latihan: Berapa penghematan untuk batch 1.000 pcs setelah impas? (jawaban: 1.168 USD).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan diskon volume pembelian insert.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi biaya di laporan rekayasa proses Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menolak insert berharga 2× lebih mahal tanpa menghitung penurunan biaya menit mesin yang jauh lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung biaya per cm³ material terbuang</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metrik pembanding universal untuk operasi pengasaran berbeda ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator biaya pemotongan spesifik per volume geram (USD/cm³) [S-1].</p>
  <h4>Poin bahasan</h4><p>Kegunaan metrik USD/cm³ saat mengevaluasi dua jenis end mill atau strategi roughing berbeda pada komponen yang berbeda dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>V_rem = volume material terbuang per komponen (cm³); C_cm3 = C_u,potong / V_rem (USD/cm³).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_cm3 = (C_m × t_m + (t_m/T)×(C_m × t_c + C_t)) / (Q × t_m) = (C_m + (C_m × t_c + C_t)/T) / Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operasi roughing Q = 100 cm³/min, C_m = 1,50 USD/min, t_c = 1 min, C_t = 3 USD, T = 15 min. C_cm3 = (1,50 + 4,50/15) / 100 = 1,80 / 100 = 0,018 USD/cm³ [S-1]. Latihan: Hitung C_cm3 bila Q naik ke 150 cm³/min dan T turun ke 10 min (jawaban: (1,50+0,45)/150 = 0,013 USD/cm³ — 28% lebih murah!).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk evaluasi pengasaran; pada finishing yang dinilai adalah biaya per luas permukaan atau per fitur.</p>
  <h4>Keterkaitan</h4><p>Mendukung perbandingan objektif uji coba vendor alat potong (tool trial).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya jumlah komponen per insert antar vendor tanpa melihat perbedaan laju MRR masing-masing.</p>
  </details>
  <details>
  <summary><h3>E. Dampak jumlah sisi aktif insert terhadap C_t efektif</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan bentuk geometri insert (segitiga, persegi, bundar, rombik) untuk menekan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya per mata potong efektif C_t dari harga insert dan jumlah sisi pakai [S-6].</p>
  <h4>Poin bahasan</h4><p>Perbedaan CNMG (80° rombik, 4 sisi dua muka), SNMG (persegi, 8 sisi), VNMG (35°, 4 sisi), dan WNMG (80° trigon, 6 sisi). Keterbatasan akses sudut membatasi pilihan insert bersisi banyak.</p>
  <h4>Definisi &amp; notasi</h4><p>C_t = Harga_insert / N_sisi_pakai (USD/edge).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat tidak terhalang bentuk kontur, pilih insert bersisi aktif terbanyak (mis. WNMG/SNMG dibanding VNMG) untuk langsung memangkas C_t hingga 30–50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert VNMG berharga 10 USD (4 sisi) memberi C_t = 2,50 USD/edge, sedangkan CNMG seukuran berharga 10 USD (4 sisi) atau SNMG dua muka 11 USD (8 sisi) hanya 1,375 USD/edge (45% lebih murah per tepi!). Latihan: Hitung penghematan C_t jika beralih dari 12 USD (2 sisi) ke 12 USD (6 sisi) (jawaban: dari 6,00 menjadi 2,00 USD/edge).</p>
  <h4>Batas Cakupan</h4><p>Sisi insert yang rusak akibat patah besar sering ikut merusak sisi di sebelahnya sehingga mengurangi N_sisi_pakai aktual.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke komponen biaya C_t pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert finishing tajam 35° (VNMG) untuk pengasaran lurus yang sebenarnya dapat memakai SNMG/CNMG.</p>
  </details>
  <details>
  <summary><h3>F. Biaya scrap dan penyesuaian target kecepatan untuk komponen mahal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa teori Gilbert murni harus diperhalus saat nilai bahan baku sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan risiko nilai scrap (C_scrap × p_fail) ke pertimbangan pemilihan v_c akhir [S-1][S-6].</p>
  <h4>Poin bahasan</h4><p>Pada komponen titanium dirgantara bernilai 5.000 USD, patah dini 1% lebih mahal daripada selisih waktu siklus 10 menit. Perlunya menurunkan v_c sedikit di bawah v_min agar keandalan R(t) tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>C_scrap = biaya bahan dan proses hilang jika rusak (USD); p_fail = peluang gagal sebelum ganti = 1 − R(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_risiko = C_scrap × p_fail. Tambahan biaya risiko kecil bila memakai R(t) ≥ 99% (kombinasi Weibull Bab 7.B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila poros bernilai 1.000 USD, peluang patah dini 5% menambah biaya ekspektasi 50 USD/pcs (jauh melampaui biaya insert 3 USD). Menurunkan v_c sehingga p_fail turun ke 0,2% menekan risiko menjadi 2 USD/pcs. Latihan: Mengapa komponen mahal lebih aman menggunakan strategi block replacement konservatif daripada run-to-failure? (jawaban: untuk menghindari ekspektasi kerugian C_scrap yang besar).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan utilitas risiko asuransi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keandalan Weibull Bab 7 dengan ekonomi Gilbert Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus biaya minimum Gilbert mentah-mentah pada komponen dirgantara tanpa memasukkan risiko scrap.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Optimasi Sederhana Berbasis Kendala (Constrained Optimization)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun metode grafis dan numerik sederhana untuk mencari titik operasi optimal ketika mesin membatasi v_c, f, daya, dan R_a.</p>
  <details>
  <summary><h3>A. Peta kendala ruang parameter (f vs v_c)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan daerah layak (feasible region) agar optimasi tetap aman di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar batas kendala kecepatan spindel, daya motor, kekasaran permukaan, dan gaya potong pada bidang (f, v_c) [S-1].</p>
  <h4>Poin bahasan</h4><p>Lima garis batas utama: n_max (garis horizontal v_c maksimum), P_m,max (hiperbola v_c × f = konstan), R_a,max (garis vertikal f maksimum), F_max (batas lendutan/cekam), dan v_c,min (batas bawah anti-BUE) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>n_max = rpm maks; P_m,max = daya motor maks (kW); R_a,max = target kekasaran gambar (µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) plot kelima batas pada sumbu f (horizontal) dan v_c (vertikal); (2) arsir daerah yang memenuhi seluruh batas; (3) cari titik sudut optimal di daerah layak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan poros Ø50 mm dibatasi n_max = 1.500 rpm → garis horizontal v_c,max = 235,6 m/min. Batas R_a ≤ 1,6 µm (Bab 8.B) memberi garis vertikal f_max = 0,175 mm/rev. Titik produktivitas tertinggi berada di sudut kanan-atas daerah layak [S-1][S-4]. Latihan: Garis apa yang membatasi sisi atas kanan pada bidang (f, v_c)? (jawaban: kurva daya motor maksimum P_m,max).</p>
  <h4>Batas Cakupan</h4><p>Analisis grafis 2D menganggap a_p sudah ditetapkan lebih dulu per pass.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh batas dari Bab 1 (daya), Bab 8 (R_a), dan Bab 14 (ekonomi).</p>
  <h4>Kesalahan umum</h4><p>Menghitung v_min Gilbert lalu langsung memasukkannya ke program CNC tanpa mengecek batas daya P_m,max.</p>
  </details>
  <details>
  <summary><h3>B. Menemukan titik potong daya maksimum dan pemakanan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas v_c maksimum yang masih sanggup dipikul motor pada f dan a_p tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_c,daya dari kapasitas daya motor bersih mesin P_net [S-4].</p>
  <h4>Poin bahasan</h4><p>Rumus batas daya: Q_max = (60.000 × P_m × η_mt) / k_c. Dari Q_max diperoleh batas v_c maksimum untuk pasangan a_p dan f yang dipilih [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_m = daya rating motor (kW); η_mt = efisiensi transmisi; Q_max = MRR batas daya mesin (cm³/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_c,daya = Q_max / (a_p × f_n) (m/min) untuk pembubutan. Bandingkan nilai ini dengan v_c,opt Gilbert dan v_c,spindel; pilih nilai terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin bubut memiliki P_m = 7,5 kW (η_mt = 0,80 → P_net = 6,0 kW). Memotong baja k_c = 2.000 N/mm² memberi Q_max = (60.000 × 6,0)/2.000 = 180 cm³/min. Jika a_p = 3 mm dan f_n = 0,30 mm/rev, maka v_c,daya = 180 / (3 × 0,30) = 200 m/min [S-4]. Latihan: Hitung v_c,daya jika a_p dinaikkan menjadi 4 mm pada f_n sama (jawaban: 150 m/min).</p>
  <h4>Batas Cakupan</h4><p>Pada putaran rendah di bawah base speed motor, torsi maksimum menggantikan daya maksimum sebagai batas pembatas.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah wajib verifikasi sebelum produksi massal.</p>
  <h4>Kesalahan umum</h4><p>Memakai daya puncak (peak 30-min rating) mesin alih-alih daya kontinu (S1 continuous rating) untuk perencanaan produksi panjang.</p>
  </details>
  <details>
  <summary><h3>C. Metode tiga langkah pemilihan kombinasi (a_p, f, v_c) optimal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur standar optimasi industri tanpa perangkat lunak mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan optimal: maksimalkan a_p → maksimalkan f → optimalkan v_c menurut Gilbert [S-1].</p>
  <h4>Poin bahasan</h4><p>Rasional: urutan ini langsung diturunkan dari hierarki eksponen Taylor diperluas (p lebih kecil dari m lebih kecil dari n). Roughing dan finishing mengikuti aturan batas masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>v_c,final = min(v_c,opt ; v_c,daya ; v_c,spindel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: set a_p sebesar mungkin (dibatasi sisa bahan/kekakuan). Langkah 2: set f sebesar mungkin (dibatasi R_a pada finishing atau kekuatan tepi/chipbreaker pada roughing). Langkah 3: hitung v_c terbaik dalam jendela daya dan Gilbert [S-1][S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada roughing baja, a_p = 3 mm (sisa stok), f = 0,30 mm/rev (batas chipbreaker), lalu v_c dipilih min(v_min = 194, v_daya = 200, v_spindel = 235) = 194 m/min. Latihan: Mengapa langkah 1 selalu mendahulukan a_p daripada v_c? (jawaban: karena eksponen p paling kecil sehingga dampak buruk pada umur pahat paling minimal).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan optimasi stokastik multi-tujuan (NSGA-II) untuk lini transfer kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke penyusunan lembar kerja CNC pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih v_c dulu lalu memotong a_p kecil-kecil sehingga membutuhkan banyak pass dan waktu siklus lama.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi multi-variabel menggunakan spreadsheet sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membangun kalkulator otomatis agar insinyur tidak menghitung manual berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur kolom lembar kerja (input, kendala, output, dan grafik kurva U) untuk optimasi cepat [S-1][S-6].</p>
  <h4>Poin bahasan</h4><p>Pemisahan sel input (D, L, a_p, f, C, n, C_m, C_t, t_c, P_m), rumus turunan (n, Q, P_c, T, C_u, t_u), serta pemanfaatan fungsi Solver/Goal Seek sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>C_u(v_c) = kurva biaya; t_u(v_c) = kurva waktu siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel rentang v_c dari 50% hingga 150% v_min dengan langkah 10 m/min; plot grafik ganda C_u dan t_u terhadap v_c untuk meninjau ketajaman kurva di sekitar titik optimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva C_u di sekitar v_min = 194 m/min biasanya cukup landai (±10% v_c hanya menaikkan biaya 1–2%), sehingga insinyur bebas memilih angka bulat rapi (mis. 190 atau 200 m/min) tanpa kehilangan efisiensi nyata. Latihan: Sebutkan manfaat praktis dari sifat landai kurva biaya di sekitar v_min (jawaban: memberi toleransi penyesuaian parameter tanpa mengorbankan biaya unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kode VBA/makro khusus platform spreadsheet tertentu.</p>
  <h4>Keterkaitan</h4><p>Mendukung dokumentasi lembar proses standar di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap v_min = 194,37 m/min harus diketik persis sampai dua desimal di program CNC.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan katalog pabrikan alat potong sebagai titik awal</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan grafik dan rentang hijau/kuning/merah pada katalog Sandvik, Kennametal, atau Mitsubishi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak rekomendasi awal v_c, f, dan a_p katalog serta menyesuaikannya dengan kondisi mesin lokal [S-4].</p>
  <h4>Poin bahasan</h4><p>Memahami bahwa titik rekomendasi katalog umumnya didasarkan pada T ≈ 15 menit (kondisi kaku, material standar); cara mengoreksi turun 15–25% bila overhang panjang atau cekam kurang kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>k_corr = faktor koreksi kondisi bengkel (0,75–1,00).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_c,awal = v_c,katalog × k_corr. Setelah uji coba komponen pertama, periksa pola keausan dan bentuk geram sebelum mengunci parameter produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katalog menyarankan v_c = 250 m/min untuk baja 1045 (T ≈ 15 min) pada kondisi stabil. Untuk benda kerja tipis berpotensi bergetar, terapkan k_corr = 0,80 sehingga uji coba awal dimulai dari 200 m/min [S-4]. Latihan: Mengapa umur pahat aktual di bengkel kecil sering berbeda dari katalog pabrikan? (jawaban: perbedaan kekakuan mesin, kekerasan lot material, dan arah coolant).</p>
  <h4>Batas Cakupan</h4><p>Buku tidak mempromosikan satu merek pabrikan alat potong tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup blok optimasi sebelum memasuki eksekusi CNC pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rekomendasi maksimum katalog sebagai kecepatan wajib yang pasti aman pada semua mesin tua.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Implementasi Parameter pada Mesin CNC dan Lembar Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan angka parameter dari kertas perhitungan menjadi kode G/M aman, pengaturan tool offset, dan SOP operator.</p>
  <details>
  <summary><h3>A. Menerjemahkan v_c, n, dan f ke kode G-code (G96, G97, G98, G99)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan mode satuan yang dapat memicu tabrakan atau patah pahat instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan blok program bubut dan frais dasar yang sesuai satuan pemakanan dan batas spindel [S-4].</p>
  <h4>Poin bahasan</h4><p>Perbedaan G99 (mm/rev) vs G98 (mm/min) pada bubut; G94 (mm/min) vs G95 (mm/rev) pada frais; pasangan wajib G50 S_max sebelum G96 S_vc pada pembubutan.</p>
  <h4>Definisi &amp; notasi</h4><p>G96 = CSS (m/min); G97 = rpm konstan; G99 = mm/rev; G98/G94 = mm/min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Template aman bubut: G50 S2500 → G96 S200 M03 → G01 X... Z... F0.25 (dengan G99 aktif). Selalu cek apakah kontrol mesin dalam mode metrik (G21).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menulis F0.25 dalam mode G99 berarti 0,25 mm/rev (normal); bila keliru berada di mode G98 berarti 0,25 mm/min (berhenti merayap). Sebaliknya, menulis F250 di mode G99 akan membuat pahat menabrak benda kerja! Latihan: Hitung v_f saat G99 F0.20 aktif di n = 1.000 rpm (jawaban: 200 mm/min).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman makro parametrik atau siklus kaleng kompleks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan Bab 1 dan Bab 13 ke lantai mesin CNC.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengembalikan G97 sebelum mengganti ke operasi bor/ulir setelah pembubutan luar memakai G96.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi keausan (wear offset) untuk menjaga toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pertumbuhan VB secara bertahap dengan pergeseran dimensi benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran dimensi akibat keausan sisi VB dan mengatur kompensasi wear offset bertahap [S-3].</p>
  <h4>Poin bahasan</h4><p>Pada pembubutan luar, keausan VB menaikkan diameter benda kerja; operator perlu menggeser wear offset sumbu X negatif secara terkendali, sambil tetap mematuhi batas akhir umur VB_B = 0,30 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔX = koreksi offset diameter (mm); α_c = sudut bebas sisi (clearance angle, tipikal 5°–11°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran radial kira-kira Δr ≈ VB × tan(α_c), sehingga perubahan diameter ΔD ≈ 2 × VB × tan(α_c). Pada α_c = 7° dan VB = 0,20 mm: ΔD ≈ 0,049 mm (≈ 49 µm!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Toleransi poros adalah Ø50,00 ± 0,03 mm. Ketika VB mencapai 0,15 mm (α_c = 7°), diameter membesar sekitar 2 × 0,15 × tan(7°) ≈ 0,037 mm, cukup untuk mendorong poros keluar batas atas bila tidak dikompensasi [S-3]. Latihan: Hitung ΔD bila VB = 0,10 mm dan α_c = 11° (jawaban: ≈ 0,039 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pengukuran aktual memakai mikrometer/CMM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keausan Bab 3 ke pengendalian SPC dimensi di bengkel.</p>
  <h4>Kesalahan umum</h4><p>Terus-menerus menambal offset sumbu X melewati batas keausan aman tanpa mengindeks insert yang sudah tumpul.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen tool life counter otomatis di kontrol CNC</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fitur bawaan mesin agar penggantian preventif tidak bergantung ingatan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur ambang jumlah komponen atau menit potong pada tabel Tool Life Management CNC [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Penetapan batas maksimum berbasis perhitungan Weibull/block replacement (Bab 7.C); aktivasi panggilan insert cadangan otomatis (sister tool) untuk pemesinan tanpa awak (lights-out).</p>
  <h4>Definisi &amp; notasi</h4><p>N_limit = batas komponen aman per insert; Sister tool = nomor pahat cadangan identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur setting: (1) masukkan T_count = floor(t_ganti / t_part) ke counter mesin; (2) siapkan sister tool dengan offset terkalibrasi; (3) uji coba alarm perpindahan pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Bab 7.C, N_edge aman adalah 5 poros per mata potong pada R = 95%. Operator mengatur life counter T01 = 5 dan sister tool T11; setelah poros kelima selesai, mesin otomatis memanggil T11 tanpa menghentikan shift malam. Latihan: Mengapa sister tool wajib diukur offset-nya sebelum shift malam? (jawaban: untuk mencegah kesalahan dimensi saat perpindahan otomatis).</p>
  <h4>Batas Cakupan</h4><p>Tata letak menu Tool Life berbeda antar pengendali Fanuc, Siemens, dan Heidenhain.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan keandalan statistik Bab 7 di lini produksi.</p>
  <h4>Kesalahan umum</h4><p>Menyetel batas life counter lebih tinggi dari umur Weibull aman sehingga sister tool terlambat aktif.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari override feed/speed liar oleh operator</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar optimasi parameter tidak rusak akibat kebiasaan memutar tombol override.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang aturan standar rentang override aman dan pelaporan deviasi parameter [S-1].</p>
  <h4>Poin bahasan</h4><p>Risiko memutar spindel override ke 120% (memangkas umur pahat 50%!) atau feed override ke 50% (memicu rubbing dan work hardening); budaya komunikasi umpan balik operator ke programmer.</p>
  <h4>Definisi &amp; notasi</h4><p>O_S = Spindle override (%); O_F = Feed override (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dampak langsung O_S = 120% pada n = 0,25: umur pahat berubah menjadi (1 / 1,20)^4 ≈ 48,2% (kurang dari setengah!). Tetapkan batas disiplin 90–100% kecuali dalam uji coba terkontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operator menurunkan feed override ke 50% saat mendengar suara sedikit bising pada baja tahan karat; akibatnya f jatuh di bawah h_min, permukaan mengeras, dan insert rusak lebih cepat [S-2]. Latihan: Hitung sisa umur pahat bila O_S dinaikkan dari 100% ke 115% pada karbida n = 0,25 (jawaban: (1/1,15)^4 ≈ 57,2%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguncian perangkat lunak akses administrator kontrol CNC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori sensitivitas Taylor Bab 4 ke perilaku manusia di lantai pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengunci permanen tombol override tanpa menyediakan jalur laporan cepat bagi operator saat terjadi chatter mendadak.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi lembar parameter proses (setup sheet)</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh data pemotongan agar hasil dapat diulang lintas shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun setup sheet ringkas namun lengkap yang mencakup identitas pahat, parameter, coolant, dan umur target [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Isi minimum setup sheet: kode material &amp; kekerasan HB, nomor holder &amp; overhang maksimum, kode insert &amp; radius r_ε, parameter (v_c, n, f, a_p, a_e), mode coolant &amp; tekanan, batas R_a, dan target N_edge.</p>
  <h4>Definisi &amp; notasi</h4><p>SOP = prosedur operasi standar; Setup sheet = lembar acuan persiapan mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi tanda tangan ganda (programmer &amp; leader shift) setiap kali terjadi revisi v_c atau grade insert lebih dari 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah batch ulang 6 bulan kemudian menghasilkan cacat chatter hingga ditemukan overhang boring bar disetel 95 mm alih-alih 70 mm karena setup sheet lama tidak mencantumkan batas L_max. Latihan: Sebutkan 3 item wajib terkait umur pahat pada setup sheet (jawaban: batas N_edge/life counter, mode/tekanan coolant, dan kriteria visual inspeksi keausan).</p>
  <h4>Batas Cakupan</h4><p>Template visual tidak terikat satu sistem ERP tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup implementasi CNC sebelum beralih ke pemecahan masalah lapangan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan nilai v_c dan f hanya di dalam kode G-code tanpa menjelaskan alasan batas overhang dan coolant.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Troubleshooting Cepat Parameter di Lantai Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan pemecahan masalah terstruktur untuk enam kendala paling umum terkait kecepatan, pemakanan, dan umur pahat.</p>
  <details>
  <summary><h3>A. Masalah 1: Umur pahat terlalu pendek secara tiba-tiba</h3></summary>
  <p><strong>Catatan:</strong> Melacak penyebab turunnya umur pahat dari target Taylor secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pohon diagnosis 5 langkah saat insert aus atau patah jauh sebelum N_edge tercapai [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan berurutan: (1) periksa mode keausan dominan 10× (abrasi vs termal vs chipping); (2) cek apakah v_c/CSS/override menyimpang; (3) cek konsentrasi &amp; arah coolant; (4) cek kekakuan cekam/overhang; (5) cek lot kekerasan material baru.</p>
  <h4>Definisi &amp; notasi</h4><p>N_akt = jumlah komponen aktual per insert; N_target = target rencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika N_akt kurang dari 50% N_target: tahan produksi sejenak dan selesaikan langkah 1–5 sebelum mengganti ke insert merek lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Umur insert turun mendadak dari 40 pcs ke 12 pcs. Pemeriksaan 10× menunjukkan deformasi plastis ujung hidung; audit mesin mengungkap tombol spindle override tersangkut di 120% sejak uji coba sebelumnya. Latihan: Apa langkah pertama bila insert patah tanpa keausan flank? (jawaban: periksa overhang, kekakuan penjepitan, runout, dan kemungkinan tabrakan/chip recutting).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis kegagalan metalurgi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan matriks diagnosis Bab 3.E dengan realitas produksi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menurunkan v_c 40% atau mengganti merek insert sebelum mengecek apakah coolant tersumbat atau override berubah.</p>
  </details>
  <details>
  <summary><h3>B. Masalah 2: Geram panjang membelit benda kerja dan pahat</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan bentuk geram agar tidak merusak permukaan atau membahayakan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan f, a_p, dan geometri chipbreaker untuk memecah geram panjang tak terkendali [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Hubungan rasio pemakanan terhadap kedalaman potong dan peta daerah pematah geram (chipbreaking chart); mengapa geram panjang sering terjadi karena f terlalu kecil atau a_p lebih kecil dari r_ε.</p>
  <h4>Definisi &amp; notasi</h4><p>Chipbreaker = geometri penekuk geram pada bidang rake insert.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan solusi cepat: naikkan pemakanan f menuju tengah jendela chipbreaker → tambah a_p jika memungkinkan → arahkan tekanan coolant tinggi ke zona geram [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan baja karbon rendah pada f = 0,10 mm/rev dan a_p = 0,8 mm menghasilkan sarang burung geram panjang yang menggores permukaan. Menaikkan f ke 0,20 mm/rev dan a_p ke 1,5 mm langsung memecah geram menjadi bentuk 'C' pendek aman [S-2]. Latihan: Mengapa menaikkan f sering lebih ampuh memecah geram daripada menaikkan v_c? (jawaban: geram yang lebih tebal lebih kaku sehingga patah saat menekuk pada dinding chipbreaker).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan kelas chipbreaker mikro khusus dirujuk ke katalog dan Buku 76.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koreksi batas minimum a_p/f dari Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan feed saat geram membelit, yang justru menghasilkan geram pita tipis makin panjang.</p>
  </details>
  <details>
  <summary><h3>C. Masalah 3: Permukaan akhir kusam, bergaris, atau di luar toleransi R_a</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penyebab geometris dari penyebab adhesi/getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah buruknya R_a berasal dari f berlebih, BUE, chatter, atau insert aus [S-2].</p>
  <h4>Poin bahasan</h4><p>Cek nilai r_dev = R_a,aktual / R_a,teori (Bab 8.E). Bila r_dev rendah namun R_a gagal → turunkan f atau perbesar r_ε. Bila r_dev tinggi → bersihkan BUE (naikkan v_c), redam chatter, atau ganti insert.</p>
  <h4>Definisi &amp; notasi</h4><p>r_dev = rasio kekasaran aktual terhadap teoritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan terarah: kusam/sobek di v_c rendah → naikkan v_c; garis periodik diagonal → geser rpm 10–15%; garis melingkar kasar teratur → turunkan f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan aluminium 6061 menghasilkan R_a = 2,5 µm padahal R_a,teori = 0,6 µm. Visual menunjukkan tempelan aluminium di hidung insert (BUE). Menaikkan v_c dari 120 m/min ke 320 m/min langsung menurunkan R_a ke 0,7 µm [S-2]. Latihan: Tindakan apa yang tepat jika permukaan terasa seperti piringan hitam berpola rapi namun masih mengilap? (jawaban: turunkan f atau gunakan r_ε lebih besar/insert wiper).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter pemotongan, bukan kalibrasi alat ukur profilometer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil Bab 8.E dalam penanganan cacat harian.</p>
  <h4>Kesalahan umum</h4><p>Mengganti insert baru berkali-kali padahal masalahnya adalah f terlalu besar dibanding r_ε.</p>
  </details>
  <details>
  <summary><h3>D. Masalah 4: Benda kerja memuai dan dimensi meleset setelah dingin</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi penyimpangan toleransi mikro akibat panas yang masuk ke benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala ekspansi termal benda kerja dan menyusun penyesuaian parameter [S-1].</p>
  <h4>Poin bahasan</h4><p>Rumus ekspansi termal linier ΔL = L × α_CTE × ΔT. Pada aluminium (α_CTE ≈ 23×10⁻⁶ /°C), kenaikan suhu 10 °C pada poros Ø100 mm sudah mengubah ukuran 23 µm!</p>
  <h4>Definisi &amp; notasi</h4><p>α_CTE = koefisien muai panjang (1/°C); ΔT = selisih suhu part terhadap 20 °C (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ΔD = D × α_CTE × ΔT. Solusi: jaga ketajaman insert, gunakan coolant suhu stabil, atau sisakan waktu stabilisasi suhu sebelum pass finishing terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok aluminium sepanjang L = 200 mm memanas ke 38 °C (ΔT = +18 °C di atas suhu referensi 20 °C) saat frais kering. Pemuaian panjang ΔL = 200 × 23×10⁻⁶ × 18 ≈ 0,083 mm (83 µm!) [S-1]. Latihan: Hitung pemuaian poros baja (α_CTE = 12×10⁻⁶ /°C) Ø80 mm bila ΔT = +25 °C (jawaban: 0,024 mm = 24 µm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada benda kerja; ekspansi termal spindel CNC merupakan topik kalibrasi mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan neraca panas Bab 2.A dengan ketelitian dimensi finishing.</p>
  <h4>Kesalahan umum</h4><p>Menyesuaikan offset mesin di tengah proses panas sehingga ukuran awal shift berbeda jauh dengan ukuran saat mesin hangat.</p>
  </details>
  <details>
  <summary><h3>E. Masalah 5: Motor spindel kelebihan beban atau berhenti (overload)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kebutuhan daya dan torsi dengan mengorbankan MRR seminimal mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan parameter potong secara tepat ketika alarm spindle overload muncul [S-4].</p>
  <h4>Poin bahasan</h4><p>Karena P_c ∝ a_p × f × v_c × k_c, menurunkan parameter apa pun akan menurunkan daya. Prioritas: periksa ketumpulan insert terlebih dahulu (insert aus menaikkan k_c 20–30%), lalu turunkan v_c atau a_p sesuai batas torsi/daya.</p>
  <h4>Definisi &amp; notasi</h4><p>P_load = persen beban spindel di layar CNC (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target kerja kontinu aman: jaga pembacaan spindle load meter di bawah 75–85% pada roughing kontinu untuk memberi margin lonjakan lot material keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alarm overload muncul di 112% beban saat roughing baja. Penggantian insert tumpul menurunkan beban ke 88%; penurunan kecil a_p dari 3,5 mm ke 2,8 mm (−20%) menurunkannya lebih jauh ke ~70% aman [S-4]. Latihan: Mengapa mengecek ketajaman insert harus dilakukan sebelum menurunkan a_p saat spindle load naik? (jawaban: insert aus menaikkan gaya potong spesifik drastis tanpa manfaat produktivitas).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbaikan kelistrikan drive/inverter motor spindel.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali ke perhitungan daya dan torsi Bab 1.D serta Bab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beban spindel yang konsisten di 98–105% hingga motor tripping di tengah pemotongan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Studi Kasus Terpadu Optimasi Parameter Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penerapan menyeluruh dari seluruh rumus buku pada tiga studi kasus industri nyata.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Pembubutan poros baja karbon AISI 1045</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lengkap dari pemilihan v_c, daya, R_a, hingga biaya Gilbert untuk komponen poros otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan alur optimasi ujung-ke-ujung untuk pembubutan poros Ø60 mm → Ø52 mm sepanjang 180 mm [S-1][S-4][S-6].</p>
  <h4>Poin bahasan</h4><p>Tahap roughing (a_p = 3,5 mm, f_n = 0,28 mm/rev) dan finishing (a_p = 0,5 mm, r_ε = 0,8 mm, target R_a ≤ 1,6 µm); verifikasi daya mesin 7,5 kW; perhitungan v_min Gilbert dan kapasitas shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Taylor: n = 0,25, C = 350 m/min; C_m = 1,20 USD/min; C_t = 3,00 USD/edge; t_c = 1,5 min; t_h = 0,8 min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan langkah: (1) T_c = 3×(1,5 + 3,00/1,20) = 12,0 min → v_min = 350 / 12^0,25 ≈ 188 m/min; (2) cek daya roughing; (3) hitung f_max finishing dari Bab 8.B; (4) jumlahkan t_m dan N_shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil akhir: Roughing v_c = 188 m/min (n ≈ 997 rpm, Q = 184 cm³/min, P_c ≈ 6,1 kW → batas daya tercapai pada mesin 7,5 kW η=0,80 sehingga diturunkan aman ke v_c = 175 m/min, t_m = 0,69 min). Finishing r_ε = 0,8 mm, f_n = 0,16 mm/rev (R_a,teori = 1,0 µm). Total waktu siklus ~1,8 min/pcs [S-4][S-6]. Latihan: Hitung waktu potong roughing bila panjang poros menjadi 240 mm pada v_f = 260 mm/min (jawaban: 0,92 min).</p>
  <h4>Batas Cakupan</h4><p>Parameter akhir tetap wajib divalidasi dengan pemotongan uji coba benda pertama (first-article).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1, 4, 8, 12, 14, 15, dan 16 dalam satu perhitungan utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi batas daya mesin setelah mendapat angka v_min dari rumus Gilbert.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Frais kantong aluminium 6061-T6 ber-MRR tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan batas rpm spindel, penipisan geram, dan beban chip evacuation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang parameter frais sisi (side milling) untuk rumah sensor aluminium pada mesin 10.000 rpm [S-4].</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan kompensasi chip thinning a_e = 15% D_c; pembatasan rpm aktual di 9.500 rpm; verifikasi daya dan debit coolant; evaluasi cusp dinding dan evakuasi geram.</p>
  <h4>Definisi &amp; notasi</h4><p>End mill Ø12 mm 3-flute; a_p = 12 mm; a_e = 1,8 mm (15% D_c); target h_ex = 0,08 mm; k_c = 700 N/mm².</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor kompensasi: 2 × sqrt(0,15 × 0,85) = 0,714 → f_z = 0,08 / 0,714 ≈ 0,112 mm/tooth. v_f = 0,112 × 9.500 × 3 = 3.192 mm/min. Q = (12 × 1,8 × 3.192)/1000 ≈ 68,9 cm³/min [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil akhir: v_c aktual = (π×12×9.500)/1000 ≈ 358 m/min; daya bersih P_c = (68,9×700)/60.000 ≈ 0,80 kW (sangat ringan bagi spindel 10 kW). Waktu potong untuk lintasan 400 mm hanyalah 400 / 3.192 = 0,125 min (7,5 detik!) [S-4]. Latihan: Hitung P_c jika a_p dinaikkan ke 18 mm (jawaban: Q = 103,4 cm³/min → P_c ≈ 1,21 kW).</p>
  <h4>Batas Cakupan</h4><p>Belum menggunakan lintasan trochoidal adaptif penuh (cakupan Buku 77).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 12.B dan Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan strategi tanpa kompensasi chip thinning pada a_e 15% sehingga waktu potong membengkak hampir 40%.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Uji coba vendor insert (tool trial) berbasis data</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol evaluasi adil untuk membandingkan dua merek insert karbida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lembar uji perbandingan insert lama (A) vs kandidat baru (B) menggunakan kriteria ISO 3685 dan biaya per unit [S-3][S-6].</p>
  <h4>Poin bahasan</h4><p>Pengendalian variabel konstan (lot material sama, mesin sama, coolant sama, batas VB_B = 0,30 mm); pencatatan waktu potong, jumlah pcs/edge, dan perhitungan C_u serta USD/cm³.</p>
  <h4>Definisi &amp; notasi</h4><p>KPI uji: N_pcs/edge, Q (cm³/min), C_u (USD/pcs), dan mode keausan dominan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan minimal 3 replikasi mata potong untuk masing-masing merek agar hasil tidak tertipu oleh satu insert cacat acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: Merek A (C_t = 3,00 USD, v_c = 180 m/min, t_m = 2,0 min, N = 15 pcs/edge) vs Merek B (C_t = 4,50 USD, v_c = 220 m/min, t_m = 1,64 min, N = 14 pcs/edge). Dengan C_m = 1,50 USD/min, t_h = 0,5, t_c = 1,0: Merek A = 4,05 USD/pcs; Merek B = 3,64 USD/pcs (hemat 10,1% meski insert B 50% lebih mahal!) [S-6]. Latihan: Berapa penghematan untuk pesanan tahunan 10.000 pcs? (jawaban: 4.100 USD/tahun).</p>
  <h4>Batas Cakupan</h4><p>Pengujian vendor berskala besar membutuhkan kontrak kerahasiaan dan standar pengumpulan data pabrik.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan protokol ISO 3685 (Bab 5) dengan analisis titik impas (Bab 15.C).</p>
  <h4>Kesalahan umum</h4><p>Memilih insert termurah atau insert dengan N_pcs tertinggi tanpa menghitung perbedaan t_m dan biaya menit mesin.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi kritis kasus gagal: mengejar v_c ekstrem pada stainless 316L</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari pelajaran berharga dari kegagalan optimasi yang melampaui batas termal material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis mengapa menaikkan v_c 40% pada baja tahan karat justru menurunkan output harian [S-2].</p>
  <h4>Poin bahasan</h4><p>Studi kegagalan: operator menaikkan v_c dari 130 m/min ke 185 m/min pada stainless 316L demi mengejar target; akibatnya T anjlok dari 25 min ke 3 min, downtime ganti pahat memakan waktu lebih banyak daripada penghematan potong.</p>
  <h4>Definisi &amp; notasi</h4><p>t_u = t_h + t_m + (t_m/T)×t_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu siklus total t_u: pada kasus T anjlok terlalu tajam, suku (t_m/T)×t_c meledak melampaui penurunan t_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: t_h = 1,0 min, t_c = 2,0 min. Awal (v_c = 130, t_m = 2,5 min, T = 25 min): t_u = 1,0 + 2,5 + 0,10×2,0 = 3,70 min/pcs. Baru (v_c = 185, t_m = 1,76 min, T = 3 min): t_u = 1,0 + 1,76 + 0,587×2,0 = 3,93 min/pcs (lebih lambat dan insert habis 8× lebih cepat!) [S-6]. Latihan: Hitung peningkatan biaya insert per komponen bila C_t = 4 USD (jawaban: dari 0,40 menjadi 2,35 USD/pcs).</p>
  <h4>Batas Cakupan</h4><p>Menekankan pentingnya memahami posisi relatif terhadap T_p = (1/n − 1)×t_c.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pelajaran inti Bab 14 tentang zona Hi-E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan potong melewati v_max saat produksi macet tanpa memantau waktu ganti pahat kumulatif.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan metrik keberhasilan proyek optimasi parameter</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan KPI standar yang dapat dilaporkan insinyur proses kepada manajemen pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dashboard evaluasi empat metrik inti pasca-optimasi.</p>
  <h4>Poin bahasan</h4><p>Empat KPI terukur: (1) waktu siklus efektif t_eff (min/pcs); (2) biaya pemesinan per unit C_u (USD/pcs); (3) laju scrap/rework (%); (4) variabilitas umur pahat CV (%).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_eff = penghematan waktu (%); ΔC_u = penghematan biaya (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan kondisi awal (baseline) sebelum perubahan agar dampak finansial terverifikasi objektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek optimasi satu lini bubut poros berhasil memangkas t_eff sebesar 14%, menurunkan C_u sebesar 11%, menurunkan CV umur pahat dari 28% ke 12%, dan menjaga scrap di bawah 0,3% [S-1]. Latihan: Mengapa CV umur pahat penting dilaporkan selain penghematan biaya? (jawaban: menunjukkan kestabilan proses dan kesiapan otomatisasi sister tool).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metrik teknis pemesinan; perhitungan ROI korporat berada pada manajemen keuangan.</p>
  <h4>Keterkaitan</h4><p>Menuju bab sintesis dan tren masa depan di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan penghematan teoretis dari spreadsheet tanpa memvalidasinya terhadap data produksi aktual selama minimal 1 minggu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 20: Sintesis, Tren Digital, dan Jembatan ke Buku Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kerangka kerja parameter pemotongan serta meninjau arah modernisasi dan batasan menuju Buku 76 dan 77.</p>
  <details>
  <summary><h3>A. Daftar periksa terpadu penetapan parameter pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh buku menjadi alur kerja satu halaman siap pakai di lantai bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan checklist 8 langkah sistematis sebelum mengunci parameter operasi baru [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Urutan kerja: (1) identifikasi kelompok ISO &amp; kekerasan HB; (2) pilih strategi coolant; (3) tentukan a_p &amp; cek kekakuan L/D; (4) hitung f_max dari R_a atau chip thinning; (5) hitung v_min–v_max Gilbert; (6) cek daya/torsi/rpm maks; (7) uji coba &amp; inspeksi 10×; (8) kunci di setup sheet &amp; tool life counter.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur standar: ISO/HB → Coolant → a_p → f → v_c → P_c/M_c → Validasi → SOP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist ini sebagai gerbang wajib setiap kali meluncurkan program CNC komponen baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penerapan singkat: Sebelum merilis poros baru, insinyur memastikan seluruh 8 kotak tercentang termasuk pengecekan D_kritis G50, batas daya 75%, dan target N_edge Weibull 95%. Latihan: Urutkan tiga langkah prioritas saat hasil uji coba komponen pertama menghasilkan R_a buruk dan geram panjang (jawaban: evaluasi rasio r_dev, periksa BUE/v_c, lalu sesuaikan f terhadap jendela chipbreaker).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan fixture hidraulik atau manajemen persediaan gudang.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan operasional seluruh Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melompati tahap validasi inspeksi 10× dan pemantauan chip sebelum menjalankan produksi massal.</p>
  </details>
  <details>
  <summary><h3>B. Peran kembaran digital (digital twin) dan basis data pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pabrik modern menyimpan dan memperbarui konstanta Taylor secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur umpan balik data spindel dan sensor CNC untuk memperhalus tabel parameter pabrik [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengumpulan data beban spindel, waktu ganti pahat aktual, dan jumlah pcs/edge otomatis dari sistem MES/MTConnect; kalibrasi ulang konstanta C dan n pabrik tanpa uji laboratorium terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>MES = Manufacturing Execution System; MTConnect/OPC-UA = protokol komunikasi mesin CNC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsep siklus perbaikan berkelanjutan: nilai awal katalog → produksi aktual → rekam T dan VB aktual → perbarui tabel parameter internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pabrik mengintegrasikan data alarm life counter dan kode material ke basis data internal; dalam 6 bulan terlihat bahwa untuk baja paduan 4140 dari pemasok X, nilai C aktual 12% lebih rendah dari katalog, sehingga parameter otomatis dikoreksi. Latihan: Sebutkan satu keuntungan utama memiliki basis data Taylor internal dibanding bergantung pada katalog umum (jawaban: mencerminkan kekakuan mesin dan lot material nyata di pabrik sendiri).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur cloud computing atau implementasi kode OPC-UA.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis klasik 1907 (Taylor) dengan era manufaktur digital modern.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan ribuan baris data mesin tanpa menstandarkan pencatatan jenis material dan kriteria akhir umur pahat.</p>
  </details>
  <details>
  <summary><h3>C. Adaptif kontrol feed berbasis beban spindel real-time</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cara sistem modern menjaga ketebalan geram dan daya potong konstan saat a_p bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip dasar Adaptive Feed Control (AFC) untuk mencegah overload sekaligus mempercepat udara kosong [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengaturan feed otomatis saat end mill memotong material coran/tempa yang sisa bahannya tidak seragam; perlindungan pahat dari lonjakan torsi sekaligus pemangkasan waktu potong saat beban rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>AFC = Adaptive Feed Control; P_target = daya potong sasaran (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Logika kontrol sederhana: jika beban spindel kurang dari P_target → naikkan feed hingga batas f_max; jika beban lebih dari P_target → turunkan feed segera untuk mencegah patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotongan dinding coran yang ketebalannya bervariasi antara 2–6 mm, AFC menahan beban spindel di 65% dengan mempercepat feed saat tipis dan melambat saat tebal, memangkas waktu siklus 15–25% dengan umur pahat lebih awet. Latihan: Sebutkan satu risiko jika batas f_max atas AFC tidak dikunci pada finishing (jawaban: kekasaran permukaan melampaui batas R_a gambar).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan tuning PID pengontrol servo berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi optimasi statis Bab 16 dengan gambaran kontrol dinamis.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan batas bawah f_min saat memakai AFC sehingga material yang mengeras kerja justru digesek.</p>
  </details>
  <details>
  <summary><h3>D. Kesenjangan yang sengaja tidak dibahas dan riset lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas kejujuran ilmiah buku agar pembaca tidak menerapkan model melampaui asumsi dasarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi ekstrem di mana persamaan Taylor dan model klasik memerlukan pengujian khusus [S-3][S-5].</p>
  <h4>Poin bahasan</h4><p>Pemesinan mikro (kurang dari 10 µm), material komposit serat karbon (CFRP) yang mengalami delaminasi, pemesinan ultrasonik, dan paduan entropi tinggi; perlunya verifikasi empiris sesuai standar baru.</p>
  <h4>Definisi &amp; notasi</h4><p>CFRP = Carbon Fiber Reinforced Polymer; USM = Ultrasonic Machining.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menerapkan rumus buku pada material non-logam atau skala mikro, lakukan pencarian literatur telaah sejawat terbaru dan uji pendahuluan terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rumus kekasaran teoritis R_a = f²/(32r_ε) tidak dapat dipakai untuk memprediksi delaminasi serat saat mengebor CFRP karena mekanisme kerusakan utamanya adalah tarik-lepas serat, bukan aliran plastis logam. Latihan: Sebutkan satu alasan mengapa persamaan Taylor klasik kurang memadai untuk paduan komposit abrasif (jawaban: keausan murni abrasif tanpa mekanisme difusi termal dominan seperti logam).</p>
  <h4>Batas Cakupan</h4><p>Hanya menunjukkan batas domain; rincian teknologi komposit berada di cabang material.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca beralih ke dua buku lanjutan di rumpun CNC.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus pemotongan logam ke plastik termoplastik atau komposit serat karbon.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 76 (Material Pahat) dan Buku 77 (HSM)</h3></summary>
  <p><strong>Catatan:</strong> Menutup estafet parameter dengan peta bacaan berikutnya di rumpun Teknologi Pemesinan dan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterkaitan langsung hasil Buku 75 dengan pemilihan material pahat (Buku 76) dan strategi pemesinan cepat (Buku 77).</p>
  <h4>Poin bahasan</h4><p>Ringkasan koneksi: Buku 75 menjawab 'berapa v_c, f, a_p terbaik untuk pahat yang ada'; Buku 76 menjawab 'material pahat apa (HSS, karbida P/M/K, cermet, keramik, cBN, PCD) yang mampu mendorong batas C dan n lebih tinggi'; Buku 77 menjawab 'bagaimana lintasan trochoidal/HSC melipatgandakan MRR tanpa membebani suhu'.</p>
  <h4>Definisi &amp; notasi</h4><p>HSC/HSM = High-Speed Cutting/Machining; PCD = Polycrystalline Diamond.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta pengembangan kompetensi: kuasai parameter dasar (Buku 75) → optimalkan material dan pelapisan pahat (Buku 76) → terapkan strategi lintasan modern produktivitas tinggi (Buku 77).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh transisi: Saat perhitungan Gilbert pada baja keras 60 HRC menunjukkan karbida hanya bertahan 1 menit pada v_c = 120 m/min, Anda perlu melangkah ke Buku 76 untuk memilih insert cBN yang mengangkat eksponen n dari ~0,25 menjadi ~0,45–0,55 [S-5]. Latihan: Jika tujuan proyek adalah memangkas waktu pocket roughing di baja menggunakan a_e sangat kecil dan a_p penuh, buku mana yang menjadi rujukan utama? (jawaban: Buku 77 — Pemesinan Berkecepatan Tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci Buku 76 atau Buku 77 agar batas antar-buku tetap bersih.</p>
  <h4>Keterkaitan</h4><p>Menutup secara utuh rangkaian 20 bab Blueprint Buku 75.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari strategi HSM (Buku 77) tanpa menguasai konsep chip thinning dan sensitivitas Taylor (Buku 75).</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Primer</h2>
<ol>
<li><strong>[S-1]</strong> Groover, M. P. (2020). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (7th ed.). Hoboken, NJ: John Wiley &amp; Sons. (Fondasi parameter pemotongan, MRR, suhu potong, persamaan Taylor klasik dan diperluas, kekasaran permukaan teoritis, dan optimasi ekonomi Gilbert).</li>
<li><strong>[S-2]</strong> Kalpakjian, S., &amp; Schmid, S. R. (2020). <em>Manufacturing Engineering and Technology</em> (8th ed.). Harlow: Pearson. (Mekanisme keausan pahat, BUE, kejutan termal, pengerasan kerja, kekasaran permukaan aktual, fluida pendingin/MQL/kriogenik, dan karakteristik pemesinan per kelompok material).</li>
<li><strong>[S-3]</strong> International Organization for Standardization (1993). <em>ISO 3685:1993(E) — Tool-life testing with single-point turning tools</em> (2nd ed.). Geneva: ISO. (Kriteria keausan sisi VB_B = 0,30 mm dan VB_Bmax = 0,60 mm, kriteria kawah KT = 0,06 + 0,3f, batang uji 180–200 HB berdiameter awal minimum 100 mm, inspeksi awal 10×, laju alir coolant minimum, dan rujukan ISO 8688 untuk frais). <a href="https://www.researchgate.net/profile/Daniel_Krahmer/post/how_do_measure_tool_insert_wear/attachment/5a27cb07b53d2f0bba421018/AS%3A568520758042624%401512557319012/download/iso+3685.pdf">Teks PDF Referensi</a>.</li>
<li><strong>[S-4]</strong> Sandvik Coromant. <em>Milling Formulas and Definitions</em>. Diakses dari <a href="https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions">https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions</a>. (Rumus kecepatan potong <em>v<sub>c</sub></em>, diameter potong efektif <em>D<sub>cap</sub></em>, gerak makan meja <em>v<sub>f</sub></em>, MRR <em>Q</em>, daya bersih <em>P<sub>c</sub></em>, torsi <em>M<sub>c</sub></em>, dan penipisan geram radial <em>h<sub>ex</sub></em>/<em>h<sub>m</sub></em>).</li>
<li><strong>[S-5]</strong> MechToolsHub. <em>ISO 3685 Tool-Life Testing with Single-Point Turning Tools (Taylor Model) Reference Guide</em>. Diakses dari <a href="https://mechtoolshub.com/en/standards/iso-3685-tool-life">https://mechtoolshub.com/en/standards/iso-3685-tool-life</a>. (Rentang eksponen Taylor tipikal: HSS 0,10–0,15; karbida 0,20–0,40; keramik/cBN 0,40–0,60; serta ringkasan kriteria akhir umur ISO 3685).</li>
<li><strong>[S-6]</strong> Economics of Machining / Gilbert Optimum Cutting Speed Reference. Diakses dari <a href="https://optionalprovince.com/mechanical-engineering/glossary/economics-of-machining/">https://optionalprovince.com/mechanical-engineering/glossary/economics-of-machining/</a>. (Persamaan umur pahat biaya minimum <em>T<sub>c</sub></em> = (1/<em>n</em> − 1)(<em>t<sub>c</sub></em> + <em>C<sub>t</sub></em>/<em>C<sub>m</sub></em>), laju produksi maksimum <em>T<sub>p</sub></em> = (1/<em>n</em> − 1)<em>t<sub>c</sub></em>, dan rentang <em>High-Efficiency (Hi-E)</em>).</li>
</ol>
