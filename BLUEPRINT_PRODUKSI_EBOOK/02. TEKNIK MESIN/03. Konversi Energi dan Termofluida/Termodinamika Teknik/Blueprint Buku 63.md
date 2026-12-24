<h1>Cairan yang Berubah Fase: Zat Murni dan P-v-T</h1>

<h2>Daftar Bab Buku 63</h2>

<p><strong>Batas Cakupan:</strong> Termodinamika zat murni: diagram P-v, T-v, P-T; sifat uap dan cair jenuh; tabel uap (superheated dan saturated); kualitas uap x; cairan terkompresi (subcooled); diagram T-s dan h-s (Mollier); persamaan van der Waals pengantar versus gas ideal; persamaan kubik (Redlich–Kwong, Soave) sekilas; Maxwell relations untuk sifat; uap air sebagai contoh utama. TIDAK membahas detail tabulasi uap superheated (di luar 12 bidang: data standar industri), tidak membahas fluida kriogenik khusus (belum dialokasikan, kandidat buku baru), dan tidak membahas formulasi properti gas mixtures (belum dialokasikan, kandidat buku baru).</p>

<p><strong>Identitas Berkas:</strong> Bidang 02. TEKNIK MESIN | Cabang 03. Konversi Energi dan Termofluida | Rumpun Termodinamika Teknik | Kode BP63 (No. 224). Berkas ini adalah cetak biru terstruktur (18 bab, 91 subbab) untuk produksi buku teks termodinamika zat murni berbahasa Indonesia baku.</p>

<details>
<summary><h2>Bab 1: Konsep Zat Murni, Fase, dan Postulat Keadaan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini meletakkan fondasi ontologis termodinamika zat murni sebelum memasuki diagram dan tabel sifat air. Pembahasan dibatasi pada sistem terkompresibel sederhana tanpa efek gerak, gravitasi, magnetik, maupun listrik, dan mengarahkan posisi buku terhadap BP61, BP62, BP64, serta BP65.</p>

  <details>
  <summary><h3>A. Definisi Zat Murni dan Homogenitas Kimia</h3></summary>

  <p><strong>Catatan:</strong> Membedakan keseragaman komposisi kimia dari keseragaman fase fisik pada fluida kerja rekayasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan apakah suatu fluida kerja (air cair-uap, udara kering, atau campuran dua cairan tak larut) memenuhi syarat zat murni berdasarkan keseragaman komposisi kimia di seluruh bagian sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria komposisi kimia tetap dan homogen sebagai syarat utama zat murni</li>
    <li>Contoh zat murni berfase tunggal (nitrogen gas) dan berfase ganda (campuran air cair dan uap air)</li>
    <li>Pengecualian untuk campuran yang mengalami perubahan fasa berbeda komposisi seperti udara cair-gas</li>
    <li>Perbandingan zat murni terhadap larutan garam dan fluida refrigeran zeotropik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zat murni: materi dengan komposisi kimia tetap dan seragam di seluruh ruang sistem; fase: daerah materi yang memiliki susunan molekul dan sifat fisik seragam; homogenitas kimia (tetap meski dua fase hadir bersamaan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua tahap: (1) identifikasi spesi kimia pada tiap fase (apakah fraksi massa komponen identik?); (2) bila berubah saat mendidih atau mengembun (seperti udara mencair karena perbedaan titik didih N₂ 77,4 K dan O₂ 90,2 K), sistem tidak diperlakukan sebagai zat murni tunggal (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki berisi 2 kg air cair dan 0,5 kg uap air pada 100 °C adalah zat murni karena kedua fase tersusun atas molekul H₂O yang identik; sebaliknya, campuran air dan minyak pelumas bukan zat murni karena komposisi kimianya berbeda antar lapisan. Latihan: Tentukan status zat murni untuk (a) gas CO₂ murni dalam silinder, (b) campuran air dan es batu, dan (c) campuran udara kering dengan udara yang mengembun sebagian pada −190 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas termodinamika larutan non-ideal atau kesetimbangan uap-cair campuran biner (ranah kimia fisik di luar BP63).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan awal bagi Subbab 1B (fase dan mikrostruktur) dan merujuk posisi BP61 yang telah memperkenalkan sistem tertutup serta energi dalam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap campuran air dan uap bukan zat murni hanya karena tampil sebagai dua wujud berbeda, padahal kedua fase memiliki rumus kimia H₂O yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Tiga Fase Utama dan Transisi Antarfase</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan jarak antarmolekul, energi ikat, dan perilaku makroskopik padat, cair, serta gas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perubahan susunan molekul selama peleburan, penguapan, kondensasi, pembekuan, sublimasi, dan deposisi pada air serta kaitannya dengan perubahan volume spesifik dan entalpi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kisi kristal es (padat), mobilitas lokal air cair, dan kebebasan translasi uap air (gas)</li>
    <li>Enam arah transisi fase dan tanda perpindahan kalor (menyerap vs melepas energi)</li>
    <li>Anomali kerapatan es (ρ ≈ 917 kg/m³ pada 0 °C) dibanding air cair (ρ ≈ 999,8 kg/m³)</li>
    <li>Pengaruh tekanan eksternal terhadap kebebasan molekul melepaskan diri menjadi fase gas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Padat: jarak antarmolekul kecil dengan kisi tetap; cair: ikatan sementara dengan volume hampir tak terkompresi; gas: jarak antarmolekul besar tanpa bentuk tetap; kerapatan ρ = m/V (kg/m³) dan volume spesifik v = 1/ρ (m³/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lonjakan volume spesifik saat berubah fase menggunakan Δv = v_akhir − v_awal. Pada pembekuan air 1 kg pada 0 °C, Δv = (1/917) − (1/999,8) = +9,03 × 10⁻⁵ m³/kg, menunjukkan pemuaian sekitar 9,0% (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air cair 1 kg pada 100 °C dan 101,325 kPa memiliki v_f = 0,001043 m³/kg; ketika seluruhnya menguap menjadi uap jenuh, v_g = 1,672 m³/kg sehingga volumenya membesar sekitar 1.603 kali lipat. Latihan: Hitung persentase perubahan volume jika 2 kg es pada 0 °C mencair seluruhnya menjadi air cair pada suhu dan tekanan yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fase plasma atau sifat kuantum air pada tekanan ekstrem di atas 1 GPa.</p>

  <h4>Keterkaitan</h4>
  <p>Mendahului pembahasan kurva tekanan-suhu di Bab 5 (sublimasi) dan proses pemanasan tekanan tetap di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa semua zat memuai saat membeku seperti air; sebagian besar logam dan fluida hidrokarbon justru menyusut saat memadat.</p>

  </details>

  <details>
  <summary><h3>C. Postulat Keadaan untuk Zat Terkompresibel Sederhana</h3></summary>

  <p><strong>Catatan:</strong> Menentukan jumlah minimum sifat intensif independen guna mengunci keadaan termodinamika secara unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan postulat keadaan untuk memeriksa apakah sepasang sifat termodinamika (seperti T dan P, atau P dan v) cukup untuk menentukan seluruh sifat lain suatu zat murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sifat intensif (T, P, v, u, h, s) dan ekstensif (m, V, U, H, S)</li>
    <li>Bunyi postulat keadaan: dua sifat intensif independen untuk zat terkompresibel sederhana</li>
    <li>Syarat independensi sifat: kasus T dan P yang saling bergantung di dalam daerah dua fase</li>
    <li>Pemanfaatan pasangan alternatif (T, v), (P, v), (P, h), atau (T, x) saat terjadi perubahan fase</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat intensif: tidak bergantung pada massa; sifat spesifik (huruf kecil): sifat ekstensif dibagi massa m. Postulat keadaan: n_independen = 2 untuk sistem terkompresibel sederhana (Moran dkk., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi keadaan: (1) pastikan sistem tanpa kerja listrik/magnetik/permukaan signifikan; (2) periksa apakah kedua sifat yang diketahui bebas secara termodinamika; (3) jika kedua sifat adalah T dan P, cek apakah T = T_sat(P). Bila ya, keadaan berada di daerah dua fase sehingga diperlukan sifat ketiga seperti v, x, atau h.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan (P = 100 kPa, T = 99,61 °C) tidak cukup untuk menentukan entalpi air karena air dapat berupa cair jenuh (h_f = 417,51 kJ/kg), uap jenuh (h_g = 2.675,0 kJ/kg), atau campuran apa pun di antaranya. Latihan: Tentukan apakah pasangan (a) T = 150 °C dan v = 0,10 m³/kg, serta (b) P = 200 kPa dan T = 120,21 °C sudah mengunci keadaan uap air secara tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan aturan fase Gibbs umum untuk sistem multikomponen (hanya satu komponen murni di BP63).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama sebelum membaca tabel uap di Bab 7–10 dan menggunakan kualitas uap x di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan T dan P selalu independen di seluruh bidang fase, sehingga salah mengambil nilai tabel ketika fluida sedang mendidih.</p>

  </details>

  <details>
  <summary><h3>D. Titik Jenuh, Tekanan Jenuh, dan Temperatur Jenuh</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pasangan korespondensi unik antara suhu dan tekanan selama proses perubahan fase cair-uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan makna T_sat(P) dan P_sat(T) serta memprediksi arah pergeseran titik didih air ketika tekanan operasi dinaikkan atau diturunkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi temperatur jenuh T_sat pada tekanan tertentu dan tekanan jenuh P_sat pada suhu tertentu</li>
    <li>Kurva tekanan uap air: tren kenaikan eksponensial P_sat terhadap T_sat</li>
    <li>Aplikasi tekanan tinggi pada ketel uap pembangkit dan panci bertekanan (pressure cooker)</li>
    <li>Aplikasi vakum parsial pada kondensor turbin uap dan penguapan suhu rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_sat: suhu saat zat murni mulai berubah fase pada tekanan P yang diberikan; P_sat: tekanan saat zat murni mulai berubah fase pada suhu T yang diberikan; satuan SI: K atau °C untuk T, kPa atau MPa untuk P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan prediksi fase awal: jika P diketahui dan T_aktual kurang dari T_sat(P), zat berupa cairan terkompresi; jika T_aktual lebih dari T_sat(P), zat berupa uap panas lanjut. Sebaliknya, jika T diketahui dan P_aktual lebih dari P_sat(T), zat berupa cairan terkompresi (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air pada tekanan atmosfer standar 101,325 kPa memiliki T_sat = 99,97 °C (dibulatkan 100 °C). Pada puncak gunung dengan P = 70 kPa, air mendidih pada T_sat = 89,93 °C sehingga waktu pemasakan lebih lama; pada ketel industri P = 10 MPa, T_sat melonjak hingga 311,00 °C. Latihan: Dengan mengacu data IAPWS-IF97, tentukan apakah air pada 50 °C dan 5 kPa berada pada fase cair atau uap jika P_sat(50 °C) = 12,35 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus empiris Antoine atau Wagner untuk P_sat(T); bentuk teoretis Clausius–Clapeyron diperkenalkan pada Bab 5 dan diturunkan di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam pemetaan proses isobarik pada Bab 2 serta pembacaan tabel jenuh suhu dan tekanan di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan istilah titik didih normal (selalu pada 1 atm) dengan temperatur jenuh (berubah mengikuti tekanan sistem aktual).</p>

  </details>

  <details>
  <summary><h3>E. Peta Buku dan Batas Cakupan terhadap Buku Tetangga</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan alur belajar dari geometri P-v-T menuju tabel uap, persamaan keadaan kubik, dan hubungan Maxwell.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan posisi materi zat murni BP63 terhadap topik Hukum I (BP61), Hukum II (BP62), Gas Ideal (BP64), dan Aliran Tunak (BP65) tanpa tumpang tindih bahasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta alur 4 blok utama BP63: diagram fase (Bab 2–6), tabel uap & diagram energi (Bab 7–12), EOS nyata (Bab 13–15), dan relasi diferensial sifat (Bab 16–18)</li>
    <li>Alasan uap air dipilih sebagai fluida acuan utama (ketersediaan data IAPWS-IF97 dan dominasi di pembangkit uap)</li>
    <li>Pembedaan ruang lingkup dengan BP61 (neraca energi), BP62 (entropi & Carnot), BP64 (gas ideal & politropik), BP65 (nosel/turbin/kompresor)</li>
    <li>Daftar pengecualian tegas: tabulasi penuh superheated industri, fluida kriogenik khusus, dan campuran gas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IAPWS-IF97: formulasi industri standar internasional 1997 untuk sifat termodinamika air dan uap air (IAPWS, 2007); EOS: Equation of State (persamaan keadaan f(P,v,T) = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks pembatas: (1) jika pertanyaan menanyakan cara mencari v, u, h, s air dari dua sifat yang diketahui, gunakan BP63; (2) jika menghitung kerja poros turbin atau efisiensi isentropik, rujuk BP62/BP65; (3) jika memodelkan udara kering sebagai gas ideal politropik, rujuk BP64.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menganalisis air umpan ketel 15 MPa, penentuan sifat h dan v dilakukan dengan prosedur BP63, sedangkan perhitungan laju kalor masuk ruang bakar merupakan cakupan BP61. Latihan: Petakan empat pertanyaan teknis berikut ke buku yang paling tepat (BP61, BP62, BP63, BP64, atau BP65): (a) mencari kualitas uap keluaran turbin dari nilai s, (b) menghitung efisiensi Carnot, (c) menghitung tekanan akhir kompresi politropik udara, (d) menghitung daya poros turbin aliran tunak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian Hukum I/II ataupun turunan SFEE yang sudah tuntas pada BP61, BP62, dan BP65.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kompas navigasi untuk Bab 2 hingga Bab 18 dan dirangkum kembali dalam protokol terpadu pada Subbab 18E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan soal siklus daya Rankine penuh hanya dengan data sifat di BP63 tanpa memakai neraca energi BP61 dan aliran tunak BP65.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Proses Perubahan Fase Air pada Tekanan Konstan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelusuri eksperimen konseptual piston-silinder air dari kondisi dingin hingga uap panas lanjut pada tekanan tetap. Analisis berhenti pada sifat keadaan dan kalor laten penguapan tanpa menghitung kerja poros perangkat aliran tunak (ranah BP65).</p>

  <details>
  <summary><h3>A. Cairan Terkompresi (Subcooled) menuju Cair Jenuh</h3></summary>

  <p><strong>Catatan:</strong> Mengamati kenaikan suhu air cair sebelum gelembung uap pertama terbentuk pada tekanan tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeskripsikan perubahan suhu, volume spesifik, dan energi molekul ketika air cair terkompresi dipanaskan secara isobarik menuju titik cair jenuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi alat piston-silinder tanpa gesekan bermassa tetap pada P = 101,325 kPa</li>
    <li>Keadaan awal air cair 20 °C (subcooled/compressed liquid): T kurang dari T_sat(P) dan P lebih dari P_sat(T)</li>
    <li>Kenaikan volume spesifik yang sangat kecil (~4,2%) saat suhu air naik dari 20 °C ke 100 °C</li>
    <li>Transisi ke keadaan cair jenuh (saturated liquid): tepat ketika molekul pertama siap menguap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cairan terkompresi (subcooled liquid): cairan yang belum siap menguap pada tekanan/suhu operasinya; keadaan cair jenuh ditandai indeks f (v_f, u_f, h_f, s_f); derajat subcooling: ΔT_sub = T_sat(P) − T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan kalor sensibel cair pada tekanan tetap: q_sens ≈ c_p,cair (T_sat − T_awal), dengan c_p air cair ≈ 4,184 kJ/(kg·K) di sekitar suhu ruang-didih (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memanaskan 1 kg air dari 20 °C ke cair jenuh 99,97 °C pada 1 atm memerlukan kalor q ≈ 4,184 × (99,97 − 20) ≈ 334,6 kJ/kg, sedangkan volume spesifiknya hanya berubah dari 0,001002 m³/kg menjadi 0,001043 m³/kg (+4,1%). Latihan: Hitung derajat subcooling dan taksiran kalor sensibel untuk membawa 3 kg air dari 30 °C menuju cair jenuh pada tekanan 101,325 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaruh tegangan permukaan gelembung (nukleasi heterogen) yang dibahas pada buku perpindahan kalor didih.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi T_sat dari Subbab 1D dan menjadi langkah pertama sebelum daerah campuran dua fase di Subbab 2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suhu air pada tekanan 1 atm tidak memengaruhi volumenya sama sekali; meskipun kecil, pemuaian termal 4% penting pada desain bejana tertutup.</p>

  </details>

  <details>
  <summary><h3>B. Daerah Campuran Cair-Uap Jenuh pada Suhu Konstan</h3></summary>

  <p><strong>Catatan:</strong> Memahami mengapa temperatur berhenti naik selama air mendidih walaupun kalor terus disuplai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme penyerapan kalor pada suhu konstan selama penguapan dan mengidentifikasi ciri makroskopik keadaan campuran jenuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelembung uap yang naik menembus fase cair dan kesetimbangan termal cair-uap pada T = T_sat</li>
    <li>Pengalihan energi termal dari energi kinetik translasi molekul (suhu) menjadi energi ikat antarmolekul</li>
    <li>Lonjakan volume spesifik drastis sehingga piston bergerak naik jauh selama fase pendidihan</li>
    <li>Kesamaan nilai T dan P untuk seluruh rasio cair-uap dari tetes terakhir hingga gelembung pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Campuran cair-uap jenuh (saturated liquid-vapor mixture): keadaan dua fase di mana cair dan uap berada dalam kesetimbangan pada (P_sat, T_sat); sifat campuran merupakan rata-rata berbobot massa kedua fase.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kestabilan suhu: selama P dijaga konstan oleh berat piston, suplai kalor δq lebih dari 0 menghasilkan dT = 0 tetapi dv lebih dari 0 dan dh lebih dari 0 hingga seluruh cairan berubah menjadi uap jenuh (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat separuh massa air 1 kg pada 100 kPa telah menguap (x = 0,50), suhu tetap 99,61 °C, tetapi volume silinder melonjak dari 0,001043 m³ menjadi 0,8476 m³ (lebih dari 812 kali volume awal cair jenuh). Latihan: Jelaskan secara molekuler mengapa termometer di atas air mendidih pada wadah terbuka tetap membaca sekitar 100 °C meskipun api kompor diperbesar.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menurunkan rumus linear kualitas uap x (dibahas lengkap secara kuantitatif pada Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Membangun intuisi fisik untuk segmen garis datar pada diagram T-v (Bab 3) dan diagram P-v (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai bahwa menaikkan laju pemanasan kompor pada panci terbuka akan menaikkan suhu air mendidih di atas 100 °C; nyatanya hanya laju penguapan yang meningkat.</p>

  </details>

  <details>
  <summary><h3>C. Uap Jenuh menuju Uap Panas Lanjut (Superheated Vapor)</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri pemanasan lanjutan fase gas setelah seluruh tetes cairan habis menguap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat uap jenuh kering dari uap panas lanjut serta menghitung derajat panas lanjut (superheat) suatu aliran uap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan uap jenuh (saturated vapor, indeks g): tepat saat tetes cairan terakhir menguap</li>
    <li>Pemanasan lanjut pada tekanan konstan: suhu mulai naik kembali diikuti ekspansi volume spesifik</li>
    <li>Derajat superheat ΔT_sup sebagai parameter keamanan agar turbin uap tidak terkena erosi tetes air</li>
    <li>Kecenderungan uap panas lanjut jauh dari titik kritis untuk mendekati perilaku gas ideal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uap jenuh (saturated vapor): uap tepat di ambang kondensasi; uap panas lanjut (superheated vapor): uap dengan T lebih dari T_sat(P) atau P kurang dari P_sat(T); derajat panas lanjut: ΔT_sup = T − T_sat(P).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan derajat superheat: (1) baca T_sat pada tekanan operasi P; (2) pastikan T lebih dari T_sat; (3) hitung ΔT_sup = T − T_sat (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketel pembangkit bertekanan P = 1 MPa (T_sat = 179,88 °C), uap yang dipanaskan lebih lanjut hingga T = 300 °C memiliki derajat superheat ΔT_sup = 300 − 179,88 = 120,12 °C. Latihan: Jika uap air berada pada tekanan 0,5 MPa (T_sat = 151,83 °C) dan bersuhu 220 °C, tentukan status fasenya dan hitung derajat panas lanjutnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan pemanas lanjut (superheater) secara perpindahan kalor radiatif/konvektif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar identifikasi kondisi uap pada tabel superheated (Bab 9) dan diagram T-s/Mollier (Bab 11–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut uap pada suhu di atas 100 °C otomatis sebagai uap panas lanjut tanpa mengecek tekanan; pada P = 1 MPa, uap 150 °C masih berupa air cair terkompresi.</p>

  </details>

  <details>
  <summary><h3>D. Entalpi Penguapan (Kalor Laten h_fg) dan Ketergantungan Tekanan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis besarnya energi yang diserap untuk menguapkan 1 kg zat pada berbagai tingkat tekanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memaknai h_fg = h_g − h_f secara fisis serta menjelaskan mengapa nilai h_fg air mengecil saat tekanan naik hingga bernilai nol pada titik kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kalor laten penguapan h_fg dan hubungannya dengan perubahan energi dalam u_fg serta kerja batas P·v_fg</li>
    <li>Besarnya h_fg air pada 1 atm (≈2.256,5 kJ/kg) dibanding kalor sensibel pemanasan 0→100 °C (≈419 kJ/kg)</li>
    <li>Tren penurunan h_fg seiring kenaikan tekanan menuju titik kritis (22,064 MPa, h_fg = 0)</li>
    <li>Implikasi energi bagi efisiensi penguapan ketel uap tekanan tinggi dan sistem uap industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalor laten penguapan: h_fg = h_g − h_f (kJ/kg); energi dalam penguapan: u_fg = u_g − u_f; relasi identitas entalpi: h_fg = u_fg + P(v_g − v_f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi konsistensi nilai tabel menggunakan identitas h_fg = u_fg + P·v_fg dengan satuan P dalam kPa dan v dalam m³/kg agar hasil P·v dalam kJ/kg (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P = 100 kPa, u_fg = 2.088,2 kJ/kg dan v_fg = 1,6931 m³/kg, sehingga kerja ekspansi P·v_fg = 100 × 1,6931 = 169,3 kJ/kg, menghasilkan h_fg = 2.088,2 + 169,3 = 2.257,5 kJ/kg. Pada P = 10 MPa, h_fg menyusut menjadi 1.317,8 kJ/kg, dan pada titik kritis 22,064 MPa tepat 0 kJ/kg. Latihan: Jelaskan mengapa pada P = 10 MPa fraksi kerja ekspansi P·v_fg jauh lebih kecil dibanding pada 100 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi empiris Watson untuk estimasi h_fg hidrokarbon non-air.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke persamaan Clapeyron (Bab 5 dan Bab 17) yang mengaitkan h_fg dengan kemiringan kurva dP/dT.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kalor yang dibutuhkan untuk menguapkan air dalam bejana kaku menggunakan h_fg padahal proses volume tetap menggunakan u_fg.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Percobaan Isobarik pada 1 atm dan 10 bar</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan dua lintasan pemanasan tekanan konstan untuk melihat perubahan skala suhu, volume, dan lebar daerah dua fase.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perbandingan kuantitatif perubahan v_f, v_g, T_sat, dan v_fg antara tekanan 1 atm (0,101 MPa) dan 10 bar (1,0 MPa).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan T_sat dari 99,97 °C (1 atm) menjadi 179,88 °C (1,0 MPa)</li>
    <li>Penyempitan lebar segmen datar Δv = v_g − v_f dari 1,671 m³/kg menjadi 0,193 m³/kg</li>
    <li>Pertumbuhan moderat volume cair jenuh v_f dari 0,001043 ke 0,001127 m³/kg</li>
    <li>Pergerakan titik didih dan titik embun yang membentuk cikal bakal kubah kejenuhan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan atmosfer standar: 1 atm = 101,325 kPa = 1,01325 bar; tekanan 10 bar = 1.000 kPa = 1,0 MPa; penyempitan rentang fase: rasio v_fg(P₂)/v_fg(P₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan empat sifat kunci (T_sat, v_f, v_g, h_fg) pada dua tekanan P₁ dan P₂, lalu amati tanda perubahan masing-masing sifat saat tekanan dinaikkan (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat tekanan naik hampir 10 kali lipat dari 0,10 MPa ke 1,0 MPa, T_sat naik sekitar 80 °C, v_g menyusut dari 1,6941 m³/kg ke 0,19436 m³/kg (turun 88,5%), sedangkan v_f hanya naik 8,1%. Latihan: Prediksi secara kualitatif bagaimana lebar garis datar pada sumbu v jika percobaan diulang pada tekanan 15 MPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kestabilan termohidrolik aliran didih dua fase di dalam pipa boiler.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi transisi langsung menuju konstruksi lengkap diagram T-v dan kubah kejenuhan pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan tekanan menurunkan volume cair jenuh v_f lebih cepat daripada kenaikan suhu; pada air di bawah titik kritis, efek pemuaian termal mendominasi sehingga v_f sedikit naik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Diagram T-v dan Kurva Kubah Kejenuhan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan banyak lintasan isobarik menjadi peta T-v lengkap beserta kurva kubah kejenuhan dan titik kritis. Fokusnya adalah geometri proyeksi dua dimensi T-v dan navigasi lintasan proses dasar.</p>

  <details>
  <summary><h3>A. Konstruksi Keluarga Garis Isobar pada Bidang T-v</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan hasil pemanasan tekanan tetap bertingkat menjadi satu peta fase T-v yang utuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar sketsa diagram T-v air dengan minimal tiga tingkat garis isobar (misalnya 0,1 MPa, 1 MPa, dan 10 MPa) secara proporsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal temperatur T (skala linear) dan sumbu horizontal volume spesifik v (sering ditampilkan logaritmik)</li>
    <li>Pola naik landai pada daerah cair, mendatar di dalam kubah, lalu menanjak tajam di daerah uap panas lanjut</li>
    <li>Pergeseran garis isobar ke kiri atas saat tekanan operasi ditingkatkan</li>
    <li>Garis isobar superkritis (P lebih dari P_c) yang berbelok mulus tanpa segmen datar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isobar: kurva tekanan konstan pada diagram termodinamika; kubah kejenuhan (vapor dome): daerah tertutup yang dibatasi garis cair jenuh dan uap jenuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menggambar T-v: (1) plot sumbu T dan v; (2) gambar lengkungan kubah asimetris (sisi kiri lebih curam); (3) tarik kurva isobar miring curam di kiri, datar di dalam kubah pada T_sat(P), lalu naik miring di kanan (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis P = 1 MPa memotong garis cair jenuh di (v_f = 0,001127 m³/kg, T = 179,88 °C) dan keluar di (v_g = 0,19436 m³/kg, T = 179,88 °C); garis P = 25 MPa melintas mulus di atas puncak kubah tanpa perubahan fase diskret. Latihan: Sketsa dua isobar (0,1 MPa dan 5 MPa) pada bidang T-v dan tandai daerah cair terkompresi, campuran, serta uap panas lanjut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram T-v untuk fluida kriogenik seperti helium atau hidrogen.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung dari perbandingan isobarik di Subbab 2E dan menyiapkan pasangan diagram P-v di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis isobar di dalam kubah miring ke atas alih-alih horizontal, atau membiarkan dua garis isobar saling berpotongan (mustahil untuk zat murni).</p>

  </details>

  <details>
  <summary><h3>B. Titik Kritis Air dan Parameter Kritis IAPWS-IF97</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan puncak kubah kejenuhan tempat batas fisis antara fase cair dan gas lenyap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan nilai kritis air menurut IAPWS-IF97 serta menjelaskan makna fisik lenyapnya meniskus dan nolnya kalor laten di titik kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai kritis air: T_c = 647,096 K (373,946 °C), P_c = 22,064 MPa, dan ρ_c = 322,0 kg/m³</li>
    <li>Volume spesifik kritis v_c = 1/ρ_c = 0,003106 m³/kg sebagai titik belok horizontal kurva P = P_c</li>
    <li>Penyatuan sifat f dan g di puncak kubah: v_f = v_g = v_c, h_f = h_g, s_f = s_g, h_fg = 0</li>
    <li>Perbandingan skala titik kritis air terhadap fluida industri lain seperti CO₂ (31,0 °C, 7,38 MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis (critical point): keadaan tertinggi di mana fase cair dan gas dapat berada dalam kesetimbangan; indeks c menyatakan sifat kritis (T_c, P_c, v_c, ρ_c) sesuai IAPWS-IF97 (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek konsistensi nilai kritis melalui faktor kompresibilitas kritis: Z_c = (P_c·v_c)/(R·T_c). Untuk air (R = 0,46152 kJ/(kg·K)), Z_c = (22.064 × 0,003106)/(0,46152 × 647,096) = 0,2294.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pembangkit listrik tenaga uap ultra-superkritis yang beroperasi pada P = 25–30 MPa dan T = 600 °C, air berada di atas P_c sehingga tidak ada drum pemisah air-uap (steam drum) seperti pada boiler subkritis. Latihan: Verifikasi nilai v_c air dari ρ_c = 322,0 kg/m³ dan hitung berapa kali lebih besar v_c dibanding air cair pada 20 °C (v ≈ 0,001002 m³/kg).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena opalesensi kritis atau eksponen kritis mekanika statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai T_c, P_c, dan Z_c ini akan digunakan kembali dalam bagan kompresibilitas (Bab 13) dan perhitungan konstanta van der Waals/RK/SRK (Bab 14–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap air di atas titik kritis tetap mendidih dengan gelembung halus pada 374 °C; kenyataannya transisi kerapatan terjadi kontinu tanpa antarmuka cair-uap.</p>

  </details>

  <details>
  <summary><h3>C. Garis Cair Jenuh, Garis Uap Jenuh, dan Tiga Wilayah Utama</h3></summary>

  <p><strong>Catatan:</strong> Memetakan batas geometris kubah kejenuhan untuk pembacaan cepat status fase fluida.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan letak suatu titik keadaan pada diagram T-v dan mengenali garis x = 0, garis x = 1, serta tiga wilayah fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis cair jenuh (saturated liquid line, x = 0) sebagai sisi kiri kubah yang hampir tegak</li>
    <li>Garis uap jenuh (saturated vapor line, x = 1) sebagai sisi kanan kubah yang lebih landai</li>
    <li>Wilayah cair terkompresi (kiri kubah), campuran dua fase (dalam kubah), dan uap panas lanjut (kanan kubah)</li>
    <li>Pemahaman garis kualitas konstan (0 kurang dari x kurang dari 1) yang bertemu di titik kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x = 0: garis cair jenuh; x = 1: garis uap jenuh; daerah dua fase: wilayah tertutup di bawah garis x = 0 dan x = 1 pada T kurang dari T_c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pembacaan T-v: diberikan (T, v) dengan T kurang dari T_c, bandingkan v terhadap v_f(T) dan v_g(T). Jika v kurang dari v_f → cair terkompresi; v_f kurang dari v kurang dari v_g → campuran jenuh; v lebih dari v_g → uap panas lanjut (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 100 °C (v_f = 0,001043 m³/kg, v_g = 1,672 m³/kg), titik dengan v = 0,5 m³/kg jatuh jauh di dalam kubah (daerah campuran), sedangkan titik dengan v = 2,0 m³/kg berada di kanan kubah (uap panas lanjut). Latihan: Kelompokkan tiga titik pada T = 150 °C (v_f = 0,001091 m³/kg, v_g = 0,39248 m³/kg): v₁ = 0,0010 m³/kg, v₂ = 0,25 m³/kg, dan v₃ = 0,45 m³/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva spinodal metastabil (superheated liquid atau subcooled vapor) yang bersifat tak setimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah pemahaman letak garis kualitas konstan pada diagram T-s (Bab 11) dan pemilihan blok tabel uap (Bab 7–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sumbu v linear untuk air tekanan rendah lalu bingung mengapa sisi kiri kubah hampir berimpit dengan sumbu vertikal; skala logaritmik sangat membantu visualisasi.</p>

  </details>

  <details>
  <summary><h3>D. Fluida Superkritis dan Karakteristik Transisi Kontinu</h3></summary>

  <p><strong>Catatan:</strong> Mengenali sifat unik fluida di atas titik kritis tanpa batas tegas antara cairan dan gas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan daerah fluida superkritis dari uap panas lanjut biasa serta memahami alasan penerapannya pada boiler modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria daerah superkritis: P lebih dari P_c dan T lebih dari T_c secara bersamaan</li>
    <li>Keberadaan daerah 'compressed liquid-like' di P lebih dari P_c tetapi T kurang dari T_c</li>
    <li>Variasi tajam sifat kerapatan dan kapasitas panas c_p di sekitar garis pseudo-kritis (Widom line)</li>
    <li>Pemanfaatan air superkritis sebagai fluida kerja siklus daya efisiensi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluida superkritis: keadaan zat murni dengan P lebih dari P_c dan T lebih dari T_c; pada air, berada di atas 22,064 MPa dan 373,946 °C (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keduanya: (1) bandingkan P terhadap 22,064 MPa; (2) bandingkan T terhadap 373,946 °C. Bila hanya P lebih dari P_c namun T kurang dari T_c, air tetap diklasifikasikan sebagai cairan terkompresi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air pada P = 25 MPa dan T = 200 °C bukan fluida superkritis karena T − T_c = 200 − 373,946 = −173,946 °C (negatif), meski P − P_c = +2,936 MPa; air baru menjadi fluida superkritis ketika dipanaskan melewati 373,946 °C (misalnya P = 25 MPa, T = 540 °C memberi P − P_c = +2,936 MPa dan T − T_c = +166,054 °C). Latihan: Tentukan status air pada (a) 30 MPa, 300 °C dan (b) 30 MPa, 450 °C beserta selisih P − P_c dan T − T_c.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi fluida superkritis CO₂ pada teknik kimia atau keamanan korosi material pipa superkritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas atas daerah tabel uap subkritis pada Bab 7 dan berkaitan dengan wilayah 3 formulasi IAPWS-IF97 (Subbab 7E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap tekanan di atas P_c otomatis sebagai gas superkritis meskipun suhunya masih dingin di bawah 100 °C.</p>

  </details>

  <details>
  <summary><h3>E. Membaca Lintasan Pemanasan Isobarik dan Pendinginan Isokorik</h3></summary>

  <p><strong>Catatan:</strong> Melacak pergerakan titik keadaan pada bidang T-v untuk dua proses dasar bejana rekayasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi arah perubahan tekanan dan fase ketika sebuah tangki kaku (v = konstan) berisi air didinginkan atau dipanaskan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan pemanasan isobarik (mengikuti satu kurva P = konstan dari kiri ke kanan)</li>
    <li>Lintasan isokorik (garis vertikal v = konstan) dalam tangki kaku tertutup bermassa tetap</li>
    <li>Aturan perubahan tekanan saat garis vertikal melintasi kurva isobar yang berbeda</li>
    <li>Kriteria volume spesifik kritis v_c: kapan pemanasan isokorik menyebabkan seluruh air menguap vs seluruhnya mencair</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses isokorik: v = V/m = konstan (garis vertikal pada diagram T-v); perbandingan v terhadap v_c menentukan arah perpindahan permukaan cair-uap saat dipanaskan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis tangki kaku saat didinginkan: (1) hitung v₁ = V/m yang bernilai tetap (v₂ = v₁); (2) tarik garis vertikal ke bawah menuju T₂; (3) periksa apakah garis memotong kubah atau keluar menuju cair terkompresi (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki kaku 1 m³ berisi 2 kg uap air (v = 0,5 m³/kg lebih dari v_c = 0,003106 m³/kg). Ketika didinginkan dari 300 °C menuju 100 °C, titik keadaan bergerak lurus ke bawah menembus garis uap jenuh sehingga terbentuk kondensat di dasar tangki dan tekanan turun drastis. Latihan: Jika tangki kaku justru diisi sangat penuh hingga v = 0,002 m³/kg (kurang dari v_c) lalu dipanaskan dalam kubah, ke arah mana permukaan cairan bergerak (naik memenuhi tangki atau turun habis menguap)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung laju perpindahan kalor transien terhadap waktu untuk proses pendinginan tangki.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh persiapan sebelum studi kasus terpadu tangki pemanas tertutup di Subbab 18B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemanasan wadah kaku berisi air selalu menyebabkan seluruh cairan menguap menjadi uap; bila v kurang dari v_c, ekspansi cair justru mengisi seluruh tangki hingga tercapai cair jenuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Diagram P-v dan Isoterma Zat Murni</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengalihkan sudut pandang ke bidang tekanan-volume (P-v) yang menjadi dasar perhitungan kerja batas di BP61. Fokus pembahasan mencakup bentuk isoterma, anomali es-air, serta perbandingan isoterma subkritis dan superkritis.</p>

  <details>
  <summary><h3>A. Bentuk Kurva Isoterma pada Bidang P-v</h3></summary>

  <p><strong>Catatan:</strong> Menginterpretasikan perilaku tekanan terhadap volume spesifik ketika temperatur dijaga konstan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar keluarga garis isoterma (T kurang dari T_c, T = T_c, dan T lebih dari T_c) pada diagram P-v serta membedakan kemiringannya terhadap isobar di diagram T-v.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal P dan sumbu horizontal v dengan kubah kejenuhan miring ke bawah pada sisi kanan</li>
    <li>Segmen horizontal di dalam kubah (P = P_sat tetap saat T konstan)</li>
    <li>Kemiringan negatif sangat curam pada daerah cair terkompresi (kompresibilitas rendah)</li>
    <li>Bentuk hiperbolik mendekati P·v = konstan di sisi kanan atas pada suhu tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isoterma: kurva temperatur konstan pada bidang P-v; gradien isotermal (∂P/∂v)_T kurang dari 0 untuk semua keadaan setimbang stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan P-v: pada satu isoterma subkritis, tekanan turun tajam saat v sedikit naik di daerah cair, tetap datar di sepanjang v_f ≤ v ≤ v_g, lalu melandai turun mengikuti tren hampir hiperbolik di daerah uap panas lanjut (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada isoterma air 200 °C, tekanan turun cepat saat v melebar tipis di bawah v_f = 0,001157 m³/kg, kemudian terkunci datar pada P_sat = 1,5549 MPa hingga v_g = 0,12721 m³/kg, lalu melandai menjadi 1,0 MPa saat v mencapai 0,20602 m³/kg. Latihan: Mengapa kurva isoterma tinggi (misalnya 600 °C) di sebelah kanan kubah terlihat seperti garis hiperbola halus?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ekspresi diferensial kemiringan (∂P/∂v)_T (dibahas lewat koefisien kompresibilitas κ_T di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi diagram T-v dari Bab 3 dan mempersiapkan analisis permukaan 3D P-v-T di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis isoterma menanjak ke kanan atas karena tertukar dengan bentuk garis isobar pada diagram T-v.</p>

  </details>

  <details>
  <summary><h3>B. Anomali Air saat Membeku versus Zat Umum Lain</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan perbedaan penting daerah padat-cair pada diagram P-v untuk zat yang mengembang dan zat yang menyusut saat membeku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan diagram P-v air (yang memuai saat membeku) dari diagram P-v zat normal (seperti logam atau CO₂ yang menyusut saat membeku).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi daerah padat dan daerah padat-cair terhadap sumbu v pada zat yang menyusut saat membeku</li>
    <li>Persilangan posisi untuk air: v_es lebih dari v_air sehingga daerah padat berada di sebelah kanan kurva cair jenuh</li>
    <li>Implikasi rekayasa: risiko pecahnya pipa air luar ruang, retaknya blok mesin, dan pelapukan beku-cair</li>
    <li>Kestabilan struktur ikatan hidrogen heksagonal es yang menyisakan ruang kosong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_es ≈ 0,001091 m³/kg dan v_air(0 °C) ≈ 0,001000 m³/kg pada 1 atm; anomali kepadatan maksimum air cair pada ~3,98 °C (ρ ≈ 999,97 kg/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan v_padat dan v_cair: jika v_padat lebih dari v_cair (air, bismut), wilayah padat-cair menyisip di kanan daerah cair; jika v_padat kurang dari v_cair (CO₂, Fe, Al), wilayah padat berada di kiri daerah cair (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air cair 1 kg dalam pipa baja kaku tertutup pada 4 °C jika membeku menjadi es membutuhkan volume tambahan sekitar 91 cm³; karena pipa tak dapat mengembang bebas, tekanan hidrostatik melonjak tajam hingga dapat mematahkan sambungan pipa. Latihan: Sketsa perbandingan letak daerah padat dan padat-cair pada diagram P-v untuk air dan tembaga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fase es tekanan tinggi (es II, III, V, VI, VII) yang terbentuk di atas 200 MPa.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan kemiringan negatif kurva lebur air pada diagram P-T di Subbab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar diagram P-v zat umum untuk semua fluida tanpa membedakan kasus khusus air yang memuai ketika membeku.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Geometri Diagram P-v dengan Kerja Batas Bergerak</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan makna luas daerah di bawah lintasan proses pada bidang P-v tanpa mengambil alih kalkulasi neraca energi penuh BP61.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan arah lintasan pada diagram P-v (ekspansi vs kompresi) dengan tanda kerja batas kuasi-setimbang serta kepraktisan segmen datar dua fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna geometris integral w_b = ∫ P dv sebagai luas di bawah kurva P-v</li>
    <li>Perbedaan bentuk luas untuk ekspansi isotermal di dalam kubah (persegi panjang) vs di luar kubah</li>
    <li>Perubahan tanda kerja batas: w_b lebih dari 0 saat v membesar (ekspansi) dan w_b kurang dari 0 saat v mengecil (kompresi)</li>
    <li>Pentingnya garis isotermal dan isobarik berhimpit di dalam daerah campuran cair-uap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerja batas spesifik kuasi-setimbang: w_b = ∫₁² P dv (kJ/kg jika P dalam kPa dan v dalam m³/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk proses isotermal kuasi-setimbang di dalam kubah (P = P_sat = konstan), luas persegi panjang dihitung langsung: w_b = P_sat (v₂ − v₁) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguapan kuasi-setimbang 1 kg air dari cair jenuh (v_f = 0,001043 m³/kg) menjadi uap jenuh (v_g = 1,6941 m³/kg) pada tekanan konstan 100 kPa menghasilkan kerja batas w_b = 100 × (1,6941 − 0,001043) = 169,31 kJ/kg. Latihan: Mengapa perubahan suhu di luar kubah tidak menghasilkan segmen persegi panjang saat diekspansi secara isotermal?</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan kerja batas dalam persamaan Hukum I sistem tertutup sepenuhnya tetap menjadi kewenangan BP61.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat fisis langsung bidang P-v yang dibahas di BP63 bagi evaluasi energi mekanik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus gas ideal w_b = RT ln(v₂/v₁) untuk ekspansi isotermal uap basah di dalam kubah, padahal tekanannya konstan sehingga luasnya berbentuk persegi panjang.</p>

  </details>

  <details>
  <summary><h3>D. Isoterma Subkritis, Kritis, dan Superkritis</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan profil kelengkungan garis suhu konstan saat melewati puncak kubah kejenuhan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali syarat matematis titik belok horizontal isoterma kritis pada diagram P-v.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan panjang segmen horizontal isoterma: menyusut saat T mendekati T_c</li>
    <li>Karakteristik isoterma kritis (T = T_c = 647,096 K): turunan pertama dan kedua nol di titik kritis</li>
    <li>Hilangnya cekungan horizontal untuk seluruh isoterma superkritis (T lebih dari T_c)</li>
    <li>Kaitannya dengan kegagalan polinomial sederhana dan kebutuhan persamaan kubik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat titik belok kritis: (∂P/∂v)_{T=T_c} = 0 dan (∂²P/∂v²)_{T=T_c} = 0 di titik (P_c, v_c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kestabilan mekanis: untuk semua keadaan nyata setimbang stabil berlaku (∂P/∂v)_T ≤ 0; pada titik kritis gradiennya tepat nol dan kurva mengubah kelengkungan dari cekung ke atas menjadi cekung ke bawah (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persamaan keadaan gas ideal, (∂P/∂v)_T = −RT/v² tidak pernah nol untuk v berhingga sehingga tidak mampu membentuk titik kritis maupun kubah kejenuhan. Syarat dua turunan nol di atas menjadi dasar penurunan konstanta a dan b persamaan van der Waals di Bab 14. Latihan: Jelaskan secara grafis mengapa titik kritis hanya bisa menjadi titik belok dan bukan ekstremum lokal (minimum atau maksimum).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan aljabar eksplisit a dan b dilakukan di Subbab 14B, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan matematis langsung dari geometri P-v menuju model persamaan kubik (Bab 14–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira turunan pertama (∂P/∂v)_T = 0 sudah cukup untuk menentukan titik kritis, padahal kurva lokal minimum/maksimum juga punya turunan pertama nol.</p>

  </details>

  <details>
  <summary><h3>E. Komparasi Sifat Kompresibilitas Daerah Cair versus Gas</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kontras fisik kemiringan garis isoterma di kiri kubah dibanding di kanan kubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan diagram P-v untuk memperkirakan besarnya perubahan volume spesifik ketika cairan atau uap ditekan secara isotermal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kemiringan |(∂P/∂v)_T| air cair yang ribuan kali lebih besar daripada uap air tekanan rendah</li>
    <li>Alasan air cair hampir diperlakukan inkompresibel (v ≈ konstan) pada rentang tekanan moderat</li>
    <li>Dampak rekayasa: daya pompa air cair jauh lebih kecil dibanding daya kompresor gas untuk ΔP sama</li>
    <li>Penyempitan perbedaan sifat cair-gas saat mendekati tekanan kritis 22,064 MPa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresibilitas isotermal: κ_T = −(1/v)(∂v/∂P)_T (Pa⁻¹); untuk air cair 20 °C, κ_T ≈ 4,6 × 10⁻¹⁰ Pa⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi perubahan volume fraksional cairan akibat kenaikan tekanan ΔP: Δv/v ≈ −κ_T ΔP (valid selama ΔP relatif kecil dan jauh dari titik kritis) (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan tekanan air cair pada 20 °C sebesar 10 MPa (≈100 atm) hanya menyusutkan volumenya sebesar Δv/v ≈ −4,6 × 10⁻¹⁰ × 10⁷ = −0,0046 (−0,46%). Sebaliknya, pada uap air tekanan rendah sebagai gas ideal, kenaikan tekanan 10 kali lipat menyusutkan volume hingga 90%. Latihan: Bandingkan perubahan volume spesifik relatif ketika tekanan dinaikkan 1 MPa pada air cair 20 °C vs uap air 200 °C yang mula-mula pada 0,1 MPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek kavitasi dinamis akibat penurunan tekanan lokal sesaat di sudu pompa (ranah mekanika fluida).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi justifikasi fisis bagi aproksimasi cairan terkompresi v ≈ v_f(T) pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan cairan benar-benar 100% tak terkompresi pada tekanan ultra-tinggi di atas 50 MPa; koreksi kompresibilitas mulai signifikan untuk perhitungan presisi energi pompa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Diagram Fase P-T, Titik Tripel, dan Sublimasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji proyeksi tekanan-temperatur (P-T) tempat seluruh daerah dua fase menyusut menjadi garis batas tunggal. Topik mencakup titik tripel air, anomali kemiringan kurva lebur, pengantar Clausius–Clapeyron, dan aplikasi vakum rendah.</p>

  <details>
  <summary><h3>A. Tiga Kurva Batas Fase pada Bidang P-T</h3></summary>

  <p><strong>Catatan:</strong> Memetakan daerah padat, cair, dan uap menggunakan garis peleburan, penguapan, dan sublimasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ketiga kurva kesetimbangan pada diagram P-T serta membaca arah transisi fase untuk lintasan isobarik maupun isotermal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva sublimasi (batas padat-uap) pada tekanan dan temperatur di bawah titik tripel</li>
    <li>Kurva penguapan/vaporisasi (batas cair-uap) yang berakhir tajam di titik kritis (647,096 K, 22,064 MPa)</li>
    <li>Kurva peleburan/fusi (batas padat-cair) yang menjulur ke atas tanpa batas titik kritis yang diketahui</li>
    <li>Perbedaan proyeksi: daerah dua fase pada T-v/P-v menyusut menjadi garis 1D pada P-T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram fase (phase diagram): peta P-T zat murni; kurva vaporisasi berakhir di titik kritis C, sedangkan tiga kurva bertemu di titik tripel T_t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembacaan transisi: tarik garis horizontal (P konstan) dari kiri ke kanan untuk melihat urutan fase saat pemanasan; bila P kurang dari P_t (611,657 Pa untuk air), lintasan melewati kurva sublimasi langsung dari padat ke gas tanpa fase cair (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Es pada tekanan 101,325 kPa jika dipanaskan akan melintasi kurva peleburan di 0 °C menjadi cair, lalu kurva penguapan di 100 °C menjadi uap. Sebaliknya, es kering (CO₂ padat) pada 101,325 kPa berada di bawah tekanan tripel CO₂ (518 kPa) sehingga langsung menyublim pada −78,5 °C. Latihan: Jelaskan urutan fase yang dilalui air jika suhunya dinaikkan perlahan dari −20 °C ke 100 °C pada tekanan tetap 300 Pa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memetakan diagram fase polimer amorf atau paduan logam biner (ranah ilmu material).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi proyeksi ketiga dari permukaan P-v-T 3D yang disatukan pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva penguapan diteruskan lurus tanpa henti melewati titik kritis, padahal sifat cair dan gas sudah menyatu.</p>

  </details>

  <details>
  <summary><h3>B. Titik Tripel Air sebagai Standar Kalibrasi Termodinamika</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan titik unik bertemunya tiga fase air dalam kesetimbangan termal dan mekanis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan nilai temperatur dan tekanan titik tripel air menurut IAPWS-IF97 serta menjelaskan mengapa titik tripel ideal sebagai acuan suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai titik tripel air: T_t = 273,16 K (0,01 °C) dan P_t = 611,657 Pa (0,611657 kPa)</li>
    <li>Ketiadaan derajat kebebasan di titik tripel (F = C − P + 2 = 1 − 3 + 2 = 0): selalu unik tanpa campur tangan tekanan luar</li>
    <li>Sel titik tripel air (triple point cell) sebagai referensi historis ITS-90 sebelum redefinisi kelvin 2019</li>
    <li>Perbandingan dengan titik tripel karbon dioksida (216,58 K, 518 kPa) dan nitrogen (63,15 K, 12,5 kPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik tripel (triple point): keadaan tunggal di mana fase padat, cair, dan uap berada bersama dalam kesetimbangan; indeks t menyatakan sifat titik tripel (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi suhu acuan: T(°C) = T(K) − 273,15 sehingga T_t = 273,16 K = 0,01 °C (berbeda tipis dari titik beku normal 0,00 °C pada 1 atm karena pengaruh tekanan atmosfer dan udara terlarut).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kondisi titik tripel air, IAPWS-IF97 menetapkan energi dalam cair jenuh u_f = 0 kJ/kg dan entropi cair jenuh s_f = 0 kJ/(kg·K), menghasilkan h_f = u_f + P_t·v_f = 0,611783 J/kg (mendekati nol). Latihan: Mengapa titik beku es-air terbuka pada 1 atm kurang reprodusibel dibanding sel titik tripel air tertutup vakum?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur metrologi kalibrasi jembatan resistansi platina SPRT di laboratorium standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan datum nol tabel uap air yang dibahas pada Subbab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan titik tripel air (0,01 °C, 0,612 kPa) dengan titik beku normal air (0,00 °C, 101,325 kPa).</p>

  </details>

  <details>
  <summary><h3>C. Kemiringan Negatif Kurva Peleburan Air versus Zat Normal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan hubungan tanda kemiringan kurva padat-cair pada P-T dengan perubahan volume saat membeku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan persamaan Clapeyron kualitatif untuk menjelaskan mengapa menaikkan tekanan pada es mendekati 0 °C cenderung mencairkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan positif dP/dT lebih dari 0 untuk hampir semua zat murni yang menyusut saat membeku</li>
    <li>Kemiringan negatif dP/dT kurang dari 0 khusus untuk air (dan beberapa unsur seperti bismut serta galium)</li>
    <li>Kaitan langsung dengan persamaan Clapeyron: Δh_fus lebih dari 0 tetapi Δv_fus = v_cair − v_es kurang dari 0</li>
    <li>Besaran numerik pergeseran titik lebur es (~−0,0074 °C per atm kenaikan tekanan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Clapeyron untuk peleburan: (dP/dT)_fus = h_sf / [T(v_f − v_s)], dengan h_sf ≈ 333,4 kJ/kg untuk air pada 273,15 K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pergeseran titik lebur: ΔT ≈ ΔP · [T(v_f − v_s) / h_sf]. Substitusi v_f = 0,001000 m³/kg, v_s = 0,001091 m³/kg, ΔP = 101,325 kPa menghasilkan ΔT ≈ −0,0075 K/atm (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meningkatkan tekanan es sebesar 100 atm (≈10,13 MPa) hanya menurunkan titik leburnya sekitar 0,75 °C; angka kecil ini menunjukkan bahwa kelicinan es saat berseluncur lebih banyak dipengaruhi lapisan kuasi-cair permukaan dan panas gesekan pisau sepatu, bukan semata pencairan akibat tekanan. Latihan: Gunakan data Δh_fus dan tanda Δv untuk memprediksi kemiringan kurva lebur CO₂ pada diagram P-T.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap persamaan Clapeyron dari hubungan Maxwell ditangguhkan hingga Subbab 17A.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi konsistensi antara diagram P-v anomali air (Subbab 4B) dan diagram P-T.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan es selalu langsung mencair ketika diinjak pada suhu −15 °C karena tekanan semata; tekanan yang dibutuhkan melebihi 150 MPa.</p>

  </details>

  <details>
  <summary><h3>D. Pengantar Persamaan Clausius–Clapeyron untuk Kurva Uap</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan tekanan jenuh dan suhu jenuh pada tekanan rendah melalui relasi logaritmik praktis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan persamaan Clausius–Clapeyron bentuk terintegrasi untuk menaksir tekanan uap air atau titik didih pada ketinggian berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua asumsi penyederhanaan: v_g ≫ v_f dan uap mengikuti gas ideal (v_g ≈ RT/P)</li>
    <li>Asumsi tambahan untuk integrasi ringkas: h_fg hampir konstan pada rentang suhu sempit</li>
    <li>Bentuk diferensial d(ln P_sat)/dT = h_fg/(R T²) dan bentuk dua titik terintegrasi</li>
    <li>Validitas baik pada tekanan rendah (air jauh di bawah 1 MPa) dan penurunan akurasi mendekati titik kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clausius–Clapeyron: ln(P₂/P₁) ≈ (h_fg/R) · (1/T₁ − 1/T₂), dengan T dalam kelvin (K) dan R = 0,46152 kJ/(kg·K) untuk uap air (Cengel dkk., 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) ubah semua suhu ke kelvin; (2) pastikan satuan h_fg dan R konsisten (kJ/kg dan kJ/(kg·K)); (3) evaluasi 1/T₁ − 1/T₂ lalu eksponensialkan untuk memperoleh rasio P₂/P₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari acuan air pada T₁ = 373,12 K (99,97 °C), P₁ = 101,325 kPa dengan h_fg ≈ 2.256,5 kJ/kg, estimasi tekanan jenuh pada T₂ = 353,15 K (80 °C) adalah ln(P₂/101,325) ≈ (2.256,5/0,46152)(1/373,12 − 1/353,15) = −0,7409, memberi P₂ ≈ 48,3 kPa (nilai tabel nyata 47,4 kPa, galat +1,9%). Latihan: Dengan acuan sama, taksir suhu didih air pada P₂ = 70 kPa dan bandingkan dengan nilai tabel 89,93 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan ketat dari diferensial energi bebas Gibbs dan hubungan Maxwell keempat dibahas di Subbab 17A–17B.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep kualitatif kurva P_sat(T) dari Subbab 1D menjadi alat estimasi cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu dalam derajat Celsius alih-alih kelvin ke dalam 1/T₁ − 1/T₂, sehingga menghasilkan galat orde besar.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi Rekayasa: Vakum Rendah dan Pengeringan Beku (Freeze-Drying)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pemanfaatan langsung daerah sublimasi di bawah titik tripel dalam proses industri pangan dan farmasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang syarat tekanan dan suhu ruang pengering beku agar es dalam produk langsung menyublim tanpa mencair.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip freeze-drying (liofilisasi): pembekuan produk, penurunan tekanan di bawah 611,657 Pa, lalu pemanasan lembut</li>
    <li>Keunggulan mempertahankan struktur pori, aroma, dan kestabilan protein tanpa kerusakan termal</li>
    <li>Perbandingan evaporasi vakum sedang (misalnya 10 kPa, air mendidih 45,8 °C) vs sublimasi vakum tinggi (kurang dari 0,6 kPa)</li>
    <li>Kebutuhan pompa vakum dan kondensor perangkap es (cold trap) untuk menjaga tekanan parsial uap air</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan vakum operasi freeze-drying: biasanya P kurang dari 100 Pa (jauh di bawah P_t air = 611,657 Pa) dengan suhu produk di bawah 0 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diagram alir proses pada P-T: (1) pendinginan isobarik melintasi kurva fusi (membekukan); (2) penurunan tekanan isotermal hingga P kurang dari P_t; (3) pemanasan isobarik melintasi kurva sublimasi menuju daerah uap (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyublimkan es pada suhu produk −20 °C, tekanan parsial uap air ruang liofilisasi harus dijaga di bawah P_sat(−20 °C) ≈ 103 Pa. Bila tekanan naik ke 800 Pa (lebih dari P_t), es akan mencair terlebih dahulu sehingga merusak struktur produk farmasi. Latihan: Tentukan tiga titik koordinat (P, T) berurutan yang membentuk siklus freeze-drying pada diagram P-T air.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas laju perpindahan massa difusi uap melalui matriks berpori pangan kering.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung peta batas fase P-T dari Subbab 5A–5B ke persoalan desain industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu rak pengering terlalu cepat pada tahap awal sehingga tekanan lokal di dalam pori melewati 612 Pa dan terjadi pelelehan (melt-back).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Permukaan P-v-T Tiga Dimensi dan Proyeksinya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan tiga diagram dua dimensi sebelumnya menjadi satu permukaan geometri 3D P-v-T. Tujuannya membangun pemahaman spasial tanpa menggunakan perangkat lunak CAD atau simulasi komputer lanjut.</p>

  <details>
  <summary><h3>A. Geometri Permukaan P-v-T Zat Menyusut versus Mengembang</h3></summary>

  <p><strong>Catatan:</strong> Menvisualisasikan kontinuitas permukaan keadaan zat murni dalam ruang tiga dimensi (P, v, T).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan letak tebing transisi padat-cair pada permukaan P-v-T zat umum dibanding permukaan P-v-T air.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sumbu ortogonal P, v, dan T membentuk satu permukaan tunggal yang menaungi semua keadaan setimbang</li>
    <li>Daerah berfase tunggal berupa permukaan lengkung dua dimensi (padat, cair, uap)</li>
    <li>Daerah dua fase berupa bidang teratur (ruled surfaces) sejajar sumbu v yang terlihat sebagai bidang miring datar</li>
    <li>Bentuk khusus garis tripel berupa satu garis lurus sejajar sumbu v yang berujung di bidang P-T sebagai satu titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan keadaan: lokus semua titik (P, v, T) yang memenuhi persamaan keadaan f(P, v, T) = 0; ruled surface: permukaan yang dibentuk oleh garis-garis lurus sejajar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi spasial: pada setiap titik (P, T) di daerah cair-uap, nilai v dapat bervariasi sepanjang segmen garis lurus v_f ≤ v ≤ v_g yang membentang horizontal dari tepi kiri ke tepi kanan kubah (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Anda memotong permukaan P-v-T air menggunakan bidang mendatar T = 200 °C, garis potongnya membentuk kurva isoterma 200 °C dengan ruas lurus pada P = 1,5549 MPa dari v_f = 0,001157 m³/kg hingga v_g = 0,12721 m³/kg. Latihan: Jelaskan perbedaan visual antara lereng padat-cair pada model 3D air dan model 3D logam besi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencetakan 3D atau perangkat lunak visualisasi permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan secara geometris seluruh bahasan Bab 3 (T-v), Bab 4 (P-v), dan Bab 5 (P-T).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira isi ruang di bawah permukaan P-v-T juga merupakan keadaan setimbang; hanya titik tepat pada kulit permukaan yang sah sebagai keadaan setimbang zat murni.</p>

  </details>

  <details>
  <summary><h3>B. Proyeksi Ortogonal ke Bidang P-v, T-v, dan P-T</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara formal bagaimana ketiga diagram dua dimensi lahir sebagai bayangan ortogonal satu objek 3D.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk bidang P-v, T-v, dan P-T dengan menetapkan arah pandang sejajar sumbu T, P, dan v secara berturut-turut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pandangan sejajar sumbu T menghasilkan diagram P-v (kubah dua fase terlihat utuh)</li>
    <li>Pandangan sejajar sumbu P menghasilkan diagram T-v (kubah dua fase tampak miring ke kanan)</li>
    <li>Pandangan sejajar sumbu v menghasilkan diagram P-T (seluruh bidang miring sejajar sumbu v terproyeksi menjadi garis tipis)</li>
    <li>Alasan garis tripel berbentuk segmen panjang pada P-v/T-v namun menciut menjadi titik tunggal pada P-T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi ortogonal: pemetaan (P, v, T) → (P, v) sepanjang sumbu T, (T, v) sepanjang sumbu P, dan (P, T) sepanjang sumbu v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel cek cepat: (1) sifat konstan pada bidang dua fase = P dan T; (2) maka bila sumbu v dihilangkan (proyeksi P-T), semua variasi kualitas uap x menumpuk pada satu garis kurva tunggal (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik tripel air mencakup tiga keadaan batas pada satu garis lurus sejajar sumbu v (es jenuh, cair jenuh, uap jenuh pada 273,16 K dan 611,657 Pa). Saat dilihat dari arah sumbu v menuju bidang P-T, ketiga keadaan itu tepat bertumpuk pada satu titik. Latihan: Tentukan proyeksi mana yang paling informatif untuk melacak perubahan kualitas uap x pada tekanan konstan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi matriks grafika komputer 3D untuk rotasi kamera.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat keterhubungan diagram-diagram pada Bab 3–5 menjadi satu kerangka mental yang utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung mengapa garis titik tripel terlihat panjang pada diagram P-v padahal disebut 'titik' pada diagram P-T.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan Proses Isobarik, Isokorik, dan Isotermal di Ruang 3D</h3></summary>

  <p><strong>Catatan:</strong> Melacak kurva lintasan ruang ketika satu sifat dasar dijaga konstan selama perubahan keadaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan bentuk kurva potong tiga bidang datar (P = konst, v = konst, T = konst) dengan permukaan P-v-T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva isobar sebagai irisan permukaan dengan bidang horizontal P = konstan</li>
    <li>Kurva isokorik sebagai irisan permukaan dengan bidang vertikal v = konstan</li>
    <li>Kurva isoterma sebagai irisan permukaan dengan bidang vertikal T = konstan</li>
    <li>Arah perubahan ketinggian P selama pemanasan isokorik melintasi daerah campuran lalu uap panas lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva proses 3D: himpunan titik potong antara permukaan f(P, v, T) = 0 dan satu bidang kendala g(P, v, T) = konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi konsistensi lintasan: sebuah proses isobarik harus tampak datar pada proyeksi P-v dan P-T, namun melengkung membentuk undakan datar di dalam kubah pada proyeksi T-v (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemanasan air pada tangki kaku (v = 0,20 m³/kg) dari 100 °C ke 300 °C terlihat sebagai garis vertikal lurus pada bidang T-v dan P-v, sementara pada bidang P-T ia mengikuti kurva penguapan terlebih dahulu sebelum membelok masuk ke daerah uap panas lanjut. Latihan: Identifikasi bentuk bayangan suatu proses isotermal subkritis pada ketiga bidang proyeksi sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lintasan politropik gas ideal (ranah BP64) maupun isentropik di ruang P-v-T.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan navigasi tiga dimensi sebelum masuk ke diagram sifat energi (T-s dan h-s) di Bab 11–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar lintasan pemanasan isokorik di daerah dua fase pada bidang P-T sebagai garis lurus vertikal memotong kurva uap, padahal ia harus merambat di sepanjang kurva uap.</p>

  </details>

  <details>
  <summary><h3>D. Titik Belok Kritis dan Puncak Lereng Kejenuhan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis topologi permukaan tepat di sekitar puncak kubah tempat lengkungan dua fase menyempit dan menghilang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeskripsikan kelengkungan lokal permukaan P-v-T di titik kritis serta kaitannya dengan transisi superkritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pelana datar di puncak kubah cair-uap pada bidang (P, v, T)</li>
    <li>Berhimpitnya gradien tangensial terhadap sumbu v pada isoterma kritis</li>
    <li>Hilangnya diskontinuitas turunan pertama pada jalur yang memutari puncak kubah</li>
    <li>Kemungkinan membawa air cair menjadi uap padat secara kontinu tanpa mendidih (lintasan superkritis)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontinuitas keadaan fluida: jalur melingkari titik kritis dari cair ke gas melewati daerah superkritis tanpa menembus batas fase diskret.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skema jalur tanpa didih: (1) tekan air cair di atas 22,064 MPa pada T kurang dari T_c; (2) panaskan isobarik hingga T lebih dari 373,946 °C; (3) ekspansikan isotermal hingga tekanan turun di bawah 22,064 MPa (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika air cair pada 25 °C dan 1 atm ditekan hingga 25 MPa, dipanaskan hingga 450 °C, lalu diturunkan tekanannya ke 5 MPa pada 450 °C, air telah berubah menjadi uap panas lanjut tanpa pernah membentuk satu pun gelembung uap maupun meniskus. Latihan: Bandingkan jumlah transisi fase yang terjadi antara jalur langsung isobarik 1 atm vs jalur melingkari titik kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika kerapatan nano dan fluktuasi korelasi panjang dekat titik kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup diskusi geometri P-v-T sebelum pembaca berpindah ke pembacaan angka tabel uap di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cairan dan gas adalah dua wujud materi yang terpisah selamanya; permukaan P-v-T membuktikan keduanya satu kontinum fluida di luar titik kritis.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Sketsa Cepat Permukaan untuk Pemecahan Masalah</h3></summary>

  <p><strong>Catatan:</strong> Membekali siswa teknik mesin dengan metode sketsa tangan tiga dimensi minimal agar tidak tersesat saat membaca tabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan soal deskriptif tentang pemanasan atau pendinginan uap air menjadi sketsa diagram T-v/P-v yang benar sebelum mencari data angka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga langkah sketsa wajib: gambar kubah, tandai tekanan/suhu acuan, plot keadaan awal dan akhir</li>
    <li>Pemilihan bidang utama sesuai besaran soal: T-v untuk masalah (T, v) atau P-v untuk masalah kerja batas</li>
    <li>Cara memeriksa kewajaran numerik tabel dari letak kualitatif titik di sketsa</li>
    <li>Kapan sketsa 2D cukup dan kapan visualisasi 3D membantu mencegah kesalahan fase</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa diagnosa: gambar bebas proporsi yang menempatkan titik 1 dan 2 terhadap kubah kejenuhan sebelum melakukan interpolasi tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol pra-hitung: (1) identifikasi variabel konstan; (2) tentukan letak titik 1 relatif terhadap x = 0 dan x = 1; (3) tarik lintasan menuju titik 2; (4) gunakan sketsa untuk memverifikasi jenis tabel yang harus dibuka (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soal kompresi uap dari 100 kPa (uap jenuh) ke 500 kPa secara isotermal, sketsa cepat P-v menunjukkan titik 2 berpindah lurus ke kiri melewati garis x = 1 masuk ke daerah campuran (karena P_sat(99,61 °C) = 100 kPa kurang dari 500 kPa), sehingga pembaca tidak salah membuka tabel superheated. Latihan: Buat sketsa diagnosa T-v untuk ekspansi uap air dari 1 MPa, 300 °C menuju 0,2 MPa, v₂ = 0,8 m³/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pembacaan tabel secara rinci (disajikan berturut-turut di Bab 7, 9, dan 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan metodologis standar yang terus dipakai di Bab 7–12 dan dirangkum dalam protokol Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat membuka tabel superheated tanpa membuat sketsa posisi titik terhadap kurva T_sat atau P_sat terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Tabel Uap Jenuh Berdasarkan Temperatur dan Tekanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memasuki fase kuantitatif pertama: cara membaca dan memvalidasi data air jenuh dari tabel berbasis suhu (T) dan tekanan (P), sekaligus mengenalkan struktur standar IAPWS-IF97 tanpa menyalin tabulasi industri lengkap.</p>

  <details>
  <summary><h3>A. Anatomi Tabel Jenuh Temperatur (T) dan Tabel Jenuh Tekanan (P)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tata letak kolom dan alasan disediakan dua tabel terpisah untuk garis saturasi yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tabel jenuh suhu atau tekanan yang paling efisien berdasarkan variabel bulat yang diketahui di dalam soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom utama tabel jenuh: T, P_sat (atau P, T_sat), v_f, v_g, u_f, u_fg, u_g, h_f, h_fg, h_g, s_f, s_fg, s_g</li>
    <li>Penggunaan tabel suhu saat T diketahui bulat (misalnya 100 °C, 150 °C) guna menghindari interpolasi</li>
    <li>Penggunaan tabel tekanan saat P diketahui bulat (misalnya 100 kPa, 1 MPa)</li>
    <li>Kesetaraan fisik kedua tabel: keduanya mewakili kurva batas fase tunggal yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan SI standar tabel uap: T (°C), P (kPa atau MPa), v (m³/kg), u dan h (kJ/kg), s (kJ/(kg·K)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan: buka tabel suhu jika soal memberikan suhu bulat; buka tabel tekanan jika soal memberikan tekanan bulat. Jika kedua nilai tidak bulat, pilih salah satu tabel dan lakukan interpolasi linear (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika soal menyebut air mendidih pada P = 1 MPa, membuka tabel tekanan langsung memberi T_sat = 179,88 °C dan h_fg = 2.014,6 kJ/kg tanpa interpolasi. Sebaliknya, jika air mendidih pada T = 80 °C, tabel suhu langsung memberi P_sat = 47,416 kPa. Latihan: Tentukan tabel jenuh mana yang tepat dibuka untuk (a) kondensor pada 10 kPa dan (b) pemanas air mandi pada 60 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencetak tabulasi lengkap seluruh suhu/tekanan industri (di luar cakupan buku ajar BP63).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat pembacaan tabel kualitas (Bab 8), superheated (Bab 9), dan cairan terkompresi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan nilai baris P = 100 kPa (T_sat = 99,61 °C) dengan nilai baris T = 100 °C (P_sat = 101,42 kPa) karena tidak mengecek kolom kunci.</p>

  </details>

  <details>
  <summary><h3>B. Makna Indeks f, g, dan fg serta Pemeriksaan Konsistensi</h3></summary>

  <p><strong>Catatan:</strong> Menguasai konvensi subskrip standar internasional untuk membedakan cairan jenuh, uap jenuh, dan selisih perubahan fase.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung satu kolom yang hilang dari dua kolom lainnya menggunakan relasi y_fg = y_g − y_f serta identitas entalpi h = u + Pv.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti historis subskrip f (fluid/cair jenuh), g (gas/uap jenuh), dan fg (perubahan penguapan)</li>
    <li>Relasi dasar: v_fg = v_g − v_f, u_fg = u_g − u_f, h_fg = h_g − h_f, s_fg = s_g − s_f</li>
    <li>Cek konsistensi entalpi pada f dan g: h_f = u_f + P_sat·v_f dan h_g = u_g + P_sat·v_g</li>
    <li>Cek relasi entropi penguapan: s_fg = h_fg / T_sat (dengan T_sat mutlak dalam K)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subskrip standar: y ∈ {v, u, h, s}; T_sat(K) = T_sat(°C) + 273,15.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi cepat data tabel: (1) pastikan h_g − h_f = h_fg; (2) pastikan h_fg / T_sat(K) = s_fg hingga selisih pembulatan kecil (~0,001 kJ/(kg·K)) (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P = 100 kPa (T_sat = 99,61 °C = 372,76 K), nilai h_fg = 2.257,5 kJ/kg menghasilkan s_fg = 2.257,5 / 372,76 = 6,0562 kJ/(kg·K), tepat cocok dengan nilai tabel. Demikian pula u_g + P·v_g = 2.505,6 + 100 × 1,6941 = 2.675,0 kJ/kg = h_g. Latihan: Jika suatu tabel mencatat h_f = 762,51 kJ/kg, h_g = 2.777,1 kJ/kg pada T_sat = 179,88 °C (1 MPa), hitung h_fg dan cek nilai s_fg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subskrip i atau s untuk fase es (padat) kecuali disinggung singkat di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas y_fg menjadi tulang punggung persamaan campuran kualitas uap pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi h_fg dengan T_sat dalam °C alih-alih kelvin ketika memeriksa s_fg.</p>

  </details>

  <details>
  <summary><h3>C. Uji Penentuan Fase dari Pasangan (T, v), (P, u), dan (P, h)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun algoritma deterministik untuk mengetahui daerah fase zat murni sebelum mengekstrak sisa sifat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu keadaan adalah cair terkompresi, campuran jenuh, atau uap panas lanjut dari pasangan dua sifat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi berdasarkan pembandingan nilai sifat aktual y terhadap batas jenuh y_f dan y_g</li>
    <li>Alur uji saat T dan y diketahui (menggunakan tabel jenuh suhu)</li>
    <li>Alur uji saat P dan y diketahui (menggunakan tabel jenuh tekanan)</li>
    <li>Kasus batas khusus y = y_f (cair jenuh) dan y = y_g (uap jenuh) serta T ≥ T_c</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria tiga wilayah untuk y ∈ {v, u, h, s}: y kurang dari y_f → cair terkompresi; y_f ≤ y ≤ y_g → campuran jenuh; y lebih dari y_g → uap panas lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur empat langkah: (1) buka tabel jenuh pada T (atau P) diketahui; (2) catat y_f dan y_g; (3) bandingkan y_aktual terhadap [y_f, y_g]; (4) arahkan perhitungan ke Bab 8 (campuran), Bab 9 (superheated), atau Bab 10 (subcooled) (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air pada P = 100 kPa memiliki h = 2.000 kJ/kg. Dari tabel jenuh 100 kPa, h_f = 417,51 kJ/kg dan h_g = 2.675,0 kJ/kg. Karena 417,51 kurang dari 2.000 kurang dari 2.675,0, fluida berada pada daerah campuran cair-uap jenuh. Latihan: Tentukan daerah fase air untuk (a) P = 1 MPa, v = 0,25 m³/kg (v_f = 0,001127, v_g = 0,19436) dan (b) T = 80 °C, h = 250 kJ/kg (h_f = 335,02, h_g = 2.643,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menangani kasus iteratif terbalik dari pasangan (h, s) secara manual (dijelaskan lewat diagram Mollier di Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan aturan penentuan fase sebelum masuk ke teknik tabel terperinci pada Bab 8–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka tabel jenuh berdasarkan P namun secara tak sadar memasukkan angka T pada uji pembandingan fase.</p>

  </details>

  <details>
  <summary><h3>D. Datum Referensi Nol pada Titik Tripel Air</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa energi dalam dan entalpi bernilai hampir nol di 0,01 °C namun dapat bernilai negatif pada referensi berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konvensi datum u_f = 0 dan s_f = 0 pada titik tripel serta alasan selisih Δh dan Δu selalu invarian terhadap pilihan datum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan historis sejak Konferensi Internasional Uap ke-5 (London 1956): u_f = 0 dan s_f = 0 pada 273,16 K</li>
    <li>Nilai h_f = P_t·v_f = 0,611783 J/kg (bukan nol persis) akibat suku aliran Pv</li>
    <li>Invariansi selisih sifat (Δu, Δh, Δs) terhadap pergeseran konstanta datum selama sumber tabel tidak dicampur</li>
    <li>Risiko galat fatal ketika menggabungkan data dari dua sumber tabel berbeda datum (misalnya titik tripel vs −40 °C)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datum IAPWS-IF97: u_f(T_t) = 0 J/kg, s_f(T_t) = 0 J/(kg·K), T_t = 273,16 K, P_t = 611,657 Pa (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan kompatibilitas sumber: jika mengambil h₁ dan h₂ untuk menghitung Δh = h₂ − h₁, pastikan kedua angka berasal dari tabel atau pustaka perangkat lunak yang sama (keduanya berdatum titik tripel).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel uap air standar memakai datum 0,01 °C sehingga h_f(20 °C) ≈ 83,9 kJ/kg, sedangkan beberapa tabel refrigeran memakai datum −40 °C sehingga h_f(0 °C) = 200 kJ/kg. Mengurangkan nilai lintas tabel tanpa koreksi datum menghasilkan selisih energi palsu. Latihan: Jika sebuah tabel hipotetis menggeser datum u sehingga u_f(0,01 °C) = +100 kJ/kg, berapa perubahan nilai u_fg dan h_fg pada 100 °C?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas energi pembentukan kimia (enthalpy of formation) yang digunakan pada analisis pembakaran.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan datum nol tabel uap dengan koordinat titik tripel yang diperkenalkan di Subbab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap entalpi bernilai 0 kJ/kg berarti tidak ada energi termal sama sekali di dalam air cair 0,01 °C; nilai nol hanyalah garis acuan relatif.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar Arsitektur IAPWS-IF97 untuk Perhitungan Modern</h3></summary>

  <p><strong>Catatan:</strong> Memberikan gambaran ringkas bagaimana lima region matematis menggantikan pembacaan tabel kertas dalam perangkat lunak teknik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pembagian 5 region formulasi IAPWS-IF97 dan batas validitas suhu-tekanan globalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar belakang penggantian formulasi industri IFC-67 oleh IAPWS-IF97 (revisi 2007 untuk perluasan region 5 ke 50 MPa)</li>
    <li>Lima region: Region 1 (cair terkompresi), Region 2 (uap panas lanjut), Region 3 (kritis/superkritis), Region 4 (saturasi), Region 5 (suhu tinggi 800–2000 °C)</li>
    <li>Batas validitas global: 273,15 K ≤ T ≤ 1.073,15 K untuk P ≤ 100 MPa; hingga 2.273,15 K untuk P ≤ 50 MPa</li>
    <li>Keunggulan persamaan eksplisit dan persamaan balik (backward equations) T(P, h) serta T(P, s) untuk komputasi cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IAPWS-IF97: International Association for the Properties of Water and Steam Industrial Formulation 1997 (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan region: (1) jika sistem di garis saturasi → Region 4; (2) bila cair terkompresi di bawah 623,15 K → Region 1; (3) bila uap di bawah 1.073,15 K → Region 2; (4) area dekat titik kritis (T ≥ 623,15 K dan di kanan garis batas B23) → Region 3; (5) gas uap sangat panas hingga 2.273,15 K → Region 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik batas antara Region 2 dan 3 dimulai dari garis bantu B23 pada T = 623,15 K dan P = 16,5292 MPa hingga 863,15 K pada 100 MPa. Perhitungan modern (seperti CoolProp atau XSteam) memakai persamaan Region 1–5 ini agar tidak perlu interpolasi manual. Latihan: Tentukan region IAPWS-IF97 yang menaungi (a) air umpan ketel 15 MPa, 200 °C dan (b) uap keluaran boiler 25 MPa, 550 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan koefisien polinomial penuh maupun tabulasi numerik industri Region 1–5 (sesuai Batas Cakupan BP63).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks industri di balik tabel yang digunakan pada Bab 8–10 dan kembali dirujuk pada evaluasi digital di Subbab 18D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus gas ideal atau IAPWS-IF97 di luar rentang suhu/tekanannya (misalnya untuk air laut berkadar garam tinggi atau suhu di bawah 0 °C).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kualitas Uap (x) dan Perhitungan Sifat Campuran Dua Fase</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas secara tuntas variabel kualitas uap x sebagai penghubung linear antara sifat cair jenuh dan uap jenuh di dalam kubah kejenuhan, lengkap dengan contoh massa, fraksi volume, serta energi dalam/entalpi/entropi.</p>

  <details>
  <summary><h3>A. Definisi Kualitas Uap (x) dan Batas Fisiknya</h3></summary>

  <p><strong>Catatan:</strong> Memahami kualitas uap sebagai fraksi massa fase gas di dalam campuran cair-uap jenuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kualitas uap x dari massa cair dan massa uap serta menjelaskan mengapa x tidak bermakna di luar daerah dua fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus definisi x = m_g / m_total = m_g / (m_f + m_g)</li>
    <li>Nilai batas: x = 0 untuk cair jenuh dan x = 1 untuk uap jenuh kering</li>
    <li>Rentang sah 0 ≤ x ≤ 1 hanya di dalam kubah kejenuhan (T kurang dari T_c)</li>
    <li>Ketidakabsahan pernyataan x kurang dari 0 atau x lebih dari 1 sebagai nilai kualitas fisis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas uap (quality / dryness fraction): x = m_g / (m_f + m_g), tak berdimensi (sering ditulis persen, 0%–100%); kebasahan uap (moisture content) = 1 − x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dasar: (1) pastikan sistem berada dalam kesetimbangan dua fase; (2) tentukan m_f dan m_g dalam satuan massa yang sama; (3) hitung x = m_g / (m_f + m_g) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah drum ketel menampung 180 kg air cair jenuh dan 120 kg uap air jenuh dalam kesetimbangan termal. Total massa m = 300 kg sehingga kualitas uap x = 120 / 300 = 0,40 (40%), sedangkan kebasahan uapnya 60%. Latihan: Jika suatu campuran jenuh 5 kg memiliki kualitas x = 0,84, berapa massa air cair jenuh dan massa uap jenuh masing-masing?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi perpindahan massa atau slippage kecepatan fase pada aliran pipa dua fase (homogenous vs drift-flux).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan batas daerah campuran dari Subbab 7C dan menyiapkan rumus linear sifat pada Subbab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis x = 1,2 untuk uap panas lanjut atau x = −0,1 untuk cairan terkompresi; istilah kualitas uap hanya terdefinisi di antara 0 dan 1.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Linear Sifat Campuran y = y_f + x·y_fg</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rata-rata berbobot massa untuk v, u, h, dan s di dalam daerah dua fase.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sifat campuran dari x yang diketahui, maupun memecahkan x secara terbalik dari salah satu sifat campuran yang terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan sifat ekstensif total: Y = Y_f + Y_g = m_f·y_f + m_g·y_g</li>
    <li>Bentuk spesifik linear: y = (1 − x)y_f + x·y_g = y_f + x·y_fg</li>
    <li>Bentuk terbalik untuk mencari kualitas: x = (y − y_f) / y_fg</li>
    <li>Berlakunya bentuk linear yang sama untuk v, u, h, dan s karena keempatnya sifat ekstensif per satuan massa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat campuran spesifik: y = y_f + x·(y_g − y_f) = y_f + x·y_fg untuk y ∈ {v, u, h, s}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma dua arah: (1) jika x diketahui → hitung v, u, h, s dengan y = y_f + x·y_fg; (2) jika salah satu sifat (misalnya h) diketahui → cari x = (h − h_f)/h_fg, cek 0 ≤ x ≤ 1, lalu hitung sifat lainnya (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P = 100 kPa (v_f = 0,001043, v_g = 1,6941 m³/kg; u_f = 417,40, u_fg = 2.088,2 kJ/kg; h_f = 417,51, h_fg = 2.257,5 kJ/kg; s_f = 1,3028, s_fg = 6,0562 kJ/(kg·K)), campuran dengan x = 0,70 memiliki v = 1,1862 m³/kg, u = 1.879,14 kJ/kg, h = 1.997,76 kJ/kg, dan s = 5,5421 kJ/(kg·K). Latihan: Pada tekanan 100 kPa yang sama, jika entalpi terukur adalah h = 1.500 kJ/kg, hitung kualitas uap x dan volume spesifik v.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk sifat intensif non-ekstensif seperti viskositas, konduktivitas termal, atau kecepatan suara.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung kolom f, g, dan fg tabel jenuh (Bab 7) ke studi kasus tangki dan ekspansi uap (Bab 8D–8E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus y = y_f + x·y_g (lupa mengurangkan y_f dari y_g) sehingga nilai sifat melebihi batas uap jenuh.</p>

  </details>

  <details>
  <summary><h3>C. Kualitas Uap versus Fraksi Volume Fase Gas</h3></summary>

  <p><strong>Catatan:</strong> Mengungkap perbedaan mencolok antara fraksi massa x dan fraksi ruang (void fraction) yang ditempati uap di dalam wadah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi volume uap α dan membuktikan mengapa campuran ber-kualitas rendah sudah tampak hampir seluruhnya penuh uap secara visual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fraksi volume uap (void fraction) α = V_g / (V_f + V_g)</li>
    <li>Relasi konversi α = (x·v_g) / [v_f + x·(v_g − v_f)]</li>
    <li>Alasan fisik disparitas ekstrem: rasio v_g/v_f air pada 100 kPa mencapai sekitar 1.624 kali</li>
    <li>Implikasi desain pemisah uap-cair (steam separator) dan tinggi ruang uap dalam drum ketel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi volume uap: α = V_g / V_total = (x·v_g) / v_campuran; fraksi volume cair: 1 − α = V_f / V_total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung volume tiap fase secara terpisah: V_g = m·x·v_g dan V_f = m·(1 − x)·v_f, lalu bagi V_g dengan V_total = V_f + V_g (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P = 100 kPa dan kualitas uap x = 0,70 (v_campuran = 1,1862 m³/kg, v_g = 1,6941 m³/kg), fraksi volume yang diisi uap adalah α = (0,70 × 1,6941) / 1,1862 = 0,9997 (99,97% volume tangki berisi uap, hanya 0,03% berisi air cair). Bahkan pada x = 0,05 saja, uap sudah memenuhi 98,8% ruang tangki. Latihan: Hitung fraksi volume uap pada P = 100 kPa ketika kualitas uap hanya x = 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fraksi ruang dinamis (slip ratio) pada aliran vertikal dua fase di pipa riser.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi fisis dari lonjakan volume spesifik yang dipelajari di Bab 2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak bahwa tangki yang separuh penuh air secara visual berarti kualitas uapnya x = 0,50; kenyataannya saat V_f = V_g pada 100 kPa, kualitas uap x sangat mendekati 0,0006 (0,06%).</p>

  </details>

  <details>
  <summary><h3>D. Menentukan Massa Cair dan Uap pada Tangki Kaku</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan perhitungan v = V/m bersama rumus kualitas uap untuk menganalisis bejana bertekanan tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tekanan/suhu jenuh, kualitas x, serta massa fase cair dan uap dalam tangki kaku bervolume diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan volume spesifik total rata-rata v = V_tangki / m_total</li>
    <li>Uji posisi v terhadap [v_f, v_g] pada T atau P yang diketahui</li>
    <li>Perhitungan kualitas x = (v − v_f)/v_fg diikuti m_g = x·m_total dan m_f = (1 − x)·m_total</li>
    <li>Aplikasi praktis pemantauan inventori air-uap pada akumulator uap industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume tangki konstan: V = V_f + V_g = m_total·v; massa total: m_total = m_f + m_g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan baku: (1) hitung v = V/m; (2) baca v_f dan v_g pada T atau P diketahui; (3) pastikan v_f kurang dari v kurang dari v_g; (4) cari x = (v − v_f)/(v_g − v_f); (5) hitung m_g = x·m dan m_f = m − m_g (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tangki kaku 2 m³ diisi 5 kg campuran air-uap pada P = 100 kPa. Volume spesifik rata-rata v = 2/5 = 0,40 m³/kg. Karena v_f = 0,001043 kurang dari 0,40 kurang dari 1,6941 = v_g, maka x = (0,40 − 0,001043)/(1,6941 − 0,001043) = 0,2356. Dengan demikian terdapat m_g = 1,178 kg uap dan m_f = 3,822 kg air cair. Latihan: Ulangi perhitungan massa cair dan uap apabila massa total dalam tangki 2 m³ tersebut ditingkatkan menjadi 10 kg pada 100 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung laju perpindahan kalor dinding tangki atau tegangan hoop pelat bejana tekan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung untuk penerapan lintasan isokorik Subbab 3E dan studi kasus terpadu Subbab 18B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung volume spesifik memakai massa uap saja alih-alih massa total campuran di dalam tangki.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Energi Dalam, Entalpi, dan Entropi Uap Basah</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan kualitas uap dengan tiga sifat energi utama yang diperlukan dalam analisis termodinamika lanjut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun profil sifat lengkap (T, P, v, u, h, s) dari satu keadaan uap basah dan mengecek akurasi melalui identitas h = u + Pv.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan simultan u, h, dan s setelah kualitas x diperoleh dari v atau sifat lain</li>
    <li>Penggunaan nilai delta (u_fg, h_fg, s_fg) langsung dari tabel untuk meminimalkan galat pembulatan</li>
    <li>Validasi numerik silang: h_hasil harus sama dengan u_hasil + P·v_hasil</li>
    <li>Makna fisik kandungan energi uap basah bagi sistem pemanas dan turbin uap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas cek silang: h = u + P·v (kJ/kg dengan P dalam kPa, v dalam m³/kg) dan h_fg = T_sat(K)·s_fg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menemukan x, hitung u = u_f + x·u_fg, h = h_f + x·h_fg, dan s = s_f + x·s_fg; lalu uji |h − (u + P·v)| kurang dari 0,5 kJ/kg sebagai cek integritas pembulatan (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan contoh Subbab 8B pada P = 100 kPa dan x = 0,70 (v = 1,1862 m³/kg, u = 1.879,14 kJ/kg, h = 1.997,76 kJ/kg), nilai cek u + P·v = 1.879,14 + 100 × 1,1862 = 1.997,76 kJ/kg, tepat cocok hingga dua desimal. Latihan: Untuk uap basah pada 100 kPa dengan entropi s = 4,90 kJ/(kg·K), cari kualitas x, entalpi h, serta lakukan cek identitas h = u + P·v.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran kualitas uap menggunakan kalorimeter throttling tidak dibahas rinci di subbab ini (analisis ekspansi isentalpik dirujuk ke Subbab 12D).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok dua fase dan menyiapkan data awal untuk analisis uap panas lanjut (Bab 9) serta diagram T-s/h-s (Bab 11–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan s_fg dalam satuan J/(kg·K) sementara s_f dalam kJ/(kg·K) tanpa konversi faktor 1000.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pembacaan Tabel Uap Panas Lanjut (Superheated Vapor)</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan membaca blok tabel uap panas lanjut pada daerah di kanan kubah kejenuhan, termasuk teknik interpolasi linear satu variabel dan interpolasi ganda (bilinear) dua variabel.</p>

  <details>
  <summary><h3>A. Kriteria Identifikasi Uap Panas Lanjut</h3></summary>

  <p><strong>Catatan:</strong> Memastikan fluida benar-benar berada di sebelah kanan kubah sebelum mengambil angka dari tabel superheated.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan empat ketidaksamaan ekuivalen untuk memverifikasi status uap panas lanjut dari pasangan sifat apa pun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria temperatur: T lebih dari T_sat pada tekanan P diketahui</li>
    <li>Kriteria tekanan: P kurang dari P_sat pada temperatur T diketahui</li>
    <li>Kriteria sifat spesifik: v lebih dari v_g, u lebih dari u_g, h lebih dari h_g, atau s lebih dari s_g pada P atau T diketahui</li>
    <li>Pencantuman T_sat di samping label tekanan pada setiap blok tabel superheated sebagai alat cek cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uap panas lanjut (superheated vapor): daerah dua variabel bebas (P, T) di mana P dan T independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: setiap kali membuka blok tekanan P di tabel superheated, selalu baca nilai T_sat dalam tanda kurung di header blok; jika T_soal ≤ T_sat, segera tutup tabel superheated dan kembali ke tabel jenuh atau subcooled (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok P = 1,0 MPa (T_sat = 179,88 °C), baris pertama dimulai dari kondisi jenuh 179,88 °C lalu berlanjut 200 °C, 250 °C, 300 °C, dan seterusnya. Air pada 1,0 MPa dan 250 °C sah berada di tabel ini karena 250 °C lebih dari 179,88 °C. Latihan: Tentukan apakah titik (P = 1,0 MPa, T = 160 °C) dan (P = 0,5 MPa, v = 0,50 m³/kg) boleh dicari di tabel superheated.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uap superheated tekanan tinggi di atas batas Region 2 IAPWS-IF97 (100 MPa).</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung dari uji fase Subbab 7C dan konsep superheat di Subbab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan pembacaan tabel superheated pada P = 1,0 MPa untuk T = 150 °C dengan melakukan ekstrapolasi ke bawah T_sat; titik itu adalah cairan terkompresi.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Blok Tekanan Konstan pada Tabel Superheated</h3></summary>

  <p><strong>Catatan:</strong> Menavigasi tata letak kisi tekanan-suhu dua dimensi untuk mengekstrak keempat sifat utama (v, u, h, s).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca langsung nilai v, u, h, dan s untuk pasangan (P, T) yang tercantum tepat pada tabel superheated.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan tabel berdasarkan blok tekanan meningkat (misalnya 0,01 MPa, 0,10 MPa, 0,50 MPa, 1,0 MPa, 10 MPa)</li>
    <li>Baris suhu T di dalam setiap blok dengan kolom v, u, h, s</li>
    <li>Tren fisis saat P konstan dan T naik: v, u, h, dan s seluruhnya meningkat</li>
    <li>Tren fisis saat T konstan dan P naik: v dan s turun tajam, sementara u dan h berubah relatif moderat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi data dua dimensi: y = y(P, T) untuk y ∈ {v, u, h, s}; satuan umum P dalam MPa (1 MPa = 1.000 kPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan: (1) temukan blok tekanan P yang tepat; (2) telusuri ke bawah menuju baris suhu T; (3) baca keempat kolom secara sejajar; (4) verifikasi satuan tekanan blok (MPa vs bar vs kPa) agar tidak meleset seribu kali lipat (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok P = 1,0 MPa, baris T = 250 °C mencatat v = 0,23275 m³/kg, dan baris T = 300 °C mencatat v = 0,25799 m³/kg (terlihat kenaikan volume spesifik sekitar 10,8% saat suhu naik 50 °C). Latihan: Bandingkan arah perubahan v, h, dan s ketika uap air 300 °C ditekan dari 0,1 MPa ke 1,0 MPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyalin seluruh halaman tabel superheated ke dalam buku BP63 (sesuai Batas Cakupan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi teknik interpolasi satu dan dua variabel di Subbab 9C–9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membaca satuan tekanan MPa sebagai kPa atau mengambil baris dari blok tekanan di sebelahnya karena tabel dicetak rapat dua kolom.</p>

  </details>

  <details>
  <summary><h3>C. Interpolasi Linear Satu Variabel</h3></summary>

  <p><strong>Catatan:</strong> Menaksir sifat uap di antara dua baris suhu atau dua blok tekanan yang berdekatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai sifat y secara akurat menggunakan interpolasi linear satu arah beserta pemeriksaan batas logisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi kemiringan konstan (garis lurus lokal) di antara dua titik data terdekat (x₁, y₁) dan (x₂, y₂)</li>
    <li>Rumus interpolasi linear: y = y₁ + [(x − x₁)/(x₂ − x₁)] · (y₂ − y₁)</li>
    <li>Penggunaan interpolasi untuk mencari sifat y dari T atau sebaliknya mencari T dari sifat h/s/v diketahui</li>
    <li>Pemeriksaan batas wajib: y wajib berada di antara y₁ dan y₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi posisi linear: f = (x − x₁)/(x₂ − x₁) dengan 0 kurang dari f kurang dari 1; maka y = y₁ + f·(y₂ − y₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sistematis: (1) identifikasi dua baris pengapit x₁ kurang dari x kurang dari x₂; (2) hitung rasio jarak f = (x − x₁)/(x₂ − x₁); (3) terapkan f ke selisih y₂ − y₁; (4) periksa bahwa hasil akhir terletak di antara y₁ dan y₂ (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mencari volume spesifik uap air pada P = 1,0 MPa dan T = 270 °C di antara T₁ = 250 °C (v₁ = 0,23275 m³/kg) dan T₂ = 300 °C (v₂ = 0,25799 m³/kg). Fraksi f = (270 − 250)/(300 − 250) = 0,40, sehingga v(270 °C) = 0,23275 + 0,40 × (0,25799 − 0,23275) = 0,24285 m³/kg. Latihan: Gunakan data yang sama untuk menentukan taksiran suhu T jika volume spesifik uap pada 1,0 MPa adalah v = 0,2480 m³/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi spline kubik atau regresi polinomial orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas langsung ke kasus dua variabel pada Subbab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan interpolasi silang pada rentang sangat lebar (misalnya melompati 200 °C) atau lupa memeriksa tanda negatif saat y₂ kurang dari y₁.</p>

  </details>

  <details>
  <summary><h3>D. Interpolasi Linear Ganda (Bilinear) Dua Variabel</h3></summary>

  <p><strong>Catatan:</strong> Menangani keadaan uap panas lanjut ketika baik tekanan P maupun suhu T tidak tercantum bulat pada tabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan interpolasi bilinear secara berurutan pada empat titik sudut kisi (P₁,T₁), (P₁,T₂), (P₂,T₁), (P₂,T₂) secara konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan empat titik sudut persegi panjang yang mengapit titik sasaran (P, T)</li>
    <li>Tahap 1: dua interpolasi linear terhadap T pada P₁ dan pada P₂</li>
    <li>Tahap 2: satu interpolasi linear terhadap P di antara kedua hasil tahap 1</li>
    <li>Bukti komutatifitas: menginterpolasi P dulu lalu T menghasilkan angka akhir yang identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi ganda: f_T = (T − T₁)/(T₂ − T₁) dan f_P = (P − P₁)/(P₂ − P₁); y(P,T) = (1−f_P)y(P₁,T) + f_P·y(P₂,T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tata rapi dalam tabel 2×2: (1) catat P₁ kurang dari P kurang dari P₂ dan T₁ kurang dari T kurang dari T₂; (2) hitung y(P₁, T) dan y(P₂, T); (3) interpolasi di antara keduanya dengan f_P; (4) cek apakah y akhir berada di antara min dan max keempat sudut (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mencari sifat pada P = 1,2 MPa dan T = 270 °C (mengapit P₁ = 1,0 MPa dan P₂ = 1,5 MPa, serta T₁ = 250 °C dan T₂ = 300 °C), mula-mula hitung f_T = 0,40 pada masing-masing blok 1,0 MPa dan 1,5 MPa, lalu gabungkan kedua hasil tersebut menggunakan f_P = (1,2 − 1,0)/(1,5 − 1,0) = 0,40. Misalnya jika v(1,0 MPa, 270 °C) = 0,24285 m³/kg dan v(1,5 MPa, 270 °C) = 0,15945 m³/kg, maka v(1,2 MPa, 270 °C) = 0,24285 + 0,40 × (0,15945 − 0,24285) = 0,20949 m³/kg. Latihan: Ulangi verifikasi sifat komutatif dengan menginterpolasi P terlebih dahulu baru T menggunakan contoh ilustrasi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan untuk daerah sangat dekat titik kritis di mana kelengkungan sifat sangat tajam (lebih tepat memakai perangkat lunak IAPWS-IF97).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan puncak pembacaan tabel uap yang sangat berguna saat mengevaluasi data pembangkit listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata aritmetika sederhana dari keempat titik sudut tanpa memperhitungkan jarak f_T dan f_P yang tidak selalu 0,5.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus Pembacaan Uap Keluaran Ketel dan Masuk Turbin</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan identifikasi fase, pemilihan blok, dan interpolasi dalam skenario operasional pembangkit uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi perubahan volume spesifik dan penurunan entalpi yang tersedia dari data tabel uap masuk turbin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil kondisi khas pembangkit skala menengah: keluar ketel/superheater pada P = 4–10 MPa, T = 450–540 °C</li>
    <li>Alasan teknis memakai uap panas lanjut tinggi: menaikkan entalpi masuk turbin dan mencegah kondensasi dini di sudu akhir</li>
    <li>Kerugian jatuh tekanan (pressure drop) di pipa uap utama antara keluar boiler dan katup masuk turbin</li>
    <li>Perbandingan volume spesifik uap masuk turbin bertekanan tinggi terhadap uap keluaran tekanan rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δh_tersedia = h_masuk − h_keluar (kJ/kg); derajat superheat ΔT_sup = T_masuk − T_sat(P_masuk).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur inspeksi teknis: (1) pastikan titik masuk berada di daerah superheated dan cek ΔT_sup; (2) baca h₁ dan s₁; (3) jika ada jatuh tekanan adiabatik tanpa kerja di pipa utama (h tetap), cari T₂ dengan interpolasi di blok tekanan baru P₂ (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap air meninggalkan pemanas lanjut ketel pada 10 MPa dan 500 °C (T_sat = 311,00 °C) sehingga memiliki derajat superheat tinggi ΔT_sup = 189,00 °C. Jika terjadi rugi gesekan pipa yang menurunkan tekanan menjadi 9,5 MPa pada entalpi konstan, suhu uap ikut turun sedikit akibat efek Joule–Thomson ringan di daerah superheated. Latihan: Jelaskan mengapa peningkatan suhu masuk turbin pada tekanan tetap menaikkan entalpi spesifik h sekaligus menurunkan risiko keausan sudu akibat tetes air.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung daya listrik generator ataupun efisiensi termal siklus Rankine penuh (topik pembangkit daya terpisah).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk memetakan proses masuk-keluar turbin pada diagram T-s (Bab 11) dan Mollier h-s (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jatuh tekanan pipa uap utama dan menyamakan sifat di header ketel langsung dengan sifat di nosel turbin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Cairan Terkompresi (Subcooled) dan Aproksimasi Praktis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas wilayah cairan di kiri kubah kejenuhan, baik melalui tabel cairan terkompresi tekanan tinggi maupun aproksimasi cair jenuh yang sering dipakai insinyur pada air umpan ketel dan sistem pendingin.</p>

  <details>
  <summary><h3>A. Kriteria Identifikasi Cairan Terkompresi</h3></summary>

  <p><strong>Catatan:</strong> Memastikan suatu keadaan cairan benar-benar berada di bawah suhu jenuh sebelum memakai aturan aproksimasi atau tabel Region 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi status cairan terkompresi dari perbandingan (P, T) maupun sifat spesifik v, u, h, s terhadap garis cair jenuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria tekanan: P lebih dari P_sat pada temperatur T diketahui</li>
    <li>Kriteria temperatur: T kurang dari T_sat pada tekanan P diketahui</li>
    <li>Kriteria sifat spesifik: v kurang dari v_f, u kurang dari u_f, h kurang dari h_f, atau s kurang dari s_f</li>
    <li>Alasan sebutan ganda: compressed liquid (fokus tekanan tinggi) dan subcooled liquid (fokus suhu rendah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cairan terkompresi / subcooled liquid: daerah satu fase di sebelah kiri kurva cair jenuh (x = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek cepat: (1) jika T diketahui, cari P_sat(T) dan pastikan P lebih dari P_sat(T); (2) jika P diketahui, cari T_sat(P) dan pastikan T kurang dari T_sat(P); (3) hitung ΔT_sub = T_sat(P) − T bila relevan (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air pada T = 80 °C dan P = 5 MPa berada jauh di daerah cairan terkompresi karena P_sat(80 °C) = 47,416 kPa ≪ 5.000 kPa. Secara setara, pada P = 5 MPa (T_sat = 263,94 °C), air 80 °C memiliki derajat subcooling 183,94 °C. Latihan: Tentukan apakah air pada (a) 20 °C, 1 atm dan (b) 150 °C, 0,4 MPa (P_sat(150 °C) = 0,4762 MPa) termasuk cairan terkompresi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perilaku air superdingin metastabil di bawah 0 °C tanpa membeku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji fase Subbab 7C dan mengontraskan daerah kiri kubah terhadap daerah kanan kubah di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka tabel cairan terkompresi hanya karena melihat tekanan besar 5 MPa tanpa mengecek suhu; air pada 5 MPa dan 300 °C sudah menjadi uap panas lanjut.</p>

  </details>

  <details>
  <summary><h3>B. Pembacaan Tabel Cairan Terkompresi pada Tekanan Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menavigasi blok tabel khusus tekanan tinggi (≥ 5 MPa) tempat ketergantungan sifat pada tekanan mulai berarti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca v, u, h, dan s dari blok tekanan tinggi tabel cairan terkompresi serta mengamati tren perubahan tiap sifat saat P naik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan tabel cetak yang umumnya baru dimulai pada P = 5 MPa, 10 MPa, 15 MPa, 20 MPa, hingga 50 MPa</li>
    <li>Alasan tekanan rendah (kurang dari 5 MPa) jarang dicetak terpisah: perbedaan sifat terhadap cair jenuh sangat tipis</li>
    <li>Tren pada T konstan dan P naik: v turun sedikit, u dan s turun tipis, sementara h naik cukup nyata akibat suku Pv</li>
    <li>Kapan wajib menggunakan interpolasi atau IAPWS-IF97 Region 1 (suhu mendekati kritis atau P lebih dari 15 MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Region 1 IAPWS-IF97: mencakup cairan terkompresi dari 273,15 K hingga 623,15 K pada P_sat(T) ≤ P ≤ 100 MPa (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan: pilih blok tekanan P ≥ 5 MPa yang paling dekat, baca baris T yang bersesuaian, dan lakukan interpolasi linear bila T atau P berada di antara dua nilai tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada air 80 °C, kenaikan tekanan dari 0,047 MPa (jenuh) ke 5 MPa menurunkan volume spesifik v dari 0,001029 m³/kg menjadi sekitar 0,001027 m³/kg (hanya −0,2%), namun menaikkan entalpi h sekitar +5 kJ/kg akibat kontribusi suku Pv. Latihan: Jelaskan mengapa pada pemanasan air di dalam reaktor air bertekanan (PWR, ~15,5 MPa, 300 °C), data Region 1/tabel 15 MPa wajib dipakai daripada aproksimasi kasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaruh borat terlarut atau radiasi terhadap sifat air pendingin reaktor nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding ketelitian untuk aturan aproksimasi praktis pada Subbab 10C–10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira entalpi h cairan selalu turun saat ditekan secara isotermal seperti halnya energi dalam u; nyatanya suku +v·ΔP jauh mengalahkan penurunan kecil u.</p>

  </details>

  <details>
  <summary><h3>C. Aproksimasi Cair Jenuh pada Temperatur yang Sama</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan ketidaksensitifan cairan terhadap tekanan rendah-menengah untuk perhitungan rekayasa cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan aproksimasi v ≈ v_f(T), u ≈ u_f(T), dan s ≈ s_f(T) beserta alasan mengapa variabel kunci yang dipakai harus T dan bukan P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pendekatan baku: v ≈ v_f @ T, u ≈ u_f @ T, dan s ≈ s_f @ T</li>
    <li>Mengapa sifat cair bergantung kuat pada temperatur T dan sangat lemah pada tekanan P</li>
    <li>Risiko fatal jika keliru mengambil nilai v_f, u_f, atau s_f pada tekanan P (karena T_sat(P) bisa berbeda ratusan derajat)</li>
    <li>Validitas baik pada P kurang dari 5 MPa dan T jauh di bawah temperatur kritis 373,95 °C</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi cairan inkompresibel: y(P, T) ≈ y_f(T) untuk y ∈ {v, u, s} (Moran dkk., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) pastikan tidak tersedia tabel tekanan rendah untuk P soal; (2) buka tabel jenuh SUHU pada nilai T soal; (3) salin v_f, u_f, dan s_f; (4) untuk entalpi h, lanjutkan ke koreksi tekanan pada Subbab 10D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air pada T = 80 °C dan P = 1 MPa dapat didekati memakai baris T = 80 °C: v ≈ v_f(80 °C) = 0,001029 m³/kg dan u ≈ u_f(80 °C) = 334,97 kJ/kg. Bila pembaca salah mengambil baris P = 1 MPa (T_sat = 179,88 °C), nilai u_f menjadi 761,39 kJ/kg (melenceng lebih dari 127%!). Latihan: Tentukan nilai aproksimasi v dan u untuk air cair pada 40 °C dan 2 MPa menggunakan baris suhu 40 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi ini kehilangan akurasi saat suhu mendekati 350–374 °C karena kompresibilitas cairan melonjak tajam di dekat titik kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan penerapan langsung sifat kompresibilitas sangat kecil yang dibuktikan di Subbab 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai v_f dan u_f dari tabel tekanan P alih-alih tabel suhu T saat mengerjakan soal cairan terkompresi.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi Tekanan pada Entalpi Cairan Terkompresi</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan suku kerja aliran v_f·(P − P_sat) agar entalpi cairan bertekanan tinggi tetap akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung h ≈ h_f(T) + v_f(T)·(P − P_sat(T)) dan menentukan kapan koreksi tekanan tersebut wajib dipertahankan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari definisi h = u + Pv dengan u ≈ u_f(T) dan v ≈ v_f(T)</li>
    <li>Bentuk praktis: h(P, T) ≈ h_f(T) + v_f(T)·[P − P_sat(T)]</li>
    <li>Besaran koreksi sekitar +1 kJ/kg untuk setiap kenaikan tekanan 1 MPa pada air cair</li>
    <li>Relevansi tinggi dalam perhitungan kerja pompa air umpan ketel w_p ≈ v_f·ΔP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi entalpi: h ≈ h_f(T) + v_f(T)·(P − P_sat(T)), dengan P dan P_sat dalam kPa, v_f dalam m³/kg, sehingga suku koreksi bersatuan kJ/kg (Cengel dkk., 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) buka tabel suhu pada T soal untuk memperoleh h_f, v_f, dan P_sat; (2) hitung ΔP = P − P_sat (kPa); (3) kalikan v_f × ΔP; (4) jumlahkan ke h_f.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk air pada T = 80 °C dan P = 5 MPa (5.000 kPa), dari tabel suhu 80 °C diperoleh P_sat = 47,416 kPa, v_f = 0,001029 m³/kg, dan h_f = 335,02 kJ/kg. Maka h ≈ 335,02 + 0,001029 × (5.000 − 47,416) = 335,02 + 5,10 = 340,12 kJ/kg. Koreksi +5,10 kJ/kg sangat menentukan bila dibandingkan kerja pompa ideal. Latihan: Hitung h aproksimasi air pada 80 °C dan 10 MPa serta tentukan persentase kenaikan relatif terhadap h_f(80 °C).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis efisiensi pompa sentrifugal dan rugi gesekan impeller (ranah mesin fluida/BP65).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup prosedur lengkap membaca tiga tabel utama air (jenuh, superheated, subcooled) sebelum masuk ke diagram T-s dan h-s.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan tekanan dalam MPa ke dalam rumus saat h_f dalam kJ/kg sehingga suku koreksi v_f·ΔP menjadi seribu kali terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Galat Aproksimasi pada Air Umpan Ketel</h3></summary>

  <p><strong>Catatan:</strong> Mengukur batas toleransi kesalahan metode pendekatan sederhana terhadap data akurat bertekanan tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan secara teknis kapan aproksimasi h_f(T) tanpa koreksi sudah memadai dan kapan koreksi v_f·ΔP atau Region 1 wajib dipakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan galat h relatif pada P = 0,5 MPa (galat ~0,1%), 5 MPa (galat ~1,5%), dan 15 MPa (galat ~4,5%)</li>
    <li>Pengaruh terhadap evaluasi daya pompa siklus daya uap (galat 100% jika suku v·ΔP dihilangkan!)</li>
    <li>Dampak kenaikan suhu menuju 300 °C di mana kompresibilitas cairan mulai signifikan</li>
    <li>Rekomendasi praktis standar rekayasa: pakai koreksi v·ΔP untuk seluruh analisis pompa dan ketel ≥ 1 MPa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif persen: ε = |h_aproks − h_ref| / h_ref × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pilihan: (1) pemanasan isobarik ketel tekanan rendah (kurang dari 1 MPa) dengan Δh besar (~2.000 kJ/kg) → h ≈ h_f(T) memadai; (2) analisis pompa atau air bertekanan ≥ 5 MPa → wajib pakai koreksi v·ΔP atau tabel terkompresi/IAPWS-IF97 (IAPWS, 2007).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika air umpan ketel 80 °C masuk pompa dari 0,05 MPa ke 5 MPa, mengabaikan suku +5,10 kJ/kg memang hanya menyebabkan galat 1,5% pada nilai absolut h = 340 kJ/kg, tetapi menghasilkan galat 100% (kerja pompa nol!) pada perhitungan selisih Δh_pompa. Latihan: Mengapa insinyur pembangkit tetap menggunakan tabel/software IAPWS-IF97 untuk suhu air 310 °C pada 15 MPa walau suhu itu masih di bawah T_sat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ketidakpastian instrumen sensor tekanan dan termokopel di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan masukan untuk protokol pemilihan metode sifat pada Subbab 18A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap galat 1,5% pada sifat h selalu kecil tanpa memeriksa apakah besaran yang dicari adalah selisih dua entalpi yang kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Diagram T-s untuk Zat Murni</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan sifat entropi (yang konsep dasar Hukum II-nya dibahas pada BP62) dengan peta fase zat murni T-s. Fokusnya adalah membaca geometri kubah, isobar, kualitas konstan, dan lintasan isentropik.</p>

  <details>
  <summary><h3>A. Bentuk Kubah Kejenuhan pada Bidang T-s</h3></summary>

  <p><strong>Catatan:</strong> Memahami transformasi bentuk kubah kejenuhan ketika sumbu horizontal diganti dari volume spesifik v menjadi entropi spesifik s.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar sketsa diagram T-s air yang lebih simetris dibanding T-v dan mengenali posisi titik kritis di puncaknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal temperatur T (K atau °C) dan sumbu horizontal entropi spesifik s (kJ/(kg·K))</li>
    <li>Garis cair jenuh (x = 0) menanjak landai ke kanan atas, garis uap jenuh (x = 1) menurun ke kanan bawah</li>
    <li>Bentuk kubah relatif simetris dengan puncak di titik kritis (T_c = 647,096 K, s_c ≈ 4,41 kJ/(kg·K))</li>
    <li>Alasan garis uap jenuh air memiliki kemiringan negatif (dT/ds kurang dari 0), disebut fluida basah (wet fluid)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluida basah (wet fluid): fluida yang kurva uap jenuhnya miring negatif pada diagram T-s sehingga ekspansi isentropik dari uap jenuh masuk ke daerah campuran dua fase.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ciri utama gambar T-s air: plot dua garis melengkung bertemu di puncak T_c = 373,95 °C; garis x = 0 di kiri dan garis x = 1 di kanan membentuk lonceng hampir simetris (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada air 100 kPa, s_f = 1,3028 kJ/(kg·K) dan s_g = 7,3590 kJ/(kg·K) (lebar kubah 6,056 kJ/(kg·K)). Saat tekanan naik ke titik kritis 22,064 MPa, keduanya menyatu di s_c ≈ 4,41 kJ/(kg·K). Latihan: Bandingkan bentuk kubah T-s air terhadap kubah T-v air dari sisi simetri dan rasio lebar bawah terhadap puncak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fluida kering (dry fluid) atau isentropik seperti hidrokarbon berat untuk siklus ORC.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan definisi entropi BP62 ke dalam geometri zat murni yang dibangun pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar sisi kanan kubah air (x = 1) miring ke kanan atas seperti pada refrigeran tertentu, sehingga salah memprediksi arah kondensasi ekspansi turbin.</p>

  </details>

  <details>
  <summary><h3>B. Garis Isobar di Daerah Cair, Campuran, dan Uap Panas Lanjut</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri bagaimana satu kurva tekanan tetap berbelok di dalam diagram T-s.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar dua garis isobar bertingkat pada diagram T-s dan menjelaskan alasan isobar cair terkompresi hampir menempel pada garis x = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumpukan rapat garis isobar di sebelah kiri kubah (cair terkompresi hampir berhimpit dengan x = 0)</li>
    <li>Segmen garis lurus horizontal di dalam kubah (T = T_sat tetap saat s naik)</li>
    <li>Kenaikan melengkung ke kanan atas pada daerah uap panas lanjut</li>
    <li>Semakin jauh ke atas kiri lokasi isobar ketika tekanan operasi P dinaikkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gradien isobar pada bidang T-s: (∂T/∂s)_P = T / c_p lebih dari 0 di daerah berfase tunggal (Moran dkk., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sketsa isobar: (1) gambar garis tipis sedikit di sebelah kiri garis x = 0 (hampir berimpit); (2) potong garis x = 0 lalu tarik garis datar ke garis x = 1; (3) lanjutkan melengkung naik ke kanan atas dengan kemiringan positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena cairan hampir inkompresibel, selisih entropi antara air cair 80 °C pada 5 MPa dan air cair jenuh 80 °C sangat kecil (~−0,004 kJ/(kg·K)), sehingga pada skala cetak diagram T-s, isobar 5 MPa hampir tidak dapat dibedakan dari garis cair jenuh di daerah suhu rendah. Latihan: Mengapa kemiringan kurva isobar pada daerah uap panas lanjut makin curam ketika temperatur semakin tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus perubahan entropi cair inkompresibel s₂ − s₁ = c ln(T₂/T₁) (dirujuk ke Subbab 17D).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara visual alasan aproksimasi s ≈ s_f(T) yang digunakan pada Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis isobar di daerah cair terkompresi terpisah jauh di sebelah kiri garis cair jenuh.</p>

  </details>

  <details>
  <summary><h3>C. Garis Kualitas Konstan di Dalam Kubah Kejenuhan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan kontur rasio massa uap di dalam daerah dua fase sebagai panduan visual langsung bagi ekspansi uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir kualitas uap x secara proporsional dari jarak horizontal titik pada segmen datar diagram T-s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian proporsional panjang segmen horizontal: x = (s − s_f) / (s_g − s_f)</li>
    <li>Kurva kontur x = 0,2; 0,4; 0,6; 0,8 yang semuanya memancar dari titik kritis</li>
    <li>Makna praktis kontur x = 0,90 sebagai ambang keamanan umum pada keluaran turbin uap basah</li>
    <li>Identifikasi cepat apakah sebuah ekspansi menaikkan atau menurunkan kebasahan uap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tuas horizontal pada T-s: x = (jarak dari x=0 ke titik) / (lebar total kubah pada T tersebut).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir kualitas tanpa kalkulator: bagi secara visual garis datar T = konstan menjadi 10 ruas sama panjang; titik yang jatuh 1 ruas di kiri garis x = 1 memiliki x ≈ 0,90 (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 100 °C (s_f = 1,307, s_g = 7,354 kJ/(kg·K)), titik dengan entropi s = 6,75 kJ/(kg·K) jatuh pada x = (6,75 − 1,307)/(7,354 − 1,307) = 0,90, tepat di tepi kanan kubah dekat batas erosi turbin. Latihan: Sketsa tiga titik pada isobar 100 kPa di diagram T-s masing-masing pada x = 0,25, x = 0,50, dan x = 0,75.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi erosi tetes air terhadap kecepatan ujung sudu turbin secara metalurgi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus linear Bab 8B ke dalam representasi grafis yang siap dipakai pada ekspansi turbin di Bab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak kualitas secara diagonal sepanjang garis miring isentropik alih-alih secara horizontal sepanjang garis suhu konstan.</p>

  </details>

  <details>
  <summary><h3>D. Proses Isentropik (Garis Vertikal) dan Isotermal (Garis Datar)</h3></summary>

  <p><strong>Catatan:</strong> Membaca langsung dua proses ideal terpenting dalam teknik mesin dari geometri ortogonal diagram T-s.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan ekspansi isentropik dan pemanasan isotermal pada diagram T-s serta membaca perubahan kualitas atau fase yang terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proses isentropik (s = konstan, adiabatik reversibel) sebagai garis lurus vertikal</li>
    <li>Ekspansi isentropik uap panas lanjut menuju daerah dua fase (suhu dan tekanan turun, kualitas menurun)</li>
    <li>Proses isotermal (T = konstan) sebagai garis lurus horizontal (berimpit dengan isobar di dalam kubah)</li>
    <li>Deviasi proses nyata (irreversibel): entropi naik sehingga garis ekspansi turbin membelok sedikit ke kanan bawah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses isentropik: Δs = 0 (s₂ = s₁); efisiensi isentropik dibahas penuh pada BP62 dan BP65.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah lacak ekspansi isentropik: (1) plot titik 1 di daerah superheated; (2) tarik garis vertikal lurus ke bawah hingga memotong isobar keluaran P₂; (3) jika titik 2s berada di dalam kubah, gunakan s₂s = s₁ untuk menghitung x₂s = (s₁ − s_f₂)/s_fg₂ (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika uap air 4 MPa, 400 °C (s₁ ≈ 6,769 kJ/(kg·K)) berekspansi secara isentropik menuju tekanan kondensor 10 kPa (s_g = 8,1488 kJ/(kg·K), s_f = 0,6492 kJ/(kg·K)), garis vertikal lurus turun menembus kubah sehingga titik keluar 2s memiliki kualitas x₂s = (6,769 − 0,6492)/(8,1488 − 0,6492) = 0,816 (uap basah 18,4% air). Latihan: Arahkan garis dari titik yang sama ke kanan bawah untuk menggambarkan ekspansi adiabatik tak-reversibel; apakah kualitas keluaran naik atau turun dibanding x₂s?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan efisiensi isentropik dan daya turbin nyata tidak diulang karena menjadi fokus BP62 dan BP65.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah transisi menuju diagram Mollier h-s (Bab 12) yang juga memetakan proses isentropik sebagai garis vertikal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar ekspansi adiabatik nyata turbin ke kiri bawah (s₂ kurang dari s₁), yang melanggar Hukum II Termodinamika.</p>

  </details>

  <details>
  <summary><h3>E. Luas di Bawah Kurva T-s sebagai Kalor Reversibel</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan analogi geometris antara luas di bawah kurva P-v (kerja) dan luas di bawah kurva T-s (kalor).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan besar kalor reversibel q_rev = ∫ T ds secara kualitatif untuk perbandingan dua lintasan pemanasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna geometris integral q_rev = ∫ T ds (dengan T mutlak dalam K) sebagai luas di bawah kurva T-s</li>
    <li>Bentuk persegi panjang q_rev = T_sat·s_fg = h_fg untuk penguapan isobarik di dalam kubah</li>
    <li>Perbandingan grafis siklus Carnot (persegi panjang) vs siklus Rankine pada bidang T-s</li>
    <li>Syarat mutlak reversibel internal: untuk proses tak-reversibel, luas ∫ T ds lebih besar dari kalor aktual akibat pembangkitan entropi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalor reversibel internal per satuan massa: q_int,rev = ∫₁² T ds (kJ/kg dengan T dalam K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi cepat di dalam kubah: luas persegi panjang antara x = 0 dan x = 1 pada T_sat selalu sama dengan h_fg = T_sat(K)·(s_g − s_f) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguapan air pada 100 kPa (T_sat = 372,76 K, s_fg = 6,0562 kJ/(kg·K)) memiliki luas persegi panjang di bawah garis datar sebesar 372,76 × 6,0562 = 2.257,5 kJ/kg, tepat sama dengan kalor laten penguapan h_fg. Latihan: Mengapa suhu T harus selalu dinyatakan dalam kelvin saat menghitung luas q_rev di bawah kurva T-s?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan analisis pembangkitan entropi σ_gen yang sudah dibahas tuntas di BP62.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung konseptual antara geometri T-s dan diagram energi langsung h-s pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap luas di bawah kurva ekspansi adiabatik nyata turbin menyatakan kalor masuk; untuk proses adiabatik tak-reversibel, q = 0 meski ds lebih dari 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Diagram h-s (Diagram Mollier) untuk Analisis Uap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas diagram entalpi-entropi (h-s) atau diagram Mollier yang sangat populer di ruang kendali pembangkit uap karena perubahan entalpi Δh dapat dibaca langsung sebagai jarak vertikal.</p>

  <details>
  <summary><h3>A. Anatomi Diagram Mollier (h-s) dan Posisi Titik Kritis</h3></summary>

  <p><strong>Catatan:</strong> Memahami tata letak unik sumbu h terhadap s dan pergeseran lokasi titik kritis dibanding diagram T-s.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan orientasi garis cair jenuh, garis uap jenuh, dan titik kritis pada diagram h-s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal entalpi h (kJ/kg) dan sumbu horizontal entropi s (kJ/(kg·K))</li>
    <li>Garis uap jenuh (x = 1) membelah bagian tengah bagan sebagai batas utama uap kering vs uap basah</li>
    <li>Pergeseran titik kritis ke lereng kiri (bukan di puncak kurva!) pada h-s</li>
    <li>Bagian bagan yang lazim dicetak untuk industri uap: fokus di sekitar garis x = 1, kualitas tinggi (x ≥ 0,5), dan uap panas lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Mollier: plot entalpi spesifik h terhadap entropi spesifik s, pertama kali diperkenalkan oleh Richard Mollier (1904).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ciri pembeda terhadap T-s: puncak maksimum nilai entalpi pada garis saturasi uap (h_g,maks ≈ 2.803 kJ/kg) terjadi sekitar P ≈ 3 MPa, jauh di sebelah kanan bawah titik kritis (P_c = 22,064 MPa, h_c ≈ 2.084 kJ/kg) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bagan Mollier kertas ukuran A3 standar untuk turbin uap, sumbu h biasanya dimulai dari sekitar 1.800 hingga 3.800 kJ/kg agar daerah kerja turbin (ekspansi uap panas lanjut menuju uap basah x = 0,80–1,00) dapat dibaca dengan ketelitian ±5 kJ/kg. Latihan: Jelaskan mengapa titik kritis pada diagram h-s tidak berada di titik entalpi tertinggi kurva kejenuhan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram Mollier versi udara lembap (psikrometrik h-x) yang termasuk kajian tata udara.</p>

  <h4>Keterkaitan</h4>
  <p>Mengalihkan perspektif energi dari T-s (Bab 11) ke pembacaan selisih entalpi langsung Δh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari titik kritis tepat di puncak tertinggi lengkungan h-s seperti halnya pada diagram T-v dan T-s.</p>

  </details>

  <details>
  <summary><h3>B. Keluarga Garis Isobar, Isoterm, dan Kualitas Uap pada h-s</h3></summary>

  <p><strong>Catatan:</strong> Menguasai pola empat keluarga kurva yang saling bersilangan pada satu lembar diagram Mollier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kemiringan garis P = konstan, T = konstan, dan x = konstan baik di daerah uap panas lanjut maupun daerah basah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis isobar (P = konstan): garis lurus miring di dalam kubah dengan kemiringan (∂h/∂s)_P = T_sat(K)</li>
    <li>Garis isoterma (T = konstan): berimpit dengan isobar di dalam kubah, lalu mendatar horizontal saat masuk ke daerah superheated (gas ideal)</li>
    <li>Garis kualitas konstan (x = konstan): membentang hampir sejajar di bawah garis x = 1</li>
    <li>Keberadaan sudut patah tajam pada isoterma tepat saat melintasi garis uap jenuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gradien isobar pada h-s: (∂h/∂s)_P = T; pada daerah uap panas lanjut tekanan rendah, (∂h/∂T)_P ≈ c_p sehingga isoterma mendekati garis datar (h = h(T)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji visual cepat: (1) temukan perpotongan garis isobar P dan garis isoterm T di daerah atas (superheated); (2) pastikan kedua garis berpotongan tegas di atas garis x = 1 (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam kubah, garis tekanan P = 100 kPa (T_sat = 372,76 K) memiliki kemiringan konstan sebesar 372,76 kJ/kg per kJ/(kg·K), lebih landai dibanding isobar P = 10 MPa (T_sat = 584,15 K). Di luar kubah pada suhu 500 °C dan tekanan rendah, garis isoterm 500 °C tampak hampir horizontal karena h uap mendekati fungsi T saja. Latihan: Jelaskan secara matematis mengapa garis isobar di dalam daerah campuran pada h-s berupa garis lurus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas garis volume spesifik konstan v pada bagan Mollier khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi modal utama membaca penurunan entalpi isentropik dan proses throttling pada Subbab 12C–12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung membedakan garis tekanan (selalu menanjak ke kanan atas) dengan garis suhu (mendatar di kanan garis x = 1) pada bagan cetak padat.</p>

  </details>

  <details>
  <summary><h3>C. Pembacaan Cepat Δh_s pada Ekspansi Turbin Ideal</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kemudahan diagram Mollier untuk menemukan kerja ideal turbin hanya dengan menarik satu garis vertikal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan entalpi isentropik Δh_s dan kualitas keluaran x₂s secara grafis dari satu titik masuk turbin ke tekanan buang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah plot titik masuk turbin (P₁, T₁) di daerah superheated</li>
    <li>Penarikan garis lurus vertikal (s = konstan) turun hingga memotong isobar tekanan buang P₂</li>
    <li>Pembacaan langsung Δh_s = h₁ − h₂s sebagai panjang segmen vertikal</li>
    <li>Pembacaan langsung x₂s bila titik potong jatuh di bawah garis uap jenuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan entalpi isentropik: Δh_s = h₁ − h₂s (kJ/kg); untuk ekspansi nyata, tarik garis miring ke kanan bawah dari h₁ ke h₂ = h₁ − η_T·Δh_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur grafis 3 langkah: (1) tandai titik 1 di (P₁, T₁) dan baca h₁; (2) letakkan penggaris vertikal tepat melalui titik 1 hingga memotong kurva P₂; (3) baca h₂s dan x₂s di titik potong lalu hitung Δh_s = h₁ − h₂s (IAPWS, 2007).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap air pada P₁ = 4 MPa, T₁ = 400 °C (h₁ ≈ 3.214 kJ/kg, s₁ ≈ 6,77 kJ/(kg·K)) diekspansikan secara isentropik hingga P₂ = 0,1 MPa (100 kPa). Tarikan vertikal pada s = 6,77 memotong isobar 0,1 MPa di daerah basah sekitar x₂s ≈ 0,903 dan h₂s ≈ 2.456 kJ/kg, sehingga Δh_s ≈ 758 kJ/kg tersedia langsung tanpa interpolasi tabel. Latihan: Jika efisiensi isentropik turbin adalah 80%, tentukan titik keluar aktual (h₂) pada diagram Mollier dan apakah kualitas keluaran naik atau turun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi rugi mekanis bantalan poros atau rugi exhaust hood turbin uap.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan padanan grafis cepat bagi evaluasi efisiensi turbin di BP65.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca skala sumbu entropi sebagai nilai tekanan atau menarik garis miring alih-alih vertikal untuk kondisi ideal isentropik.</p>

  </details>

  <details>
  <summary><h3>D. Pembacaan Proses Throttling Isentalpik (Katup Ekspansi)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan garis horizontal h = konstan pada diagram Mollier untuk menganalisis aliran melalui katup pencekik dan kalorimeter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah uap basah akan mengering menjadi uap panas lanjut saat melewati katup throttling adiabatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri proses throttling (penurunan tekanan lewat katup/orifice tanpa kerja dan tanpa kalor): h₂ = h₁</li>
    <li>Lintasan throttling pada h-s berupa garis lurus horizontal ke arah kanan (tekanan turun, entropi naik)</li>
    <li>Mekanisme pengeringan uap basah menuju garis x = 1 dan daerah superheated</li>
    <li>Prinsip dasar kalorimeter throttling untuk mengukur kualitas uap basah pipa industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses isentalpik: h₂ = h₁ (Δh = 0) dengan P₂ kurang dari P₁ dan s₂ lebih dari s₁ (akibat gesekan irreversibel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan kualitas dari kalorimeter throttling: (1) ukur T₂ dan P₂ uap panas lanjut setelah katup; (2) plot titik 2 di bagan h-s untuk membaca h₂; (3) tarik garis horizontal ke kiri hingga memotong isobar pipa utama P₁; (4) baca x₁ langsung pada titik potong (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap basah bertekanan P₁ = 1 MPa dicekik melewati katup hingga P₂ = 100 kPa dan terukur bersuhu T₂ = 120 °C (superheated, h₂ ≈ 2.716 kJ/kg). Menarik garis mendatar ke kiri dari h = 2.716 menuju isobar 1 MPa menunjukkan x₁ = (2.716 − 762,5)/2.014,6 = 0,970 (kualitas 97%). Latihan: Jelaskan batas kelembapan minimum pipa uap agar kalorimeter throttling masih bekerja (titik 2 wajib keluar di kanan garis x = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan persamaan efek Joule–Thomson μ_JT = (∂T/∂P)_h pada gas kriogenik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi catatan Subbab 8E mengenai pengukuran kualitas uap secara eksperimental.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis throttling menuju kiri (entropi berkurang) atau miring ke bawah seperti ekspansi turbin.</p>

  </details>

  <details>
  <summary><h3>E. Keunggulan dan Keterbatasan Skala Grafis versus Tabel Digital</h3></summary>

  <p><strong>Catatan:</strong> Menilai secara objektif kapan diagram Mollier unggul dan kapan insinyur wajib beralih ke perangkat lunak IAPWS-IF97.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat baca sifat (grafis Mollier vs tabel uap vs kode digital) berdasarkan kebutuhan kecepatan visual vs ketelitian numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan Mollier: intuisi instan, pemetaan visual banyak tahap ekspansi, deteksi cepat kesalahan baca</li>
    <li>Keterbatasan Mollier: resolusi baca terbatas (±5 hingga ±10 kJ/kg), kesulitan membaca daerah cair dan tekanan rendah</li>
    <li>Keunggulan komputasi digital (IAPWS-IF97): presisi 5–7 digit signifikan, otomatis untuk optimasi parametrik</li>
    <li>Strategi ganda rekayasa: validasi hasil kode digital selalu menggunakan sketsa cepat Mollier/T-s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi baca bagan cetak: umumnya Δh ≈ ±5 kJ/kg dan Δs ≈ ±0,02 kJ/(kg·K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih alat: (1) estimasi lapangan/rapat desain → diagram Mollier; (2) ujian kuliah presisi menengah → tabel uap + interpolasi; (3) simulasi siklus pembangkit & garansi kontrak → pustaka IAPWS-IF97 (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada turbin uap berlaju alir massa 100 kg/s, ketidakpastian baca grafis sebesar ±5 kJ/kg menghasilkan ketidakpastian daya sebesar ±(100 kg/s × 5 kJ/kg) = ±500 kW (0,5 MW). Pada turbin besar 100 MW ber-entalpi jatuh 1.000 kJ/kg, selisih ±10 kJ/kg setara ±1% daya listrik (~1 MW). Oleh karena itu, desain akhir selalu menggunakan perhitungan digital IAPWS-IF97, sedangkan diagram Mollier dipakai untuk memverifikasi kewajaran hasil komputer. Latihan: Hitung ketidakpastian daya absolut jika laju alir massa uap adalah 40 kg/s dengan toleransi baca bagan ±6 kJ/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan merek perangkat lunak komersial simulasi proses (Aspen, EES, dll.).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok tabel & diagram energi (Bab 7–12) sebelum beralih ke model persamaan keadaan gas nyata (Bab 13–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hasil pembacaan layar/kode perangkat lunak tanpa melakukan cek kewajaran posisi titik pada bagan T-s atau h-s.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Penyimpangan Gas Nyata dan Faktor Kompresibilitas (Z)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengawali blok ketiga BP63: mengapa uap bertekanan tinggi menyimpang dari hukum gas ideal (yang dipelajari penuh di BP64) dan bagaimana faktor kompresibilitas Z mengukur penyimpangan tersebut.</p>

  <details>
  <summary><h3>A. Definisi Faktor Kompresibilitas (Z) dan Batas Gas Ideal</h3></summary>

  <p><strong>Catatan:</strong> Mengukur seberapa jauh perilaku P-v-T gas atau uap nyata menyimpang dari persamaan Pv = RT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor kompresibilitas Z dari data tabel uap serta menafsirkan makna fisis Z kurang dari 1, Z = 1, dan Z lebih dari 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Z = (P·v)/(R·T) = v_aktual / v_ideal</li>
    <li>Nilai Z = 1 untuk gas ideal; penyimpangan |Z − 1| mengukur besarnya ketidakidealan</li>
    <li>Penyebab Z kurang dari 1 (dominasi gaya tarik antarmolekul pada tekanan menengah) vs Z lebih dari 1 (dominasi tolakan volume molekul pada tekanan sangat tinggi)</li>
    <li>Batas praktis uap air sebagai gas ideal: akurat pada tekanan sangat rendah (kurang dari 10 kPa atau jauh di daerah uap panas lanjut)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kompresibilitas: Z = Pv/(RT), tak berdimensi; untuk air, konstanta gas spesifik R = R_u/M = 8,31446/18,01528 = 0,46152 kJ/(kg·K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) pastikan T dalam kelvin dan P dalam kPa; (2) hitung v_ideal = RT/P; (3) bagi v_aktual (dari tabel) dengan v_ideal untuk mendapatkan Z (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada uap air P = 10 MPa (10.000 kPa) dan T = 400 °C (673,15 K), volume spesifik aktual tabel adalah v = 0,02641 m³/kg. Sementara v_ideal = 0,46152 × 673,15 / 10.000 = 0,03107 m³/kg. Faktor kompresibilitasnya Z = 0,02641 / 0,03107 = 0,850 (menyimpang 15% dari gas ideal karena gaya tarik antarmolekul!). Latihan: Hitung nilai Z untuk uap air pada 0,1 MPa dan 400 °C jika v_aktual ≈ 3,103 m³/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan persamaan gas ideal, proses politropik, atau kapasitas panas gas ideal (cakupan BP64).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani batas atas validitas BP64 dengan kebutuhan persamaan kubik nyata di Bab 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu Celsius dalam rumus Z = Pv/(RT) atau menganggap uap air di atas titik didih selalu bersifat gas ideal tanpa mengecek tekanan.</p>

  </details>

  <details>
  <summary><h3>B. Sifat Tereduksi (P_R, T_R) dan Volume Pseudo-Tereduksi (v_R)</h3></summary>

  <p><strong>Catatan:</strong> Menormalisasi tekanan, suhu, dan volume menggunakan parameter titik kritis agar perilaku berbagai fluida dapat disandingkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tekanan tereduksi P_R, suhu tereduksi T_R, dan volume spesifik pseudo-tereduksi v_R untuk uap air.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi P_R = P/P_c dan T_R = T/T_c (selalu dengan T dan T_c mutlak dalam kelvin)</li>
    <li>Alasan pemakaian v_R = v_aktual / (R·T_c / P_c) ketimbang v/v_c karena Z_c bervariasi antar zat</li>
    <li>Aturan praktis tekanan rendah: bila P_R ≪ 1 (misalnya P_R kurang dari 0,05), gas hampir selalu berperilaku ideal</li>
    <li>Aturan praktis suhu tinggi: bila T_R lebih dari 2, penyimpangan kecil kecuali pada tekanan sangat ekstrem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat tereduksi: P_R = P/P_c, T_R = T/T_c, dan v_R = v_aktual / (RT_c/P_c); untuk air: T_c = 647,096 K, P_c = 22,064 MPa (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur normalisasi: (1) konversi T ke K; (2) samakan satuan P dengan P_c (MPa); (3) hitung P_R = P/22,064 dan T_R = T/647,096; (4) cek posisi (P_R, T_R) terhadap zona ideal (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uap air pada P = 10 MPa dan T = 400 °C (673,15 K), diperoleh P_R = 10 / 22,064 = 0,453 dan T_R = 673,15 / 647,096 = 1,040. Karena P_R cukup besar dan T_R tepat sedikit di atas 1, uap menyimpang signifikan dari gas ideal. Latihan: Hitung P_R dan T_R untuk uap air pada 0,1 MPa dan 200 °C, lalu prediksi apakah gas ideal akurat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi tereduksi tiga parameter Lee–Kesler yang memerlukan faktor asentrik ω.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai T_R ini dipakai langsung dalam modifikasi fungsi α persamaan SRK pada Subbab 15D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung T_R dengan derajat Celsius (400/373,95 = 1,070) alih-alih kelvin (673,15/647,096 = 1,040), yang merusak pembacaan bagan kompresibilitas.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip Keadaan Bersesuaian dan Bagan Nelson–Obert</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan data penyimpangan puluhan gas berbeda ke dalam satu bagan universal Z(P_R, T_R).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan konsep prinsip keadaan bersesuaian untuk menaksir Z dan volume spesifik suatu gas saat tabel khususnya tidak tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi prinsip keadaan bersesuaian: pada (P_R, T_R) sama, semua gas memiliki nilai Z yang kurang lebih sama</li>
    <li>Struktur bagan kompresibilitas umum Nelson–Obert: kurva T_R di atas bidang (P_R, Z)</li>
    <li>Cara membaca v jika (P, T) diketahui, atau P jika (v, T) diketahui (memakai garis v_R)</li>
    <li>Akurasi tipikal 2–5% untuk gas nonpolar dan penurunan akurasi bagi molekul polar kuat seperti air</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagan universal Z = f(P_R, T_R); v_aktual = Z·(RT/P).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur baca bagan: (1) hitung dua sifat tereduksi (P_R dan T_R, atau T_R dan v_R); (2) temukan titik potong kurva pada bagan Nelson–Obert; (3) baca Z pada sumbu vertikal; (4) hitung besaran target melalui Pv = ZRT (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gas dengan P_R = 0,45 dan T_R = 1,05, pembacaan bagan kompresibilitas umum memberi Z ≈ 0,85, yang sejalan dengan perhitungan uap air aktual pada Subbab 13A (Z = 0,850). Untuk gas polar pada P_R lebih tinggi, penyimpangan bisa membesar karena ikatan hidrogen. Latihan: Mengapa uap air pada 0,1 MPa (P_R = 0,0045) boleh dihitung dengan gas ideal tanpa perlu membuka bagan Nelson–Obert?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencetak ulang gambar penuh bagan Nelson–Obert beresolusi tinggi (dirujuk ke buku teks acuan).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat besar parameter kritis T_c dan P_c dari Subbab 3B bagi rekayasa gas nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bagan dua parameter Nelson–Obert untuk cairan jenuh atau fluida sangat polar mendekati titik kritis lalu berharap galat di bawah 0,5%.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Deviasi Z Uap Air Bertekanan Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Mengamati peta besarnya galat hukum gas ideal di berbagai rentang tekanan-temperatur uap air.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi perubahan nilai Z sepanjang kurva uap jenuh air dari tekanan vakum hingga titik kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai Z uap jenuh pada 10 kPa (≈0,998), 100 kPa (≈0,985), 1 MPa (≈0,932), 10 MPa (≈0,74), hingga titik kritis (Z_c = 0,229)</li>
    <li>Alasan uap air jenuh bertekanan rendah (seperti kondensor 10 kPa) tetap sangat dekat ke gas ideal</li>
    <li>Batas bahaya: memakai Pv = RT pada ketel 10–22 MPa menghasilkan kesalahan volume/densitas 25% hingga 336%</li>
    <li>Pengaruh polaritas kuat molekul H₂O terhadap rendahnya nilai Z_c (0,229 vs 0,27–0,29 gas nonpolar)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif densitas akibat asumsi Z = 1: ε_ρ = |ρ_ideal − ρ_aktual|/ρ_aktual = |Z − 1|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ambang: bandingkan v_ideal = RT/P terhadap v_g tabel; bila |Z − 1| lebih dari 0,05 (lebih dari 5%), ganti model gas ideal dengan tabel uap atau persamaan kubik (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tepat pada titik kritis air (T_c = 647,096 K, P_c = 22,064 MPa, v_c = 0,003106 m³/kg), rumus gas ideal memprediksi v_ideal = 0,46152 × 647,096 / 22.064 = 0,01354 m³/kg, lebih dari 4,3 kali lipat lebih besar dari volume nyata (Z_c = 0,2294)! Latihan: Hitung galat relatif pemakaian gas ideal untuk uap air jenuh 100 kPa (v_g = 1,6941 m³/kg, T_sat = 372,76 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi asosiasi ikatan hidrogen molekuler atau EOS SAFT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi kuat mengapa insinyur memerlukan persamaan keadaan van der Waals (Bab 14) serta RK/SRK (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan karena uap air pada 374 °C bersuhu sangat tinggi maka pasti bersifat gas ideal; tekanan tinggi 22 MPa justru mendorong molekul berdekatan ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari Korelasi Grafis ke Persamaan Keadaan Analitik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterbatasan bagan grafis untuk komputasi dan alasan dikembangkannya persamaan keadaan kubik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan bagan kompresibilitas (cepat, visual) terhadap persamaan keadaan analitik (eksplisit, dapat diturunkan, siap komputer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan bagan Z: sulit diintegralkan atau diturunkan untuk mencari u, h, s, serta tak ramah iterasi otomatis</li>
    <li>Kebutuhan bentuk eksplisit P = f(T, v) untuk menghitung integral ∫ P dv dan turunan (∂P/∂T)_v</li>
    <li>Evolusi model analitik: Gas Ideal → van der Waals (1873) → Redlich–Kwong (1949) → SRK (1972) → Peng–Robinson (1976)</li>
    <li>Peran persamaan virial sebagai pendekatan teoretis berbasis mekanika statistik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan keadaan analitik (EOS): relasi tertutup f(P, v, T) = 0; contoh paling sederhana di luar gas ideal adalah polinomial kubik dalam v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan empat kriteria pemilihan: (1) ketersediaan parameter kritis (T_c, P_c, ω); (2) kebutuhan turunan sifat (s, h, u); (3) akurasi daerah cair vs uap; (4) kecepatan komputasi (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uap air pada T = 673,15 K dan v = 0,02641 m³/kg, menghitung turunan (∂P/∂T)_v secara langsung dari gas ideal menghasilkan R/v = 0,46152 / 0,02641 = 17,48 kPa/K, sedangkan dari persamaan van der Waals diperoleh R/(v − b) = 0,46152 / (0,02641 − 0,001692) = 18,67 kPa/K (+6,8% lebih tinggi). Bagan grafis Nelson–Obert tidak memberi ekspresi diferensial analitik seperti itu, sehingga EOS analitik diperlukan. Latihan: Sebutkan dua sifat termodinamika selain entropi yang membutuhkan turunan parsial persamaan P(T, v).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas EOS multi-parameter industri seperti Helmholtz energi bebas penuh (IAPWS-95).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan langsung ke penurunan dan pengujian van der Waals pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih persamaan keadaan yang sangat rumit ketika tekanan sangat rendah (P_R kurang dari 0,01) di mana gas ideal sudah akurat di bawah 0,5%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Persamaan Keadaan van der Waals</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah persamaan kubik pertama dalam sejarah termodinamika (1873) sebagai jembatan konseptual dari gas ideal menuju persamaan kubik rekayasa modern. Fokus ditekankan pada arti fisik parameter a dan b serta perhitungan konstanta untuk air.</p>

  <details>
  <summary><h3>A. Koreksi Gaya Tarik Antarmolekul (a/v²) dan Kovolume (b)</h3></summary>

  <p><strong>Catatan:</strong> Memahami bagaimana dua parameter fisik sederhana mengubah hukum gas ideal agar menangkap perilaku gas nyata dan kondensasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan makna fisis suku koreksi tekanan a/v² dan suku volume terlarang (v − b) pada persamaan van der Waals.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan: [P + a/v²](v − b) = R·T atau P = RT/(v − b) − a/v²</li>
    <li>Parameter b (kovolume): mewakili volume ruang yang ditempati molekul itu sendiri sehingga ruang bebas gerak menyempit menjadi (v − b)</li>
    <li>Parameter a: mewakili intensitas gaya tarik kohesif antarmolekul yang menurunkan tekanan benturan ke dinding wadah sebesar a/v²</li>
    <li>Reduksi ke gas ideal: saat v → ∞, maka a/v² → 0 dan b ≪ v sehingga P → RT/v</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan van der Waals (1873): P = RT/(v − b) − a/v², dengan satuan SI spesifik a dalam kPa·m⁶/kg² dan b dalam m³/kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi: pastikan P dan a/v² sama-sama dalam kPa, v dan b sama-sama dalam m³/kg, serta RT dalam kJ/kg (= kPa·m³/kg) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat uap air dipadatkan mendekati titik kritis (v kecil), baik koreksi volume (v − b) maupun koreksi gaya tarik a/v² membesar drastis. Untuk air, nilai b = 0,001692 m³/kg memberi batas bawah matematis volume cairan, persamaan tidak mengizinkan v ≤ b. Latihan: Jelaskan mengapa pada suhu sangat tinggi suku tolak RT/(v − b) mendominasi sehingga Z dapat melampaui 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan parameter a dan b dari potensial antarmolekul Lennard-Jones.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun modifikasi langsung dari ketidakidealan Z di Bab 13A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan parameter a dan b basis molar (m³/kmol) bersama konstanta gas spesifik R (kJ/(kg·K)) tanpa menyamakan basis massa vs mol.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Konstanta a dan b dari Syarat Titik Kritis</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana dua syarat matematis titik belok isoterma kritis mengunci nilai a dan b dari data (T_c, P_c).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus a = 27R²T_c²/(64P_c) dan b = RT_c/(8P_c) serta menghitung nilainya untuk uap air.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan (∂P/∂v)_T = 0 pada T = T_c, v = v_c menghasilkan −RT_c/(v_c − b)² + 2a/v_c³ = 0</li>
    <li>Penerapan (∂²P/∂v²)_T = 0 pada T = T_c, v = v_c menghasilkan 2RT_c/(v_c − b)³ − 6a/v_c⁴ = 0</li>
    <li>Penyelesaian aljabar menghasilkan v_c = 3b, serta konstanta a dan b dalam bentuk (R, T_c, P_c)</li>
    <li>Keunggulan praktis: hanya perlu mengetahui T_c dan P_c tanpa mengukur gaya antarmolekul secara mikroskopik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta van der Waals: a = 27 R² T_c² / (64 P_c) dan b = R T_c / (8 P_c) (Moran dkk., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung untuk H₂O (R = 0,46152 kJ/(kg·K), T_c = 647,096 K, P_c = 22.064 kPa): (1) b = (0,46152 × 647,096) / (8 × 22.064) = 0,001692 m³/kg; (2) a = 27 × (0,46152)² × (647,096)² / (64 × 22.064) = 1,70539 kPa·m⁶/kg².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memakai hasil penurunan di atas, nilai prediksi volume kritis van der Waals untuk air adalah v_c,vdW = 3b = 3 × 0,001692 = 0,005076 m³/kg, yang lebih besar 63% daripada nilai nyata IAPWS-IF97 (0,003106 m³/kg). Latihan: Verifikasi secara aljabar bahwa substitusi v_c = 3b dan b = RT_c/(8P_c) kembali menghasilkan a = 27R²T_c²/(64P_c).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan parameter a dan b melalui regresi non-linear terhadap seluruh data uap.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan syarat titik belok kritis yang diperkenalkan di Subbab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi P_c dari 22,064 MPa menjadi 22.064 kPa saat memakai R dalam kJ/(kg·K).</p>

  </details>

  <details>
  <summary><h3>C. Faktor Kompresibilitas Kritis Prediksi (Z_c = 3/8) vs Nyata</h3></summary>

  <p><strong>Catatan:</strong> Menguji keterbatasan fundamental persamaan van der Waals dua parameter melalui nilai universal Z_c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa van der Waals memprediksi Z_c = 0,375 untuk semua zat dan membandingkannya dengan data nyata air (0,2294).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi v_c = 3b, a, dan b ke dalam Z_c = P_c·v_c / (R·T_c) = (P_c·3b)/(R·T_c) = 3/8 = 0,375</li>
    <li>Fakta eksperimen: hampir seluruh fluida rekayasa memiliki Z_c antara 0,22 dan 0,31 (air: 0,2294; CO₂: 0,274; N₂: 0,290)</li>
    <li>Kegagalan universalitas dua parameter sebagai alasan dibutuhkannya perbaikan oleh Redlich–Kwong dan faktor asentrik</li>
    <li>Mengapa prediksi volume cairan (v_f) van der Waals biasanya jauh kurang akurat dibanding prediksi volume uap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prediksi universal vdW: Z_c,vdW = 3/8 = 0,375; galat relatif terhadap air: (0,375 − 0,2294)/0,2294 = +63,5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio Z_c,model/Z_c,nyata sebagai tolok ukur cepat kualitas geometris suatu persamaan kubik di dekat puncak kubah (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Akibat nilai Z_c yang terlalu besar (0,375 vs 0,2294), kubah kejenuhan yang dihasilkan persamaan van der Waals melebar terlalu jauh di sisi cair sehingga tidak akurat untuk menghitung kerapatan air cair jenuh pada suhu ruang. Latihan: Jika gas mulia helium memiliki Z_c nyata sekitar 0,302, hitung persentase galat prediksi Z_c van der Waals terhadap helium.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi volume-shift Peneloux untuk memperbaiki densitas cairan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan dasar evaluasi kritis saat membandingkan vdW dengan RK (Z_c = 0,333) pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan van der Waals memberi solusi pasti karena berhasil meniru bentuk kualitatif kurva P-v.</p>

  </details>

  <details>
  <summary><h3>D. Loop van der Waals dan Aturan Luas Sama Maxwell</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan osilasi berbentuk huruf S pada isoterma subkritis persamaan kubik di dalam daerah dua fase.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagian kurva tak stabil (∂P/∂v lebih dari 0), daerah metastabil, dan prinsip kesamaan luas Maxwell untuk menentukan tekanan jenuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga akar real volume (cair, tengah tak stabil, uap) ketika persamaan vdW dipecahkan pada T kurang dari T_c dan P tertentu</li>
    <li>Arti fisik daerah (∂P/∂v)_T lebih dari 0 yang mustahil teramati dalam kesetimbangan stabil</li>
    <li>Aturan luas sama Maxwell (equal-area construction): garis mendatar P_sat memotong loop sedemikian rupa sehingga luas di bawah dan di atas sama</li>
    <li>Makna fisik cabang metastabil: cairan superpanas (superheated liquid) dan uap superdingin (subcooled vapor)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Maxwell: ∫_{v_f}^{v_g} [P_vdW(T, v) − P_sat(T)] dv = 0 (setara kesetaraan potensial kimia / energi bebas Gibbs g_f = g_g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi grafis: tarik garis datar P = P_sat melintasi gelombang huruf S hingga luas lobus kiri (di bawah garis) persis menyamai luas lobus kanan (di atas garis) (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 300 °C (kurang dari T_c air), persamaan van der Waals menghasilkan kurva S dengan bagian tengah miring naik yang tidak fisik. Mengganti bagian bergelombang tersebut dengan garis mendatar menggunakan aturan Maxwell merekonstruksi segmen penguapan tekanan tetap seperti pada diagram P-v Bab 4. Latihan: Jelaskan secara intuitif mengapa menaikkan volume suatu fluida dalam tabung tidak mungkin menaikkan tekanannya pada suhu tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung integral numerik Maxwell secara manual di dalam subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa kubah kejenuhan nyata bersegmen datar sementara polinomial kubik bersifat mulus kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan akar volume tengah pada kurva S van der Waals dalam perhitungan termodinamika teknik; akar tengah tidak punya makna stabil fisik.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Numerik Tekanan Uap Air: Ideal vs van der Waals</h3></summary>

  <p><strong>Catatan:</strong> Menguji secara langsung seberapa besar perbaikan akurasi yang diberikan persamaan van der Waals terhadap gas ideal pada uap air nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tekanan prediksi gas ideal dan van der Waals pada pasangan (T, v) yang diketahui lalu membandingkannya dengan data tabel uap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada dua kondisi uap panas lanjut: (1) 400 °C, v = 0,02641 m³/kg dan (2) 600 °C, v = 0,04 m³/kg</li>
    <li>Perhitungan suku tolak RT/(v − b) dan suku tarik a/v² secara terpisah</li>
    <li>Amati bagaimana suhu lebih rendah (dekat T_c) menghasilkan perbaikan yang jauh lebih dramatis</li>
    <li>Pengantar kebutuhan suku ketergantungan suhu pada parameter a (dibahas pada Bab 15)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data uji 1: T = 673,15 K (400 °C), v = 0,02641 m³/kg (P_tabel ≈ 10.000 kPa); a = 1,70539 kPa·m⁶/kg², b = 0,001692 m³/kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: hitung P_ideal = RT/v; hitung P_tolak = RT/(v − b) dan P_tarik = a/v²; lalu P_vdW = P_tolak − P_tarik (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 400 °C dan v = 0,02641 m³/kg, gas ideal memprediksi P_ideal = 11.763,50 kPa (galat +17,6%), sedangkan van der Waals memberi P_tolak = 12.568,46 kPa dikurangi P_tarik = 2.444,79 kPa = 10.123,67 kPa (galat hanya +1,2%!). Pada T = 600 °C dan v = 0,04 m³/kg, P_ideal = 10.074,47 kPa sedangkan P_vdW = 9.453,56 kPa. Latihan: Hitung persentase galat masing-masing model pada 400 °C dan 0,02641 m³/kg terhadap acuan 10.000 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji komparatif terhadap RK dan SRK ditempatkan khusus di Subbab 15F agar tidak berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu pijakan kuantitatif langsung bagi perbaikan Redlich–Kwong dan Soave–Redlich–Kwong di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan tanda minus di depan suku a/v² sehingga justru menambahkan gaya tarik ke tekanan gas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Persamaan Keadaan Kubik: Redlich–Kwong dan Soave–Redlich–Kwong (SRK)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memiliki enam subbab (A–F) yang memaparkan loncatan akurasi dari van der Waals menuju dua persamaan kubik modern yang paling dikenal dalam teknik mesin dan proses, tanpa masuk ke EOS multikomponen campuran.</p>

  <details>
  <summary><h3>A. Motivasi dan Bentuk Persamaan Redlich–Kwong (RK)</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki kelemahan ketergantungan suhu gaya tarik antarmolekul pada persamaan van der Waals.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan Redlich–Kwong (1949) serta menjelaskan dua modifikasi struktural utamanya dibanding van der Waals.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan: P = RT/(v − b) − a / [T^(1/2)·v·(v + b)]</li>
    <li>Modifikasi pertama: menambahkan faktor 1/√T agar intensitas gaya tarik melemah pada suhu sangat tinggi</li>
    <li>Modifikasi kedua: mengganti penyebut v² menjadi v(v + b) untuk memperbaiki prediksi kompresibilitas</li>
    <li>Keunggulan historis: tetap hanya memakai dua parameter kritis (T_c, P_c) tanpa konstanta tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Redlich–Kwong (RK, 1949): P = RT/(v − b) − a / [T^(1/2) v(v + b)] (Cengel dkk., 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi: satuan konstanta a_RK berbeda dari a_vdW karena terdapat faktor T^(1/2) pada penyebut (kPa·m⁶·K^(1/2)/kg²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat temperatur naik empat kali lipat pada volume tetap, suku koreksi tarik a/(√T v(v+b)) menyusut separuhnya dibanding van der Waals yang mengasumsikan gaya tarik tetap konstan pada segala suhu. Latihan: Tunjukkan bahwa persamaan RK juga mereduksi menjadi hukum gas ideal saat v → ∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi RK khusus untuk gas hidrogen di suhu kriogenik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung keterbatasan van der Waals dari Subbab 14C dan 14E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus penyebut v(v + b) namun keliru menghilangkan faktor T^(1/2) ketika menghitung tekanan RK.</p>

  </details>

  <details>
  <summary><h3>B. Parameter Kritis dan Kompresibilitas Kritis RK</h3></summary>

  <p><strong>Catatan:</strong> Menentukan nilai numerik a_RK dan b_RK dari syarat titik belok kritis serta memeriksa peningkatan Z_c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konstanta a_RK dan b_RK untuk uap air serta membandingkan Z_c,RK terhadap Z_c,vdW.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kritis RK: a_RK = 0,42748 R² T_c^(2,5) / P_c dan b_RK = 0,08664 R T_c / P_c</li>
    <li>Nilai kompresibilitas kritis universal RK: Z_c,RK = 1/3 ≈ 0,333 (membaik dari 0,375 pada vdW)</li>
    <li>Perhitungan nilai numerik untuk air (H₂O): a_RK = 43,9582 kPa·m⁶·K^(1/2)/kg², b_RK = 0,001173 m³/kg</li>
    <li>Perbandingan volume kovolume b_RK yang lebih kecil dan realistis dibanding b_vdW</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kritis RK eksak berasal dari penyelesaian persamaan kubik titik belok: Ω_a = 1/[9(2^(1/3)−1)] ≈ 0,42748, Ω_b = (2^(1/3)−1)/3 ≈ 0,08664 (Smith dkk., 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung untuk H₂O (R = 0,46152, T_c = 647,096 K, P_c = 22.064 kPa): b_RK = 0,08664 × 0,46152 × 647,096 / 22.064 = 0,001173 m³/kg; a_RK = 0,42748 × R² × T_c^2,5 / 22.064 = 43,9582.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Faktor kompresibilitas kritis turun dari 0,375 (vdW) ke 0,333 (RK), memangkas galat relatif terhadap nilai air nyata (0,2294) dari +63,5% menjadi +45,2%. Latihan: Hitung tekanan prediksi RK pada T = 400 °C (673,15 K) dan v = 0,02641 m³/kg menggunakan nilai a_RK dan b_RK air di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan aljabar penuh konstanta 2^(1/3) − 1 langkah demi langkah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan parameter sebelum memperkenalkan faktor asentrik Pitzer pada Subbab 15C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat T_c^2 alih-alih T_c^2,5 pada perhitungan a_RK.</p>

  </details>

  <details>
  <summary><h3>C. Faktor Asentrik Pitzer (ω) dan Geometri Molekul</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan parameter ketiga untuk membedakan gas bulat nonpolar dari molekul memanjang atau polar seperti air.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memaknai faktor asentrik Pitzer (ω) secara fisis dan menjelaskan mengapa ω air jauh lebih besar dibanding gas mulia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi faktor asentrik Pitzer (1955): ω = −log₁₀(P_sat / P_c)|_{T_R = 0,7} − 1,000</li>
    <li>Nilai patokan: ω ≈ 0 untuk gas mulia simetris bulat (argon, kripton, xenon)</li>
    <li>Kenaikan nilai ω untuk molekul memanjang dan polar: N₂ (0,038), CO₂ (0,224), air H₂O (≈0,344)</li>
    <li>Korelasi empiris ω dalam menangkap ketajaman kemiringan kurva tekanan uap zat nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor asentrik: ω = −log₁₀(P_R^sat) − 1 pada T_R = 0,7; tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tafsir cepat: cek seberapa jauh P_sat pada T = 0,7 T_c berada di bawah 0,1 P_c; makin rendah rasionya, makin besar nilai ω dan makin kuat penyimpangan dari bola sederhana (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk air, T = 0,7 × 647,096 K = 452,97 K (179,82 °C). Pada suhu itu P_sat ≈ 0,998 MPa sehingga P_R = 0,998 / 22,064 = 0,0452. Maka ω = −log₁₀(0,0452) − 1 ≈ 1,344 − 1 = 0,344 (ikatan hidrogen kuat!). Latihan: Jika suatu gas memiliki P_sat = 0,10 P_c tepat pada T_R = 0,7, berapa nilai faktor asentrik ω-nya?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi Lee–Kesler penuh untuk tabel faktor kompresibilitas tiga parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input wajib bagi fungsi suhu α(T_R, ω) pada persamaan Soave–Redlich–Kwong di Subbab 15D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai ω selalu positif untuk semua zat; hidrogen dan helium memiliki ω negatif akibat efek kuantum.</p>

  </details>

  <details>
  <summary><h3>D. Modifikasi Soave–Redlich–Kwong (SRK, 1972)</h3></summary>

  <p><strong>Catatan:</strong> Mengganti suku 1/√T yang kaku pada RK dengan fungsi α(T_R, ω) yang disetel khusus terhadap tekanan uap setiap zat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fungsi koreksi m dan α(T_R, ω) pada persamaan SRK untuk uap air pada suhu operasi tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan SRK: P = RT/(v − b) − [a_c·α(T_R, ω)] / [v(v + b)]</li>
    <li>Parameter kritis: a_c = 0,42748 R² T_c² / P_c dan b = 0,08664 R T_c / P_c</li>
    <li>Fungsi koreksi Soave: α(T_R, ω) = [1 + m·(1 − √T_R)]² dengan m = 0,480 + 1,574ω − 0,176ω²</li>
    <li>Keistimewaan pada T = T_c (T_R = 1): α tepat bernilai 1 sehingga konsisten di titik kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan SRK (1972): a(T) = a_c·α(T_R, ω), dengan m = 0,480 + 1,574ω − 0,176ω² (Smith dkk., 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan hitung SRK: (1) hitung m dari ω; (2) hitung T_R = T/T_c (K); (3) hitung α = [1 + m(1 − √T_R)]²; (4) hitung a_c dan b; (5) evaluasi tekanan P dari rumus SRK.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk uap air (ω = 0,344) pada T = 400 °C (673,15 K, T_R = 1,0403): m = 0,480 + 1,574(0,344) − 0,176(0,344)² = 1,0006; α = [1 + 1,0006(1 − √1,0403)]² = 0,9605; a_c = 1,72805 kPa·m⁶/kg²; b = 0,001173 m³/kg. Pada v = 0,02641 m³/kg, SRK menghasilkan P = 10.031,62 kPa (galat +0,32% terhadap 10.000 kPa!). Latihan: Hitung nilai α untuk air ketika T_R = 0,70 dan jelaskan apakah gaya tarik efektif menjadi lebih kuat atau lebih lemah dibanding di titik kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi biner k_ij SRK untuk campuran hidrokarbon-air ataupun modifikasi Peng–Robinson (1976) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan model RK (Subbab 15A–15B) dengan memanfaatkan ω (Subbab 15C).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan ekspresi [1 + m(1 − √T_R)] ketika menghitung α, atau menggunakan T_R dalam Celsius.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk Polinomial Kubik dalam Z dan Strategi Pemilihan Akar</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara memecahkan volume spesifik v dari P dan T yang diketahui menggunakan bentuk tak berdimensi dalam Z.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun koefisien tak berdimensi A dan B untuk persamaan kubik dalam Z serta memilih akar fisik yang benar di daerah dua fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi variabel v = ZRT/P mengubah persamaan kubik menjadi polinomial Z³ + c₂Z² + c₁Z + c₀ = 0</li>
    <li>Parameter tak berdimensi: A = aP/(R²T²) dan B = bP/(RT)</li>
    <li>Bentuk kubik SRK: Z³ − Z² + (A − B − B²)Z − AB = 0</li>
    <li>Aturan memilih akar saat terdapat 3 akar real (T kurang dari T_c): Z_terbesar = fase uap, Z_terkecil (lebih dari B) = fase cair, Z_tengah = tak stabil (dibuang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien SRK: A = a(T)·P / (R²T²), B = b·P / (RT); untuk daerah satu fase superkritis hanya ada 1 akar real positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma komputasi: (1) hitung A dan B pada (P, T) target; (2) pecahkan polinomial kubik derajat 3 secara numerik (Cardano atau Newton–Raphson); (3) saring akar real lebih dari B; (4) pilih akar terbesar untuk gas/uap dan akar terkecil untuk cair (IAPWS, 2007).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu perhitungan SRK pada kondisi jenuh menghasilkan tiga akar real Z₁ = 0,031, Z₂ = 0,145, dan Z₃ = 0,884 (semua lebih dari B = 0,012), maka Z = 0,884 dipakai untuk volume uap jenuh, Z = 0,031 dipakai untuk volume cair jenuh, dan Z = 0,145 wajib dibuang. Latihan: Mengapa akar Z yang bernilai lebih kecil dari parameter B tidak mungkin mewakili volume fluida nyata?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip kode Python/MATLAB lengkap untuk pemecah akar Cardano.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara aljabar konsep Z (Bab 13) dengan penerapan persamaan kubik di perangkat lunak proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari v memakai iterasi manual v = RT/P tanpa memperhatikan keberadaan dua akar fase berbeda ketika suhu di bawah T_c.</p>

  </details>

  <details>
  <summary><h3>F. Uji Komparatif: Gas Ideal vs vdW vs RK vs SRK pada Uap Air</h3></summary>

  <p><strong>Catatan:</strong> Merangkum loncatan akurasi keempat model keadaan pada kondisi uap air bertekanan tinggi yang identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi secara kuantitatif galat relatif tekanan masing-masing EOS terhadap data tabel uap air 10 MPa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan terpadu pada titik uji T = 400 °C (673,15 K) dan v = 0,02641 m³/kg (P_aktual = 10.000 kPa)</li>
    <li>Gas Ideal: P = 11.763,50 kPa (galat +17,64%), tidak menangkap gaya tarik</li>
    <li>van der Waals: P = 10.123,67 kPa (galat +1,24%), perbaikan drastis meski Z_c = 0,375</li>
    <li>Redlich–Kwong: P = 9.984,30 kPa (galat −0,16%) dan SRK: P = 10.031,62 kPa (galat +0,32%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif: ε = (P_model − P_tabel) / P_tabel × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks trade-off sederhana: Gas Ideal (tercepat, akurat hanya P_R ≪ 1) → vdW (nilai pedagogis tinggi) → RK (akurasi uap sangat baik, 2 parameter) → SRK (sangat baik untuk keseimbangan uap-cair, 3 parameter) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk melengkapi evaluasi 400 °C sebelumnya, uji titik baru pada suhu lebih tinggi T = 600 °C (873,15 K) dan v = 0,04 m³/kg (T_R = 1,3493; α_SRK = 0,7027) menghasilkan P_ideal = 10.074,47 kPa, P_vdW = 9.453,56 kPa, P_RK = 9.475,46 kPa, dan P_SRK = 9.641,40 kPa. Terlihat bahwa pada suhu tinggi mendekati 1,35 T_c, faktor koreksi α pada SRK berhasil menaikkan prediksi mendekati nilai gas nyata dibanding vdW dan RK. Latihan: Susun kriteria pemilihan praktis kapan seorang insinyur mesin memakai Gas Ideal, kapan SRK, dan kapan wajib IAPWS-IF97.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan EOS lanjutan seperti Peng–Robinson, Benedict–Webb–Rubin, atau IAPWS-95.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok persamaan keadaan (Bab 13–15) sebelum melompat ke alat diferensial sifat pada Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa RK selalu lebih akurat dari SRK untuk semua fluida dan kondisi; pada kurva tekanan uap jenuh (T kurang dari T_c), SRK umumnya jauh mengungguli RK.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Diferensial Eksak, Fungsi Potensial, dan Hubungan Maxwell</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan jembatan matematis paling elegan dalam termodinamika teknik: bagaimana sifat yang sulit diukur langsung (entropi s) dikaitkan dengan turunan sifat yang mudah diukur (P, v, T) melalui empat hubungan Maxwell.</p>

  <details>
  <summary><h3>A. Empat Potensial Termodinamika Dasar dan Bentuk Diferensialnya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun empat kombinasi energi termodinamika beserta pasangan variabel alaminya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk diferensial eksak untuk u, h, f (Helmholtz), dan g (Gibbs) bagi zat terkompresibel sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi dalam: du = T ds − P dv (variabel alami: s, v)</li>
    <li>Entalpi h = u + Pv: dh = T ds + v dP (variabel alami: s, P)</li>
    <li>Energi bebas Helmholtz f = u − Ts: df = −s dT − P dv (variabel alami: T, v)</li>
    <li>Energi bebas Gibbs g = h − Ts: dg = −s dT + v dP (variabel alami: T, P)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat potensial fundamental: u(s, v), h(s, P), f(T, v), g(T, P); seluruhnya merupakan fungsi keadaan sehingga diferensialnya eksak (Moran dkk., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penurunan cepat melalui transformasi Legendre: mulai dari du = T ds − P dv, lalu tambahkan d(Pv) untuk memperoleh dh, kurangi d(Ts) untuk df, atau keduanya untuk dg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses kesetimbangan dua fase cair-uap di mana P dan T konstan (dP = 0 dan dT = 0), persamaan dg = −s dT + v dP langsung memberi dg = 0, yang berarti energi bebas Gibbs cair jenuh tepat sama dengan uap jenuh (g_f = g_g). Latihan: Lakukan diferensiasi aturan perkalian pada g = h − Ts dan substitusikan dh = T ds + v dP untuk memverifikasi dg = −s dT + v dP.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas potensial kimia multikomponen μ_i untuk sistem bereaksi (ranah termodinamika kimia).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku matematis langsung bagi uji diferensial eksak (Subbab 16B) dan penurunan hubungan Maxwell (Subbab 16C).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menaruh tanda positif/negatif pada suku P dv atau s dT sehingga seluruh empat hubungan Maxwell ikut terbalik tandanya.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Diferensial Eksak (Teorema Clairaut / Euler Reciprocity)</h3></summary>

  <p><strong>Catatan:</strong> Memahami syarat perlu dan cukup agar sebuah bentuk diferensial dz = M dx + N dy merupakan fungsi keadaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji kesamaan turunan silang (∂M/∂y)_x = (∂N/∂x)_y untuk memeriksa sifat eksak suatu ekspresi termodinamika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik sifat keadaan: integral siklik ∮ dz = 0 tidak bergantung lintasan</li>
    <li>Bentuk diferensial total: dz = (∂z/∂x)_y dx + (∂z/∂y)_x dy = M dx + N dy</li>
    <li>Syarat timbal balik Euler: (∂M/∂y)_x = (∂N/∂x)_y (karena turunan kedua campuran saling komutatif)</li>
    <li>Kontras terhadap diferensial tak-eksak δq dan δw yang bergantung lintasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema diferensial eksak: bila z(x, y) halus dan kontinu, maka ∂²z/(∂y∂x) = ∂²z/(∂x∂y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) identifikasi M sebagai koefisien dx dan N sebagai koefisien dy; (2) turunkan M terhadap y pada x tetap; (3) turunkan N terhadap x pada y tetap; (4) bandingkan kedua hasil (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gas ideal Pv = RT, diferensial v = RT/P memberi dv = (R/P) dT − (RT/P²) dP. Cek turunan silang: ∂(R/P)/∂P = −R/P² dan ∂(−RT/P²)/∂T = −R/P² (sama, terbukti eksak!). Sebaliknya, kerja batas δw = P dv tidak lolos uji karena ∂(P)/∂T ≠ 0 sementara koefisien dT bernilai nol. Latihan: Periksa apakah diferensial dz = (2xy) dx + (x² + 3y²) dy merupakan diferensial eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Frobenius atau faktor integrasi umum dalam kalkulus lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi satu-satunya alat kalkulus yang diperlukan untuk menurunkan empat hubungan Maxwell di Subbab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan variabel yang ditahan konstan dalam notasi turunan parsial; dalam termodinamika, (∂u/∂T)_v berbeda dari (∂u/∂T)_P.</p>

  </details>

  <details>
  <summary><h3>C. Penurunan Sistematis Empat Hubungan Maxwell</h3></summary>

  <p><strong>Catatan:</strong> Menghasilkan empat identitas silang fundamental langsung dari empat potensial termodinamika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghafal keempat hubungan Maxwell dengan tepat beserta variabel yang dijaga konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Maxwell 1 (dari du): (∂T/∂v)_s = −(∂P/∂s)_v</li>
    <li>Maxwell 2 (dari dh): (∂T/∂P)_s = (∂v/∂s)_P</li>
    <li>Maxwell 3 (dari df): (∂s/∂v)_T = (∂P/∂T)_v</li>
    <li>Maxwell 4 (dari dg): (∂s/∂P)_T = −(∂v/∂T)_P</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat hubungan Maxwell untuk zat terkompresibel sederhana (Cengel dkk., 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah turun: terapkan uji (∂M/∂y)_x = (∂N/∂x)_y pada masing-masing dari du, dh, df, dan dg. Untuk cepat mengingat tanda: hanya Maxwell 1 dan Maxwell 4 yang memiliki tanda negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Maxwell 3 dari df = −s dT − P dv, M = −s dan N = −P dengan x = T dan y = v. Syarat eksak memberi (∂(−s)/∂v)_T = (∂(−P)/∂T)_v, sehingga tanda negatif saling meniadakan menjadi (∂s/∂v)_T = (∂P/∂T)_v. Latihan: Turunkan Maxwell 4 secara lengkap dari dg = −s dT + v dP dengan menuliskan eksplisit M, N, x, dan y.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan hubungan Maxwell untuk sistem magnetik (M dH) atau tegangan permukaan (σ dA).</p>

  <h4>Keterkaitan</h4>
  <p>Dua hubungan terpenting, Maxwell 3 dan 4, langsung digunakan di Bab 17 untuk Clapeyron dan perubahan sifat u, h, s.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar indeks variabel yang ditahan konstan (misalnya menulis (∂v/∂T)_s padahal seharusnya (∂v/∂T)_P).</p>

  </details>

  <details>
  <summary><h3>D. Interpretasi Fisik Hubungan Maxwell Keempat pada Cair dan Uap</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan persamaan abstrak (∂s/∂P)_T = −(∂v/∂T)_P menjadi prediksi fisik yang dapat dibayangkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah entropi suatu zat naik atau turun ketika ditekan secara isotermal berdasarkan sifat pemuaian termalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna ruas kanan (∂v/∂T)_P: apakah zat memuai atau menyusut ketika dipanaskan pada tekanan tetap</li>
    <li>Zat normal (memuai saat dipanaskan, (∂v/∂T)_P lebih dari 0): menaikkan tekanan secara isotermal menurunkan entropi</li>
    <li>Anomali air cair di antara 0 °C dan 3,98 °C ((∂v/∂T)_P kurang dari 0): menaikkan tekanan secara isotermal justru menaikkan entropi!</li>
    <li>Kecilnya perubahan entropi air cair saat dikompresi karena (∂v/∂T)_P cairan jauh lebih kecil daripada gas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maxwell 4: (∂s/∂P)_T = −(∂v/∂T)_P = −β·v, dengan β = (1/v)(∂v/∂T)_P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis tanda: jika suatu fluida memiliki koefisien ekspansi termal β lebih dari 0, maka kompresi isotermal (dP lebih dari 0) memaksa ds kurang dari 0 (panas dilepas keluar); bila β kurang dari 0 (air 0–4 °C), maka kompresi isotermal justru memberi ds lebih dari 0 (IAPWS, 2007).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gas ideal (v = RT/P), (∂v/∂T)_P = R/P sehingga Maxwell 4 menghasilkan (∂s/∂P)_T = −R/P. Ketika gas ditekan secara isotermal dari P₁ ke P₂, integrasinya memberi Δs = −R ln(P₂/P₁) kurang dari 0 (entropi turun). Sebaliknya, pada air cair 2 °C, (∂v/∂T)_P kurang dari 0 sehingga menekan air 2 °C secara isotermal secara halus menaikkan entropinya. Latihan: Tunjukkan bahwa untuk air tepat pada densitas maksimumnya (3,98 °C), kompresi isotermal menghasilkan perubahan entropi sesaat nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan perubahan suhu adiabatik efek piezokalorik pada karet atau elastomer.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi fisis langsung mengapa persamaan Clapeyron (Subbab 17A) dan Δs cair inkompresibel bekerja sebagaimana mestinya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan tekanan secara isotermal selalu menurunkan entropi pada setiap kondisi air cair, melupakan anomali densitas di bawah 4 °C.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan dari Sifat Terukur (P, v, T) ke Sifat Tak Terukur (u, h, s)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta lengkap bagaimana data eksperimen tekanan-suhu-volume dan kapasitas panas membangun seluruh tabel uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alur kerja insinyur termodinamika saat menyusun tabel sifat uap atau refrigeran baru dari nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan pengukuran laboratorium: P, T, v, dan c_p dapat diukur langsung, sedangkan u, h, dan s tidak memiliki alat ukur langsung</li>
    <li>Peran Maxwell 3 dan 4 dalam mengganti seluruh turunan parsial s menjadi turunan (P, v, T) yang terukur</li>
    <li>Penggabungan data c_p(T) pada tekanan rendah (gas ideal) dengan koreksi EOS nyata (fungsi sisa / departure functions)</li>
    <li>Kaitan filosofis antara hukum teoretis Maxwell dan keandalan tabel IAPWS-IF97</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok sifat terukur: {P, v, T, c_p, c_v}; kelompok sifat turunan: {u, h, s, f, g}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skema penyusunan tabel: (1) ukur kurva P_sat(T) dan v(P, T) di laboratorium; (2) ukur kalor jenis c_p(T) pada tekanan rendah; (3) gunakan hubungan Maxwell untuk menghitung perubahan u, h, s terhadap P atau v; (4) terapkan datum nol di titik tripel (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat refrigeran baru ramah lingkungan ditemukan di laboratorium, para ilmuwan tidak memerlukan 'entalpimeter' atau 'entropimeter'. Mereka cukup memetakan data P-v-T, tekanan jenuh (misalnya P_sat = 0,998 MPa pada 180 °C untuk air), dan kapasitas panas c_p(T), lalu memakai hubungan Maxwell untuk menghitung perubahan u, h, dan s terhadap P atau v (seperti Δs_isotermal ≈ −0,00207 kJ/(kg·K) saat air 20 °C ditekan 10 MPa). Latihan: Identifikasi dua besaran yang tidak dapat diukur langsung oleh sensor fisik namun wajib tersedia pada tabel uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi departure functions secara rinci menggunakan EOS Peng–Robinson (ranah termodinamika kimia lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kerangka teori Maxwell dan menjadi jembatan langsung menuju turunan operasional di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan bahwa tabel uap seperti IAPWS-IF97 diperoleh dengan mengukur langsung nilai s dan u menggunakan alat ukur khusus di laboratorium.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Persamaan Clapeyron, Koefisien Sifat, dan Perubahan Energi/Entalpi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan hubungan Maxwell untuk menurunkan persamaan Clapeyron, koefisien ekspansi/kompresibilitas, serta ekspresi umum perubahan u, h, dan s bagi zat nyata apa pun.</p>

  <details>
  <summary><h3>A. Penurunan Persamaan Clapeyron dari Maxwell Ketiga</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara ketat persamaan yang mengaitkan kemiringan kurva saturasi dengan kalor laten penguapan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan (dP/dT)_sat = h_fg/(T v_fg) dari hubungan Maxwell ketiga dan menerapkannya untuk mengestimasi h_fg air.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan Maxwell 3: (∂s/∂v)_T = (∂P/∂T)_v di dalam daerah dua fase</li>
    <li>Di daerah dua fase, P hanya fungsi T sehingga (∂P/∂T)_v menjadi turunan total (dP/dT)_sat</li>
    <li>Karena suhu T konstan saat penguapan, (∂s/∂v)_T = (s_g − s_f)/(v_g − v_f) = s_fg/v_fg</li>
    <li>Substitusi s_fg = h_fg/T menghasilkan persamaan Clapeyron eksak: (dP/dT)_sat = h_fg / (T·v_fg)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Clapeyron (eksak, tanpa asumsi gas ideal): (dP/dT)_sat = h_fg / (T·v_fg), dengan T dalam K, P dalam kPa, v dalam m³/kg, dan h_fg dalam kJ/kg (Borgnakke dan Sonntag, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi h_fg dari tabel P_sat: (1) aproksimasi kemiringan lokal (dP/dT)_sat ≈ [P_sat(T+ΔT) − P_sat(T−ΔT)] / (2ΔT); (2) baca v_fg pada T; (3) hitung h_fg ≈ T(K) · v_fg · (dP/dT)_sat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sekitar T = 100 °C (373,15 K), P_sat(95 °C) = 84,609 kPa dan P_sat(105 °C) = 120,90 kPa, memberi (dP/dT)_sat ≈ (120,90 − 84,609)/10 = 3,629 kPa/K. Dengan v_fg(100 °C) = 1,671 m³/kg, diperoleh h_fg ≈ 373,15 × 1,671 × 3,629 = 2.262,8 kJ/kg (sangat dekat dengan nilai tabel nyata 2.256,5 kJ/kg, galat +0,28%!). Latihan: Gunakan data yang sama untuk menjelaskan mengapa persamaan Clapeyron tetap berlaku pada transisi padat-cair (peleburan) dan padat-uap (sublimasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpangan kurva sublimasi es dekat 0 K.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan bukti ketat dari rumus yang diperkenalkan secara kualitatif di Subbab 5C dan 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai v_g saja tanpa mengurangkan v_f pada tekanan tinggi mendekati titik kritis; persamaan Clapeyron eksak selalu memakai v_fg = v_g − v_f.</p>

  </details>

  <details>
  <summary><h3>B. Reduksi ke Clausius–Clapeyron dan Batas Keabsahannya</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan dua langkah penyederhanaan matematis yang mengubah persamaan Clapeyron eksak menjadi bentuk logaritmik dua titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan Clausius–Clapeyron dari Clapeyron eksak serta mengevaluasi kapan kedua asumsi penyederhanaannya runtuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi 1: jauh di bawah titik kritis, v_g ≫ v_f sehingga v_fg ≈ v_g</li>
    <li>Asumsi 2: uap bertekanan rendah mendekati gas ideal sehingga v_g ≈ RT/P</li>
    <li>Integrasi dengan asumsi h_fg ≈ konstan menghasilkan ln(P₂/P₁) ≈ (h_fg/R)(1/T₁ − 1/T₂)</li>
    <li>Evaluasi keruntuhan asumsi: di dekat titik kritis v_f mendekati v_g, Z jauh di bawah 1, dan h_fg menyusut cepat ke nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Clausius–Clapeyron: d(ln P_sat)/d(1/T) = −h_fg/R; plot ln(P_sat) terhadap 1/T berupa garis lurus bila h_fg konstan (Cengel dkk., 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek validitas cepat: hitung rasio v_f/v_g dan faktor kompresibilitas Z uap jenuh; jika v_f/v_g kurang dari 0,01 dan Z lebih dari 0,95, Clausius–Clapeyron akurat dengan galat kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada air 100 kPa, v_f/v_g = 0,001043/1,6941 = 0,0006 (kurang dari 0,1%) dan Z ≈ 0,985, sehingga Clausius–Clapeyron sangat akurat. Sebaliknya, pada 10 MPa, v_f/v_g = 0,00145/0,01803 = 0,080 (8%!) dan Z ≈ 0,74, sehingga kedua asumsi penyederhanaan sudah gagal total. Latihan: Mengapa kurva ln(P_sat) vs 1/T air masih terlihat hampir lurus di rentang 20 °C sampai 120 °C?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Antoine tiga parameter maupun persamaan Wagner enam parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup secara ketat topik kurva tekanan uap yang dimulai dari Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Clausius–Clapeyron untuk menginterpolasi titik didih air di dekat tekanan kritis 15–20 MPa.</p>

  </details>

  <details>
  <summary><h3>C. Koefisien Ekspansi Volumetrik (β) dan Kompresibilitas Isotermal (κ_T)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan dua koefisien sifat terukur yang mengontrol perubahan volume zat murni akibat T dan P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan volume relatif akibat pemanasan maupun penekanan menggunakan β dan κ_T serta menghubungkannya dengan selisih c_p − c_v.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien ekspansi volumetrik: β = (1/v)(∂v/∂T)_P (K⁻¹)</li>
    <li>Definisi kompresibilitas isotermal: κ_T = −(1/v)(∂v/∂P)_T (Pa⁻¹ atau MPa⁻¹)</li>
    <li>Hubungan diferensial total volume: dv/v = β dT − κ_T dP</li>
    <li>Hubungan umum selisih kapasitas panas (Mayer termodifikasi): c_p − c_v = T·v·β² / κ_T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gas ideal: β = 1/T dan κ_T = 1/P, sehingga c_p − c_v = Tv(1/T²)/(1/P) = Pv/T = R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek fisis: karena T lebih dari 0, v lebih dari 0, β² ≥ 0, dan κ_T lebih dari 0 untuk stabilitas mekanis, maka c_p ≥ c_v selalu berlaku untuk setiap zat murni di alam (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada air cair 4 °C (tepat pada densitas maksimum), β = 0 sehingga c_p = c_v persis! Pada air cair 20 °C (β ≈ 2,07 × 10⁻⁴ K⁻¹, κ_T ≈ 4,59 × 10⁻¹⁰ Pa⁻¹, v ≈ 0,001002 m³/kg), c_p − c_v = 293,15 × 0,001002 × (2,07 × 10⁻⁴)² / (4,59 × 10⁻¹⁰) ≈ 27,4 J/(kg·K) (~0,65% dari c_p = 4.182 J/(kg·K)). Latihan: Buktikan bahwa untuk padatan/cairan inkompresibel ideal (β = 0), kapasitas panas c_p dan c_v tepat sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koefisien kompresibilitas adiabatik κ_s dan kecepatan suara.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan definisi κ_T dari Subbab 4E dengan kerangka diferensial umum zat murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif pada definisi κ_T sehingga menganggap menaikkan tekanan akan memperbesar volume cairan.</p>

  </details>

  <details>
  <summary><h3>D. Ekspresi Umum Perubahan du, dh, dan ds Zat Nyata</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan tiga persamaan umum untuk menghitung perubahan energi dalam, entalpi, dan entropi hanya dari (c_v, c_p, P, v, T).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan umum du, dh, dan ds beserta suku koreksi ketidakidealan yang muncul akibat hubungan Maxwell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan energi dalam: du = c_v dT + [T(∂P/∂T)_v − P] dv</li>
    <li>Perubahan entalpi: dh = c_p dT + [v − T(∂v/∂T)_P] dP</li>
    <li>Dua persamaan ds (Tds): ds = (c_v/T) dT + (∂P/∂T)_v dv dan ds = (c_p/T) dT − (∂v/∂T)_P dP</li>
    <li>Lenyapnya suku koreksi untuk gas ideal: karena T(∂P/∂T)_v − P = 0 dan v − T(∂v/∂T)_P = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan umum sifat: du, dh, dan ds (Smith dkk., 2022); indeks koefisien sifat c_v = (∂u/∂T)_v dan c_p = (∂h/∂T)_P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi untuk fluida tertentu: (1) masukkan EOS P(T, v) atau v(T, P) ke dalam turunan parsial; (2) sederhanakan suku dalam kurung siku; (3) integralkan sepanjang lintasan perubahan keadaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gas van der Waals P = RT/(v − b) − a/v², turunan (∂P/∂T)_v = R/(v − b), sehingga suku koreksi [T(∂P/∂T)_v − P] tepat sama dengan +a/v²! Ini membuktikan secara elegan bahwa energi dalam gas nyata meningkat saat mengembang isotermal karena molekul harus melawan gaya tarik kohesif. Latihan: Tunjukkan bahwa untuk zat inkompresibel (dv = 0, β = 0), kedua persamaan ds mereduksi menjadi ds = c dT/T.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan integrasi dua jalur untuk EOS kubik SRK secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara eksplisit mengapa asumsi c_p dan c_v saja (BP64) tidak cukup ketika fluida mendekati daerah cair atau titik kritis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung Δh gas nyata pada tekanan tinggi memakai ∫ c_p dT saja tanpa menambahkan suku koreksi [v − T(∂v/∂T)_P] dP.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus: Perubahan Entropi Air Cair saat Kompresi Isotermal</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan persamaan ds dan hubungan Maxwell untuk membuktikan mengapa entropi air cair hampir tak berubah saat dipompa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara kuantitatif Δs air cair ketika ditekan dari tekanan atmosfer ke 10 MPa secara isotermal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan persamaan ds = (c_p/T) dT − (∂v/∂T)_P dP dengan dT = 0</li>
    <li>Substitusi (∂v/∂T)_P = β·v sehingga Δs ≈ −β·v·ΔP (valid untuk β dan v hampir konstan)</li>
    <li>Evaluasi numerik pada air cair 20 °C saat ΔP = 10 MPa</li>
    <li>Perbandingan besarnya |Δs| air cair terhadap gas ideal pada rasio tekanan yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δs_isotermal ≈ −β·v·ΔP (J/(kg·K) dengan β dalam K⁻¹, v dalam m³/kg, ΔP dalam Pa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δs air cair lalu bandingkan dengan Δs_ideal = −R ln(P₂/P₁) pada suhu dan rentang tekanan yang sama (Moran dkk., 2018).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk air cair 20 °C (β = 2,07 × 10⁻⁴ K⁻¹, v = 0,001002 m³/kg), kompresi isotermal dari 0,1 MPa ke 10,1 MPa (ΔP = 10⁷ Pa) menghasilkan Δs ≈ −2,07 × 10⁻⁴ × 0,001002 × 10⁷ = −2,07 J/(kg·K) = −0,00207 kJ/(kg·K). Bandingkan dengan uap/gas ideal untuk rasio tekanan 101×: Δs = −0,46152 × ln(101) = −2,13 kJ/(kg·K), lebih dari 1.000 kali lipat lebih besar! Latihan: Hitung Δs jika tekanan air cair 20 °C dinaikkan 5 MPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemanasan adiabatik minor air cair pada tekanan ultratinggi di atas 100 MPa.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara kuantitatif mengapa garis isobar cairan terkompresi hampir berimpit dengan x = 0 pada diagram T-s (Subbab 11B).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi ΔP dari MPa ke Pa atau kPa sehingga salah orde besar 1.000 atau 1.000.000 kali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Evaluasi Sifat Uap Air dan Kasus Terpadu Industri</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat BP63 menjadi protokol keputusan siap pakai bagi insinyur mesin, diikuti dua studi kasus industri terpadu dan jembatan transisi ke buku BP64 serta BP65.</p>

  <details>
  <summary><h3>A. Protokol Alur Keputusan Pemilihan Sumber Sifat</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan semua aturan dari Bab 1–17 menjadi satu diagram keputusan cepat tanpa ragu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sumber sifat termodinamika paling tepat (tabel, aproksimasi, Mollier, EOS kubik, atau IAPWS-IF97) untuk sembarang soal zat murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: pastikan fluida zat murni dan cek pasangan dua sifat independen (postulat keadaan)</li>
    <li>Tahap 2: buat sketsa diagnosa cepat T-v atau P-v lalu tentukan fase (subcooled, campuran, superheated, superkritis)</li>
    <li>Tahap 3: pilih alat berdasarkan akurasi dan kondisi (cair kurang dari 5 MPa → aproksimasi; desain uap → tabel/IAPWS-IF97; gas nyata tanpa tabel → SRK)</li>
    <li>Tahap 4: jalankan cek konsistensi akhir (h = u + Pv, 0 ≤ x ≤ 1, batas interpolasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki akurasi: IAPWS-IF97 ≈ Tabel Uap Presisi lebih dari Bagan Mollier / EOS Kubik (SRK/RK) lebih dari van der Waals lebih dari Gas Ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 4 gerbang cek wajib sebelum melaporkan angka sifat akhir ke perhitungan neraca energi BP61/BP65 (Smith dkk., 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika diberi soal uap air 100 kPa dan 500 °C, cek P_R = 0,0045 dan T_R = 1,196 menunjukkan Z ≈ 1,00 sehingga gas ideal sudah akurat; tetapi bila tekanan dinaikkan ke 10 MPa (P_R = 0,453), protokol langsung mengalihkan pembaca ke tabel superheated atau SRK. Latihan: Terapkan protokol 4 tahap ini pada tiga skenario: (a) air 30 °C, 3 MPa; (b) uap 1 MPa, v = 0,10 m³/kg; (c) gas propana 2 MPa, 100 °C tanpa tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fluida refrigeran campuran zeotropik atau kriogenik di luar lingkup BP63.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum secara utuh Bab 1, 3, 4, 7–10, 12, 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai metode yang paling rumit secara membabi buta atau memakai asumsi gas ideal tanpa terlebih dahulu mengecek nilai P_R dan T_R.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus Terpadu: Tangki Pemanas Bertekanan Tertutup</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan kasus pemanasan isokorik dari daerah campuran dua fase hingga masuk ke daerah uap panas lanjut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keadaan awal dan akhir pada diagram T-v dan P-v, menghitung tekanan transisi ke uap jenuh, serta menentukan sifat akhir uap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri tangki kaku V = 0,5 m³ berisi m = 2 kg air pada T₁ = 100 °C</li>
    <li>Keadaan 1: hitung v₁ = V/m = 0,25 m³/kg, identifikasi daerah campuran, hitung kualitas x₁ dan tekanan P₁</li>
    <li>Keadaan batas jenuh (x = 1): cari suhu dan tekanan saat tetes air terakhir tepat menguap pada v = 0,25 m³/kg</li>
    <li>Keadaan 2 (lanjut dipanaskan hingga P₂ = 1,0 MPa): verifikasi status superheated (v₂ = 0,25 lebih dari v_g = 0,19436) dan hitung T₂ dengan interpolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kendala tangki kaku: v₁ = v₂ = V/m = konstan = 0,25 m³/kg (lintasan vertikal pada T-v dan P-v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan solusi: (1) hitung v = 0,5/2 = 0,25 m³/kg; (2) pada T₁ = 100 °C (v_f = 0,001043, v_g = 1,672), hitung x₁ = (0,25 − 0,001043)/(1,672 − 0,001043) = 0,149; (3) pada P₂ = 1,0 MPa (v_g = 0,19436), karena v₂ = 0,25 lebih dari 0,19436, buka tabel superheated 1,0 MPa dan interpolasi suhu di antara 250 °C (v = 0,23275) dan 300 °C (v = 0,25799) (Cengel dkk., 2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari interpolasi linear di antara 250 °C dan 300 °C pada 1,0 MPa diperoleh T₂ = 250 + [(0,25 − 0,23275)/(0,25799 − 0,23275)] × 50 = 284,17 °C. Seluruh proses terlihat jelas pada diagram T-v sebagai garis vertikal menembus garis x = 1 menuju uap panas lanjut. Latihan: Hitung massa uap dan air cair mula-mula pada T₁ = 100 °C di dalam tangki tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung laju perpindahan kalor dinding ataupun kebutuhan waktu pemanasan elemen listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan Subbab 3E, 7C, 8D, dan 9C dalam satu persoalan industri utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menjaga v konstan saat pindah ke keadaan 2 dan keliru mencari suhu jenuh T_sat(1,0 MPa) = 179,88 °C sebagai jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus Terpadu: Flash Steam dan Uap Basah Keluaran Ekspansi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung fraksi penguapan spontan ketika air kondensat jenuh bertekanan tinggi diturunkan tekanannya ke tangki flash.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kualitas uap (persentase flash steam) saat air cair jenuh berekspansi secara isentalpik melewati perangkap uap (steam trap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fenomena flash steam: air cair jenuh tekanan tinggi melepaskan sebagian energi sensibel berlebih menjadi kalor laten penguapan</li>
    <li>Kondisi isentalpik h₂ = h₁ pada katup ekspansi menuju tangki flash tekanan rendah</li>
    <li>Perhitungan fraksi massa flash steam: x₂ = (h_f₁ − h_f₂) / h_fg₂</li>
    <li>Aplikasi penghematan energi boiler industri melalui pemanfaatan kembali uap flash tekanan rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi flash steam: x_flash = (h_f,tinggi − h_f,rendah) / h_fg,rendah (Moran dkk., 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) baca h_f pada tekanan tinggi P₁; (2) baca h_f dan h_fg pada tekanan tangki flash P₂; (3) terapkan rumus h₂ = h₁ sehingga x₂ = (h_f₁ − h_f₂)/h_fg₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air kondensat jenuh pada P₁ = 1,0 MPa (h_f₁ = 762,51 kJ/kg) dilepas melalui steam trap menuju tangki flash bertekanan P₂ = 100 kPa (h_f₂ = 417,51 kJ/kg, h_fg₂ = 2.257,5 kJ/kg). Fraksi massa yang spontan berubah menjadi uap adalah x_flash = (762,51 − 417,51) / 2.257,5 = 0,1528 (15,3%). Artinya setiap 1.000 kg/jam kondensat menghasilkan 152,8 kg/jam uap bersih gratis. Latihan: Tentukan berapa persentase flash steam jika tekanan kondensat awal diturunkan menjadi 0,5 MPa (h_f ≈ 640,1 kJ/kg) menuju tangki flash 100 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dimensi nosel pemisah siklon tangki flash atau isolasi termal pipa kondensat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung proses isentalpik Bab 12D dan perhitungan kualitas Bab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 100% air kondensat tetap berupa air cair pada 100 kPa tanpa menghasilkan kepulan uap panas di saluran buang.</p>

  </details>

  <details>
  <summary><h3>D. Keterbatasan Data Standar dan Peran Perangkat Lunak IAPWS-IF97</h3></summary>

  <p><strong>Catatan:</strong> Menutup diskusi sumber data sifat dengan memahami tren industri menuju evaluasi sifat terprogram dan batasan akurasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi batas validitas numerik pustaka properti uap modern dan pentingnya verifikasi independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan efisiensi: tabel cetak statis vs pemanggilan fungsi API (CoolProp, XSteam, IAPWS-IF97)</li>
    <li>Batas ketidakpastian formulasi IF97 yang sangat kecil di sebagian besar region (kurang dari 0,05% pada v, dan kurang dari 0,1–0,2% pada c_p di luar zona kritis)</li>
    <li>Risiko blind trust terhadap perangkat lunak: salah satuan (bar vs kPa vs MPa) atau keluar dari domain air murni (air payau/garam)</li>
    <li>Kewajiban audit silang minimal satu titik keadaan menggunakan tabel teks standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sah IAPWS-IF97: 273,15–1.073,15 K (≤ 100 MPa) dan Region 5 hingga 2.273,15 K (≤ 50 MPa) (IAPWS, 2007).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Praktik baik komputasi rekayasa: (1) dokumentasikan versi pustaka dan satuan di awal skrip; (2) cek satu titik referensi klasik (misalnya 100 kPa, x = 0/1); (3) tambahkan pengecekan rentang suhu/tekanan otomatis sebelum iterasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kesalahan umum saat memanggil fungsi sifat air digital adalah memasukkan tekanan atmosfer sebagai 101.325 (dalam Pa) ke fungsi yang mengharapkan MPa, menghasilkan ekstrapolasi galat atau pesan error. Selalu lakukan uji titik patokan seperti T_sat(0,101325 MPa) = 99,97 °C. Latihan: Sebutkan dua kasus fluida di pabrik tempat pustaka IAPWS-IF97 air murni tidak sah digunakan langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instalasi pustaka kode atau pemrograman API spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengantar arsitektur IAPWS-IF97 pada Subbab 7E dan perbandingan alat di Subbab 12E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin langsung keluaran angka 8 digit desimal dari program tanpa membandingkan kewajarannya terhadap skala fisik dan ketidakpastian model.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis dan Transisi menuju BP64 (Gas Ideal) serta BP65 (Aliran Tunak)</h3></summary>

  <p><strong>Catatan:</strong> Merangkum kompetensi inti BP63 dan menghubungkannya secara mulus ke buku lanjutan dalam rumpun Termodinamika Teknik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hubungan logis antara geometri P-v-T, tabel uap, EOS kubik, dan Maxwell, serta menyiapkan transisi ke BP64 dan BP65.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pilar yang telah dikuasai di BP63: peta fase (T-v, P-v, P-T, T-s, h-s), tabel uap & kualitas x, serta teori gas nyata (Z, vdW, RK, SRK, Maxwell)</li>
    <li>Jembatan ke BP64 (Gas Ideal dan Proses Politropik): kapan model P_R ≪ 1 membolehkan penyederhanaan Pv = RT dan PV^n = konst</li>
    <li>Jembatan ke BP65 (Aliran Tunak): seluruh data v, u, h, s dari BP63 menjadi bahan bakar perhitungan nosel, diffuser, turbin, dan kompresor</li>
    <li>Kesiapan menuju topik lanjutan seperti fluida kriogenik khusus dan campuran gas non-ideal di luar alokasi saat ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat tuntas BP63 → siap memasuki BP64 dan BP65 dalam Rumpun Termodinamika Teknik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa kesiapan pembaca: (1) mampu membaca 3 jenis tabel uap dan interpolasi bilinear; (2) mampu menghitung x dan fraksi volume; (3) mampu menghitung P dari vdW/RK/SRK; (4) mampu menurunkan 4 hubungan Maxwell dan Clapeyron (Borgnakke dan Sonntag, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam analisis lengkap sebuah turbin uap pada BP65, langkah pertama adalah mengambil h₁ dan s₁ uap masuk (misalnya 4 MPa, 400 °C) menggunakan prosedur BP63; langkah kedua menerapkan persamaan energi aliran tunak (SFEE) di BP65 untuk memperoleh daya poros. Latihan: Susun satu paragraf refleksi yang membedakan kapan seorang insinyur memakai materi BP63 dan kapan ia beralih ke BP64.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuka materi perhitungan daya turbin, nosel, ataupun pembakaran gas ideal (diserahkan penuh ke BP64 dan BP65).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup secara utuh rangkaian 18 bab BP63 dan menyambungkan benang merah dengan BP61, BP62, BP64, dan BP65.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada pembacaan angka tabel sebagai tujuan akhir, padahal BP63 adalah fondasi sifat bagi analisis energi dan desain siklus termal sesungguhnya.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Borgnakke, C., &amp; Sonntag, R. E. (2022). <em>Fundamentals of Thermodynamics</em> (ed. ke-10, International Adaptation). John Wiley &amp; Sons. ISBN 978-1-119-82077-2.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2024). <em>Thermodynamics: An Engineering Approach</em> (ed. ke-10). McGraw Hill. ISBN 978-1-266-15211-5.</li>
  <li>IAPWS. (2007). <em>Revised Release on the IAPWS Industrial Formulation 1997 for the Thermodynamic Properties of Water and Steam (IAPWS-IF97)</em>. International Association for the Properties of Water and Steam.</li>
  <li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (ed. ke-9). John Wiley &amp; Sons. ISBN 978-1-119-39138-8.</li>
  <li>Smith, J. M., Van Ness, H. C., Abbott, M. M., &amp; Swihart, M. T. (2022). <em>Introduction to Chemical Engineering Thermodynamics</em> (ed. ke-9). McGraw Hill. ISBN 978-1-260-72147-8.</li>
</ul>
</details>
