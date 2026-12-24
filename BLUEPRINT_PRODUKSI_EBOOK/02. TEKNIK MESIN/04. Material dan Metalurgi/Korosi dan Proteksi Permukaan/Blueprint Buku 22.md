<h1>Proteksi Katodik dan Anodik</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 Teknik Mesin | Cabang 04 Material dan Metalurgi | Rumpun Korosi dan Proteksi Permukaan | Nomor Buku 22 | Edisi Blueprint v2 (Terverifikasi Python &amp; Standar 2024–2026).</p>

<p><strong>Batas Cakupan:</strong> Prinsip proteksi katodik: anoda korban (SACP) versus arus dipaksa (ICCP); pemilihan material anoda (magnesium, seng, aluminium; untuk ICCP: grafit, HSCI, dan MMO); potensial kritis dan pemantauan elektroda referensi; aplikasi pipa bawah tanah, dasar tangki timbun, struktur laut, dan proteksi internal; interferensi DC dan AC serta mitigasinya; proteksi anodik untuk baja tahan karat di lingkungan asam oksidatif pekat; komisioning, pemeliharaan, standar, dan seleksi ekonomi. TIDAK membahas korosi galvanik dasar (milik Buku 14), TIDAK membahas formulasi dan aplikasi pelapisan cat organik (milik Buku 21), dan TIDAK membahas inspeksi korosi mekanis/NDE pabrik penuh (milik Buku 23).</p>

<p><strong>Peta Sumber Primer &amp; Daftar Pustaka:</strong></p>
<ul>
<li><strong>Revie, R. W., &amp; Uhlig, H. H. (2008).</strong> <em>Corrosion and Corrosion Control: An Introduction to Corrosion Science and Engineering</em> (4th ed.). John Wiley &amp; Sons. ISBN 978-0-471-73279-2. (Rujukan Bab 1, 3, 4, 6, 7, 10, 12, 13, 16, 18, 19).</li>
<li><strong>Jones, D. A. (1996).</strong> <em>Principles and Prevention of Corrosion</em> (2nd ed.). Upper Saddle River, NJ: Prentice Hall. ISBN 978-0-13-359993-0. (Rujukan Bab 1, 2, 3, 4, 7, 10, 14, 16, 19).</li>
<li><strong>NACE SP0169-2024 (AMPP).</strong> <em>Control of External Corrosion on Underground or Submerged Metallic Piping Systems</em>. Association for Materials Protection and Performance (revisi 8 Mei 2024; menggantikan SP0169-2013). (Rujukan Bab 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 17, 18, 19).</li>
<li><strong>ISO 15589-1:2026.</strong> <em>Oil and gas industries including lower carbon energy — Cathodic protection of pipeline transportation systems — Part 1: On-land pipelines</em>. International Organization for Standardization (terbit 13 Juli 2026; menggantikan ISO 15589-1:2015). (Rujukan Bab 1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 17, 18, 19).</li>
<li><strong>ISO 15589-2:2024.</strong> <em>Oil and gas industries including lower carbon energy — Cathodic protection of pipeline transportation systems — Part 2: Offshore pipelines</em>. International Organization for Standardization. (Rujukan Bab 2, 3, 4, 5, 13, 18, 19).</li>
<li><strong>API 570 (5th ed., Feb 2024, Addendum 1 2025) &amp; API 653 (5th ed., Nov 2014, Addenda 1–4).</strong> American Petroleum Institute — rujukan batas cakupan inspeksi mekanis pipa dan dasar tangki timbun (Bab 11, 12, 18).</li>
</ul>

<details>
<summary><h2>Bab 1: Landasan Elektrokimia dan Prinsip Imunitas Katodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme termodinamika dan kinetika yang mendasari penurunan potensial struktur baja ke zona imun, membedakan proteksi katodik dari sekadar pelapisan pasif.</p>
  <details>
  <summary><h3>A. Polarisasi Katodik dan Pergeseran Potensial Korosi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada polarisasi katodik dan pergeseran potensial korosi dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan potensial–arus untuk menekan laju reaksi anodik baja karbon di lingkungan elektrolit.</p>
  <h4>Poin bahasan</h4><p>Reaksi pelarutan besi Fe menjadi Fe2+ dan reaksi reduksi oksigen/hidrogen; potensial korosi bebas E_corr; pergeseran potensial polarisasi katodik negatif (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>E_corr (potensial korosi bebas, mV vs CSE), E_p (potensial proteksi terpolarisasi, mV vs CSE), i_corr (rapat arus korosi, mA/m²), β_a dan β_c (kemiringan Tafel, mV/dekade).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut kinetika Tafel (Jones, 1996), laju pelarutan anodik turun eksponensial saat potensial bergeser negatif: log(i_a / i_corr) = (E - E_corr) / β_a. Langkah: (1) ukur E_corr awal; (2) hitung target ΔE = E_p - E_corr; (3) estimasi penurunan arus anodik i_a/i_corr.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja karbon di tanah lembap memiliki E_corr = -550 mV vs CSE dan β_a = 60 mV/dekade. Jika dipolarisasi ke E_p = -850 mV vs CSE (ΔE = -300 mV), maka log(i_a/i_corr) = -300/60 = -5, sehingga i_a turun menjadi 10^-5 kali laju korosi bebas. Latihan: hitung rasio i_a/i_corr jika β_a = 100 mV/dekade dan ΔE = -200 mV.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan polarisasi aktivasi besi dalam elektrolit homogen; tidak mengulang teori dasar sel galvanik bimetallik (milik Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi diagram Pourbaix di subbab B serta penentuan rapat arus desain di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap polarisasi -100 mV selalu menjamin laju korosi nol pada lingkungan bakteri pereduksi sulfat (SRB).</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Diagram Pourbaix Fe–H₂O untuk Zona Imun dan Pasif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interpretasi diagram pourbaix fe–h₂o untuk zona imun dan pasif dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan peta termodinamika potensial–pH untuk memetakan wilayah aman struktur baja dan baja tahan karat.</p>
  <h4>Poin bahasan</h4><p>Batas kesetimbangan Fe/Fe2+, Fe/Fe3O4, Fe/Fe2O3; perbedaan fundamental antara wilayah imun (proteksi katodik) dan wilayah pasif (proteksi anodik) (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>E_SHE (potensial terhadap elektroda hidrogen standar, V), pH (keasaman elektrolit), garis kesetimbangan evolusi hidrogen (H+/H2) pada suhu 25 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi potensial CSE ke SHE: E_SHE = E_CSE + 0,316 V (25 °C). Langkah: (1) konversi pembacaan lapangan CSE ke skala SHE; (2) plot titik (pH, E_SHE) pada diagram Pourbaix Fe–H₂O; (3) identifikasi apakah titik berada di zona imun, korosi, atau pasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Potensial pipa terpolarisasi -0,850 V vs CSE setara dengan E_SHE = -0,850 + 0,316 = -0,534 V. Pada tanah netral pH 7, titik (-0,534 V, pH 7) berada dekat batas bawah korosi Fe2+ dan di bawah potensial reduksi H+ (-0,414 V vs SHE), memicu risiko evolusi hidrogen bila terlalu negatif. Latihan: konversi -1,050 V vs CSE ke skala SHE.</p>
  <h4>Batas Cakupan</h4><p>Diagram Pourbaix hanya menunjukkan kecenderungan termodinamika pada 25 °C tanpa memberikan laju reaksi kinetika.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk memahami kriteria proteksi NACE SP0169-2024 di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan struktur aman hanya dari nilai pH tanpa mengonversi referensi elektroda lapangan ke SHE.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Dua Moda: Anoda Korban (SACP) dan Arus Dipaksa (ICCP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip kerja dua moda: anoda korban (sacp) dan arus dipaksa (iccp) dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sumber elektron dan tegangan pendorong pada sistem proteksi katodik galvanik versus arus paksa.</p>
  <h4>Poin bahasan</h4><p>Rangkaian tertutup sel proteksi katodik (anoda, katoda/struktur, elektrolit, konduktor logam balik); peran rectifier DC pada ICCP versus perbedaan potensial elektrokimia alami pada SACP (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>V_d (tegangan pendorong driving voltage, V), R_total (resistansi total rangkaian, Ω), I_cp (arus proteksi katodik total, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum Ohm rangkaian CP: I_cp = V_d / R_total. Pada SACP, V_d = |E_anoda - E_struktur_terpolarisasi|. Pada ICCP, V_d = V_rectifier - V_back_EMF. Langkah: (1) identifikasi sumber tegangan; (2) ukur resistansi elektrolit dan kabel; (3) hitung arus keluaran maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Anoda Mg potensial tinggi (-1,75 V vs CSE) melindungi pipa pada -0,85 V vs CSE memberikan V_d = 0,90 V. Dengan resistansi rangkaian total 3,0 Ω, arus per anoda adalah I = 0,90 / 3,0 = 0,30 A. Latihan: hitung arus keluaran anoda seng (-1,05 V vs CSE) pada resistansi total yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci pemilihan paduan anoda korban ada di Bab 3–4, sedangkan komponen rectifier ICCP dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori elektrokimia Bab 1 dengan arsitektur perangkat keras Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang rectifier dengan polaritas terbalik sehingga struktur pipa berubah menjadi anoda dan terkorosi cepat.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Proteksi Katodik versus Proteksi Anodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan proteksi katodik versus proteksi anodik dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilah strategi elektrokimia berdasarkan sifat pasivasi logam dan keasaman media.</p>
  <h4>Poin bahasan</h4><p>Kurva polarisasi anodik logam aktif–pasif; rapat arus pasivasi kritis i_crit dan rapat arus pasif i_pass; risiko kegagalan akibat hilangnya film pasif (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>E_pp (potensial pasivasi primer, V), E_pit (potensial pitting/transpasif, V), i_crit (rapat arus kritis, A/m²), i_pass (rapat arus pasif, A/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) periksa apakah paduan memiliki daerah pasif lebar (seperti baja tahan karat 304/316 di asam sulfat pekat); (2) pastikan ion klorida rendah agar tidak memicu pitting; (3) jika logam aktif atau media tanah/air laut, pilih proteksi katodik.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki asam sulfat 98% dari baja tahan karat 316L membutuhkan lonjakan arus awal besar untuk melewati i_crit lalu hanya memerlukan rapat arus sangat kecil (i_pass) pada zona pasif. Sebaliknya, pipa baja karbon di tanah liat tidak memiliki kurva aktif–pasif sehingga wajib memakai proteksi katodik. Latihan: buat tabel keputusan 4 kriteria antara CP dan proteksi anodik.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain perangkat proteksi anodik dibahas penuh pada Bab 16; subbab ini hanya membandingkan prinsip dasarnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan lintas bab ketika memasuki Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan proteksi anodik pada baja karbon di air laut yang mengandung klorida tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Peran Pelapis Organik dalam Sinergi Proteksi Katodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran pelapis organik dalam sinergi proteksi katodik dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh efisiensi pelapis (coating breakdown factor) terhadap kebutuhan arus proteksi struktur.</p>
  <h4>Poin bahasan</h4><p>Konsep pelapis sebagai penghalang primer dan CP sebagai pengaman sekunder pada cacat holiday; peningkatan faktor kerusakan pelapis seiring umur desain (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>f_cb (faktor kerusakan pelapis, tanpa satuan 0–1), A_total (luas permukaan luar struktur, m²), A_bare_eq (luas permukaan telanjang ekuivalen, m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas telanjang ekuivalen: A_bare_eq = A_total × f_cb. Langkah: (1) tentukan jenis pelapis (FBE, 3LPE, coal tar enamel); (2) pilih f_cb awal dan akhir umur desain menurut ISO 15589-1:2026; (3) hitung A_bare_eq untuk estimasi arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa 3LPE berdiameter 0,30 m dan panjang 1.000 m memiliki A_total = π × 0,30 × 1.000 = 942,5 m². Jika f_cb desain = 0,05 (5%), maka A_bare_eq = 942,5 × 0,05 = 47,12 m². Latihan: bandingkan A_bare_eq untuk f_cb = 0,01 (kondisi awal) dan f_cb = 0,10 (akhir umur 30 tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia formulasi cat atau prosedur pengecatan lapangan (milik Buku 21).</p>
  <h4>Keterkaitan</h4><p>Parameter A_bare_eq langsung digunakan untuk menghitung kebutuhan arus I_req pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pelapis baru memiliki f_cb = 0 sehingga meniadakan sistem proteksi katodik sepenuhnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kebutuhan Arus Desain dan Karakteristik Elektrolit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kebutuhan arus total sistem proteksi katodik berdasarkan luas permukaan, kerusakan pelapis, dan kondisi elektrolit tanah maupun air laut.</p>
  <details>
  <summary><h3>A. Pengukuran Resistivitas Tanah dengan Metode Wenner Empat Pin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran resistivitas tanah dengan metode wenner empat pin dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan survei geolistrik Wenner untuk memetakan korosivitas tanah sepanjang jalur pipa.</p>
  <h4>Poin bahasan</h4><p>Susunan empat elektroda segaris berjarak sama a; efek lapisan tanah bertingkat dan kadar air musiman (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ (resistivitas tanah, Ω·cm atau Ω·m), a (jarak antar-pin elektroda, m atau cm), R (pembacaan resistansi alat ukur, Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Wenner: ρ = 2 · π · a · R. Jika a dalam meter dan R dalam Ω, hasil ρ dalam Ω·m (kalikan 100 untuk Ω·cm). Langkah: (1) tancapkan 4 pin segaris pada kedalaman ≤ a/20; (2) ukur R pada beberapa spasi a (1 m, 2 m, 4 m); (3) klasifikasikan korosivitas tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan spasi a = 2,0 m dan pembacaan R = 15 Ω, resistivitas tanah adalah ρ = 2 × π × 2,0 × 15 = 188,5 Ω·m (18.850 Ω·cm), tergolong korosif ringan. Pada spasi a = 2,0 m dengan R = 1,2 Ω, ρ = 15,1 Ω·m (1.508 Ω·cm), sangat korosif. Latihan: hitung ρ untuk a = 3 m dan R = 4,5 Ω.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengukuran resistivitas tanah untuk desain CP; metode Barnes layer hanya dibahas sekilas pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Nilai ρ menjadi input langsung bagi perhitungan resistansi anoda ke tanah (Dwight) di Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembacaan saat musim kemarau ekstrem tanpa memperhitungkan penurunan resistivitas saat tanah jenuh hujan.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Arus Desain untuk Tanah, Air Tawar, dan Air Laut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rapat arus desain untuk tanah, air tawar, dan air laut dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai rapat arus proteksi (i_d) berdasarkan jenis elektrolit, temperatur, dan keberadaan oksigen terlarut.</p>
  <h4>Poin bahasan</h4><p>Pengaruh salinitas, pH, aliran air, dan keberadaan bakteri SRB terhadap peningkatan kebutuhan rapat arus katodik (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>i_d (rapat arus desain, mA/m²), i_mean (rapat arus rata-rata umur desain, mA/m²), i_final (rapat arus akhir polarisasi, mA/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) tentukan zona lingkungan (tanah aerasi, rawa anaerob, air laut tropis); (2) gunakan rentang standar (contoh: tanah netral 10–25 mA/m², air laut bergerak 70–150 mA/m²); (3) terapkan faktor keamanan bila terdapat aliran tinggi atau suhu di atas 30 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja karbon terlapisi di tanah netral beresistivitas 2.500 Ω·cm menggunakan i_d = 20 mA/m². Jika segmen yang sama melintasi muara payau beroksigen, i_d harus dinaikkan ke kisaran 60–100 mA/m² agar tetap terpolarisasi penuh. Latihan: tentukan rapat arus desain untuk pipa bawah tanah di zona anaerob kaya SRB.</p>
  <h4>Batas Cakupan</h4><p>Data rapat arus khusus air laut dalam dengan kedalaman &gt;100 m mengacu ke Bab 13 dan ISO 15589-2:2024.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil survei lingkungan dengan rumus kebutuhan arus total I_req pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rapat arus air tawar yang rendah untuk struktur baja yang terendam arus pasang surut air laut.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Kebutuhan Arus Proteksi Total (I_req)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perhitungan kebutuhan arus proteksi total (i_req) dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus proteksi total untuk pipa dan tangki dengan memperhitungkan faktor kerusakan pelapis.</p>
  <h4>Poin bahasan</h4><p>Formula kebutuhan arus dasar, arus awal polarisasi, arus rata-rata umur desain, dan arus akhir umur (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>I_req (kebutuhan arus total, A), A (luas permukaan terbasahi/terkubur, m²), i_d (rapat arus desain, A/m²), f_cb (faktor kerusakan pelapis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus desain: I_req = A × i_d × f_cb. Untuk pipa silinder: A = π × d × L. Langkah: (1) hitung luas permukaan luar; (2) konversi i_d dari mA/m² ke A/m² (bagi 1.000); (3) kalikan dengan f_cb sesuai tahap umur (awal, rata-rata, akhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja d = 0,30 m, L = 1.000 m memiliki A = 942,5 m². Dengan i_d = 20 mA/m² (0,020 A/m²) dan f_cb = 0,05, diperoleh I_req = 942,5 × 0,020 × 0,05 = 0,942 A (942 mA). Jika pada akhir umur 25 tahun f_cb naik menjadi 0,15, maka I_req naik tiga kali lipat menjadi 2,827 A. Latihan: hitung I_req untuk pipa d = 0,50 m, L = 2.000 m, i_d = 15 mA/m², dan f_cb = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan arus hilang akibat kontak tak sengaja dengan struktur asing (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Hasil I_req menjadi input langsung untuk penentuan jumlah anoda korban di Bab 4 dan kapasitas rectifier di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi mA/m² ke A/m² sehingga ukuran kapasitas anoda meleset 1.000 kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Pengaruh Temperatur dan Kandungan Sulfat terhadap Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi pengaruh temperatur dan kandungan sulfat terhadap arus dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkoreksi rapat arus desain pada pipa berfluida panas dan tanah dengan aktivitas mikrobiologis tinggi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan difusi oksigen dan penurunan resistivitas tanah akibat kenaikan suhu; kriteria potensi negatif tambahan pada lingkungan anaerob (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>T_op (suhu operasi dinding luar pipa, °C), k_T (faktor koreksi suhu), C_SO4 (konsentrasi sulfat tanah, mg/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi: (1) identifikasi suhu operasi maksimum dinding luar pipa; (2) untuk suhu di atas 25 °C, tambahkan kebutuhan rapat arus sekitar 1 mA/m² per kenaikan 1 °C (atau gunakan kurva spesifik pelapis); (3) evaluasi risiko korosi mikrobial (MIC) bila SO4 tinggi dan tanah anaerob.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa transmisi minyak panas beroperasi pada T_op = 60 °C (ΔT = 35 °C di atas referensi 25 °C). Selain mempercepat degradasi pelapis, peningkatan suhu menurunkan resistivitas tanah sekitar 2% per °C, sehingga arus desain perlu ditingkatkan secara konservatif dibandingkan pipa air bersuhu ruang. Latihan: diskusikan mengapa kriteria -850 mV digeser ke -950 mV pada zona anaerob.</p>
  <h4>Batas Cakupan</h4><p>Analisis kimia laboratorium mikrobiologi tanah tidak dirinci di buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan desain untuk segmen pipa panas di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan degradasi termal pelapis saat menghitung I_req akhir umur pipa panas.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi Arus Pengujian Lapangan (Current Requirement Test)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alokasi arus pengujian lapangan (current requirement test) dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji injeksi arus sementara untuk memvalidasi rapat arus desain berbasis data aktual.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sumber DC portabel dan groundbed sementara; pengukuran pergeseran potensial ΔE pada beberapa titik uji sepanjang jalur pipa (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>I_test (arus uji sementara, A), ΔE_test (pergeseran potensial akibat uji, mV), L_spread (jarak sebaran proteksi efektif, km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur potensial natural E_native di setiap titik uji; (2) injeksikan arus sementara I_test dengan interrupter siklus ON/OFF; (3) catat potensial ON dan instant-off; (4) interpolasi arus desain yang cukup menggeser seluruh segmen ke kriteria proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji arus sementara dengan I_test = 2,5 A, potensial instant-off pipa sejauh 1,5 km bergeser dari -580 mV menjadi -890 mV vs CSE (ΔE = -310 mV), namun pada jarak 3 km hanya bergeser ke -760 mV. Hasil ini menunjukkan perlunya penyesuaian titik drainase atau penambahan stasiun ICCP kedua. Latihan: buat urutan pencatatan data ON/OFF 4 detik / 1 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan desain konseptual penuh tetapi berfungsi sebagai kalibrasi lapangan sebelum instalasi permanen.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan prosedur komisioning di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membaca potensial ON saat uji sementara sebagai potensial terpolarisasi tanpa mengoreksi jatuh tegangan IR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Anoda Korban (SACP): Material dan Karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat elektrokimia, kapasitas arus praktis, dan efisiensi pemanfaatan tiga keluarga utama anoda korban: magnesium, seng, dan aluminium.</p>
  <details>
  <summary><h3>A. Anoda Magnesium: Paduan M1C Standar dan Potensial Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anoda magnesium: paduan m1c standar dan potensial tinggi dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kinerja anoda magnesium pada tanah beresistivitas sedang hingga tinggi.</p>
  <h4>Poin bahasan</h4><p>Komposisi paduan AZ63 (standar, -1,55 V vs CSE) dan M1C potensial tinggi (-1,75 V vs CSE); pengaruh pengotor besi, nikel, dan tembaga terhadap efisiensi arus (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>C_Mg (kapasitas elektrokimia praktis Mg, A·h/kg), u_Mg (faktor utilisasi massa, tanpa satuan), E_oc (potensial rangkaian terbuka, V vs CSE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai tipikal desain: kapasitas praktis Mg sekitar 1.100 A·h/kg (efisiensi ~50% dari kapasitas teoretis 2.200 A·h/kg) dengan faktor utilisasi u = 0,50 hingga 0,85 tergantung geometri. Langkah: (1) periksa resistivitas tanah; (2) pilih paduan Mg jika ρ tanah &gt; 1.500 Ω·cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tanah beresistivitas 4.000 Ω·cm, anoda magnesium potensial tinggi (-1,75 V vs CSE) menghasilkan tegangan pendorong 0,90 V terhadap baja pada -0,85 V, tiga kali lebih besar dibandingkan anoda seng (-1,05 V vs CSE, driving voltage hanya 0,20 V). Latihan: bandingkan efisiensi anoda Mg bila terdapat kontaminasi besi berlebih.</p>
  <h4>Batas Cakupan</h4><p>Tidak direkomendasikan untuk air laut karena laju konsumsi sendiri terlalu cepat dan potensi over-protection pada pelapis.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan massa anoda Mg pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang anoda magnesium langsung di tanah tanpa kantong backfill khusus sehingga cepat terpasivasi.</p>
  </details>
  <details>
  <summary><h3>B. Anoda Seng (Zinc) untuk Tanah Rendah Resistivitas dan Air Laut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anoda seng (zinc) untuk tanah rendah resistivitas dan air laut dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas operasional anoda seng berdasarkan temperatur dan komposisi kimia elektrolit.</p>
  <h4>Poin bahasan</h4><p>Kemurnian tinggi Type II (tanah) dan Type I (air laut); fenomena pembalikan polaritas seng terhadap baja di air tawar panas di atas 60 °C (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>C_Zn (kapasitas arus praktis Zn, ~780 A·h/kg), u_Zn (faktor utilisasi, 0,85–0,90), E_Zn (potensial -1,05 hingga -1,10 V vs CSE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) pastikan ρ tanah &lt; 1.500 Ω·cm; (2) verifikasi suhu operasi struktur &lt; 50 °C untuk mencegah pembalikan polaritas; (3) pastikan kandungan karbonat dan fosfat tidak memicu pasivasi permukaan seng.</p>
  <h4>Contoh &amp; latihan</h4><p>Anoda seng memiliki kapasitas praktis 780 A·h/kg dengan efisiensi ~95% di air laut. Karena tegangan pendorongnya kecil (~0,25 V), anoda seng aman dari risiko evolusi hidrogen berlebih pada baja kekuatan tinggi maupun kerusakan pelepasan katodik pelapis. Latihan: jelaskan mekanisme pembalikan polaritas Zn–Fe pada tangki air panas 70 °C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi proteksi katodik arus; pelapisan galvanis celup panas dibahas di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan paduan Al-Zn-In pada subbab C dan perhitungan massa Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan anoda seng pada pipa berfluida panas 75 °C tanpa verifikasi risiko pembalikan potensial.</p>
  </details>
  <details>
  <summary><h3>C. Anoda Aluminium (Al-Zn-In) untuk Lingkungan Laut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anoda aluminium (al-zn-in) untuk lingkungan laut dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme aktivasi paduan aluminium agar tidak terpasivasi di air laut.</p>
  <h4>Poin bahasan</h4><p>Peran unsur pemadu seng dan indium dalam memecah lapisan oksida Al2O3 alami; kapasitas elektrokimia tinggi dan rasio daya per berat unggul (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>C_Al (kapasitas arus praktis Al-Zn-In, 2.000–2.500 A·h/kg), u_Al (faktor utilisasi, 0,80–0,85), E_Al (-1,05 hingga -1,10 V vs CSE / -1,05 V vs Ag/AgCl).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan hanya pada air laut atau lumpur laut berklorida cukup; (2) perhatikan penurunan kapasitas pada lumpur laut anaerob hangat; (3) hitung penghematan berat struktur anjungan dibandingkan seng.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melindungi struktur laut berarus 5 A selama 20 tahun, kapasitas praktis Al-Zn-In (2.000 A·h/kg) membutuhkan massa jauh lebih ringan dibanding seng (780 A·h/kg), memangkas beban mati pada kaki anjungan lepas pantai. Latihan: identifikasi alasan mengapa anoda Al murni gagal bekerja di tanah biasa.</p>
  <h4>Batas Cakupan</h4><p>Rincian penempatan bracelet anode di pipa bawah laut dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Input langsung ke formulasi massa dan jumlah anoda pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang anoda aluminium di tanah kering atau air tawar rendah klorida sehingga permukaannya terpasivasi.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi dan Fungsi Backfill Kimia pada Anoda Tanah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada komposisi dan fungsi backfill kimia pada anoda tanah dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang komposisi backfill gipsum–bentonit–natrium sulfat untuk menjaga kinerja anoda bawah tanah.</p>
  <h4>Poin bahasan</h4><p>Peran gipsum (CaSO4) mencegah pasivasi, bentonit menahan kelembapan dan menurunkan resistansi kontak, serta natrium sulfat meningkatkan konduktivitas (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_bf (resistivitas backfill, ~50 Ω·cm saat jenuh), W_bf (massa backfill per kemasan anoda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komposisi standar untuk anoda Mg dan Zn: 75% gipsum, 20% bentonit, dan 5% natrium sulfat. Langkah: (1) pastikan kantong permeabel terisi merata; (2) siram air bersih setelah penanaman sebelum urugan akhir agar aktif lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Anoda Mg telanjang berdiameter 10 cm yang ditanam di tanah beresistivitas 5.000 Ω·cm akan memiliki resistansi tinggi; penambahan backfill berdiameter efektif 25 cm menurunkan resistansi anoda ke tanah secara signifikan karena memperbesar jari-jari konduktif efektif di sekeliling anoda. Latihan: jelaskan efek bila backfill dibiarkan kering sebelum penyambungan kabel.</p>
  <h4>Batas Cakupan</h4><p>Backfill karbon/coke breeze khusus untuk anoda ICCP dibahas pada Bab 6, bukan di subbab ini.</p>
  <h4>Keterkaitan</h4><p>Diameter efektif kemasan backfill langsung memengaruhi rumus Dwight di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menanam anoda Mg masih terbungkus kantong plastik kedap air pengiriman.</p>
  </details>
  <details>
  <summary><h3>E. Geometri Anoda: Batang, Bracelet, Pita (Ribbon), dan Pelat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada geometri anoda: batang, bracelet, pita (ribbon), dan pelat dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan bentuk fisik anoda terhadap keterbatasan ruang dan kebutuhan distribusi arus.</p>
  <h4>Poin bahasan</h4><p>Karakteristik anoda batang (prepackaged rod), anoda gelang (bracelet), anoda pita (zinc/magnesium ribbon) untuk jalur sempit atau casing, dan anoda pelat untuk lambung kapal (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>L_a (panjang anoda, m), d_a (diameter efektif anoda/backfill, m), A_a (luas permukaan aktif anoda, m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih bracelet untuk pipa bawah laut agar tidak mengganggu bentangan; (2) pilih ribbon untuk pipa paralel di dalam parit sempit atau di bawah pelat dasar tangki; (3) pastikan inti baja galvanis tertanam kuat hingga akhir umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa transmisi laut d = 0,5 m menggunakan anoda bracelet Al-Zn-In yang dililitkan rapat di sekeliling lapisan beton pemberat setiap jarak 10–15 batang pipa, sehingga bebas dari risiko tersangkut jangkar kapal. Latihan: pilih geometri anoda paling tepat untuk ruang annular di dalam casing penyeberangan jalan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan resistansi listrik spesifik untuk setiap geometri dirinci pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pilihan material Bab 3 dengan aplikasi struktur spesifik Bab 11–13.</p>
  <h4>Kesalahan umum</h4><p>Memasang anoda batang menonjol di jalur lintasan pipa laut tanpa perlindungan mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Desain Kuantitatif Sistem Anoda Korban (SACP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kebutuhan arus dan karakteristik material menjadi hitungan pasti massa anoda, resistansi ke tanah, keluaran arus, dan umur layanan.</p>
  <details>
  <summary><h3>A. Persamaan Massa Total Anoda Korban dan Umur Desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada persamaan massa total anoda korban dan umur desain dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan massa bersih anoda untuk memenuhi arus proteksi selama masa layanan target.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday untuk konsumsi elektrokimia anoda; integrasi efisiensi elektrokimia dan faktor utilisasi massa (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>M_tot (massa total anoda minimum, kg), I_req (arus desain rata-rata, A), T (umur desain, tahun), 8.760 (jam/tahun), C (kapasitas elektrokimia praktis, A·h/kg), u (faktor utilisasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus utama: M_tot = (I_req × T × 8.760) / (C × u). Langkah: (1) tetapkan I_req dan umur desain T; (2) masukkan nilai C dan u sesuai paduan; (3) bulatkan jumlah unit anoda N_m = ceil(M_tot / m_unit).</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur laut membutuhkan I_req = 5,0 A selama T = 20 tahun (total muatan 5 × 20 × 8.760 = 876.000 A·h). Dengan Al-Zn-In (C = 2.000 A·h/kg, u = 0,85), massa minimum adalah 876.000 / 1.700 = 515,3 kg. Dengan seng (C = 780 A·h/kg, u = 0,90), massa minimum melonjak menjadi 876.000 / 702 = 1.247,9 kg. Latihan: hitung massa anoda Mg untuk I_req = 0,5 A selama 15 tahun dengan C = 1.100 A·h/kg dan u = 0,50 (target: 119,5 kg).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan massa harus selalu dipasangkan dengan pemeriksaan keluaran arus maksimum di subbab B.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat lulus verifikasi desain pada Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor utilisasi u sehingga anoda habis sebelum akhir umur karena inti baja terlepas lebih awal.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Dwight untuk Resistansi Anoda Vertikal Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rumus dwight untuk resistansi anoda vertikal tunggal dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi listrik satu anoda silinder vertikal ke tanah homogen.</p>
  <h4>Poin bahasan</h4><p>Persamaan Dwight dan pengaruh dominan panjang anoda dibandingkan diameternya terhadap penurunan resistansi (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>R_v (resistansi anoda vertikal ke tanah, Ω), ρ (resistivitas tanah, Ω·cm), L (panjang anoda/backfill, cm), d (diameter anoda/backfill, cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Dwight (satuan cm dan Ω·cm): R_v = (ρ / (2πL)) × [ln(8L / d) - 1]. Langkah: (1) konversi panjang dan diameter backfill ke cm; (2) evaluasi logaritma natural; (3) periksa apakah arus per anoda I_a = V_d / R_v mencukupi.</p>
  <h4>Contoh &amp; latihan</h4><p>Anoda Mg prepackaged berpanjang L = 76 cm dan diameter d = 20 cm ditanam di tanah ρ = 2.000 Ω·cm. Nilai 8L/d = 30,4; ln(30,4) - 1 = 2,414. Maka R_v = (2.000 / (2π × 76)) × 2,414 = 10,11 Ω. Dengan driving voltage 0,90 V, arus tunggal I_a = 0,90 / 10,11 = 0,089 A (89 mA). Latihan: hitung R_v jika panjang L digandakan menjadi 152 cm pada diameter tetap.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Dwight berlaku untuk anoda terendam cukup dalam; koreksi anoda horizontal atau dangkal diuraikan di literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah jumlah anoda dikendalikan oleh kebutuhan massa (N_m) atau keluaran arus (N_i).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan ρ dalam Ω·m dengan panjang L dalam cm sehingga resistansi meleset 100 kali.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Resistansi Anoda Paralel (Faktor Interferensi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada koreksi resistansi anoda paralel (faktor interferensi) dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi efektif sekumpulan anoda yang saling berdekatan dalam satu anoda bed.</p>
  <h4>Poin bahasan</h4><p>Fenomena interferensi medan arus antar-anoda; peran jarak spasi S terhadap faktor efisiensi susunan F (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>R_n (resistansi total n anoda paralel, Ω), R_v (resistansi anoda tunggal, Ω), n (jumlah anoda), F (faktor interferensi &gt; 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R_n = (R_v / n) × F. Pada jarak spasi S kecil (mis. 1,5 m), medan listrik saling menumpuk sehingga F naik (bisa 1,2–1,5). Langkah: (1) hitung R_v tunggal; (2) pilih spasi minimum 3–5 m; (3) kalikan (R_v / n) dengan faktor koreksi F.</p>
  <h4>Contoh &amp; latihan</h4><p>Sepuluh anoda identik beresistansi tunggal 10 Ω memiliki resistansi ideal paralel 1,0 Ω. Jika ditanam terlalu rapat sehingga faktor interferensi F = 1,35, resistansi efektif menjadi 1,35 Ω, menurunkan keluaran arus total sebesar 26% dari perkiraan ideal. Latihan: bandingkan efisiensi penanaman anoda spasi 1,5 m versus spasi 5 m.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interferensi internal satu anoda bed; interferensi antar-struktur dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Dipakai pula untuk desain groundbed ICCP vertikal di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan resistansi n anoda paralel selalu tepat R_v / n tanpa koreksi interferensi.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Pengendali: Jumlah Anoda Berbasis Massa vs Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria pengendali: jumlah anoda berbasis massa vs arus dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jumlah akhir anoda dengan mengambil nilai terbesar dari kendala massa dan kendala keluaran arus.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kasus soil resistivity tinggi (biasanya dikendalikan arus) versus resistivity rendah (biasanya dikendalikan massa) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>N_m (jumlah minimum dari kriteria massa), N_i (jumlah minimum dari kriteria arus = ceil(I_req / I_a)), N_final = max(N_m, N_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung N_m dari persamaan massa Faraday; (2) hitung arus per anoda I_a = V_d / R_a dan peroleh N_i; (3) tetapkan N_final = max(N_m, N_i); (4) hitung ulang umur layanan aktual jika N_final &gt; N_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu pipa membutuhkan I_req = 0,5 A selama 15 tahun di tanah korosif, N_m mungkin hanya 8 unit anoda Mg 15 kg (total ~120 kg). Namun jika resistansi tanah membuat setiap anoda hanya mengeluarkan 40 mA, maka N_i = 0,5 / 0,04 = 13 unit. Maka N_final = 13 unit, dan umur pakai aktualnya memanjang menjadi ~24 tahun. Latihan: tentukan kondisi di mana N_m melampaui N_i.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi biaya siklus hidup (dibahas ringkas pada Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus perhitungan dasar desain SACP sebelum melangkah ke kriteria potensial Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang jumlah anoda hanya berdasarkan perhitungan massa sehingga arus total gagal mencapai kriteria proteksi.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Umur Layanan Aktual Sistem Anoda Korban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi umur layanan aktual sistem anoda korban dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi sisa umur anoda yang sudah beroperasi berdasarkan arus keluaran terukur di lapangan.</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung antara pembacaan arus shunt pada kotak uji (test station) dan proyeksi habisnya massa anoda (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>T_rem (sisa umur anoda, tahun), m_rem (estimasi sisa massa anoda, kg), I_meas (arus keluaran terukur rata-rata, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus sisa umur: T_rem = (m_rem × C × u) / (I_meas × 8.760). Langkah: (1) ukur tegangan jatuh pada shunt terkalibrasi (mis. 0,01 Ω); (2) konversi ke arus I_meas; (3) evaluasi tren konsumsi terhadap desain awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu unit anoda Mg 14,5 kg (C = 1.100 A·h/kg, u = 0,50) terukur mengeluarkan arus stabil I_meas = 0,075 A. Proyeksi umur total anoda tersebut adalah (14,5 × 1.100 × 0,50) / (0,075 × 8.760) = 12,1 tahun. Jika arus aktual naik menjadi 0,12 A akibat kerusakan pelapis, umur menyusut menjadi 7,6 tahun. Latihan: hitung sisa umur bila anoda telah beroperasi 5 tahun pada arus 0,075 A.</p>
  <h4>Batas Cakupan</h4><p>Asumsi arus konstan; variasi musiman kadar air tanah perlu dirata-rata tahunan.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator pemeliharaan preventif pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membagi massa total anoda dengan arus awal komisioning saat struktur belum terpolarisasi penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kriteria Proteksi Katodik dan Elektroda Referensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tiga kriteria proteksi utama NACE SP0169-2024 dan prosedur konversi antar-elektroda referensi di darat maupun di laut.</p>
  <details>
  <summary><h3>A. Kriteria Potensial -850 mV vs Cu/CuSO₄ (CSE) dan Kondisi Anaerob</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria potensial -850 mv vs cu/cuso₄ (cse) dan kondisi anaerob dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria potensial terpolarisasi minimum untuk baja karbon di tanah dan air tawar.</p>
  <h4>Poin bahasan</h4><p>Kriteria -850 mV vs CSE pada kondisi aerob; pergeseran menjadi -950 mV vs CSE pada tanah anaerob atau keberadaan bakteri SRB aktif (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>E_off (potensial instant-off terpolarisasi, mV vs CSE), SRB (sulfate-reducing bacteria).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan jenis lingkungan (aerob vs anaerob); (2) ukur potensial instant-off bebas jatuh tegangan IR; (3) verifikasi bahwa E_off lebih negatif dari atau sama dengan -850 mV (aerob) atau -950 mV (anaerob).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran instant-off pada titik uji pipa menunjukkan -875 mV vs CSE di tanah lempung beroksigen; kriteria terpenuhi. Jika pada lokasi rawa gambut terindikasi bakteri SRB, nilai -875 mV dinyatakan belum memenuhi kriteria karena harus mencapai -950 mV vs CSE. Latihan: klasifikasikan 4 hasil ukur lapangan (-780, -855, -920, -965 mV) untuk kedua kondisi tanah.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini berlaku untuk baja karbon dan besi cor; logam amfoter seperti aluminium memerlukan batas potensial lebih sempit.</p>
  <h4>Keterkaitan</h4><p>Dipertajam oleh pembahasan jatuh tegangan IR di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap potensial -850 mV dengan arus ON sudah otomatis bebas korosi padahal terdapat IR drop besar.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Pergeseran Polarisasi Katodik 100 mV</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria pergeseran polarisasi katodik 100 mv dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kriteria delta polarisasi saat potensial -850 mV tidak praktis atau tidak ekonomis dicapai.</p>
  <h4>Poin bahasan</h4><p>Pembentukan dan peluruhan polarisasi katodik minimum 100 mV dari potensial korosi natural (native potential) yang terbebas dari jatuh tegangan IR (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_pol (pergeseran polarisasi katodik, mV), E_native (potensial bebas tanpa arus CP, mV), E_off (potensial instant-off saat arus diputus sesaat, mV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔE_pol = |E_off - E_native|. Langkah: (1) catat E_native awal atau lakukan uji depolarisasi penuh selama 4–24 jam hingga potensial stabil; (2) ukur E_off saat sistem hidup; (3) pastikan selisihnya ≥ 100 mV ke arah negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja tua di tanah kering beresistivitas tinggi memiliki E_native = -520 mV vs CSE. Saat proteksi dioperasikan, E_off stabil di -650 mV vs CSE. Pergeseran polarisasi ΔE_pol = 130 mV (≥ 100 mV), sehingga kriteria polarisasi terpenuhi meski tidak mencapai -850 mV. Latihan: tentukan batas E_off minimum jika E_native = -480 mV vs CSE.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh dipakai pada baja dengan suhu tinggi (&gt;60 °C) atau lingkungan yang mengalami korosi mikrobial agresif tanpa kajian ahli.</p>
  <h4>Keterkaitan</h4><p>Menghindari pemborosan daya dan risiko over-protection di tanah sangat resistif.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan potensial ON untuk menghitung pergeseran 100 mV sehingga memasukkan jatuh tegangan elektrolit.</p>
  </details>
  <details>
  <summary><h3>C. Jenis Elektroda Referensi: CSE, Ag/AgCl, dan Zn Murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jenis elektroda referensi: cse, ag/agcl, dan zn murni dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih elektroda referensi stabil dan mengonversi nilainya secara akurat antar-skala.</p>
  <h4>Poin bahasan</h4><p>Konstruksi elektroda Cu/CuSO4 (CSE) untuk tanah, perak/perak klorida (Ag/AgCl/air laut) untuk lepas pantai, dan elektroda seng referensi permanen (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>E_CSE, E_Ag/AgCl, E_Zn, konversi potensial kira-kira: E_Ag/AgCl ≈ E_CSE + 50 mV; E_Zn ≈ E_CSE + 1.100 mV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) identifikasi elektroda yang digunakan di lapangan; (2) gunakan konstanta koreksi suhu bila suhu jauh dari 25 °C; (3) terapkan pergeseran referensi untuk membandingkan terhadap kriteria -850 mV vs CSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Kriteria -850 mV vs CSE setara dengan sekitar -800 mV vs Ag/AgCl di air laut, dan setara dengan +250 mV vs elektroda seng referensi. Pembacaan -830 mV vs Ag/AgCl pada struktur lepas pantai menunjukkan kondisi terproteksi baik. Latihan: konversi pembacaan +180 mV vs Zn ke skala CSE dan Ag/AgCl.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas elektroda kalomel jenuh (SCE) laboratorium kecuali sebagai rujukan selisih referensi.</p>
  <h4>Keterkaitan</h4><p>Wajib dikuasai sebelum melakukan survei monitoring di Bab 9 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membaca -810 mV dari elektroda Ag/AgCl lalu langsung menyatakannya gagal karena membandingkannya dengan ambang CSE.</p>
  </details>
  <details>
  <summary><h3>D. Batas Over-Protection dan Risiko Penggetasan Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas over-protection dan risiko penggetasan hidrogen dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan pelapis (cathodic disbondment) dan keretakan akibat evolusi hidrogen berlebih.</p>
  <h4>Poin bahasan</h4><p>Batas potensial terpolarisasi paling negatif untuk baja kekuatan tinggi (&gt;SMYS 550 MPa) dan baja karbon biasa (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>E_limit (batas negatif maksimum, sekitar -1.150 hingga -1.200 mV vs CSE untuk baja terlapisi biasa; sekitar -1.000 mV untuk baja kekuatan tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kontrol: (1) identifikasi mutu baja dan spesifikasi pelapis; (2) tetapkan batas potensial negatif maksimum di drain point rectifier; (3) bila E_off melewati batas, turunkan tegangan tap rectifier atau distribusikan anoda lebih merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik drainase pipa X80 (baja kekuatan tinggi), pembacaan E_off = -1.280 mV vs CSE memicu evolusi hidrogen cepat di cacat pelapis yang berisiko menyebabkan penggetasan hidrogen (hydrogen embrittlement) dan pelepasan katodik pelapis epoksi. Latihan: jelaskan mengapa baja kekuatan tinggi memiliki batas potensial negatif lebih ketat dari baja karbon lunak.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme metalurgi difusi hidrogen pada struktur mikro dibahas dalam rumpun Metalurgi Fisik.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter pembatas pada pengaturan rectifier Bab 7 dan uji komisioning Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan rectifier setinggi mungkin di titik drainase untuk mengejar ujung pipa yang jauh tanpa memperhatikan over-protection.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Pengukuran dan Perawatan Elektroda Referensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada stabilitas pengukuran dan perawatan elektroda referensi dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keakuratan elektroda referensi melalui kalibrasi berkala dan pencegahan kontaminasi.</p>
  <h4>Poin bahasan</h4><p>Tanda-tanda degradasi CSE (kristal biru mengering, sumbat keramik tersumbat, kontaminasi klorida); uji silang dua elektroda (dual-cell check) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_drift (selisih potensial antar dua elektroda referensi identik, batas wajar &lt; 5 mV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) rendam dua elektroda CSE dalam larutan yang sama atau tancapkan bersebelahan di tanah lembap; (2) hubungkan kedua ujungnya ke voltmeter DC sensitif; (3) jika beda potensial &gt; 5 mV, bersihkan batang tembaga dan ganti larutan CuSO4 jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua elektroda CSE lapangan menunjukkan selisih pembacaan 18 mV saat uji silang. Pemeriksaan visual menemukan sumbat berpori kotor dan kristal tembaga sulfat habis, sehingga pembacaan pipa sebelumnya menjadi tidak valid dan harus diulang setelah pemeliharaan elektroda. Latihan: susun daftar periksa persiapan elektroda CSE sebelum survei harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi internal pabrik elektroda.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas data lapangan pada seluruh prosedur survei Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan elektroda referensi yang sama selama bertahun-tahun tanpa kalibrasi terhadap elektroda master laboratorium.</p>
  </details>
  <details>
  <summary><h3>F. Kupons Polarisasi untuk Verifikasi Bebas IR Drop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kupons polarisasi untuk verifikasi bebas ir drop dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kupon baja yang terhubung via sakelar ke pipa untuk mengukur potensial terpolarisasi murni.</p>
  <h4>Poin bahasan</h4><p>Prinsip pencocokan luas cacat pelapis pada kupon (1 cm² atau 10 cm²); metode pemutusan arus kupon tanpa mematikan rectifier utama (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>E_coupon_off (potensial instant-off kupon, mV), I_coupon (arus mengalir masuk ke kupon, mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tanam kupon di kedalaman dan tanah urugan yang sama dengan pipa; (2) sambungkan ke pipa melalui kotak uji dengan sakelar pemutus; (3) ukur arus I_coupon lalu putus sakelar seketika untuk mencatat E_coupon_off dalam 0,1–0,5 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa yang sulit dimatikan rectifier-nya karena melintasi banyak jaringan, kupon polarisasi berukuran 10 cm² mencatat arus proteksi masuk 0,20 mA (rapat arus 200 mA/m²) dan E_coupon_off = -910 mV vs CSE, membuktikan proteksi katodik efektif tanpa mematikan seluruh sistem. Latihan: jelaskan keuntungan kupon dibandingkan penempatan elektroda referensi di permukaan tanah.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci integrasi kupon dengan mitigasi arus AC dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode instant-off konvensional pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kupon terlalu jauh dari elektroda referensi tabung sehingga jatuh tegangan tetap tersisa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sistem Arus Dipaksa (ICCP): Anoda dan Groundbed</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah komponen utama sisi anoda pada sistem arus dipaksa (ICCP), termasuk material anoda inert, backfill karbon, dan konfigurasi groundbed.</p>
  <details>
  <summary><h3>A. Pemilihan Material Anoda ICCP: Grafit, HSCI, dan MMO</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan material anoda iccp: grafit, hsci, dan mmo dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju konsumsi, ketahanan mekanis, dan batas rapat arus pada anoda ICCP.</p>
  <h4>Poin bahasan</h4><p>Grafit berimpregnasi resin, besi cor silikon tinggi (HSCI / Fe-Si-Cr), dan titanium berlapis mixed metal oxide (MMO) atau platina (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>q_cons (laju konsumsi anoda, kg/(A·tahun)), i_max (rapat arus operasi maksimum pada permukaan anoda, A/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) evaluasi ruang instalasi dan kemudahan pemeliharaan; (2) bandingkan laju konsumsi (HSCI ~0,1–0,5 kg/(A·tahun), MMO sangat rendah dalam skala miligram); (3) pilih MMO untuk deep anode bed berkapasitas besar atau umur &gt;25 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk groundbed 20 A berumur desain 25 tahun (500 A·tahun), anoda HSCI (laju konsumsi konservatif 0,5 kg/(A·tahun)) membutuhkan massa aktif sekitar 250 kg ditambah margin, sedangkan anoda tabung MMO jauh lebih ringan dan kompak sehingga menghemat biaya pengeboran sumur dalam. Latihan: identifikasi alasan mengapa anoda grafit rentan retak pada lingkungan bertekanan gas klorin tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup anoda korban galvanik yang telah dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada desain dimensi groundbed di subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Memasang anoda titanium tanpa lapisan oksida aktif (MMO/Pt) sehingga langsung terpasivasi pada tegangan rendah.</p>
  </details>
  <details>
  <summary><h3>B. Peran Coke Breeze (Backfill Karbon) di Sekeliling Anoda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran coke breeze (backfill karbon) di sekeliling anoda dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoptimalkan konduktivitas elektronik dan memperluas permukaan efektif disipasi arus.</p>
  <h4>Poin bahasan</h4><p>Mekanisme transfer arus elektronik pada coke breeze (berbeda dengan konduksi ionik tanah); pengurangan konsumsi material anoda dan pencegahan gas blocking (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_cb (resistivitas coke breeze padat, umumnya &lt; 50 Ω·cm), D_cb (diameter kolom backfill karbon, cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan calcined petroleum coke breeze berkadar karbon tetap &gt; 98%; (2) padatkan secara mekanis (atau pompa slurry dari bawah ke atas pada deep bed) agar kontak elektronik merata; (3) sediakan pipa ventilasi gas CO2/Cl2.</p>
  <h4>Contoh &amp; latihan</h4><p>Anoda HSCI berdiameter 5 cm di dalam kolom coke breeze berdiameter 25 cm mentransfer sebagian besar reaksi oksidasi ke permukaan luar kolom karbon, sehingga resistansi ke tanah turun drastis dan laju konsumsi inti besi berkurang lebih dari separuh. Latihan: jelaskan risiko gas blocking jika pipa ventilasi tidak dipasang pada sumur dalam.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan backfill gipsum–bentonit pada SACP yang bersifat ionik.</p>
  <h4>Keterkaitan</h4><p>Diameter kolom D_cb masuk langsung ke perhitungan resistansi sumur anoda subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menuangkan coke breeze kering dari atas sumur berair tanpa pemompaan slurry sehingga terjadi jembatan rongga udara.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Groundbed Dangkal (Shallow Vertical &amp; Horizontal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konfigurasi groundbed dangkal (shallow vertical &amp; horizontal) dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak anoda ICCP dangkal di tanah homogen beresistivitas rendah hingga sedang.</p>
  <h4>Poin bahasan</h4><p>Kelebihan akses pemeliharaan dan kelemahan kebutuhan lahan luas serta potensi interferensi permukaan (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>R_gb (resistansi total groundbed, Ω), d_remote (jarak ke remote earth, umumnya 30–100 m dari pipa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) posisikan groundbed minimal 30–100 m tegak lurus dari pipa agar distribusi arus merata; (2) susun anoda dalam baris paralel berspasi 3–6 m; (3) hitung resistansi gabungan menggunakan rumus Dwight dengan koreksi interferensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Groundbed dangkal berisi 6 kolom anoda vertikal (L = 3 m, D_cb = 0,25 m) di tanah ρ = 1.500 Ω·cm dengan spasi 5 m dapat mencapai resistansi total sekitar 1,2–1,5 Ω, cukup untuk mengalirkan arus 20 A pada tegangan rectifier di bawah 30 V. Latihan: bandingkan dampak resistansi tanah jika groundbed dipindah terlalu dekat ke pipa (&lt;10 m).</p>
  <h4>Batas Cakupan</h4><p>Untuk lahan terbatas atau tanah permukaan kering, gunakan konfigurasi sumur dalam pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pemilihan kapasitas tegangan rectifier di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan groundbed dangkal terlalu dekat dengan pipa sehingga terjadi penumpukan arus ekstrem di satu segmen pendek.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi Groundbed Sumur Dalam (Deep Anode Bed)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konfigurasi groundbed sumur dalam (deep anode bed) dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sumur anoda vertikal dalam (30–150 m) untuk lahan sempit dan distribusi arus seragam.</p>
  <h4>Poin bahasan</h4><p>Pemilihan lapisan tanah konduktif dalam dari data logging resistivitas; komponen casing baja, zona aktif kokas, dan pipa ventilasi (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>H_active (panjang zona aktif terisi coke breeze, m), H_inert (kedalaman zona non-aktif hingga ke zona konduktif, m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) lakukan survei geolistrik atau log sumur untuk menemukan lapisan lembap beresistivitas rendah; (2) bor sumur hingga kedalaman target; (3) pasang anoda MMO tipe canister berantai atau terpusat bersama pipa ventilasi berlubang; (4) pompa coke breeze dari dasar sumur.</p>
  <h4>Contoh &amp; latihan</h4><p>Di area stasiun kompresor yang padat pipa bawah tanah, lahan tidak memungkinkan groundbed dangkal. Sumur dalam sedalam 75 m dengan zona aktif 30 m di lapisan lempung basah (ρ = 800 Ω·cm) menghasilkan resistansi total rendah (~0,8 Ω) dan meminimalkan interferensi dengan pipa sekitar. Latihan: jelaskan fungsi casing atas yang bersifat non-konduktif (PVC/FRP) pada zona inert.</p>
  <h4>Batas Cakupan</h4><p>Regulasi perizinan pengeboran air tanah lokal harus dipenuhi terpisah sesuai yurisdiksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi favorit untuk fasilitas padat seperti tangki penyimpanan dan stasiun pompa (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang pipa ventilasi gas sehingga akumulasi gas klorin meningkatkan resistansi sumur drastis (gas lock).</p>
  </details>
  <details>
  <summary><h3>E. Kabel Anoda, Sambungan Kedap Air, dan Isolasi Klorin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kabel anoda, sambungan kedap air, dan isolasi klorin dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi insulasi kabel khusus untuk lingkungan asam dan gas klorin aktif di sekitar anoda ICCP.</p>
  <h4>Poin bahasan</h4><p>Kerentanan insulasi PVC biasa terhadap gas klorin dan asam; keunggulan insulasi HMWPE (High Molecular Weight Polyethylene) dan ganda PVDF/HMWPE (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>V_drop (jatuh tegangan kabel, V), R_kabel (resistansi tembaga kabel, Ω), I_dc (arus DC mengalir, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus jatuh tegangan kabel bolak-balik (anoda + katoda): V_drop = I_dc × (R_kabel_anoda + R_kabel_katoda). Langkah: (1) pilih kabel HMWPE atau PVDF/HMWPE untuk lingkungan payau/laut/sumur dalam; (2) hitung luas penampang konduktor agar V_drop kecil (&lt;1–2 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel tembaga 16 mm² (resistansi ~1,15 Ω/km) sepanjang 150 m menuju groundbed membawa arus 12 A akan menghasilkan jatuh tegangan sebesar 12 × (0,15 × 1,15) = 2,07 V hanya pada jalur anoda (sekitar 4,1 V pulang-pergi). Latihan: hitung penghematan daya jika ukuran kabel dinaikkan ke 25 mm² (~0,73 Ω/km).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail sambungan kabel pengelasan termit ke dinding pipa (dibahas pada Bab 8).</p>
  <h4>Keterkaitan</h4><p>Resistansi kabel langsung masuk ke perhitungan tegangan rectifier minimum Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sambungan kabel terendam di dalam sumur anoda tanpa resin epoksi kedap klorin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transformer-Rectifier dan Peralatan Daya ICCP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, perhitungan rating tegangan/arus, sistem pendingin, serta perangkat proteksi petir dan lonjakan arus pada unit rectifier ICCP.</p>
  <details>
  <summary><h3>A. Arsitektur dan Cara Kerja Transformer-Rectifier (TR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur dan cara kerja transformer-rectifier (tr) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konversi tegangan AC utilitas menjadi arus searah DC terkendali untuk proteksi katodik.</p>
  <h4>Poin bahasan</h4><p>Transformator penurun tegangan dengan tap pengatur, jembatan dioda penyearah (silikon atau selenium historis), meter analog/digital, dan shunt pengukur arus (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>V_dc (tegangan keluaran DC, V), I_dc (arus keluaran DC, A), P_dc = V_dc × I_dc (daya keluaran DC, W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi operasi: (1) catat tegangan AC masukan; (2) ukur tegangan dan arus DC keluaran pada terminal serta shunt; (3) periksa ripple AC keluaran agar efisiensi polarisasi terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit TR mengubah daya 220 V AC satu fasa menjadi keluaran 24 V DC / 15 A (daya DC = 360 W). Pada efisiensi konversi tipikal 75–80%, daya AC masukan yang diserap adalah sekitar 450–480 W. Latihan: hitung arus keluaran maksimum bila TR berating 50 V / 30 A dioperasikan pada 60% kapasitas daya.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain internal lilitan transformator mengacu pada bidang Kelistrikan (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung pasokan daya bagi groundbed yang dirancang di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menukar terminal negatif (-) ke groundbed dan terminal positif (+) ke pipa saat pemasangan kabel lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Rating Tegangan, Arus, dan Daya Rectifier</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perhitungan rating tegangan, arus, dan daya rectifier dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan spesifikasi kapasitas rectifier dengan margin keamanan memadai untuk akhir umur pelapis.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan resistansi total rangkaian (groundbed + kabel + pipa/elektrolit + back-EMF) dan penerapan faktor desain 1,25× (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>R_tot (resistansi total rangkaian, Ω), V_min (tegangan minimum operasi, V), V_rated (tegangan rating pengadaan, V), I_rated (arus rating pengadaan, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: V_min = I_req × R_tot (ditambah back-EMF ~1–2 V jika signifikan). Untuk margin pengadaan 25%: I_rated ≥ 1,25 × I_req dan V_rated ≥ 1,25 × V_min. Langkah: (1) jumlahkan seluruh resistansi; (2) kalikan arus desain; (3) pilih rating standar pabrikan di atas nilai hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sistem membutuhkan I_req = 12 A dengan resistansi total R_tot = 2,5 Ω, maka tegangan operasi minimum V_min = 12 × 2,5 = 30,0 V dan daya DC P_dc = 12 × 30,0 = 360 W. Dengan faktor desain 1,25×, rating minimum yang dipesan adalah I_rated = 15 A dan V_rated = 37,5 V (pilih unit standar 40 V / 15 A atau 50 V / 20 A). Latihan: hitung rating rectifier jika resistansi groundbed naik menjadi 3,5 Ω akibat pengeringan tanah.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kebutuhan arus ekstra untuk kompensasi arus sesat ekstrem (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi pengadaan unit TR pada proyek pipa baru.</p>
  <h4>Kesalahan umum</h4><p>Membeli rectifier tepat pada batas tegangan operasi tanpa margin untuk kenaikan resistansi musiman.</p>
  </details>
  <details>
  <summary><h3>C. Jenis Pendinginan: Air-Cooled vs Oil-Immersed</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jenis pendinginan: air-cooled vs oil-immersed dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe rumah dan pendinginan rectifier sesuai tingkat kelembapan, debu, dan klasifikasi area berbahaya.</p>
  <h4>Poin bahasan</h4><p>Unit pendingin udara alami (air-cooled) untuk area non-berbahaya beriklim kering; unit terendam oli (oil-immersed) untuk lingkungan pesisir korosif dan area klasifikasi gas mudah terbakar (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>IP rating (Ingress Protection), NEMA 3R/4X, kelas lokasi berbahaya (Zone 1 / Zone 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) periksa klasifikasi area keselamatan lokasi pemasangan; (2) evaluasi tingkat debu dan kabut garam pantai; (3) pilih oil-immersed bila berada di kilang minyak berisiko gas eksplosif atau lingkungan pesisir sangat korosif.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pompa di dekat pantai tropis dengan kabut garam tinggi sebaiknya memakai TR tipe oil-immersed untuk melindungi dioda dan terminal tap dari korosi atmosferik. Di area gurun atau gudang tertutup non-berbahaya, tipe air-cooled lebih ekonomis dan mudah dirawat. Latihan: sebutkan dua pemeriksaan pemeliharaan rutin pada unit oil-immersed.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi resmi explosion-proof mengikuti standar lokal atau IECEx/ATEX yang berada di luar rincian buku ini.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan keselamatan instalasi lapangan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang rectifier air-cooled standar di zona gas mudah terbakar tanpa sertifikasi klasifikasi area.</p>
  </details>
  <details>
  <summary><h3>D. Rectifier Kontrol Otomatis (Potensial Konstan vs Arus Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rectifier kontrol otomatis (potensial konstan vs arus konstan) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sistem membutuhkan pengaturan keluaran otomatis dibandingkan tap manual.</p>
  <h4>Poin bahasan</h4><p>Mekanisme umpan balik elektroda referensi permanen pada rectifier otomatis; stabilisasi potensial saat kadar air tanah atau pasang surut laut berfluktuasi (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>V_set (potensial set-point target, mV), I_limit (batas arus maksimum), mode CV/CC/CP (Constant Voltage / Current / Potential).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan kontrol potensial konstan bila beban elektrolit berfluktuasi drastis (seperti dermaga pasang surut); (2) pastikan elektroda referensi permanen redundan (ganda) agar kegagalan satu elektroda tidak memicu lonjakan tegangan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada anjungan dermaga pelabuhan, naik-turunnya pasang surut mengubah luas permukaan terendam hingga 40%. Rectifier mode potensial konstan yang diatur pada -900 mV vs Ag/AgCl secara otomatis menaikkan arus saat pasang dan menurunkannya saat surut, mencegah under- dan over-protection. Latihan: jelaskan risiko jika kabel elektroda referensi permanen putus pada mode otomatis tanpa proteksi batas atas.</p>
  <h4>Batas Cakupan</h4><p>Desain rangkaian kontrol PID elektronik internal rectifier tidak dibahas mendetail.</p>
  <h4>Keterkaitan</h4><p>Mendukung operasi sistem tangki dan struktur laut di Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu elektroda referensi permanen tanpa sistem alarm gagal-aman pada rectifier otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Lonjakan Petir, Filter Riak, dan Efisiensi Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi lonjakan petir, filter riak, dan efisiensi energi dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi komponen semikonduktor rectifier dari transien tegangan tinggi di jalur pipa panjang.</p>
  <h4>Poin bahasan</h4><p>Surge arrestor AC/DC, varistor oksida logam (MOV), sekring cepat, dan filter LC untuk menekan riak AC keluaran (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>kA rating arrestor, V_ripple (persentase riak tegangan AC terhadap DC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pasang surge protector pada sisi AC masukan dan sisi DC keluaran (antara terminal positif dan negatif); (2) pastikan pembumian arrestor tidak terhubung langsung ke struktur pipa tanpa decoupling device; (3) uji tahanan arrestor setiap tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Rectifier yang melayani jalur pipa panjang rentan rusak akibat sambaran petir tidak langsung di koridor terbuka. Pemasangan MOV pada sisi DC memangkas puncak tegangan transien sebelum merusak jembatan dioda silikon. Latihan: identifikasi alasan dioda silikon tidak boleh terhubung tanpa sekring proteksi pada lingkungan rawan petir.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci solid-state decoupler (SSD) untuk interferensi AC dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan operasional sistem pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan inspeksi surge arrestor setelah badai petir sehingga sistem bekerja tanpa perlindungan lanjutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Isolasi Listrik, Kontinuitas, dan Kotak Uji (Test Station)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen pemisah dan penghubung rangkaian proteksi agar arus mengalir tepat ke struktur target tanpa bocor ke struktur asing.</p>
  <details>
  <summary><h3>A. Flensa Isolasi (Isolation Kit) dan Monolithic Isolation Joint</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada flensa isolasi (isolation kit) dan monolithic isolation joint dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan secara elektrik segmen pipa terproteksi dari fasilitas pabrik atau pipa tanpa proteksi.</p>
  <h4>Poin bahasan</h4><p>Komponen gasket isolasi, sleeve baut, dan ring isolasi pada flensa versus monolithic isolation joint (MIJ) yang dilas pabrik (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>R_iso (resistansi isolasi minimum saat diuji di udara/sebelum terhubung tanah), d_flange.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pasang flensa isolasi di batas kepemilikan atau sebelum pipa masuk ke instalasi pembumian pabrik; (2) lindungi sambungan dari air dan lumpur menggunakan selongsong/wrapping agar tidak terjadi hubung singkat elektrolit; (3) uji dengan insulation tester.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pipa transmisi yang masuk ke stasiun metering tanpa flensa isolasi akan membagikan seluruh arus proteksi katodiknya ke jaringan ground rod tembaga pembangkit, membuat potensial pipa anjlok di bawah kriteria -850 mV. Pemasangan MIJ memutus jalur bocor tersebut secara permanen. Latihan: bandingkan keunggulan MIJ terhadap flange isolation kit pada instalasi bawah tanah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan mekanis tegangan baut flensa tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemisahan arus di stasiun pipa Bab 11 dan tangki Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang flensa isolasi di luar ruangan tanpa penutup anti-air atau mengencangkan baut tanpa sleeve sehingga terjadi hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan Kontinuitas (Bonding) dan Shunt Pengukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jembatan kontinuitas (bonding) dan shunt pengukur dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin seluruh sambungan pipa mekanis memiliki kontinuitas listrik rendah dan terukur.</p>
  <h4>Poin bahasan</h4><p>Kabel jumper pada sambungan ber-gasket (dresser coupling, mechanical joint); pemasangan resistor shunt terkalibrasi pada titik drainase dan bonding (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>R_shunt (resistansi shunt, contoh 0,01 Ω atau 0,001 Ω), V_shunt (tegangan jatuh pada shunt, mV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan arus dari shunt: I = V_shunt / R_shunt. Langkah: (1) pasang kabel bonding lintas sambungan mekanis; (2) gunakan sambungan las termit (exothermic weld); (3) baca tegangan DC mV melintasi terminal shunt untuk menghitung arus tanpa memutus rangkaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan voltmeter melintasi shunt 0,01 Ω (10 mΩ) menunjukkan 12,5 mV. Maka arus yang mengalir adalah I = 0,0125 V / 0,01 Ω = 1,25 A. Latihan: hitung tegangan mV yang terbaca jika arus 3,5 A melewati shunt 0,001 Ω.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran arus induksi AC besar pada bonding darurat mengacu pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan pemantauan arus rutin yang dijelaskan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kontak baut mekanis berkarat sebagai jalur kontinuitas listrik antar-batang pipa.</p>
  </details>
  <details>
  <summary><h3>C. Pengelasan Termit (Exothermic Welding) Kabel ke Pipa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengelasan termit (exothermic welding) kabel ke pipa dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan penyambungan permanen beresistansi rendah antara kabel tembaga dan baja karbon tanpa merusak metalurgi pipa.</p>
  <h4>Poin bahasan</h4><p>Reaksi aluminotermik tembaga oksida; batas tebal dinding pipa minimum dan pelapisan ulang mastic/epoksi di atas titik las (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>t_min (ketebalan dinding pipa minimum yang aman untuk las termit, umumnya &gt; 4,8 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bersihkan permukaan baja hingga logam mengilap tanpa sisa cat; (2) pilih cetakan grafit sesuai diameter pipa dan ukuran kabel; (3) nyalakan serbuk pengelasan dengan hati-hati; (4) uji mekanis ketukan ringan lalu tutup kembali dengan resin/mastic tahan air.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel test lead 6 mm² dilas termit pada pipa baja dinding 8 mm memakai muatan kartrid kecil (15 g). Setelah dingin, uji tarik memastikan kabel tidak terlepas, kemudian permukaan baja terbuka ditutup ulang dengan primer dan pita bitumen untuk mencegah korosi lokal di sambungan. Latihan: sebutkan dua bahaya keselamatan kerja saat menyalakan cetakan termit di dalam parit sempit.</p>
  <h4>Batas Cakupan</h4><p>Untuk pipa bertekanan tinggi berdinding tipis atau baja tahan karat khusus, konsultasikan prosedur pin brazing resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi detail konstruksi standar bagi kotak uji pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bekas sambungan las termit telanjang tanpa pelapisan ulang sehingga menjadi titik awal korosi sumuran.</p>
  </details>
  <details>
  <summary><h3>D. Desain dan Penempatan Kotak Uji (Test Station)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain dan penempatan kotak uji (test station) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval dan konfigurasi terminal kotak uji agar pemantauan potensial dan arus berjalan akurat.</p>
  <h4>Poin bahasan</h4><p>Tipe kotak uji: potensial standar (2-kabel), pemantau arus line (4-kabel span), titik bonding/persilangan pipa, dan stasiun anoda korban (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>L_ts (interval jarak antar kotak uji, umumnya 1–2 km di jalur transmisi lurus dan lebih rapat di area padat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pasang kotak uji di setiap persilangan pipa asing, jalan raya, sungai, dan titik drainase; (2) beri label kode warna standar untuk membedakan kabel pipa, anoda, dan struktur asing; (3) catat koordinat GPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pipa 10 km, pemasangan 6 titik kotak uji standar dan 2 stasiun arus 4-kabel memungkinkan pemetaan gradien potensial dan besar arus searah yang mengalir menuju rectifier tanpa perlu penggalian ulang. Latihan: jelaskan fungsi tambahan 4-kabel (IR drop line current) dibandingkan 2-kabel biasa.</p>
  <h4>Batas Cakupan</h4><p>Integrasi pencatat data otomatis (remote monitoring unit) dibahas ringkas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Titik akses fisik utama bagi seluruh survei potensial Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel tanpa label permanen sehingga menyulitkan pemisahan kabel pipa dan kabel anoda bertahun-tahun kemudian.</p>
  </details>
  <details>
  <summary><h3>E. Uji Integritas Flensa Isolasi dan Deteksi Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji integritas flensa isolasi dan deteksi hubung singkat dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kebocoran arus atau kegagalan isolasi pada flensa dan casing pipa.</p>
  <h4>Poin bahasan</h4><p>Metode uji RF (radio frequency insulator tester), uji arah arus, dan perbandingan potensial dua sisi flensa isolasi (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>E_protected (potensial sisi pipa terproteksi), E_unprotected (potensial sisi fasilitas luar), ΔE_flange = |E_protected - E_unprotected|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur potensial kedua sisi flensa menggunakan elektroda referensi yang sama; (2) jika ΔE_flange mendekati nol dan berubah serentak saat rectifier dimatikan, curigai hubung singkat; (3) gunakan RF insulator tester atau clamp-on ammeter untuk melokalisasi baut yang bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran sisi pipa terproteksi mencatat -920 mV vs CSE sedangkan sisi stasiun mencatat -450 mV vs CSE (beda 470 mV); isolasi dinyatakan baik. Saat sisi stasiun tiba-tiba ikut turun ke -890 mV, pemeriksaan menemukan satu baut kehilangan ring isolasi akibat genangan air garam. Latihan: bedakan gejala flensa hubung singkat dari kebocoran melalui jembatan pipa bypass atas tanah.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan hubung singkat pada casing penyeberangan jalan diperdalam pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Langsung mendukung pemecahan masalah (troubleshooting) lapangan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan potensial kecil (&lt;10 mV) selalu berarti flensa rusak padahal sisi luar bisa saja memiliki potensial alami serupa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengukuran Lapangan, Jatuh Tegangan IR, dan Survei Potensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pengukuran bebas galat IR drop serta metode survei spasial untuk mendeteksi cacat pelapis dan daerah kurang terproteksi.</p>
  <details>
  <summary><h3>A. Fisika Jatuh Tegangan IR dan Koreksi Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fisika jatuh tegangan ir dan koreksi pengukuran dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung serta menghilangkan kesalahan potensial akibat resistansi tanah saat arus CP mengalir.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm pada lintasan elektrolit antara struktur dan elektroda referensi; perbedaan potensial ON versus potensial instant-off terpolarisasi (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>V_IR (jatuh tegangan IR, mV), I_str (arus masuk lokal, A), R_soil (resistansi lintasan elektrolit, Ω), E_on = E_off - V_IR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) pasang GPS-synchronized current interrupter pada seluruh rectifier yang memengaruhi segmen; (2) gunakan siklus standar (mis. 4 s ON / 1 s OFF); (3) baca nilai instant-off dalam 0,1–0,3 detik setelah arus diputus sebelum depolarisasi signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu titik pipa menerima arus lokal 50 mA (0,050 A) melalui tanah dengan resistansi lintasan efektif 4,0 Ω menuju elektroda di permukaan. Jatuh tegangan IR adalah V_IR = 0,050 × 4,0 = 0,200 V (200 mV). Jika alat membaca E_on = -980 mV vs CSE, maka potensial terpolarisasi sejatinya hanyalah E_off = -980 + 200 = -780 mV vs CSE — gagal memenuhi kriteria -850 mV! Latihan: hitung E_off jika E_on = -1.050 mV, I = 80 mA, dan R_soil = 3,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran IR drop khusus kupon sudah dibahas pada Bab 5F.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis utama pada semua survei CIPS di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menerima pembacaan E_on = -980 mV sebagai tanda aman padahal terdapat IR drop ratusan milivolt.</p>
  </details>
  <details>
  <summary><h3>B. Survei Potensial Interval Rapat (CIPS / CIS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada survei potensial interval rapat (cips / cis) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan profil potensial ON dan instant-off setiap jarak 1 meter di sepanjang jalur pipa.</p>
  <h4>Poin bahasan</h4><p>Prinsip survei Close Interval Potential Survey dengan pencatat data GPS dan kabel trailing wire; identifikasi lembah potensial (low spot) (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Δx (interval pengukuran, umumnya 1–1,5 m), profil E_on(x) dan E_off(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) sinkronkan interrupter GPS di semua rectifier yang relevan; (2) hubungkan gulungan kabel tipis ke kotak uji; (3) berjalan menyusuri jalur pipa sambil menancapkan tongkat elektroda CSE berpasangan secara rapat; (4) plot grafik E_on dan E_off terhadap jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada survei CIPS sepanjang 5 km, ditemukan lembah E_off turun tajam menjadi -690 mV pada km 2+350 sementara rata-rata jalur berada di -910 mV. Titik lokal tersebut langsung ditandai untuk investigasi lanjutan menggunakan DCVG guna mencari kerusakan pelapis besar. Latihan: jelaskan mengapa semua rectifier yang saling memengaruhi harus diputus serentak saat CIPS.</p>
  <h4>Batas Cakupan</h4><p>Survei CIPS kurang akurat untuk mengestimasi ukuran cacat pelapis; gunakan DCVG di subbab C.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar prioritas penggalian dan perbaikan pelapis pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan CIPS pada saat ada satu rectifier tetangga yang tidak tersinkronisasi interrupter sehingga nilai instant-off tetap terkontaminasi IR.</p>
  </details>
  <details>
  <summary><h3>C. Survei Gradien Tegangan Arus Searah (DCVG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada survei gradien tegangan arus searah (dcvg) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi tepat dan tingkat keparahan kerusakan pelapis (holiday) pada pipa bawah tanah.</p>
  <h4>Poin bahasan</h4><p>Pola gradien medan listrik di atas cacat pelapis saat arus CP berdenyut; metrik %IR untuk mengklasifikasikan tingkat keparahan cacat (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>OLRE (gradien tegangan dari pusat cacat ke remote earth), P_RE (pergeseran total potensial pipa di kotak uji terdekat), %IR = (OLRE / P_RE) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) berikan sinyal pulsa DC asimetris pada rectifier (mis. 0,45 s ON / 0,8 s OFF); (2) berjalan dengan dua elektroda CSE berjarak 1–2 m di atas sumbu pipa; (3) tandai titik balik polaritas jarum sebagai episentrum cacat; (4) hitung %IR.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pergeseran total pipa di kotak uji terdekat adalah 500 mV dan gradien terukur dari pusat cacat ke tanah jauh adalah 200 mV, maka %IR = (200 / 500) × 100% = 40% (kategori cacat sedang-besar, direkomendasikan perbaikan terjadwal). Latihan: klasifikasikan cacat berdasarkan skala industri umum (1–15%, 16–35%, 36–60%, &gt;60%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengukur besar potensial terpolarisasi E_off; wajib dipadukan dengan CIPS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi data penggalian langsung (direct examination) pada inspeksi korosi eksternal.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan DCVG tepat di bawah kabel tegangan tinggi atau zona arus sesat kuat tanpa pemfilteran.</p>
  </details>
  <details>
  <summary><h3>D. Survei Pearson dan Atenuasi Arus AC (ACVG / PCM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada survei pearson dan atenuasi arus ac (acvg / pcm) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi lokasi cacat pelapis menggunakan injeksi sinyal frekuensi AC ketika arus DC tidak memadai.</p>
  <h4>Poin bahasan</h4><p>Metode Pipeline Current Mapper (PCM) untuk melokalisasi pipa dan mengukur penurunan sinyal arus AC per kilometer; identifikasi titik arus hilang (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>I_AC (arus sinyal frekuensi rendah 4 Hz atau 512 Hz, mA), α (laju atenuasi sinyal, dB/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) injeksikan sinyal pemancar PCM ke pipa; (2) ukur kuat arus setiap 50–100 m; (3) lompatan penurunan arus tajam menandakan cacat pelapis besar atau kontak logam tak sengaja (short).</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur pipa terisolasi baik menunjukkan atenuasi seragam sekitar 0,5 dB per 100 m. Tiba-tiba di km 1+400 terjadi penurunan arus sebesar 6 dB dalam bentang 20 m, mengindikasikan kemungkinan kontak langsung dengan pipa asing atau casing bocor. Latihan: sebutkan satu keunggulan ACVG dibandingkan DCVG pada area perkotaan.</p>
  <h4>Batas Cakupan</h4><p>Rincian interpretasi frekuensi tinggi untuk pipa berdinding tebal merujuk panduan manual instrumen.</p>
  <h4>Keterkaitan</h4><p>Membantu investigasi gangguan short casing pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi sinyal terlalu tinggi sehingga arus melompat secara kapasitif melewati sambungan flensa isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Jarak Jauh (Remote Monitoring Unit / RMU)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemantauan jarak jauh (remote monitoring unit / rmu) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengotomatiskan pencatatan tegangan, arus rectifier, dan potensial pipa secara berkala.</p>
  <h4>Poin bahasan</h4><p>Arsitektur RMU berbasis seluler/satelit; batas alarm otomatis untuk kegagalan rectifier, putusnya kabel referensi, atau lonjakan arus sesat (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval pencatatan (harian/per jam), ambang alarm (mis. V_dc &lt; 80% normal atau E_off &gt; -850 mV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan parameter kritis yang dipantau (V_dc, I_dc, E_off); (2) atur ambang notifikasi otomatis; (3) tetap lakukan verifikasi fisik berkala untuk memastikan kalibrasi elektroda permanen tidak bergeser.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rectifier terpencil di hutan kehilangan daya listrik AC selama 4 hari. RMU segera mengirim peringatan otomatis pada hari pertama sehingga tim teknis dapat memperbaiki sekring sebelum pipa mengalami korosi berarti. Latihan: rancang tiga aturan alarm dasar untuk stasiun ICCP utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur protokol jaringan IoT atau keamanan siber SCADA secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan operasional di antara jadwal survei tahunan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data digital RMU selalu akurat 100% sehingga menghapus sama sekali kunjungan kalibrasi lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Proteksi Katodik Internal dan Komponen Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi proteksi katodik pada permukaan bagian dalam pipa air, penukar kalor, dan kotak air pendingin.</p>
  <details>
  <summary><h3>A. Proteksi Katodik Internal Pipa Air dan Penukar Kalor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi katodik internal pipa air dan penukar kalor dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah korosi internal pada pipa berdiameter besar dan ruang waterbox penukar kalor.</p>
  <h4>Poin bahasan</h4><p>Distribusi arus terbatas di dalam ruang sempit bergeometri silinder; pemilihan anoda batang atau MMO internal tahan tekanan (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>L_throw (jarak lemparan arus throwing power di dalam pipa, m), d_in (diameter dalam pipa, m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur konduktivitas air internal; (2) perhatikan bahwa air tawar beresistivitas tinggi membatasi lemparan arus hanya sekitar 1–2 kali diameter pipa; (3) posisikan anoda internal secara rapat di dekat pelat tabung (tubesheet).</p>
  <h4>Contoh &amp; latihan</h4><p>Waterbox baja karbon pada penukar kalor air laut menggunakan 4 anoda korban seng atau aluminium yang dipasang pada baut penyangga tutup. Tanpa jarak lemparan yang memadai, korosi galvanik antara tubesheet tembaga dan dinding waterbox baja akan terkonsentrasi di perimeter dekat tubesheet. Latihan: jelaskan mengapa proteksi katodik internal tidak efektif untuk pipa berdiameter kecil (&lt;150 mm).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan inhibitor kimia untuk sistem air pendingin dibahas pada buku kimia air terpisah.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan manajemen korosi pelat dasar tangki air di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu anoda internal di pintu masuk pipa lalu berharap arus melindungi hingga ratusan meter ke hilir.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Katodik Ruang Air Pendingin dan Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi katodik ruang air pendingin dan kondensor dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan perlindungan baja terhadap risiko kerak kalsium karbonat berlebih (calcareous deposit).</p>
  <h4>Poin bahasan</h4><p>Pembentukan endapan CaCO3 dan Mg(OH)2 akibat kenaikan pH lokal di permukaan katoda; dampak negatif kerak tebal terhadap koefisien perpindahan kalor (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>pH_local (pH permukaan katoda), U (koefisien perpindahan kalor menyeluruh, W/(m²·K)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pantau potensial waterbox menggunakan elektroda referensi tetap Ag/AgCl; (2) hindari over-protection yang menaikkan pH permukaan terlalu tinggi sehingga memicu penyumbatan ujung tabung penukar kalor; (3) bersihkan kerak berlebih saat turnaround.</p>
  <h4>Contoh &amp; latihan</h4><p>Potensial terlalu negatif (-1.200 mV vs Ag/AgCl) di kondensor air laut mempercepat presipitasi Mg(OH)2 di mulut tabung titanium yang pada gilirannya menurunkan efisiensi perpindahan panas dan memicu kavitasi lokal akibat penyempitan aliran. Latihan: jelaskan fungsi lapisan calcareous deposit tipis yang justru menguntungkan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan fouling factor termal mendetail merujuk rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengendalian korosi fasilitas utilitas pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan arus ICCP waterbox terus-menerus tanpa memeriksa pertumbuhan kerak internal.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Katodik Sistem Pemanas Air dan Bejana Proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi katodik sistem pemanas air dan bejana proses dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani proteksi internal pada tangki air panas rumah tangga dan bejana bertekanan industri.</p>
  <h4>Poin bahasan</h4><p>Pemakaian batang anoda magnesium di dalam tangki air domestik berlapiskan glass-lined; larangan seng pada suhu &gt;60 °C (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>m_rod (massa batang anoda Mg), I_leak (arus pelindung cacat lapisan kaca/enamel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa laju konsumsi batang anoda Mg secara berkala setiap 1–2 tahun; (2) gunakan anoda aluminium hanya bila timbul bau hidrogen sulfida akibat reaksi Mg dengan bakteri sulfat; (3) ganti batang saat diameter tersisa &lt;13 mm atau inti kawat terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanas air listrik 80 liter berlapiskan enamel melindungi retakan mikro lapisan kaca dengan satu batang anoda Mg. Bila anoda tersebut habis total, pelarutan baja lokal menembus dinding tangki dalam hitungan bulan. Latihan: jelaskan mengapa anoda seng tidak boleh dipakai pada pemanas air bersuhu 65 °C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proteksi elektrokimia internal; proteksi anodik asam pekat dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan skala rumah tangga dari prinsip SACP Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penggantian batang anoda pada pemanas air hingga tangki bocor.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Baja Tulangan Beton (Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi baja tulangan beton (ringkas) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep dasar pengendalian korosi tulangan baja terbenam akibat intrusi ion klorida.</p>
  <h4>Poin bahasan</h4><p>Kehilangan pasivasi baja dalam beton akibat penurunan pH karbonasi atau ion klorida; penggunaan anoda pita titanium MMO yang ditanam di permukaan beton (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>i_rebar (rapat arus desain baja tulangan, umumnya 2–20 mA/m² permukaan baja), E_depol (kriteria peluruhan potensial 100 mV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan kontinuitas listrik seluruh anyaman tulangan sebelum pemasangan anoda; (2) hindari over-protection untuk mencegah reaksi alkali-silika dan penurunan lekatan tulangan; (3) pantau depolarisasi 4–24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dek jembatan pesisir yang terkontaminasi garam, sistem ICCP pita MMO mempolarisasi ulang baja tulangan dengan arus sangat rendah (~10 mA/m²), menghentikan retak dan pengelupasan beton (spalling) tanpa membongkar struktur utama. Latihan: bedakan resistivitas beton kering versus beton basah terhadap desain tegangan rectifier.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain struktural sipil mengacu pada Bidang 10 dan standar ISO 12696.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan pembaca ke struktur komposit logam–beton.</p>
  <h4>Kesalahan umum</h4><p>Memasang sistem ICCP pada beton yang memiliki bagian tulangan terputus secara elektrik tanpa bonding.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Katodik Internal Bagian Bawah Tangki Air Tawar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi katodik internal bagian bawah tangki air tawar dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi dasar tangki air bersih yang rentan terhadap oksigen terlarut dan endapan lumpur.</p>
  <h4>Poin bahasan</h4><p>Susunan anoda gantung vertikal dari atap tangki; pemilihan bahan anoda ramah air minum dan bebas kontaminasi logam berat (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>d_anoda_spasi (jarak gantung antar-anoda), C_water (konduktivitas air minum, μS/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan anoda bersertifikasi aman untuk air bersih (hindari paduan dengan kontaminan timbal/kadmium); (2) pertimbangkan pembentukan es di daerah beriklim dingin yang dapat memutus kabel anoda gantung; (3) pantau E_off pada dinding dasar tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki penyimpanan air tawar berdiameter 15 m dengan air beresistivitas 4.000 Ω·cm memerlukan anoda gantung ICCP berbasis titanium MMO dengan tegangan lebih tinggi agar arus mampu menjangkau sudut dasar tangki tanpa mengotori kualitas air. Latihan: sebutkan dua masalah operasional anoda gantung di tangki yang mengalami fluktuasi level air tinggi.</p>
  <h4>Batas Cakupan</h4><p>Proteksi sisi eksternal dasar tangki yang kontak tanah dibahas tuntas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aplikasi internal Bab 10 dengan aplikasi tangki penyimpanan penuh Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan anoda timbal-perak atau paduan tidak bersertifikat di dalam tangki penyimpanan air minum.</p>
  </details>
  <details>
  <summary><h3>F. Batas Teknis Proteksi Katodik Internal dan Alternatifnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas teknis proteksi katodik internal dan alternatifnya dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi di mana CP internal tidak ekonomis dan harus diganti dengan pemilihan material atau pelapisan.</p>
  <h4>Poin bahasan</h4><p>Kendala pipa panjang berdiameter sempit, elektrolit beresistivitas sangat tinggi (hidrokarbon murni), dan risiko evolusi gas di ruang tertutup (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_limit (batas resistivitas elektrolit efektif), risiko akumulasi gas H2/Cl2 di ruang tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) periksa apakah fluida selalu terhubung fase air kontinu; (2) bila fluida adalah minyak mentah atau air murni boiler, tolak CP dan gunakan pelapis internal atau inhibitor; (3) bila terdapat risiko ledakan gas hidrogen dalam ruang sempit, batasi potensial atau ganti metode proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa transmisi bahan bakar kering tidak memiliki elektrolit penghantar ion sehingga sistem CP internal sama sekali tidak berguna. Pada kondisi tersebut, pengendalian korosi difokuskan pada pembuangan air bebas (dewatering) dan injeksi inhibitor kimia. Latihan: identifikasi tiga parameter fluida yang menentukan kelayakan CP internal.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti studi desain proses kimia.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan proteksi internal sebelum memasuki bab aplikasi utama pipa darat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba melindungi pipa hidrokarbon fase tunggal menggunakan anoda korban internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aplikasi Pipa Bawah Tanah (On-Land Pipelines)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip desain dan perangkat keras pada sistem pipa transmisi darat, termasuk perlindungan di penyeberangan jalan dan evaluasi casing.</p>
  <details>
  <summary><h3>A. Desain Sistem CP Jalur Pipa Transmisi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain sistem cp jalur pipa transmisi panjang dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak stasiun rectifier (attenuation length) agar potensial di titik tengah jalur tetap aman.</p>
  <h4>Poin bahasan</h4><p>Konsep tahanan aksial pipa, konduktansi pelapis, dan kurva atenuasi potensial sepanjang jalur transmisi (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE(x) (pergeseran potensial pada jarak x dari drain point, mV), L_eff (panjang efektif satu stasiun ICCP, km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung kebutuhan arus per kilometer pipa; (2) periksa batas over-protection di drain point (-1.150 mV vs CSE) dan batas minimum di titik tengah antar-stasiun (-850 mV vs CSE); (3) tempatkan stasiun ICCP lebih rapat bila resistansi pelapis menurun atau tanah sangat korosif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa transmisi baja 3LPE berjarak 40 km dengan dua stasiun ICCP di km 0 dan km 40 (titik tengah km 20). Jika drain point diatur pada -1.100 mV vs CSE dan atenuasi menurunkan potensial menjadi -880 mV di km 20, dua stasiun sudah memadai. Bila kerusakan pelapis membuat titik tengah turun ke -790 mV, tambahkan satu stasiun di km 20. Latihan: sebutkan dampak kenaikan diameter pipa terhadap jarak atenuasi.</p>
  <h4>Batas Cakupan</h4><p>Jalur pipa lepas pantai dengan bracelet anode dibahas terpisah pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan perhitungan I_req Bab 2 dan rating rectifier Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu rectifier berdaya sangat besar di ujung pipa untuk mengejar jarak terlalu jauh sehingga drain point mengalami cathodic disbondment.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Penyeberangan Jalan dan Pipa Casing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penanganan penyeberangan jalan dan pipa casing dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah shielding arus CP oleh selubung baja (casing) yang kontak langsung atau terisi air.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi casing berisolasi dengan spacer dielektrik dan end seal; fenomena shorted casing versus electrolytic contact (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>E_carrier (potensial pipa pembawa), E_casing (potensial selubung luar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosis: (1) ukur E_carrier dan E_casing dari kotak uji penyeberangan; (2) jika kedua nilai identik dan bergerak serentak saat rectifier diputus, diduga kuat terjadi kontak logam (metalic short); (3) bila terhubung melalui air hujan di ruang annular, injeksikan filler dielektrik atau pasang anoda pita di dalam casing.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan di penyeberangan jalan raya menunjukkan E_carrier = -780 mV dan E_casing = -780 mV vs CSE (identik), turun jauh dari rata-rata jalur -920 mV. Indikasi metalic short memaksa investigasi ruang annular untuk memperbaiki end seal atau mengeluarkan spacer rusak. Latihan: jelaskan mengapa desain pipa modern lebih memilih pipa berdinding lebih tebal tanpa casing (uncased crossing).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode pengeboran horizontal (HDD) secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik diagnostik potensial Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel bonding permanen antara pipa carrier dan casing berair tanpa mempertimbangkan kehilangan arus.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Pipa Distribusi Kota dan Jaringan Padat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi pipa distribusi kota dan jaringan padat dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih strategi SACP terdistribusi versus ICCP terpusat pada kawasan permukiman padat utilitas.</p>
  <h4>Poin bahasan</h4><p>Risiko interferensi arus sesat pada pipa utilitas tetangga di bawah jalan kota; penggunaan anoda Mg terdistribusi di samping pipa (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>I_drain_city (arus kecil per segmen terisolasi), risiko arus stray ke pipa air/gas tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) isolasi jaringan pipa baja dari meteran pelanggan dengan insulating fitting; (2) pasang anoda korban Mg kecil terdistribusi di titik-titik kritis untuk meminimalkan medan arus jauh; (3) dokumentasikan seluruh persilangan utilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan pipa gas bertekanan rendah di perumahan padat menggunakan anoda Mg 4,5 kg yang dipasang setiap 100 m daripada satu rectifier ICCP besar. Strategi ini menghilangkan risiko interferensi arus sesat terhadap pipa air bersih dan kabel listrik bawah tanah di sebelahnya. Latihan: sebutkan satu risiko utama jika isolator meteran pelanggan hilang atau dilangkahi pipa jumper.</p>
  <h4>Batas Cakupan</h4><p>Aspek perizinan galian utilitas perkotaan mengikuti regulasi pemerintah daerah setempat.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pengendalian interferensi DC pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rectifier ICCP bertegangan tinggi di tengah jaringan pipa utilitas kota yang saling bersilangan.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Pipa di Area Jembatan dan Transisi Tanah-ke-Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perlindungan pipa di area jembatan dan transisi tanah-ke-udara dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah korosi celah dan serangan atmosferik pada titik keluar pipa dari dalam tanah (soil-to-air interface).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan CP di atas permukaan tanah karena ketiadaan elektrolit kontinu; kombinasi wrapping pita petrolatum/bitumen dengan CP bawah tanah (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_splash (zona transisi tanah-ke-udara sepanjang 0,3–0,5 m di sekitar permukaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bersihkan permukaan pipa di zona 0,5 m di bawah hingga 0,5 m di atas permukaan tanah; (2) aplikasikan sistem pelapis mekanis kedap air yang elastis; (3) pastikan tidak ada genangan air terjebak di antara pembungkus dan baja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa keluar tanah menuju stasiun katup sering berkarat parah tepat di garis permukaan tanah karena kelembapan tinggi, oksigen melimpah, dan terputusnya arus CP di atas tanah. Pembungkusan selongsong heat-shrink sleeve di area transisi efektif menutup celah masuknya uap air. Latihan: jelaskan mengapa arus CP tidak bisa melindungi pipa yang terpapar udara bebas.</p>
  <h4>Batas Cakupan</h4><p>Sistem pengecatan penuh untuk bentang pipa atas tanah (above-ground) mengacu pada Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kerja CP bawah tanah dengan sistem pelapis organik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan inspeksi visual pada titik soil-to-air interface saat survei CP rutin berjalan normal.</p>
  </details>
  <details>
  <summary><h3>E. Rekam Jejak dan Prioritas Rehabilitasi Pipa Tua</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rekam jejak dan prioritas rehabilitasi pipa tua dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data histori potensial CIPS dan kebocoran untuk menentukan prioritas pemasangan ulang pelapis atau penambahan anoda.</p>
  <h4>Poin bahasan</h4><p>Integrasi indeks korosi eksternal dengan data umur pelapis aspal/bitumen lama yang mulai mengalami disbondment luas (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Trend E_off(t), ΔI_req/tahun (laju kenaikan kebutuhan arus seiring penurunan kualitas pelapis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bandingkan grafik arus rectifier selama 5 tahun terakhir; (2) bila arus terus meningkat sementara potensial ujung makin memburuk, identifikasi segmen bermasalah dengan CIPS dan DCVG; (3) evaluasi biaya tambah stasiun CP versus recoating pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa berpelapis coal tar enamel berumur 30 tahun membutuhkan arus 15 A (naik dari 6 A saat komisioning) untuk mempertahankan -850 mV di titik terjauh. Lonjakan 2,5× ini menandakan degradasi pelapis menyeluruh dan menjadi dasar keputusan teknik apakah akan menambah stasiun ICCP atau melakukan rehabilitasi pelapis pada segmen terparah. Latihan: identifikasi dua faktor non-korosi yang juga bisa menyebabkan arus rectifier tiba-tiba naik.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perhitungan sisa umur dinding pipa (remaining life) dari ketebalan ultrasonik merujuk API 570.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan strategi pemeliharaan jangka panjang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menambah arus rectifier tanpa mencari akar masalah lonjakan kebutuhan arus pada pipa tua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Proteksi Katodik Dasar Tangki Penyimpanan (AST)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perlindungan eksternal pelat dasar tangki timbun di atas tanah (Aboveground Storage Tank) yang kontak langsung dengan pasir fondasi.</p>
  <details>
  <summary><h3>A. Karakteristik Korosi Pelat Dasar Tangki di Atas Tanah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada karakteristik korosi pelat dasar tangki di atas tanah dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tantangan distribusi arus di bawah pelat baja berdiameter besar yang bertumpu pada bantal pasir.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kelembapan kapiler, oksigen terlarut tepi tangki, dan resistivitas pasir urugan; perbedaan tangki tanpa liner sekunder versus tangki dengan geomembran HDPE (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>D_tank (diameter tangki, m), A_bottom = π × D_tank² / 4 (luas pelat dasar, m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan apakah tangki memiliki secondary containment liner kedap air di bawah pasir; (2) bila ada liner HDPE, dilarang memakai groundbed jauh karena liner memblokir arus listrik (shielding) — wajib gunakan anoda under-tank.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki bahan bakar berdiameter 30 m memiliki luas dasar A_bottom = π × 30² / 4 = 706,9 m². Dengan rapat arus desain 15 mA/m² untuk pelat telanjang kontak pasir, kebutuhan arus mencapai 10,6 A. Bila ada liner HDPE di bawah pasir, seluruh anoda harus diletakkan di antara liner dan pelat dasar tangki. Latihan: hitung luas dasar dan arus desain tangki berdiameter 20 m pada i_d = 12 mA/m².</p>
  <h4>Batas Cakupan</h4><p>Inspeksi ketebalan ultrasonik dan perbaikan pelat dasar tangki mengacu pada standar API 653.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu pemilihan konfigurasi anoda pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Memasang groundbed ICCP di luar tanggul tangki padahal di bawah dasar tangki terpasang lembar plastik HDPE kedap arus.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Anoda Grid MMO di Bawah Pelat Dasar (Under-Tank)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sistem anoda grid mmo di bawah pelat dasar (under-tank) dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kisi anoda pita titanium MMO di dalam lapisan pasir tepat di bawah dasar tangki.</p>
  <h4>Poin bahasan</h4><p>Susunan pita anoda MMO bersilang dengan batang konduktor titanium (conductor bar); jarak aman vertikal dari pelat dasar untuk mencegah hubung singkat (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>s_grid (jarak spasi pita MMO, umumnya 1,0–2,0 m), h_sand (tebal pasir pemisah antara anoda dan pelat dasar, umumnya 10–15 cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gelar lapisan pasir bersih bebas klorida di atas liner; (2) bentangkan pita MMO dan las titik pada conductor bar titanium; (3) pasang tabung slotted PVC untuk elektroda referensi permanen menuju pusat tangki; (4) tutup dengan lapisan pasir pelindung sebelum pelat dasar dipasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki baru berdiameter 40 m memakai kisi pita MMO berjarak 1,5 m di atas geomembran dengan ketebalan pasir penutup 12 cm. Konfigurasi ini memastikan distribusi arus merata hingga ke pusat tangki, menghilangkan zona mati potensial yang sering terjadi pada metode anoda keliling. Latihan: jelaskan fungsi lapisan pasir tipis yang harus dipadatkan merata di atas pita MMO.</p>
  <h4>Batas Cakupan</h4><p>Berlaku ideal untuk tangki baru atau saat penggantian penuh pelat dasar (floor replacement).</p>
  <h4>Keterkaitan</h4><p>Menggunakan spesifikasi anoda MMO dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pasir pantai berkandungan garam tinggi sebagai bantal urugan tepat di bawah pelat dasar tangki.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Anoda Perimeter, Deep Bed, dan Pengeboran Miring</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sistem anoda perimeter, deep bed, dan pengeboran miring dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan opsi retrofitting proteksi katodik untuk tangki lama yang tidak memiliki akses bawah dasar.</p>
  <h4>Poin bahasan</h4><p>Keunggulan dan keterbatasan anoda perimeter miring (angled anodes) versus deep anode bed untuk menjangkau bagian tengah tangki berdiameter besar (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>r_tank (jari-jari tangki, m), efektivitas lemparan arus ke titik pusat tangki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan anoda perimeter miring untuk tangki berdiameter kecil (&lt;15 m) tanpa liner; (2) untuk tangki berdiameter besar (&gt;25 m), kombinasikan deep anode bed di dekat tanggul agar jalur arus masuk jauh di bawah tanah; (3) pasang tabung akses elektroda di bawah tangki bila memungkinkan saat perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tangki berdiameter 35 m tanpa liner, anoda vertikal dangkal di sekeliling ring wall hanya mempolarisasi tepi 3–4 m terluar, meninggalkan pusat tangki kurang terlindungi. Penambahan deep anode bed sedalam 60 m memperbesar jarak sebaran arus menuju pusat pelat dasar. Latihan: sebutkan satu risiko utama bila titik pusat tangki tidak diukur secara langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak efektif bila terdapat fondasi beton penuh atau lapisan aspal tebal kedap ion di bawah pelat.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif praktis dari metode grid Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan seluruh dasar tangki terlindungi hanya berdasarkan pembacaan potensial di sekeliling dinding tepi (perimeter).</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Listrik Pipa Terkait dan Grounding Tangki</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada isolasi listrik pipa terkait dan grounding tangki dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan sistem proteksi katodik dasar tangki dari jaringan pembumian tembaga kilang.</p>
  <h4>Poin bahasan</h4><p>Pengaruh grounding rod tembaga terhadap kehilangan arus CP; pemakaian sel dekopel atau polarization cell untuk tetap menjamin keselamatan petir dan arus gangguan (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>I_ground_leak (arus DC bocor menuju jaringan tembaga), rating arus gangguan AC solid-state decoupler (SSD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pasang flensa isolasi pada semua pipa masuk dan keluar tangki; (2) gantikan koneksi langsung kabel grounding tembaga dengan grounding seng atau sambungkan melalui solid-state decoupler (SSD) yang memblokir DC tetapi melewatkan petir/AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki yang terhubung langsung ke grid grounding tembaga pabrik kehilangan lebih dari 70% arus CP menuju kabel tembaga akibat potensial tembaga yang jauh lebih mulia dibanding baja. Pemasangan SSD memulihkan potensial dasar tangki ke -900 mV sekaligus menjaga jalur aman sambaran petir. Latihan: jelaskan mengapa kabel grounding keselamatan tidak boleh diputus begitu saja tanpa alat pengganti.</p>
  <h4>Batas Cakupan</h4><p>Kaidah proteksi petir bangunan industri merujuk pada standar keselamatan kelistrikan nasional/internasional.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan perangkat isolasi Bab 8 dan proteksi AC Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melepas langsung kabel grounding tembaga tangki bahan bakar tanpa menggantinya dengan decoupling device yang teruji.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Potensial di Bawah Dasar Tangki</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran potensial di bawah dasar tangki dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keterwakilan data potensial pusat tangki melalui tabung pemantau dan referensi permanen.</p>
  <h4>Poin bahasan</h4><p>Pemasangan pipa slotted PVC di bawah pelat dasar untuk menaruh elektroda CSE portabel atau penanaman elektroda referensi permanen (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>E_edge (potensial tepi tangki), E_center (potensial pusat tangki).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) sisipkan pipa slotted horizontal melintasi pusat dasar tangki saat konstruksi; (2) tarik elektroda CSE menggunakan tali ukur dari tepi hingga titik tengah saat survei; (3) bandingkan profil E_edge terhadap E_center.</p>
  <h4>Contoh &amp; latihan</h4><p>Data survei pada tangki diameter 28 m mencatat E_edge = -1.020 mV vs CSE sedangkan E_center = -810 mV vs CSE. Perbedaan 210 mV ini menunjukkan bahwa tepi tampak aman, tetapi area tengah belum memenuhi kriteria -850 mV dan memerlukan peningkatan distribusi arus. Latihan: diskusikan kelemahan elektroda referensi permanen setelah tertanam lebih dari 10 tahun.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi visual korosi bawah tanah tetap dilakukan pada jadwal buka tangki (internal inspection API 653).</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik pemantauan potensial Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan tepi tangki mewakili seluruh bagian tengah yang paling jauh dari anoda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Proteksi Katodik Struktur Laut dan Pipa Bawah Laut</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah persyaratan khusus lingkungan kelautan berkonduktivitas tinggi, mencakup anjungan lepas pantai, pipa bawah laut, dan lambung kapal.</p>
  <details>
  <summary><h3>A. Lingkungan Laut, Salinitas, dan Rapat Arus ISO 15589-2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lingkungan laut, salinitas, dan rapat arus iso 15589-2 dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter desain arus awal, rata-rata, dan akhir berdasarkan kedalaman, suhu, dan arus laut.</p>
  <h4>Poin bahasan</h4><p>Pengaruh oksigen terlarut, gelombang, pertumbuhan biota laut (biofouling), dan zona pasang surut/splash zone terhadap laju korosi dan kebutuhan arus (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_sw (resistivitas air laut tipikal 20–30 Ω·cm), i_initial, i_mean, i_final (mA/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bagi struktur menjadi zona terendam penuh, terkubur lumpur laut (mud zone), dan pasang surut; (2) terapkan rapat arus lebih tinggi di daerah tropis berarus kuat (contoh: awal 150 mA/m², rata-rata 70–90 mA/m² untuk baja telanjang); (3) hitung arus total setiap zona.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur kaki anjungan baja telanjang di laut tropis dengan luas terendam 2.000 m² membutuhkan arus polarisasi awal (i_init = 150 mA/m²) sebesar 300 A agar cepat membentuk lapisan calcareous deposit. Setelah lapisan terbentuk, arus rata-rata turun ke kisaran 140–180 A. Latihan: bandingkan rapat arus di lumpur laut anaerob terhadap air laut beroksigen.</p>
  <h4>Batas Cakupan</h4><p>Zona percikan (splash zone) di atas garis pasang tertinggi tidak terlindungi oleh CP terendam dan wajib memakai pelapis tebal/sheathing.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung untuk desain anoda Al-Zn-In Bab 4 dan subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan rapat arus awal (initial polarization) sehingga struktur gagal membentuk film pelindung kapur sejak awal.</p>
  </details>
  <details>
  <summary><h3>B. Desain Anoda Stand-Off pada Anjungan Lepas Pantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain anoda stand-off pada anjungan lepas pantai dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi anoda batang lepas pantai menggunakan rumus McCoy atau Dwight yang disesuaikan.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi anoda batang ramping Al-Zn-In yang dipasang berjarak (stand-off) dari kaki baja agar arus menyebar merata (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>R_so (resistansi anoda stand-off di air laut, Ω), A_a (luas permukaan terpapar anoda, m²), r_eq (jari-jari efektif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus praktis McCoy (air laut): R_so = 0,315 × ρ_sw / √(A_a) (dengan ρ dalam Ω·cm dan A_a dalam cm²). Langkah: (1) hitung luas permukaan aktif anoda; (2) hitung resistansi R_so pada kondisi awal dan kondisi akhir (saat dimensi menyusut); (3) verifikasi arus akhir tetap memenuhi I_final.</p>
  <h4>Contoh &amp; latihan</h4><p>Anoda Al-Zn-In memiliki luas permukaan aktif awal A_a = 10.000 cm² di air laut ρ_sw = 25 Ω·cm. Resistansi awalnya adalah R_so = 0,315 × 25 / √10.000 = 0,0788 Ω. Dengan driving voltage 0,25 V (baja -0,80 V vs Ag/AgCl, anoda -1,05 V), keluaran arus awal mencapai 3,17 A per anoda. Latihan: hitung penurunan arus bila luas permukaan anoda menyusut 50% pada akhir umur pakai.</p>
  <h4>Batas Cakupan</h4><p>Struktur laut yang sangat dalam memerlukan koreksi temperatur dingin dan tekanan tinggi terhadap kapasitas Al-Zn-In.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip resistansi elektrokimia Bab 4 ke geometri lepas pantai.</p>
  <h4>Kesalahan umum</h4><p>Mengelas anoda langsung menempel pada kaki baja (flush-mounted) pada area arus kuat tanpa mengevaluasi pengurangan arus keluar.</p>
  </details>
  <details>
  <summary><h3>C. Anoda Bracelet pada Pipa Bawah Laut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anoda bracelet pada pipa bawah laut dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spasi dan massa anoda gelang di sekeliling pipa transmisi minyak dan gas bawah laut.</p>
  <h4>Poin bahasan</h4><p>Konstruksi half-shell bracelet Al-Zn-In atau Zn yang disesuaikan dengan ketebalan lapisan pemberat beton; efek pendinginan vs fluida panas dalam pipa (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>s_br (interval jarak pemasangan antar bracelet, m), T_surface (suhu permukaan luar pipa laut, °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung luas pipa per segmen dan faktor kerusakan pelapis bawah laut; (2) periksa penurunan efisiensi elektrokimia anoda bila suhu permukaan pipa panas (&gt;40 °C); (3) tentukan massa satu unit bracelet dan spasi pemasangan (umumnya setiap 10–15 batang pipa).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa bawah laut berpelapis FBE + pemberat beton sepanjang 10 km menggunakan anoda bracelet Al-Zn-In tiap jarak 144 m (12 batang pipa 12 m). Penempatan berkala ini menjaga keseragaman potensial di seluruh panjang pipa sekaligus tetap memungkinkan peletakan dari kapal pipelaying. Latihan: sebutkan alasan kapasitas praktis anoda Zn/Al turun pada pipa panas terkubur lumpur laut.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan kabel continuity strap wajib dilakukan dari anoda ke dinding baja pipa di bawah lapisan beton.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pemilihan geometri Bab 3E dengan aplikasi pipa laut.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontinuitas las strap sehingga anoda bracelet tidak tersambung elektrik ke pipa baja.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Lambung Kapal dan Dermaga (Piling)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi lambung kapal dan dermaga (piling) dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara sistem anoda korban dan ICCP lambung kapal berdasarkan ukuran dan pola pelayaran.</p>
  <h4>Poin bahasan</h4><p>Anoda pelat baja/seng/aluminium pada kapal kecil vs ICCP otomatis dengan perisai dielektrik (dielectric shield) di sekeliling anoda pada kapal besar (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan aliran lambung (knot), luas perisai dielektrik di sekitar anoda ICCP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) untuk kapal kecil atau tongkang, gunakan anoda pelat korban yang mudah diganti saat docking; (2) untuk kapal kargo/tanker besar, pasang ICCP potensial konstan dengan perisai epoksi tebal di sekitar anoda untuk mencegah pelepasan cat lokal; (3) hubungkan baling-baling melalui shaft grounding slip ring.</p>
  <h4>Contoh &amp; latihan</h4><p>Kapal tanker laut besar memakai sistem ICCP otomatis agar mampu menyesuaikan arus saat berlayar cepat di air hangat maupun saat berlabuh di pelabuhan payau. Tanpa shaft grounding slip ring, baling-baling perunggu tidak terhubung listrik dengan lambung sehingga dapat mengalami korosi atau memicu erosi bantalan poros. Latihan: jelaskan fungsi perisai dielektrik selebar 1–2 m di sekitar anoda lambung.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan cat anti-fouling lambung kapal dibahas dalam literatur pelapis kelautan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan penerapan ICCP otomatis dari Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Memasang anoda ICCP tepat di atas cat tipis biasa tanpa lapisan perisai dielektrik tahan alkali.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi Bawah Laut dengan ROV dan Referensi Ag/AgCl</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada inspeksi bawah laut dengan rov dan referensi ag/agcl dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keefektifan proteksi katodik pada struktur lepas pantai melalui pemantauan potensial bawah air.</p>
  <h4>Poin bahasan</h4><p>Pengukuran contact stabbing dan trailing wire menggunakan Remotely Operated Vehicle (ROV) dilengkapi sel Ag/AgCl ganda; estimasi visual sisa persen massa anoda (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>E_Ag/AgCl (kriteria proteksi umumnya -800 mV hingga -1.050 mV vs Ag/AgCl), % depletion (persentase konsumsi fisik anoda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kalibrasi elektroda Ag/AgCl sebelum penyelaman; (2) sentuhkan probe baja tajam pada kaki struktur untuk menembus lapisan biota laut; (3) catat potensial serta foto persentase konsumsi tiap anoda; (4) jadwalkan pemasangan anoda retrofit bila potensial naik lebih positif dari -800 mV.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi ROV pada kedalaman 45 m mencatat potensial kaki anjungan rata-rata -940 mV vs Ag/AgCl dengan sisa massa anoda sekitar 55% pada tahun ke-12. Data ini menegaskan sistem bekerja sesuai umur desain 20 tahun tanpa memerlukan intervensi retrofit dini. Latihan: jelaskan mengapa pengukuran drop cell dari dek atas bisa kurang akurat dibanding pengukuran probe ROV.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi penyelam komersial dan pengoperasian ROV tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus verifikasi lapangan lingkungan laut.</p>
  <h4>Kesalahan umum</h4><p>Menekan probe kontak pada permukaan yang masih tertutup cat tebal atau teritip sehingga menghasilkan pembacaan potensial palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Interferensi Arus Sesat Arus Searah (DC Stray Current)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bahaya korosi dipercepat akibat arus DC liar dari sistem kereta listrik, pengelasan, maupun rectifier CP tetangga, serta cara mitigasinya.</p>
  <details>
  <summary><h3>A. Mekanisme Korosi Arus Sesat DC dan Laju Pelarutan Faraday</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme korosi arus sesat dc dan laju pelarutan faraday dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan massa baja ekstrem di titik keluar arus sesat menuju tanah.</p>
  <h4>Poin bahasan</h4><p>Daerah penangkapan arus (pick-up zone, katodik) dan daerah pelepasan arus (discharge zone, anodik agresif); hubungan langsung massa hilang terhadap arus DC (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>m_loss (massa baja terkorosi per tahun, kg), I_stray (arus sesat keluar, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum Faraday untuk besi (Fe → Fe2+ + 2e-): setiap 1 A arus DC yang meninggalkan permukaan baja secara kontinu selama 1 tahun melarutkan sekitar 9,13 kg besi! Langkah: (1) ukur arah dan besar arus discharge; (2) konversi ke kehilangan massa per tahun; (3) bandingkan dengan tebal dinding lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika arus sesat sebesar 2,0 A meninggalkan pipa baja pada cacat pelapis seluas 10 cm² selama 1 tahun, massa baja yang larut mencapai 2,0 × 9,13 = 18,26 kg! Karena terkonsentrasi di area cacat kecil, kebocoran menembus dinding pipa dapat terjadi hanya dalam hitungan minggu. Latihan: hitung massa baja hilang jika arus discharge 0,5 A berlangsung terus selama 6 bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korosi kimia murni tanpa aliran arus eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urgensi inspeksi persilangan utilitas Bab 11 dan mitigasi Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran cepat di dekat rel kereta listrik hanya disebabkan kualitas tanah buruk tanpa menyelidiki arus sesat.</p>
  </details>
  <details>
  <summary><h3>B. Sumber Utama: Rel Kereta Listrik, Pengelasan, dan CP Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sumber utama: rel kereta listrik, pengelasan, dan cp tetangga dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala interferensi dinamis (kereta/las) dari interferensi statis (groundbed rectifier lain).</p>
  <h4>Poin bahasan</h4><p>Potensial fluktuatif tak menentu akibat lalu lintas kereta listrik (transit DC) versus pergeseran potensial stabil positif dari sistem ICCP pihak ketiga (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_dynamic (fluktuasi tegangan pipa terhadap waktu), pola korelasi waktu dengan jadwal operasi beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pasang pencatat data beresolusi tinggi (1 sampel/detik) selama minimal 24 jam; (2) identifikasi apakah lonjakan positif bersifat periodik mengikuti jam sibuk kereta atau konstan; (3) lakukan uji ON/OFF rectifier tetangga di sekitar persilangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekaman data logger 24 jam menunjukkan potensial pipa melonjak liar dari -920 mV ke +150 mV setiap 10 menit pada siang hari dan kembali stabil pada pukul 01.00–04.00 dini hari saat kereta listrik berhenti beroperasi. Pola ini membuktikan sumber interferensi berasal dari sistem traksi DC dinamis. Latihan: bedakan pola grafik datalogger interferensi dinamis vs interferensi statis rectifier.</p>
  <h4>Batas Cakupan</h4><p>Analisis induksi medan elektromagnetik AC dari saluran udara tegangan tinggi (SUTET) dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama pemilihan metode mitigasi di subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil satu pembacaan voltmeter sesaat di area kereta listrik dan menganggap nilainya mewakili kondisi permanen.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Interferensi Statis: Interference Bond dan Resistor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mitigasi interferensi statis: interference bond dan resistor dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jembatan arus terkendali antara dua pipa bersilangan untuk mengembalikan arus sesat tanpa korosi.</p>
  <h4>Poin bahasan</h4><p>Penentuan titik nol (no-change point) dengan uji ON/OFF rectifier pengganggu; penyetelan resistor variabel pada kotak bonding agar tidak mencuri arus berlebih (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>R_bond (resistansi pembatas arus bonding, Ω), I_bond (arus balik yang diizinkan mengalir, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur potensial pipa terganggu saat rectifier pengganggu ON dan OFF; (2) hubungkan kedua pipa melalui resistor variabel; (3) sesuaikan nilai resistansi hingga potensial pipa terganggu kembali ke nilai alaminya (atau lebih negatif) saat rectifier pengganggu hidup.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat rectifier pipa A dihidupkan, potensial pipa B yang bersilangan melompat positif dari -600 mV menjadi -480 mV. Pemasangan resistance bond sebesar 0,5 Ω mengalirkan arus balik kecil 0,4 A menuju pipa A sehingga potensial pipa B pulih menjadi -620 mV tanpa membebani sistem A secara berlebihan. Latihan: jelaskan risiko jika kedua pipa dihubungkan dengan kabel solid tanpa resistor.</p>
  <h4>Batas Cakupan</h4><p>Wajib dilakukan atas persetujuan tertulis kedua pemilik infrastruktur pipa.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan prosedur kotak uji persilangan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Memasang solid bond permanen pada pipa milik dua perusahaan berbeda tanpa menghitung perpindahan arus balik.</p>
  </details>
  <details>
  <summary><h3>D. Mitigasi Interferensi Dinamis: Electrical Drainage</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mitigasi interferensi dinamis: electrical drainage dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sistem drainase terkendali untuk membuang arus sesat traksi DC kembali ke substasi kereta.</p>
  <h4>Poin bahasan</h4><p>Perbedaan drainase terpolarisasi (polarized drainage dengan dioda/thyristor) dan drainase arus paksa (forced drainage) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>I_drain (arus balik maksimum menuju rel negatif substasi), tegangan ambang konduksi dioda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi substasi traksi terdekat yang menjadi tujuan arus kembali; (2) pasang sakelar drainase terpolarisasi sehingga arus hanya mengalir dari pipa menuju rel saat potensial pipa lebih positif dari rel; (3) cegah arus balik saat polaritas rel berbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja yang melintasi dekat substasi kereta listrik memasang unit polarized drainage. Saat kereta melintas dan menaikkan tegangan pipa ke arah positif, dioda membuka jalur logam aman menuju rel negatif substasi, mencegah arus meninggalkan pipa lewat tanah. Latihan: sebutkan satu kelemahan drainase terpolarisasi jika tidak dilengkapi pemantauan arus balik.</p>
  <h4>Batas Cakupan</h4><p>Perancangan jalur pengembalian arus internal perusahaan kereta berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi mitigasi ketika bonding pasif tidak mencukupi.</p>
  <h4>Kesalahan umum</h4><p>Membuat sambungan kabel langsung dari pipa ke rel kereta tanpa penyearah searah.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Desain Preventif di Koridor Bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi desain preventif di koridor bersama dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi risiko interferensi sejak tahap perencanaan rute pipa baru.</p>
  <h4>Poin bahasan</h4><p>Jarak aman minimum groundbed dari pipa pihak ketiga, penempatan anoda korban lokal di titik persilangan, dan pelapisan ekstra tebal di sekitar persilangan (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>d_cross (jarak persilangan vertikal, umumnya minimal 0,3–0,6 m dengan pelapis ekstra).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jauhkan groundbed ICCP dari struktur logam asing minimal 50–100 m jika memungkinkan; (2) tingkatkan kualitas pelapis di sepanjang 10 m sisi kiri-kanan titik persilangan; (3) koordinasikan desain bersama sejak awal lewat komite korosi regional.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memindahkan rencana groundbed sejauh 120 m menjauhi jalur pipa utilitas lain dan memasang selongsong epoksi ekstra tebal pada zona persilangan, arus interferensi statis turun lebih dari 80% dibandingkan desain awal. Latihan: susun tiga butir koordinasi wajib sebelum menyalakan rectifier ICCP baru di dekat utilitas pihak ketiga.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aspek hukum sengketa kerusakan utilitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perencanaan koridor dengan manajemen risiko interferensi AC di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan unit rectifier ICCP baru berdaya besar tanpa menguji dampaknya pada pipa perusahaan tetangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Interferensi Arus Bolak-Balik (AC) dan Mitigasi Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bahaya tegangan sentuh keselamatan dan risiko korosi AC pada pipa baja yang berbagi koridor dengan saluran transmisi listrik tegangan tinggi (SUTET).</p>
  <details>
  <summary><h3>A. Mekanisme Induksi Tegangan AC pada Pipa Paralel SUTET</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme induksi tegangan ac pada pipa paralel sutet dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kopling induktif, kapasitif, dan konduktif antara saluran udara tegangan tinggi dan pipa bawah tanah.</p>
  <h4>Poin bahasan</h4><p>Peningkatan tegangan induksi seiring panjang paralelisme, arus beban SUTET, dan kualitas tinggi pelapis modern (FBE/3LPE) yang menghalangi pembumian alami pipa (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>V_AC (tegangan AC terinduksi pada pipa terhadap tanah jauh, V_rms), i_AC (rapat arus AC pada cacat pelapis, A/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus aproksimasi rapat arus AC pada cacat pelapis kecil melingkar: i_AC = 8 × V_AC / (ρ × π × d_h), dengan d_h diameter cacat (m), ρ resistivitas tanah (Ω·m). Langkah: (1) ukur V_AC di kotak uji; (2) ukur resistivitas tanah lokal; (3) evaluasi rapat arus i_AC pada ukuran cacat standar 1 cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa 3LPE sejajar SUTET 500 kV memiliki tegangan terinduksi V_AC = 10 V pada tanah beresistivitas rendah ρ = 15 Ω·m. Untuk cacat holiday kecil berdiameter d_h = 0,0113 m (luas 1 cm²), rapat arus AC mencapai i_AC = (8 × 10) / (15 × π × 0,0113) ≈ 150 A/m², jauh melampaui ambang risiko korosi AC (30 A/m²)! Latihan: hitung i_AC jika resistivitas tanah naik menjadi 50 Ω·m.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan elektromagnetik medan induksi transien kompleks dilakukan dengan perangkat lunak khusus di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu ambang desain mitigasi keselamatan dan korosi di subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Mengira pelapis modern bebas cacat tidak memerlukan mitigasi AC, padahal justru pelapis beresistansi tinggi memerangkap tegangan induksi.</p>
  </details>
  <details>
  <summary><h3>B. Ambang Batas Keselamatan Sentuh dan Risiko Korosi AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ambang batas keselamatan sentuh dan risiko korosi ac dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan standar tegangan sentuh aman personel dari ambang rapat arus penyebab korosi sumuran AC.</p>
  <h4>Poin bahasan</h4><p>Batas keselamatan sentuh umumnya 15 V_rms untuk area akses bebas tanpa peralatan mitigasi; ambang korosi AC rendah (&lt;30 A/m²), sedang (30–100 A/m²), dan tinggi (&gt;100 A/m²) (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>V_touch (tegangan sentuh, V_rms), i_AC_crit (ambang 30 A/m² dan 100 A/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa tegangan AC kotak uji terhadap batas keselamatan 15 V_rms; (2) periksa rapat arus AC pada kupon uji (minimal 1 cm²); (3) bila i_AC &gt; 30 A/m² (atau &gt; 100 A/m²), wajib segera pasang sistem mitigasi AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim lapangan mengukur tegangan AC 22 V pada tiang kotak uji di bawah SUTET. Nilai ini melampaui batas aman 15 V_rms sehingga wajib dipasang tanda bahaya, prosedur kerja berisolasi, dan program pembumian AC segera. Latihan: sebutkan mengapa rasio rapat arus AC terhadap DC (i_AC / i_DC) ikut memengaruhi laju korosi AC.</p>
  <h4>Batas Cakupan</h4><p>Batas tegangan sentuh nasional dapat berbeda sedikit sesuai regulasi ketenagalistrikan lokal.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan perangkat SSD pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pengukuran tegangan DC biasa tanpa mengatur multimeter ke mode AC saat inspeksi di bawah SUTET.</p>
  </details>
  <details>
  <summary><h3>C. Solid-State Decoupler (SSD) untuk Pembumian AC Tanpa Bocor DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada solid-state decoupler (ssd) untuk pembumian ac tanpa bocor dc dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaplikasikan perangkat pemisah yang memblokir arus DC proteksi katodik sekaligus mengalirkan arus induksi AC dan petir ke tanah.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja SSD dibandingkan polarization cell cair lama yang memerlukan pemeliharaan elektrolit; rating arus gangguan AC (fault current rating) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>V_threshold (tegangan blokir DC, umumnya -2/+2 V), I_fault (rating arus gangguan sesaat, kA rms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung arus gangguan maksimum saluran SUTET bila terjadi sambaran petir/hubungsingkat; (2) pilih SSD dengan rating arus steady-state AC dan fault current yang memadai; (3) hubungkan pipa ke elektroda grounding melalui SSD.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik masuk pipa di dekat menara transmisi 150 kV, SSD dipasang antara pipa dan kawat pembumian seng (zinc ribbon). Arus CP DC tertahan agar tidak bocor ke tanah, sedangkan tegangan induksi AC steady-state turun dari 18 V menjadi 1,5 V. Latihan: sebutkan keunggulan keselamatan SSD dibanding sel polarisasi berbasis KOH cair.</p>
  <h4>Batas Cakupan</h4><p>Desain rangkaian internal semikonduktor SSD merupakan hak paten pabrikan.</p>
  <h4>Keterkaitan</h4><p>Juga digunakan pada isolasi grounding tangki di Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel grounding langsung dari pipa ke ground rod SUTET tanpa SSD sehingga seluruh arus CP hilang ke tanah.</p>
  </details>
  <details>
  <summary><h3>D. Elektroda Pembumian Pipa (Zinc Ribbon / Copper Wire)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada elektroda pembumian pipa (zinc ribbon / copper wire) dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tata letak kawat pembumian paralel untuk menurunkan tegangan AC di koridor panjang.</p>
  <h4>Poin bahasan</h4><p>Perbandingan zinc ribbon yang kompatibel dengan CP versus kawat tembaga berlapis plastik atau terhubung lewat SSD (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>R_g_AC (resistansi pembumian jaringan mitigasi AC, Ω), L_ribbon (panjang pita seng pembumian, m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tanam pita seng sejajar pipa pada titik puncak tegangan AC (biasanya dekat perubahan arah jalur pipa atau ujung paralelisme); (2) hubungkan melalui kotak uji ber-SSD atau langsung (untuk pita seng kompatibel); (3) ukur ulang V_AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan 200 m pita seng pembumian paralel melalui SSD di titik ujung paralelisme pipa 16 inci memangkas tegangan induksi AC dari 25 V menjadi di bawah 3 V secara stabil sepanjang tahun. Latihan: jelaskan risiko korosi jika pita tembaga dipasang terhubung langsung tanpa SSD.</p>
  <h4>Batas Cakupan</h4><p>Pekerjaan penggalian di bawah menara SUTET wajib mematuhi izin jarak aman operasi kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan prosedur pemantauan keselamatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan efektivitas pita seng di lapisan tanah berbatu sangat kering beresistivitas tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kupon AC dan Verifikasi Pasca-Mitigasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran kupon ac dan verifikasi pasca-mitigasi dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rapat arus korosi AC benar-benar berada di bawah ambang aman pasca-pemasangan mitigasi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan kupon 1 cm² dengan shunt AC dan pencatat data kontinu; verifikasi serentak antara nilai V_AC, i_AC, dan E_off DC (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>i_AC_post (rapat arus AC setelah mitigasi, A/m²), E_off_post (potensial DC tetap ≤ -850 mV vs CSE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur tegangan AC di kupon sebelum dan sesudah mitigasi diaktifkan; (2) pastikan i_AC turun di bawah 30 A/m² dan rasio i_AC/i_DC tidak memicu korosi aktif; (3) pastikan potensial DC tetap memenuhi kriteria NACE SP0169-2024.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasca-pemasangan SSD dan zinc ribbon, pengukuran kupon 1 cm² menunjukkan i_AC turun dari 145 A/m² menjadi 12 A/m² sementara E_off DC tetap terjaga di -910 mV vs CSE. Kedua aspek keselamatan dan proteksi korosi tercapai serentak. Latihan: rancang jadwal pengukuran ulang apabila beban listrik SUTET dinaikkan oleh operator jaringan.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi menyeluruh korosi AC harus dikaji ulang tiap kali ada modifikasi kapasitas saluran transmisi.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian gangguan eksternal sebelum beralih ke metode proteksi anodik di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mitigasi AC selesai hanya dengan melihat tegangan AC turun di satu titik tanpa mengecek rapat arus i_AC pada kupon.</p>
  </details>
  <details>
  <summary><h3>F. Prosedur Keselamatan Kerja di Dekat Saluran Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prosedur keselamatan kerja di dekat saluran tegangan tinggi dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi personel lapangan dari risiko sengatan listrik transien saat menyentuh pipa atau kotak uji.</p>
  <h4>Poin bahasan</h4><p>Penggunaan alas karet dielektrik (insulating mat), sarung tangan isolasi, klem pembumian sementara, dan sistem grounding lokal saat penggalian (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tegangan kerja aman, jarak aman pendekatan menara SUTET.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur tegangan AC terhadap tanah sebelum menyentuh terminal kotak uji; (2) selalu gunakan alat ukur dengan kabel terisolasi baik dan sarung tangan kelas tegangan sesuai; (3) hindari berdiri di tanah basah sambil memegang dua ujung kabel berbeda potensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melakukan penggalian pemeliharaan pipa di dekat SUTET 500 kV, kru diwajibkan memakai matras pengikat ekuipotensial (equipotential bonding mat) yang dihubungkan ke dinding pipa agar tidak ada beda potensial berbahaya di antara kaki pekerja dan badan pipa jika terjadi lonjakan gangguan listrik. Latihan: susun daftar periksa K3 lima poin sebelum membuka kotak uji di koridor SUTET.</p>
  <h4>Batas Cakupan</h4><p>Panduan keselamatan listrik umum merujuk regulasi K3 ketenagalistrikan nasional.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prosedur keselamatan komisioning Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melepas klem kabel mitigasi AC di satu titik tanpa memasang jumper pengaman sementara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Proteksi Anodik untuk Baja Tahan Karat dan Paduan Pasif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme, syarat metalurgi, peralatan potentiostat, dan batas keselamatan proteksi anodik yang khusus dipakai pada lingkungan asam oksidatif pekat.</p>
  <details>
  <summary><h3>A. Mekanisme Pasivasi dan Kurva Polarisasi Aktif–Pasif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme pasivasi dan kurva polarisasi aktif–pasif dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana menaikkan potensial justru menurunkan laju korosi baja tahan karat hingga ribuan kali.</p>
  <h4>Poin bahasan</h4><p>Pembentukan film oksida kromium sangat tipis (Cr2O3) pada potensial lebih mulia dari E_pp; bahaya zona transpasif bila potensial dinaikkan melewati E_pit (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>E_pp (potensial pasivasi primer), E_pass (jendela potensial pasif), i_crit (rapat arus kritis untuk pasivasi), i_pass (rapat arus pemeliharaan film pasif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan sistem paduan–media benar-benar menampilkan perilaku aktif–pasif tajam; (2) dorong potensial melewati E_pp dengan arus awal besar (passivating current); (3) tahan potensial di tengah zona pasif dengan arus pemeliharaan sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja tahan karat 316L dalam asam sulfat 98% pada suhu 60 °C membutuhkan rapat arus kritis awal besar untuk segera membentuk lapisan pasif. Begitu berada di zona pasif, rapat arus pemeliharaan i_pass turun menjadi kurang dari 1/1.000 kali arus korosi bebas, memangkas laju korosi dari milimeter/tahun menjadi mikrometer/tahun. Latihan: gambarkan skema kurva potensial vs log(i) dan tandai zona aktif, pasif, serta transpasif.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh diterapkan pada logam tanpa perilaku aktif–pasif stabil seperti baja karbon di air laut.</p>
  <h4>Keterkaitan</h4><p>Memperdalam perbandingan prinsip dasar yang diperkenalkan di Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan prinsip proteksi anodik dengan proteksi katodik — arah pergeseran potensialnya justru berlawanan!</p>
  </details>
  <details>
  <summary><h3>B. Potentiostat, Katoda Inert, dan Elektroda Referensi Asam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada potentiostat, katoda inert, dan elektroda referensi asam dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen utama rangkaian proteksi anodik yang berbeda dari rectifier ICCP biasa.</p>
  <h4>Poin bahasan</h4><p>Penggunaan potentiostat elektronik berpresisi tinggi (bukan TR manual) untuk menjaga potensial struktur tetap ketat dalam jendela sempit ±20–50 mV; katoda paduan tahan asam dan elektroda referensi tahan suhu/asam (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>E_control (set-point potensial terkendali), polaritas koneksi: struktur = terminal positif (+), katoda = terminal negatif (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hubungkan struktur tangki ke terminal positif (+) potentiostat; (2) pasang katoda inert tahan asam di dalam tangki; (3) gunakan dua elektroda referensi tahan asam (mis. Ag/AgCl atau Pt khusus) untuk redundansi kontrol otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem pendingin asam sulfat pekat (shell-and-tube heat exchanger 316L), kehilangan kontrol potensial selama beberapa menit saja dapat mengembalikan baja ke zona aktif dengan laju korosi bencana. Karena itu, potentiostat harus dilengkapi catu daya cadangan (UPS) dan elektroda referensi ganda. Latihan: bandingkan risiko kegagalan daya sesaat pada proteksi katodik vs proteksi anodik.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi detail rangkaian kontrol elektronika daya potentiostat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berbanding terbalik dengan rangkaian polaritas rectifier ICCP pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan transformer-rectifier tap manual sederhana tanpa kendali potensiostat otomatis untuk proteksi anodik.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Utama: Tangki Asam Sulfat dan Penukar Kalor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aplikasi utama: tangki asam sulfat dan penukar kalor dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan ekonomis proteksi anodik pada industri pupuk, bahan kimia dasar, dan kilang.</p>
  <h4>Poin bahasan</h4><p>Perpanjangan umur peralatan baja tahan karat 304/316L dalam H2SO4 pekat (93–99%) dan larutan amonium nitrat; pengurangan kontaminasi ion besi dalam produk asam (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>C_acid (konsentrasi asam sulfat, %), T_acid (suhu operasi asam, °C), kandungan Fe terlarut (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) verifikasi konsentrasi asam tetap di atas ambang pasivasi; (2) pasang sistem injeksi arus merata pada ruang dalam penukar kalor asam; (3) pantau konsentrasi ion besi terlarut dalam produk sebagai indikator efisiensi proteksi secara tidak langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Industri pengolahan asam sulfat mampu mengganti material mahal Hastelloy C-276 dengan baja tahan karat 316L yang dilindungi proteksi anodik pada cooler asam sulfat 98% suhu 80 °C, menghasilkan penghematan biaya modal besar sekaligus menjaga kemurnian asam. Latihan: sebutkan dua jenis industri kimia selain asam sulfat yang menggunakan proteksi anodik.</p>
  <h4>Batas Cakupan</h4><p>Asam klorida (HCl) pekat mengandung klorida tinggi dan tidak cocok untuk proteksi anodik baja tahan karat.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alternatif rekayasa material ketika paduan tahan korosi murni terlalu mahal.</p>
  <h4>Kesalahan umum</h4><p>Mencoba melindungi peralatan baja tahan karat di dalam larutan HCl menggunakan proteksi anodik.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Throwing Power pada Geometri Internal Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keunggulan throwing power pada geometri internal kompleks dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa proteksi anodik mampu menjangkau bagian dalam pipa dan celah yang tidak terjangkau CP internal.</p>
  <h4>Poin bahasan</h4><p>Kemampuan potensial pasif menyebar jauh ke dalam tabung penukar kalor kecil karena rapat arus pemeliharaan i_pass sangat rendah (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>L_throw_AP (jarak lemparan proteksi anodik, jauh lebih panjang daripada CP pada diameter yang sama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan media asam konduktif dan memenuhi seluruh tabung; (2) perhatikan bahwa pada tahap awal pasivasi arus besar harus cukup menjangkau tabung terjauh; (3) setelah pasif, arus pemeliharaan menjaga seluruh permukaan secara seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabung penukar kalor berdiameter 25 mm dan panjang 6 m dapat dipertahankan pasif hanya dengan satu katoda pusat karena arus pemeliharaan pasifnya amat kecil sehingga jatuh tegangan sepanjang tabung hampir nol. Latihan: bandingkan jarak lemparan arus CP internal (Bab 10A) dengan proteksi anodik.</p>
  <h4>Batas Cakupan</h4><p>Tetap memerlukan pengawasan batas potensial agar permukaan dekat katoda tidak memasuki zona transpasif.</p>
  <h4>Keterkaitan</h4><p>Memberi kontras teknis langsung terhadap keterbatasan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan katoda terlalu dekat dengan satu sisi dinding tanpa mengecek potensi transpasif lokal.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Kegagalan: Pitting, Kontaminasi Klorida, dan Hilangnya Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada risiko kegagalan: pitting, kontaminasi klorida, dan hilangnya daya dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan katastrofik bila sistem proteksi anodik keluar dari zona aman.</p>
  <h4>Poin bahasan</h4><p>Efek lonjakan ion klorida menurunkan potensial pitting E_pit hingga memotong zona pasif; prosedur aman bila catu daya potentiostat terputus (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin aman = E_pit - E_control (harus selalu lebar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: (1) pantau kadar ion klorida dalam larutan proses secara ketat; (2) sediakan UPS atau alarm darurat jika potentiostat gagal; (3) jika potensial melorot ke zona aktif dan gagal dipulihkan, segera alihkan aliran atau kuras tangki sesuai SOP keselamatan kimia.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontaminasi tak disengaja 200 ppm ion klorida dari kebocoran air pendingin ke dalam asam dapat menggeser E_pit mendekati E_control, memicu korosi sumuran tajam pada baja tahan karat meskipun potentiostat bekerja normal. Latihan: susun tiga langkah tanggap darurat jika potentiostat pada tangki asam mengalami gangguan daya.</p>
  <h4>Batas Cakupan</h4><p>Manajemen bahan kimia berbahaya mengikuti standar K3 industri proses kimia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kegagalan kontrol elektrokimia dengan manajemen keselamatan pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemantauan ion klorida pada media yang dilindungi secara anodik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Komisioning, Pemantauan Rutin, dan Pemecahan Masalah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun panduan operasional lapangan sejak penyalaan pertama (commissioning), jadwal inspeksi berkala, hingga diagnosis sistematis gangguan sistem CP.</p>
  <details>
  <summary><h3>A. Prosedur Komisioning dan Pengukuran Native Potential</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prosedur komisioning dan pengukuran native potential dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan serangkaian pemeriksaan awal yang terstruktur sebelum sistem proteksi katodik dioperasikan permanen.</p>
  <h4>Poin bahasan</h4><p>Urutan wajib: ukur native potential sebelum energi dinyalakan, cek polaritas kabel, periksa flensa isolasi, nyalakan rectifier bertahap pada tap rendah, dan tunggu stabilisasi polarisasi (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>E_native (potensial bebas awal sebelum CP aktif, mV vs CSE), I_init (arus awal saat komisioning, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) verifikasi polaritas (+) ke anoda dan (-) ke pipa sebelum menyalakan sakelar AC; (2) ukur resistansi groundbed; (3) naikkan tegangan tap secara bertahap sambil memantau arus agar tidak melebihi rating dioda; (4) ukur ulang potensial setelah 24 jam–1 minggu stabilisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan paling mahal saat komisioning adalah polaritas terbalik. Pemeriksaan sederhana menggunakan voltmeter atau uji titik nyala memastikan terminal negatif selalu terhubung ke pipa sebelum rectifier dibiarkan berjalan tanpa pengawasan. Latihan: susun daftar periksa 6 langkah komisioning untuk sistem ICCP pipa baru.</p>
  <h4>Batas Cakupan</h4><p>Pengoperasian awal di lingkungan mudah terbakar wajib mengikuti izin kerja panas (hot work permit).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus implementasi fisik dari Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetel rectifier pada tap maksimum saat pertama kali dinyalakan.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Inspeksi dan Pemantauan Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada frekuensi inspeksi dan pemantauan standar dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jadwal pemeriksaan rutin sesuai rekomendasi NACE SP0169-2024 dan ISO 15589-1:2026.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan operasional rectifier tiap 2 bulan (6 kali/tahun); survei potensial titik uji pipa tahunan; inspeksi flensa isolasi dan bonding kritis; audit CIPS/DCVG berkala tiap 3–5 tahun (NACE SP0169-2024; ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval pemantauan: 2 bulan (TR), 1 tahun (test station), 3–5 tahun (CIPS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat V_dc, I_dc, pembacaan shunt, dan kondisi fisik rectifier tiap 2 bulan; (2) ukur E_on dan E_off di seluruh kotak uji setiap tahun; (3) evaluasi tren perbandingan tahun ke tahun untuk mendeteksi penurunan kinerja lebih awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah rectifier tidak diperiksa selama 1 tahun penuh dan mengalami putus sekring di bulan kedua, pipa kehilangan proteksi selama 10 bulan tanpa diketahui. Pemeriksaan dua bulanan (atau RMU harian) memangkas durasi paparan korosi secara drastis. Latihan: buat matriks jadwal pemantauan untuk pipa darat yang dilengkapi 2 rectifier dan 12 kotak uji.</p>
  <h4>Batas Cakupan</h4><p>Regulasi pemerintah setempat bisa menetapkan interval inspeksi lebih ketat untuk pipa migas berisiko tinggi.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan seluruh alat ukur dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan catatan inspeksi tanpa membandingkannya dengan data dasar komisioning.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Gangguan Rectifier: Arus Nol, Arus Turun, Arus Naik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagnosis gangguan rectifier: arus nol, arus turun, arus naik dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pohon keputusan cepat untuk mengisolasi akar masalah berdasarkan pola pembacaan V_dc dan I_dc.</p>
  <h4>Poin bahasan</h4><p>Interpretasi pola (V_dc normal, I_dc = 0 -&gt; kabel putus/sekring DC putus; V_dc = 0, I_dc = 0 -&gt; listrik AC mati/dioda rusak; V_dc normal, I_dc turun -&gt; tanah kering/gas lock sumur; V_dc turun, I_dc naik -&gt; hubung singkat/flensa bocor) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>R_circuit = V_dc / I_dc (resistansi rangkaian aktual, dibandingkan dengan baseline).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung rasio V_dc / I_dc aktual; (2) bandingkan dengan resistansi dasar saat komisioning; (3) jika R naik tajam, periksa kabel putus atau kekeringan groundbed; (4) jika R turun tajam, periksa hubung singkat pipa ke grounding pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Rectifier yang biasanya beroperasi pada 20 V / 10 A (R = 2,0 Ω) tiba-tiba menunjukkan 20 V / 2 A (R = 10,0 Ω) setelah musim kemarau panjang. Kenaikan resistansi lima kali lipat tanpa kerusakan kabel mengarah pada pengeringan tanah di sekitar groundbed dangkal (atau gas blockage pada sumur dalam). Latihan: diagnosis penyebab bila rectifier terbaca 15 V / 18 A dari baseline 20 V / 10 A.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan internal PCB atau transformator dikerjakan oleh teknisi listrik berlisensi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pengujian perangkat Bab 7 dan integritas isolasi Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti unit rectifier utuh sebelum memeriksa sekring, koneksi kabel, dan resistansi tanah.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi, Basis Data Historis, dan Kepatuhan Audit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dokumentasi, basis data historis, dan kepatuhan audit dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola catatan pemantauan agar memenuhi standar ketertelusuran audit keselamatan dan regulasi.</p>
  <h4>Poin bahasan</h4><p>Dokumen wajib: gambar as-built rute kabel/anoda, laporan komisioning, log bacaan TR, grafik tren E_off tahunan, dan riwayat tindakan korektif (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>KPI kepatuhan CP: persentase titik uji yang memenuhi kriteria proteksi (% compliant test points).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) beri nomor unik pada setiap kotak uji, anoda bed, dan rectifier; (2) simpan data dalam format digital ber-timestamp beserta lokasi GPS; (3) tindak lanjuti setiap titik tidak patuh dalam batas waktu yang ditetapkan kebijakan integritas aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada audit keselamatan pabrik, operator dapat membuktikan 98% dari 50 titik uji memenuhi kriteria -850 mV vs CSE selama 3 tahun berturut-turut, sementara 1 titik yang sempat gagal telah diperbaiki dengan penambahan anoda dan diverifikasi ulang. Latihan: sebutkan empat informasi wajib dalam satu formulir log inspeksi rectifier.</p>
  <h4>Batas Cakupan</h4><p>Platform perangkat lunak khusus integritas aset berada di luar cakupan teknis buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek tata kelola pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan catatan di kertas lepas tanpa mencantumkan elektroda referensi yang dipakai atau status ON/OFF pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Operasional Sistem CP dan Penanganan Bahaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keselamatan operasional sistem cp dan penanganan bahaya dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan risiko kelistrikan, gas klorin/hidrogen, dan potensi ledakan di ruang terbatas.</p>
  <h4>Poin bahasan</h4><p>Bahaya evolusi gas H2 di katoda ruang tertutup, gas Cl2 di sekitar groundbed air garam, dan prosedur lock-out/tag-out (LOTO) saat membuka rectifier (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang batas bawah ledakan (LEL) gas hidrogen 4% volume di udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) lakukan LOTO pada sumber AC rectifier sebelum menyentuh terminal internal; (2) pastikan ventilasi sumur dalam tidak tersumbat; (3) gunakan alat deteksi gas bila bekerja di dekat ruang tertutup yang memiliki anoda atau katoda aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembukaan penutup kotak sambungan deep anode bed air payau di area sempit berpotensi melepaskan akumulasi gas klorin dan hidrogen. Ventilasi alami singkat dan pemeriksaan instrumen gas memastikan pekerja aman sebelum mulai melepas baut terminal. Latihan: sebutkan dua bahaya gas elektrokimia yang muncul di sekitar groundbed ICCP di tanah berklorida.</p>
  <h4>Batas Cakupan</h4><p>Standar LOTO detail mengikuti prosedur K3 perusahaan.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan keselamatan SUTET pada Bab 15F.</p>
  <h4>Kesalahan umum</h4><p>Mematikan sakelar output DC saja sementara arus AC masukan transformator masih aktif saat bekerja di dalam panel rectifier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Standar, Regulasi, dan Seleksi Ekonomi Proteksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum peta standar internasional utama yang menjadi rujukan desain serta metode pemilihan ekonomis antara SACP, ICCP, dan proteksi anodik.</p>
  <details>
  <summary><h3>A. Peta Standar Utama: NACE/AMPP SP0169-2024 dan ISO 15589</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peta standar utama: nace/ampp sp0169-2024 dan iso 15589 dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ruang lingkup masing-masing standar internasional agar rujukan kontrak rekayasa tepat sasaran.</p>
  <h4>Poin bahasan</h4><p>NACE SP0169-2024 (pipa bawah tanah dan terendam), ISO 15589-1:2026 (pipa darat), ISO 15589-2:2024 (pipa lepas pantai), serta kaitan inspeksi API 570 dan API 653 (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Edisi aktif standar, ruang lingkup yurisdiksi, perbedaan istilah teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan jenis aset (pipa darat, pipa laut, tangki, atau beton); (2) pilih standar primer yang disyaratkan regulasi atau kontrak proyek; (3) pastikan selalu menggunakan edisi terbaru yang berlaku (mis. ISO 15589-1:2026 menggantikan 2015; NACE SP0169-2024 menggantikan 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Dokumen spesifikasi pengadaan proyek pipa gas darat baru di Indonesia umumnya merujuk pada ISO 15589-1 atau NACE SP0169. Menggunakan edisi lama dapat melewatkan pembaruan penting terkait pemantauan kupon dan mitigasi interferensi AC. Latihan: cocokkan empat aset industri dengan standar CP utamanya masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum nasional spesifik tiap negara harus diperiksa tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung regulasi bagi seluruh kriteria Bab 5 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan kriteria pipa beton (ISO 12696) ke dalam spesifikasi pipa baja karbon darat.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Biaya Siklus Hidup (LCC): SACP vs ICCP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada analisis biaya siklus hidup (lcc): sacp vs iccp dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan belanja modal awal (CAPEX) dan belanja operasional (OPEX) selama 20–30 tahun.</p>
  <h4>Poin bahasan</h4><p>SACP ber-CAPEX rendah untuk arus kecil tanpa biaya listrik bulanan; ICCP lebih ekonomis untuk kebutuhan arus besar (&gt;5–10 A) atau resistivitas tanah tinggi meskipun membutuhkan biaya listrik dan inspeksi dua bulanan (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>NPV (Net Present Value biaya siklus hidup), biaya energi listrik kWh/tahun, biaya penggantian anoda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung kebutuhan arus total I_req dan umur desain T; (2) estimasi CAPEX instalasi + OPEX energi &amp; inspeksi kedua opsi selama umur T; (3) pilih opsi ber-NPV terendah yang tetap memenuhi keandalan dan akses lahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melindungi pipa kecil berarus 0,5 A di tanah konduktif, SACP umumnya jauh lebih murah sepanjang 20 tahun karena bebas biaya pemasangan trafo listrik PLN dan biaya perawatan rectifier. Sebaliknya, untuk pipa transmisi besar berarus 25 A, jumlah anoda korban yang dibutuhkan menjadi terlalu masif sehingga ICCP menang telak secara ekonomi. Latihan: hitung biaya listrik tahunan rectifier 30 V / 15 A (efisiensi 75%) jika tarif Rp1.500/kWh.</p>
  <h4>Batas Cakupan</h4><p>Fluktuasi harga logam dunia (Al, Zn, Mg) dan tarif listrik dapat menggeser titik impas.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan keputusan pemilihan awal dari Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Memilih sistem hanya berdasarkan harga beli peralatan awal terendah tanpa menghitung biaya inspeksi dan energi 20 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Kualifikasi Personel dan Kompetensi Pelaksana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kualifikasi personel dan kompetensi pelaksana dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan desain, instalasi, dan inspeksi dijalankan oleh tenaga teknis dengan tingkat kompetensi yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Kerangka sertifikasi profesi internasional seperti AMPP CP1–CP4 (Tester, Technician, Technologist, Specialist) dan ISO 15257 (Level 1–4) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kewenangan: pengukuran lapangan rutin vs perancangan sistem kompleks vs audit korosi AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tugaskan personel bersertifikasi setara CP1/Level 1 untuk pengambilan data kotak uji rutin; (2) libatkan spesialis CP3–CP4/Level 3–4 untuk persetujuan desain baru, investigasi interferensi AC/DC, dan kegagalan sistem kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek pipa yang melibatkan paralelisme dengan jalur SUTET 500 kV wajib ditinjau oleh spesialis tersertifikasi agar perhitungan induksi AC dan mitigasi SSD tidak mengandung kesalahan fatal. Latihan: pasangkan empat tugas teknis lapangan dengan level kompetensi idealnya.</p>
  <h4>Batas Cakupan</h4><p>Skema dan biaya ujian sertifikasi dikelola oleh lembaga penerbit masing-masing.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan data dokumentasi Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menugaskan teknisi umum tanpa pelatihan CP untuk menafsirkan survei CIPS atau menyetel mitigation bond.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Manajemen Integritas Aset (RBI)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada integrasi manajemen integritas aset (rbi) dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kinerja sistem proteksi katodik dengan penilaian risiko korosi eksternal pada fasilitas industri.</p>
  <h4>Poin bahasan</h4><p>Penggunaan data kepatuhan CP dan kondisi pelapis dalam perhitungan Probabilitas Kegagalan (PoF) pada kerangka Risk-Based Inspection (RBI) (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>PoF (Probability of Failure), CoF (Consequence of Failure).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) masukkan persentase kepatuhan E_off dan jumlah anomali DCVG ke dalam matriks PoF; (2) segmen dengan proteksi gagal dan dekat pemukiman otomatis masuk prioritas tertinggi untuk penggalian dan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Segmen pipa tua dengan kepatuhan CP di bawah 70% dan terletak di dekat sungai sumber air minum mendapat skor risiko tinggi sehingga jadwal inspeksi ultrasoniknya dipercepat dari 5 tahun menjadi tahunan hingga masalah CP tuntas. Latihan: jelaskan bagaimana perbaikan pelapis dan CP menurunkan skor risiko tanpa mengganti baja pipa.</p>
  <h4>Batas Cakupan</h4><p>Metodologi lengkap perhitungan RBI diatur oleh API RP 580/581 di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan buku proteksi elektrokimia dengan manajemen aset pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengelola program CP sebagai silo terpisah tanpa berkomunikasi dengan tim inspeksi mekanis pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Keberlanjutan dan Dampak Lingkungan Sistem CP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi keberlanjutan dan dampak lingkungan sistem cp dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan dampak lingkungan dari pelepasan logam anoda korban dan efisiensi energi rectifier.</p>
  <h4>Poin bahasan</h4><p>Konsumsi listrik hijau (panel surya) untuk rectifier terpencil; pencegahan kontaminasi tanah dari senyawa logam berat tidak perlu (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Emisi karbon ekuivalen daya DC tahunan, jejak lingkungan material anoda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pertimbangkan rectifier bertenaga surya (solar CP) untuk lokasi terpencil tanpa jaringan listrik; (2) pastikan spesifikasi anoda aluminium/seng bebas kandungan kadmium/merkuri berbahaya yang tidak perlu; (3) optimalkan kualitas pelapis awal agar kebutuhan arus CP tetap minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun ICCP di jalur pipa pegunungan terpencil tanpa akses jaringan PLN menggunakan kombinasi panel surya dan bank baterai berkapasitas 5 hari otonomi untuk menyalakan arus proteksi 3 A secara bersih dan kontinu. Latihan: sebutkan dua keuntungan teknis penggunaan solar CP dibandingkan generator diesel.</p>
  <h4>Batas Cakupan</h4><p>Analisis siklus hidup karbon lengkap tidak dirinci dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pilihan energi terbarukan sistem CP dengan matriks seleksi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Merancang solar CP tanpa menghitung faktor hari berawan berturut-turut sehingga sistem mati berulang kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Matriks Keputusan Akhir dan Studi Kasus Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep buku ke dalam kerangka seleksi akhir antara proteksi katodik dan anodik serta menuntaskan tiga studi kasus kuantitatif penuh.</p>
  <details>
  <summary><h3>A. Matriks Keputusan: Kapan Memilih SACP, ICCP, atau Proteksi Anodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks keputusan: kapan memilih sacp, iccp, atau proteksi anodik dalam cakupan Bab 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan kriteria jenis logam, elektrolit, resistivitas, arus, dan ketersediaan daya menjadi satu alur keputusan.</p>
  <h4>Poin bahasan</h4><p>Ringkasan batas teknis: logam aktif (baja karbon di tanah/air laut) -&gt; CP; logam pasif di asam oksidatif pekat (baja tahan karat di H2SO4) -&gt; Proteksi Anodik; arus &lt;2–5 A dan tanah rendah resistivitas -&gt; SACP; arus besar atau tanah resistif -&gt; ICCP (Revie &amp; Uhlig, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel matriks 5 kriteria kunci: jenis logam, sifat elektrolit, rentang arus, kebutuhan daya luar, dan risiko kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi kombinasi logam–lingkungan; (2) periksa kurva polarisasi apakah pasif stabil tanpa klorida; (3) bila memilih CP, tentukan apakah kebutuhan arus dan resistivitas lebih ekonomis ditangani SACP atau ICCP; (4) validasi ketersediaan ruang groundbed dan potensi interferensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks keputusan cepat membantu insinyur muda menghindari kesalahan fatal seperti memasang anoda aluminium di tanah kering, memakai SACP untuk arus 30 A di tanah berbatu, atau menerapkan proteksi anodik pada air laut. Latihan: gunakan matriks untuk memilih sistem proteksi pada 3 aset berbeda (pipa gas pesisir, tangki H2SO4 98%, pipa perumahan pendek).</p>
  <h4>Batas Cakupan</h4><p>Seluruh desain akhir tetap wajib diverifikasi melalui perhitungan rinci bab terkait.</p>
  <h4>Keterkaitan</h4><p>Merangkum keterkaitan dari Bab 1D hingga Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Memilih teknologi proteksi hanya karena kebiasaan proyek sebelumnya tanpa mengevaluasi ulang sifat elektrolit.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 1: Desain SACP Pipa Transmisi Darat 1 km</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 1: desain sacp pipa transmisi darat 1 km dalam cakupan Bab 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan perhitungan menyeluruh dari luas pipa, arus desain, massa anoda, hingga resistansi Dwight.</p>
  <h4>Poin bahasan</h4><p>Integrasi parameter nyata: pipa baja d = 0,30 m, L = 1.000 m, pelapis 3LPE f_cb = 0,05, i_d = 20 mA/m², tanah ρ = 1.500 Ω·cm, umur desain 15 tahun (ISO 15589-1:2026).</p>
  <h4>Definisi &amp; notasi</h4><p>A, I_req, M_tot, R_v, I_a, N_m, N_i, N_final.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung A = π × 0,30 × 1.000 = 942,5 m²; (2) hitung I_req = 942,5 × 0,020 × 0,05 = 0,942 A; (3) hitung kebutuhan massa anoda Mg (C = 1.100, u = 0,50) untuk 15 tahun: M_tot = (0,9425 × 15 × 8.760) / 550 = 225,2 kg (sekitar 16 unit anoda Mg 14,5 kg); (4) verifikasi resistansi Dwight dan keluaran arus per anoda.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila 16 unit anoda Mg 14,5 kg didistribusikan merata sepanjang jalur 1 km (spasi ~62 m, bebas interferensi antar-anoda), keluaran totalnya mencukupi 0,942 A dengan proyeksi umur di atas 15 tahun dan bebas biaya listrik. Latihan: ulangi perhitungan kasus ini bila f_cb naik menjadi 0,10 pada akhir umur pakai.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tidak ada arus sesat DC atau induksi AC di sepanjang koridor 1 km.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perhitungan Bab 1E, Bab 2C, Bab 4A, dan Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai arus I_req awal tanpa mengecek kapasitas arus tunggal anoda di tanah beresistivitas tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 2: Desain ICCP dan Rectifier untuk Arus 12 A</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 2: desain iccp dan rectifier untuk arus 12 a dalam cakupan Bab 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kapasitas penuh sistem arus dipaksa dari kebutuhan daya hingga verifikasi proteksi kabel.</p>
  <h4>Poin bahasan</h4><p>Integrasi parameter nyata: I_req = 12 A, R_gb = 1,8 Ω, R_kabel = 0,5 Ω, R_struktur/lainnya = 0,2 Ω (R_tot = 2,5 Ω) (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>V_min, P_dc, I_rated, V_rated.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan resistansi R_tot = 1,8 + 0,5 + 0,2 = 2,5 Ω; (2) hitung V_min = 12 × 2,5 = 30,0 V dan P_dc = 360 W; (3) terapkan margin desain 1,25×: I_rated = 15,0 A dan V_rated = 37,5 V; (4) pilih unit standar 40 V / 15 A atau 50 V / 20 A lengkap dengan surge arrestor dan shunt.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan rectifier standar 50 V / 20 A memberikan ruang penyesuaian tap bila tanah mengering di musim kemarau atau faktor kerusakan pelapis meningkat di tahun ke-15. Biaya daya AC tahunan (pada 30 V / 12 A, efisiensi 75%) adalah 0,48 kW × 8.760 jam = 4.205 kWh/tahun. Latihan: hitung ulang V_min bila kabel anoda diperpanjang sehingga R_kabel naik menjadi 1,2 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tata letak fisik groundbed wajib tetap mematuhi jarak aman dari utilitas pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perhitungan Bab 6C, Bab 6E, dan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan margin 1,25× sehingga unit bekerja terus-menerus pada beban panas maksimum 100%.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 3: Anoda Korban Al-Zn-In vs Zn untuk Struktur Laut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 3: anoda korban al-zn-in vs zn untuk struktur laut dalam cakupan Bab 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan massa dan implikasi beban struktur pada lingkungan air laut.</p>
  <h4>Poin bahasan</h4><p>Struktur lepas pantai membutuhkan arus 5,0 A selama 20 tahun (876.000 A·h); perbandingan Al-Zn-In (C = 2.000 A·h/kg, u = 0,85) versus Zn (C = 780 A·h/kg, u = 0,90) (ISO 15589-2:2024).</p>
  <h4>Definisi &amp; notasi</h4><p>M_Al, M_Zn, rasio penghematan berat struktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung total muatan Q = 5 × 20 × 8.760 = 876.000 A·h; (2) hitung massa Al-Zn-In: 876.000 / (2.000 × 0,85) = 515,3 kg; (3) hitung massa Zn: 876.000 / (780 × 0,90) = 1.247,9 kg; (4) bandingkan selisih massa = 732,6 kg.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan paduan Al-Zn-In memangkas beban mati anoda lebih dari 58% dibandingkan seng (515,3 kg vs 1.247,9 kg), mengurangi beban struktural dan biaya pemasangan kapal crane di lepas pantai. Latihan: hitung berapa unit anoda Al-Zn-In seberat 25 kg per batang yang dibutuhkan (dibulatkan ke atas).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan tambahan anoda bila ada arus awal polarisasi khusus yang menuntut keluaran arus awal jauh lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 3B, Bab 3C, Bab 4A, dan Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Memilih anoda berdasarkan harga per kilogram semata tanpa menghitung harga per ampere-jam praktis.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Desain Sebelum Konstruksi (IFC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa audit desain sebelum konstruksi (ifc) dalam cakupan Bab 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan alat verifikasi akhir bagi insinyur peninjau sebelum gambar desain diserahkan ke tim konstruksi.</p>
  <h4>Poin bahasan</h4><p>Validasi kelengkapan data tanah/laut, keabsahan standar terbaru, kebenaran satuan rumus, koordinasi isolasi/interferensi, dan akses pemeliharaan jangka panjang (NACE SP0169-2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kelengkapan 10 poin audit desain IFC (Issued For Construction).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa konsistensi satuan pada setiap perhitungan Dwight, massa, dan rating rectifier; (2) pastikan semua flensa isolasi dan kotak uji tercantum pada gambar P&amp;ID dan tata letak; (3) verifikasi surat koordinasi utilitas tetangga untuk pencegahan interferensi DC/AC; (4) pastikan ada prosedur komisioning dan LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu daftar periksa sebelum konstruksi sering menyelamatkan proyek dari pembongkaran ulang akibat kelalaian kecil seperti lupa menggambar kabel bonding melintasi flensa ber-gasket atau lupa memasukkan pipa ventilasi gas pada deep anode bed. Latihan: gunakan daftar periksa ini untuk mengevaluasi desain pipa pada Studi Kasus 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian keselamatan proses formal (HAZOP).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional praktis bagi keseluruhan buku.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui dokumen konstruksi tanpa memeriksa kembali apakah standar acuan yang tertulis adalah edisi yang masih berlaku.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Alur Kerja dan Transisi ke Inspeksi Korosi Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan alur kerja dan transisi ke inspeksi korosi pabrik dalam cakupan Bab 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum peta utuh proteksi katodik–anodik sekaligus mengarahkan pembaca ke buku manajemen inspeksi korosi lanjutan.</p>
  <h4>Poin bahasan</h4><p>Integrasi sinergis antara desain pelapis (Buku 21), proteksi katodik/anodik (Buku 22), dan inspeksi korosi serta pengendalian integritas pabrik menyeluruh (Buku 23) (Jones, 1996).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga lapis pertahanan korosi eksternal: pelapis penghalang, proteksi elektrokimia, dan inspeksi berbasis risiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) dokumentasikan seluruh hasil komisioning dan garis dasar potensial sebagai bagian dari berkas induk aset; (2) jadwalkan survei berkala dan analisis tren; (3) bila ditemukan degradasi mekanis dinding pipa atau tangki di luar jangkauan CP, eskalasikan ke program inspeksi NDE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja berumur 30 tahun tetap beroperasi aman ketika ketiga lapis berjalan selaras: cat menahan 95% paparan awal, proteksi katodik mengunci sisa 5% area cacat di zona imun, dan inspeksi rutin memverifikasi keutuhan keduanya sepanjang waktu. Latihan: petakan tiga tanggung jawab berbeda antara tim pengecatan, tim CP, dan tim inspeksi mekanis pabrik.</p>
  <h4>Batas Cakupan</h4><p>Buku ini berakhir pada manajemen kinerja elektrokimia; inspeksi ultrasonik, radiografi, dan penilaian sisa umur pabrik merupakan ranah Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup estafet Buku 22 dengan batas cakupan jernih menuju Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemasangan sistem proteksi katodik membebaskan pemilik aset dari kewajiban inspeksi berkala seumur hidup.</p>
  </details>
</details>
