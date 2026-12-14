<h1>Energi Surya: Sel Surya dan PLTS</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip fisika, rekayasa teknik, simulasi produksi energi, evaluasi kinerja, konstruksi, operasi dan pemeliharaan, keekonomian, serta daur ulang siklus hidup Pembangkit Listrik Tenaga Surya (PLTS) dari tingkat sel fotovoltaik hingga skala utilitas darat dan terapung di Indonesia dalam 19 bab. Topik spesifik rumpun yang sama pada berkas lain—yaitu Energi Angin (Buku 02), Bioenergi (Buku 03), Energi Hidro dan Mikrohidro (Buku 04), PLTS Atap dan skema Net Metering pelanggan PLN (Buku 05), serta Hidrogen Hijau dan Penyimpanan Energi BESS skala besar (Buku 06)—dibahas pada berkasnya masing-masing dan hanya disinggung sebatas antarmuka sistem.</p>

<details>
<summary><h2>Bab 1: Peta Sumber Daya Surya Global dan Potensi Fotovoltaik Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan geometri radiasi matahari, perbedaan komponen GHI/DNI/DHI, variasi iklim monsun Indonesia, serta posisi potensi energi surya 3.294 GW dalam RUPTL 2025–2034 sebagai landasan rekayasa PLTS.</p>
  <details>
  <summary><h3>A. Konstanta Surya, Geometri Matahari-Bumi, dan Sudut Datang Radiasi</h3></summary>
  <p><strong>Brief:</strong> Memetakan posisi matahari terhadap bidang miring panel surya untuk memaksimalkan tangkapan energi tahunan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut ketinggian matahari, sudut azimut, dan sudut datang radiasi pada permukaan panel miring di wilayah ekuator Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta surya di luar atmosfer (1.361 W/m²), variasi jarak bumi-matahari (±3,3%), deklinasi matahari (−23,45° hingga +23,45°), sudut jam, serta sudut kemiringan optimum (tilt) di lintang rendah Indonesia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_sc = 1.361 W/m² (konstanta surya); δ = deklinasi matahari (°); φ = lintang lokasi (°); β = sudut kemiringan panel (°); θ = sudut datang radiasi terhadap normal bidang panel (°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deklinasi δ = 23,45° × sin[360/365 × (284 + n)], dengan n = hari ke-1 sampai 365; sudut ketinggian matahari siang hari α_s = 90° − |φ − δ|. Prosedur optimasi tilt: (1) tetapkan lintang lokasi; (2) evaluasi sudut datang pada ekuinoks dan solstis; (3) pilih β minimum 10°–15° di ekuator agar air hujan membersihkan debu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kota Surabaya (φ = −7,25° LS) pada solstis Desember (n = 355, δ = −23,45°) memiliki ketinggian matahari siang α_s = 90° − |−7,25° − (−23,45°)| = 73,80° dari arah selatan. Jika panel dipasang miring β = 10° menghadap utara, sudut datangnya adalah 26,20°. Latihan: Hitung α_s di Pontianak (φ = 0°) saat solstis Juni (δ = +23,45°). Kunci: 66,55°.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas geometri dasar radiasi surya untuk desain PLTS tetap; mekanisme pergerakan pelacak surya sumbu tunggal dibahas pada Bab 14B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Duffie &amp; Beckman, 2020) Bab 1; menjadi prasyarat penentuan jarak antar-baris pada Bab 9D dan pemodelan iradiasi Bab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang panel benar-benar datar (β = 0°) di Indonesia hanya karena berada di ekuator, padahal kemiringan &lt;10° memicu genangan air hujan dan penumpukan debu.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Radiasi Surya: GHI, DNI, DHI, dan Air Mass (AM)</h3></summary>
  <p><strong>Brief:</strong> Menguraikan pembagian radiasi matahari saat menembus atmosfer hingga mencapai permukaan modul fotovoltaik.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan hubungan matematis antara GHI, DNI, DHI, serta menghitung nilai Air Mass (AM) pada berbagai sudut zenit.</p>
  <h4>Poin bahasan</h4>
  <p>Hamburan Rayleigh dan serapan uap air/aerosol di atmosfer tropis; definisi Global Horizontal Irradiance (GHI), Direct Normal Irradiance (DNI), dan Diffuse Horizontal Irradiance (DHI); fraksi baur tinggi (~40–55%) di Indonesia akibat tutupan awan konvektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GHI = DNI × cos(θ_z) + DHI (W/m²); θ_z = sudut zenit matahari (°); AM = massa udara optis (tanpa satuan) dengan AM1.5G sebagai standar uji modul; G_0 = iradiasi surya ekstraterestrial pada bidang horizontal (W/m²); K_t = indeks kejernihan (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung massa udara dengan pendekatan Kasten-Young: AM = 1 / [cos(θ_z) + 0,50572 × (96,07995° − θ_z)^−1,6364]. Prosedur verifikasi data stasiun meteorologi: (1) cek konsistensi GHI terukur terhadap DNI×cos(θ_z)+DHI; (2) identifikasi hari berawan dengan indeks kejernihan K_t = GHI / G_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu siang di Kupang (θ_z = 20°), terukur DNI = 780 W/m² dan DHI = 180 W/m². Maka GHI = 780 × cos(20°) + 180 = 732,96 + 180 = 912,96 W/m², dengan AM ≈ 1 / cos(20°) = 1,064. Latihan: Jika GHI = 650 W/m² dan DHI = 320 W/m² pada θ_z = 35°, hitung DNI lokasi tersebut. Kunci: 402,9 W/m².</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada radiasi di bidang horizontal dan atmosfer; konversi ke bidang miring (POA) dibahas di Bab 11B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Duffie &amp; Beckman, 2020) Bab 2 &amp; (Solargis, 2023); terhubung ke spektrum AM1.5G pada Bab 2A dan model transposisi Bab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh GHI dapat dimanfaatkan oleh sistem pemusat optik, padahal sel pemusat hanya menangkap DNI dan kehilangan komponen baur DHI.</p>
  </details>
  <details>
  <summary><h3>C. Peta Potensi Energi Surya Indonesia dan Variasi Musiman Monsun</h3></summary>
  <p><strong>Brief:</strong> Menganalisis sebaran iradiasi surya di Nusantara dan dampak pola monsun barat-timur terhadap produksi energi.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan potensi iradiasi kawasan Indonesia bagian barat dan timur serta menghitung perkiraan energi surya tahunan.</p>
  <h4>Poin bahasan</h4>
  <p>Potensi teknis energi surya nasional sebesar 3.294 GW menurut Kementerian ESDM; rentang GHI Indonesia 4,5–5,8 kWh/m²/hari (Nusa Tenggara Timur dan sebagian Papua tertinggi); pengaruh musim hujan (DJF) versus musim kemarau (JJA) terhadap variabilitas bulanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H_hari = iradiasi harian rata-rata (kWh/m²/hari); PSH = Peak Sun Hours (jam ekuivalen 1.000 W/m²); E_spesifik = PSH_tahunan × PR (kWh/kWp/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi potensi tapak awal: (1) ambil data GHI bulanan dari atlas surya nasional/ESDM; (2) konversi GHI harian menjadi PSH (numerik sama dalam satuan kWh/m²/hari dibagi 1 kW/m²); (3) kalikan dengan hari operasi dan asumsi Performance Ratio awal (0,78–0,82) untuk keluaran tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Wilayah Kupang memiliki GHI rata-rata 5,6 kWh/m²/hari (2.044 kWh/m²/tahun), sedangkan Padang sekitar 4,5 kWh/m²/hari (1.642,5 kWh/m²/tahun). Dengan PR = 0,80, PLTS 1.000 kWp di Kupang menghasilkan ≈ 1.635.200 kWh/tahun, unggul 24,4% dibanding Padang (1.314.000 kWh/tahun). Latihan: Hitung selisih produksi tahunan PLTS 500 kWp antara Bali (GHI 5,2) dan Pontianak (GHI 4,6) pada PR = 0,80. Kunci: 87.600 kWh/tahun (Bali 759.200 vs Pontianak 671.600 kWh/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas karakteristik sumber daya surya makro di Indonesia; analisis keekonomian tarif per wilayah dibahas pada Bab 18B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Kementerian ESDM, 2025) &amp; (RUPTL PLN 2025–2034, 2025); menjadi dasar input simulasi PVsyst pada Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka rata-rata nasional 4,8 kWh/m²/hari untuk studi kelayakan proyek komersial tanpa memeriksa pola tutupan awan lokal saat musim hujan.</p>
  </details>
  <details>
  <summary><h3>D. Kedudukan PLTS dalam Transisi Energi Nasional dan RUPTL 2025–2034</h3></summary>
  <p><strong>Brief:</strong> Menempatkan pembangkit listrik tenaga surya dalam kebijakan dekarbonisasi, RUKN, dan rencana ketenagalistrikan nasional.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi peran strategis PLTS dalam target bauran EBT Indonesia dan membedakan segmen utilitas, terapung, dan off-grid.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas terpasang PLTS Indonesia mencapai 1.494 MW pada akhir 2025 (tambahan 584,7 MW sepanjang 2025); target RUPTL 2025–2034 (±69,5 GW total dengan 76% atau ±52,9 GW EBT); program akselerasi PLTS 100 GWp; peran PLTS terapung dan hibridisasi desa 3T.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_terpasang = kapasitas terpasang kumulatif (MWp/MWac); CF = faktor kapasitas (%); E_EBT = kontribusi energi tahunan (GWh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan proyek terhadap kebijakan: (1) identifikasi kuota kapasitas wilayah dalam RUPTL; (2) tentukan skema pembangkitan (IPB/PPA utilitas, sewa guna, atau swakelola desa); (3) verifikasi kesesuaian lokasi terhadap rencana tata ruang wilayah (RTRW) dan titik sambung gardu induk PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika target tambahan EBT RUPTL 2025–2034 adalah 52,9 GW dan 30% di antaranya dialokasikan untuk PLTS (~15,87 GW), maka rata-rata laju penambahan tahunan mencapai 1,587 GW/tahun—hampir 2,7 kali lipat capaian penambahan tahun 2025 (584,7 MW). Latihan: Hitung persentase capaian kapasitas akhir 2025 (1,494 GW) terhadap potensi surya nasional 3.294 GW. Kunci: 0,045%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kebijakan PLTS utilitas dan program elektrifikasi umum; regulasi khusus PLTS Atap pelanggan dan kuota ekspor-impor dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Kementerian ESDM, 2025) &amp; (RUPTL PLN 2025–2034, 2025); terhubung ke keekonomian proyek Bab 18A dan 18C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan satuan MWp (daya puncak modul DC) dengan MWac (daya keluaran inverter ke jaringan) saat melaporkan kapasitas pembangkit ke regulator.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Rekayasa Sel Surya, PLTS Terpusat, dan Pemisahan Seri Buku</h3></summary>
  <p><strong>Brief:</strong> Menetapkan ruang lingkup teknis Buku 01 agar tidak tumpang tindih dengan buku lain dalam rumpun Energi Terbarukan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan fisika sel surya dan rekayasa PLTS pada Buku 01 dari topik PLTS Atap (Buku 05) serta penyimpanan energi (Buku 06).</p>
  <h4>Poin bahasan</h4>
  <p>Peta struktur Buku 01: fisika semikonduktor dan teknologi sel (Bab 2–7), elektronika daya dan perancangan string-proteksi (Bab 8–10), pemodelan kinerja dan tipe PLTS utilitas/terapung/3T (Bab 11–15), komisioning/O&amp;M/ekonomi/LCA (Bab 16–19); pemisahan topik angin (Buku 02), bioenergi (Buku 03), hidro (Buku 04), atap (Buku 05), dan BESS/hidrogen (Buku 06).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DC = arus searah (sisi array FV); AC = arus bolak-balik (sisi jaringan); BoS = Balance of System (komponen selain modul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan rujukan buku: (1) gunakan Buku 01 untuk desain sel, modul, string, inverter, proteksi, PLTS darat/terapung/3T; (2) rujuk Buku 05 untuk izin/kuota PLTS Atap bangunan pelanggan; (3) rujuk Buku 06 untuk desain baterai skala utilitas (BESS) dan elektrolisis hidrogen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah proyek PLTS Terapung 100 MWac yang dipasangkan dengan BESS 40 MWh akan merancang tata letak pelampung, string 1.500 Vdc, dan inverter sentral menggunakan Buku 01, sedangkan desain manajemen termal sel LFP dan strategi arbitrase BESS merujuk Buku 06. Latihan: Klasifikasikan 4 komponen proyek PLTS desa 3T ke cakupan Buku 01 atau Buku 06. Kunci: Modul PV &amp; inverter (Buku 01); sel baterai LFP &amp; BMS/EMS BESS (Buku 06).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi batas kendali cakupan seluruh 19 bab Buku 01; tidak mengulang detail regulasi net-metering atau elektrokimia baterai.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; peta seri rumpun Energi Terbarukan; mengarahkan alur belajar ke Bab 2A (fisika sel surya).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan persyaratan interkoneksi tegangan menengah PLTS skala utilitas dengan ketentuan administrasi PLTS Atap rumah tangga.</p>
  </details>
  <details>
  <summary><h3>F. Kendala Integrasi Jaringan Regional: Ketimpangan Beban dan Risiko Curtailment</h3></summary>
  <p><strong>Brief:</strong> Menganalisis kesesuaian antara zona iradiasi tinggi dengan kesiapan gardu induk serta kapasitas serap sistem PLN.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi hambatan transmisi regional akibat jarak antara sumber surya tertinggi dan pusat beban utama di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Ketimpangan geografis antara koridor iradiasi tertinggi di kawasan timur (Nusa Tenggara) dan pusat beban listrik dominan di sistem Jawa-Bali, keterbatasan kapasitas hantar gardu induk 70/150 kV di sistem terisolasi (isolated grid), fenomena duck curve lokal pada jam puncak matahari, serta risiko pembatasan keluaran (curtailment) akibat inersia sistem yang rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_grid,max = batas serap daya intermiten gardu induk (MW); SCR = Short Circuit Ratio titik sambung; L_curt = persentase energi terbuang akibat curtailment (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio kekuatan hubung singkat SCR = S_sc,grid / P_PLTS di calon titik sambung 150 kV (usahakan SCR ≥ 3,0 untuk kestabilan inverter grid-following); pilih lokasi dengan rasio kelayakan transmisi yang meminimalkan jarak saluran ke gardu induk eksisting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gardu induk 150 kV di sistem pulau kecil memiliki kapasitas hubung singkat S_sc,grid = 180 MVA; batas kapasitas PLTS stabil pada SCR ≥ 3,0 adalah P_PLTS,max = 180 / 3,0 = 60 MWac, sehingga rencana pembangunan 90 MWac di lokasi tersebut berisiko mengalami curtailment atau membutuhkan kompensator sinkron. Latihan: Hitung kapasitas PLTS maksimum jika S_sc,grid = 135 MVA dan syarat SCR ≥ 3,0. Kunci: 45 MWac.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kesenjangan spasial jaringan transmisi dan kesiapan titik sambung regional; target bauran kebijakan dibahas pada Bab 1D sedangkan rincian kode jaringan PLN dibahas pada Bab 14D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (RUPTL PLN, 2025) dan (Permen ESDM No. 20/2020); menjadi jembatan konteks infrastruktur menuju fisika semikonduktor Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tapak proyek PLTS utilitas hanya berdasarkan peta GHI tertinggi tanpa memeriksa kapasitas daya hantar gardu induk PLN terdekat atau nilai SCR sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Semikonduktor dan Prinsip Konversi Fotovoltaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme kuantum penyerapan foton, celah pita energi, sambungan p-n silikon, serta batas efisiensi teoretis Shockley-Queisser pada spektrum AM1.5G.</p>
  <details>
  <summary><h3>A. Spektrum Radiasi AM1.5G dan Energi Foton</h3></summary>
  <p><strong>Brief:</strong> Menghubungkan panjang gelombang cahaya matahari dengan energi kuantum foton yang tersedia untuk eksitasi elektron.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi foton pada panjang gelombang tertentu dan memaknai standar spektrum referensi AM1.5G (1.000 W/m²).</p>
  <h4>Poin bahasan</h4>
  <p>Spektrum radiasi benda hitam 5.778 K di luar atmosfer (AM0) versus spektrum permukaan bumi AM1.5G (IEC 60904-3) berdaya total 1.000 W/m²; pita serapan atmosfer oleh O₂, O₃, H₂O, dan CO₂; fluks foton per rentang panjang gelombang UV, tampak, dan inframerah dekat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_foton = h × c / λ (J atau eV); h = 6,626 × 10⁻³⁴ J·s; c = 2,998 × 10⁸ m/s; 1 eV = 1,602 × 10⁻¹⁹ J; rumus praktis E(eV) = 1,240 / λ(µm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi kecocokan spektrum: (1) ubah panjang gelombang λ ke mikrometer; (2) hitung E(eV) = 1,240 / λ(µm); (3) bandingkan dengan energi celah pita E_g bahan semikonduktor untuk menentukan panjang gelombang batas serapan λ_maks = 1,240 / E_g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sel silikon kristalin dengan E_g = 1,12 eV, panjang gelombang terpanjang yang masih dapat diserap adalah λ_maks = 1,240 / 1,12 = 1,107 µm (1.107 nm, inframerah dekat). Foton biru λ = 0,45 µm memiliki energi E = 1,240 / 0,45 = 2,756 eV; kelebihan 2,756 − 1,12 = 1,636 eV terbuang sebagai panas. Latihan: Hitung λ_maks untuk CdTe (E_g = 1,45 eV). Kunci: 0,855 µm (855 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sifat optik-kuantum spektrum standar AM1.5G; efek sudut datang pantulan kaca dibahas di Bab 11B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Nelson, 2003) Bab 2 &amp; (IEC 60904-3, 2019); mendasari analisis celah pita pada Bab 2B dan batas efisiensi Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar energi foton (misalnya sinar UV) selalu menghasilkan arus listrik lebih besar, padahal satu foton di atas E_g hanya membangkitkan satu pasangan elektron-lubang.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Pita Energi Semikonduktor dan Celah Pita Langsung vs. Tak Langsung</h3></summary>
  <p><strong>Brief:</strong> Menjelaskan perbedaan fisika penyerapan cahaya pada silikon (tak langsung) versus GaAs/CdTe/perovskit (langsung).</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan koefisien serapan dan kebutuhan ketebalan wafer antara semikonduktor celah pita langsung dan tak langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Pita valensi, pita konduksi, dan celah pita terlarang E_g; transisi langsung (konservasi momentum langsung, koefisien serapan α &gt; 10⁴ cm⁻¹) vs transisi tak langsung pada silikon (memerlukan fonon kisi kristal); implikasi ketebalan penyerap (~140 µm untuk wafer Si vs ~1–3 µm untuk CdTe/perovskit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I(x) = I_0 × exp(−α(λ) × x); α = koefisien serapan optik (cm⁻¹); x = kedalaman penetrasi material (cm); L_serap = 1 / α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan ketebalan minimum penyerap: (1) cari nilai α(λ) pada panjang gelombang dekat tepi serapan; (2) hitung ketebalan untuk menyerap 95% cahaya: x_95 = −ln(0,05) / α ≈ 3 / α; (3) terapkan teknik pemerangkapan cahaya (texturing &amp; back reflector) bila x_95 melebihi ketebalan ekonomis wafer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada λ = 900 nm, silikon memiliki α ≈ 300 cm⁻¹, sehingga x_95 = 3 / 300 = 0,01 cm = 100 µm; inilah alasan wafer silikon komersial dibuat sekitar 130–150 µm. Sebaliknya, CdTe pada λ = 700 nm memiliki α ≈ 3 × 10⁴ cm⁻¹, sehingga x_95 hanya 1 µm. Latihan: Hitung fraksi cahaya yang terserap pada film tipis ketebalan 2 µm jika α = 1,5 × 10⁴ cm⁻¹. Kunci: 95,0% (1 − e^−3 = 0,9502).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika serapan bahan semikonduktor; proses pemotongan wafer berlian dan pengurangan massa silikon dibahas di Bab 4A dan 6A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Green, 1982) Bab 3 &amp; (Fraunhofer ISE, 2025); terhubung ke teknologi film tipis pada Bab 5A–5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sel surya film tipis 2 µm berbahan silikon kristalin mampu menyerap spektrum penuh seperti CdTe tanpa struktur pemerangkap cahaya ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Doping Tipe-n, Tipe-p, dan Medan Listrik Internal Sambungan p-n</h3></summary>
  <p><strong>Brief:</strong> Menguraikan bagaimana penyisipan atom pengotor menciptakan medan listrik pemisah muatan di dalam sel surya.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembentukan daerah deplesi dan arah gerak elektron-lubang akibat medan listrik built-in pada sambungan p-n.</p>
  <h4>Poin bahasan</h4>
  <p>Doping donor fosfor (golongan V, menghasilkan silikon tipe-n) dan akseptor boron/galium (golongan III, menghasilkan silikon tipe-p); difusi pembawa mayoritas melintasi batas sambungan; terbentuknya daerah deplesi bermuatan ruang dan potensial penghalang V_bi (~0,65–0,75 V pada Si).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_bi = (kT / q) × ln(N_A × N_D / n_i²); kT/q ≈ 0,02585 V pada 300 K; n_i ≈ 1,0 × 10¹⁰ cm⁻³ (Si pada 300 K); N_A, N_D = konsentrasi doping (cm⁻³).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis sambungan p-n: (1) identifikasi konsentrasi doping basis N_A (atau N_D pada wafer n-type) dan emiter; (2) hitung potensial built-in V_bi; (3) tentukan arah medan listrik dari sisi-n ke sisi-p yang menyapu elektron foto-bangkit ke kontak negatif dan lubang ke kontak positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sel silikon memiliki doping basis boron N_A = 10¹⁶ cm⁻³ dan emiter fosfor N_D = 10¹⁹ cm⁻³ pada suhu 300 K. Maka V_bi = 0,02585 × ln((10¹⁶ × 10¹⁹) / (10¹⁰)²) = 0,02585 × ln(10¹⁵) = 0,02585 × 34,539 = 0,893 V. Latihan: Hitung kenaikan V_bi jika konsentrasi doping basis dinaikkan menjadi 10¹⁷ cm⁻³. Kunci: Naik +0,0595 V (dari 0,893 V menjadi 0,952 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesetimbangan elektrostatik sambungan p-n; dinamika rekayasa kontak terpasivasi TOPCon/HJT dibahas pada Bab 4C–4D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Wenham et al., 2012) Bab 3; menjadi prasyarat persamaan dioda ideal dan kurva I-V pada Bab 3A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sambungan p-n menghasilkan tegangan sebesar V_bi secara langsung sebagai V_oc, padahal V_oc selalu lebih rendah akibat rekombinasi gelap.</p>
  </details>
  <details>
  <summary><h3>D. Pembangkitan Pembawa Muatan, Difusi, dan Mekanisme Rekombinasi</h3></summary>
  <p><strong>Brief:</strong> Menganalisis persaingan antara pengumpulan muatan oleh sambungan p-n dan hilangnya muatan akibat rekombinasi.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga mekanisme rekombinasi utama dan menghitung panjang difusi pembawa minoritas L.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangkitan pasangan elektron-lubang (G); panjang difusi L = √(D × τ); rekombinasi radiatif (pita-ke-pita), rekombinasi Auger (dominan pada doping tinggi), serta rekombinasi Shockley-Read-Hall (SRH) melalui cacat kristal dan permukaan wafer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L = √(D × τ) (µm atau cm); D = koefisien difusi (cm²/s); τ = waktu hidup pembawa minoritas (s); 1/τ_eff = 1/τ_rad + 1/τ_Auger + 1/τ_SRH + 2S/W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menjaga efisiensi pengumpulan muatan: (1) pastikan panjang difusi L melebihi ketebalan wafer W (ideal L &gt; 2W–3W); (2) tekan rekombinasi permukaan S melalui pasivasi dielektrik (AlO_x/SiN_x); (3) pilih wafer tipe-n untuk meminimalkan cacat SRH akibat kompleks boron-oksigen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Wafer silikon tipe-n berkualitas tinggi memiliki waktu hidup efektif τ = 2 ms (2 × 10⁻³ s) dan koefisien difusi lubang D_p = 12 cm²/s. Panjang difusi L_p = √(12 × 0,002) = √0,024 = 0,155 cm = 1.550 µm. Karena L_p &gt; 10 × ketebalan wafer (140 µm), hampir seluruh pembawa muatan mencapai sambungan. Latihan: Hitung L jika τ turun menjadi 20 µs akibat pengotor logam. Kunci: 155 µm (0,0155 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika rekombinasi di dalam material sel; efek degradasi LID/PID tingkat modul dibahas di Bab 7C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Nelson, 2003) Bab 4 &amp; (Green, 1982) Bab 4; terhubung ke keunggulan wafer n-type pada Bab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rekombinasi permukaan depan dan belakang wafer, padahal pada wafer tipis 140 µm rekombinasi permukaan sering mendominasi kehilangan arus.</p>
  </details>
  <details>
  <summary><h3>E. Batas Efisiensi Shockley-Queisser dan Neraca Rugi Energi Sel Tunggal</h3></summary>
  <p><strong>Brief:</strong> Menetapkan batas termodinamika maksimum efisiensi konversi cahaya matahari menjadi listrik pada sel sambungan tunggal.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci penyebab utama rugi energi (~66%) pada batas Shockley-Queisser dan menjelaskan cara melampauinya dengan sel tandem.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi batas Shockley-Queisser (1961): satu pasangan e-h per foton, rekombinasi hanya radiatif, spektrum AM1.5G; puncak efisiensi teoretis ~33,7% pada E_g ≈ 1,34 eV (~32% untuk Si 1,12 eV sebelum Auger); porsi rugi: foton di bawah E_g (~19%), rugi termalisasi di atas E_g (~33%), faktor tegangan/isian (~15%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_SQ = (J_sc × V_oc × FF) / P_in; P_in = 1.000 W/m² (AM1.5G); batas praktis silikon kristalin ≈ 29,4% (Richter et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi jarak terhadap batas teoretis: (1) identifikasi celah pita bahan sel; (2) bandingkan efisiensi lab/komersial terhadap batas SQ; (3) tentukan apakah peningkatan efisiensi masih mungkin melalui pasivasi atau memerlukan arsitektur multi-sambungan (tandem).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sel silikon komersial TOPCon mencapai efisiensi sel ~25,5% (modul ~23–24,5%), yang berarti sudah mendekati 86,7% dari batas praktis silikon (29,4%). Untuk menembus batas 30%, sel tandem perovskit (E_g ≈ 1,68 eV) di atas silikon (1,12 eV) membagi spektrum sehingga rugi termalisasi berkurang drastis dan mencapai rekor lab 35,2%. Latihan: Hitung rasio efisiensi sel lab 26,8% terhadap batas 29,4%. Kunci: 91,2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas batas efisiensi termodinamika sel tunggal; detail fabrikasi sel tandem perovskit-Si dibahas pada Bab 5C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Shockley &amp; Queisser, 1961) &amp; (Fraunhofer ISE, 2025); mengarah pada perbandingan teknologi sel di Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sel silikon tunggal dapat mencapai efisiensi 40% melalui perbaikan lapisan anti-refleksi, padahal batas termodinamika tidak dapat dilampaui tanpa multi-sambungan atau konsentrasi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Karakteristik Listrik Sel Surya: Kurva I-V, P-V, dan Model Dioda</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan perilaku kelistrikan sel surya melalui model rangkaian ekuivalen satu dioda, parameter kinerja utama, pergeseran akibat iradiasi dan suhu, serta efek bayangan parsial.</p>
  <details>
  <summary><h3>A. Rangkaian Ekuivalen Satu Dioda, Resistansi Seri (R_s), dan Paralel (R_sh)</h3></summary>
  <p><strong>Brief:</strong> Memodelkan sel surya nyata sebagai sumber arus paralel dengan dioda serta resistansi parasit.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan arus-tegangan model satu dioda dan menganalisis dampak kenaikan R_s serta penurunan R_sh pada kurva I-V.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber arus foto-bangkit I_L, arus saturasi gelap I_0, faktor idealitas dioda n (1–2), tegangan termal V_T = kT/q; efek resistansi seri R_s (kontak logam, jari busbar, resistansi bulk) yang melandaikan kemiringan dekat V_oc; efek resistansi shunt R_sh (jalur bocor pinggir/cacat) yang menurunkan arus dekat I_sc.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I = I_L − I_0 × {exp[(V + I·R_s)/(n·V_T)] − 1} − (V + I·R_s) / R_sh; V_T = 25,85 mV (pada 25 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnostik cacat sel dari bentuk kurva I-V: (1) ukur kemiringan kurva dekat I_sc untuk mengestimasi R_sh ≈ −dV/dI; (2) ukur kemiringan dekat V_oc untuk mengestimasi R_s ≈ −dV/dI; (3) bandingkan terhadap nilai acuan sel sehat (R_s &lt; 0,5 Ω·cm², R_sh &gt; 1.000 Ω·cm²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu sel surya 182×182 mm (area 331 cm²) menghasilkan I_L = 13,8 A pada STC. Jika sambungan solder busbar retak sehingga R_s naik dari 0,002 Ω menjadi 0,012 Ω, maka pada arus operasi I_mp = 13,0 A terjadi rugi tegangan tambahan ΔV = 13,0 × (0,012 − 0,002) = 0,13 V, atau kehilangan daya 13,0 × 0,13 = 1,69 W per sel (~20–21% dari daya sel normal ~8,1 W). Latihan: Hitung arus bocor melalui R_sh = 5 Ω pada tegangan kerja V = 0,55 V. Kunci: 0,11 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model satu dioda kondisi tunak; diagnostik kurva I-V lapangan untuk seluruh string dibahas di Bab 16C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Masters, 2013) Bab 4 &amp; (Duffie &amp; Beckman, 2020) Bab 23; menjadi dasar perhitungan parameter kurva pada Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan R_s dalam pemodelan string modul, padahal rugi daya I²R_s meningkat kuadratik terhadap arus pada iradiasi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Kinerja Utama: I_sc, V_oc, I_mp, V_mp, Fill Factor (FF), dan Efisiensi</h3></summary>
  <p><strong>Brief:</strong> Menghitung lima parameter pokok lembar data modul fotovoltaik pada kondisi uji standar (STC).</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Fill Factor (FF) dan efisiensi konversi sel/modul dari data arus dan tegangan terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Arus hubung singkat I_sc (berbanding lurus dengan iradiasi dan luas sel); tegangan rangkaian terbuka V_oc (logaritmik terhadap iradiasi); titik daya maksimum (V_mp, I_mp, P_mp); definisi Fill Factor sebagai ukuran kekotakan kurva I-V (0,78–0,84 untuk sel c-Si modern); efisiensi STC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FF = (V_mp × I_mp) / (V_oc × I_sc); η = P_mp / (G_STC × A) = (V_oc × I_sc × FF) / (1.000 W/m² × A_modul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi lembar data modul: (1) hitung P_mp = V_mp × I_mp dan pastikan cocok dengan rating Wp; (2) hitung FF; (3) hitung efisiensi berdasarkan luas total modul (termasuk bingkai) agar konsisten dengan standar IEC 61215.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul n-type TOPCon berukuran 2,278 m × 1,134 m (luas A = 2,583 m²) memiliki spesifikasi STC: V_oc = 51,60 V, I_sc = 13,95 A, V_mp = 43,40 V, dan I_mp = 13,37 A. Daya puncaknya P_mp = 43,40 × 13,37 = 580,26 Wp. Fill Factor FF = 580,26 / (51,60 × 13,95) = 0,806 (80,6%). Efisiensi modul η = 580,26 / (1.000 × 2,583) = 22,46%. Latihan: Hitung FF dan efisiensi modul dengan luas 2,10 m², V_oc = 49,2 V, I_sc = 11,5 A, V_mp = 41,0 V, dan I_mp = 10,85 A. Kunci: P_mp = 444,85 Wp, FF = 78,6%, η = 21,18%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada parameter STC (1.000 W/m², 25 °C, AM1.5G); koreksi kondisi lapangan nyata dibahas di Bab 3C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Wenham et al., 2012) Bab 4 &amp; (IEC 61215, 2021); menjadi acuan perancangan string pada Bab 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi daya modul dengan luas sel aktif saja tanpa bingkai, sehingga mengklaim efisiensi modul lebih tinggi dari lembar data pabrikan.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Perubahan Iradiasi dan Suhu Sel (NOCT/NMOT) terhadap Daya Keluaran</h3></summary>
  <p><strong>Brief:</strong> Mengkuantifikasi penurunan tegangan dan daya modul ketika beroperasi di bawah terik matahari tropis.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu sel T_cell dari suhu lingkungan dan iradiasi serta mengoreksi V_oc dan P_mp menggunakan koefisien suhu.</p>
  <h4>Poin bahasan</h4>
  <p>Respons linier I_sc terhadap iradiasi (G/1000) vs respons logaritmik V_oc; efek negatif suhu sel terhadap celah pita semikonduktor (V_oc turun ~−0,24% hingga −0,35%/°C); koefisien suhu daya γ_Pmp (−0,29%/°C pada TOPCon vs −0,35%/°C pada PERC); suhu sel operasi nominal NMOT (~42–45 °C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_cell = T_amb + [(NOCT − 20) / 800] × G; P(G, T_cell) = P_STC × (G / 1.000) × [1 + γ_Pmp × (T_cell − 25)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi daya lapangan sesaat: (1) ukur suhu udara T_amb dan iradiasi bidang modul G; (2) hitung T_cell memakai nilai NOCT/NMOT lembar data; (3) terapkan koefisien suhu γ_Pmp (dan β_Voc bila memeriksa batas tegangan); (4) bandingkan daya terkoreksi terhadap pembacaan inverter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul TOPCon 580 Wp (NOCT = 45 °C, γ_Pmp = −0,30%/°C) dipasang di atap gudang Makassar pada T_amb = 34 °C dan G = 900 W/m². Suhu sel T_cell = 34 + [(45 − 20)/800] × 900 = 34 + 28,125 = 62,125 °C. Penurunan akibat suhu = −0,0030 × (62,125 − 25) = −11,14%. Daya keluaran aktual P = 580 × (900/1.000) × (1 − 0,1114) = 463,85 W (turun 20% dari rating STC). Latihan: Hitung V_oc aktual jika V_oc,STC = 51,6 V, β_Voc = −0,25%/°C, pada pagi dingin T_cell = 15 °C. Kunci: 52,89 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada derating termal dan iradiasi modul tunggal/string; model kehilangan energi tahunan skala sistem dibahas di Bab 11C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Masters, 2013) Bab 5 &amp; (IEC 61215, 2021); menjadi dasar perhitungan V_oc,max suhu dingin di Bab 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu sel sama dengan suhu udara ambien 34 °C, padahal modul gelap di bawah sinar 900 W/m² mencapai 60–65 °C.</p>
  </details>
  <details>
  <summary><h3>D. Kurva P-V, Titik Daya Maksimum (MPP), dan Impedansi Beban</h3></summary>
  <p><strong>Brief:</strong> Menjelaskan mengapa modul surya memerlukan pelacak MPP agar selalu beroperasi pada puncak kurva daya.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik operasi perpotongan kurva I-V modul dengan kurva beban resistif dan menjelaskan fungsi MPPT.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk kurva Daya-Tegangan (P-V) yang memiliki puncak tunggal pada kondisi seragam; ketidaksesuaian beban resistif langsung (titik kerja bergeser jauh dari MPP saat iradiasi berubah); prinsip pencocokan impedansi R_MPP = V_mp / I_mp oleh konverter DC-DC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(V) = V × I(V); dP/dV = 0 di MPP; R_MPP = V_mp / I_mp (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis pencocokan beban: (1) hitung R_MPP modul pada 1.000 W/m² dan 200 W/m²; (2) bila terhubung langsung ke beban resistif tetap R_L, cari titik potong I = V / R_L pada kurva I-V; (3) evaluasi persentase kehilangan daya tanpa MPPT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul dengan V_mp = 40 V, I_mp = 10 A (400 W) memiliki R_MPP = 40 / 10 = 4,0 Ω pada 1.000 W/m². Saat awan lewat sehingga iradiasi turun ke 250 W/m², I_mp turun menjadi ~2,5 A sementara V_mp tetap ~38 V, sehingga R_MPP melonjak menjadi 38 / 2,5 = 15,2 Ω. Jika modul dipaksa terhubung langsung ke beban 4,0 Ω, tegangan kerja jatuh ke V ≈ 2,5 × 4 = 10 V (daya hanya 25 W vs 95 W di MPP, rugi 73,7%). Latihan: Hitung R_MPP pada 500 W/m² jika I_mp = 5,0 A dan V_mp = 39,0 V. Kunci: 7,8 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep titik daya maksimum dari sisi karakteristik modul; algoritma perangkat lunak MPPT dibahas di Bab 8A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Messenger &amp; Abtahi, 2017) Bab 3; menjadi pengantar langsung algoritma pelacakan MPP pada Bab 8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pompa air DC atau pemanas langsung ke panel surya tanpa konverter MPPT dan berharap efisiensi tetap tinggi sepanjang hari.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakcocokan (Mismatch), Bayangan Parsial, Dioda Bypass, dan Fenomena Hot-Spot</h3></summary>
  <p><strong>Brief:</strong> Menganalisis bahaya pemanasan berlebih lokal ketika satu sel terbayangi di dalam rangkaian seri dan cara proteksinya.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembentukan banyak puncak pada kurva P-V saat terbayangi dan peran dioda bypass dalam mencegah hot-spot.</p>
  <h4>Poin bahasan</h4>
  <p>Koneksi seri sel (arus terkecil membatasi seluruh string); kondisi bias balik pada sel terbayangi yang menyerap daya dari sel sehat hingga ratusan watt (hot-spot); pemasangan dioda bypass antiparalel setiap 20–24 sel (3 dioda per modul 60/72/144 half-cut); munculnya puncak ganda pada kurva P-V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_disipasi_sel ≈ (N_seri − 1) × V_sel × I_string − V_bypass (W); modul half-cut memiliki dua sub-string paralel untuk membelah arus bayangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi bayangan pada desain modul: (1) pastikan modul memiliki minimal 3 dioda bypass atau arsitektur half-cut; (2) orientasikan modul terhadap arah bayangan pagar/parapet agar hanya satu sub-string yang terpotong; (3) aktifkan fitur global MPPT scan pada inverter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul 72 sel seri terbagi menjadi 3 kelompok @ 24 sel dengan 3 dioda bypass. Pada iradiasi normal, string mengalirkan I = 13 A dan V_mp = 42 V (546 W). Jika 1 sel pada kelompok pertama tertutup kotoran burung total tanpa dioda bypass, sel itu terbias balik hingga ~35 V dan mendisipasi panas &gt;300 W hingga kaca retak. Dengan dioda bypass aktif (V_f ≈ 0,6 V), kelompok pertama dilewati sehingga modul masih menghasilkan ~2/3 tegangan (27,4 V × 13 A ≈ 356 W). Latihan: Hitung sisa daya modul 3-kelompok jika dua kelompok terbayangi. Kunci: ~166 W (sepertiga tegangan modul dikurangi rugi dua dioda bypass aktif: (14 − 1,2) V × 13 A).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fisika bayangan dan proteksi tingkat modul; desain jarak bebas bayangan antar-baris array dibahas di Bab 9D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Wenham et al., 2012) Bab 5 &amp; (IEC 61215, 2021) uji MQT 09 Hot-Spot; terhubung ke dioda pemblokir dan proteksi string Bab 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bayangan kecil sebesar 5% luas modul hanya mengurangi daya 5%, padahal tanpa jalur bypass bayangan pada satu sel dapat melumpuhkan sepertiga hingga seluruh string.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Teknologi Sel Surya Silikon Kristalin: PERC, TOPCon, HJT, dan IBC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan evolusi arsitektur sel silikon kristalin yang menguasai ~98% pasar global, dari PERC menuju dominasi n-type TOPCon, HJT, dan IBC.</p>
  <details>
  <summary><h3>A. Silikon Monokristalin (Czochralski) vs. Multikristalin dan Penipisan Wafer</h3></summary>
  <p><strong>Brief:</strong> Membandingkan proses penumbuhan kristal silikon dan dampaknya terhadap kemurnian, efisiensi, serta biaya wafer.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ingot monokristalin Czochralski (Cz) dan multikristalin cetak serta implikasi batas butir terhadap efisiensi.</p>
  <h4>Poin bahasan</h4>
  <p>Silikon tingkat metalurgi (MG-Si) ke polysilicon 9N–11N (proses Siemens); penumbuhan kristal tunggal metode Czochralski (bentuk pseudo-square) vs pengecoran terarah multikristalin (batas butir memicu rekombinasi); transisi ke wafer besar M10 (182 mm) dan G12 (210 mm); penipisan wafer hingga ~140 µm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi Si spesifik ≈ 2,0 g/Wp (2024–2025, turun dari 16 g/Wp pada 2004); kerf loss gergaji kawat berlian ~60–70 µm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan format wafer modul: (1) identifikasi ukuran sel (M10 182 mm atau G12 210 mm); (2) periksa arus hubung singkat I_sc (~13–18 A) terhadap batas arus input MPPT inverter; (3) pastikan struktur rangka tahan beban mekanis wafer tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan efisiensi sel 25% pada wafer G12 (210×210 mm = 441 cm², ketebalan 140 µm, densitas Si 2,33 g/cm³), massa satu wafer hanya 441 cm² × 0,014 cm × 2,33 g/cm³ = 14,39 g, menghasilkan daya ~11,0 Wp per sel, atau konsumsi aktif ~1,31 g/Wp (ditambah kerf loss menjadi ~2,0 g/Wp). Latihan: Hitung daya satu sel M10 (182×182 mm) pada efisiensi 24,5% dan STC 1.000 W/m². Kunci: 8,12 Wp.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada teknologi ingot dan wafer silikon; proses laminasi menjadi modul dibahas di Bab 6A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (ITRPV, 2024); menjadi dasar pemahaman arsitektur sel di Bab 4B–4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih modul berarus sangat tinggi (wafer G12 utuh &gt;18 A) untuk dipasangkan dengan inverter lama yang arus maksimum per MPPT-nya hanya 12,5 A.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Al-BSF dan PERC (Passivated Emitter and Rear Cell)</h3></summary>
  <p><strong>Brief:</strong> Menguraikan lompatan efisiensi dari sel Al-BSF konvensional ke teknologi PERC yang sempat mendominasi industri.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi lapisan pasivasi belakang AlO_x/SiN_x dan pembukaan kontak laser pada sel PERC.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan Al-BSF (rekombinasi tinggi di seluruh permukaan belakang aluminium dan pantulan inframerah rendah); inovasi PERC menambahkan lapisan dielektrik pasivasi AlO_x + SiN_x serta kontak lokal laser; peningkatan efisiensi modul dari ~17% ke ~21–22%; kerentanan p-type PERC terhadap LID (BO-complex).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_oc PERC (~670–685 mV) &gt; Al-BSF (~635 mV); pangsa pasar PERC bergeser cepat menuju n-type sejak 2023–2025.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi modul PERC di lapangan atau pengadaan: (1) periksa lembar data jenis sel (p-type monocrystalline PERC); (2) cek koefisien suhu daya (~−0,34% hingga −0,36%/°C); (3) perhitungkan degradasi tahun pertama (2% garansi awal) akibat fenomena LID.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti lini Al-BSF (efisiensi sel 19,5%) ke PERC (efisiensi sel 23,0%) pada ukuran wafer sama menaikkan daya modul 72 sel dari ~370 Wp menjadi ~435 Wp (+17,6%), sehingga mengurangi jumlah tiang pancang, kabel, dan luas lahan PLTS sebesar ~15% per MWp. Latihan: Hitung penghematan jumlah modul pada PLTS 10 MWp jika memakai modul 450 Wp vs 370 Wp. Kunci: Hemat 4.805 modul (22.223 modul vs 27.028 modul).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas transisi Al-BSF ke p-type PERC; teknologi penerus n-type TOPCon dibahas di Bab 4C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Green, 2015) &amp; (Fraunhofer ISE, 2025); menjadi pembanding langsung terhadap TOPCon pada Bab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap modul p-type PERC masih merupakan standar terbaru untuk proyek utilitas baru 2025–2026 tanpa mengevaluasi keunggulan LCOE n-type TOPCon.</p>
  </details>
  <details>
  <summary><h3>C. Teknologi n-Type TOPCon (Tunnel Oxide Passivated Contact)</h3></summary>
  <p><strong>Brief:</strong> Menjelaskan mengapa teknologi TOPCon menguasai ~86% pangsa wafer n-type global pada 2025.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme terowongan kuantum pada lapisan SiO₂ ultra-tipis dan keunggulan wafer tipe-n terhadap pengotor serta LID.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kontak pasivasi belakang: lapisan oksida terowongan SiO₂ (~1,2–1,5 nm) + poli-Si ter-doping n+; bebas kompleks boron-oksigen sehingga nyaris nol LID; toleransi lebih tinggi terhadap pengotor logam; V_oc mencapai 715–730 mV; koefisien suhu lebih rendah (−0,29%/°C); kemudahan upgrade dari lini produksi PERC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_sel massal TOPCon = 25,0–26,0%; η_modul = 22,5–23,8%; rasio bifaciality ~80–85%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur spesifikasi modul TOPCon untuk proyek Indonesia: (1) pastikan garansi degradasi tahun ke-1 ≤1,0% dan tahunan ≤0,40%; (2) verifikasi sertifikasi uji PID/damp-heat untuk iklim tropis lembap; (3) manfaatkan koefisien suhu −0,29%/°C dalam simulasi PVsyst.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu sel lapangan 60 °C (ΔT = +35 °C di atas STC), modul PERC (γ = −0,35%/°C) kehilangan daya 12,25%, sedangkan modul TOPCon (γ = −0,29%/°C) hanya kehilangan 10,15%. Selisih +2,10% daya termal ditambah bebas LID ~1,5% memberikan keunggulan energi tahunan ~3,5% pada kapasitas Wp yang sama. Latihan: Hitung selisih daya keluaran per kWp antara PERC dan TOPCon pada T_cell = 65 °C. Kunci: 2,4% lebih tinggi pada TOPCon (−11,6% vs −14,0%).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fisika dan keunggulan operasi n-type TOPCon; perbandingan dengan HJT dan IBC dibahas pada Bab 4D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (ITRPV, 2025); terhubung ke Bab 4D (HJT/IBC) dan Bab 7C (degradasi LID/PID).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kerentanan pasta perak TOPCon terhadap kelembapan tinggi jika enkapsulasi POE/EPE tidak memadai di daerah tropis.</p>
  </details>
  <details>
  <summary><h3>D. Sel Heterojunction (HJT) dan Interdigitated Back Contact (IBC)</h3></summary>
  <p><strong>Brief:</strong> Membandingkan arsitektur sel efisiensi tertinggi berbasis silikon kristalin untuk aplikasi ruang terbatas dan iklim panas.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan struktur simetris HJT (a-Si:H/c-Si) dan struktur tanpa bayangan kontak depan pada IBC/xBC.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur HJT (wafer n-type c-Si diapit lapisan tipis silikon amorf intrinsik dan ter-doping a-Si:H, dilapisi TCO/ITO); suhu proses rendah (&lt;200 °C) mengurangi stres wafer; V_oc &gt;745 mV; koefisien suhu terbaik (−0,24%/°C); arsitektur IBC/ABC memindahkan seluruh elektroda ke sisi belakang untuk memaksimalkan J_sc dan estetika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_sel HJT/IBC komersial = 25,5–27,0%; η_modul hingga 24,5–25,0%; bifaciality HJT ~85–90%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis nilai tambah HJT/IBC vs TOPCon: (1) hitung keterbatasan luas tapak (misal pulau sempit atau bangunan); (2) kuantifikasi tambahan energi dari γ_Pmp −0,24%/°C dan bifaciality 90%; (3) bandingkan selisih CAPEX modul (konsumsi perak/indium lebih tinggi) terhadap penghematan BoS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proyek pulau kecil dengan luas lahan terbatas 1 hektare, modul IBC efisiensi 24,5% menghasilkan daya terpasang 2,45 MWp (dengan rasio ground coverage 0,7 → 1,715 MWp), sedangkan modul PERC 21,0% hanya memuat 1,470 MWp (+16,7% kapasitas pada lahan sama). Latihan: Hitung tambahan daya termal HJT (γ = −0,24%/°C) dibanding PERC (γ = −0,35%/°C) pada T_cell = 65 °C. Kunci: +4,4% lebih tinggi (rugi HJT −9,6% vs PERC −14,0%).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sel HJT dan IBC skala komersial; pendekatan penggabungan dengan sel perovskit dibahas di Bab 5C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (Green et al., 2024); terhubung ke efisiensi modul bifacial pada Bab 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap HJT selalu lebih murah LCOE-nya untuk semua proyek utilitas darat luas, padahal biaya TCO/perak dan ketersediaan rantai pasok sering membuat TOPCon lebih kompetitif.</p>
  </details>
  <details>
  <summary><h3>E. Modul Bifacial (Dua Sisi) dan Pemanfaatan Albedo Permukaan</h3></summary>
  <p><strong>Brief:</strong> Mengevaluasi tambahan energi dari sisi belakang modul yang menangkap cahaya pantul tanah, beton, atau permukaan air.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor perolehan bifacial (bifacial gain) berdasarkan albedo permukaan, tinggi penyangga, dan faktor bifaciality modul.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor bifaciality φ_bi = P_belakang / P_depan (70–90% untuk PERC/TOPCon/HJT); nilai albedo permukaan (rumput 0,18–0,25, pasir/kerikil putih 0,35–0,45, membran putih 0,60–0,75, air tenang 0,06–0,10); pengaruh tinggi penyangga dan jarak baris terhadap view factor pantulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_total = E_depan × (1 + BG); BG ≈ φ_bi × Albedo × f_view × (1 − f_bayangan_struktur); φ_bi = 0,80 untuk TOPCon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain array bifacial: (1) ukur albedo tapak aktual (jangan asumsikan terlalu tinggi jika rumput tumbuh); (2) pasang struktur penyangga tanpa balok peneduh di tengah sel belakang; (3) naikkan ketinggian minimum tepi bawah modul ≥0,8–1,0 m untuk mengurangi bayangan struktur sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS darat dengan modul TOPCon bifacial (φ_bi = 0,80) di atas hamparan kerikil batu kapur terang (albedo = 0,40) dengan faktor pandang efektif f_view = 0,45 dan rugi struktur 10%. Tambahan perolehan sisi belakang BG = 0,80 × 0,40 × 0,45 × 0,90 = 0,1296 (+12,96%). Sebaliknya, pada PLTS terapung di atas air gelap (albedo 0,08), BG hanya ~2–3%. Latihan: Hitung BG jika albedo rumput = 0,20, φ_bi = 0,85, f_view = 0,40, dan faktor bebas bayangan = 0,85. Kunci: +5,78%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip optik-elektrik modul bifacial; perancangan inverter dengan rasio DC/AC untuk bifacial dibahas di Bab 8D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Guerrero-Perez et al., 2021) &amp; (IEC TS 60904-1-2, 2019); terhubung ke Bab 11B dan Bab 15A (albedo air waduk).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang modul bifacial terlalu rendah (&lt;30 cm dari tanah) atau menempel rapat di atap gelap, sehingga tambahan energi sisi belakang nyaris nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teknologi Sel Surya Film Tipis, Multi-Sambungan, dan Generasi Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknologi non-wafer (CdTe, CIGS, a-Si) serta terobosan sel generasi baru (perovskit dan tandem perovskit-silikon) beserta tantangan stabilitas jangka panjangnya.</p>
  <details>
  <summary><h3>A. Sel Surya Silikon Amorf (a-Si) dan Kadmium Telurida (CdTe)</h3></summary>
  <p><strong>Brief:</strong> Membandingkan teknologi film tipis generasi awal (a-Si) dengan teknologi CdTe yang mendominasi pasar utilitas film tipis.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi karakteristik koefisien suhu, degradasi Staebler-Wronski pada a-Si, dan efisiensi modul CdTe modern.</p>
  <h4>Poin bahasan</h4>
  <p>Silikon amorf terhidrogenasi (a-Si:H): celah pita ~1,7 eV, efisiensi rendah (6–8%), degradasi cahaya Staebler-Wronski; Kadmium Telurida (CdTe): celah pita optimal 1,45 eV, efisiensi modul komersial mendekati 20%, koefisien suhu unggul (~−0,28%/°C), jejak energi manufaktur rendah, serta pengelolaan daur ulang kadmium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_g(CdTe) = 1,45 eV; η_modul CdTe ≈ 19–20% (rekor sel 22,3%); γ_Pmp ≈ −0,28%/°C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi pengadaan modul CdTe di wilayah panas/lembap: (1) bandingkan respons spektral pada kelembapan uap air tinggi (CdTe lebih baik di spektrum biru, kurang baik bila serapan inframerah berkurang); (2) pastikan kontrak pengembalian dan daur ulang modul akhir masa pakai; (3) perhatikan V_oc tinggi modul CdTe saat merancang panjang string.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul CdTe bertegangan tinggi memiliki V_oc = 225 V dan V_mp = 185 V pada 500 Wp. Untuk sistem 1.500 Vdc pada suhu minimum 15 °C (β_Voc = −0,25%/°C → V_oc = 230,6 V), jumlah modul maksimum per string hanyalah floor(1.500 / 230,6) = 6 modul (lebih pendek dari string c-Si yang 26–28 modul), sehingga mengurangi panjang kabel seri antar-modul. Latihan: Hitung tegangan string 6 modul CdTe pada V_mp = 185 V. Kunci: 1.110 Vdc.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas karakteristik a-Si dan CdTe pada sistem PLTS; aspek toksisitas dan daur ulang dibahas terpadu di Bab 19D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (Green et al., 2024); terhubung ke perbandingan koefisien suhu di Bab 5E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan praktis panjang string modul silikon (24–28 modul) untuk modul film tipis bertegangan tinggi (&gt;200 V/modul), yang berisiko merusak inverter seketika.</p>
  </details>
  <details>
  <summary><h3>B. Sel Surya CIGS (Copper Indium Gallium Selenide) dan Integrasi Fleksibel</h3></summary>
  <p><strong>Brief:</strong> Mengkaji keunggulan sel film tipis CIGS pada substrat kaca maupun foil fleksibel untuk struktur berdaya dukung rendah.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan struktur pita energi CIGS tergradasi dan mengevaluasi potensi aplikasi modul fleksibel ringan.</p>
  <h4>Poin bahasan</h4>
  <p>Paduan kuaterner Cu(In,Ga)Se₂ dengan celah pita dapat diatur (1,0–1,7 eV) melalui rasio Ga/(In+Ga); efisiensi sel lab ~23,6% dan modul 16–19%; deposisi pada substrat baja tahan karat atau polimida untuk bobot ultra-ringan (&lt;3 kg/m² vs ~12–15 kg/m² modul kaca); isu kelangkaan indium dan keseragaman deposisi skala besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_g(CIGS) = 1,04 + 0,66x (untuk x = Ga/(In+Ga) sekitar 0,3 → E_g ≈ 1,24 eV); bobot modul fleksibel ~2,5–3,5 kg/m².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penilaian kelayakan modul fleksibel CIGS: (1) periksa batas beban atap/struktur (&lt;5 kg/m²); (2) cek ketahanan penghalang uap air (WVTR) pada enkapsulasi polimer depan agar sel tidak terkorosi di iklim tropis; (3) evaluasi suhu operasi modul yang menempel langsung tanpa celah ventilasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Struktur kanopi ringan hanya mampu menahan beban tambahan 6 kg/m². Modul kaca c-Si konvensional berbobot 12,5 kg/m² (ditambah rel 2,5 kg/m² = 15 kg/m²) tidak aman dipasang, sedangkan modul fleksibel CIGS berbobot 3,0 kg/m² dengan perekat struktural memenuhi batas beban dengan margin 50%. Latihan: Hitung total berat array 100 m² menggunakan modul fleksibel 3,2 kg/m² dibanding modul double-glass 14 kg/m². Kunci: 320 kg vs 1.400 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sifat material dan aplikasi struktur ringan CIGS; aspek kelistrikan inverter tetap mengikuti Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (NREL, 2025) &amp; (Powalla et al., 2018); melengkapi opsi film tipis selain CdTe di Bab 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan modul fleksibel langsung ke pelat logam panas tanpa mempertimbangkan kenaikan suhu sel (+15–20 °C lebih panas daripada modul berventilasi).</p>
  </details>
  <details>
  <summary><h3>C. Sel Surya Perovskit dan Arsitektur Tandem Perovskit–Silikon</h3></summary>
  <p><strong>Brief:</strong> Menganalisis teknologi generasi baru yang menembus batas 30% dan tantangan komersialisasi menuju skala industri.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip pembagian spektrum dua-sambungan pada sel tandem perovskit-Si serta mengidentifikasi hambatan stabilitasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kristal ABX₃ halida logam (misal MAPbI₃ / formamidinium-sesium timbal halida) dengan celah pita dapat disetel (~1,68 eV untuk sel atas); rekor sel tunggal perovskit 26,9% dan tandem perovskit-Si 35,2% (Fraunhofer ISE 2025); arsitektur 2-terminal (2T, pembatasan arus seri) vs 4-terminal (4T); degradasi akibat kelembapan, panas, UV, dan migrasi ion.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_g,atas ≈ 1,68 eV (menyerap biru-hijau); E_g,bawah (Si) = 1,12 eV (menyerap merah-IR); η_rekor tandem Pero-Si = 35,2%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemantauan kesiapan teknologi (TRL) tandem: (1) periksa hasil uji stabilitas dipercepat IEC 61215 (damp heat 85 °C/85% RH 1.000 jam &amp; UV preconditioning); (2) verifikasi sertifikasi enkapsulasi tepi penghalang kelembapan dan kandungan timbal (&lt;0,1% atau sistem penangkap Pb); (3) batasi pemakaian komersial awal pada proyek percontohan hingga bukti degradasi lapangan &gt;15 tahun tervalidasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tandem 2-terminal, arus sel atas dan sel bawah terhubung seri sehingga I_tandem = min(I_atas, I_bawah). Jika sel atas menghasilkan J_atas = 20,2 mA/cm² pada V_oc,atas = 1,22 V dan sel bawah Si menghasilkan J_bawah = 20,0 mA/cm² pada V_oc,bawah = 0,71 V, maka arus total dibatasi 20,0 mA/cm² dan V_oc total = 1,22 + 0,71 = 1,93 V. Dengan FF = 0,83, η = 20,0 × 1,93 × 0,83 / 100 = 32,04%. Latihan: Hitung η tandem jika arus sel atas turun ke 18,5 mA/cm² akibat spektrum sore. Kunci: 29,64%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fisika tandem dan kesiapan komersial; proses kimia sintesis laboratorium tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (Green et al., 2024); melanjutkan batas Shockley-Queisser dari Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka efisiensi rekor laboratorium sel kecil (&lt;1 cm²) sebagai dasar proyeksi produksi PLTS komersial skala megawatt.</p>
  </details>
  <details>
  <summary><h3>D. Sel Surya Multi-Sambungan III-V dan Sistem Fotovoltaik Terkonsentrasi (CPV)</h3></summary>
  <p><strong>Brief:</strong> Mengulas sel efisiensi ultratinggi (&gt;47%) berbasis semikonduktor III-V dan alasan mengapa CPV kurang cocok di wilayah berawan seperti Indonesia.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja sel multi-sambungan GaInP/GaAs/Ge dan menghitung mengapa CPV gagal di iklim dengan fraksi baur tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Sel III-V (GaInP/GaInAs/Ge) 3 hingga 6 sambungan dengan rekor efisiensi 47,6% di bawah konsentrasi optik (Fraunhofer ISE 2025); prinsip CPV (lensa Fresnel/cermin memfokuskan cahaya 500–1.000× ke sel kecil + pelacak dua sumbu); ketergantungan mutlak pada DNI; biaya fabrikasi MOCVD yang mahal untuk aplikasi terestrial umum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_CPV ∝ DNI × η_optik × η_sel; rasio konsentrasi C = A_lensa / A_sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji kecocokan CPV terhadap iklim tapak: (1) cek fraksi DNI terhadap GHI tahunan; (2) bila DNI/GHI &lt; 0,60 atau DHI &gt; 35%, tolak teknologi CPV dan gunakan PV datar (flat-plate); (3) alokasikan sel III-V untuk aplikasi dirgantara/satelit atau ceruk khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di gurun Atacama, DNI mencapai 2.900 kWh/m²/tahun (GHI 2.500 kWh/m²/tahun), sehingga CPV bekerja optimal. Di Jakarta atau Kalimantan, DNI hanya ~1.050 kWh/m²/tahun dari GHI 1.700 kWh/m²/tahun karena awan tropis (DHI ~45%), sehingga sistem CPV kehilangan hampir separuh energi surya yang tersedia dibanding modul silikon datar. Latihan: Hitung kebutuhan luas sel III-V untuk menangkap cahaya dari lensa Fresnel 1 m² pada rasio konsentrasi C = 500×. Kunci: 20 cm² (0,002 m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sel III-V dan batasan iklim CPV; rincian mekanik pelacak dua sumbu tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (Wiesenfarth et al., 2018); mengaitkan langsung data fraksi baur DHI dari Bab 1B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan proyek PLTS CPV di wilayah tropis lembap Indonesia hanya karena melihat efisiensi sel 47% di brosur pabrikan.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Teknologi Sel untuk Iklim Tropis Panas-Lembap Indonesia</h3></summary>
  <p><strong>Brief:</strong> Menyintesis kriteria teknis pemilihan antara TOPCon, HJT, CdTe, dan teknologi baru untuk kondisi tropis.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan pemilihan teknologi modul berbasis suhu operasi, kelembapan, fraksi spektrum baur, dan biaya per Wp.</p>
  <h4>Poin bahasan</h4>
  <p>Empat parameter penentu di iklim tropis (suhu udara 28–35 °C, RH 75–90%, radiasi baur tinggi, risiko korosi garam kepulauan): (1) koefisien suhu γ_Pmp; (2) ketahanan uji damp-heat &amp; korosi kabut garam IEC 61701; (3) rasio kinerja pada iradiasi rendah (200 W/m²); (4) ketersediaan garansi &amp; rantai pasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesesuaian = Σ (w_i × S_i); dengan bobot contoh: LCOE/efisiensi (40%), perilaku termal γ_Pmp (25%), ketahanan kelembapan/garam (20%), kematangan garansi (15%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi modul proyek: (1) saring modul yang lolos IEC 61215, IEC 61730, dan IEC 61701 (jika pesisir); (2) jalankan simulasi produksi tahunan spesifik (kWh/kWp) untuk 2–3 kandidat teknologi; (3) pilih teknologi dengan LCOE terendah, bukan harga Rp/Wp termurah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada evaluasi PLTS pesisir 5 MWp di Lombok, modul A (PERC 21,5%, Rp4.200/Wp, γ = −0,35%/°C) dibandingkan dengan modul B (n-type TOPCon double-glass 22,8%, Rp4.350/Wp, γ = −0,29%/°C). Modul B hanya 3,6% lebih mahal di harga modul (+1,5% di total CAPEX PLTS), namun menghasilkan +4,2% energi tahunan dan bebas delaminasi backsheet, sehingga LCOE Modul B lebih rendah 2,6%. Latihan: Hitung skor terbobot (skala 1–10) untuk Modul A (LCOE = 7, termal = 6, korosi = 6, garansi = 8) dan Modul B (LCOE = 9, termal = 8, korosi = 9, garansi = 8) menggunakan bobot 40%, 25%, 20%, dan 15%. Kunci: Modul A = 0,40(7) + 0,25(6) + 0,20(6) + 0,15(8) = 6,70; Modul B = 0,40(9) + 0,25(8) + 0,20(9) + 0,15(8) = 8,60 (Modul B unggul dengan selisih +1,90 poin).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi sintesis penutup teknologi sel (Bab 4–5); detail pengujian sertifikasi dan mekanisme degradasi dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (IEA-PVPS, 2024); menjembatani teknologi sel ke rekayasa modul Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih modul termurah berdasarkan harga per Wp tanpa memperhitungkan koefisien suhu dan ketahanan kelembapan tropis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Manufaktur Modul Fotovoltaik, Enkapsulasi, dan Rantai Pasok Nasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proses perakitan sel menjadi modul tahan cuaca 25–30 tahun, pemilihan material enkapsulan serta kaca, dan kesiapan rantai pasok manufaktur modul di Indonesia.</p>
  <details>
  <summary><h3>A. Pemotongan Half-Cut, Multi-Busbar (MBB), Stringing, dan Laminasi Modul</h3></summary>
  <p><strong>Brief:</strong> Menguraikan tahapan mekanis dan termal untuk menyatukan puluhan sel rapuh menjadi satu modul kokoh.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat pemotongan sel half-cut dan teknologi multi-busbar dalam menekan rugi resistif I²R.</p>
  <h4>Poin bahasan</h4>
  <p>Pemotongan laser non-destruktif menjadi sel setengah (half-cut) atau sepertiga; transisi 5BB ke 9–16 MBB dan pita bundar pemantul cahaya; penyolderan tabbing-stringing; susunan lapisan laminasi (kaca depan – enkapsulan atas – matriks sel – enkapsulan bawah – backsheet/kaca belakang); proses vakum laminator 145–155 °C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_rugi_seri = I² × R_seri; membelah sel menjadi half-cut membagi arus menjadi I/2 sehingga rugi daya seri turun menjadi (1/2)² = 1/4 bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi mutu lini manufaktur: (1) uji elektroluminesensi (EL) pra-laminasi untuk mendeteksi retak mikro akibat solder; (2) verifikasi derajat ikatan silang (gel content ≥75–85%) pada enkapsulan pasca-laminasi; (3) uji EL pasca-laminasi dan flash test STC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sel penuh M10 menghasilkan arus operasi I_mp = 13,4 A. Jika dipotong menjadi dua sel half-cut (arus masing-masing 6,7 A) dan disusun dalam dua sub-string paralel, rugi resistif pada pita interkoneksi turun 75% (misal dari 12 W menjadi 3 W per modul), menambah daya modul sekitar +9 Wp. Latihan: Hitung penurunan persentase rugi I²R jika arus dibagi menjadi sepertiga (1/3 cut) dibanding sel penuh. Kunci: Rugi I²R turun 88,9% (tersisa 1/9 dari rugi awal).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perakitan sel ke modul; pembuatan ingot dan wafer dibahas di Bab 4A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Wenham et al., 2012) Bab 7 &amp; (ITRPV, 2025); menjadi prasyarat analisis cacat laminasi pada Bab 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sel half-cut menurunkan tegangan modul menjadi setengahnya, padahal dua sub-string paralel menjaga tegangan modul tetap sama dengan modul sel penuh konvensional.</p>
  </details>
  <details>
  <summary><h3>B. Kaca Depan Bertekstur Anti-Refleksi (AR) dan Lapisan Pelindung</h3></summary>
  <p><strong>Brief:</strong> Menganalisis peran kaca surya rendah-besi dalam memaksimalkan transmisi foton sekaligus melindungi sel dari beban mekanis.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketebalan kaca modul single-glass dan double-glass serta menghitung efek lapisan anti-refleksi terhadap transmisi optik.</p>
  <h4>Poin bahasan</h4>
  <p>Kaca tempered rendah-besi (low-iron glass, Fe₂O₃ &lt; 0,02%) ketebalan 3,2 mm (single-glass) vs 2,0 mm + 2,0 mm (double-glass bifacial); tekstur piramidal mikro dan lapisan anti-refleksi SiO₂ berpori yang menaikkan transmisi spektral dari ~91,5% ke &gt;94,0%; beban angin/salju hingga 2.400–5.400 Pa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_optik = 1 − R − A; indeks bias udara n_0 = 1,0, kaca n_kaca ≈ 1,52, lapisan AR ideal n_AR = √(n_0 × n_kaca) ≈ 1,23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur spesifikasi kaca untuk proyek PLTS Indonesia: (1) pilih kaca tempered 3,2 mm atau double-glass 2×2 mm yang lolos uji hujan es IEC 61215; (2) pastikan lapisan AR tahan abrasi pembersihan mekanis; (3) pada area pesisir atau gurun berdebu, cek ketersediaan lapisan hidrofobik/anti-soiling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa lapisan AR, pantulan satu antarmuka udara-kaca berdasarkan persamaan Fresnel adalah R = [(1,52 − 1,0)/(1,52 + 1,0)]² = (0,52/2,52)² = 4,26%. Lapisan AR menurunkan pantulan menjadi ~1,5%, sehingga tambahan transmisi cahaya +2,76% langsung menaikkan arus I_sc dan daya modul ~550 Wp sebesar +15 Wp. Latihan: Hitung persentase pantulan Fresnel pada kaca berindeks bias n = 1,50 tanpa lapisan AR. Kunci: 4,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada komponen optik-mekanik kaca modul; kerugian sudut datang (IAM) saat matahari miring dibahas di Bab 11B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Duffie &amp; Beckman, 2020) Bab 5 &amp; (IEC 61215, 2021); terhubung ke ketahanan beban mekanis pada Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan modul berlapis AR memakai sikat kawat atau deterjen abrasif yang mengikis lapisan SiO₂ berpori dan menurunkan transmisi optik permanen.</p>
  </details>
  <details>
  <summary><h3>C. Enkapsulan (EVA vs. POE/EPE) dan Backsheet vs. Kaca Belakang (Double-Glass)</h3></summary>
  <p><strong>Brief:</strong> Membandingkan material penyekat kelembapan agar sel tidak terkorosi atau mengalami delaminasi selama 25 tahun di iklim tropis.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi enkapsulan dan pelapis belakang yang tepat untuk mencegah masuknya uap air dan asam asetat pada modul n-type.</p>
  <h4>Poin bahasan</h4>
  <p>Ethylene Vinyl Acetate (EVA) konvensional vs Polyolefin Elastomer (POE) dan ko-ekstrusi EPE (EVA-POE-EVA); risiko pembentukan asam asetat pada EVA di bawah UV+panas yang memicu korosi jari perak/grid; keunggulan POE (resistivitas volume tinggi 10× lipat, laju transmisi uap air WVTR sangat rendah); perbandingan polymer backsheet (TPT/PVDF/PET) vs double-glass.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WVTR_POE &lt; 1 g/m²/hari (jauh lebih kedap daripada EVA ~15–25 g/m²/hari); resistivitas volume POE &gt; 10¹⁶ Ω·cm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan sistem enkapsulasi untuk iklim tropis dan PLTS terapung: (1) wajibkan POE atau minimal EPE di sisi sel depan untuk modul TOPCon/HJT guna mencegah korosi dan PID; (2) untuk PLTS terapung atau pesisir (RH &gt; 85%), utamakan desain double-glass (kaca-kaca) atau backsheet fluoropolimer bersertifikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTS Terapung (T_mod 60 °C, RH 85–95%), mengganti EVA + PET (~0,8%/tahun) ke double-glass + POE (≤0,4%/tahun) dengan degradasi tahun-1 1% menghasilkan sisa daya tahun ke-25 sebesar 99% × (1−0,004)^24 = 89,9% vs 99% × (1−0,008)^24 = 81,6% (selisih +8,3 poin persen). Latihan: Hitung selisih sisa daya tahun ke-20 antara degradasi 0,4%/tahun vs 0,8%/tahun (tahun-1 = 1%). Kunci: 91,7% vs 85,0% (selisih +6,7 poin persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas komposisi polimer dan kaca pelindung modul; mekanisme kimia degradasi PID dan delaminasi dibahas di Bab 7C–7D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Kempe, 2017) &amp; (ITRPV, 2025); menjadi dasar rekomendasi konstruksi modul tropis di Bab 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih modul backsheet poliester murah tanpa POE untuk lingkungan waduk terapung atau pantai dengan kelembapan konstan.</p>
  </details>
  <details>
  <summary><h3>D. Bingkai Aluminium, Kotak Sambung (Junction Box), Konektor MC4, dan Label Peringkat</h3></summary>
  <p><strong>Brief:</strong> Mengevaluasi komponen antarmuka mekanis dan kelistrikan yang sering menjadi titik kegagalan lapangan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi spesifikasi kotak sambung (IP68), konektor MC4 berstandar IEC 62852, serta keutuhan label peringkat modul.</p>
  <h4>Poin bahasan</h4>
  <p>Profil bingkai paduan aluminium anodisasi (ketebalan lapisan oksida ≥15 µm untuk tahan korosi garam) dengan lubang drainase dan titik grounding; junction box terpisah (split J-box 3 bagian untuk modul half-cut) berperingkat IP68; konektor PV IEC 62852 (cross-mating dilarang!); pelat nama permanen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringkat proteksi IP68 (kedap debu total dan rendaman air); batas suhu operasi J-box −40 °C hingga +85 °C; resistansi kontak konektor &lt; 0,5 mΩ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kelengkapan mekanik-elektrik modul saat penerimaan barang: (1) periksa ketebalan anodisasi bingkai dan posisi lubang baut penjepit; (2) pastikan merek dan tipe konektor MC4 identik antara modul dan kabel string (hindari cross-mating); (3) cocokkan nomor seri barcode dengan flash test report pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mencampur konektor MC4 merek A pada modul dengan konektor kompatibel merek B pada kabel string (cross-mating) sering menghasilkan celah 0,2 mm yang menaikkan resistansi kontak menjadi 50 mΩ. Pada arus string 13,5 A, disipasi panas lokalnya P = 13,5² × 0,050 = 9,1 W di titik plastik kecil—cukup untuk melelehkan konektor dan memicu busur api DC. Latihan: Hitung daya panas pada konektor dengan resistansi kontak rusak 0,15 Ω pada arus 12 A. Kunci: 21,6 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas komponen fisik terpasang pada modul; pengencangan torsi dan uji komisioning konektor di lapangan dibahas di Bab 16A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 62852, 2014) &amp; (IEC 61730, 2023); terhubung ke prosedur instalasi Bab 10A dan komisioning Bab 16A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjepit atau mencampur konektor berbeda pabrikan dengan alasan ukuran fisiknya tampak mirip, yang menjadi penyebab utama kebakaran konektor DC.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitas Manufaktur Global, Konsumsi Silikon, dan Ekosistem TKDN Modul Indonesia</h3></summary>
  <p><strong>Brief:</strong> Mengkaji dinamika rantai pasok modul surya dunia dan tantangan industri perakitan modul dalam negeri.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi posisi kapasitas produksi modul Indonesia (~4,8 GWp/tahun) terhadap kebutuhan RUPTL dan kebijakan TKDN.</p>
  <h4>Poin bahasan</h4>
  <p>Dominasi rantai pasok global (China menguasai &gt;80% polysilicon-wafer-sel); efisiensi material (2,0 g/Wp silikon pada 2024); kapasitas perakitan modul dalam negeri Indonesia ~4,8 GWp/tahun namun masih bergantung pada impor sel/wafer; regulasi TKDN (Permenperin) dan relaksasi transisi proyek PSN/PLTS utilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TKDN (%) = [(Biaya Produk Total − Biaya Komponen Luar Negeri) / Biaya Produk Total] × 100%; kapasitas produksi domestik ~4,8 GWp/tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penilaian rantai pasok pengadaan proyek PLTS Indonesia: (1) verifikasi status pabrikan Tier-1 dan fasilitas uji internal; (2) periksa persyaratan TKDN proyek (apakah proyek PSN dengan pengecualian khusus atau proyek wajib TKDN); (3) evaluasi waktu tunggu pengiriman (lead time) dan garansi pihak ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membangun target PLTS 100 GWp secara bertahap (misal 10 GWp/tahun), kapasitas perakitan modul domestik saat ini sebesar 4,8 GWp/tahun baru memenuhi 48% kebutuhan tahunan, dan pabrik sel surya terintegrasi di Indonesia masih dalam tahap pengembangan awal. Oleh karena itu, proyek utilitas besar harus menyinkronkan jadwal pengadaan dengan ekspansi pabrik sel/modul dalam negeri. Latihan: Hitung kebutuhan massa polysilicon (ton) untuk memproduksi 1 GWp modul dengan konsumsi 2,0 g/Wp. Kunci: 2.000 ton polysilicon.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada rantai pasok fisik manufaktur modul; skema pembiayaan proyek dan LCOE dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (Kementerian ESDM / RUPTL PLN, 2025); melengkapi konteks industri sebelum masuk ke Bab 7 (sertifikasi mutu).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pabrik perakitan modul (laminasi sel impor menjadi panel) dengan pabrik terintegrasi hulu (polysilicon-ingot-wafer-sel) dalam menghitung ketahanan pasokan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengujian Kualifikasi, Keselamatan, dan Degradasi Modul (IEC 61215 &amp; 61730)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan standar sertifikasi wajib modul fotovoltaik agar mampu bertahan di lingkungan panas-lembap serta membedah mekanisme degradasi jangka panjang.</p>
  <details>
  <summary><h3>A. Standar Kualifikasi Desain dan Ketahanan Lingkungan IEC 61215</h3></summary>
  <p><strong>Brief:</strong> Menjelaskan rangkaian uji dipercepat laboratorium untuk membuktikan keandalan modul selama 25 tahun.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi urutan uji kritis dalam IEC 61215 (Siklus Termal, Damp Heat, UV, Beban Mekanis) dan kriteria kelulusannya.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur IEC 61215:2021 (MQT/MQS): uji degradasi awal cahaya (LID/stabilisasi), Thermal Cycling (TC200: 200 siklus −40 °C hingga +85 °C), Humidity Freeze (HF10), Damp Heat (DH1000: 1.000 jam pada 85 °C dan 85% RH), beban mekanis statis/dinamis (2.400/5.400 Pa), uji hujan es 25 mm, serta batas penurunan daya ≤5%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_maks = (P_awal − P_pasca_uji) / P_awal ≤ 5%; tahanan isolasi basah R_ins × A ≥ 40 MΩ·m².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi sertifikat IEC 61215 sebelum pengadaan: (1) minta salinan sertifikat resmi dari laboratorium terakreditasi (TÜV, UL, SGS, B2TKE-BRIN); (2) pastikan nomor tipe modul dan BOM (bill of materials: jenis sel, EVA/POE, backsheet, J-box) di sertifikat persis sama dengan barang dikirim; (3) periksa hasil uji stabilisasi daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam uji Damp Heat 1.000 jam (85 °C/85% RH) pada modul 580 Wp, daya terukur pasca-uji tidak boleh turun lebih dari 5%, yaitu minimal 580 × 0,95 = 551,0 Wp, dan tidak boleh ada delaminasi gelembung maupun kegagalan uji kebocoran arus basah. Jika modul terukur 545 Wp (−6,03%), modul dinyatakan gagal kualifikasi desain. Latihan: Hitung batas daya minimum pasca-uji dan tahanan isolasi basah minimum untuk modul luas 2,5 m². Kunci: Daya minimum 551,0 Wp; R_iso,wet ≥ 16 MΩ (40 MΩ·m² / 2,5 m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kualifikasi keandalan desain IEC 61215; standar keselamatan kejut listrik dan kebakaran dibahas di Bab 7B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 61215, 2021); menjadi acuan wajib kualitas produk setelah manufaktur Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima sertifikat IEC 61215 yang sudah kedaluwarsa atau memakai daftar material (BOM) lama setelah pabrikan mengganti merek enkapsulan atau backsheet.</p>
  </details>
  <details>
  <summary><h3>B. Standar Keselamatan Konstruksi dan Proteksi Kebakaran IEC 61730</h3></summary>
  <p><strong>Brief:</strong> Memastikan modul surya aman dari risiko sengatan listrik tegangan tinggi hingga 1.500 Vdc dan rambatan api.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan Kelas Keselamatan II dan Kelas 0 pada IEC 61730 serta memahami uji dielektrik dan uji api (UL 790/IEC 61730-2).</p>
  <h4>Poin bahasan</h4>
  <p>IEC 61730-1 (persyaratan konstruksi: jarak rambat creepage &amp; jarak bebas clearance untuk tegangan sistem 1.000 V vs 1.500 V) dan IEC 61730-2 (pengujian keselamatan: uji impuls tegangan, uji dielektrik hipot, uji kontinuitas grounding, uji ketahanan api Class A/C); Kelas Keselamatan II (isolasi ganda, umum pada modul modern).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan uji hipot DC insulasi dasar (Kelas 0 / IEC 61215 MQT 03) = 2 × V_sys + 1.000 V (= 4.000 Vdc pada sistem 1.500 Vdc), sedangkan Kelas Keselamatan II (insulasi ganda/diperkuat, IEC 61730-2 MST 16) mensyaratkan 2.000 V + 4 × V_sys (= 8.000 Vdc pada sistem 1.500 Vdc) selama 1 menit dengan arus bocor &lt; 50 µA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi keselamatan modul: (1) pastikan modul bersertifikat IEC 61730 Kelas II dengan rating tegangan sistem maksimum ≥1.500 Vdc bila dipakai di PLTS utilitas; (2) periksa rating api (Class A untuk double-glass atau Class C untuk backsheet standar) sesuai jenis bangunan/tapak; (3) periksa jalur grounding bingkai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul dengan rating sistem 1.000 Vdc tidak boleh dipasang pada string 28 seri (V_oc,max ≈ 1.420 Vdc) karena jarak rambat internal dan ketebalan insulasi backsheet-nya hanya teruji untuk 1.000 Vdc, sehingga berisiko tembus isolasi dan memicu ground fault. Latihan: Hitung tegangan uji hipot DC minimum menurut IEC 61730-2 MST 16 untuk modul Kelas Keselamatan II berating sistem 1.500 Vdc (bandingkan dengan uji insulasi dasar MQT 03). Kunci: 8.000 Vdc (2.000 + 4 × 1.500 V) untuk Kelas II, lebih tinggi daripada 4.000 Vdc (2 × 1.500 + 1.000 V) pada uji insulasi dasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keselamatan konstruksi internal modul; proteksi eksternal tingkat array/sistem dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 61730, 2023); melengkapi IEC 61215 pada Bab 7A dan mendasari uji tahanan isolasi lapangan Bab 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang modul berating 1.000 V pada sistem inverter 1.500 V hanya karena ukuran fisiknya sama.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Degradasi Listrik: LID, LeTID, dan PID (Potential Induced Degradation)</h3></summary>
  <p><strong>Brief:</strong> Menganalisis tiga mekanisme penurunan daya listrik utama yang sering terjadi pada tahun-tahun awal operasi PLTS.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penyebab dan mitigasi LID, LeTID, serta PID pada modul p-type dan n-type.</p>
  <h4>Poin bahasan</h4>
  <p>Light-Induced Degradation (LID: kompleks boron-oksigen pada p-type Cz-Si dalam hari-hari pertama paparan cahaya, turun 1–2%); Light and elevated Temperature Induced Degradation (LeTID: aktivasi hidrogen pada suhu &gt;50 °C di iklim tropis); Potential Induced Degradation (PID: migrasi ion Na⁺ dari kaca ke sel akibat tegangan bias tinggi ±1.500 V terhadap ground).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_bias_string = ±750 V hingga −1.500 V terhadap tanah pada inverter transformerless; uji standar PID IEC TS 62804 (96 jam pada 60 °C/85% RH atau 85 °C/85% RH pada tegangan sistem penuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan degradasi listrik: (1) pilih wafer n-type atau Ga-doped untuk mengeliminasi LID boron-oksigen; (2) minta laporan uji LeTID dan IEC TS 62804 (PID-free, ΔP &lt; 5%); (3) pastikan enkapsulan POE/EPE dan gunakan inverter dengan fitur anti-PID malam hari (menaikkan potensial string negatif terhadap bumi saat malam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTS string 1.500 Vdc menggunakan inverter tanpa trafo (transformerless), modul di ujung negatif string berada pada potensial −750 V terhadap bingkai yang dibumikan. Di udara lembap tropis, ion natrium dari kaca soda-kapur bermigrasi melewati EVA menuju permukaan sel dan menurunkan tahanan shunt R_sh sehingga daya string anjlok 25% dalam 2 tahun. Solusinya adalah mengganti modul bersertifikat PID-free (POE) atau memasang kotak pemulih PID malam hari. Latihan: Mengapa modul n-type TOPCon tetap memerlukan uji PID meskipun bebas dari LID boron-oksigen? Kunci: Karena sel n-type tetap rentan migrasi ion Na+ yang merusak lapisan pasivasi SiNx/AlOx.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas degradasi elektro-optik tingkat sel/modul; analisis tren degradasi tahunan skala pembangkit dibahas di Bab 17E.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Ndiaye et al., 2013) &amp; (IEC TS 62804, 2015); terhubung langsung ke pemilihan enkapsulan POE Bab 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka seluruh penurunan daya tahun pertama adalah LID biasa, padahal PID terus berlanjut dan dapat merusak separuh output array jika tidak diatasi.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi Fisik-Kimia: Delaminasi, Penguningan EVA, Retak Mikro, dan Snail Trails</h3></summary>
  <p><strong>Brief:</strong> Mengidentifikasi cacat fisik modul yang tampak secara visual maupun melalui pencitraan khusus di lapangan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis penyebab retak mikro (microcracks), snail trails, penguningan enkapsulan, dan delaminasi serta dampaknya pada keamanan.</p>
  <h4>Poin bahasan</h4>
  <p>Penguningan/pencokelatan EVA (degradasi fototermal UV memotong transmisi cahaya); delaminasi antarmuka sel-EVA-kaca (masuknya uap air menurunkan R_ins dan memicu korosi); retak mikro akibat salah injak saat pemasangan atau beban angin; jejak siput (snail trails: reaksi uap air + pasta perak di sepanjang retak mikro).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas area sel tidak aktif akibat retak mikro pada inspeksi EL umumnya ≤ 10–15% luas sel (tergantung kriteria penerimaan proyek); R_ins jatuh di bawah batas aman &lt; 40 MΩ·m² saat delaminasi parah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penanganan cacat fisik lapangan: (1) inspeksi visual setiap semester untuk mencari perubahan warna cokelat, gelembung delaminasi, dan snail trails; (2) verifikasi keparahan retak mikro dengan kamera EL dan termografi IR (bila muncul hot-spot &gt;10–15 °C di atas sel tetangga, klaim garansi); (3) ukur tahanan isolasi basah sebelum hujan memicu trip inverter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pekerja yang menginjak tengah panel saat pembersihan menyebabkan retak mikro berbentuk bintang di 4 sel. Setelah 1 tahun di iklim hujan-panas Jawa Barat, muncul garis cokelat-hitam (snail trails) sepanjang retakan. Meskipun snail trails sendiri hanya menurunkan daya ~2%, jika retakan memutus jari kontak lebih dari 20% luas sel, daerah terisolasi tersebut berubah menjadi titik panas (hot-spot) &gt;95 °C yang membakar backsheet. Latihan: Jelaskan perbedaan risiko antara snail trail ringan tanpa hot-spot dan delaminasi dekat tepi bingkai. Kunci: Snail trail ringan menurunkan daya ~2%, sedangkan delaminasi tepi merusak isolasi lembap dan memicu ground fault.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas identifikasi mekanisme cacat fisik modul; teknik pemindaian termografi drone dan EL dibahas di Bab 16D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Köntges et al., 2017 / IEA-PVPS T13) &amp; (IEC 61215, 2021); terhubung ke inspeksi O&amp;M Bab 17B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan teknisi berjalan di atas permukaan kaca modul saat pemasangan atau pembersihan untuk menghemat waktu.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Lingkungan Ekstrem: Kabut Garam (IEC 61701), Amonia (IEC 62716), dan Pasir</h3></summary>
  <p><strong>Brief:</strong> Menentukan sertifikasi tambahan wajib untuk PLTS di kawasan kepulauan pesisir, peternakan/agroindustri, dan tambang berdebu.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat keparahan uji IEC 61701 (Severity 1–6) untuk proyek PLTS pesisir dan pulau kecil Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Uji korosi kabut garam IEC 61701 (Severity 1 hingga Severity 6 — wajib Severity 5/6 untuk jarak &lt;500 m dari laut dan PLTS terapung air payau/laut); uji korosi gas amonia IEC 62716 (kawasan peternakan atau industri pupuk); uji abrasi tiupan pasir IEC 60068-2-68 (area tambang terbuka/kering).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC 61701 Severity 6: 8 siklus penyemprotan NaCl 5% + penyimpanan lembap 40 °C/93% RH (total 1.344 jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan spesifikasi sertifikasi tapak khusus: (1) ukur jarak tapak PLTS ke garis pantai atau sumber polutan industri; (2) bila jarak &lt;1–2 km dari laut, wajibkan sertifikat IEC 61701 Severity 5 atau 6 serta struktur aluminium/baja tahan karat grade SS316; (3) periksa penyegelan tepi modul double-glass (edge sealant).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah proyek PLTS hybrid 2 MWp di pulau terpencil Maluku berjarak 120 meter dari bibir pantai mengalami korosi parah pada bingkai aluminium dan konektor dalam 18 bulan karena hanya memakai modul berstandar IEC 61215 tanpa IEC 61701 Severity 6 dan memakai baut baja galvanis biasa (bukan SS316). Latihan: Sebutkan 3 sertifikasi lingkungan tambahan yang relevan untuk PLTS di dekat area tambang batubara dan pesisir Kalimantan Timur. Kunci: IEC 61701 Severity 6 (kabut garam), IEC 62716 (amonia/debu korosif), dan IEC 61215 beban mekanis/pasir.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sertifikasi ketahanan modul terhadap lingkungan agresif; desain struktur anti-korosi dibahas di Bab 14A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 61701, 2020) &amp; (IEC 62716, 2013); menjadi standar seleksi proyek pulau 3T di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh modul bersertifikat IEC 61215 otomatis tahan terhadap semprotan garam laut langsung tanpa uji IEC 61701.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Elektronika Daya PLTS: Inverter, MPPT, dan Topologi Arsitektur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah konversi daya DC ke AC, algoritma pelacakan titik daya maksimum (MPPT), pemilihan topologi inverter, serta rasio pembebanan DC/AC.</p>
  <details>
  <summary><h3>A. Prinsip Konverter DC-DC dan Algoritma MPPT (P&amp;O vs. Incremental Conductance)</h3></summary>
  <p><strong>Brief:</strong> Menguraikan bagaimana elektronika daya secara dinamis menjaga titik kerja array tetap berada di puncak kurva P-V.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja algoritma Perturb &amp; Observe (P&amp;O) dan Incremental Conductance (IncCond) serta batasan osilasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi konverter boost/buck-boost di tahap masukan inverter; algoritma Perturb &amp; Observe (P&amp;O: menggeser tegangan ΔV dan mengamati ΔP, berisiko berosilasi dan salah arah saat awan bergerak cepat); algoritma Incremental Conductance (membandingkan dI/dV dengan −I/V untuk melacak titik nol dP/dV); Global MPPT Scan untuk kurva multi-puncak saat bayangan parsial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di MPP: dP/dV = d(V·I)/dV = I + V·(dI/dV) = 0, sehingga kondisi tepat MPP adalah dI/dV = −I/V; bila dI/dV &gt; −I/V maka naikkan V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur optimasi pengaturan MPPT pada inverter: (1) aktifkan fitur Global MPPT / Shadow Management dengan interval pemindaian 10–15 menit bila tapak berpotensi bayangan; (2) pisahkan string berbeda orientasi ke kanal MPPT independen; (3) cek riwayat kurva tegangan DC harian untuk mendeteksi osilasi MPPT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada array bertegangan 650 V dan arus 12,0 A, perubahan langkah +5 V mengubah arus menjadi 11,88 A. Maka ΔI/ΔV = −0,12 / 5 = −0,024 S, sedangkan −I/V = −12,0 / 650 = −0,01846 S. Karena dI/dV (−0,024) &lt; −I/V (−0,01846), titik kerja sudah berada di sebelah kanan MPP, sehingga algoritma IncCond segera menurunkan tegangan kembali ke MPP. Latihan: Tentukan arah pergeseran tegangan yang harus diambil IncCond jika pada V = 600 V, I = 10 A, terukur ΔI/ΔV = −0,010 S. Kunci: Naikkan tegangan (+ΔV) karena dI/dV (−0,010) &gt; −I/V (−0,0167).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika dan konverter MPPT di sisi inverter on-grid maupun charge controller; perilaku kurva P-V dasar dibahas di Bab 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Esram &amp; Chapman, 2007) &amp; (Messenger &amp; Abtahi, 2017) Bab 5; menjadi dasar perancangan kanal MPPT di Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua string dengan jumlah modul berbeda atau arah kemiringan berbeda ke dalam satu kanal MPPT yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Inverter: String Inverter, Central Inverter, Microinverter, dan Power Optimizer</h3></summary>
  <p><strong>Brief:</strong> Membandingkan empat arsitektur konversi DC-AC dari skala residensial hingga pembangkit ratusan megawatt.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih topologi inverter yang paling ekonomis dan andal sesuai skala PLTS (kW hingga &gt;100 MW) dan kondisi bayangan tapak.</p>
  <h4>Poin bahasan</h4>
  <p>Microinverter (MPPT tingkat modul, AC di atap, biaya/Wp lebih tinggi, cocok untuk atap kompleks); String inverter modern (10–350 kW, multi-MPPT 2–12 kanal, 1.100–1.500 Vdc, modular &amp; mudah diganti saat rusak); Central inverter (1–5 MW/unit, 1.500 Vdc, butuh combiner box DC, biaya/Wp terendah untuk skala utilitas datar); DC Power Optimizer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat granularitas MPPT: 1 modul (microinverter/optimizer) vs 1–2 string per MPPT (string inverter) vs 100–300 string per MPPT (central inverter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan arsitektur inverter: (1) untuk PLTS utilitas &gt;20 MWp di lahan datar tanpa bayangan, bandingkan TCO central inverter vs high-power string inverter (300–350 kW); (2) untuk PLTS terapung atau berbukit dengan sudut kemiringan bervariasi, utamakan multi-MPPT string inverter; (3) perhatikan ketersediaan suku cadang dan waktu perbaikan (MTTR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTS 50 MWac di lahan berbukit dengan variasi kemiringan tanah, penggunaan 10 buah central inverter 5 MW berisiko menimbulkan rugi mismatch antar-meja sebesar ~2,5%, serta kehilangan 10% kapasitas total pembangkit jika 1 unit central inverter rusak menunggu teknisi pabrikan. Menggunakan 167 unit string inverter @300 kW dengan 6 MPPT per unit menekan mismatch &lt;0,5% dan menjaga kehilangan kapasitas saat 1 unit rusak hanya 0,6%. Latihan: Hitung jumlah string inverter 250 kWac untuk PLTS 20 MWac. Kunci: 80 unit inverter 250 kWac.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan topologi inverter; desain proteksi di combiner box central inverter dibahas di Bab 10B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE, 2025) &amp; (Kouro et al., 2015); terhubung ke tata letak gardu utilitas di Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih central inverter 3 MW untuk proyek di daerah kepulauan terpencil tanpa dukungan teknisi lokal atau stok modul IGBT cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Inverter (Puncak, Eropa, CEC) dan Kurva Efisiensi terhadap Beban &amp; Tegangan</h3></summary>
  <p><strong>Brief:</strong> Mengukur efisiensi konversi nyata inverter pada kondisi iradiasi berubah-ubah sepanjang hari.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi tertimbang Eropa (η_Euro) dan CEC dari data efisiensi parsial inverter serta memahami pengaruh tegangan DC.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa efisiensi puncak (98,6–99,0%) tidak mewakili kinerja harian; formula efisiensi Eropa (iklim berawan: bobot dominan di 20–50% beban) vs CEC (iklim cerah: bobot dominan di 50–75% beban); pergeseran efisiensi akibat tegangan string DC terhadap tegangan nominal desain inverter (V_dc,nom ~1.080 V pada sistem 1.500 V).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_Euro = 0,03·η_5% + 0,06·η_10% + 0,13·η_20% + 0,10·η_30% + 0,48·η_50% + 0,20·η_100%; η_CEC = 0,04·η_10% + 0,05·η_20% + 0,12·η_30% + 0,21·η_50% + 0,53·η_75% + 0,05·η_100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi efisiensi inverter: (1) minta kurva efisiensi pada tiga tingkat tegangan DC (V_min, V_nom, V_max); (2) hitung η_CEC untuk wilayah tropis cerah Indonesia (atau η_Euro untuk wilayah sangat berawan); (3) rancang jumlah modul per string agar V_mp array jatuh dekat V_nom inverter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu inverter 100 kW memiliki efisiensi pada beban 10%, 20%, 30%, 50%, 75%, dan 100% berturut-turut: 97,2%, 98,1%, 98,5%, 98,8%, 98,7%, dan 98,3%. Efisiensi CEC = 0,04(97,2) + 0,05(98,1) + 0,12(98,5) + 0,21(98,8) + 0,53(98,7) + 0,05(98,3) = 3,888 + 4,905 + 11,820 + 20,748 + 52,311 + 4,915 = 98,59%. Latihan: Hitung efisiensi Eropa (η_Euro) jika η_5% = 95,0% dan data lainnya sama (dan abaikan η_75% yang tidak dipakai pada formula Eropa). Kunci: 98,37% (0,03×95,0 + 0,06×97,2 + 0,13×98,1 + 0,10×98,5 + 0,48×98,8 + 0,20×98,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada efisiensi konversi inverter; efisiensi keseluruhan sistem PLTS (Performance Ratio) dibahas di Bab 12B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 61683, 1999) &amp; (SANDIA/CEC Inverter Test Protocol, 2004); menjadi dasar penentuan panjang string optimal di Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang string dengan tegangan V_mp terlalu dekat batas bawah MPPT sehingga efisiensi inverter turun 1–2% dan berisiko drop saat cuaca panas.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Pembebanan DC/AC (Inverter Loading Ratio) dan Fenomena Inverter Clipping</h3></summary>
  <p><strong>Brief:</strong> Mengoptimalkan perbandingan kapasitas panel DC (MWp) terhadap kapasitas keluaran inverter AC (MWac) untuk menurunkan LCOE.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Inverter Loading Ratio (ILR) dan mengevaluasi trade-off antara tambahan energi bahu kurva dengan rugi clipping di siang hari.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ILR = P_DC,STC / P_AC,nom (umumnya 1,15–1,35 untuk PLTS fixed-tilt dan hingga 1,40 dengan modul bifacial/degradasi); mengapa array jarang mencapai 100% STC di lapangan akibat suhu panas (60 °C) dan soiling; fenomena pemotongan daya puncak (clipping) ketika daya DC melebihi P_AC,max; pengaruh pada umur termal inverter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ILR = P_DC(MWp) / P_AC(MWac); daya AC dibatasi pada P_AC,max saat P_DC × η_inv &gt; P_AC,max.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur optimasi ILR: (1) jalankan simulasi jam-jaman (8.760 jam) pada variasi ILR 1,10, 1,20, 1,30, dan 1,40; (2) catat persentase rugi clipping tahunan (ideal &lt; 1,5–2,5% untuk fixed-tilt); (3) hitung LCOE gabungan modul+inverter+interkoneksi AC untuk menentukan ILR optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS Terapung Cirata dirancang berkapasitas 192 MWp DC dan 145 MWac AC, sehingga memiliki ILR = 192 / 145 = 1,324. Pada suhu sel siang hari 55 °C dan rugi kabel/soiling, daya DC aktual di puncak siang berkisar 80–85% dari 192 MWp (~154–163 MWdc), tepat sedikit di atas 145 MWac sehingga kapasitas trafo dan kabel AC dimanfaatkan maksimal pada pagi dan sore hari dengan clipping tahunan minimal. Latihan: Hitung ILR PLTS Terapung Karangkates yang berkapasitas 133 MWp dan 100 MWac. Kunci: 1,33.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi rasio DC/AC sisi pembangkitan; pembatasan daya reaktif dan faktor daya inverter dibahas di Bab 8E.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Good &amp; Johnson, 2016) &amp; (PLN Nusantara Renewables, 2024); terhubung langsung ke perancangan kapasitas array Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang ILR = 1,00 karena takut rugi clipping, padahal hal itu membuat kapasitas inverter dan trafo menganggur 30–40% sepanjang pagi, sore, dan tahun-tahun akhir.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Jaringan, Kualitas Daya (THD), Faktor Daya, dan Proteksi Anti-Islanding</h3></summary>
  <p><strong>Brief:</strong> Menjamin inverter on-grid menyuntikkan listrik yang sinkron, bersih harmonisa, dan aman memutus diri saat jaringan PLN padam.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan persyaratan sinkronisasi fase, batas Total Harmonic Distortion (THD &lt; 5%), serta mekanisme deteksi anti-islanding IEEE 1547 / IEC 62116.</p>
  <h4>Poin bahasan</h4>
  <p>Phase-Locked Loop (PLL) untuk sinkronisasi tegangan-frekuensi jaringan (50 Hz ± toleransi grid code); pengendalian arus harmonisa (THD arus &lt; 5% sesuai IEEE 519 / SPLN); kemampuan injeksi daya reaktif (cos φ = ±0,90 hingga ±0,95 untuk penopang tegangan jaringan); proteksi anti-islanding aktif dan pasif (pemutusan &lt; 2 detik saat grid padam).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S = √(P² + Q²); cos φ = P / S; batas THD_i &lt; 5% pada daya nominal; waktu trip anti-islanding ≤ 2,0 detik (IEC 62116 / IEEE 1547).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kepatuhan grid inverter: (1) pastikan inverter bersertifikat uji anti-islanding IEC 62116 dan kualitas daya IEC 61727 / IEEE 1547; (2) atur rentang trip frekuensi (misal 47,5–51,5 Hz) dan tegangan sesuai Grid Code PLN wilayah setempat; (3) verifikasi kapabilitas kompensasi daya reaktif (Q at night / Volt-Var mode).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inverter 100 kVA beroperasi pada jaringan 400 V dengan permintaan faktor daya cos φ = 0,95 lagging dari PLN. Maka daya aktif maksimum yang dapat disalurkan adalah P = 100 × 0,95 = 95 kW dan daya reaktif Q = √(100² − 95²) = 31,22 kVAr. Saat jalur penyulang 20 kV PLN putus akibat gangguan, algoritma pergeseran frekuensi aktif (AFD) inverter mendeteksi penyimpangan dan memutus kontaktor AC dalam 0,4 detik (&lt; batas 2 detik) demi keselamatan petugas lapangan PLN. Latihan: Hitung daya aktif P maksimum inverter 250 kVA bila diminta menyuplai daya reaktif pada cos φ = 0,90. Kunci: 225 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fitur kendali jaringan inverter; studi interkoneksi aliran daya gardu induk dibahas di Bab 14C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEEE 1547, 2018) &amp; (IEC 62116, 2014); menjadi syarat mutlak sebelum komisioning interkoneksi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode inverter off-grid biasa ke jaringan PLN tanpa fungsi anti-islanding, yang berisiko menyetrum petugas PLN saat jaringan sedang dipadamkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perancangan Konfigurasi String, Array, dan Tata Letak PLTS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan parameter listrik modul dan batasan inverter untuk menghitung jumlah modul seri-paralel yang aman, bebas bayangan antar-baris, dan siap konstruksi.</p>
  <details>
  <summary><h3>A. Perhitungan Panjang String Maksimum Berbasis V_oc,max pada Suhu Lingkungan Terendah</h3></summary>
  <p><strong>Brief:</strong> Mencegah kerusakan permanen inverter akibat lonjakan tegangan rangkaian terbuka saat pagi hari dingin.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah modul seri maksimum (N_s,max) pada sistem 1.000 Vdc dan 1.500 Vdc menggunakan suhu ambien terendah historis.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan tegangan terbuka V_oc terhadap suhu sel dingin (β_Voc negatif → suhu turun menyebabkan V_oc naik!); pemilihan suhu desain minimum lokasi T_min (misal 15 °C di dataran rendah Indonesia, atau 5 °C di pegunungan Dieng/Papua); margin keamanan terhadap tegangan maksimum inverter V_inv,max (1.000 V atau 1.500 V).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_oc(T_min) = V_oc,STC × [1 + β_Voc × (T_min − 25)]; N_s,max = floor[ V_inv,max / V_oc(T_min) ].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan batas atas modul seri: (1) cari data suhu minimum absolut lokasi (BMKG); (2) hitung V_oc(T_min) memakai koefisien β_Voc lembar data modul (dalam /°C, bernilai negatif); (3) bagi batas tegangan sistem V_inv,max dengan V_oc(T_min) dan bulatkan ke bawah (floor).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul TOPCon 580 Wp memiliki V_oc,STC = 51,60 V dan β_Voc = −0,25%/°C (−0,0025 /°C). PLTS utilitas 1.500 Vdc dibangun di dataran tinggi Bandung Selatan dengan T_min = 10 °C. Maka V_oc(10 °C) = 51,60 × [1 + (−0,0025) × (10 − 25)] = 51,60 × 1,0375 = 53,535 V. Jumlah modul seri maksimum N_s,max = floor(1.500 / 53,535) = 28 modul (V_oc,string = 1.498,98 V ≤ 1.500 V). Jika dipasang 29 modul (1.552,5 V), inverter akan rusak saat pagi cerah dingin! Latihan: Hitung N_s,max untuk sistem inverter 1.100 Vdc dengan modul yang sama pada T_min = 15 °C. Kunci: 20 modul (V_oc(15 °C) = 52,89 V → 20 × 52,89 = 1.057,8 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas batas atas keamanan tegangan string; batas bawah jendela MPPT dibahas di Bab 9B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 62548, 2016) &amp; (BSN SNI 0225:2020 / PUIL 2020) Bagian 7-712; menjadi langkah pertama perancangan elektrik array.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung N_s,max hanya dengan membagi 1.500 V oleh V_oc,STC pada 25 °C tanpa mengoreksi suhu dingin, sehingga string melebihi batas tegangan saat fajar cerah.</p>
  </details>
  <details>
  <summary><h3>B. Panjang String Minimum, Jendela Tegangan MPPT, dan Batas Arus Input Inverter</h3></summary>
  <p><strong>Brief:</strong> Menjamin string tetap berada di dalam jendela kerja MPPT saat suhu modul mencapai puncaknya di siang terik.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung N_s,min pada suhu sel tertinggi (T_cell,max = 70–75 °C) dan jumlah string paralel per kanal MPPT.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan tegangan V_mp saat sel memanas (koefisien β_Vmp sekitar −0,30% hingga −0,38%/°C); jendela tegangan penuh MPPT (misal 500–1.300 V untuk inverter 1.500 V) vs tegangan start-up; pencocokan arus hubung singkat array paralel terhadap I_sc,max dan I_mppt,max inverter (khususnya untuk modul bifacial berarus lebih tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_mp(T_cell,max) = V_mp,STC × [1 + β_Vmp × (T_cell,max − 25)]; N_s,min = ceil[ V_MPPT,min / V_mp(T_cell,max) ]; N_p,max = floor( I_MPPT,max / I_mp,modul ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan N_s,min dan N_p: (1) tetapkan T_cell,max = 70 °C (modul terpasang bebas) atau 75 °C (ventilasi terbatas); (2) hitung V_mp(T_cell,max) dan tentukan N_s,min agar V_string,mp ≥ V_MPPT,min + rugi kabel (~2%); (3) pastikan N_s berada di rentang [N_s,min, N_s,max]; (4) cek I_sc × 1,25 (atau faktor bifacial 1,15–1,20) ≤ I_sc,max MPPT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul 580 Wp memiliki V_mp,STC = 43,40 V, β_Vmp = −0,32%/°C, I_mp = 13,37 A, I_sc = 13,95 A. Inverter 300 kW memiliki rentang MPPT penuh 550–1.300 V, I_MPPT,max = 30 A, dan I_sc,max = 45 A per kanal. Pada T_cell,max = 70 °C, V_mp(70 °C) = 43,40 × [1 − 0,0032 × (70 − 25)] = 43,40 × 0,856 = 37,15 V. Maka N_s,min = ceil(550 / 37,15) = 15 modul (ditambah margin rugi kabel menjadi ≥16 modul). Karena N_s,max = 28 (Bab 9A), pilihan optimal adalah 24–26 modul/string. Untuk paralel, I_mp = 13,37 A memungkinkan 2 string per kanal MPPT (26,74 A ≤ 30 A; 2 × 13,95 = 27,9 A ≤ 45 A). Latihan: Cek kecukupan arus jika memakai 3 string paralel pada kanal MPPT tersebut. Kunci: Tidak cukup; 3 × 13,37 = 40,11 A melebihi batas I_MPPT,max = 30 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pencocokan tegangan-arus string ke MPPT; efek ILR terhadap daya total dibahas di Bab 8D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 62548, 2016) &amp; (Messenger &amp; Abtahi, 2017) Bab 6; terhubung langsung ke ukuran sekring dan kabel string Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang jumlah modul per string terlalu sedikit sehingga pada siang terik tegangan string turun di bawah V_MPPT,min dan inverter berhenti mengekspor daya.</p>
  </details>
  <details>
  <summary><h3>C. Topologi Penggabungan String: Combiner Box DC vs. String Inverter Multi-Input</h3></summary>
  <p><strong>Brief:</strong> Membandingkan pengumpulan arus DC terpusat memakai sistem pengumpulan langsung pada terminal inverter string.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema penggabungan string (combiner box) lengkap dengan pemutus beban DC dan pemantauan arus per string.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur central inverter: penggabungan 16–24 string paralel di dalam DC Combiner Box (komponen: sekring gPV kutub positif &amp; negatif, DC load break switch, SPD Tipe 1/2, CT/Hall sensor pemantau arus string) lalu disalurkan via kabel utama berpenampang besar (95–240 mm²); arsitektur string inverter modern (input MC4 langsung tanpa combiner box eksternal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_subarray = N_string_combiner × I_sc,STC; rating DC switch ≥ 1,25 × I_subarray pada 1.500 Vdc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain combiner box DC: (1) tentukan jumlah string per combiner (misal 16–24 string) untuk menyeimbangkan rugi kabel string vs kabel utama DC; (2) tempatkan combiner box di dekat titik berat beban kelompok meja modul; (3) sediakan port komunikasi RS485/Modbus untuk pemantauan arus tiap string.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok sub-array 3,2 MWdc dengan central inverter, setiap combiner box menggabungkan 20 string paralel (masing-masing I_sc = 13,95 A). Arus hubung singkat total keluar dari satu combiner box adalah I_sc,total = 20 × 13,95 = 279 A. Sesuai faktor keamanan 1,25 × I_sc, sakelar pemutus DC (DC isolator) di dalam combiner box wajib berating minimal 1,25 × 279 = 348,75 A (pilih standar 400 A / 1.500 Vdc). Latihan: Hitung jumlah combiner box 20-string yang dibutuhkan untuk blok sub-array 3,2 MWdc jika satu string berkapasitas 14,5 kWp. Kunci: 12 combiner box (221 string / 20 = 11,03 → 12 unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur pengumpulan DC; spesifikasi detail sekring gPV dan SPD dibahas pada Bab 10B dan 10C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (BSN SNI 0225:2020 / PUIL 2020) Bagian 7-712 &amp; (IEC 62548, 2016); terhubung ke desain pengkabelan Bab 10A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang DC combiner box di tempat terbuka tanpa pelindung naungan matahari, sehingga suhu internal melebihi 70 °C dan memicu derating termal sekring serta pemutus DC.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Jarak Antar-Baris Bebas Bayangan (Inter-Row Shading) dan GCR</h3></summary>
  <p><strong>Brief:</strong> Menentukan jarak antar-meja panel agar baris depan tidak membayangi baris belakang saat matahari bersudut rendah.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak antar-baris minimum (pitch) dan Ground Coverage Ratio (GCR) untuk lintang lokasi Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi proyeksi tinggi modul H = L_modul × sin(β); sudut ketinggian matahari kritis (biasanya pukul 09.00–15.00 pada hari solstis 21 Juni dan 21 Desember di ekuator); perhitungan jarak bayangan D_bayangan dan pitch P_baris; rasio cakupan lahan GCR = L_modul / P_baris (umumnya 0,45–0,65 di Indonesia).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D_bayangan = H × [cos(γ_s − γ_p) / tan(α_s)]; P_baris = L_modul × cos(β) + D_bayangan; GCR = L_modul / P_baris; dengan γ_s = azimut matahari (°), γ_p = azimut permukaan panel (°), α_s = ketinggian matahari (°), dan β = sudut kemiringan modul (°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan pitch baris array: (1) tetapkan sudut ketinggian matahari rancangan pada pukul 09.00 dan 15.00 saat solstis terburuk (umumnya α_s ≈ 30°–35° di Indonesia); (2) hitung tinggi proyeksi vertikal meja modul H; (3) hitung D_bayangan dan P_baris; (4) cek kesesuaian GCR terhadap target kapasitas lahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meja modul 2-portrait (tinggi miring L = 4,60 m) dipasang pada kemiringan β = 12° (H = 4,60 × sin 12° = 0,956 m, proyeksi horizontal = 4,60 × cos 12° = 4,499 m). Agar bebas bayangan penuh pada pukul 09.00 dan 15.00 dengan sudut matahari efektif α_s = 32° tegak lurus baris, jarak bayangan D = 0,956 / tan(32°) = 1,530 m. Maka pitch P_baris = 4,499 + 1,530 = 6,03 m, menghasilkan GCR = 4,60 / 6,03 = 0,763 (tinggi karena di ekuator kemiringan kecil). Latihan: Hitung pitch dan GCR jika sudut kemiringan dinaikkan menjadi β = 20°. Kunci: H = 1,573 m, proyeksi = 4,323 m, D = 2,518 m, pitch = 6,84 m, GCR = 0,673.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada geometri bayangan antar-baris tetap; strategi backtracking pada pelacak sumbu tunggal dibahas di Bab 14B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Duffie &amp; Beckman, 2020) Bab 1 &amp; (Masters, 2013) Bab 5; menjadi input geometri 3D pada simulasi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merapatkan jarak antar-baris terlalu dekat (GCR &gt; 0,85) demi mengejar MWp tinggi di atas kertas, yang justru memicu bayangan pagi/sore dan menyulitkan jalan akses pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Tata Letak Modul (Portrait vs. Landscape), Jalan Akses, dan Zonasi Tapak</h3></summary>
  <p><strong>Brief:</strong> Mengatur tata letak fisik meja modul terhadap arah datang bayangan, jalur kabel, serta akses pembersihan dan pemadam kebakaran.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orientasi modul portrait atau landscape berdasarkan orientasi dioda bypass serta merancang jalan akses O&amp;M.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi sub-string dioda bypass memanjang di sisi panjang modul: pada bayangan baris bawah (inter-row shading), tata letak landscape memotong satu sub-string per waktu (kehilangan 1/3 daya), sedangkan portrait memotong ketiga sub-string sekaligus (kehilangan 100% daya baris bawah); jalan akses primer (lebar 4–6 m untuk truk) dan jalur servis antar-blok (1,0–1,5 m).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar koridor pembersihan &amp; ventilasi minimum ≥ 0,8–1,2 m; batas panjang blok pengaman kebakaran sesuai standar lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan tata letak blok PLTS: (1) pilih orientasi landscape bila jarak baris sangat rapat dan rawan bayangan tepi bawah, atau 2P (2-portrait) dengan jarak bebas bayangan memadai untuk efisiensi baja penyangga; (2) sisakan jalan akses kendaraan pemeliharaan dan tangki air pembersih; (3) kelompokkan inverter di pusat blok untuk meminimalkan panjang kabel DC/AC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lahan sempit berpagar tinggi di sisi selatan, pemasangan modul 2-row landscape memungkinkan ketika bayangan pagar setinggi 30 cm jatuh di tepi bawah baris paling bawah, hanya 1 dari 3 kelompok dioda bypass pada baris bawah yang terdampak, sehingga modul masih menghasilkan 67% daya (vs 0% bila dipasang portrait penuh). Latihan: Rancang pembagian blok 4 × 2,5 MWp untuk PLTS 10 MWp lengkap dengan jalan akses 4 m dan posisi gardu inverter. Kunci: 4 blok simetris 2,5 MWp dipisah jalan akses 4 m melintang dengan inverter terpusat di persimpangan tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata letak array fisik; pekerjaan tanah, drainase, dan sipil tapak PLTS darat dibahas pada Bab 14A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Wenham et al., 2012) Bab 8 &amp; (IFC, 2015) Utility-Scale Solar Guide; menjembatani tata letak ke desain kabel dan proteksi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup seluruh lahan dengan meja panel tanpa menyisakan koridor jalan akses kendaraan pembersih atau area kerja pengangkatan trafo.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Kabel, Proteksi Arus Lebih, Surja Petir, dan Pembumian (PUIL 2020)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci kaidah keselamatan ketenagalistrikan PLTS berdasarkan PUIL 2020 (SNI 0225:2020) Bagian 7-712 dan standar IEC terkait proteksi DC, AC, serta petir.</p>
  <details>
  <summary><h3>A. Pemilihan Kabel Surya (EN 50618 / PV1-F) dan Perhitungan Jatuh Tegangan DC/AC</h3></summary>
  <p><strong>Brief:</strong> Menjamin kabel surya tahan terhadap radiasi UV, suhu atap/lapangan ekstrem, dan memiliki rugi tegangan serta daya minimal.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas penampang kabel DC string dan utama agar jatuh tegangan terjaga di bawah batas 1,5–2,0%.</p>
  <h4>Poin bahasan</h4>
  <p>Kabel khusus fotovoltaik EN 50618 / IEC 62930 (insulasi XLPO bebas halogen, tahan UV, suhu konduktor hingga 90–120 °C, rating 1.500 Vdc); faktor koreksi kapasitas hantar arus (KHA) akibat suhu ambien tinggi (40–50 °C) dan pengelompokan kabel (grouping); batas jatuh tegangan rancangan: sisi DC ≤1,5% dan sisi AC ≤1,5–2,0%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV_DC = (2 × L × I_mp × ρ) / A_kabel; %ΔV = (ΔV_DC / V_mp) × 100%; ρ_Cu(70 °C) ≈ 0,021 Ω·mm²/m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan ukuran kabel DC string: (1) hitung KHA wajib ≥ 1,25 × I_sc dibagi faktor koreksi suhu &amp; grouping; (2) hitung luas penampang minimum untuk memenuhi %ΔV ≤ 1,5% pada panjang rute pulang-pergi terpanjang; (3) pilih ukuran terbesar di antara syarat KHA dan jatuh tegangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu string (V_mp = 1.040 V, I_mp = 13,4 A, I_sc = 14,0 A) dihubungkan ke inverter berjarak L = 120 m (panjang jalur kabel 1 arah = 120 m, pulang-pergi = 240 m). Jika memakai kabel tembaga 4 mm² (ρ = 0,021 Ω·mm²/m), ΔV = (2 × 120 × 13,4 × 0,021) / 4 = 16,88 V, atau %ΔV = (16,88 / 1.040) × 100% = 1,62% (sedikit di atas target 1,5%). Dengan menaikkan kabel ke 6 mm², ΔV turun menjadi 11,26 V (1,08%) dan rugi daya turun dari 226 W menjadi 151 W per string. Latihan: Hitung jatuh tegangan kabel AC 3-fasa untuk jarak 80 m pada arus 150 A menggunakan tembaga 95 mm². Kunci: 4,59 V (√3 × 80 × 150 × 0,021 / 95; dengan asumsi faktor daya cos φ = 1 dan reaktansi kabel diabaikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perancangan penampang dan tipe kabel DC/AC PLTS; metode penarikan kabel dalam parit/tray dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (BSN SNI 0225:2020 / PUIL 2020) Bagian 5-52 &amp; 7-712 serta (EN 50618, 2014); menjadi dasar pengamanan arus lebih Bab 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kabel NYY atau NYM bangunan biasa untuk perkabelan string di luar ruangan yang terpapar sinar matahari langsung, sehingga jaket kabel pecah dalam 2–3 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Arus Lebih String (Sekring gPV), Dioda Pemblokir, dan Pemutus DC</h3></summary>
  <p><strong>Brief:</strong> Melindungi modul dan kabel dari arus balik (backfeed) ketika terjadi hubung singkat pada salah satu string paralel.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan sekring string gPV wajib dipasang dan menghitung rating arus serta tegangannya sesuai IEC 60269-6.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan arus balik string (jika N_p ≤ 2 string paralel pada satu MPPT tanpa sumber lain, arus balik maksimum ≤ 1 × I_sc sehingga tidak melampaui daya tahan arus balik modul I_mod,reverse; jika N_p ≥ 3 string paralel, wajib pasang sekring gPV pada KEDUA kutub + dan − untuk sistem tidak dibumikan); rating sekring I_n antara 1,56 × I_sc dan I_mod,reverse.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu sekring: (N_p − 1) × 1,25 × I_sc &gt; I_mod,reverse; rentang rating sekring gPV: 1,56 × I_sc ≤ I_n ≤ I_fuse_max_modul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan proteksi arus lebih DC: (1) cek jumlah string paralel per MPPT/bus; (2) bila N_p ≥ 3, wajibkan pemegang sekring gPV 1.500 Vdc di kedua kutub (atau di combiner box); (3) pilih I_n standar (misal 20 A atau 25 A) yang aman dari gangguan trip termal pada suhu 60 °C; (4) pasang pemutus beban DC (DC disconnect) yang dapat diakses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul 580 Wp memiliki I_sc = 13,95 A dan batas arus balik maksimum (Max Series Fuse Rating) pada lembar data = 25 A. Pada combiner box dengan 16 string paralel (N_p = 16), arus balik saat 1 string hubung singkat mencapai 15 × 13,95 = 209 A (jauh melampaui 25 A!). Batas minimum sekring = 1,56 × 13,95 = 21,76 A (atau 1,4 × dengan koreksi termal), sehingga dipilih sekring gPV standar 25 A / 1.500 Vdc di kutub positif dan negatif setiap string. Latihan: Apakah sekring string wajib dipasang jika satu MPPT hanya menerima 2 string paralel? Kunci: Tidak wajib karena arus balik dari 1 string tetangga (1 × I_sc) masih di bawah Max Series Fuse Rating modul.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada proteksi arus lebih DC dan isolator array; proteksi sisi tegangan menengah AC dibahas di Bab 14C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 60269-6, 2010) &amp; (BSN SNI 0225:2020 / PUIL 2020) Bagian 7-712; melengkapi desain combiner box Bab 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai MCB AC biasa pada rangkaian DC 1.000–1.500 V; MCB AC tidak memiliki ruang pemadam busur api DC yang memadai sehingga dapat meledak saat memutus arus gangguan.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Surja Petir (SPD Tipe 1 &amp; 2) Sisi DC/AC dan Perlindungan Petir Eksternal</h3></summary>
  <p><strong>Brief:</strong> Melindungi perangkat elektronika daya mahal dari sambaran petir langsung maupun induksi tegangan lebih transien di Indonesia yang berhari guruh tinggi.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan penempatan SPD Tipe 1/Tipe 2 sisi DC dan AC serta jarak pemisahan aman sistem penangkal petir eksternal (LPS).</p>
  <h4>Poin bahasan</h4>
  <p>Tingginya kerapatan sambaran petir di Indonesia (&gt;100–200 hari guruh/tahun); perbedaan SPD Tipe 1 (arus impuls 10/350 µs untuk bangunan/tapak dengan LPS eksternal atau jarak kabel &gt;10 m) vs SPD Tipe 2 (arus gelombang 8/20 µs untuk surja induksi); mode proteksi Y/V pada DC (L+ ke PE, L− ke PE, L+ ke L−); jarak pemisahan (separation distance) LPS eksternal agar tidak terjadi flashover.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U_cpv ≥ 1,2 × V_oc,max (untuk sistem 1.500 Vdc, pilih SPD dengan U_cpv = 1.500 Vdc); tingkat proteksi tegangan U_p &lt; 0,8 × U_imp_inverter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain proteksi petir PLTS: (1) lakukan penilaian risiko petir IEC 62305-2; (2) bila tapak memakai tiang penangkal petir eksternal (air terminal), jaga jarak pemisahan s sesuai IEC 62305-3 dan hindari bayangan tiang jatuh ke panel; (3) pasang SPD DC di combiner box dan di masukan inverter (bila jarak kabel &gt; 10 m) serta SPD AC di panel distribusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu PLTS 1 MWp di Bogor (hari guruh tinggi) dengan panjang rute kabel DC 85 m dari blok modul ke ruang inverter 1.500 Vdc. Karena jarak &gt; 10 m, dipasang dua set SPD Tipe 1+2 berating U_cpv = 1.500 Vdc (I_n = 20 kA, I_imp = 6,25 kA, U_p ≤ 4,5 kV): satu set di dalam setiap combiner box lapangan dan satu set tepat di terminal masuk DC inverter, terhubung ke bus pembumian dengan kabel PE sependek mungkin (&lt;0,5 m). Latihan: Mengapa kabel penghubung SPD ke terminal pembumian tidak boleh ditekuk tajam atau terlalu panjang? Kunci: Induktansi kabel panjang/tekukan tajam menaikkan tegangan sisa (U_res) ke inverter saat lonjakan petir.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada proteksi surja dan petir instalasi PLTS sesuai IEC 62305 &amp; PUIL 2020; sistem pembumian dibahas khusus di Bab 10D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (BSN SNI 0225:2020 / PUIL 2020) Bagian 4-44 &amp; 7-712 serta (IEC 62305-3, 2010); terhubung ke sistem pembumian Bab 10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tiang penangkal petir tepat di sisi selatan/utara deretan panel tanpa menghitung bayangan harian yang menyebabkan hot-spot permanen.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pembumian (Grounding), Ikatan Ekipotensial, dan Pengurangan Loop Induksi</h3></summary>
  <p><strong>Brief:</strong> Menjamin keselamatan sentuh manusia, mencegah tegangan langkah, dan meminimalkan tegangan induksi magnetik dari sambaran petir.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang jaringan pembumian (earthing grid) bingkai modul, struktur penyangga, dan teknik perutean kabel bebas loop induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pembumian fungsional (inverter transformerless biasanya mengambang/IT di sisi DC dengan pemantauan isolasi IMD) vs pembumian protektif (ikatan ekipotensial seluruh bingkai modul aluminium dan meja baja ke elektroda bumi); penggunaan ring washer bergerigi (star washer/grounding lug tembaga-baja tahan karat) untuk menembus lapisan anodisasi; teknik perutean kabel + dan − berdampingan untuk meminimalkan luas loop.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_induksi = M × (dI/dt) ∝ A_loop; target tahanan pembumian protektif umum PUIL/PLN &lt; 1–5 Ω (sesuai syarat tapak/gardu); luas loop kabel harus sekecil mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelaksanaan pembumian array PLTS: (1) hubungkan setiap bingkai modul ke rel/struktur dengan grounding lug bimetal (hindari kontak langsung tembaga-aluminium yang memicu korosi galvanik!); (2) ikat seluruh meja baja ke grid pembumian tembaga; (3) rutekan kabel string positif dan negatif dalam jalur tray yang sama (bukan terpisah di ujung kiri-kanan baris).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi mengikat kabel konduktor tembaga telanjang langsung ke bingkai aluminium modul dengan sekrup biasa. Dalam 1 tahun terkena hujan, korosi galvanik antara Cu dan Al melarutkan aluminium di sekitar lubang baut sehingga sambungan grounding terputus (resistansi naik &gt;100 Ω). Menggunakan grounding lug berlapis timah/baja tahan karat (SS304/316) memutus sel galvanik tersebut. Latihan: Jelaskan mengapa perutean kabel pulang-pergi string membentuk loop besar dapat merusak inverter saat terjadi sambaran petir berjarak 200 m. Kunci: Loop besar menangkap fluks magnetik petir (induksi L·dI/dt) sehingga menimbulkan tegangan kejut tinggi di inverter.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sistem pembumian sisi DC dan array PLTS; sistem pentanahan gardu tegangan menengah dibahas di Bab 14C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (BSN SNI 0225:2020 / PUIL 2020) Bagian 5-54 &amp; 7-712 serta (IEC 62548, 2016); terhubung ke uji kontinuitas Bab 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel tembaga langsung pada bingkai aluminium tanpa konektor bimetal atau washer anti-anodisasi.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Gangguan Tanah (GFDI), Busur Api DC (AFCI), dan Kepatuhan SLO PUIL 2020</h3></summary>
  <p><strong>Brief:</strong> Mengatasi bahaya khas arus searah yang tidak memiliki titik potong nol (zero-crossing) sehingga mudah memicu busur api berkepanjangan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja Insulation Monitoring Device (IMD), Arc Fault Circuit Interrupter (AFCI), serta syarat verifikasi Sertifikat Laik Operasi (SLO).</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa busur api DC (300–1.500 Vdc) jauh lebih sulit padam dibanding busur api AC 50 Hz; fungsi IMD/RCMU pada inverter untuk memantau tahanan isolasi DC terhadap tanah sebelum menyalakan relai; teknologi AFCI (mendeteksi derau frekuensi tinggi 10–100 kHz akibat sambungan kendur/putus dan mematikan inverter); verifikasi kepatuhan SNI 0225:2020 untuk penerbitan SLO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang trip IMD pada inverter modern ≈ 100–500 kΩ (tergantung kapasitas inverter); batas pemutusan AFCI UL 1699B / IEC 63027 ≤ 2,5 detik atau energi busur &lt; 750 J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengamanan operasi dan kesiapan SLO: (1) pastikan inverter memiliki IMD dan AFCI terintegrasi yang aktif; (2) pasang pelabelan bahaya tegangan ganda DC-AC sesuai PUIL 2020 Bagian 7-712 di setiap combiner box, tray kabel, dan panel MDP; (3) siapkan gambar as-built dan hasil uji untuk inspeksi Lembaga Inspeksi Teknik (LIT) penerbit SLO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat hujan lebat pagi hari, salah satu konektor MC4 yang terendam genangan air di parit mengalami kebocoran isolasi sehingga tahanan DC-ke-tanah turun menjadi 45 kΩ (di bawah ambang IMD inverter 150 kΩ). Inverter langsung memblokir koneksi ke jaringan dan menampilkan kode alarm Isolation Fault sebelum terjadi arus hubung singkat ke tanah. Latihan: Sebutkan tiga dokumen/label wajib PUIL 2020 yang diperiksa inspektur SLO pada sistem PLTS. Kunci: Diagram satu garis (SLD), label peringatan DC bertegangan di siang hari, dan hasil uji tahanan isolasi/pembumian.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas proteksi aktif elektronik dan kesiapan regulasi SLO PUIL 2020; rincian protokol pengujian komisioning lapangan dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (BSN SNI 0225:2020 / PUIL 2020) Bagian 6 &amp; 7-712, (Permen ESDM No. 7/2021), serta (IEC 63027, 2023); menutup desain proteksi sebelum pemodelan energi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan atau menaikkan ambang alarm Isolation Fault secara paksa hanya agar inverter mau menyala saat musim hujan tanpa mencari titik kabel yang bocor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemodelan Iradiasi, Simulasi Produksi Energi (PVsyst/SAM), dan Ketidakpastian P50/P90</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alur simulasi produksi energi PLTS menggunakan data TMY, model transposisi iradiasi ke bidang miring, rantai rugi-rugi sistem, sehingga analisis probabilistik P50/P90 untuk bankabilitas proyek di Indonesia.</p>
  <details>
  <summary><h3>A. Penyusunan Data Iklim TMY, Data Satelit, dan Validasi Pengukuran Tanah</h3></summary>
  <p><strong>Brief:</strong> Menyiapkan basis data meteorologi per jam yang akurat sebagai masukan utama simulasi energi PLTS.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun berkas cuaca Typical Meteorological Year (TMY) dan mengkalibrasi data satelit dengan stasiun piranometer lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan data GHI satelit (Solargis, NASA POWER, NSRDB) dengan stasiun tanah BMKG, metode seleksi bulan representatif Sandia untuk TMY, koreksi bias situs (site adaptation), serta resolusi waktu 15–60 menit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GHI_sat = iradiasi satelit (kWh/m²); GHI_ground = pengukuran piranometer (kWh/m²); MBE = Mean Bias Error (%); RMSE = Root Mean Square Error (%); TMY = tahun meteorologi tipikal 8.760 jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung MBE = [Σ(GHI_sat − GHI_ground) / ΣGHI_ground] × 100%; terapkan regresi linear atau quantile mapping untuk menyesuaikan seri waktu satelit jangka panjang (≥10 tahun) terhadap data pengukuran kampanye lapangan ≥12 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kampanye piranometer 1 tahun di Kupang mengukur GHI 2.140 kWh/m²/tahun sementara satelit mentah mencatat 2.225 kWh/m²/tahun (MBE = +3,97%); setelah site adaptation dengan korelasi R² = 0,94, seri 15 tahun terkoreksi menjadi 2.148 kWh/m²/tahun. Latihan: Jika GHI_sat = 2.050 kWh/m² dan GHI_ground = 1.980 kWh/m², hitung MBE (%). Kunci: +3,54%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas persiapan data meteorologi untuk simulasi PLTS; instrumentasi piranometer dan kalibrasi sensor lapangan dibahas terpisah pada Bab 12A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Sengupta et al., 2021) dan (Duffie &amp; Beckman, 2020); menjadi masukan langsung bagi transposisi bidang miring pada Bab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data cuaca tunggal 1 tahun tertentu tanpa mengecek apakah tahun tersebut mengalami El Niño ekstrem yang menggelembungkan proyeksi iradiasi Indonesia hingga 8%.</p>
  </details>
  <details>
  <summary><h3>B. Model Dekomposisi (Erbs/Dirint) dan Transposisi Bidang Miring (Perez/Hay)</h3></summary>
  <p><strong>Brief:</strong> Mengubah data GHI horizontal menjadi iradiasi efektif pada bidang miring panel (POA).</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen langsung dan difus dari GHI serta mentransposisikannya ke Plane of Array (POA).</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi GHI menjadi DNI dan DHI menggunakan model Erbs dan DIRINT, model langit isotropik Liu-Jordan vs anisotropik Hay-Davies dan Perez 1990, serta kontribusi pantulan albedo tanah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_t = indeks kejernihan (GHI/GHI_0); G_POA = iradiasi bidang miring (W/m²); B_t, D_t, R_t = komponen beam, difus, dan pantulan tanah (W/m²); ρ_g = albedo permukaan (0,20 rumput; 0,30 pasir).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung k_t terlebih dahulu; tentukan fraksi difus k_d = DHI/GHI (mis. Erbs untuk 0,22 &lt; k_t ≤ 0,80: k_d = 0,9511 − 0,1604k_t + 4,388k_t² − 16,638k_t³ + 12,336k_t⁴); kemudian hitung G_POA = B_n·cos(θ) + DHI·F_sky + GHI·ρ_g·(1 − cos β)/2 menggunakan koefisien kecerahan cakrawala F_1 dan F_2 Perez.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di Kalimantan Tengah dengan GHI 5,0 kWh/m²/hari dan fraksi difus tinggi (k_d = 0,48 akibat tutupan awan tropis), model Perez menghasilkan G_POA pada β = 10° sebesar 5,08 kWh/m²/hari, sedangkan model isotropik sederhana meremehkannya sebesar 2,4%. Latihan: Hitung komponen pantulan tanah R_t jika GHI = 800 W/m², ρ_g = 0,20, dan β = 15°. Kunci: 2,73 W/m².</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemodelan transposisi iradiasi POA; efek optik kaca anti-refleksi dan sudut datang (IAM) dijelaskan pada Bab 11C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Perez et al., 1990) dan (Duffie &amp; Beckman, 2020); melengkapi analisis geometri matahari pada Bab 1A–1B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan albedo default 0,20 untuk PLTS terapung di atas air waduk yang memiliki albedo efektif 0,06–0,08, sehingga memunculkan bias positif pada sisi belakang modul bifasial.</p>
  </details>
  <details>
  <summary><h3>C. Rantai Rugi-Rugi Simulasi: IAM, Soiling, Termal, Mismatch, dan Clipping Inverter</h3></summary>
  <p><strong>Brief:</strong> Memetakan penurunan energi bertahap dari iradiasi POA hingga keluaran AC di titik sambung.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi setiap tahapan rugi-rugi sistem pada perangkat lunak PVsyst dan SAM.</p>
  <h4>Poin bahasan</h4>
  <p>Incidence Angle Modifier (IAM) ASHRAE dan Fresnel, rugi-rugi soiling musiman, model termal Faiman/Sandia untuk suhu sel, rugi-rugi kabel DC/AC, ketidakcocokan modul (mismatch), degradasi LID/PID tahun pertama, serta pemotongan daya (clipping) akibat rasio DC/AC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U_c, U_v = koefisien transfer panas Faiman (W/m²·K); b_0 = parameter IAM ASHRAE (~0,05); ILR = Inverter Loading Ratio (P_DC,STC / P_AC,nom); L_clip = rugi-rugi clipping (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suhu sel T_c = T_a + G_POA·(1 − η_m) / (U_c + U_v·v_w); evaluasi efisiensi relatif IAM = 1 − b_0·(1/cos θ − 1); hitung faktor rugi-rugi gabungan η_sys = Π(1 − L_i) secara berurutan dari energi array nominal hingga keluaran AC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 10 MWp / 8 MWac (ILR = 1,25) di Lombok dengan U_c = 25 W/m²·K, soiling rata-rata 2,5% (musim kemarau 4%, hujan 1%), rugi kabel DC 1,2%, dan clipping inverter 0,8% mencatat Performance Ratio simulasi tahun pertama sebesar 81,4%. Latihan: Hitung suhu sel T_c jika T_a = 30 °C, G_POA = 900 W/m², η_m = 22%, U_c = 25, U_v = 0. Kunci: 58,1 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemodelan rugi-rugi dalam simulasi PVsyst/SAM; prosedur pembersihan soiling di lapangan dibahas pada Bab 17B.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (PVsyst SA, 2024) dan (NREL SAM, 2023); terhubung dengan analisis suhu modul pada Bab 3C dan inverter pada Bab 8C–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai rugi-rugi default PVsyst tanpa menyesuaikan koefisien termal U_c untuk pemasangan atap atau terapung yang memiliki sirkulasi angin berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Array Bifasial dan Pelacak Surya Sumbu Tunggal (1P/2P)</h3></summary>
  <p><strong>Brief:</strong> Memodelkan perolehan energi tambahan dari sisi belakang modul bifasial dan algoritma pelacakan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimulasikan PLTS bifasial dengan view factor atau ray tracing serta mengatur backtracking pelacak surya.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor bifasialitas (φ_bi = 70–85%), model view factor 2D vs ray tracing 3D, pengaruh ketinggian hub (ground clearance), rasio cakupan tanah (GCR), shading struktur penyangga belakang, dan algoritma backtracking pada medan miring.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BG = Bifacial Gain (%); GCR = Ground Coverage Ratio; H_hub = tinggi poros pelacak (m); φ_bi = rasio efisiensi belakang/depan; θ_track = sudut putar pelacak (±55° hingga ±60°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung iradiasi total efektif G_eff = G_POA,depan + φ_bi·G_POA,belakang·(1 − L_shad,belakang); terapkan sudut backtracking θ_bt ketika sudut bayangan baris berdekatan melebihi jarak antar-baris pada GCR tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS utilitas 50 MWp di Kupang menggunakan modul TOPCon bifasial (φ_bi = 80%) pada pelacak 1P dengan GCR = 0,35, H_hub = 1,5 m, dan albedo tanah kapur ρ_g = 0,28 menghasilkan BG sebesar 8,6% dan kenaikan yield 17,4% dibanding struktur tetap. Latihan: Dengan G_depan = 900 W/m², G_belakang = 120 W/m², φ_bi = 0,80, dan L_shad = 10%, hitung G_eff. Kunci: 986,4 W/m².</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas simulasi energi bifasial dan tracker; spesifikasi mekanis pondasi tracker dan sistem kontrol sipil dibahas pada Bab 14B.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Pelaez et al., 2019) dan (IEC TS 60904-1-2, 2019); melanjutkan konsep modul bifasial pada Bab 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan Bifacial Gain seragam 15% tanpa memperhitungkan faktor bayangan struktur (structure shading) dan ketidakseragaman iradiasi belakang (rear mismatch).</p>
  </details>
  <details>
  <summary><h3>E. Analisis Ketidakpastian Statistik dan Perhitungan P50, P75, P90, serta P99</h3></summary>
  <p><strong>Brief:</strong> Mengukur risiko variasi produksi energi tahunan untuk keperluan pembiayaan bank (bankability).</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan sumber ketidakpastian independen untuk menghasilkan estimasi produksi energi P50, P75, dan P90.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber ketidakpastian (variabilitas iklim antar-tahun σ_interannual, ketidakpastian data GHI σ_resource, model transposisi σ_model, degradasi, dan ketersediaan), kombinasi kuadratik akar (RSS), serta distribusi normal untuk nilai P_x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P50 = produksi energi median (MWh/tahun); σ_tot = ketidakpastian gabungan (%); z_90 = 1,282 (skor-z satu sisi untuk 90%); z_99 = 2,326; N = periode evaluasi (1 tahun vs 10 tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketidakpastian gabungan σ_tot = √(σ_GHI² + σ_inter²/N + σ_model² + σ_degrad²); tentukan nilai probabilistik P_x = P50 × (1 − z_x · σ_tot).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek PLTS 20 MWp di Bali memiliki P50 = 32.400 MWh/tahun, σ_GHI = 3,5%, σ_inter = 4,0% (1 tahun), dan σ_model = 2,5%, sehingga σ_tot (1-tahun) = √(3,5² + 4,0² + 2,5²) = 5,87%; maka P90 (1-tahun) = 32.400 × (1 − 1,282 × 0,0587) = 29.961 MWh/tahun. Latihan: Jika P50 = 20.000 MWh dan σ_tot = 5,0%, hitung P90 (z = 1,282). Kunci: 18.718 MWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas analisis ketidakpastian statistik hasil simulasi energi; struktur pembiayaan utang berbasis DSCR dan P90 dibahas pada Bab 18D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (DNV GL, 2020) dan (IEC 61724-1, 2017); menjadi dasar penentuan angka produksi energi tahunan pada perjanjian PPA.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai P90 untuk rata-rata 10 tahun pada perhitungan rasio cakupan utang tahunan (DSCR) yang seharusnya memakai P90 basis 1 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Evaluasi Kinerja PLTS Berbasis IEC 61724-1: Yield, Performance Ratio, dan CUF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kerangka pemantauan dan evaluasi performa operasional PLTS menggunakan standar IEC 61724-1, mencakup instrumentasi sensor, perhitungan yield dan PR terkoreksi suhu, sehingga analisis ketersediaan pembangkit.</p>
  <details>
  <summary><h3>A. Kelas Sistem Pemantauan (Class A, B, C) dan Kalibrasi Sensor IEC 61724-1</h3></summary>
  <p><strong>Brief:</strong> Menentukan spesifikasi sensor iradiasi, suhu, dan daya listrik sesuai tingkat akurasi proyek.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kelas sistem pemantauan dan tata letak sensor menurut standar IEC 61724-1.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi pemantauan Class A (akurasi tinggi untuk skala utilitas ≥5 MW), Class B (komersial), dan Class C (dasar), piranometer thermopile ISO 9060 Class A vs sel referensi PV, sensor suhu modul PT100/PT1000, serta interval pencatatan 1 menit dan 15 menit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_irr = ketidakpastian piranometer (±2% harian untuk ISO 9060 Class A); ΔT_mod = toleransi sensor suhu (±1 °C); t_samp = interval sampling (≤3 detik untuk Class A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jumlah minimal sensor POA dan GHI berdasarkan kapasitas terpasang (mis. ≥2 piranometer POA untuk &gt;40 MW); tempatkan sensor suhu di bagian belakang sel tengah modul yang representatif menggunakan perekat konduktif termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 40 MWp dengan sistem Class A dengan 2 stasiun cuaca (2 piranometer POA Class A berketidakpastian ±2%, 6 sensor PT1000 berakurasi ±0,5 °C, dan pencatatan Δt = 15 menit = 96 data/hari). Latihan: Berapa jumlah titik data per hari jika interval pencatatan diubah menjadi 5 menit? Kunci: 288 data/hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas standar perangkat keras pemantauan dan akurasi pengukuran IEC 61724-1; pengujian komisioning awal menggunakan alat portabel dibahas pada Bab 16C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (IEC 61724-1, 2017) dan (ISO 9060, 2018); menjadi prasyarat keabsahan data untuk menghitung Performance Ratio pada Bab 12B–12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor suhu modul pada bingkai aluminium atau kotak sambung (junction box) alih-alih tepat di belakang sel aktif, menyebabkan kesalahan baca hingga 4–6 °C.</p>
  </details>
  <details>
  <summary><h3>B. Reference Yield (Y_r), Array Yield (Y_a), dan Final Yield (Y_f)</h3></summary>
  <p><strong>Brief:</strong> Mengukur produktivitas energi spesifik per kWp kapasitas terpasang untuk membandingkan PLTS lintas skala.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Y_r, Y_a, dan Y_f serta mengidentifikasi capture losses dan system losses.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Reference Yield (jam ekuivalen 1.000 W/m²), Array Yield (energi DC/P_STC), Final Yield (energi AC/P_STC), Array Capture Losses (L_c = Y_r − Y_a), dan Balance of System Losses (L_s = Y_a − Y_f).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y_r = H_POA / G_STC (kWh/kWp atau jam); Y_a = E_DC / P_STC (kWh/kWp); Y_f = E_AC / P_STC (kWh/kWp); L_c = rugi tangkap array; L_s = rugi inverter dan kabel AC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Y_r = (Σ G_POA · Δt) / 1.000; hitung Y_f = E_AC / P_0; pisahkan total rugi L_tot = Y_r − Y_f menjadi L_c (termal, soiling, shading, DC) dan L_s (efisiensi inverter, transformator, kabel AC).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 1 hari di Kupang, sebuah blok 1.000 kWp menerima H_POA = 6,10 kWh/m² (Y_r = 6,10 jam), menghasilkan E_DC = 5.185 kWh (Y_a = 5,185 jam), dan E_AC = 5.002 kWh (Y_f = 5,002 jam); maka L_c = 0,915 jam dan L_s = 0,183 jam. Latihan: Jika H_POA = 5,5 kWh/m² dan E_AC = 4,4 kWh/kWp, hitung total rugi L_tot. Kunci: 1,1 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metrik yield dasar dan pemisahan rugi-rugi DC/AC; perhitungan Performance Ratio dan koreksi suhunya dibahas pada Bab 12C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 61724-1, 2017) dan (Marion et al., 2005); mendukung evaluasi degradasi tahunan yang diuraikan pada Bab 12E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung Y_f memakai iradiasi GHI horizontal alih-alih POA pada panel miring, sehingga mendistorsi nilai L_c secara artifisial.</p>
  </details>
  <details>
  <summary><h3>C. Performance Ratio (PR), PR Terkoreksi Suhu, dan Weather-Corrected PR</h3></summary>
  <p><strong>Brief:</strong> Menilai kualitas desain dan kesehatan operasi PLTS tanpa bias variasi cuaca dan suhu musiman.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung PR standar serta PR terkoreksi suhu menurut metode NREL dan IEC 61724-1.</p>
  <h4>Poin bahasan</h4>
  <p>Performance Ratio standar (PR = Y_f / Y_r), distorsi musiman PR akibat variasi suhu sel, formulasi PR terkoreksi suhu (PR_Tcorr) dengan suhu referensi tahunan T_mod,ref atau 25 °C, serta Weather-Corrected PR berbasis regresi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PR = Y_f / Y_r (%); γ_P = koefisien suhu daya modul (%/°C, mis. −0,30%/°C); T_mod = suhu modul terukur (°C); T_ref = suhu modul referensi rata-rata tertimbang iradiasi (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor koreksi suhu C_k = 1 + γ_P · (T_mod,k − T_ref) pada tiap interval k; evaluasi PR_Tcorr = Σ E_AC,k / Σ [P_0 · (G_POA,k / G_STC) · C_k] agar dampak panas lingkungan ternetralkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bulan Oktober yang panas di Cirebon (T_mod rata-rata 56 °C, T_ref tahunan 48 °C, γ_P = −0,32%/°C), PR standar turun menjadi 78,2%, sedangkan PR terkoreksi suhu tetap stabil di 80,3%, membuktikan tidak ada degradasi perangkat keras. Latihan: Hitung faktor koreksi C_k jika γ_P = −0,30%/°C, T_mod = 55 °C, dan T_ref = 45 °C. Kunci: 0,970.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas formulasi metrik PR untuk penerimaan kontrak EPC; klausul penalti Liquidated Damages dalam kontrak konstruksi dibahas pada Bab 16D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (IEC 61724-1, 2017) dan (Dierauf et al., 2013); berkaitan dengan koefisien suhu sel pada Bab 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani berita acara serah terima EPC (PAC) hanya berdasarkan PR harian mentah tanpa koreksi suhu saat musim hujan atau kemarau ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Capacity Utilization Factor (CUF), Energy Performance Index (EPI), dan Availability</h3></summary>
  <p><strong>Brief:</strong> Mengukur pemanfaatan kapasitas terpasang serta membedakan gangguan internal pembangkit dengan pemadaman jaringan PLN.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung CUF, EPI terhadap target simulasi, serta Technical vs Contractual Availability.</p>
  <h4>Poin bahasan</h4>
  <p>Capacity Utilization Factor (CUF = E_AC / (P_AC,nom × 8.760)), perbandingan CUF berbasis DC vs AC, Energy Performance Index (EPI = E_aktual / E_ekspektasi), serta pemisahan waktu henti akibat gangguan internal, pemeliharaan terjadwal, dan grid curtailment.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CUF = faktor pemanfaatan kapasitas (%); EPI = indeks kinerja terhadap model PVsyst/SAM; A_tech = ketersediaan teknis berbasis waktu atau energi (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung A_energy = E_aktual / (E_aktual + E_lost_internal); kecualikan periode grid outage eksternal dan force majeure dari perhitungan Contractual Availability sesuai definisi kontrak O&amp;M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 10 MWac (12 MWp) di Jawa Tengah memproduksi 19.710 MWh/tahun setelah 40 jam curtailment jaringan (kehilangan 240 MWh); CUF AC aktual = 19.710 / (10 × 8.760) = 22,5%, sementara Technical Availability berbasis energi mencapai 99,4%. Latihan: Hitung CUF AC jika PLTS 5 MWac menghasilkan 9.636 MWh/tahun. Kunci: 22,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metrik ketersediaan dan pemanfaatan kapasitas di sisi pembangkit; mekanisme kompensasi finansial akibat curtailment diatur pada Bab 18C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 61724-1, 2017) dan (SolarPower Europe, 2021); menjadi KPI utama dalam manajemen kontrak O&amp;M pada Bab 17A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka CUF berbasis kapasitas DC (MWp) dengan CUF berbasis kapasitas AC (MWac) saat membandingkan performa dua proyek PLTS.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Tren Degradasi Jangka Panjang dan Deteksi Anomali Berbasis Data</h3></summary>
  <p><strong>Brief:</strong> Mengidentifikasi penurunan kinerja kronis modul dan gangguan tersembunyi melalui data SCADA.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju degradasi tahunan (Rd) menggunakan metode Year-on-Year (YoY) dan Clear-Sky.</p>
  <h4>Poin bahasan</h4>
  <p>Metode pemisahan tren musiman (STL) dan Year-on-Year (Rdtools) untuk menghitung laju degradasi tahunan tanpa bias sensor, perbandingan kurva I-V string terukur vs referensi, serta deteksi dini kegagalan string atau tracker macet melalui analisis kuartil antar-blok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_d = laju degradasi tahunan (%/tahun, tipikal −0,4% hingga −0,6%/tahun); PR_norm = PR ternormalisasi iradiasi dan suhu; z_score = deviasi arus antar-string.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Filter data SCADA untuk G_POA &gt; 200 W/m² tanpa clipping atau curtailment; hitung rasio kinerja harian lalu bandingkan distribusi rasio perubahan dari hari kalender yang sama antar-tahun (YoY) untuk memperoleh median R_d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis Rdtools selama 4 tahun operasi pada PLTS di Bali menunjukkan median R_d sebesar −0,48%/tahun (masih dalam batas garansi −0,55%/tahun), namun satu blok inverter menunjukkan penyimpangan −2,1%/tahun akibat 3 string mengalami PID. Latihan: Jika PR tahun ke-1 adalah 82,0% dan R_d = −0,5%/tahun, perkirakan PR tahun ke-5. Kunci: 80,4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas analitik data kinerja jangka panjang dari SCADA; protokol inspeksi termografi drone dan kurva I-V lapangan dibahas pada Bab 17C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Jordan et al., 2018) dan (Lindig et al., 2021); terhubung dengan mekanisme degradasi fisik sel pada Bab 7C–7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung laju degradasi hanya dari dua titik waktu (tahun ke-1 dan tahun ke-5) memakai regresi linear sederhana yang sangat rentan terhadap pergeseran kalibrasi piranometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arsitektur PLTS Off-Grid dan Hybrid untuk Daerah 3T Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada desain sistem PLTS mandiri (off-grid) dan hybrid PLTS-diesel untuk elektrifikasi wilayah terdepan, terluar, dan tertinggal (3T) di Indonesia. Detail kimia baterai dan manajemen BESS skala besar dibahas terpisah pada Buku 06.</p>
  <details>
  <summary><h3>A. Profil Beban Komunal Daerah 3T dan Desain Sistem Terpusat vs SHS</h3></summary>
  <p><strong>Brief:</strong> Menyusun kurva beban listrik desa terpencil sebagai dasar ukuran array PV dan kapasitas cadangan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan kurva beban harian desa 3T dan memilih arsitektur komunal microgrid dibanding Solar Home System (SHS).</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik beban residensial desa (puncak malam hari 18.00–22.00) vs beban produktif siang hari (penggilingan padi, cold storage ikan, pompa air), faktor keberagaman (diversity factor), faktor pertumbuhan beban 5–10 tahun, serta perbandingan keandalan PLTS terpusat (microgrid) vs SHS individual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_load = kebutuhan energi harian (kWh/hari); P_peak = daya puncak (kW); LF = Load Factor (E_load / (24 · P_peak)); DoA = Days of Autonomy (hari otonomi tanpa matahari, tipikal 2–3 hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kebutuhan energi per kelompok rumah tangga dan fasilitas umum; kalikan dengan faktor koreksi kehilangan distribusi JTR (5–8%) dan efisiensi konversi inverter-baterai untuk memperoleh energi PV harian yang wajib dibangkitkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desa nelayan 120 KK di Maluku dengan konsumsi rata-rata 1,2 kWh/KK/hari ditambah cold storage 25 kWh/hari dan fasilitas umum 15 kWh/hari membutuhkan E_load = 184 kWh/hari di sisi beban; dengan efisiensi siklus total 80% dan PSH 4,5 jam, diperlukan array PV minimal 51,1 kWp (dibulatkan 55–60 kWp). Latihan: Hitung kebutuhan array PV (kWp) untuk beban 120 kWh/hari dengan efisiensi siklus 80% dan PSH 5,0 jam. Kunci: 30 kWp.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemetaan beban dan pemilihan topologi PLTS komunal; aspek penyaluran daya jaringan tegangan rendah (JTR) khusus pedesaan dibahas pada Bab 13D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Kementerian ESDM, 2020) dan (IEC TS 62257-9-2, 2016); melengkapi konsep sizing dasar sistem PV.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang PLTS komunal 3T hanya berdasarkan jumlah KK tanpa menyisakan margin pertumbuhan beban produktif sebesar 20–30%, sehingga sistem kolaps dalam 2 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Topologi DC-Coupled vs AC-Coupled pada PLTS Off-Grid</h3></summary>
  <p><strong>Brief:</strong> Memilih jalur penggabungan energi antara array PV, pengontrol muatan, inverter baterai, dan beban.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efisiensi, modularitas, dan kontrol frekuensi pada topologi DC-coupled dan AC-coupled.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur DC-coupled menggunakan MPPT Solar Charge Controller (SCC) vs arsitektur AC-coupled dengan grid-forming inverter dan string inverter PV, efisiensi transfer daya siang hari vs malam hari, serta mekanisme Frequency Shifting untuk membatasi daya PV saat baterai penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_DC-coup = efisiensi pengisian baterai langsung (~96%); η_AC-coup = efisiensi ganda AC-DC-AC (~88–90%); f_shift = rentang pergeseran frekuensi grid-forming (50,2–52,0 Hz) untuk curtailment.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih DC-coupled jika porsi beban dominan terjadi pada malam hari (&gt;65% energi melewati baterai); pilih AC-coupled atau kombinasi AC/DC jika porsi beban produktif siang hari besar (&gt;50%) dan diperlukan perluasan kapasitas PV bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS Komunal 80 kWp di Pulau Sumba dengan cold storage beroperasi dominan siang hari memilih topologi AC-coupled (60 kWp string inverter + 20 kWp DC-coupled untuk pemulihan black-start baterai) guna menekan rugi konversi ganda di siang hari. Latihan: Jika beban siang 100 kWh disuplai langsung via AC-coupled (efisiensi 95%) vs via baterai (88%), hitung selisih rugi energinya. Kunci: 7 kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas topologi elektronika daya off-grid; teknologi elektrokimia sel baterai dan manajemen termal BESS dibahas mendalam pada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (SMA Solar Technology, 2022) dan (IEC TS 62257-9-5, 2018); melanjutkan materi inverter grid-forming pada Bab 8B dan 8E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang topologi AC-coupled murni 100% tanpa jalur DC-coupled cadangan, sehingga ketika baterai habis total (shut down), inverter string tidak bisa menyala untuk mengisi ulang baterai (deadlock).</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Hybrid PLTS–Genset Diesel (Fuel Saver dan Kontrol Spinning Reserve)</h3></summary>
  <p><strong>Brief:</strong> Mengoptimalkan pengoperasian bersama PLTS dengan genset diesel yang sudah ada di pulau-pulau kecil.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rasio penetrasi PV pada sistem hybrid diesel serta strategi pencegahan wet stacking.</p>
  <h4>Poin bahasan</h4>
  <p>Penetrasi PV sesaat vs tahunan, batas beban minimum genset diesel (30–40% kapasitas terpasang untuk mencegah wet stacking), fungsi grid-forming inverter dan pengontrol hybrid (Fuel Saver Controller), serta kebutuhan penyangga singkat untuk ramp rate awan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PR_inst = P_PV / P_load (%); P_gen,min = batas daya minimum aman genset (kW); SFC = Specific Fuel Consumption (liter/kWh); RR_cloud = laju perubahan daya akibat awan (%/detik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung daya maksimum PV yang diizinkan saat genset menyala: P_PV,max = P_load − P_gen,min; jika P_PV melebihi batas tersebut, lakukan curtailment aktif atau serap kelebihan daya ke antarmuka penyimpan energi penyangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem kelistrikan pulau kecil di Nusa Tenggara dengan beban siang 400 kW dan dua genset 250 kW (P_gen,min 35% = 87,5 kW per unit); dengan 1 genset menyala, PLTS diizinkan menyuplai hingga 312,5 kW (penetrasi 78%), memangkas konsumsi solar hingga 260.000 liter/tahun. Latihan: Pada beban 300 kW dan genset 200 kW (P_gen,min = 35%), hitung P_PV,max. Kunci: 230 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas antarmuka kontrol PLTS-diesel untuk pulau kecil; analisis mendalam penyimpanan energi skala utilitas dan hidrogen hijau berada pada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IRENA, 2018) dan (HOMER Energy, 2023); melengkapi arsitektur hybrid pada Bab 13B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan PLTS berkapasitas besar langsung ke busbar genset tanpa controller pembatas daya balik (reverse power relay), menyebabkan genset trip atau rusak mekanis saat awan berlalu cepat.</p>
  </details>
  <details>
  <summary><h3>D. Desain Proteksi Pembatas Energi dan Jaringan Distribusi Lokal (JTR) Off-Grid</h3></summary>
  <p><strong>Brief:</strong> Menjaga keadilan distribusi daya dan mencegah pemadaman total akibat beban lebih pengguna komunal.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sistem pembatas daya/energi per rumah tangga dan proteksi pembumian JTR off-grid.</p>
  <h4>Poin bahasan</h4>
  <p>Energy Dispenser / Smart Meter prabayar dengan batas daya (watt) dan kuota energi harian (Wh/hari), konfigurasi pembumian TT vs TN-S pada microgrid off-grid, serta koordinasi pemutus arus DC/AC saat kapasitas arus hubung singkat inverter terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_sc,inv = arus hubung singkat inverter (tipikal 1,2–2,0 × I_nom); E_quota = kuota energi per pelanggan (Wh/hari); R_earth = tahanan pembumian (≤5 Ω sesuai PUIL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa waktu trip MCB pada ujung terjauh JTR tetap memenuhi syarat proteksi meski arus hubung singkat inverter jauh lebih kecil dari transformator PLN (gunakan RCD/RCBO 30 mA untuk proteksi gangguan tanah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Microgrid 50 kWp di Papua Barat dengan smart meter pembatas 450 VA dan kuota 1,5 kWh/hari per KK; saat gangguan fasa-tanah di tiang ujung berjarak 600 m dengan arus gangguan hanya 18 A, MCB 10 A tidak trip seketika sehingga diwajibkan proteksi RCD 30 mA di kotak pembagi. Latihan: Jika arus hubung singkat inverter 1,5 × I_nom (I_nom = 30 A), berapa arus gangguan maksimumnya? Kunci: 45 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain proteksi sisi distribusi AC microgrid off-grid; sistem proteksi DC sisi array dan petir pada PLTS dibahas pada Bab 10B–10D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (BSN SNI 0225:2020 / PUIL 2020) dan (IEC TS 62257-9-2, 2016); memperluas aplikasi proteksi Bab 10 untuk lingkungan 3T.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MCB tipe C berarus besar di JTR off-grid tanpa mengecek kemampuan arus hubung singkat inverter grid-forming yang terbatas, mengakibatkan kegagalan pemutusan gangguan.</p>
  </details>
  <details>
  <summary><h3>E. Keberlanjutan Operasional, Model Kelembagaan BUMDes, dan Pemeliharaan Wilayah 3T</h3></summary>
  <p><strong>Brief:</strong> Mencegah proyek PLTS 3T mangkrak melalui tata kelola lokal, tarif iuran, dan dukungan suku cadang.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang model bisnis berbasis BUMDes/koperasi dan rencana pemeliharaan terstruktur untuk daerah terpencil.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab kegagalan historis PLTS komunal (kurang dana O&amp;M, ketiadaan teknisi lokal, penggantian komponen habis masa pakai), perhitungan tarif iuran berkelanjutan, pelatihan operator lokal bersertifikat, dan pemantauan telemetri satelit/LoRa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OPEX_3T = biaya operasional &amp; cadangan penggantian komponen tahunan (Rp/tahun); Tarif_iuran = (OPEX_3T + Cadangan_penggantian) / (12 · N_KK) (Rp/KK/bulan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan minimal 3–5% dari CAPEX setiap tahun ke dalam dana cadangan terpisah (sinking fund) untuk penggantian inverter dan komponen habis pakai dalam siklus 5–10 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS Komunal 40 kWp (CAPEX Rp1,6 miliar) untuk 100 KK menetapkan cadangan penggantian 3% CAPEX/tahun (Rp48 juta) ditambah OPEX operator Rp18 juta/tahun, sehingga Tarif_iuran = (48.000.000 + 18.000.000) / (12 × 100) = Rp55.000/KK/bulan. Latihan: Hitung tarif/KK/bulan jika 120 KK berbagi biaya yang sama. Kunci: Rp45.833/KK/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tata kelola teknis-sosial PLTS off-grid 3T; evaluasi keekonomian proyek skala utilitas dengan skema PPA PLN dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Kementerian ESDM, 2021) dan (GIZ Indonesia, 2022); menutup rangkaian desain off-grid pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tarif iuran desa hanya cukup untuk gaji operator tanpa menyisihkan dana cadangan penggantian komponen, sehingga sistem mati total setelah tahun ke-5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: PLTS Skala Utilitas Darat (Ground-Mounted): Sipil, Pelacak Surya, dan Interkoneksi MV/HV</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rekayasa fisik pembangunan PLTS skala utilitas darat (≥10 MWp), mulai dari geoteknik dan tata letak lahan, sistem mekanis pelacak surya, sehingga gardu induk dan kepatuhan kode jaringan (Grid Code) PLN.</p>
  <details>
  <summary><h3>A. Studi Geoteknik, Topografi, Drainase, dan Pemilihan Pondasi Tiang Pancang</h3></summary>
  <p><strong>Brief:</strong> Menilai kelayakan lahan darat dan merancang pondasi struktur penyangga agar tahan beban angin dan korosi.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan hasil uji tanah (SPT/pull-out test) dan memilih jenis pondasi struktur PV.</p>
  <h4>Poin bahasan</h4>
  <p>Survei LiDAR kontur lahan, uji penetrasi standar (SPT), uji tarik dan beban lateral (pull-out test), jenis pondasi (driven H-pile baja galvanis, helical screw pile, micro-pile beton untuk tanah berbatu), serta manajemen drainase badai (stormwater) dan batas kemiringan lahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F_pull = kapasitas tarik tiang (kN); v_wind = kecepatan angin dasar 3-detik (m/s, SNI 1727); t_galv = ketebalan lapisan galvanis celup panas (≥85 µm); slope_max = kemiringan lahan maksimum (10–15% untuk tracker).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tarik lapangan minimal 1 titik per 1–2 MWp dengan faktor keamanan ≥2,0 terhadap gaya angkat angin desain; tentukan kedalaman tanam tiang (embedment depth 1,5–2,8 m) dan ketebalan korosi tambahan untuk masa pakai 25–30 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tanah lempung dengan gaya angkat angin desain 18 kN per tiang dan faktor keamanan SF = 2,0, kapasitas tarik minimum tiang wajib F_pull ≥ 18 × 2,0 = 36 kN; uji tarik lapangan di Bojonegoro mencatat 44 kN (lulus) dengan ketebalan galvanis 110 µm. Latihan: Jika laju korosi tanah 2,5 µm/tahun, berapa sisa ketebalan galvanis pada tahun ke-25? Kunci: 47,5 µm.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas rekayasa sipil dan geoteknik PLTS darat skala utilitas; sistem tambat dan jangkar bawah air PLTS terapung dibahas pada Bab 15C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (SNI 1727, 2020) dan (ASCE 7-22, 2022); menjadi dasar perancangan tata letak baris pada Bab 14B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji korosivitas tanah (resistivitas, sulfat, klorida) hingga tiang pancang baja galvanis standar mengalami korosi berat sebelum tahun ke-10.</p>
  </details>
  <details>
  <summary><h3>B. Rekayasa Mekanis Pelacak Surya Sumbu Tunggal (1P vs 2P) dan Strategi Stow</h3></summary>
  <p><strong>Brief:</strong> Merancang sistem pelacak surya agar aman dari ketidakstabilan aerodinamika (galloping) saat angin kencang.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan konfigurasi tracker 1-in-Portrait (1P) dan 2-in-Portrait (2P) serta menentukan sudut stow aman.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan torsi dan beban angin antara 1P (satu modul vertikal) dan 2P (dua modul vertikal), mekanisme penggerak (slew drive vs aktuator linear), peredam getaran (damper), fenomena torsional galloping, serta strategi wind stow dan hail stow.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_stow = kecepatan angin pemicu posisi aman (tipikal 15–18 m/s rata-rata 3 detik); θ_stow = sudut aman tracker (0° hingga ±30° tergantung hasil uji terowongan angin); M_tors = momen torsi maksimum (kNm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kekakuan torsi tabung torsi (torque tube) dan rasio redaman sistem terhadap kecepatan angin kritis galloping; integrasikan sensor anemometer terdistribusi untuk memicu perintah stow otomatis dalam &lt;90 detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 100 MWp dengan tracker 1P dengan v_stow = 16 m/s (rata-rata 3 detik) yang memicu gerak dari ±55° ke sudut stow +15° dalam 70 detik (kecepatan putar rata-rata 70°/70 s = 1,0°/detik) di bawah batas waktu aman 90 detik. Latihan: Berapa waktu putar dari −60° ke stow +15° pada laju 1,0°/detik? Kunci: 75 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas aspek mekanis, struktural, dan proteksi angin pelacak surya; pemodelan energi dan backtracking dibahas pada Bab 11D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (ASCE 7-22, 2022) dan (Rohani et al., 2021); melengkapi analisis struktur penyangga pada Bab 9E dan Bab 14A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan posisi stow datar sempurna (0°) untuk semua tipe tracker tanpa mengacu uji terowongan angin pabrikan, padahal beberapa profil 2P justru mengalami ketidakstabilan flutter di sudut 0°.</p>
  </details>
  <details>
  <summary><h3>C. Desain Skema Blok Daya (Power Block), Transformator Step-Up, dan Jaringan MV</h3></summary>
  <p><strong>Brief:</strong> Mengagregasi keluaran inverter terpusat atau string ke jaringan kolektor tegangan menengah (20 kV).</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang konfigurasi MV Power Station (inverter, transformator step-up, switchgear RMU) dan jaringan kabel 20 kV.</p>
  <h4>Poin bahasan</h4>
  <p>Skema blok daya 3,125–6,8 MVA, transformator dua belitan vs multi-belitan (dual-secondary) dengan belitan perisai elektrostatis, kabel kolektor XLPE 20 kV bawah tanah (trenching) vs saluran udara, serta pemodelan rugi-rugi jaringan kolektor &lt;1%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_trafo = kapasitas semu transformator (MVA); Z_% = impedansi hubung singkat trafo (6–8%); V_MV = tegangan kolektor menengah (20 kV di Indonesia); L_MV = panjang jalur kabel kolektor (km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan inverter ke dalam power block simetris (mis. 4–5 MVA per trafo); hitung jatuh tegangan ΔV_MV ≤ 2% dan rugi daya I²R pada rute kabel 20 kV terjauh dengan mempertimbangkan derating suhu tanah dan pengelompokan parit kabel (trench derating).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 60 MWac di Sulawesi Selatan dibagi menjadi 12 power block @ 5 MVA (trafo step-up 0,8/20 kV, Z = 7%), dihubungkan via 3 jalur kolektor 20 kV kabel N2XSY 3×240 mm² menuju gardu hubung utama dengan rugi kolektor total 0,68%. Latihan: Hitung arus nominal sisi 20 kV untuk power block 5 MVA (3 fasa). Kunci: 144,3 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain kelistrikan sisi tegangan menengah (MV) di dalam tapak PLTS; sistem DC dari modul hingga inverter dibahas pada Bab 8, Bab 9, dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (BSN SNI 0225:2020 / PUIL 2020) dan (IEEE Std 1547, 2018); menghubungkan keluaran inverter Bab 8 dengan gardu induk pada Bab 14D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan transformator distribusi konvensional tanpa perisai elektrostatis dan kapasitas harmonisa K-factor yang memadai untuk beban inverter berkecepatan switching tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Gardu Induk (Substation) Tegangan Tinggi, Sistem SCADA PPC, dan Kode Jaringan PLN</h3></summary>
  <p><strong>Brief:</strong> Memastikan PLTS utilitas mematuhi persyaratan teknis interkoneksi sistem transmisi 70 kV / 150 kV PLN.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang fungsi Power Plant Controller (PPC) dan pemenuhan Grid Code PLN (LVRT, frekuensi, daya reaktif).</p>
  <h4>Poin bahasan</h4>
  <p>Konfigurasi gardu induk step-up 20/150 kV (busbar tunggal/ganda, PMT, CT/PT, arrester), fungsi Power Plant Controller (PPC) untuk kontrol tegangan POI dan ramp-rate, serta syarat Grid Code PLN: Low/High Voltage Ride-Through (LVRT/HVRT), pengaturan faktor daya (±0,95 hingga ±0,85), dan respons frekuensi aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q_POI = daya reaktif di Point of Interconnection (MVAr); PF = faktor daya di POI; t_LVRT = durasi tahan gangguan tegangan rendah (mis. 150 ms pada 0–15% V_nom); RR_max = batas laju perubahan daya (%/menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan studi aliran daya (load flow), hubung singkat, dan stabilitas transien menggunakan DIgSILENT PowerFactory/ETAP; atur respons loop kontrol PPC agar waktu respons daya reaktif di POI &lt;1–2 detik sesuai Grid Code.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 100 MWac di POI 150 kV (S_base = 100 MVA) dengan syarat PF = 0,95 lagging/leading wajib mampu memasok atau menyerap daya reaktif Q_POI = 100 × tan(arccos 0,95) = ±32,87 MVAr serta bertahan saat LVRT tegangan 15% selama 150 ms. Latihan: Hitung Q_POI yang diperlukan jika PF diwajibkan 0,90 pada 50 MWac. Kunci: ±24,22 MVAr.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas persyaratan interkoneksi transmisi PLN untuk pembangkit berbasis inverter; regulasi komersial PPA dan tarif interkoneksi dibahas pada Bab 18C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Peraturan Menteri ESDM No. 20/2020 tentang Aturan Jaringan Tenaga Listrik / Grid Code) dan (IEEE Std 2800, 2022); menjadi jembatan menuju tahap komisioning Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur pemenuhan faktor daya hanya di terminal inverter (0,8 kV) tanpa mengompensasi konsumsi daya reaktif transformator step-up 20 kV dan trafo utama 150 kV.</p>
  </details>
  <details>
  <summary><h3>E. Tata Ruang Tapak, Akses Jalan, Keamanan Perimeter, dan Mitigasi Kebakaran Lahan</h3></summary>
  <p><strong>Brief:</strong> Merancang infrastruktur pendukung tapak agar konstruksi dan operasi berjalan aman selama 25 tahun.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tata letak tapak PLTS utilitas yang mencakup jalan akses, zona pemutus api, dan proteksi fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Lebar dan jari-jari belok jalan akses untuk crane dan truk kontainer modul, zona penyangga vegetasi dan sekat bakar (firebreak) di lahan padang rumput kering, pagar pengaman perimeter dan CCTV termal, serta manajemen penyimpanan suku cadang tapak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W_road = lebar jalan utama (5–6 m) dan jalan perawatan (3,5–4 m); W_firebreak = lebar zona bebas vegetasi perimeter (6–10 m); L_crane = area laydown sementara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan koridor jalan dan saluran kabel utama dalam satu tata letak terpadu; sisakan jarak bebas minimal 6 m di sepanjang pagar dan sekitar gardu trafo sebagai sekat bakar dan akses pemadam kebakaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 50 MWp berbentuk persegi panjang 800 m × 850 m (keliling 3.300 m) dengan sekat bakar perimeter W_firebreak = 8 m membutuhkan area bebas vegetasi seluas 3.300 × 8 = 26.400 m² (2,64 ha) yang dipangkas rutin sebelum musim kemarau. Latihan: Hitung luas sekat bakar jika lebar dinaikkan menjadi 10 m pada keliling 2.500 m. Kunci: 2,50 ha.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tata ruang sipil dan keamanan tapak fisik; prosedur keselamatan kerja listrik saat operasi dan pemeliharaan dibahas pada Bab 17E.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IFC, 2015) dan (NFPA 855 / NFPA 70, 2023); melengkapi rancangan sipil PLTS darat sebelum masuk ke PLTS terapung pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kabel tegangan menengah dan rak inverter berdekatan dengan semak belukar tinggi tanpa pemeliharaan zona bebas api.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: PLTS Terapung (Floating PV) di Waduk Indonesia: Cirata, Karangkates, Tambat, dan Limnologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas rekayasa PLTS terapung (FPV) di perairan darat Indonesia (waduk PLTA dan danau), mencakup keuntungan pendinginan, desain pelampung HDPE, sistem tambat (mooring) menghadapi fluktuasi muka air ekstrem, studi kasus Cirata &amp; Karangkates, serta dampak ekologi perairan.</p>
  <details>
  <summary><h3>A. Potensi Waduk Indonesia, Efek Pendinginan Air, dan Studi Kasus Cirata serta Karangkates</h3></summary>
  <p><strong>Brief:</strong> Mengevaluasi keunggulan teknis penempatan PLTS di atas badan air waduk yang sudah memiliki infrastruktur gardu induk.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis peningkatan efisiensi termal FPV serta membandingkan desain PLTS Terapung Cirata dan Karangkates.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan waduk PLTA/irigasi eksisting di Indonesia (hemat lahan darat dan dekat gardu induk eksisting), penurunan suhu operasi modul 5–10 °C akibat pendinginan evaporatif, kenaikan hasil energi 3–6%, profil PLTS Terapung Cirata (145 MWac / 192 MWp, BPP 5,8 sen USD/kWh, reduksi 214.000 ton CO₂/tahun), serta PLTS Terapung Karangkates (100 MWac / 133 MWp, target 187.000 modul dalam tahap konstruksi proyek 2025–2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT_cool = selisih suhu modul terapung vs darat (5–10 °C); ΔY_cool = kenaikan yield spesifik (%); A_cover = rasio cakupan permukaan waduk (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kenaikan daya akibat pendinginan ΔP/P = |γ_P| × ΔT_cool; evaluasi koefisien transfer panas Faiman yang lebih tinggi (U_c ≈ 32–38 W/m²·K) di atas air dibanding darat (U_c ≈ 25–29 W/m²·K) dalam simulasi energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTS Terapung Cirata (192 MWp) dengan koefisien suhu modul −0,35%/°C dan penurunan suhu sel rata-rata 7 °C dibanding instalasi darat di Jawa Barat, efek pendinginan memberikan tambahan produksi energi sekitar 2,45%, selain memangkas evaporasi air waduk secara lokal di bawah array. Latihan: Jika suhu sel FPV lebih dingin 8 °C dan γ_P = −0,30%/°C, hitung kenaikan daya relatifnya. Kunci: +2,4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konsep dasar dan proyek percontohan FPV di Indonesia; komponen pelampung dan tambat dibahas pada Bab 15B–15C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Kementerian ESDM, 2025), (PLN Nusantara Power, 2025), dan (World Bank &amp; SERIS, 2019); memperluas cakupan pemodelan termal Bab 3C dan Bab 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan efek pendinginan seragam di seluruh pulau terapung raksasa; faktanya, modul di bagian tengah pulau berdiameter ratusan meter menerima pendinginan angin lebih rendah dibanding modul di tepi air.</p>
  </details>
  <details>
  <summary><h3>B. Desain Struktur Pelampung (Floater) HDPE, Ketahanan UV, dan Stabilitas Gelombang</h3></summary>
  <p><strong>Brief:</strong> Merancang platform apung yang tahan radiasi UV tropis, beban angin, serta tidak mencemari air waduk.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi jenis pelampung HDPE, daya apung cadangan, serta beban dinamis gelombang dan angin.</p>
  <h4>Poin bahasan</h4>
  <p>Material High-Density Polyethylene (HDPE) murni dengan penstabil UV (carbon black/HALS) dan sertifikasi aman air minum/pangan, konfigurasi pelampung murni (pure floats) vs struktur rangka logam di atas ponton, sudut kemiringan modul rendah (5–12° untuk tekan gaya angkat angin), serta akses walkway pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F_buoy = gaya apung netto per m² (N/m²); SF_buoy = faktor keamanan daya apung (≥1,5–2,0); H_s = tinggi gelombang signifikan desain (m); ESCR = Environmental Stress Crack Resistance (jam, ASTM D1693).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total berat mati (modul, pelampung, kabel, inverter terapung, walkway) ditambah beban hidup teknisi dan gaya tekan ke bawah angin; pastikan gaya apung cadangan tetap menyisakan freeboard minimal 10–15 cm saat beban ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulau terapung di Waduk Karangkates dengan pelampung HDPE dengan daya apung 150 kg/m² untuk menopang beban modul + struktur 32 kg/m² dan beban angin vertikal 45 kg/m² pada sudut modul 10°, memberikan faktor keamanan daya apung 150 / 77 = 1,95 (cadangan daya apung 94,8% di atas beban kombinasi) dan bebas keretakan akibat tekanan lingkungan (ESCR &gt;3.000 jam). Latihan: Hitung faktor keamanan daya apung jika daya apung pelampung 180 kg/m² dan beban total 90 kg/m². Kunci: 2,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain mekanis pelampung dan sambungan antar-ponton; sistem penjangkaran di dasar waduk dibahas pada Bab 15C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (DNV-RP-0584, 2021) dan (World Bank &amp; SERIS, 2019); berinteraksi langsung dengan desain tambat pada Bab 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai plastik HDPE daur ulang berkualitas rendah tanpa uji ESCR dan ketahanan UV, menyebabkan pelampung getas dan retak dalam 3–5 tahun akibat paparan matahari dan pergerakan gelombang terus-menerus.</p>
  </details>
  <details>
  <summary><h3>C. Rekayasa Sistem Tambat (Mooring), Jangkar Dasar Waduk, dan Fluktuasi Muka Air</h3></summary>
  <p><strong>Brief:</strong> Menjaga posisi pulau terapung agar tetap stabil saat permukaan air waduk naik-turun drastis antara musim hujan dan kemarau.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang konfigurasi tali tambat dan jangkar yang mengakomodasi variasi tinggi muka air (water level variation) waduk tropis.</p>
  <h4>Poin bahasan</h4>
  <p>Penentuan beban lingkungan total (angin, arus air waduk, gelombang), jenis tali tambat (kawat baja galvanis berselubung, rantai, tali serat sintetis HMPE/poliester, serta elastis Seaflex), jenis jangkar (deadweight beton, helical screw, drag embedment, atau tambat tepi bank anchoring), dan analisis dinamika saat fluktuasi muka air 10–25 meter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔH_water = selisih muka air banjir dan kemarau waduk (m); T_moor = gaya tarik maksimum garis tambat (kN); L_line = panjang tali tambat (m); θ_cat = sudut katenari tali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Modelkan kondisi batas dua ekstrem: saat muka air tertinggi (tarikan ke bawah maksimum dan panjang garis harus cukup) dan saat muka air terendah (kemungkinan benturan dasar/grounding serta kelonggaran tali berlebih); berikan faktor keamanan ≥2,0 pada tali dan jangkar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waduk besar di Jawa memiliki fluktuasi muka air tahunan ΔH_water = 18 meter (kedalaman berubah dari 22 m ke 40 m). Menggunakan konfigurasi catenary chain + tali HMPE dengan jangkar blok beton berkerangka bajak di dasar lumpur serta pemberat tengah (clump weight), pergeseran horizontal pulau dibatasi &lt;3 meter pada kecepatan angin 35 m/s. Latihan: Jika kedalaman air waduk bervariasi antara 15 m dan 31 m, berapa ΔH_water? Kunci: 16 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sistem tambat dan jangkar mekanis FPV; manajemen kabel daya fleksibel yang mengikuti pergerakan pulau dibahas pada Bab 15D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (DNV-RP-0584, 2021) dan (Ikhennicheu et al., 2021); menjadi elemen paling kritis dalam rekayasa sipil-maritim FPV.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang panjang tali tambat yang kaku hanya berdasarkan kondisi muka air rata-rata, sehingga tali putus saat banjir puncak atau terlalu kendur sehingga pulau terapung bertabrakan saat kemarau.</p>
  </details>
  <details>
  <summary><h3>D. Kelistrikan Lingkungan Lembap, Proteksi Korosi, dan Kabel Dinamis Menuju Darat</h3></summary>
  <p><strong>Brief:</strong> Mencegah kegagalan isolasi DC, korosi konektor, serta putusnya kabel daya akibat gerak dinamis gelombang.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan standar proteksi kelembapan tinggi (IP67/IP68), material tahan korosi, dan rute kabel dinamis FPV.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko kelembapan relatif &gt;90% dan kondensasi malam hari terhadap PID dan penurunan tahanan isolasi (R_iso), standar penutup IP67/IP68 untuk combiner box dan konektor, pemilihan paduan aluminium laut (5083/6005A-T6) atau baja tahan karat SS316L, sistem pembumian equipotensial di air tawar, serta desain kabel daya MV dinamis (floater ke darat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_iso = tahanan isolasi array DC (MΩ); IP_rating = standar ketahanan debu dan air (IP67/IP68); R_bend = radius tekuk dinamis kabel (≥12–15 × diameter kabel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Desain jalur kabel dinamis dengan loop S atau pelampung kabel khusus untuk menyerap pergerakan vertikal ΔH_water dan pergeseran horizontal; hindari kontak langsung konektor DC MC4 dengan percikan air atau genangan pada pelampung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel MV 20 kV dinamis berdiameter luar D = 42 mm yang menghubungkan pulau terapung ke darat memerlukan radius tekuk minimum R_bend = 15 × 42 = 630 mm (0,63 m) pada pelampung fleksibel agar tahan fluktuasi muka air 18 m tanpa merusak isolasi XLPE. Latihan: Hitung R_bend minimum untuk kabel berdiameter 35 mm dengan pengali 12×. Kunci: 420 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas desain kelistrikan khusus lingkungan perairan darat; pengujian tahanan isolasi saat komisioning dibahas pada Bab 16B.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (IEC 62930, 2017) dan (DNV-RP-0584, 2021); mengadaptasi proteksi kelistrikan Bab 10 untuk lingkungan basah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kabel DC atau konektor menjuntai menyentuh permukaan air waduk atau memakai baut galvanis biasa yang berkarat cepat akibat kabut evaporasi konstan.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Limnologi, Kualitas Air Waduk, Ekosistem Ikan, dan Koeksistensi Perikanan</h3></summary>
  <p><strong>Brief:</strong> Memastikan pembangunan FPV tidak merusak kualitas air baku maupun mata pencaharian nelayan karamba lokal.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak ekologis penutupan permukaan air oleh FPV serta merancang mitigasi AMDAL perairan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan penetrasi cahaya fotosintetik (PAR) dan dampaknya terhadap fitoplankton serta oksigen terlarut (DO), penekanan pertumbuhan alga berlebih (algal bloom) dan evaporasi air, batas rasio cakupan aman permukaan waduk (tipikal ≤5–20% tergantung kedalaman dan waktu tinggal air), serta penataan zona bebas tambat untuk jalur perahu dan karamba jaring apung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_cover = persentase luas waduk tertutup FPV (%); DO = Dissolved Oxygen (mg/L); PAR = Photosynthetically Active Radiation (μmol/m²/s); τ_res = waktu tinggal air waduk (hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi rasio cakupan permukaan waduk A_cover dan bagi array menjadi beberapa pulau terpisah dengan koridor air terbuka selebar ≥20–50 meter agar pertukaran oksigen dari angin dan pencampuran vertikal air tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waduk seluas 6.200 ha yang dipasangi PLTS Terapung seluas 250 ha memiliki rasio cakupan A_cover = (250 / 6.200) × 100% = 4,03%, masih di bawah batas aman 5–20% sehingga penetrasi cahaya PAR dan oksigen terlarut tetap terjaga melalui koridor terbuka 30 m antar-pulau. Latihan: Berapa luas maksimum FPV jika batas cakupan 5% pada waduk 1.800 ha? Kunci: 90 ha.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dampak ekologi perairan dan aspek sosial ruang air waduk; kajian dampak lingkungan siklus hidup penuh (LCA) pembangkit surya dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Exley et al., 2021) dan (Permen PUPR terkait sempadan &amp; pemanfaatan waduk); melengkapi pertimbangan desain FPV pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup hampir seluruh permukaan danau kecil tertutup tanpa memperhitungkan sirkulasi angin, memicu stratifikasi anoksik di dasar air yang membunuh biota ikan lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Konstruksi, Inspeksi, dan Komisioning PLTS (SNI IEC 62446-1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu fase konstruksi mekanis-elektrikal, pengendalian mutu di lapangan, pengujian komisioning Category 1 dan 2 berdasarkan SNI IEC 62446-1, sehingga penerbitan Sertifikat Laik Operasi (SLO) dan serah terima proyek.</p>
  <details>
  <summary><h3>A. Manajemen Konstruksi, Penanganan Modul, Torsi Baut, dan Pemasangan Kabel</h3></summary>
  <p><strong>Brief:</strong> Mencegah kerusakan mikro-retak sel dan kegagalan sambungan akibat kesalahan instalasi di lapangan.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prosedur baku penanganan modul PV, pengencangan torsi mekanis-elektrikal, dan penarikan kabel DC.</p>
  <h4>Poin bahasan</h4>
  <p>Prosedur pembongkaran palet dan penanganan modul kaca ganda (hindari berjalan di atas modul atau mengangkat dari kabel), kalibrasi kunci torsi (torque wrench) untuk baut klem dan terminal inverter, radius tekuk minimum kabel PV (≥4× diameter luar), serta pemisahan kabel DC positif/negatif untuk mengurangi loop induksi petir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_bolt = torsi pengencangan klem modul (tipikal 12–18 Nm); R_bend,min = radius tekuk minimal kabel DC; A_loop = luas loop induksi string (m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan metode two-stage torque dan beri tanda cat penanda torsi (torque seal/witness mark) pada setiap baut struktural dan terminal daya; ikat kabel PV menggunakan pengikat tahan UV (stainless steel tie atau UV-stabilized PA12), bukan nilon biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTS 25 MWp (50.000 modul, 4 klem/modul = 200.000 baut), seluruh baut klem dikencangkan pada torsi τ_bolt = 16 Nm dengan penanda cat saksi dan kabel DC Ø 6,2 mm ditekuk dengan R_bend,min = 4 × 6,2 = 24,8 mm (dibulatkan 25 mm). Latihan: Hitung R_bend,min untuk kabel berdiameter luar 7,5 mm. Kunci: 30 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas praktik terbaik konstruksi fisik di lapangan; metode pengujian elektroluminesensi (EL) untuk mendeteksi retak mikro dibahas pada Bab 16C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (SNI IEC 62446-1, 2016) dan (BSN SNI 0225:2020 / PUIL 2020); menerjemahkan desain Bab 9–10 menjadi instalasi fisik yang aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengikat kabel nilon murah yang getas dan putus terkena UV dalam 18 bulan, menyebabkan kabel DC menjuntai dan terkelupas.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Komisioning Category 1 (Kontinuitas, Polaritas, V_oc, I_sc, dan Isolasi)</h3></summary>
  <p><strong>Brief:</strong> Memverifikasi keselamatan kelistrikan dasar setiap string sebelum energisasi pertama kali.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan seluruh rangkaian uji Category 1 menurut SNI IEC 62446-1 dan menilai kriteria lulusnya.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan pengujian wajib sebelum menutup sakelar DC: uji kontinuitas konduktor pembumian (&lt;1 Ω), verifikasi polaritas semua string, pengukuran tegangan rangkaian terbuka (V_oc) dan arus hubung singkat (I_sc) saat iradiasi ≥400 W/m², serta uji tahanan isolasi DC (R_iso) pada tegangan uji 500–1.000 V DC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_pe = tahanan kontinuitas pembumian (Ω); V_oc,meas = tegangan buka terukur (V); R_iso,min = tahanan isolasi minimum (≥1 MΩ untuk string ≤1.500 V pada uji 1.000 V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan V_oc antar-string dalam blok yang sama (deviasi harus ≤5% pada iradiasi stabil); ukur R_iso antara konduktor positif-ke-tanah dan negatif-ke-tanah secara terpisah (atau short-circuited string ke tanah) sesuai tegangan sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian string 28 modul (V_oc,STC = 49,5 V → V_oc,string ≈ 1.386 V pada 25 °C) di Bali pada suhu modul 45 °C menunjukkan V_oc terukur 1.310 V (deviasi antar-string &lt;1,2%) dan R_iso = 480 MΩ pada uji 1.000 V DC, sehingga seluruh string dinyatakan lulus Category 1. Latihan: Jika V_oc rata-rata 10 string adalah 1.300 V, berapa rentang batas deviasi ±5%? Kunci: 1.235–1.365 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas uji kelistrikan dasar Category 1 IEC 62446-1; uji diagnostik lanjutan Category 2 (kurva I-V dan EL) dibahas pada Bab 16C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (SNI IEC 62446-1, 2016) dan (BSN SNI 0225:2020 / PUIL 2020 Bagian 7-712); menjadi syarat mutlak sebelum energisasi inverter.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji tahanan isolasi saat rangkaian masih terhubung ke inverter atau SPD, yang tidak hanya merusak alat ukur maupun SPD tetapi juga menghasilkan pembacaan semu.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Komisioning Category 2 (Kurva I-V, Termografi IR, dan Electroluminescence)</h3></summary>
  <p><strong>Brief:</strong> Mendeteksi cacat tersembunyi (mikro-retak, hotspot, solder dingin) sebelum masa garansi konstruksi berakhir.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan bentuk anomali kurva I-V, citra termal IR, dan uji Electroluminescence (EL) lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran kurva I-V lapangan dengan translasi otomatis ke kondisi STC (IEC 60891), identifikasi bentuk kurva abnormal (kenaikan R_s, penurunan R_sh, langkah tangga/bypass diode aktif), inspeksi kamera termal IR pada iradiasi ≥600 W/m², serta uji EL malam hari atau dengan tenda gelap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FF = Fill Factor terukur; R_s = tahanan seri (Ω); R_sh = tahanan paralel (Ω); ΔT_hot = selisih suhu hotspot terhadap sel normal (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi kurva I-V terukur ke STC menggunakan prosedur 1 atau 2 IEC 60891 dengan sensor iradiasi referensi terkalibrasi; tandai modul yang memiliki ΔT_hot &gt;10–15 °C pada kamera IR untuk ditindaklanjuti dengan uji EL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada uji Category 2 PLTS 15 MWp, satu string berdaya nominal 13.500 Wp hanya menghasilkan 12.582 Wp pada STC (penurunan (13.500 − 12.582)/13.500 = 6,8%); kamera IR pada 750 W/m² mendeteksi sel panas T = 72 °C dibanding sel sehat 50 °C (ΔT_hot = +22 °C) akibat retak silang. Latihan: Hitung persentase penurunan daya jika string 12.000 Wp turun menjadi 11.400 Wp. Kunci: 5,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengujian lanjutan tahap komisioning (Category 2); inspeksi termografi drone rutin selama masa operasi dibahas pada Bab 17C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (SNI IEC 62446-1, 2016) dan (IEC 60891, 2021); melengkapi pemahaman parameter I-V sel dari Bab 3A–3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil gambar termografi inframerah saat iradiasi rendah (&lt;400 W/m²) atau berawan tebal, sehingga hotspot sel gagal terdeteksi akibat arus string terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Uji Kinerja Penerimaan (PAC Test), Punch List, dan Sertifikat Laik Operasi (SLO)</h3></summary>
  <p><strong>Brief:</strong> Menyelesaikan verifikasi kontraktual pembangkit dan perizinan operasi resmi di Indonesia.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang protokol uji Provisional Acceptance Certificate (PAC) dan alur penerbitan SLO ketenagalistrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Protokol uji kinerja PAC (umumnya 14–30 hari berturut-turut dengan ketersediaan ≥98% dan PR terkoreksi suhu memenuhi jaminan kontrak EPC), kategorisasi punch list (Category A penghambat energisasi vs Category B minor), mekanisme Liquidated Damages (LD), serta syarat penerbitan SLO oleh Lembaga Inspeksi Teknik (LIT) terdaftar KESDM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PR_garansi = target Performance Ratio kontrak (%); LD_perf = penalti kinerja per 0,1% kekurangan PR; T_PAC = durasi periode uji penerimaan (hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PR_Tcorr selama periode PAC dengan mengecualikan jam iradiasi rendah (&lt;100 W/m²) dan curtailment jaringan; pastikan seluruh item Punch List Category A tuntas 100% sebelum Commercial Operation Date (COD).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontrak EPC PLTS 50 MWp (CAPEX USD 36 juta) mensyaratkan uji PAC 15 hari dengan target PR_Tcorr ≥ 81,0% dan penalti LD_perf = USD 50.000 per 0,1% kekurangan; hasil uji mencapai 81,7% (surplus +0,7%, LD = USD 0) sehingga SLO dan COD terbit. Latihan: Hitung nilai LD jika PR uji hanya 80,6% dengan tarif penalti yang sama. Kunci: USD 200.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tahapan serah terima konstruksi (PAC/COD) dan SLO; uji garansi tahunan (FAC) selama masa operasi dibahas pada Bab 17A.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Permen ESDM No. 12/2021 tentang Klasifikasi, Kualifikasi, Akreditasi, dan Sertifikasi Usaha Jasa Penunjang Tenaga Listrik) dan (IEC 61724-1, 2017); meneruskan metrik PR dari Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui COD sementara dokumentasi as-built drawing dan uji proteksi anti-islanding belum lengkap disetujui oleh PLN dan LIT.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi As-Built, Digital Twin SCADA, dan Pengelolaan Garansi Konstruksi (DLP)</h3></summary>
  <p><strong>Brief:</strong> Menyerahkan paket data pembangkit yang utuh kepada tim O&amp;M untuk 25 tahun operasi.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun berkas serah terima teknis lengkap dan mengelola masa tanggung jawab cacat (Defect Liability Period).</p>
  <h4>Poin bahasan</h4>
  <p>Daftar dokumen wajib IEC 62446-1 (diagram satu garis SLD as-built, peta penomoran string, sertifikat uji pabrik/flash test data, manual O&amp;M), pemetaan serial number modul ke lokasi blok untuk klaim garansi, serta pemantauan selama Defect Liability Period (DLP 12–24 bulan) menuju Final Acceptance Certificate (FAC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DLP = masa pemeliharaan cacat kontraktor EPC (12–24 bulan); FAC = sertifikat penerimaan akhir setelah lolos uji kinerja tahun pertama/kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan kontraktor EPC menyerahkan tabel pemetaan digital (GIS/CAD) antara nomor seri barcode setiap modul dan kode string/combiner box agar klaim garansi degradasi atau cacat pabrikan dapat dilacak cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTS 20 MWp (35.000 modul), 18 modul batch tertentu mengalami delaminasi pada bulan ke-14 masa DLP (rasio cacat = 18/35.000 = 0,051%); seluruh 18 nomor seri langsung dilacak via peta GIS as-built untuk klaim garansi sebelum FAC. Latihan: Jika 2% modul cadangan disimpan untuk 35.000 modul, berapa unit cadangan wajib tersedia? Kunci: 700 modul.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dokumentasi serah terima EPC ke O&amp;M; tata kelola operasi harian selanjutnya dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (SNI IEC 62446-1, 2016) dan (SolarPower Europe, 2021); menutup siklus proyek konstruksi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan data flash test dan nomor seri modul hanya dalam bentuk ribuan halaman PDF terpisah tanpa basis data terindeks lokasi string.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Operasi, Pemeliharaan (O&amp;M), Pembersihan Soiling, dan Diagnostik Gangguan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas manajemen Operasi dan Pemeliharaan (O&amp;M) PLTS sepanjang 25–30 tahun masa operasi, mulai dari klasifikasi pemeliharaan, optimasi jadwal pembersihan debu (soiling), diagnostik drone termal, sehingga keselamatan kerja kelistrikan DC.</p>
  <details>
  <summary><h3>A. Strategi Pemeliharaan Preventif, Korektif, dan Prediktif Berbasis KPI Kontrak</h3></summary>
  <p><strong>Brief:</strong> Menjaga ketersediaan pembangkit &gt;99% dengan biaya O&amp;M tahunan yang efisien.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal pemeliharaan preventif tahunan, SLA pemeliharaan korektif, serta strategi suku cadang kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pilar O&amp;M (Preventive, Corrective, Predictive), jadwal inspeksi bulanan/kuartalan/tahunan (pengecekan torsi berkala, tes RCD, kalibrasi piranometer 2 tahunan, pemeliharaan gardu 20/150 kV), Service Level Agreement (SLA) waktu respons gangguan inverter/trafo, dan manajemen stok suku cadang (spare parts).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTTR = Mean Time To Repair (jam); MTBF = Mean Time Between Failures (jam); SLA_resp = batas waktu tanggap darurat (&lt;4–24 jam); OPEX_O&amp;M = biaya O&amp;M tahunan (USD/kWp/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tingkat stok suku cadang berdasarkan analisis kekritisan (mis. 1–2% modul cadangan tersimpan, 2–5% string inverter atau modul IGBT cadangan, serta sekering DC dan SPD siap pasang); hubungkan bonus/penalti kontrak O&amp;M pada Availability dan PR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 30 MWp (54.000 modul) menyimpan stok suku cadang 1,5% modul cadangan = 0,015 × 54.000 = 810 unit dan menargetkan Technical Availability ≥99,0% (batas waktu henti internal maksimal 0,01 × 8.760 = 87,6 jam/tahun). Latihan: Berapa batas jam henti tahunan jika Availability ditargetkan 99,5%? Kunci: 43,8 jam/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kerangka kerja manajemen O&amp;M dan SLA kontrak; aspek pembersihan permukaan modul dan inspeksi drone dirinci pada Bab 17B–17C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (SolarPower Europe, 2021) dan (IEC 62446-2, 2020); melanjutkan metrik ketersediaan dari Bab 12D.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyertakan modul cadangan dari tipe dan dimensi yang sama saat proyek selesai, sehingga 10 tahun kemudian sulit mengganti modul rusak karena ukuran sel generasi baru sudah berubah.</p>
  </details>
  <details>
  <summary><h3>B. Dinamika Soiling Tropis dan Optimasi Ekonomi Jadwal Pembersihan Modul</h3></summary>
  <p><strong>Brief:</strong> Menyeimbangkan biaya air dan tenaga pembersihan terhadap nilai energi yang hilang akibat debu dan kotoran burung.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung interval pembersihan optimal berdasarkan laju penumpukan debu harian dan tarif jual listrik.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis pengotoran di Indonesia (debu jalan tambang/pertanian, polusi perkotaan, lumut/jamur di iklim lembap, kotoran burung yang memicu hotspot), metode pembersihan (manual sikat lembut air demineralisasi, traktor sikat basah, robot kering bebas air), serta model optimasi biaya pembersihan vs kerugian pendapatan energi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_soil = laju kehilangan daya akibat soiling per hari (%/hari); C_clean = biaya 1 siklus pembersihan seluruh array (Rp); P_rev = nilai pendapatan listrik harian penuh (Rp/hari); T_opt = interval pembersihan optimal (hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model optimasi interval pembersihan: T_opt = √(2 · C_clean / (r_soil · P_rev)); bersihkan lebih sering pada musim kemarau saat r_soil melonjak dan tunda pembersihan jika prakiraan hujan lebat (&gt;10 mm) akan datang dalam 48 jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLTS 10 MWp (pendapatan kotor Rp60 juta/hari) mengalami laju soiling kemarau r_soil = 0,18%/hari (0,0018/hari) dengan biaya pembersihan Rp45 juta per siklus; T_opt = √(2 × 45.000.000 / (0,0018 × 60.000.000)) = √833 ≈ 29 hari sekali selama musim kemarau. Latihan: Hitung T_opt jika C_clean = Rp30 juta, r_soil = 0,15%/hari, dan P_rev = Rp50 juta/hari. Kunci: 28,3 hari (~28 hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi operasional pembersihan modul; pemodelan asumsi rugi soiling tahunan dalam simulasi awal dibahas pada Bab 11C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Ilse et al., 2019) dan (IEC 61724-1, 2017); menerapkan analisis ekonomi operasional untuk menekan capture losses Bab 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan modul di siang hari terik memakai air sumur dingin berkandungan kapur tinggi, memicu kejutan termal (thermal shock) pada kaca serta meninggalkan kerak mineral permanen.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Drone Termografi Udara (IEC TS 62446-3) dan Klasifikasi Anomali</h3></summary>
  <p><strong>Brief:</strong> Memindai ribuan modul surya secara cepat untuk menemukan cacat termal tanpa menghentikan operasi PLTS.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan misi penerbangan drone termal dan mengklasifikasikan tingkat keparahan anomali menurut IEC TS 62446-3.</p>
  <h4>Poin bahasan</h4>
  <p>Persyaratan misi drone (iradiasi POA ≥600 W/m², GSD termal ≤3 cm/piksel, sudut kamera 5–15° tegak lurus untuk hindari refleksi langit/matahari), identifikasi pola termal khas (1 sel panas, string terbuka lebih hangat seragam, 1/3 modul aktif dioda bypass, kotak sambung panas), serta klasifikasi prioritas tindakan Class 1–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GSD = Ground Sampling Distance (cm/piksel); ΔT_anom = beda suhu anomali terhadap sel referensi sehat (°C); Class 1/2/3 = tingkat urgensi perbaikan (observasi hingga matikan segera).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan penerbangan drone bersensor ganda (RGB + radiometrik LWIR) secara otonom; verifikasi setiap temuan dengan ΔT_anom &gt;10 °C (Class 2) atau &gt;30 °C / bahaya api (Class 3) melalui inspeksi manual kurva I-V di darat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemindaian drone LWIR pada PLTS 20 MWp dengan kamera resolusi 640×512 piksel di ketinggian 45 m menghasilkan GSD = 2,5 cm/piksel (memenuhi ≤3 cm/piksel) dan menemukan 2 konektor ΔT_anom = +42 °C (Class 3, batas &gt;30 °C) yang langsung diganti hari itu. Latihan: Jika tinggi terbang dinaikkan 2× lipat menjadi 90 m, berapa GSD-nya? Kunci: 5,0 cm/piksel.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemantauan prediktif berbasis drone termal; identifikasi tren degradasi dari data SCADA dibahas pada Bab 12E.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (IEC TS 62446-3, 2017) dan (SolarPower Europe, 2021); melengkapi inspeksi komisioning awal pada Bab 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpretasikan pantulan sinar matahari (sun glint) atau awan pada kaca modul sebagai hotspot sel karena sudut kamera drone tidak diatur dengan benar.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Gangguan Umum: Ground Fault, Arc Fault, PID, dan Kegagalan Inverter</h3></summary>
  <p><strong>Brief:</strong> Menelusuri akar masalah gangguan listrik lapangan secara sistematis agar waktu henti tetap minimal.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis gangguan isolasi tanah (ground fault), busur api (arc fault), PID, dan trip inverter.</p>
  <h4>Poin bahasan</h4>
  <p>Pelacakan gangguan isolasi tanah pagi hari lembap (&lt;1 MΩ), inspeksi busur api akibat cross-mating MC4 (Bab 6D), penerapan kotak pemulih PID malam hari (Bab 7C), serta analisis kode error inverter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_iso,trip = ambang trip isolasi inverter; V_PID = tegangan bias negatif terhadap tanah (−1.000 hingga −1.500 V); T_arc = suhu lokal busur api DC (&gt;3.000 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode bagi-dua (binary search) pada string yang mengalami ground fault di combiner box saat kondisi lembap pagi hari; periksa kecocokan merek konektor MC4 di seluruh titik sambungan lapangan untuk mencegah kebakaran busur api.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inverter 2 MW (64 string dalam 4 combiner box) trip pagi hari akibat R_iso = 0,18 MΩ (&lt; batas aman 1,0 MΩ); menggunakan metode binary search (log2(64) = 6 langkah isolasi cabang), teknisi menemukan 1 jalur kabel DC tergores hanya dalam 15 menit. Latihan: Berapa langkah binary search maksimum untuk melacak 1 string rusak di antara 32 string? Kunci: 5 langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penelusuran gangguan (troubleshooting) di sisi operasi; desain pencegahan PID di tingkat sel dan proteksi AFCI dibahas pada Bab 7C (PID) dan Bab 10E (AFCI).</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IEC 62446-2, 2020) dan (NREL, 2020); mengaplikasikan teori proteksi Bab 10 dalam praktik O&amp;M.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti atau menyambung konektor DC yang rusak dengan merek berbeda yang sekilas tampak cocok (cross-mating), menciptakan celah resistansi tinggi pemicu kebakaran DC.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Kerja Listrik DC Tegangan Tinggi, LOTO, dan Tanggap Darurat Kebakaran</h3></summary>
  <p><strong>Brief:</strong> Melindungi teknisi O&amp;M dan petugas pemadam kebakaran dari bahaya listrik DC yang terus aktif selama ada cahaya matahari.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prosedur Lockout/Tagout (LOTO) sistem PV serta protokol penanganan kebakaran PLTS.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan operasional LOTO ganda AC/DC sesuai karakteristik ketiadaan zero-crossing arus DC pada Bab 10E, prosedur LOTO ganda pada sisi AC dan DC, alat pelindung diri (APD) tahan busur api dan sarung tangan berisolasi Kelas 0/00, serta prosedur pemadaman kebakaran PV (tidak memutus kabel berbeban, menjaga jarak semprotan kabut air).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_DC,max = 1.500 V DC; PPE_Class = kelas sarung tangan isolasi (Class 00 hingga 500 V AC / 750 V DC; Class 0 hingga 1.000 V AC / 1.500 V DC sesuai IEC 60903 / ASTM D120); IE = Incident Energy (cal/cm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan arus string diturunkan ke nol (mematikan inverter lebih dulu sebelum membuka sakelar isolator DC) atau gunakan clamp meter sebelum melepas konektor DC; pasang penanda jalur kabel DC bertegangan di seluruh area bangunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi memeriksa combiner box 1.500 V DC (I_sc = 250 A) memakai sarung tangan isolasi Class 0 (rating 1.500 V DC) setelah memverifikasi arus DC = 0 A dengan clamp meter dan mengunci isolator 1.500 V dengan gembok LOTO pribadi. Latihan: Berapa batas tegangan DC maksimum sarung tangan Class 00, dan kelas apa yang wajib dipakai untuk 1.500 V DC? Kunci: 750 V DC untuk Class 00; sistem 1.500 V DC wajib memakai minimal Class 0 dilengkapi LOTO mati total.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas keselamatan kerja (K3) selama operasi dan tanggap darurat; peraturan standar pemasangan proteksi fisik telah diulas pada Bab 10 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (IEC 60903 / ASTM D120), (NFPA 70E, 2024), dan (BSN SNI 0225:2020 / PUIL 2020); menutup aspek K3 sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencabut konektor MC4 atau sekering DC di bawah beban arus penuh saat matahari terik, memicu kilatan busur api DC berkepanjangan yang melukai teknisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keekonomian Proyek PLTS, LCOE, TKDN, PPA, dan Pembiayaan Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan analisis finansial proyek PLTS skala komersial dan utilitas di Indonesia, mencakup perhitungan LCOE, dinamika struktur biaya CAPEX/OPEX, aturan TKDN dan regulasi PPA PLN (Perpres 112/2022), sehingga pembiayaan hijau.</p>
  <details>
  <summary><h3>A. Struktur CAPEX, OPEX, dan Tren Penurunan Biaya Investasi PLTS</h3></summary>
  <p><strong>Brief:</strong> Membedah komponen biaya modal dan biaya operasional untuk menyusun anggaran proyek yang realistis.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rincian CAPEX (EPC, lahan, interkoneksi) dan OPEX tahunan PLTS skala utilitas maupun industri.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen CAPEX (modul PV ~30–40%, inverter, struktur penyangga/tracker, pekerjaan sipil/elektrikal BOS, gardu induk &amp; transmisi interkoneksi, biaya pengembangan &amp; pembiayaan IDC), perbedaan biaya spesifik darat vs terapung vs atap, serta komponen OPEX (O&amp;M rutin, asuransi, sewa lahan, biaya administrasi SPV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CAPEX_spec = biaya investasi spesifik (USD/Wp atau Rp/Wp); OPEX_spec = biaya operasional tahunan (USD/kWp/tahun); IDC = Interest During Construction (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan biaya ke dalam mata uang USD (modul, inverter) dan IDR (sipil, tenaga kerja, perizinan) untuk memodelkan sensitivitas nilai tukar; hitung total investasi termasuk kontingensi (5–10%) dan IDC selama masa konstruksi 9–18 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek PLTS 50 MWp dengan CAPEX_spec = USD 0,72/Wp (total USD 36 juta: modul 35% = USD 12,6 juta; BOS &amp; sipil 40% = USD 14,4 juta; gardu 15% = USD 5,4 juta; IDC &amp; dev 10% = USD 3,6 juta) memiliki OPEX tahun-1 = 50.000 kWp × USD 9,5 = USD 475.000/tahun. Latihan: Hitung total CAPEX proyek 20 MWp pada USD 0,75/Wp. Kunci: USD 15 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas komponen biaya proyek PLTS skala utilitas; skema tarif ekspor-impor dan penghematan tagihan rumah tangga/komersial dibahas pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IRENA, 2024) dan (IESR, 2024); menjadi masukan angka biaya bagi perhitungan LCOE pada Bab 18B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan biaya investasi spesifik PLTS darat skala 100 MWp sebagai acuan proyek 1 MWp atau PLTS terapung, padahal skala kecil dan FPV membutuhkan biaya BOS per Wp 20–45% lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Levelized Cost of Electricity (LCOE), NPV, IRR, dan Sensitivitas WACC</h3></summary>
  <p><strong>Brief:</strong> Menghitung biaya produksi listrik rata-rata seumur hidup pembangkit untuk membandingkan daya saing PLTS terhadap pembangkit fosil.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung LCOE terdiskonto serta mengevaluasi kelayakan investasi melalui NPV, Equity IRR, dan analisis sensitivitas.</p>
  <h4>Poin bahasan</h4>
  <p>Formulasi LCOE berbasis nilai kini (discounted cash flow), pengaruh Weighted Average Cost of Capital (WACC) terhadap proyek padat modal berbiaya bahan bakar nol, sensitivitas LCOE terhadap iradiasi (kWh/kWp), degradasi tahunan, dan umur proyek 25–30 tahun, serta perbandingan dengan BPP listrik daerah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LCOE = biaya listrik terlevelisasi (USD/kWh atau Rp/kWh); r = tingkat diskonto WACC (%); E_t = produksi energi tahun ke-t (kWh); d = laju degradasi tahunan (%/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung LCOE = [I_0 + Σ_{t=1}^N OPEX_t / (1+r)^t] / [Σ_{t=1}^N E_0·(1−d)^{t−1} / (1+r)^t]; uji sensitivitas LCOE terhadap kenaikan WACC sebesar ±2% dan variasi P50/P90.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan CAPEX USD 720/kWp, OPEX USD 9,5/kWp/tahun, yield tahun-1 1.620 kWh/kWp, degradasi 0,5%/tahun, masa operasi 25 tahun, dan WACC riil 6,5%, LCOE proyek mencapai USD 0,044/kWh (≈Rp704/kWh pada kurs Rp16.000); jika WACC naik ke 9,5%, LCOE melonjak menjadi USD 0,055/kWh. Latihan: Jika CAPEX turun 10% sementara parameter lain tetap, bagaimana dampaknya terhadap LCOE secara proporsional? Kunci: LCOE turun sekitar 8–9%.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metrik keekonomian internal pembangkit; mekanisme penetapan harga jual listrik dalam kontrak PPA dibahas pada Bab 18C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Lazard, 2024) dan (IESR, 2024); menggabungkan keluaran energi Bab 11 dengan struktur biaya Bab 18A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung LCOE dengan membagi total biaya tanpa pendiskontoan (undiscounted LCOE), sehingga secara artifisial merendahkan biaya listrik PLTS hingga 30–40%.</p>
  </details>
  <details>
  <summary><h3>C. Regulasi PPA di Indonesia (Perpres 112/2022), Skema BOOT, dan Aturan TKDN</h3></summary>
  <p><strong>Brief:</strong> Memahami kerangka hukum transaksi jual beli tenaga listrik dengan PLN serta kewajiban Tingkat Komponen Dalam Negeri.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis struktur tarif patokan tertinggi Perpres 112/2022, alokasi risiko PPA, dan ketentuan TKDN terkini.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme harga patokan tertinggi (ceiling tariff) dalam Perpres No. 112 Tahun 2022 dengan faktor lokasi (F) tanpa eskalasi untuk PLTS hingga 25–30 tahun, skema Build-Own-Operate-Transfer (BOOT) vs BOO, klausul Deemed Generation pada PPA akibat curtailment jaringan PLN, serta penyesuaian aturan TKDN terbaru (Permenperin/relaksasi proyek strategis dan kapasitas perakitan modul domestik 4,8 GWp/tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tarif_PPA = tarif listrik tahun ke-1–10 dan ke-11–30 (sen USD/kWh); F_lok = faktor pengali wilayah; TKDN_% = persentase komponen lokal barang &amp; jasa (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kelayakan proyek terhadap batas atas tarif Perpres 112/2022 sesuai kapasitas blok (mis. &gt;20 MW vs 5–20 MW) dan faktor wilayah F; periksa kepatuhan syarat TKDN atau surat persetujuan relaksasi sebelum financial close.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek PLTS &gt;20 MW di Jawa-Bali (F_lok = 1,00) berpatokan Perpres 112/2022 memiliki batas atas tarif 6,95 sen USD/kWh (tahun 1–10) dan 4,17 sen USD/kWh (tahun 11–25), sehingga rata-rata tertimbang nominal 25 tahun adalah (10×6,95 + 15×4,17)/25 = 5,28 sen USD/kWh; pasokan modul diverifikasi dari kapasitas lokal 4,8 GWp/tahun. Latihan: Hitung tarif tahap 1 jika F_lok wilayah luar Jawa adalah 1,15. Kunci: 7,99 sen USD/kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas regulasi PPA utilitas dengan PLN dan kebijakan TKDN; aturan khusus skema PLTS Atap pelanggan PLN dibahas penuh pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Perpres No. 112/2022) dan (Kementerian Perindustrian / Kemenko Marves, 2024); menentukan kelayakan komersial proyek dari LCOE Bab 18B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tarif tahap 1 berlaku datar selama 25 tahun penuh dalam model finansial, padahal Perpres 112/2022 menurunkan tarif secara signifikan pada tahun ke-11 hingga akhir masa PPA.</p>
  </details>
  <details>
  <summary><h3>D. Pembiayaan Proyek (Project Finance), DSCR, dan Instrumen Pembiayaan Transisi Hijau</h3></summary>
  <p><strong>Brief:</strong> Menyusun struktur permodalan non-recourse agar proyek PLTS memperoleh pinjaman berbunga kompetitif.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Debt Service Coverage Ratio (DSCR) dan memanfaatkan instrumen pembiayaan hijau seperti JETP, Green Bond, dan karbon.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur Special Purpose Vehicle (SPV) dengan rasio utang-ekuitas (tipikal 70:30 hingga 80:20), metrik bankabilitas DSCR minimum pada skenario P50 dan P90, mekanisme Green Bonds / Sukuk Hijau dan pembiayaan konsesional (JETP/ETM/MDB), serta potensi pendapatan tambahan dari Sertifikat Energi Terbarukan (REC) atau kredit karbon (SPE-GRK).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DSCR = (EBITDA − Pajak) / (Pokok + Bunga Utang); D:E = rasio utang terhadap ekuitas; Tenor_utang = masa pinjaman (12–18 tahun); P90_1yr = dasar uji DSCR minimal ≥1,10–1,20x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan batas maksimum utang (debt sizing) berdasarkan nilai minimum dari rasio D:E dan batasan DSCR ≥1,25x pada kasus dasar P50 serta ≥1,10x pada kasus P90 satu tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek PLTS 50 MWp senilai USD 36 juta didanai 75% utang (USD 27 juta, tenor 15 tahun, bunga 6,2%) dan 25% ekuitas; pada arus kas P90 tahunan sebesar USD 3,15 juta dengan cicilan tahunan anuitas USD 2,82 juta, diperoleh DSCR_P90 = 3,15 / 2,82 = 1,12x (memenuhi syarat bank ≥1,10x). Latihan: Hitung DSCR jika EBITDA tahunan P90 adalah USD 3,40 juta dan cicilan utang USD 2,82 juta. Kunci: 1,21x.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas rekayasa finansial dan instrumen pendanaan proyek PLTS; nilai ekonomi dari penghematan emisi karbon dibahas kelestariannya di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (DNV GL, 2020) dan (Climate Bonds Initiative, 2023); menggunakan angka produksi energi P90 dari Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan persyaratan Debt Service Reserve Account (DSRA) selama 6 bulan cicilan dalam kebutuhan modal awal, menyebabkan kekurangan pendanaan saat financial close.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi Risiko Komersial, Nilai Tukar, Force Majeure, dan Asuransi Proyek PLTS</h3></summary>
  <p><strong>Brief:</strong> Mengalokasikan dan melindungi risiko finansial proyek selama masa konstruksi maupun operasi 25 tahun.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan matriks risiko proyek PLTS dan memilih polis asuransi teknis-finansial yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko ketidaksesuaian mata uang (pendapatan/pembayaran IDR berpatokan USD vs pinjaman USD), risiko pembebasan lahan dan keterlambatan interkoneksi PLN, klausul force majeure bencana alam (gempa, banjir, angin ekstrem), serta paket asuransi (CAR/EAR saat konstruksi, Operational All Risk, Business Interruption, dan asuransi garansi modul pihak ketiga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CAR/EAR = Construction/Erection All Risk; BI = Business Interruption (hari deductible); FX_hedge = lindung nilai kurs valuta asing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan setiap risiko ke pihak yang paling mampu mengendalikannya (kontraktor EPC untuk keterlambatan konstruksi, PLN untuk curtailment jaringan melalui Deemed Generation, asuransi untuk bencana alam ekstrem).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proyek PLTS 50 MWp berpendapatan rata-rata USD 2,2 juta/tahun (~USD 6.027/hari), polis Business Interruption dengan deductible 30 hari menanggung potensi kehilangan pendapatan selama masa tunggu perbaikan trafo 180 hari sebesar (180 − 30) × USD 6.027 = USD 904.050. Latihan: Hitung nilai klaim BI jika gangguan berlangsung 90 hari dengan deductible 30 hari dan pendapatan USD 5.000/hari. Kunci: USD 300.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen risiko komersial dan asuransi proyek; prosedur keselamatan fisik dan pencegahan kebakaran di tapak sudah dibahas pada Bab 14E dan Bab 17E.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IFC, 2015) dan (Swiss Re, 2022); melengkapi pilar keekonomian proyek pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan asuransi properti standar tanpa perluasan jaminan cuaca ekstrem dan gangguan bisnis (Business Interruption), sehingga arus kas cicilan utang terhenti jika trafo utama rusak menunggu pabrikasi 6 bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Dampak Lingkungan Siklus Hidup (LCA), EPBT, Penggunaan Lahan, dan Daur Ulang Modul Akhir Masa Pakai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan mengkaji keberlanjutan lingkungan menyeluruh dari energi surya: jejak karbon siklus hidup (LCA), waktu pengembalian energi (EPBT), pemanfaatan lahan ganda (agrivoltaik), serta teknologi daur ulang limbah modul PV (e-waste) di akhir masa pakai.</p>
  <details>
  <summary><h3>A. Life Cycle Assessment (LCA), Jejak Karbon (gCO₂-eq/kWh), dan Energy Payback Time (EPBT)</h3></summary>
  <p><strong>Brief:</strong> Mengukur manfaat bersih iklim PLTS dari penambangan kuarsa hingga pembongkaran pembangkit.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Energy Payback Time (EPBT) dan Energy Return on Energy Invested (EROI) suatu instalasi PLTS.</p>
  <h4>Poin bahasan</h4>
  <p>Empat fase LCA sesuai ISO 14040 (ekstraksi silikon/manufaktur, transportasi &amp; konstruksi, operasi 25–30 tahun, akhir masa pakai), penurunan energi manufaktur wafer c-Si berkat penipisan wafer (~140 µm) dan konsumsi silikon ~2,0 g/Wp, emisi siklus hidup PLTS (20–45 gCO₂-eq/kWh vs &gt;800 gCO₂-eq/kWh PLTU batu bara), serta rumus EPBT dan EROI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CED = Cumulative Energy Demand manufaktur &amp; BOS (kWh_prim/kWp); EPBT = waktu pengembalian energi (tahun); EROI = rasio energi dihasilkan seumur hidup terhadap energi terpakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung EPBT = CED / (E_annual / η_grid), dengan E_annual adalah produksi listrik tahunan per kWp dan η_grid adalah efisiensi konversi energi primer jaringan (~0,35–0,40); hitung EROI = Umur_operasi / EPBT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul TOPCon modern (CED total sistem = 3.200 kWh_prim/kWp) yang dipasang di Kupang menghasilkan E_annual = 1.750 kWh/kWp/tahun; dengan η_grid = 0,38, EPBT = 3.200 / (1.750 / 0,38) = 0,69 tahun (~8,3 bulan) dan EROI selama 30 tahun mencapai 43 kali lipat. Latihan: Hitung EPBT jika CED = 2.800 kWh_prim/kWp, E_annual = 1.600 kWh/kWp/tahun, dan η_grid = 0,40. Kunci: 0,70 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas analisis energi dan karbon siklus hidup PLTS; aspek limbah padat akhir masa pakai dibahas spesifik pada Bab 19D–19E.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (Fraunhofer ISE Photovoltaics Report, 2025) dan (IEA PVPS Task 12, 2020); membuktikan keunggulan iklim jangka panjang teknologi sel surya Bab 4–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data emisi manufaktur silikon tahun 2005 (&gt;100 gCO₂-eq/kWh) tanpa memperbarui konsumsi energi pabrik wafer modern yang kini memproduksi hampir seluruh modul dengan wafer 140 µm.</p>
  </details>
  <details>
  <summary><h3>B. Konservasi Lahan, Dampak Ekosistem Terestrial, dan Konsep Agrivoltaik (Agri-PV)</h3></summary>
  <p><strong>Brief:</strong> Menghilangkan konflik penggunaan lahan antara ketahanan energi dan ketahanan pangan di wilayah padat penduduk.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tata letak sistem Agrivoltaik yang mengoptimalkan fotosintesis tanaman sekaligus produksi listrik surya.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan lahan PLTS darat (~1,0–1,4 ha/MWp), dampak pengupasan tanah atas (topsoil) terhadap limpasan air dan keanekaragaman hayati, konsep Agrivoltaik (modul ditinggikan 2,5–4,5 meter atau jarak antar-baris diperlebar untuk traktor), serta tanaman yang cocok di bawah naungan parsial (sayuran daun, kopi, rempah, dan penggembalaan domba).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LER = Land Equivalent Ratio; H_clear = tinggi bebas struktur di atas tanah (m); PAR_crop = radiasi fotosintetik yang lolos ke tajuk tanaman (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi LER = (Hasil_panen_AgriPV / Hasil_panen_monokultur) + (Energi_AgriPV / Energi_PLTS_standar); desain tata letak disebut berhasil secara sinergis jika LER &gt; 1,2–1,6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lahan 1 hektar di dataran tinggi Jawa Barat menggunakan sistem Agri-PV berjarak baris 6 m dengan ketinggian 3 m mampu memproduksi listrik 72% dari PLTS konvensional sekaligus mempertahankan 85% hasil panen sayuran hortikultura (total LER = 0,72 + 0,85 = 1,57). Latihan: Hitung LER jika hasil panen Agri-PV 75% dan produksi listrik 80% dari standar. Kunci: 1,55.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemanfaatan lahan ganda darat dan ekologi terestrial; koeksistensi ruang air waduk dan perikanan dibahas pada Bab 15E.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (Dupraz et al., 2011) dan (Fraunhofer ISE, 2022); menawarkan solusi lahan untuk pengembangan PLTS masif di Pulau Jawa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunduli seluruh lapisan tanah subur (land clearing total) dan menutupinya dengan kerikil tanpa pertimbangan tata air, memicu erosi hebat saat musim hujan tropis.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Timbulan Limbah Modul PV Akhir Masa Pakai dan Zat Berbahaya (Pb, Cd)</h3></summary>
  <p><strong>Brief:</strong> Memperkirakan volume limbah elektronik PLTS Indonesia pada dekade 2040-an serta potensi pencemaran logam berat.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memproyeksikan timbulan limbah modul PV dan mengidentifikasi komponen bernilai maupun berisiko B3.</p>
  <h4>Poin bahasan</h4>
  <p>Masa pakai ekonomi 25–30 tahun serta aliran limbah dini (kerusakan transportasi, badai, penggantian dini / repowering), komposisi massa modul c-Si (~74% kaca, ~10% bingkai aluminium, ~6,5% polimer EVA/backsheet, ~3,5% silikon, ~1% tembaga, ~0,05% perak, serta timbal Pb dalam solder), dan isu kadmium-telurida (CdTe) pada modul film tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_mod = berat modul rata-rata (~65–75 ton/MWp); m_waste(t) = proyeksi massa limbah tahun ke-t (ton); fungsi distribusi Weibull kegagalan modul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proyeksikan volume limbah menggunakan distribusi Weibull (parameter bentuk α untuk masa pakai reguler ~5,37 dan kehilangan dini ~2,49) dikalikan bobot modul per MWp kapasitas terpasang historis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 1 GWp modul PV (m_mod = 68 ton/MWp → 68.000 ton total) terdiri atas 74% kaca (50.320 ton), 10% aluminium (6.800 ton), 3,5% silikon (2.380 ton), dan 0,05% perak (34 ton) yang wajib dikelola agar timbal (Pb) solder tidak mencemari tanah. Latihan: Hitung massa kaca dan aluminium dari proyek 50 MWp (70 ton/MWp). Kunci: 2.590 ton kaca dan 350 ton aluminium.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas karakterisasi komposisi limbah dan proyeksi volume akhir masa pakai; teknologi pemisahan material dibahas pada Bab 19D.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (IRENA &amp; IEA-PVPS, 2016) dan (Weckend et al., 2016); mengaitkan komposisi sel dan material Bab 4–6 dengan manajemen pasca-pakai.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang modul PV pecah ke tempat pembuangan akhir (TPA) terbuka tanpa penanganan, berisiko melindikan timbal (Pb) dari pita solder sel ke air tanah.</p>
  </details>
  <details>
  <summary><h3>D. Teknologi Daur Ulang Modul PV: Mekanis, Termal, Kimiawi, dan Pemulihan Material Bernilai</h3></summary>
  <p><strong>Brief:</strong> Memulihkan kaca murni, silikon, perak, dan tembaga dari modul bekas dengan tingkat kemurnian tinggi.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan proses daur ulang tingkat dasar (bulk recycling) dengan daur ulang kemurnian tinggi (high-value recycling).</p>
  <h4>Poin bahasan</h4>
  <p>Tahapan pembongkaran (pelepasan bingkai aluminium dan kotak sambung secara mekanis), pemisahan enkapsulan EVA (delaminasi termal/pirolisis, pelarutan kimia, atau pemotongan bilah panas/hot-knife), proses bulk mechanical crushing vs pemulihan kimiawi perak (Ag) dan silikon kelas surya, serta standar efisiensi daur ulang Uni Eropa WEEE (&gt;85% pemulihan, &gt;80% daur ulang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η_rec = tingkat pemulihan massa material (% massa modul); C_Ag = kandungan perak (~0,5 g/kg modul); T_pyro = suhu pirolisis EVA (450–500 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan alur proses: (1) Lepas bingkai Al &amp; junction box -&gt; (2) Pisahkan lembaran kaca utuh melalui delaminasi termal/hot-knife -&gt; (3) Ekstraksi tembaga dan perak melalui pelindian asam terkendali (hydrometallurgy) -&gt; (4) Pemurnian silikon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fasilitas high-value recycling yang mengolah 1.000 ton modul bekas (740 ton kaca, 100 ton aluminium, 0,5 ton perak) dengan η_rec 95% kaca/Al dan 90% Ag memulihkan 703 ton kaca murni, 95 ton aluminium, dan 450 kg perak, serta ditambah ~30 ton silikon, ~9 ton tembaga, dan ~25 ton pemulihan termal/fraksi lain sehingga total pemulihan mencapai ~862 ton (&gt;85% standar WEEE). Latihan: Berapa kg perak terpulihkan dari 200 ton modul bekas (0,5 g/kg) pada efisiensi 90%? Kunci: 90 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas proses teknik daur ulang modul surya; kerangka regulasi tanggung jawab produsen dan ekonomi sirkular dibahas pada Bab 19E.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu (IEA PVPS Task 12, 2022) dan (Chowdhury et al., 2020); menjadi penutup teknis siklus hidup material modul surya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan mesin penghancur (shredder) langsung terhadap seluruh modul utuh beserta kaca dan plastik EVA-nya, sehingga mencampur material dan menurunkan drastis nilai ekonomi kaca maupun silikon.</p>
  </details>
  <details>
  <summary><h3>E. Regulasi Extended Producer Responsibility (EPR), Repowering, dan Peta Jalan PLTS Indonesia</h3></summary>
  <p><strong>Brief:</strong> Menyiapkan tata kelola ekonomi sirkular untuk mendukung target transisi energi bersih Indonesia jangka panjang.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan skema EPR bagi produsen/importir modul dan strategi repowering PLTS yang menua.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep Extended Producer Responsibility (EPR) dalam pengelolaan limbah B3/elektronik (PP No. 22/2021 dan regulasi KLHK), pembentukan dana cadangan dekomisioning sejak awal proyek PPA, opsi perpanjangan umur vs repowering PLTS berumur &gt;20 tahun dengan modul efisiensi tinggi di lahan dan gardu induk eksisting, serta peta jalan menuju target RUPTL 2025–2034 (52,9 GW EBT) dan program PLTS 100 GWp.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost_decom = cadangan biaya pembongkaran dan daur ulang di tahun ke-25 (USD/kWp); ΔP_repower = potensi lonjakan kapasitas tapak eksisting lewat repowering (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisihkan cadangan biaya dekomisioning (dikurangi nilai jual sisa aluminium/tembaga) ke dalam escrow fund sejak tahun ke-15 operasi; evaluasi repowering jika efisiensi modul lama (&lt;16%) dapat diganti modul &gt;24% pada area tapak dan gardu induk yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tapak PLTS 10 MWp generasi awal (modul efisiensi 15%, luas 15 ha) yang direpowering pada tahun ke-22 menggunakan modul TOPCon/tandem 25% mampu menaikkan kapasitas di lahan dan infrastruktur gardu yang sama menjadi ~16,5 MWp sekaligus mendaur ulang 680 ton modul lama secara tersertifikasi. Latihan: Jika tapak 10 MWp lama (efisiensi 15%) direpowering memakai modul efisiensi 24% pada luas yang sama, berapa kapasitas barunya? Kunci: 16 MWp.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kebijakan ekonomi sirkular, repowering, dan posisi strategis PLTS dalam bauran energi nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk (KLHK / PP No. 22/2021), (Kementerian ESDM RUPTL 2025–2034), dan (IRENA, 2024); menyatukan seluruh perjalanan teknis-ekonomi-lingkungan dari Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun model keekonomian 25–30 tahun dengan asumsi biaya pembongkaran akhir proyek (decommissioning) sebesar nol, sehingga membebani pemilik aset atau pemerintah daerah dengan limbah modul di akhir kontrak PPA.</p>
  </details>
</details>
