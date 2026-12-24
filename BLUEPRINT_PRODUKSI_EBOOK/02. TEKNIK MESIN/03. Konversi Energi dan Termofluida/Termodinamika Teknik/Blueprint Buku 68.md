<h1>Siklus Refrigerasi dan Pompa Kalor</h1>

<h2>Daftar Bab Buku 68</h2>

<p><strong>Batas Cakupan:</strong> Termodinamika siklus refrigerasi dan pompa kalor: perbedaan mesin kalor, kulkas, dan pompa kalor; definisi COP dan satuan kapasitas (kW, TR, BTU/jam); siklus Carnot terbalik sebagai batas teoretis; siklus kompresi uap (VCR) ideal dan aktual; pembacaan diagram log P–h dan T–s; analisis termodinamika komponen utama (kompresor, kondensor, evaporator, katup ekspansi, dan IHX); sifat termodinamika, kode ASHRAE 34, basis entalpi (IIR/ASHRAE), dan basis data NIST REFPROP 10.0; keselamatan serta transisi refrigeran rendah-GWP (ODP, GWP, TEWI, Amendemen Kigali / Perpres No. 129 Tahun 2022); optimasi subcooling, superheating, dan perbandingan R-134a vs R-1234yf vs R-290; siklus bertingkat dan kaskade; siklus transkritikal CO2 (R-744); sistem multi-evaporator dan booster; siklus absorpsi (H2O–LiBr &amp; NH3–H2O); siklus gas (Brayton terbalik); teknologi Peltier, magnetokalorik, dan adsorpsi; termodinamika pompa kalor dan pompa kalor suhu tinggi (HTHP/MVR); analisis Hukum II dan eksergi siklus; serta studi kasus pompa kalor pemanas air hotel tropis. TIDAK membahas psikrometrik udara lembap, perhitungan beban pendinginan gedung, desain ducting, atau instalasi lapangan HVAC (milik rumpun Refrigerasi dan Tata Udara, Buku 49–60); tidak mengulang penurunan dasar Hukum I–II, zat murni, dan aliran tunak (milik Buku 61–65); tidak membahas kimia pembakaran (Buku 69) atau teori eksergi umum di luar siklus refrigerasi (Buku 70).</p>

<p><strong>Profil buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 03. Konversi Energi dan Termofluida | Rumpun Termodinamika Teknik | 19 bab, 102 subbab | Standar satuan SI, basis entalpi IIR, ASHRAE Standard 34, NIST REFPROP 10.0, dan Perpres No. 129 Tahun 2022.</p>

<details>
<summary><h2>Bab 1: Peran Refrigerasi dan Pompa Kalor dalam Termodinamika Teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memposisikan siklus pendinginan dan pemanasan sebagai penerapan Hukum I dan II Termodinamika serta menetapkan satuan kapasitas dan batas cakupan Buku 68.</p>
  <details>
  <summary><h3>A. Arah aliran kalor spontan dan konsep siklus terbalik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mesin kalor (penghasil kerja) dari kulkas dan pompa kalor (pemindah kalor berkerja masuk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan diagram skematik aliran kalor $Q_L$, $Q_H$, dan kerja masuk $W_{\text{in}}$ untuk ketiga perangkat termal.</p>
  <h4>Poin bahasan</h4><p>Arah alami kalor ($T_H \to T_L$), pernyataan Clausius Hukum II, siklus termodinamika terbalik, dan sistem penerima vs pembuang kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi siklus tertutup: $W_{\text{in}} = Q_H - Q_L$ (kJ) atau $\dot{W}_{\text{in}} = \dot{Q}_H - \dot{Q}_L$ (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu mana keluaran yang diinginkan: menyerap $Q_L$ (refrigerasi) atau memasok $Q_H$ (pompa kalor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah lemari pendingin menyerap $2{,}5\ \text{kW}$ dari ruang dingin dan membutuhkan daya kompresor $0{,}8\ \text{kW}$, sehingga kalor yang dibuang ke dapur adalah $\dot{Q}_H = 3{,}3\ \text{kW}$. Latihan: hitung $\dot{W}_{\text{in}}$ bila $\dot{Q}_H = 12\ \text{kW}$ dan $\dot{Q}_L = 9\ \text{kW}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Penurunan formal pernyataan Clausius dan Kelvin–Planck merujuk kembali ke Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi definisi COP di Subbab 1B dan seluruh siklus pada Bab 2–17.</p>
  <h4>Kesalahan umum</h4><p>Mengira kulkas 'menghilangkan' panas tanpa melepaskan kalor lebih besar ke ruangan sekitarnya.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Kinerja (COP) untuk refrigerasi dan pompa kalor</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ukuran kinerja siklus terbalik karena nilai efisiensinya lazimnya lebih besar daripada 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\text{COP}_R$ dan $\text{COP}_{\text{HP}}$ serta membuktikan relasi $\text{COP}_{\text{HP}} = \text{COP}_R + 1$.</p>
  <h4>Poin bahasan</h4><p>Definisi *desired output / required input*, alasan tidak memakai istilah 'efisiensi', serta bentuk laju daya $\dot{Q}/\dot{W}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP}_R = \frac{\dot{Q}_L}{\dot{W}_{\text{in}}}$ dan $\text{COP}_{\text{HP}} = \frac{\dot{Q}_H}{\dot{W}_{\text{in}}} = \text{COP}_R + 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $\dot{Q}_L$, $\dot{Q}_H$, dan $\dot{W}_{\text{in}}$ dinyatakan dalam satuan daya yang sama (misalnya sama-sama kW) sebelum dibagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem dengan $\dot{Q}_L = 10\ \text{kW}$ dan $\dot{W}_{\text{in}} = 2{,}5\ \text{kW}$, diperoleh $\text{COP}_R = 4{,}0$ dan bila difungsikan sebagai pompa kalor memberi $\text{COP}_{\text{HP}} = 5{,}0$. Latihan: hitung $\dot{Q}_H$ jika pompa kalor ber-COP $3{,}8$ menarik daya listrik $1{,}5\ \text{kW}$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Nilai COP katalog sering diukur pada suhu standar tertentu; perbandingan musiman dibahas di Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Dipakai terus-menerus sebagai metrik pembanding mulai Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyebut pompa kalor dengan $\text{COP}_{\text{HP}} = 4$ melanggar Hukum I karena menganggap COP sama dengan efisiensi termal $\eta \le 1$.</p>
  </details>
  <details>
  <summary><h3>C. Satuan kapasitas pendinginan: kW, Ton Refrigerasi (TR), dan BTU/jam</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan konversi satuan kapasitas yang kerap bercampur antara brosur industri dan analisis SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi kapasitas antara $\text{kW}$, $\text{TR}$, dan $\text{BTU/jam}$ tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Asal historis 1 Ton Refrigerasi (kalor lebur 1 *short ton* es dalam 24 jam), EER, dan SEER.</p>
  <h4>Definisi &amp; notasi</h4><p>$1\ \text{TR} = 12.000\ \text{BTU/jam} = 3{,}517\ \text{kW}$; $\text{EER} = 3{,}412 \times \text{COP}_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh data katalog AC/chiller ke kW terlebih dahulu sebelum menghitung laju aliran massa refrigeran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller industri berkapasitas $10\ \text{TR}$ memiliki kapasitas pendinginan $35{,}17\ \text{kW}$ ($120.000\ \text{BTU/jam}$). Bila $\text{COP}_R = 3{,}5$, daya kompresornya sekitar $10{,}0\ \text{kW}$. Latihan: ubah AC split $9.000\ \text{BTU/jam}$ ke satuan kW dan TR. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi bintang hemat energi (SKEM) label AC nasional.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bahasa katalog lapangan dengan perhitungan siklus Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $1\ \text{TR}$ dengan daya listrik kompresor $3{,}517\ \text{kW}$, padahal TR adalah laju serap kalor $\dot{Q}_L$.</p>
  </details>
  <details>
  <summary><h3>D. Peta teknologi pendinginan dan pemanasan dalam teknik mesin</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan gambaran besar perbandingan siklus kompresi uap, absorpsi, gas, dan termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencocokkan jenis siklus dengan sumber energi penggerak (listrik vs panas) dan rentang suhu target.</p>
  <h4>Poin bahasan</h4><p>Penggerak kerja poros (VCR, gas), penggerak kalor (absorpsi, *adsorption*), serta penggerak listrik langsung (Peltier).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan awal meliputi rentang $T_L/T_H$, sumber energi tersedia, keandalan, dan kekompakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dahulu apakah tersedia listrik murah atau panas buang industri ($\ge 80^\circ\text{C}$) sebelum memilih keluarga siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gudang pendingin komersial umum memakai VCR karena COP tinggi ($2\text{–}5$), sedangkan pabrik dengan panas buang uap jenuh dapat memanfaatkan absorpsi ($\text{COP}_{\text{abs}} \approx 0{,}7\text{–}1{,}2$) untuk memangkas beban listrik. Latihan: sebutkan dua alasan pesawat memilih siklus udara. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan rinci masing-masing teknologi diuraikan di Bab 10–15.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca melihat pohon keputusan sebelum menyelami tiap siklus satu per satu.</p>
  <h4>Kesalahan umum</h4><p>Memilih siklus kompresi uap standar $-40^\circ\text{C}$ satu tingkat tanpa mempertimbangkan kaskade atau beban panas buang.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 68 terhadap rumpun Termodinamika dan HVAC</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan fokus analitis termodinamika siklus agar tidak tumpang tindih dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan buku rujukan yang tepat untuk psikrometrik, beban gedung, dan eksergi lanjut.</p>
  <h4>Poin bahasan</h4><p>Hubungan ke Buku 61–67 (hukum dasar & siklus daya), Buku 69–72 (pembakaran, eksergi, studi kasus), serta Buku 49–60 (tata udara/HVAC).</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus Buku 68: sifat refrigeran, diagram $P\text{-}h$/$T\text{-}s$, neraca komponen, COP, dan modifikasi siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk langsung definisi sifat zat murni dari Buku 63 dan aliran tunak volume atur dari Buku 65 tanpa mengulangnya panjang lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ingin menghitung beban pendinginan gedung akibat radiasi kaca atau kelembapan udara ruang, rujuk rumpun Refrigerasi dan Tata Udara (Buku 49–60); Buku 68 fokus pada perhitungan $\dot{Q}_L$ hingga $\text{COP}$ di dalam siklus fluida kerja. Latihan: sebutkan buku rujukan untuk analisis entalpi pembentukan pembakaran. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ducting, pemipaan tembaga lapangan, atau instalasi listrik panel kompresor.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan `Batas Cakupan` tingkat buku pada halaman depan.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan perhitungan psikrometrik ruangan dengan perhitungan neraca entalpi evaporator dalam satu blok tanpa batas sistem yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Siklus Carnot Terbalik sebagai Batas Teoretis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan batas atas termodinamika maksimum COP yang mungkin dicapai oleh setiap mesin pendingin atau pompa kalor di antara dua reservoir suhu tetap.</p>
  <details>
  <summary><h3>A. Empat proses reversibel siklus Carnot terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri arah berlawanan jarum jam siklus Carnot pada diagram $T\text{-}s$ untuk memahami penyerapan dan pembuangan kalor isotermal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan nama dan sifat keempat proses siklus Carnot terbalik beserta lokasinya pada diagram $T\text{-}s$.</p>
  <h4>Poin bahasan</h4><p>1–2 kompresi isentropik, 2–3 pembuangan kalor isotermal di $T_H$, 3–4 ekspansi isentropik, 4–1 penyerapan kalor isotermal di $T_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas persegi panjang $1\text{-}2\text{-}3\text{-}4$ pada diagram $T\text{-}s$ menyatakan kerja bersih masuk: $w_{\text{in}} = (T_H - T_L)(s_1 - s_4)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan kubah jenuh pada diagram $T\text{-}s$ lalu tempatkan seluruh siklus Carnot terbalik tepat di dalam daerah campuran cair–uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $T_L = 0^\circ\text{C}$ ($273{,}15\ \text{K}$), $T_H = 40^\circ\text{C}$ ($313{,}15\ \text{K}$), dan $\Delta s = 0{,}50\ \text{kJ/kg}\cdot\text{K}$, maka $q_L = 136{,}6\ \text{kJ/kg}$ dan kerja bersih $w_{\text{in}} = 20{,}0\ \text{kJ/kg}$. Latihan: hitung $q_H$ untuk kondisi yang sama. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya bagi proses reversibel internal dan eksternal tanpa perbedaan suhu perpindahan kalor.</p>
  <h4>Keterkaitan</h4><p>Memperpanjang konsep siklus Carnot mesin kalor dari Buku 62 ke arah refrigerasi.</p>
  <h4>Kesalahan umum</h4><p>Menggambarkan arah panah siklus Carnot terbalik searah jarum jam pada diagram $T\text{-}s$ (itu menghasilkan kerja, bukan refrigerasi).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan COP Carnot untuk kulkas dan pompa kalor</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan batas kinerja maksimum hanya sebagai fungsi suhu absolut kedua reservoir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\text{COP}_{R,\text{Carnot}}$ dan $\text{COP}_{\text{HP,Carnot}}$ menggunakan satuan Kelvin.</p>
  <h4>Poin bahasan</h4><p>Skala suhu termodinamika Kelvin ($T\ [\text{K}] = t\ [^\circ\text{C}] + 273{,}15$), relasi $Q_H/Q_L = T_H/T_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP}_{R,\text{Carnot}} = \frac{T_L}{T_H - T_L}$ dan $\text{COP}_{\text{HP,Carnot}} = \frac{T_H}{T_H - T_L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh suhu dari Celsius ke Kelvin terlebih dahulu sebelum menyubstitusikan ke pembilang maupun penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $T_L = 0^\circ\text{C}$ ($273{,}15\ \text{K}$) dan $T_H = 40^\circ\text{C}$ ($313{,}15\ \text{K}$), diperoleh $\text{COP}_{R,\text{Carnot}} = 273{,}15 / 40 = 6{,}83$ dan $\text{COP}_{\text{HP,Carnot}} = 313{,}15 / 40 = 7{,}83$. Latihan: hitung keduanya saat $T_L = -20^\circ\text{C}$ dan $T_H = 40^\circ\text{C}$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan reservoir berkapasitas tak hingga sehingga suhunya tidak berubah saat kalor dipindahkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur efisiensi Hukum II bagi seluruh siklus VCR aktual di Bab 5 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam $^\circ\text{C}$ langsung ke pembilang sehingga mendapat $\text{COP}_R = 0$ saat $T_L = 0^\circ\text{C}$!</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas tajam COP Carnot terhadap rentang suhu (temperature lift)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa menurunkan suhu ruang beku atau menaikkan suhu kondensor sangat mahal secara energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan terbalik $\text{COP} \propto 1/(T_H - T_L)$ bagi sistem pendingin dan pompa kalor.</p>
  <h4>Poin bahasan</h4><p>*Temperature lift* ($\Delta T = T_H - T_L$), penalti kenaikan suhu ambien tropis, dan penalti *deep freezing*.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $T_L$ tetap, setiap kenaikan $T_H$ sebesar $1\ ^\circ\text{C}$ menambah beda suhu penyebut dan sekaligus memperbesar kerja kompresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan $\text{COP}_{R,\text{Carnot}}$ pada dua skenario suhu berbeda untuk memperkirakan penghematan energi maksimum teoretis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat suhu evaporasi turun dari $0^\circ\text{C}$ menjadi $-20^\circ\text{C}$ pada $T_H = 40^\circ\text{C}$, $\Delta T$ melonjak dari $40\ \text{K}$ ke $60\ \text{K}$ sehingga $\text{COP}_{R,\text{Carnot}}$ anjlok dari $6{,}83$ ke $4{,}22$ ($-38\%$). Latihan: hitung kenaikan $\text{COP}_{R,\text{Carnot}}$ bila $T_H$ turun dari $40^\circ\text{C}$ ke $30^\circ\text{C}$ ($T_L = 0^\circ\text{C}$). (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Analisis penurunan suhu riil juga memperhitungkan karakteristik kompresor dan penukar kalor (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi pemilihan *set-point* suhu operasi dan kebutuhan siklus bertingkat Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira penghematan 1 derajat di sisi dingin sama dampaknya dengan 1 derajat di sisi panas pada semua rezim suhu tanpa menghitung rasio $T_L/(T_H-T_L)$.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa siklus Carnot dua-fase tidak praktis dibangun</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hambatan mekanis nyata yang memaksa industri beralih dari siklus Carnot ideal ke siklus kompresi uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan minimal tiga kendala teknis kompresor dan turbin pada daerah campuran cair–uap.</p>
  <h4>Poin bahasan</h4><p>Kavitasi/erosi cairan di kompresor (*wet compression*), kerja turbin kecil yang tidak ekonomis, serta kesulitan mengatur kualitas uap tepat di titik 1 dan 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengganti kompresi basah menjadi kompresi kering (*dry compression*) dan mengganti turbin ekspansi dengan katup *throttling* murah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan diagram $T\text{-}s$ Carnot terbalik dan VCR ideal untuk menunjuk langsung dua perubahan besar pada proses 1–2 dan 3–4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fluida cair–uap yang dikompresi dapat merusak katup dan bantalan kompresor akibat *liquid slugging*, sementara kerja yang dapat dipulihkan dari turbin cairan jenuh sangat kecil dibanding biaya dan kerumitan perawatannya. Latihan: sebutkan dampak termodinamika penggantian turbin dengan katup ekspansi. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Peluang pemulihan kerja ekspansi memakai *ejector* atau ekspander modern tetap dibahas di Bab 11 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan logis langsung menuju siklus kompresi uap (VCR) ideal di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup ekspansi dipasang semata-mata untuk menghemat energi, padahal ia justru menurunkan COP demi kesederhanaan dan keandalan mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan suhu pendekatan (ΔT) antara reservoir dan fluida kerja</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa agar kalor mengalir di dunia nyata, suhu evaporasi harus lebih rendah dari ruang dingin dan suhu kondensasi harus lebih tinggi dari lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan COP Carnot berbasis suhu reservoir ($T_L, T_H$) dari COP Carnot berbasis suhu jenuh fluida ($T_e, T_c$).</p>
  <h4>Poin bahasan</h4><p>Irreversibilitas perpindahan kalor eksternal, $\Delta T_e = T_L - T_e$, $\Delta T_c = T_c - T_H$ (lazimnya $5\text{–}15\ ^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan suhu efektif: $T_e \lt T_L \lt T_H \lt T_c$ sehingga $\Delta T_{\text{siklus}} = T_c - T_e \gt T_H - T_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu apakah suatu soal menyebutkan suhu ruang/udara luar atau langsung suhu evaporasi/kondensasi refrigeran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ruang dingin $T_L = 0^\circ\text{C}$ dan udara luar $T_H = 30^\circ\text{C}$, bila $\Delta T_e = 5\ ^\circ\text{C}$ dan $\Delta T_c = 10\ ^\circ\text{C}$, refrigeran bekerja di $T_e = -5^\circ\text{C}$ dan $T_c = 40^\circ\text{C}$, sehingga batas Carnot internal turun dari $9{,}10$ menjadi $5{,}96$. Latihan: hitung rasio keduanya. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien perpindahan kalor konveksi dan luas permukaan penukar kalor dibahas di rumpun Perpindahan Kalor (Buku 37–48).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber rugi eksergi besar di kondensor dan evaporator pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan COP mesin nyata di ruang $0^\circ\text{C}$ / luar $30^\circ\text{C}$ langsung terhadap suhu fluida $-5^\circ\text{C}$ / $40^\circ\text{C}$ tanpa menyebut selisihnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Siklus Kompresi Uap (VCR) Ideal: Struktur dan Neraca Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model standar siklus kompresi uap ideal beserta neraca massa dan energi volume atur pada keempat komponen utamanya.</p>
  <details>
  <summary><h3>A. Empat komponen utama dan asumsi siklus VCR ideal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perjalanan fluida kerja tertutup melewati empat keadaan stasioner utama siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan kondisi termodinamika titik 1, 2, 3, dan 4 beserta asumsi ideal pada tiap alat.</p>
  <h4>Poin bahasan</h4><p>Kompresor (1→2 isentropik), kondensor (2→3 isobarik), katup ekspansi (3→4 isentalpik), dan evaporator (4→1 isobarik).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi ideal: aliran tunak, abaikan $\Delta ke$ dan $\Delta pe$, tanpa rugi tekanan di pipa/penukar kalor, dan tanpa rugi kalor di kompresor/katup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat sketsa blok 4 komponen berarah panah, beri nomor 1 di masuk kompresor, lalu tandai fase fluida di tiap titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada VCR ideal, titik 1 selalu berupa uap jenuh ($x_1 = 1$) di tekanan rendah $P_e$, titik 2 uap panas lanjut di $P_c$, titik 3 cairan jenuh ($x_3 = 0$) di $P_c$, dan titik 4 campuran cair–uap di $P_e$. Latihan: sebutkan perbedaan kondisi titik 4 jika dibandingkan siklus Carnot terbalik. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Penyimpangan akibat superheat, subcooling, dan efisiensi kompresor dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi konvensi penomoran baku yang dipakai di seluruh sisa Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Menulis kondisi titik 3 sebagai uap jenuh atau titik 1 sebagai cairan jenuh.</p>
  </details>
  <details>
  <summary><h3>B. Neraca massa dan energi per komponen (volume atur)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Hukum I aliran tunak pada masing-masing alat untuk memperoleh persamaan kerja dan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan $q_L$, $w_{\text{in}}$, $q_H$, dan $h_4 = h_3$ dari persamaan energi volume atur.</p>
  <h4>Poin bahasan</h4><p>Aliran tunak satu-masuk satu-keluar: $\dot{Q} - \dot{W} = \dot{m}(h_{\text{out}} - h_{\text{in}})$, proses *throttling* adiabatik tanpa kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>$w_{\text{in}} = h_2 - h_1$, $q_H = h_2 - h_3$, $h_4 = h_3$, dan $q_L = h_1 - h_4$ (seluruhnya dalam kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda konvensi kerja dan kalor secara konsisten agar $q_L + w_{\text{in}} = q_H$ selalu terpenuhi tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari persamaan neraca, $q_L + w_{\text{in}} = (h_1 - h_3) + (h_2 - h_1) = h_2 - h_3 = q_H$ — bukti otomatis kekekalan energi siklus! Latihan: tuliskan bentuk persamaan energi jika katup ekspansi mengalami kebocoran kalor masuk kecil $\dot{Q}_{34} \gt 0$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan suku kecepatan/ketinggian karena kecil dibanding perubahan entalpi ratusan kJ/kg.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung materi volume atur Buku 65 pada mesin pendingin nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perubahan energi dalam ($u_2 - u_1$) untuk menghitung kerja kompresor aliran tunak alih-alih entalpi ($h_2 - h_1$).</p>
  </details>
  <details>
  <summary><h3>C. Efek refrigerasi, rasio tekanan, dan kerja kompresi spesifik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan besaran selisih entalpi dengan beban kerja dan kapasitas fisik kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efek refrigerasi $q_L$ dan memaknai fraksi uap kilat (*flash gas*) $x_4$.</p>
  <h4>Poin bahasan</h4><p>Efek refrigerasi ($q_L$), rasio tekanan ($r_p = P_c / P_e$), dan kualitas uap keluar katup ekspansi $x_4 = (h_4 - h_{f,e})/h_{fg,e}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitas uap kilat setelah ekspansi isentalpik: $x_4 = \frac{h_3 - h_{f@T_e}}{h_{g@T_e} - h_{f@T_e}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $x_4$ setiap kali membandingkan dua refrigeran karena bagian yang sudah menguap di katup tidak lagi menyumbang pendinginan laten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat R-134a berekspansi isentalpik dari cairan jenuh $40^\circ\text{C}$ ($h_3 = 256{,}41\ \text{kJ/kg}$) ke $0^\circ\text{C}$ ($h_f = 200{,}00$, $h_g = 398{,}60\ \text{kJ/kg}$), terbentuk uap kilat $x_4 = (256{,}41 - 200{,}00)/198{,}60 = 0{,}284$ ($28{,}4\%$). Latihan: hitung $x_4$ untuk R-1234yf pada suhu yang sama. (Sumber: [S-7] Tabel Jenuh IIR (DryerTech)).</p>
  <h4>Batas Cakupan</h4><p>Perbedaan basis entalpi nol (IIR vs ASHRAE) tidak mengubah $q_L$ maupun $x_4$ selama seluruh entalpi memakai satu basis.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada analisis *flash chamber* Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh refrigeran cair yang keluar katup ekspansi masih berwujud cair 100% saat masuk ke evaporator.</p>
  </details>
  <details>
  <summary><h3>D. Laju aliran massa refrigeran dan kapasitas volumetrik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah target beban pendinginan $\dot{Q}_L$ (kW) menjadi kebutuhan aliran massa $\dot{m}$ (kg/s) dan volume isap kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\dot{m}$, laju aliran volumetrik isap $\dot{V}_1$, dan kapasitas volumetrik $q_v$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\dot{m} = \dot{Q}_L / q_L$, volume jenis uap isap $v_1$, dan kapasitas refrigerasi volumetrik $q_v = q_L / v_1$ ($\text{kJ/m}^3$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{V}_1 = \dot{m} v_1 = \frac{\dot{Q}_L}{q_v}$ ($\text{m}^3/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $q_v$ untuk memperkirakan ukuran fisik kompresor yang dibutuhkan: semakin tinggi $q_v$, semakin ringkas silinder kompresornya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R-134a pada $0^\circ\text{C}/40^\circ\text{C}$ ($q_L = 142{,}19\ \text{kJ/kg}$, $v_1 = 0{,}06931\ \text{m}^3/\text{kg}$), didapat $q_v = 2.052\ \text{kJ/m}^3$. Beban $10\ \text{kW}$ membutuhkan $\dot{m} = 0{,}0703\ \text{kg/s}$ dan aliran isap $\dot{V}_1 = 0{,}00487\ \text{m}^3/\text{s}$ ($17{,}5\ \text{m}^3/\text{jam}$). Latihan: hitung $\dot{V}_1$ untuk R-290 ($q_v = 2.771\ \text{kJ/m}^3$). (Sumber: [S-7] Tabel Jenuh IIR (DryerTech)).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan efisiensi volumetrik kompresor (dibahas di Bab 6A).</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk membandingkan ukuran fisik kompresor antar-refrigeran di Bab 7 dan Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan volume jenis cairan $v_3$ alih-alih uap isap $v_1$ ketika menghitung laju volume masuk kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Contoh terhitung lengkap VCR ideal R-134a (0 °C / 40 °C)</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan langkah demi langkah perhitungan satu siklus utuh menggunakan data tabel jenuh basis IIR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mereproduksi seluruh nilai $h_1$–$h_4$, $q_L$, $w_{\text{in}}$, $q_H$, $\text{COP}_R$, dan $\text{COP}_{\text{HP}}$ secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Data R-134a (IIR): $T_e = 0^\circ\text{C}$ ($P_e = 2{,}93\ \text{bar}$), $T_c = 40^\circ\text{C}$ ($P_c = 10{,}17\ \text{bar}$), kapasitas $10\ \text{kW}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik 1: $h_1 = 398{,}60\ \text{kJ/kg}$; titik 2s: $h_{2s} = 424{,}00\ \text{kJ/kg}$; titik 3–4: $h_3 = h_4 = 256{,}41\ \text{kJ/kg}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $q_L = h_1 - h_4$, $w_{\text{in}} = h_{2s} - h_1$, $q_H = h_{2s} - h_3$, rasio tekanan, daya kompresor $\dot{W}_{\text{in}}$, serta kedua nilai COP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: didapat $q_L = 142{,}19\ \text{kJ/kg}$, $w_{\text{in}} = 25{,}40\ \text{kJ/kg}$, $q_H = 167{,}59\ \text{kJ/kg}$, $r_p = 3{,}47$, $\dot{W}_{\text{in}} = 1{,}79\ \text{kW}$, $\dot{Q}_H = 11{,}79\ \text{kW}$, $\text{COP}_R = 5{,}60$, dan $\text{COP}_{\text{HP}} = 6{,}60$ (vs Carnot $6{,}83$ / $7{,}83$). Latihan: periksa kembali selisih energi $\dot{Q}_H - (\dot{Q}_L + \dot{W}_{\text{in}})$. (Sumber: [S-4] NIST REFPROP 10.0, 2018).</p>
  <h4>Batas Cakupan</h4><p>Nilai $h_{2s}$ bergantung pada tabel panas lanjut NIST/ASHRAE; selalu verifikasi entropi $s_2 = s_1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus acuan (*baseline*) untuk analisis kompresor aktual Bab 5 dan eksergi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai entalpi tabel ASHRAE ($h_f = 0$ pada $-40^\circ\text{C}$) dengan tabel IIR ($h_f = 200$ pada $0^\circ\text{C}$) dalam satu hitungan.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan kewajaran hasil (sanity check) siklus VCR</h3></summary>
  <p><strong>Catatan:</strong> Membangun kebiasaan audit cepat untuk menangkap salah baca tabel atau salah satuan sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi empat pertidaksamaan wajib pada setiap penyelesaian soal siklus VCR.</p>
  <h4>Poin bahasan</h4><p>Syarat fisika: $\text{COP}_R \lt \text{COP}_{R,\text{Carnot}}$, $q_H = q_L + w_{\text{in}}$, $T_2 \gt T_c$, dan $0 \lt x_4 \lt 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi Hukum II tipikal siklus VCR ideal berkisar $75\text{–}85\%$ dari $\text{COP}_{\text{Carnot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah mendapat hasil akhir, jalankan empat cek cepat di atas sebelum melaporkan angka daya maupun COP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kasus acuan Bab 3E, $\eta_{\text{II}} = 5{,}60 / 6{,}83 = 82{,}0\%$ — sangat wajar! Bila Anda memperoleh $\text{COP}_R = 7{,}5$ pada $0/40^\circ\text{C}$, dipastikan terjadi kesalahan tabel atau satuan. Latihan: audit hasil hitungan fiktif $q_L = 140$, $w_{\text{in}} = 30$, $q_H = 160\ \text{kJ/kg}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan detail entropi $s_2 = s_1$ pada interpolasi panas lanjut.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan daftar periksa audit akhir di Bab 19A.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai angka kalkulator atau perangkat lunak tanpa membandingkannya terhadap batas Carnot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Diagram P-h (Mollier) dan T-s untuk Analisis Siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan grafis diagram tekanan–entalpi yang menjadi bahasa kerja utama insinyur refrigerasi serta korelasinya dengan diagram T-s.</p>
  <details>
  <summary><h3>A. Anatomi diagram log P–h (kubah jenuh dan daerah fase)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal pembagian tiga wilayah utama pada diagram *pressure-enthalpy* refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi daerah cair subdingin, campuran dua-fase, uap panas lanjut, dan titik kritis.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal logaritmik $\log_{10} P$, sumbu horizontal linear $h$, garis cair jenuh ($x=0$), uap jenuh ($x=1$), dan titik kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala vertikal logaritmik memudahkan pembacaan rasio tekanan rendah dan tinggi dalam satu lembar grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri garis isoterm dari kiri ke kanan: turun hampir vertikal di cairan, mendatar penuh di dalam kubah, lalu melengkung turun di uap panas lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R-134a, titik kritis berada di sekitar $101{,}06^\circ\text{C}$ dan $40{,}59\ \text{bar}$; di atas tekanan tersebut garis isoterm tidak lagi mendatar karena tidak ada batas cair–uap yang tegas. Latihan: tunjukkan posisi cairan subdingin $35^\circ\text{C}$ pada tekanan $10{,}17\ \text{bar}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Untuk refrigeran zeotropik (R-4xx), garis isoterm di dalam kubah sedikit miring akibat *temperature glide*.</p>
  <h4>Keterkaitan</h4><p>Memvisualisasikan langsung konsep zat murni Buku 63 ke format standar industri refrigerasi.</p>
  <h4>Kesalahan umum</h4><p>Membaca sumbu tekanan logaritmik secara linear ketika melakukan interpolasi visual di antara dua garis tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Membaca garis isoterm, isentrop, isokorik, dan kualitas uap</h3></summary>
  <p><strong>Catatan:</strong> Memahami kemiringan dan arah lima keluarga garis properti di atas diagram $P\text{-}h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menaksir suhu buang kompresor $T_2$ dan kualitas $x_4$ dengan menelusuri garis isentrop dan kualitas.</p>
  <h4>Poin bahasan</h4><p>Garis entropi konstan ($s$), volume jenis konstan ($v$), kualitas ($x = 0{,}1\text{–}0{,}9$), serta bentuk kurva tiap daerah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompresi isentropik ideal, titik 2 ditemukan dengan menelusuri garis $s = \text{konstan}$ ke atas sampai memotong tekanan $P_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan terlebih dahulu sepasang properti independen di satu titik, lalu baca semua properti sisanya dari persimpangan garis tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengikuti garis $s_1 = s_g(0^\circ\text{C})$ pada diagram $P\text{-}h$ R-134a ke atas menuju $P_c = 10{,}17\ \text{bar}$ menunjukkan titik 2s berada di sebelah kanan garis uap jenuh (suhu buang sekitar $44^\circ\text{C}$). Latihan: jelaskan mengapa kemiringan garis $s$ di uap panas lanjut menunjukkan kerja kompresi. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Ketelitian pembacaan grafis umumnya $\pm 2\text{–}5\ \text{kJ/kg}$; perhitungan akhir wajib diverifikasi memakai NIST REFPROP atau tabel.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bantu cepat sebelum simulasi komputer pada Bab 9–12.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara garis isoterm yang melengkung tajam ke bawah dan garis isokorik yang lebih landai di daerah uap panas lanjut.</p>
  </details>
  <details>
  <summary><h3>C. Memplot siklus VCR ideal pada diagram P–h dan makna panjang segmen</h3></summary>
  <p><strong>Catatan:</strong> Mengubah empat proses komponen menjadi segiempat tertutup yang panjang sisinya langsung terbaca sebagai energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung secara visual $\text{COP}_R$ sebagai rasio panjang horizontal segmen evaporator terhadap segmen kompresor.</p>
  <h4>Poin bahasan</h4><p>Evaporator (horizontal bawah $4 \to 1$), kondensor (horizontal atas $2 \to 3$), ekspansi (vertikal turun $3 \to 4$), kompresor (miring naik $1 \to 2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP}_R = \frac{\text{panjang } (4 \to 1)}{\text{panjang } (1 \to 2)} = \frac{h_1 - h_4}{h_2 - h_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar siklus di kertas milimeter atau grafik perangkat lunak; perhatikan segera bagaimana pergeseran titik 3 ke kiri memperpanjang segmen $q_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada diagram $P\text{-}h$ R-134a ($0/40^\circ\text{C}$), segmen $q_L$ sepanjang $142\ \text{kJ/kg}$ dan proyeksi horizontal $w_{\text{in}}$ sepanjang $25{,}4\ \text{kJ/kg}$ langsung memberi perbandingan panjang $5{,}6 : 1$. Latihan: tunjukkan arah pergeseran titik 1 jika terjadi *superheating*. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Pada siklus dengan *subcooling* maupun rugi tekanan, bentuk siklus menjadi tidak lagi persegi lurus sempurna.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pemahaman visual *subcooling*, *superheating*, dan *multi-stage* di Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Menggambar proses ekspansi isentalpik sebagai garis miring ke kanan alih-alih garis vertikal lurus ($h_3 = h_4$).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan representasi diagram T–s terhadap P–h</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kelebihan masing-masing diagram: $P\text{-}h$ untuk hitungan cepat komponen, $T\text{-}s$ untuk memahami rugi Hukum II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memindahkan keempat titik siklus VCR bolak-balik antara diagram $P\text{-}h$ dan $T\text{-}s$.</p>
  <h4>Poin bahasan</h4><p>Area di bawah kurva $T\text{-}s$ sebagai kalor/ireversibilitas, posisi garis isobarik $P_e$ dan $P_c$, serta garis miring *throttling* $3\to 4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada diagram $T\text{-}s$, proses ekspansi isentalpik $3 \to 4$ selalu bergerak ke kanan (kenaikan entropi $s_4 \gt s_3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram $P\text{-}h$ saat menghitung aliran massa dan kerja kompresor, serta diagram $T\text{-}s$ saat mengaudit rugi eksergi dan membandingkan terhadap Carnot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan suhu buang kompresor panas lanjut ($T_2 \gt T_c$) terlihat sebagai 'tanduk' segitiga kecil di kanan atas persegi panjang Carnot pada diagram $T\text{-}s$, yang menandai rugi *desuperheating*. Latihan: tunjukkan area rugi *throttling* pada diagram $T\text{-}s$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram eksotik seperti $h\text{-}s$ (Mollier uap air) yang lebih umum pada turbin uap Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara visual Bab 2 (Carnot $T\text{-}s$) dengan Bab 18 (Eksergi).</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis ekspansi isentalpik $3 \to 4$ secara vertikal ke bawah pada diagram $T\text{-}s$ (itu ekspansi isentropik turbin, bukan katup!).</p>
  </details>
  <details>
  <summary><h3>E. Hubungan tekanan–suhu jenuh (kurva PT) untuk diagnosis siklus</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pembacaan manometer tekanan tinggi/rendah menjadi suhu evaporasi dan kondensasi fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan efek perubahan suhu ambien terhadap tekanan kerja dan rasio tekanan kompresor.</p>
  <h4>Poin bahasan</h4><p>Kurva saturasi Clausius–Clapeyron, hubungan tekanan absolut vs *gauge* ($P_{\text{abs}} = P_{\text{gauge}} + P_{\text{atm}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan $T_c$ dari $40^\circ\text{C}$ ke $60^\circ\text{C}$ menaikkan tekanan R-134a dari $10{,}17\ \text{bar}$ menjadi $16{,}82\ \text{bar}$ ($+65\%$!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh pembacaan *manifold gauge* ke tekanan absolut terlebih dahulu sebelum menghitung rasio tekanan $r_p = P_c/P_e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $T_e = 0^\circ\text{C}$, tekanan R-134a adalah $2{,}93\ \text{bar}$ absolut ($\approx 1{,}92\ \text{bar}_g$). Bila rasio tekanan dihitung salah memakai *gauge* ($9{,}16/1{,}92 = 4{,}77$), nilainya jauh meleset dari rasio sejati ($10{,}17/2{,}93 = 3{,}47$). Latihan: hitung rasio tekanan R-290 pada $0/40^\circ\text{C}$. (Sumber: [S-7] Tabel Jenuh IIR (DryerTech)).</p>
  <h4>Batas Cakupan</h4><p>Untuk refrigeran zeotropik, dibedakan antara *bubble point* (cair) dan *dew point* (uap).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan refrigeran di Bab 7 dan analisis iklim tropis di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi tekanan *gauge* kondensor dengan tekanan *gauge* evaporator untuk menghitung rasio kompresi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Siklus Kompresi Uap Aktual dan Sumber Ireversibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menambahkan penyimpangan dunia nyata ke dalam model ideal untuk menaksir penurunan COP aktual serta suhu buang kompresor.</p>
  <details>
  <summary><h3>A. Efisiensi isentropik kompresor (η_C) dan entalpi buang aktual</h3></summary>
  <p><strong>Catatan:</strong> Mengganti proses ideal $s_2 = s_1$ menjadi kompresi adiabatik aktual yang membangkitkan entropi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung entalpi keluar aktual $h_{2a}$, kerja aktual $w_a$, dan kenaikan suhu buang kompresor.</p>
  <h4>Poin bahasan</h4><p>Definisi efisiensi isentropik kompresor $\eta_C$, pergeseran titik $2s \to 2a$ ke kanan pada diagram $P\text{-}h$, serta rentang tipikal $\eta_C = 0{,}65\text{–}0{,}85$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_C = \frac{h_{2s} - h_1}{h_{2a} - h_1} \implies h_{2a} = h_1 + \frac{h_{2s} - h_1}{\eta_C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $h_{2s}$ terlebih dahulu pada tekanan keluar $P_c$, lalu bagi selisih isentropik dengan $\eta_C$ untuk mendapatkan $h_{2a}$ dan baca $T_{2a}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R-134a acuan Bab 3E ($h_1 = 398{,}60$, $h_{2s} = 424{,}00\ \text{kJ/kg}$) dengan $\eta_C = 0{,}80$, diperoleh $w_a = 25{,}40 / 0{,}80 = 31{,}75\ \text{kJ/kg}$ dan $h_{2a} = 430{,}35\ \text{kJ/kg}$. $\text{COP}_R$ turun dari $5{,}60$ ke $4{,}48$ ($-20\%$!). Latihan: hitung $\text{COP}_R$ bila $\eta_C = 0{,}70$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi mekanis motor listrik dan rugi transmisi sabuk dihitung terpisah sebagai efisiensi keseluruhan sistem.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan bangkitan entropi kompresor di Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan selisih isentropik dengan $\eta_C$ alih-alih membaginya, sehingga kerja aktual terlihat lebih kecil dari ideal!</p>
  </details>
  <details>
  <summary><h3>B. Panas lanjut (superheating) di saluran isap dan cairan subdingin (subcooling)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan keadaan titik 1 yang lebih panas dari uap jenuh dan titik 3 yang lebih dingin dari cairan jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan $q_L$ akibat *subcooling* dan memeriksa bahaya lonjakan $T_{2a}$ akibat *superheating* berlebih.</p>
  <h4>Poin bahasan</h4><p>*Suction superheat* ($\Delta T_{\text{sh}} = T_1 - T_e$, tipikal $5\text{–}10\ ^\circ\text{C}$) dan *liquid subcooling* ($\Delta T_{\text{sc}} = T_c - T_3$, tipikal $3\text{–}8\ ^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi kenaikan efek refrigerasi: $\Delta q_L \approx c_{p,\text{cair}} \Delta T_{\text{sc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sedikit *superheat* sebelum kompresor guna melindungi dari cairan, namun jaga jangan terlalu tinggi di ruang mesin panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $c_{p,\text{cair}} \approx 1{,}45\ \text{kJ/kg}\cdot\text{K}$ untuk R-134a cair di sekitar $35^\circ\text{C}$, *subcooling* $5\ ^\circ\text{C}$ menambah efek refrigerasi sekitar $7{,}3\ \text{kJ/kg}$ ($+5\%$) tanpa menambah kerja kompresi! Latihan: sebutkan dampak buruk jika *superheat* mencapai $25\ ^\circ\text{C}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Membedakan *useful superheat* di evaporator dari *useless superheat* di pipa isap dibahas lebih lanjut di Bab 9D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemodelan titik 1 dan 3 dari siklus ideal Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira *superheat* sebesar mungkin selalu menaikkan COP semua refrigeran tanpa mengecek kenaikan volume jenis $v_1$ dan suhu buang.</p>
  </details>
  <details>
  <summary><h3>C. Rugi tekanan (pressure drop) di evaporator, kondensor, dan perpipaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gesekan aliran memaksa kompresor bekerja melampaui rasio tekanan teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan pergeseran garis $P_e$ turun dan $P_c$ naik akibat rugi tekanan pada diagram $P\text{-}h$.</p>
  <h4>Poin bahasan</h4><p>Rugi gesekan pipa isap ($\Delta P_{\text{suction}}$), pipa buang ($\Delta P_{\text{discharge}}$), serta penurunan tekanan di dalam koil.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tekanan efektif kompresor meningkat menjadi $r_{p,\text{act}} = \frac{P_c + \Delta P_{\text{d}}}{P_e - \Delta P_{\text{s}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan penalti tekanan $\Delta P$ kecil yang proporsional (lazimnya setara $1\text{–}2\ ^\circ\text{C}$ suhu jenuh) pada simulasi siklus realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R-134a $0^\circ\text{C}$, penurunan tekanan hanya $0{,}20\ \text{bar}$ di saluran isap menurunkan tekanan masuk kompresor ke $2{,}73\ \text{bar}$ (setara suhu jenuh $-2^\circ\text{C}$) dan menaikkan volume jenis uap isap sehingga daya kompresor naik beberapa persen. Latihan: sebutkan komponen pipa yang paling peka terhadap $\Delta P$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien gesekan Darcy–Weisbach dua-fase berada di luar cakupan Buku 68.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis Mekanika Fluida dengan penurunan COP sistem aktual.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi tekanan pipa isap yang panjang sehingga ukuran kompresor yang dipilih menjadi kekecilan (*undersized*).</p>
  </details>
  <details>
  <summary><h3>D. Perpindahan kalor tak diinginkan dan efisiensi motor kompresor</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kehilangan kalor dari dinding kompresor (*heat loss*) dan panas motor listrik pada kompresor hermetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan neraca energi kompresor non-adiabatik $\dot{W}_{\text{in}} = \dot{m}(h_{2a} - h_1) + \dot{Q}_{\text{loss}}$.</p>
  <h4>Poin bahasan</h4><p>Kompresor *open-type*, *semi-hermetic*, dan *hermetic* (gas isap mendinginkan kumparan motor).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompresor hermetik, rugi listrik motor memanaskan uap isap sehingga meningkatkan entalpi masuk kompresi dan konsumsi daya listrik total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan dengan jelas apakah $\dot{W}_{\text{in}}$ yang dihitung adalah daya poros (*shaft power*) atau daya listrik terminal (*input power*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah kompresor hermetik menarik daya listrik $2{,}8\ \text{kW}$; jika efisiensi motor listrik $88\%$, maka daya poros efektif $2{,}46\ \text{kW}$ dan sisa $0{,}34\ \text{kW}$ ikut diserap sebagai kalor oleh gas pendingin motor. Latihan: hitung ulang $\text{COP}_R$ sistem jika $\dot{Q}_L = 10\ \text{kW}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Detail konstruksi gulungan motor dan inverter VSD masuk wilayah Teknik Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan termodinamika poros ke angka kWh listrik nyata.</p>
  <h4>Kesalahan umum</h4><p>Membagi $\dot{Q}_L$ hanya dengan daya kompresi isentropik gas lalu menganggapnya sama dengan daya listrik di meteran PLN.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kinerja bertingkat: Carnot vs VCR ideal vs VCR aktual</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel dekomposisi kerugian agar pembaca melihat porsi terbesar penurunan COP dari batas teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi Hukum II ($\eta_{\text{II}} = \text{COP}_{\text{act}} / \text{COP}_{\text{Carnot}}$) dan mengurutkan penyebab rugi.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi rugi: *throttling* & *desuperheating* (ideal vs Carnot), efisiensi kompresor ($\eta_C$), $\Delta P$, dan rugi motor.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{II,act}} = \frac{\text{COP}_{R,\text{act}}}{\text{COP}_{R,\text{Carnot}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan ketiga angka COP berdampingan pada satu rentang suhu agar dampak setiap ketidakidealan terlihat jernih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus R-134a $0/40^\circ\text{C}$, batas Carnot memberi $6{,}83$, VCR ideal turun ke $5{,}60$ ($\eta_{\text{II}} = 82{,}0\%$), dan VCR aktual ($\eta_C = 0{,}80$) turun lagi ke $4{,}48$ ($\eta_{\text{II}} = 65{,}6\%$). Latihan: hitung persentase penurunan COP dari Carnot ke VCR aktual. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran eksperimental destruksi eksergi per alat dihitung rinci pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis penyimpangan dasar sebelum mengulas perangkat keras tiap komponen di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan sistem refrigerasi komersial mampu mencapai $90\%$ COP Carnot hanya dengan memperbesar kondensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Komponen Utama VCR: Analisis Termodinamika Praktis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perilaku termodinamika kompresor, kondensor, evaporator, katup ekspansi, dan penukar kalor internal.</p>
  <details>
  <summary><h3>A. Kompresor perpindahan positif vs sentrifugal dan efisiensi volumetrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara kompresor torak, *scroll*, sekrup (*screw*), dan sentrifugal memengaruhi kapasitas aliran massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi volumetrik teoretis $\eta_v$ dari rasio ruang sisa (*clearance*) $c$ dan rasio tekanan $r_p$.</p>
  <h4>Poin bahasan</h4><p>Ruang sisa (*clearance volume* $c$), ekspansi ulang gas sisa, efisiensi volumetrik $\eta_v$, dan kapasitas aktual $\dot{m} = \eta_v \dot{V}_d / v_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_v = 1 + c - c\left(\frac{P_c}{P_e}\right)^{1/n}$, dengan $n$ eksponen politropik ekspansi ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penurunan $\eta_v$ saat rasio tekanan $r_p$ membengkak untuk menentukan kapan wajib beralih ke kompresi dua tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor torak dengan *clearance* $c = 0{,}04$ dan $n = 1{,}15$ pada $r_p = 3{,}47$ memiliki $\eta_v = 0{,}922$ ($92{,}2\%$), tetapi saat $r_p$ melonjak ke $10$, $\eta_v$ turun menjadi $0{,}744$ ($74{,}4\%$). Latihan: hitung $\eta_v$ bila $c = 0{,}05$ dan $r_p = 7{,}66$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Dinamika katup *reed* dan pelumasan oli dibahas dalam rumpun Mesin Fluida / Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas fisik operasi satu tingkat yang memicu kebutuhan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyangka laju aliran massa kompresor tetap konstan meski tekanan kondensor naik tajam pada siang hari yang terik.</p>
  </details>
  <details>
  <summary><h3>B. Kondensor berpendingin udara vs air dan suhu pendekatan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil pelepasan kalor *desuperheating*, kondensasi isotermal, dan *subcooling* di dalam kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan kondensor berpendingin air menghasilkan suhu $T_c$ lebih rendah dan COP lebih tinggi dibanding udara.</p>
  <h4>Poin bahasan</h4><p>Tiga zona kondensor, suhu *bulb basah* menara pendingin ($T_{\text{wb}}$) vs suhu *bulb kering* udara ($T_{\text{db}}$), dan *approach temperature*.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju perpindahan kalor: $\dot{Q}_H = \dot{m}_r (h_2 - h_3) = \dot{m}_w c_{p,w}(T_{w,\text{out}} - T_{w,\text{in}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan perbandingan $\text{COP}$ antara *air-cooled* dan *water-cooled* juga menghitung daya kipas dan pompa menara pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada iklim tropis lembap dengan udara luar $34^\circ\text{C}$ ($T_{\text{wb}} \approx 27^\circ\text{C}$), kondensor udara bekerja di $T_c \approx 45\text{–}50^\circ\text{C}$, sedangkan kondensor air dengan *cooling tower* dapat bekerja di $T_c \approx 35\text{–}38^\circ\text{C}$ sehingga menekan kerja kompresor secara signifikan. Latihan: sebutkan kerugian pemeliharaan *water-cooled*. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien perpindahan kalor tabung bersirip dirujuk ke rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas $\Delta T$ kondensor Bab 2E dengan efisiensi iklim tropis Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan *water-cooled chiller* terhadap *air-cooled* tanpa menyertakan biaya air *make-up* dan daya pompa menara.</p>
  </details>
  <details>
  <summary><h3>C. Evaporator ekspansi langsung (DX) vs banjir (flooded)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme pendidihan fluida kerja di dalam pipa terhadap di luar pipa pada *chiller* besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan profil suhu, kebutuhan pengisian refrigeran (*charge*), dan perlindungan kompresor kedua jenis evaporator.</p>
  <h4>Poin bahasan</h4><p>Evaporator DX (uap panas lanjut keluar di akhir koil), evaporator *flooded* (cairan membasahi seluruh tabung, *high HTC*), dan *liquid return*.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban pendinginan: $\dot{Q}_L = \dot{m}_r (h_1 - h_4) = \dot{m}_f c_{p,f}(T_{f,\text{in}} - T_{f,\text{out}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tipe DX untuk kapasitas kecil–menengah yang menuntut pengisian refrigeran sedikit, dan tipe *flooded* untuk *chiller* sentrifugal besar ber-COP tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaporator *flooded* memungkinkan $\Delta T$ pendekatan sekecil $1\text{–}2\ ^\circ\text{C}$ antara suhu air dingin dan suhu evaporasi refrigeran, yang secara langsung mengangkat COP chiller besar. Latihan: sebutkan satu risiko utama evaporator *flooded* jika memakai refrigeran mudah terbakar. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan faktor pengotoran (*fouling factor*) dan pemilihan material tahan korosi air laut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kondisi titik 1 Bab 3 dengan batas *charge* refrigeran A2L/A3 di Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Memakai evaporator *flooded* berukuran besar untuk aplikasi yang wajib mematuhi batas *charge* refrigeran sangat kecil.</p>
  </details>
  <details>
  <summary><h3>D. Perangkat ekspansi isentalpik: TXV, EEV, dan pipa kapiler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menurunkan tekanan secara terkendali sambil mengatur laju aliran refrigeran sesuai beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan karakteristik regulasi *superheat* pada pipa kapiler tetap, katup termostatik (TXV), dan katup elektronik (EEV).</p>
  <h4>Poin bahasan</h4><p>Pipa kapiler (beban tetap/kulkas kecil), TXV (sensor bohlam menjaga *superheat* konstan), dan EEV (motor *stepper* responsif inverter).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ketiga alat tersebut, persamaan energi tetap mendekati isentalpik: $h_4 = h_3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan EEV saat berpasangan dengan kompresor kecepatan variabel (inverter) agar *superheat* dapat ditekan rendah secara aman di beban parsial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika beban pendingin ruangan turun $50\%$, pipa kapiler kaku cenderung kehilangan kendali *superheat* dan COP jatuh, sedangkan EEV otomatis menutup sebagian bukaan agar suhu evaporasi tetap optimal. Latihan: sebutkan penyebab tersumbatnya katup ekspansi pada sistem dengan kelembapan. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan diameter/panjang pipa kapiler menggunakan metode grafis ASHRAE.</p>
  <h4>Keterkaitan</h4><p>Menutup peran komponen 3→4 yang menjadi sumber destruksi eksergi signifikan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup ekspansi adalah pengontrol suhu ruangan langsung, padahal fungsi utamanya adalah mengatur perbedaan tekanan dan *superheat*.</p>
  </details>
  <details>
  <summary><h3>E. Penukar kalor internal (IHX / SLHX) dan pengaruhnya pada COP</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemanfaatan uap dingin keluar evaporator untuk men-subdinginkan cairan hangat keluar kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis neraca energi IHX dan mengetahui refrigeran mana yang justru diuntungkan atau dirugikan.</p>
  <h4>Poin bahasan</h4><p>*Internal Heat Exchanger* (IHX / *suction-line liquid-line heat exchanger*), kenaikan *subcooling*, dan kenaikan suhu isap kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi IHX ideal: $h_3 - h_{3'} = h_{1'} - h_1$ (dengan $\dot{m}$ sama pada kedua sisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah tambahan *subcooling* lebih menguntungkan daripada penalti kenaikan volume jenis isap $v_{1'}$ dan suhu buang $T_{2'}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: refrigeran seperti R-134a dan R-1234yf (rasio $c_p$ uap tinggi) umumnya mengalami kenaikan COP beberapa persen dengan IHX, sedangkan amonia (R-717) justru sering mengalami lonjakan suhu buang kompresor yang terlalu tinggi. Latihan: hitung kenaikan $q_L$ jika $h_3 - h_{3'} = 8\ \text{kJ/kg}$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas efek termodinamika; rugi tekanan ekstra pada kedua sisi IHX harus ikut dicek pada desain final.</p>
  <h4>Keterkaitan</h4><p>Menjadi variasi praktis optimasi *subcooling* yang diperdalam pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Memasang IHX pada setiap jenis refrigeran (termasuk R-717) tanpa memeriksa kenaikan suhu buang kompresor.</p>
  </details>
  <details>
  <summary><h3>F. Akumulator isap, separator oli, dan filter-drier dalam siklus</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan komponen pelindung keandalan yang memengaruhi kemurnian fluida dan rugi tekanan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan peran termodinamika ketiga aksesori pelindung kompresor tersebut.</p>
  <h4>Poin bahasan</h4><p>*Suction accumulator* (mencegah *liquid floodback*), *oil separator* (mencegah oli melapisi pipa evaporator), dan *filter-drier* (penyerap uap air).</p>
  <h4>Definisi &amp; notasi</h4><p>Keberadaan oli pelumas berlebihan di evaporator menurunkan efisiensi perpindahan kalor dan memperbesar $\Delta T_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan *oil separator* di pipa buang tepat setelah kompresor bila suhu evaporasi sangat rendah atau jalur pipa panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem *low-temperature* ($-30^\circ\text{C}$), viskositas oli meningkat tajam sehingga *oil separator* wajib dipasang agar oli tidak terperangkap di evaporator dan merusak pelumasan kompresor. Latihan: sebutkan dampak uap air yang ikut bersirkulasi melewati katup ekspansi. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis detail bejana tekan mengacu ke standar ASME Boiler and Pressure Vessel Code.</p>
  <h4>Keterkaitan</h4><p>Menjaga asumsi fluida murni pada analisis termodinamika Bab 3–5 tetap mendekati kenyataan.</p>
  <h4>Kesalahan umum</h4><p>Mengira aksesori filter atau separator bebas rugi tekanan sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sifat Termodinamika dan Klasifikasi Refrigeran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca kode penamaan refrigeran, memilih fluida kerja berdasarkan kriteria termodinamika, dan memanfaatkan sumber data properti baku.</p>
  <details>
  <summary><h3>A. Kriteria termodinamika pemilihan refrigeran ideal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat fisik apa saja yang membuat suatu zat sangat efisien sekaligus aman sebagai fluida kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kelebihan dan kekurangan sebuah refrigeran dari $P_e$, $P_c$, $h_{fg}$, $T_{\text{crit}}$, dan $v_g$.</p>
  <h4>Poin bahasan</h4><p>Tekanan evaporator $\gt 1\ \text{bar}$ (cegah udara bocor masuk), $P_c$ moderat, $h_{fg}$ besar, suhu kritis jauh di atas $T_c$, dan stabilitas kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kualitas awal: $q_v = q_L / v_g$ tinggi (kompresor ringkas) dan rasio tekanan $r_p = P_c/P_e$ serendah mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan minimal lima sifat kunci antara dua kandidat refrigeran pada satu pasangan suhu $(T_e, T_c)$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air (R-718) memiliki $h_{fg}$ sangat besar ($\gt 2.400\ \text{kJ/kg}$), tetapi tekanan jenuhnya di $0^\circ\text{C}$ hanya $0{,}0061\ \text{bar}$ (vakum dalam) sehingga tidak dapat dipakai pada sistem kulkas rumah tangga biasa. Latihan: jelaskan mengapa $T_{\text{crit}} = 30{,}98^\circ\text{C}$ membuat CO2 berbeda dari R-134a. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Kriteria lingkungan (ODP/GWP) dan keselamatan (A1–A3) dibahas khusus di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mengikat sifat zat murni Buku 63 langsung ke seleksi fluida siklus.</p>
  <h4>Kesalahan umum</h4><p>Memilih refrigeran hanya berdasarkan angka $h_{fg}$ tertinggi tanpa mengecek tekanan jenuh vakum atau suhu kritisnya.</p>
  </details>
  <details>
  <summary><h3>B. Aturan penomoran ASHRAE Standard 34 (seri 100 hingga 1000)</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan makna angka di balik kode seperti `R-134a`, `R-32`, `R-290`, `R-717`, dan `R-1234yf`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan rumus kimia halokarbon menjadi nomor ASHRAE dengan kaidah $R\text{-}XYZ$.</p>
  <h4>Poin bahasan</h4><p>Aturan $X = C - 1$, $Y = H + 1$, $Z = F$; seri 600 (hidrokarbon), seri 700 (anorganik: $700 + M$), seri 1000 (tak jenuh / HFO).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: R-134a ($\text{C}_2\text{H}_2\text{F}_4$) $\to C-1=1$, $H+1=3$, $F=4$ (`134`, isomer `a`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah terdapat digit keempat (ikatan rangkap karbon–karbon pada HFO) atau kode seri 400/500 (campuran).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: amonia ($\text{NH}_3$, massa molar $17$) berkode `R-717`, karbon dioksida ($\text{CO}_2$, massa molar $44$) berkode `R-744`, dan air ($\text{H}_2\text{O}$, massa molar $18$) berkode `R-718`. Latihan: uraikan rumus molekul `R-32` ($\text{CH}_2\text{F}_2$) memakai aturan $R\text{-}XYZ$. (Sumber: [S-5] ASHRAE Standard 34 / UNEP).</p>
  <h4>Batas Cakupan</h4><p>Penamaan isomer huruf (`a`, `b`, `yf`, `ze`) mengikuti tata nama rinci ASHRAE Standard 34.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembaca mengenali keluarga kimia suatu refrigeran langsung dari kodenya.</p>
  <h4>Kesalahan umum</h4><p>Mengira `R-290` termasuk halokarbon sintetis karena kodenya tiga digit, padahal ia propana alami ($\text{C}_3\text{H}_8$).</p>
  </details>
  <details>
  <summary><h3>C. Fluida murni, azeotrop (R-5xx), dan zeotrop (R-4xx) serta temperature glide</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku perubahan fase campuran dua atau lebih refrigeran saat menguap dan mengembun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep *temperature glide*, *bubble point*, dan *dew point* pada campuran zeotropik.</p>
  <h4>Poin bahasan</h4><p>Fluida tunggal, campuran azeotropik (R-513A), campuran zeotropik (R-407C, R-448A, R-454B), dan risiko fraksionasi saat bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>*Temperature glide* $= T_{\text{dew}} - T_{\text{bubble}}$ pada tekanan tetap (misal R-407C $\approx 5\text{–}7\ ^\circ\text{C}$; R-454B $\approx 1{,}5\ ^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk campuran zeotropik, selalu lakukan pengisian dalam fase cair agar komposisi tidak berubah akibat fraksionasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena R-32 adalah zat murni tunggal (bukan campuran), kebocoran ringan tidak mengubah komposisinya, berbeda dari campuran zeotropik ber-*glide* tinggi seperti R-407C yang komposisinya bergeser bila bocor sebagai uap. Latihan: sebutkan perbedaan cara membaca tabel PT untuk R-454B vs R-134a. (Sumber: [S-5] ASHRAE Standard 34 / UNEP).</p>
  <h4>Batas Cakupan</h4><p>Analisis keseimbangan uap–cair (VLE) termodinamika larutan dirujuk ke literatur kimia fisika.</p>
  <h4>Keterkaitan</h4><p>Berperan penting saat mengevaluasi pengganti rendah-GWP seperti R-454B di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung *superheat* campuran zeotropik memakai suhu *bubble point* alih-alih *dew point*.</p>
  </details>
  <details>
  <summary><h3>D. Basis referensi entalpi dan entropi: IIR, ASHRAE, dan NBP</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal akibat menggabungkan dua tabel refrigeran yang memiliki titik nol entalpi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan tiga konvensi titik referensi baku beserta dampaknya pada nilai absolut $h$ dan $s$.</p>
  <h4>Poin bahasan</h4><p>IIR ($h_f = 200\ \text{kJ/kg}$, $s_f = 1{,}0\ \text{kJ/kg}\cdot\text{K}$ pada $0^\circ\text{C}$), ASHRAE ($h_f = 0$ pada $-40^\circ\text{C}$), NBP ($h_f = 0$ pada titik didih normal).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh selisih $\Delta h$ dan $\Delta s$ invariant terhadap pergeseran konstanta referensi selama konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selalu nama basis referensi tabel di bagian atas lembar perhitungan sebelum menyalin angka $h_1, h_2, h_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: entalpi cairan jenuh R-134a pada $0^\circ\text{C}$ terbaca $200{,}00\ \text{kJ/kg}$ pada basis IIR, namun terbaca sekitar $50\ \text{kJ/kg}$ pada basis ASHRAE — tetapi selisih $h_g - h_f = 198{,}60\ \text{kJ/kg}$ tetap persis sama! Latihan: sebutkan risiko jika mengambil $h_1$ dari tabel ASHRAE dan $h_3$ dari NIST/IIR. (Sumber: [S-4] NIST REFPROP 10.0, 2018).</p>
  <h4>Batas Cakupan</h4><p>Semua contoh numerik dalam Buku 68 memakai basis IIR secara konsisten.</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin audit konsistensi tabel di Bab 3E dan Bab 19A.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan angka entalpi dari dua situs kalkulator berbeda yang memakai konvensi titik nol berlainan.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan basis data NIST REFPROP 10.0 dan perangkat lunak properti</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan rujukan komputasi termofisika standar industri untuk analisis siklus akurat tanpa interpolasi manual rawan galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan cakupan fluida serta peran persamaan keadaan Helmholtz pada NIST REFPROP 10.0.</p>
  <h4>Poin bahasan</h4><p>147 fluida murni, 5 fluida *pseudo-pure*, campuran hingga 20 komponen, tautan Excel DLL, serta alternatif terbuka (CoolProp).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pemanggilan properti tipikal: `h = f(T, x)` di kubah jenuh, `s = f(T, P)` di uap panas lanjut, `h2s = f(P_c, s_1)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan REFPROP/CoolProp untuk verifikasi seluruh titik keadaan siklus dan pembuatan diagram $P\text{-}h$ digital otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: NIST REFPROP Version 10.0 (Lemmon dkk., 2018) memakai persamaan energi bebas Helmholtz berakurasi tinggi untuk menghitung properti termodinamika dan transpor (viskositas, konduktivitas termal) bagi HFO baru maupun refrigeran alami. Latihan: sebutkan pasangan variabel input untuk mencari $h_{2s}$ di keluar kompresor ideal. (Sumber: [S-4] NIST REFPROP 10.0, 2018).</p>
  <h4>Batas Cakupan</h4><p>Buku 68 tidak mengajarkan pemrograman Python/MATLAB lanjut; fokus tetap pada logika pemanggilan properti termodinamika.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar verifikasi data di seluruh contoh Bab 3–18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linear kasar pada rentang suhu besar di dekat titik kritis yang kelengkungannya sangat tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Keselamatan, Lingkungan, dan Transisi Refrigeran Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas indeks dampak ozon dan pemanasan global, klasifikasi keselamatan ASHRAE 34, serta peta jalan penghapusan bertahap HFC di bawah Amendemen Kigali.</p>
  <details>
  <summary><h3>A. Indeks ODP, GWP-100, dan konsep emisi total TEWI</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dampak langsung kebocoran refrigeran dari dampak tidak langsung konsumsi listrik kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kontribusi relatif emisi langsung vs tidak langsung menggunakan persamaan TEWI.</p>
  <h4>Poin bahasan</h4><p>*Ozone Depletion Potential* (ODP, acuan R-11 = 1), *Global Warming Potential* 100-tahun (GWP, acuan $\text{CO}_2 = 1$), dan *Total Equivalent Warming Impact* (TEWI).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TEWI} = (\text{GWP} \cdot m_{\text{charge}} \cdot L_{\text{annual}} \cdot n) + (\text{GWP} \cdot m_{\text{charge}}(1 - \alpha_{\text{rec}})) + (E_{\text{annual}} \cdot \beta_{\text{grid}} \cdot n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan TEWI agar evaluasi suatu refrigeran baru tidak hanya melihat GWP rendah, melainkan juga COP/konsumsi listriknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah pendingin memakai refrigeran GWP sangat rendah tetapi COP-nya anjlok $20\%$ dibanding pendahulunya, maka di jaringan listrik berbasis batubara emisi tidak langsung $E_{\text{annual}} \cdot \beta_{\text{grid}}$ justru dapat membuat TEWI total lebih buruk. Latihan: sebutkan dua parameter operasional untuk menekan emisi langsung. (Sumber: [S-5] ASHRAE Standard 34 / UNEP).</p>
  <h4>Batas Cakupan</h4><p>Analisis LCA penuh (*Life Cycle Climate Performance* / LCCP) menyertakan emisi manufaktur alat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan termodinamika siklus Bab 3–5 dengan dampak lingkungan makro.</p>
  <h4>Kesalahan umum</h4><p>Menilai suatu refrigeran ramah lingkungan hanya dari angka ODP = 0 tanpa memeriksa GWP ribuan (seperti R-404A dengan GWP = 3.922).</p>
  </details>
  <details>
  <summary><h3>B. Kelompok keselamatan ASHRAE Standard 34: A1, A2L, A3, dan B2L</h3></summary>
  <p><strong>Catatan:</strong> Memahami matriks huruf toksisitas (`A`/`B`) dan angka kemudahan terbakar (`1`/`2L`/`2`/`3`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan kode keselamatan refrigeran populer seperti R-134a, R-32, R-454B, R-290, dan R-717.</p>
  <h4>Poin bahasan</h4><p>Toksisitas rendah (`A`) vs tinggi (`B`); tanpa perambatan api (`1`), nyala lambat (`2L`, kecepatan bakar $\lt 10\ \text{cm/s}$), terbakar (`2`), sangat mudah terbakar (`3`).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh kelas resmi: `A1` (R-134a, R-410A, R-744), `A2L` (R-32, R-454B, R-1234yf), `A3` (R-290, R-600a), `B2L` (R-717 amonia).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap pemilihan refrigeran kelas `A2L`, `A3`, atau `B2L` mematuhi standar batas muatan ruang dan deteksi kebocoran setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R-32 (GWP 675) dan R-454B (GWP 466) masuk kelas `A2L` — jauh lebih aman daripada propana `A3` karena sulit tersulut dan rambat nyalanya sangat lambat, namun tetap memerlukan ventilasi dan alat servis bebas percikan. Latihan: jelaskan arti kode `B2L` pada amonia (R-717). (Sumber: [S-5] ASHRAE Standard 34 / UNEP).</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak membahas prosedur hukum sertifikasi teknisi servis (seperti EPA Section 608).</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan batasan muatan (*charge limit*) pada desain evaporator Bab 6C dan aplikasi komersial.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan risiko kebakaran refrigeran `A2L` (R-32) dengan hidrokarbon `A3` (R-290) atau mengabaikan sifat mudah terbakar `A2L` sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Evolusi lima generasi refrigeran: CFC hingga HFO dan alami</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri sejarah pergeseran fluida kerja akibat penipisan ozon dan perubahan iklim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan GWP dan karakter termodinamika utama tiap generasi refrigeran.</p>
  <h4>Poin bahasan</h4><p>CFC (R-12), HCFC (R-22, GWP 1.810), HFC tinggi-GWP (R-410A 2.088, R-134a 1.430, R-404A 3.922), HFO/campuran (R-1234yf 4, R-454B 466), dan alami (R-290 3, R-744 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tren global bergerak serentak menuju $\text{ODP} = 0$ dan $\text{GWP} \lt 750$ (AC) atau $\text{GWP} \lt 150$ (komersial baru).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami alasan tidak ada satu refrigeran tunggal yang cocok untuk seluruh rentang suhu dan ukuran sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian R-410A (GWP 2.088) ke R-32 (GWP 675) memangkas GWP sebesar $68\%$ sekaligus menurunkan kebutuhan muatan massa sekitar $30\%$ dan meningkatkan kapasitas volumetrik $10\text{–}15\%$. Latihan: bandingkan nilai GWP R-134a terhadap R-1234yf dan R-290. (Sumber: [S-5] ASHRAE Standard 34 / UNEP).</p>
  <h4>Batas Cakupan</h4><p>Sifat kimia produk samping dekomposisi HFO (seperti TFA) hanya disinggung sebagai catatan riset lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks langsung jadwal pengurangan HFC di Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh refrigeran alami tidak berbahaya — padahal R-290 sangat mudah terbakar (`A3`), R-717 beracun (`B2L`), dan R-744 bertekanan sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Amendemen Kigali dan ratifikasi Indonesia (Perpres No. 129 Tahun 2022)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kebijakan internasional penghapusan bertahap HFC dengan kerangka hukum nasional Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan industri AC dan refrigerasi Indonesia beralih cepat ke R-32, R-290, dan HFO.</p>
  <h4>Poin bahasan</h4><p>Amendemen Kigali atas Protokol Montreal (15 Oktober 2016), **Perpres No. 129 Tahun 2022** (berlaku 1 November 2022, LN.2022/No.213).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelompok negara berkembang (Article 5 Group 1, termasuk Indonesia) melaksanakan *freeze* dan *phase-down* HFC bertahap berbasis $\text{CO}_2$-ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jadwal transisi sebagai pertimbangan umur pakai desain $10\text{–}20$ tahun agar sistem baru tidak terjebak kelangkaan refrigeran mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melalui Perpres No. 129 Tahun 2022, Indonesia berkomitmen mengurangi konsumsi HFC ber-GWP tinggi secara bertahap; pemilihan R-404A (GWP 3.922) pada gudang beku baru sangat berisiko terhadap regulasi dan biaya *retrofit* masa depan. Latihan: sebutkan manfaat refrigeran komponen tunggal saat transisi servis. (Sumber: [S-6] Perpres No. 129/2022).</p>
  <h4>Batas Cakupan</h4><p>Rincian teknis kuota impor tahunan KLHK/Kemenperin tidak dibahas dalam buku termodinamika ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dimensi kepatuhan regulasi nasional pada studi kasus pompa kalor Bab 19D.</p>
  <h4>Kesalahan umum</h4><p>Merancang sistem pendingin baru berumur pakai 15 tahun dengan R-22 (HCFC) atau R-404A yang sedang dihapus bertahap.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi termodinamika retrofit drop-in dan batas muatan</h3></summary>
  <p><strong>Catatan:</strong> Menilai perubahan kinerja, tekanan, dan kompatibilitas oli saat mengganti refrigeran pada mesin yang sudah ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi empat parameter yang wajib dicek sebelum menyetujui *retrofit* refrigeran pada kompresor lama.</p>
  <h4>Poin bahasan</h4><p>Kecocokan kurva tekanan–suhu, suhu buang kompresor, kapasitas volumetrik $q_v$, kompatibilitas oli pelumas (MO/POE/PAG), serta *charge limit*.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggantian aman menuntut kesamaan tekanan jenuh (biasanya dalam $\pm 10\%$) dan penyesuaian setelan *superheat* katup ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbandingan titik keadaan pada diagram $P\text{-}h$ sebelum mengganti refrigeran, terutama bila beralih dari zat murni ke campuran zeotropik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R-1234yf memiliki tekanan jenuh yang dekat dengan R-134a ($10{,}18\ \text{bar}$ vs $10{,}17\ \text{bar}$ pada $40^\circ\text{C}$), namun kapasitas laten $q_L$-nya lebih rendah ($108{,}43$ vs $142{,}19\ \text{kJ/kg}$) sehingga aliran massa perlu sedikit lebih besar. Latihan: sebutkan dua bahaya mengganti R-134a langsung dengan R-290 tanpa modifikasi keselamatan. (Sumber: [S-5] ASHRAE Standard 34 / UNEP).</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan panduan langkah kerja *retrofit* bengkel atau sertifikasi komponen anti-ledak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan kinerja penuh R-134a vs R-1234yf vs R-290 di Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan refrigeran `A3` (R-290) ke dalam sistem `A1` lama yang memiliki sakelar berpercikan dan tanpa batas muatan aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Optimasi Siklus: Subcooling, Superheating, dan Interaksi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis sensitivitas kinerja siklus VCR terhadap perubahan suhu operasi, tingkat *subcooling*, *superheating*, dan pemilihan refrigeran.</p>
  <details>
  <summary><h3>A. Pengaruh suhu evaporasi (Te) terhadap kapasitas, daya, dan COP</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap kenaikan kecil suhu evaporasi memberi manfaat ganda: COP naik dan kapasitas kompresor melonjak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung persentase peningkatan COP dan kapasitas pendinginan saat $T_e$ dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Efek turunnya rasio tekanan $r_p$ dan turunnya volume jenis uap isap $v_1$ ketika $T_e$ naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis empiris VCR: menaikkan $T_e$ sebesar $1\ ^\circ\text{C}$ biasanya menaikkan COP sekitar $2\text{–}4\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang evaporator seluas mungkin secara ekonomis agar perbedaan suhu $\Delta T_e = T_L - T_e$ tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R-134a ($T_c = 40^\circ\text{C}$), menaikkan $T_e$ dari $-20^\circ\text{C}$ ($P_e = 1{,}33\ \text{bar}$, $v_1 = 0{,}1474\ \text{m}^3/\text{kg}$) ke $0^\circ\text{C}$ ($P_e = 2{,}93\ \text{bar}$, $v_1 = 0{,}06931\ \text{m}^3/\text{kg}$) memangkas volume jenis isap lebih dari separuh! Latihan: jelaskan efeknya terhadap kapasitas pendinginan satu kompresor ber-displacement tetap. (Sumber: [S-7] Tabel Jenuh IIR (DryerTech)).</p>
  <h4>Batas Cakupan</h4><p>Penurunan $T_e$ tetap diperlukan bila target proses menuntut pembekuan atau dehumidifikasi kuat.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan analisis *approach temperature* evaporator di Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel suhu evaporasi terlalu rendah dari kebutuhan proses semata-mata agar ruangan 'cepat dingin' lalu memboroskan listrik sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh suhu kondensasi (Tc) di iklim tropis panas</h3></summary>
  <p><strong>Catatan:</strong> Membedah penalti energi saat udara ambien luar naik dari $25^\circ\text{C}$ ke $38^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung lonjakan kerja kompresi dan anjloknya efek refrigerasi $q_L$ ketika $T_c$ naik.</p>
  <h4>Poin bahasan</h4><p>Pergeseran titik 3 ke kanan (naiknya $h_3$ dan $x_4$), naiknya rasio tekanan $r_p$, dan turunnya $\eta_v$ kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis empiris: setiap penurunan $T_c$ sebesar $1\ ^\circ\text{C}$ lazimnya menghemat daya kompresor sekitar $2\text{–}3\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga kebersihan sirip kondensor, hindari sirkulasi balik udara panas (*short-circuiting*), dan beri naungan ventilasi yang baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada R-134a ($T_e = 0^\circ\text{C}$), kenaikan $T_c$ dari $40^\circ\text{C}$ ke $60^\circ\text{C}$ menaikkan $h_3$ dari $256{,}41$ ke $287{,}50\ \text{kJ/kg}$ (memotong $q_L$ dari $142{,}19$ ke $111{,}10\ \text{kJ/kg}$, turun $22\%$!) sekaligus menaikkan rasio tekanan dari $3{,}47$ ke $5{,}74$. Latihan: hitung fraksi uap kilat $x_4$ pada $T_c = 60^\circ\text{C}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi desain sirip dan pemilihan kipas kondensor dibahas di rumpun Tata Udara (Buku 49–60).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan performa aktual sistem pendingin komersial di Indonesia sepanjang musim kemarau.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitas pendinginan unit AC yang diuji pada $35^\circ\text{C}$ luar tetap sama persis saat terpasang di area atap bersuhu $45^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Analisis sensitivitas subcooling terhadap efek refrigerasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa *subcooling* selalu meningkatkan $q_L$ dan menurunkan kualitas uap kilat $x_4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung persentase peningkatan COP akibat penambahan $5\text{–}10\ ^\circ\text{C}$ *subcooling* tanpa menaikkan kerja kompresor.</p>
  <h4>Poin bahasan</h4><p>*Liquid subcooling* di kondensor vs *subcooling* eksternal (IHX / *dedicated subcooler*), rasio $\Delta q_L / q_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan relatif COP akibat *subcooling* murni: $\frac{\Delta \text{COP}}{\text{COP}} = \frac{\Delta q_L}{q_L} \approx \frac{c_{p,f}\Delta T_{\text{sc}}}{q_L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketersediaan media pendingin lebih dingin atau ruang permukaan kondensor ekstra untuk memastikan *subcooling* ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R-1234yf yang $q_L$-nya lebih kecil ($108{,}43\ \text{kJ/kg}$ pada $0/40^\circ\text{C}$), tambahan *subcooling* sebesar $10\ \text{kJ/kg}$ mendongkrak COP sekitar $9{,}2\%$ — jauh lebih terasa dibanding pada R-290 ($+3{,}7\%$). Latihan: hitung $\Delta x_4$ jika $h_3$ turun $10\ \text{kJ/kg}$ pada R-134a. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Memastikan tekanan di kondensor tidak ikut naik akibat penumpukan cairan berlebih yang mempersempit area kondensasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peran IHX Bab 6E dengan keuntungan termodinamika fluida ber-$c_p$ cair tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran berlebihan (*overcharge*) demi memburu *subcooling* besar sampai tekanan kondensor melonjak dan COP justru turun.</p>
  </details>
  <details>
  <summary><h3>D. Useful superheating vs useless superheating pada saluran isap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan *superheat* yang terjadi di dalam evaporator (menambah $q_L$) dari yang terjadi di pipa luar ruang (hanya menambah kerja!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan isolasi pipa isap (*suction line insulation*) wajib bagi efisiensi sistem VCR.</p>
  <h4>Poin bahasan</h4><p>*Useful superheat* (di dalam koil dingin) vs *useless superheat* (serapan panas dari ruang mesin ke pipa isap).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu isap memperbesar volume jenis $v_1$ dan menaikkan suhu buang kompresor $T_{2a}$ hampir sebanding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi penuh jalur pipa isap dari evaporator ke kompresor agar tambahan panas dari luar tidak ikut membebani kompresor dan kondensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika uap dingin R-134a menyerap $8\ \text{kJ/kg}$ panas ruang mesin di sepanjang pipa isap tak terisolasi, kapasitas pendinginan ruang dingin tidak bertambah sedikit pun, sementara kerja kompresor dan beban buang kondensor justru meningkat. Latihan: sebutkan dua kerugian termodinamika *useless superheat*. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ketebalan isolasi elastomer untuk mencegah kondensasi embun berada di rumpun Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman *superheat* Bab 5B dan proteksi katup ekspansi Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua *superheat* yang terbaca di *service port* kompresor ikut menghasilkan pendinginan berguna di dalam ruang dingin.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi suhu buang kompresor dan batasan pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas atas suhu keluar kompresor ($T_{2a}$) agar minyak pelumas dan refrigeran tidak mengalami degradasi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi faktor-faktor utama yang mendorong $T_{2a}$ melewati batas aman ($110\text{–}130^\circ\text{C}$).</p>
  <h4>Poin bahasan</h4><p>Degradasi kimia oli, indeks eksponen adiabatik $k = c_p/c_v$, rasio tekanan $r_p$, dan *superheat* isap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gas ideal pendekatan, $T_{2s} = T_1 (P_c/P_e)^{(k-1)/k}$ — menunjukkan mengapa refrigeran ber-$k$ tinggi (seperti R-717 dan R-32) lebih panas di pipa buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila estimasi $T_{2a}$ melampaui batas pabrikan oli, pertimbangkan injeksi cairan (*liquid injection*) atau kompresi dua tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena R-32 memiliki nilai $k$ lebih tinggi daripada R-410A, suhu buang kompresornya tipikal $10\text{–}20\ ^\circ\text{C}$ lebih panas pada kondisi operasi yang sama — menuntut kontrol ketat terhadap *superheat* isap. Latihan: sebutkan dua cara menurunkan $T_{2a}$ pada suhu ambien ekstrem. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi aditif anti-oksidasi minyak POE/PVE berada di luar lingkup termodinamika siklus.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis beralih ke siklus dua tingkat di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti R-410A dengan R-32 pada beban suhu evaporasi sangat rendah tanpa mengecek suhu maksimum pipa buang.</p>
  </details>
  <details>
  <summary><h3>F. Studi perbandingan kinerja: R-134a vs R-1234yf vs R-290 (0/40 °C)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga refrigeran nyata secara berdampingan pada satu basis suhu yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel evaluasi termodinamika dan lingkungan yang objektif untuk memilih kandidat terbaik.</p>
  <h4>Poin bahasan</h4><p>Parameter: $P_e$, $P_c$, $r_p$, $q_L$, $x_4$, $v_1$, $q_v$, GWP-100, dan kelas keselamatan ASHRAE 34.</p>
  <h4>Definisi &amp; notasi</h4><p>Data terverifikasi ($0^\circ\text{C}/40^\circ\text{C}$ IIR): R-134a ($q_L=142{,}19$, $r_p=3{,}47$, $q_v=2.052$); R-1234yf ($q_L=108{,}43$, $r_p=3{,}22$, $q_v=1.912$); R-290 ($q_L=267{,}72$, $r_p=2{,}89$, $q_v=2.771$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan seluruh angka pada satu tabel perbandingan terstruktur lalu bahas *trade-off* antara efisiensi, ukuran kompresor, GWP, dan kelas api.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R-290 unggul dalam segala aspek termodinamika (rasio tekanan terendah $2{,}89$, $q_v$ tertinggi $2.771\ \text{kJ/m}^3$, GWP $3$), tetapi berkelas `A3` sehingga dibatasi muatan kecil; R-1234yf ber-GWP $4$ dan `A2L` namun ber-$q_L$ lebih kecil sehingga lebih cocok bila dilengkapi IHX. Latihan: hitung rasio aliran massa $\dot{m}_{\text{R1234yf}} / \dot{m}_{\text{R290}}$ untuk beban $10\ \text{kW}$. (Sumber: [S-7] Tabel Jenuh IIR (DryerTech)).</p>
  <h4>Batas Cakupan</h4><p>Nilai perbandingan dapat bergeser pada kondisi suhu *deep freezing* ($-30^\circ\text{C}$) atau pompa kalor suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh materi Bab 3, Bab 7, Bab 8, dan Bab 9 ke satu keputusan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan satu refrigeran 'paling unggul mutlak' hanya dari nilai GWP tanpa menimbang kapasitas volumetrik dan keselamatan kebakaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Siklus Kompresi Uap Bertingkat (Multi-Stage & Cascade)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengatasi rasio tekanan besar dan suhu buang ekstrem pada aplikasi pembekuan dalam menggunakan dua tingkat kompresi atau sistem kaskade.</p>
  <details>
  <summary><h3>A. Keterbatasan siklus satu tingkat pada ΔT besar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alasan termodinamika dan mekanis mengapa siklus tunggal menjadi tidak efisien di bawah $-30^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan minimal empat kerugian utama VCR satu tingkat pada rasio tekanan $r_p \gt 7\text{–}8$.</p>
  <h4>Poin bahasan</h4><p>Penurunan $\eta_v$, lonjakan suhu buang $T_{2a}$, membesarnya fraksi uap kilat $x_4$, serta keterbatasan tekanan kerja satu refrigeran tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada R-134a, rentang $-20^\circ\text{C}/40^\circ\text{C}$ sudah memberi $r_p = 7{,}66$; bila turun ke $-40^\circ\text{C}$ ($P_e \approx 0{,}51\ \text{bar}$) menjadi vakum dan $r_p \approx 20$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ambang praktis rasio tekanan $r_p \approx 6\text{–}8$ sebagai pemicu kajian sistem dua tingkat atau kaskade.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memaksa kompresor torak satu tingkat bekerja pada $r_p = 15$ menyebabkan efisiensi volumetrik merosot tajam, suhu buang melampaui batas aman oli, dan ukuran kompresor menjadi sangat boros. Latihan: sebutkan kerugian tambahan bila $P_e$ jatuh di bawah tekanan atmosfer. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelumasan khusus kompresor kriogenik di bawah $-100^\circ\text{C}$.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung temuan efisiensi volumetrik Bab 6A dan rasio tekanan Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menekan suhu evaporasi hingga $-45^\circ\text{C}$ dengan satu unit R-134a tanpa memikirkan tekanan isap vakum.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan tekanan antara optimal (P_m = √(P_L · P_H))</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan geometris klasik untuk membagi kerja kompresi secara seimbang antara tingkat rendah dan tingkat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung tekanan antara optimal $P_m$ untuk meminimalkan kerja total dua tahap.</p>
  <h4>Poin bahasan</h4><p>Rasio tekanan sama pada kedua tahap: $P_m / P_L = P_H / P_m$, sehingga masing-masing kompresor bekerja lebih ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{m,\text{opt}} = \sqrt{P_L \cdot P_H}$ (seluruh tekanan wajib dalam satuan absolut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P_{m,\text{opt}}$ dalam bar absolut, lalu cari suhu jenuh padanannya sebagai suhu kerja *flash chamber* atau *cascade heat exchanger*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R-134a bekerja antara $-20^\circ\text{C}$ ($P_L = 1{,}32735\ \text{bar}$) dan $40^\circ\text{C}$ ($P_H = 10{,}1659\ \text{bar}$), diperoleh $P_{m,\text{opt}} = \sqrt{1{,}32735 \times 10{,}1659} = 3{,}67\ \text{bar}$, membagi rasio tekanan $7{,}66$ menjadi dua tahap ringan masing-masing $r_p = 2{,}77$! Latihan: hitung $P_{m,\text{opt}}$ bila $P_L = 1{,}0\ \text{bar}$ dan $P_H = 16{,}0\ \text{bar}$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Pada sistem nyata dengan beda jenis refrigeran atau *flash gas* tak seimbang, nilai optimum aktual dapat bergeser sedikit dari akar geometris.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal perhitungan kaskade (Subbab 10C) dan dua tingkat terbuka (Subbab 10D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika $(P_L + P_H)/2$ alih-alih rata-rata geometris $\sqrt{P_L P_H}$ untuk menentukan tekanan antara.</p>
  </details>
  <details>
  <summary><h3>C. Sistem refrigerasi kaskade dua siklus terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan dua siklus VCR independen yang menggunakan refrigeran berbeda melalui penukar kalor kaskade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan neraca energi penukar kalor kaskade dan mencari rasio aliran massa $\dot{m}_A / \dot{m}_B$.</p>
  <h4>Poin bahasan</h4><p>Siklus bawah (suhu rendah, misal R-744/CO2), siklus atas (suhu tinggi, misal R-290 atau R-717), dan *cascade condenser/evaporator*.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi penukar kalor kaskade adiabatik: $\dot{m}_A (h_1 - h_4) = \dot{m}_B (h_2 - h_3)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan selisih suhu pendekatan $\Delta T_{\text{kaskade}}$ (lazimnya $3\text{–}6\ ^\circ\text{C}$) antara kondensasi siklus bawah dan evaporasi siklus atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak gudang beku modern memakai kaskade **R-717 (atas) / R-744 (bawah)** agar amonia beracun terkungkung di ruang mesin luar sementara CO2 bertekanan sedang dan aman bersirkulasi di dalam ruang penyimpanan makanan. Latihan: hitung total $\text{COP}_{\text{kaskade}} = \dot{Q}_L / (\dot{W}_A + \dot{W}_B)$ secara simbolik. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Terdapat rugi irreversibilitas ekstra akibat $\Delta T$ perpindahan kalor pada penukar kalor kaskade.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kombinasi CO2 kaskade yang juga disinggung pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beda suhu pendekatan penukar kalor kaskade sehingga menganggap $T_{c,\text{bawah}} = T_{e,\text{atas}}$.</p>
  </details>
  <details>
  <summary><h3>D. Kompresi dua tingkat dengan flash chamber (pemisah uap kilat)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan uap kilat hasil ekspansi pertama agar tidak ikut melewati evaporator dan kompresor tingkat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fraksi aliran massa cabang $x_6$ yang dialihkan langsung ke kompresor tingkat tinggi.</p>
  <h4>Poin bahasan</h4><p>Satu jenis refrigeran tunggal, dua katup ekspansi, *flash chamber* terbuka pada $P_m$, dan pencampuran *intercooling* sebelum kompresor tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi uap kilat di *flash chamber*: $x_6 = \frac{h_5 - h_f(P_m)}{h_g(P_m) - h_f(P_m)}$; laju massa bawah $\dot{m}_L = (1 - x_6)\dot{m}_H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan neraca energi pada ruang pencampur uap keluar kompresor rendah dengan uap jenuh dari *flash chamber* untuk mendapatkan titik masuk kompresor tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuang $25\%$ uap kilat langsung ke kompresor tingkat tinggi memangkas aliran massa kompresor tingkat rendah sebesar $25\%$ sekaligus mendinginkan uap isap tingkat tinggi (*desuperheating*), menaikkan COP keseluruhan secara nyata dibanding satu tingkat. Latihan: sebutkan syarat pengembalian oli pada *flash chamber* terbuka. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Kualitas campuran cair–uap dan kontrol level cairan *flash chamber* wajib dijaga stabil.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan *multi-evaporator* dan *booster* di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju aliran massa kompresor tingkat rendah dan tingkat tinggi pada sistem *flash chamber* terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi: kaskade vs dua tingkat terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih arsitektur bertingkat yang paling tepat berdasarkan jenis refrigeran dan batas suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks keunggulan kedua arsitektur untuk suhu kerja $-35^\circ\text{C}$ hingga $-80^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Efisiensi (dua tingkat terbuka tanpa $\Delta T$ kaskade), fleksibilitas refrigeran (kaskade), dan manajemen oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk satu refrigeran pada $-30$ s.d. $-45^\circ\text{C}$, dua tingkat terbuka sering lebih tinggi COP-nya; di bawah $-50^\circ\text{C}$, kaskade unggul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan apakah keamanan fluida kerja (seperti menahan R-717 tetap di luar ruang produksi) melebihi sedikit penalti termodinamika kaskade.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proses pembekuan terowongan $-40^\circ\text{C}$ yang memakai amonia penuh, sistem dua tingkat dengan *flash intercooler* umumnya dipilih karena tidak memerlukan penukar kalor kaskade kedua; sebaliknya pada $-65^\circ\text{C}$, kaskade dua refrigeran tak terhindarkan. Latihan: sebutkan dua keuntungan manajemen oli pada sistem kaskade. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas *auto-cascade* campuran zeotropik untuk lemari medis $-80^\circ\text{C}$.</p>
  <h4>Keterkaitan</h4><p>Menutup keluarga siklus bertingkat sebelum masuk ke siklus unik CO2 transkritikal di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai dua tingkat terbuka dengan satu refrigeran hingga $-80^\circ\text{C}$ meski tekanannya jatuh sangat vakum dan oli membeku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Siklus Refrigerasi Transkritikal CO2 (R-744)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perilaku unik refrigeran alami karbon dioksida ketika suhu lingkungan melebihi titik kritisnya ($30{,}98^\circ\text{C}$) sehingga kondensasi digantikan pendinginan gas superkritis.</p>
  <details>
  <summary><h3>A. Sifat kritis CO2 dan mengapa terjadi siklus transkritikal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan R-744 hampir selalu melewati daerah superkritis ketika beroperasi di iklim hangat atau tropis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan siklus subkritikal (seperti R-134a) dari siklus transkritikal (R-744) pada diagram $P\text{-}h$.</p>
  <h4>Poin bahasan</h4><p>Titik kritis CO2 ($T_{\text{crit}} = 30{,}98^\circ\text{C}$, $P_{\text{crit}} = 73{,}77\ \text{bar}$), tekanan kerja tinggi ($80\text{–}120\ \text{bar}$), GWP $1$, kelas `A1`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sisi tekanan tinggi $P_H \gt 73{,}77\ \text{bar}$, fluida tidak mengembun pada suhu konstan melainkan mendingin terus sebagai gas padat superkritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan kubah jenuh CO2 yang pendek dan tandai titik pembuangan kalor berada di atas puncak kubah kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat udara luar di Indonesia mencapai $32^\circ\text{C}$, suhu keluar penukar kalor atas CO2 berada sekitar $35\text{–}40^\circ\text{C}$ ($\gt T_{\text{crit}}$) sehingga tidak mungkin terjadi kondensasi dua-fase. Latihan: sebutkan dua keunggulan keselamatan R-744 dibanding R-290 dan R-717. (Sumber: [S-4] NIST REFPROP 10.0, 2018).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi pipa baja tahan karat bertekanan $120\ \text{bar}$ mengacu ke standar ASME B31.5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas suhu kritis refrigeran dari Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Mencari nilai tekanan jenuh CO2 pada suhu $40^\circ\text{C}$ di dalam tabel kubah dua-fase padahal CO2 sudah superkritis.</p>
  </details>
  <details>
  <summary><h3>B. Gas cooler dan optimasi tekanan buang tinggi terhadap COP</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pada siklus transkritikal, suhu keluar *gas cooler* dan tekanan tinggi $P_H$ adalah dua variabel bebas yang menentukan COP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan terdapat satu tekanan optimal $P_{H,\text{opt}}$ yang memaksimalkan COP CO2.</p>
  <h4>Poin bahasan</h4><p>Kurva isoterm berbentuk huruf 'S' di atas kubah kritis, *trade-off* kenaikan $q_L$ vs kenaikan $w_{\text{in}}$ saat $P_H$ dinaikkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan korelasi empiris klasik (Kauf) untuk $P_{H,\text{opt}}$: $P_{H,\text{opt}} \approx 2{,}62\, T_{\text{gc,out}} - 1{,}0$ (bar, dengan $T_{\text{gc,out}}$ dalam $^\circ\text{C}$ di rentang $30\text{–}45^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur katup tekanan tinggi (*high-pressure valve*) agar melacak kurva $P_{H,\text{opt}}$ secara dinamis mengikuti suhu udara luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika suhu keluar *gas cooler* $T_{\text{gc,out}} = 35^\circ\text{C}$, korelasi memberi tekanan optimal sekitar $P_{H,\text{opt}} \approx 90{,}7\ \text{bar}$; bila tekanan dibiarkan terlalu rendah ($78\ \text{bar}$), efek refrigerasi anjlok drastis! Latihan: hitung $P_{H,\text{opt}}$ saat $T_{\text{gc,out}} = 40^\circ\text{C}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Nilai koefisien optimal tepat sedikit bergantung pada efisiensi kompresor aktual dan suhu evaporasi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan kontrol elektronik berbeda dibanding katup TXV biasa di Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mematok tekanan tinggi CO2 selalu konstan tanpa menyesuaikan suhu udara luar sepanjang siang dan malam.</p>
  </details>
  <details>
  <summary><h3>C. Rugi ekspansi besar pada CO2 dan peran ejector / ekspander</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemulihan kerja ekspansi menjadi jauh lebih vital pada siklus CO2 dibanding R-134a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan fungsi *two-phase ejector* dalam mengangkat tekanan isap kompresor utama.</p>
  <h4>Poin bahasan</h4><p>Panjang segmen ekspansi isentalpik CO2, *ejector* pasif tanpa bagian bergerak, serta pemulihan energi kinetik pancaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan *ejector* multi-modul pada sistem transkritikal CO2 di iklim hangat dapat mendongkrak COP sekitar $10\text{–}20\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penghematan daya tahunan *ejector* terutama untuk lokasi beriklim panas di mana fraksi rugi ekspansi paling tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat CO2 berekspansi dari $95\ \text{bar}$ ($38^\circ\text{C}$) ke $30\ \text{bar}$, penurunan tekanan mencapai $65\ \text{bar}$ — hampir sepuluh kali lipat beda tekanan R-134a — sehingga potensi pemulihan kerja sangat besar. Latihan: sebutkan mengapa *ejector* lebih populer daripada turbin mikro di supermarket. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Model fluida homogen aliran supersonic di dalam *mixing section ejector* dibahas pada literatur riset lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis destruksi eksergi katup ekspansi di Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Mengira *ejector* sama seperti katup ekspansi biasa yang selalu membuang seluruh energi tekanan menjadi gesekan.</p>
  </details>
  <details>
  <summary><h3>D. Parallel compression dan subcooling mekanis untuk iklim tropis</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi tantangan penurunan efisiensi siklus CO2 ketika suhu ambien luar kerap di atas $30^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana kompresor paralel memisahkan uap kilat pada tekanan menengah (*flash gas bypass*).</p>
  <h4>Poin bahasan</h4><p>*Parallel compression*, *dedicated mechanical subcooling* (MS) menggunakan R-290 kecil, dan penukar kalor internal (IHX).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompresor paralel mengambil uap kilat dari tekanan tangki tengah ($35\text{–}45\ \text{bar}$) alih-alih menurunkannya dulu ke $P_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk wilayah tropis Indonesia, kombinasikan *gas cooler* berukuran memadai dengan *parallel compression* atau *subcooling* mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan unit *subcooling* kecil R-290 untuk mendinginkan keluaran *gas cooler* CO2 dari $38^\circ\text{C}$ ke $25^\circ\text{C}$ menggeser siklus kembali ke kondisi mirip subkritikal dengan lonjakan COP $15\text{–}25\%$. Latihan: sebutkan satu keuntungan memakai *adiabatic gas cooler* pada cuaca panas kering. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan biaya modal rak supermarket per merek pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan strategi *subcooling* Bab 9C dengan adaptasi teknologi R-744 di iklim Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Memasang sistem CO2 transkritikal dasar tanpa fitur mitigasi iklim hangat di kota tropis bersuhu $35^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi rantai dingin dan pemanas air CO2 (EcoCute)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan bentuk kurva pendinginan *gas cooler* CO2 yang meluncur turun (*temperature glide*) untuk memanaskan air secara sangat efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kecocokan profil suhu air dingin ($15 \to 65^\circ\text{C}$) terhadap profil gas superkritis CO2.</p>
  <h4>Poin bahasan</h4><p>*Glide matching*, minimisasi destruksi eksergi perpindahan kalor, serta adopsi luas pemanas air pompa kalor CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak adanya dataran kondensasi isotermal justru menjadi keunggulan termodinamika saat memanaskan air dari suhu ruang ke $65\text{–}90^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan aliran *counter-flow* antara air masuk dingin di ujung keluar *gas cooler* dan air keluar panas di ujung masuk *gas cooler*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa kalor pemanas air CO2 komersial mampu memanaskan air bersih hingga $65\text{–}70^\circ\text{C}$ dalam sekali lintasan (*single-pass*) dengan COP pemanasan sekitar $3{,}5\text{–}4{,}5$ pada suhu udara luar sedang. Latihan: sebutkan keunggulan profil *glide* CO2 dibanding kondensasi datar R-134a saat memanaskan air. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Detail perancangan tangki stratifikasi air panas dibahas di luar cakupan Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 16 (Pompa Kalor) dan Bab 17 (Suhu Tinggi).</p>
  <h4>Kesalahan umum</h4><p>Mencampur aliran air panas kembali ber-suhu $55^\circ\text{C}$ ke sisi masuk *gas cooler* CO2 sehingga suhu keluar *gas cooler* ikut melonjak dan COP anjlok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Siklus Refrigerasi Multi-Evaporator dan Aplikasi Komersial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan sistem pendingin komersial yang melayani dua atau lebih ruang bersuhu berbeda secara serentak dari satu ruang mesin terpusat.</p>
  <details>
  <summary><h3>A. Kebutuhan multi-suhu dan konfigurasi satu kompresor + BPV</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan susunan paling sederhana untuk mengoperasikan ruang *chiller* ($+2^\circ\text{C}$) dan *freezer* ($-20^\circ\text{C}$) memakai satu kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penalti kerja kompresor akibat penekanan tekanan uap *chiller* melalui *back-pressure valve* (BPV).</p>
  <h4>Poin bahasan</h4><p>Evaporator suhu sedang ($T_{e1}$), evaporator suhu rendah ($T_{e2}$), katup penahan tekanan balik (BPV), dan *check valve*.</p>
  <h4>Definisi &amp; notasi</h4><p>Total aliran massa kompresor: $\dot{m}_{\text{tot}} = \dot{m}_1 + \dot{m}_2$, dengan seluruh massa dikompresi dari tekanan terendah $P_{e2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konfigurasi BPV tunggal hanya jika kapasitas ruang dingin suhu sedang jauh lebih kecil dibanding beban *freezer*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ruang *chiller* membutuhkan $20\ \text{kW}$ pada $0^\circ\text{C}$ dan *freezer* hanya $2\ \text{kW}$ pada $-20^\circ\text{C}$, memaksa seluruh $22\ \text{kW}$ melewati tekanan $-20^\circ\text{C}$ sangat memboroskan listrik. Latihan: sebutkan fungsi *check valve* pada saluran keluar evaporator suhu rendah. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak pipa header atau katup solenoid kontrol suhu ruangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep *throttling* Bab 3C pada percabangan aliran.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu kompresor dengan BPV pada beban *chiller* yang jauh lebih besar daripada beban *freezer*.</p>
  </details>
  <details>
  <summary><h3>B. Sistem multi-evaporator dengan kompresor individual dan kondensor bersama</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kerja kompresi tiap tingkat suhu sambil tetap berbagi satu kondensor dan satu tangki *receiver*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis neraca massa dan kalor total kondensor untuk dua siklus paralel berbeda suhu evaporasi.</p>
  <h4>Poin bahasan</h4><p>Dua kompresor terpisah ($\dot{W}_1, \dot{W}_2$), tekanan isap optimal masing-masing ($P_{e1}, P_{e2}$), dan *common condenser* pada $P_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{Q}_H = (\dot{Q}_{L1} + \dot{W}_1) + (\dot{Q}_{L2} + \dot{W}_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju aliran massa $\dot{m}_1$ dan $\dot{m}_2$ secara mandiri, lalu gabungkan pada perhitungan beban kondensor bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem paralel dua kompresor pada supermarket dapat menaikkan COP ruang *chiller* sebesar $30\text{–}40\%$ dibanding konfigurasi BPV karena uap *chiller* tidak ikut diturunkan tekanannya ke $-20^\circ\text{C}$. Latihan: sebutkan kelemahan biaya modal memakai dua kompresor terpisah. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan pembagian beban rak kompresor (*rack control*) dibahas di rumpun Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peningkatan langsung dari kerugian BPV Subbab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas kondensor hanya dari $\dot{Q}_{L1} + \dot{Q}_{L2}$ tanpa menambahkan kerja kedua kompresor.</p>
  </details>
  <details>
  <summary><h3>C. Sistem booster (compound compression) pada gudang beku</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan susunan standar *booster* di mana kompresor tingkat rendah membuang uapnya langsung ke saluran isap kompresor tingkat tinggi bersama beban *chiller*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung neraca energi di titik pencampuran dan *intercooler* antara kompresor *booster* dan *high-stage*.</p>
  <h4>Poin bahasan</h4><p>Kompresor *booster* (LT), *high-stage compressor* (MT), dan beban gabungan di jalur tekanan menengah $P_m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total aliran massa kompresor tingkat tinggi: $\dot{m}_{\text{HT}} = \dot{m}_{\text{LT}} + \dot{m}_{\text{MT}} + \dot{m}_{\text{flash}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kondisi uap masuk ke kompresor tingkat tinggi dijaga sedikit *superheat* setelah melewati *intercooler*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rak supermarket CO2 *booster*, kompresor LT hanya menaikkan tekanan dari $15\ \text{bar}$ ($-28^\circ\text{C}$) ke $30\ \text{bar}$ ($-5^\circ\text{C}$), lalu digabung dengan beban *chiller* di $30\ \text{bar}$ untuk ditekan bersama oleh kompresor MT. Latihan: sebutkan satu keuntungan operasional *booster* dibanding kaskade terpisah. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Skema pipa *bypass* darurat saat pemadaman listrik tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi *flash chamber* Bab 10D dengan kebutuhan multi-suhu supermarket.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tambahan laju massa uap kilat *flash* ketika memilih ukuran kompresor tingkat tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Neraca massa dan energi cabang multi-evaporator lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah sistematis agar seluruh aliran cabang dan pencampuran konsisten tanpa ada massa yang hilang atau terhitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun tabel neraca komponen lengkap untuk sistem dua evaporator dengan satu kondensor.</p>
  <h4>Poin bahasan</h4><p>Aturan titik percabangan ($h$ sama), aturan titik pencampuran ($\sum \dot{m}_i h_i = \dot{m}_{\text{out}} h_{\text{out}}$), dan kontrol $\sum \dot{Q}_H$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan cek kekekalan energi global: $\sum \dot{Q}_{L,i} + \sum \dot{W}_{\text{in},j} = \dot{Q}_{H,\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri indeks unik pada setiap simpul pipa sebelum menuliskan persamaan neraca agar tidak ada pencampuran indeks antar cabang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika evaporator MT ($\dot{Q}_1 = 40\ \text{kW}$, $q_{L1} = 140\ \text{kJ/kg}$) dan LT ($\dot{Q}_2 = 15\ \text{kW}$, $q_{L2} = 130\ \text{kJ/kg}$) bekerja paralel, maka $\dot{m}_1 = 0{,}286\ \text{kg/s}$, $\dot{m}_2 = 0{,}115\ \text{kg/s}$, dan total massa kondensor $0{,}401\ \text{kg/s}$. Latihan: hitung $\dot{Q}_H$ jika total daya kompresor $14{,}5\ \text{kW}$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakseimbangan hidraulik pipa distributor multi-cabang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan neraca massa Bab 3B pada skala sistem industri.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan entalpi dua aliran berbeda secara aritmetika $(h_1 + h_2)/2$ padahal laju aliran massanya berbeda jauh.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi tekanan menengah dan rasio beban MT/LT</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana proporsi beban suhu sedang terhadap suhu rendah menggeser titik kerja optimal tekanan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi secara kualitatif apakah $P_m$ harus ditentukan oleh kebutuhan suhu *chiller* atau akar geometris $\sqrt{P_L P_H}$.</p>
  <h4>Poin bahasan</h4><p>Dominasi beban MT vs dominasi beban LT, serta implikasi terhadap *COP* gabungan sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila beban MT dominan, $P_m$ dikunci pada tekanan evaporasi *chiller* yang dibutuhkan produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sensitivitas COP gabungan ketika $P_m$ dinaikkan $2\ ^\circ\text{C}$ untuk memeriksa kompromi antara kerja LT dan HT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di supermarket ritel tipikal, beban *chiller* (MT) menyumbang $65\text{–}75\%$ total kapasitas dingin sehingga menjaga $T_{e,\text{MT}}$ setinggi mungkin jauh lebih berdampak terhadap tagihan listrik daripada menurunkan sedikit suhu *freezer*. Latihan: sebutkan dampak menaikkan $T_{e,\text{MT}}$ dari $-10^\circ\text{C}$ ke $-6^\circ\text{C}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan pintu kaca tertutup pada *display case* untuk memangkas beban MT masuk lingkup HVAC.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek optimasi Bab 9A pada skala rak multi-suhu.</p>
  <h4>Kesalahan umum</h4><p>Menentukan tekanan menengah supermarket murni dari $\sqrt{P_L P_H}$ tanpa memperhatikan suhu simpan produk *chiller*.</p>
  </details>
  <details>
  <summary><h3>F. Contoh terhitung rak pendingin dua suhu komersial</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan satu kasus angka realistis membandingkan konfigurasi BPV tunggal vs *multi-compressor*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara kuantitatif berapa persen penghematan daya listrik yang diraih oleh pemisahan tingkat tekanan.</p>
  <h4>Poin bahasan</h4><p>Beban MT $40\ \text{kW}$ ($0^\circ\text{C}$), beban LT $15\ \text{kW}$ ($-20^\circ\text{C}$), $T_c = 40^\circ\text{C}$, fluida R-134a.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung total $\dot{W}_{\text{in}}$ untuk opsi BPV vs opsi dua kompresor paralel menggunakan data $q_L$ dan $w_{\text{in}}$ Bab 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $\text{COP}_{\text{gabungan}} = (\dot{Q}_{\text{MT}} + \dot{Q}_{\text{LT}})/\dot{W}_{\text{tot}}$ kedua arsitektur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemisahan kompresor MT pada $0^\circ\text{C}$ ($w \approx 25{,}4\ \text{kJ/kg}$) dari beban LT pada $-20^\circ\text{C}$ mampu memangkas total daya listrik kompresi lebih dari $25\%$ dibanding memaksa seluruh beban $55\ \text{kW}$ bekerja di tekanan isap $-20^\circ\text{C}$. Latihan: sebutkan estimasi penghematan energi tahunan bila rak beroperasi $8.000\ \text{jam/tahun}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Analisis finansial *payback period* investasi kompresor tambahan tidak dihitung rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman praktis seluruh Bab 12 sebelum beralih ke siklus non-VCR Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih konfigurasi termurah di awal (BPV) untuk beban 24 jam/hari tanpa menghitung biaya listrik seumur hidup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Siklus Refrigerasi Absorpsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan siklus pendingin bertenaga panas yang menggantikan kompresor mekanis dengan kombinasi penyerap (*absorber*), pompa larutan, dan *generator*.</p>
  <details>
  <summary><h3>A. Prinsip kerja siklus absorpsi: mengganti kompresi uap dengan pompa cairan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kerja mekanis pompa cairan jauh lebih kecil daripada kerja kompresor uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan keempat komponen pengganti kompresor (*absorber*, pompa, *heat exchanger*, *generator*).</p>
  <h4>Poin bahasan</h4><p>Perbandingan kerja aliran tunak $w = \int v\,dP$ ($v_{\text{cair}} \ll v_{\text{uap}}$), masukan panas $Q_G$, serta penolakan panas di *absorber* dan kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja pompa larutan lazimnya $\lt 1\%$ dari masukan kalor *generator* $Q_G$ sehingga sering diabaikan dalam estimasi awal COP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai aliran refrigeran murni di jalur kondensor–katup–evaporator, dan aliran larutan biner di jalur *absorber*–pompa–*generator*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memompa larutan cair membutuhkan daya puluhan watt saja untuk menghasilkan pendinginan puluhan kilowatt, asalkan tersedia sumber panas suhu sedang ($80\text{–}120^\circ\text{C}$). Latihan: sebutkan mengapa *absorber* juga wajib didinginkan oleh menara pendingin. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika difusi massa di dalam tabung penukar panas *absorber*.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta teknologi penggerak panas Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira siklus absorpsi bebas listrik sama sekali — padahal tetap ada daya kecil pompa larutan, pompa menara pendingin, dan kipas.</p>
  </details>
  <details>
  <summary><h3>B. Pasangan fluida kerja: H2O–LiBr vs NH3–H2O</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua pasangan larutan dominan berdasarkan suhu evaporasi minimum, toksisitas, dan tekanan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih pasangan fluida yang tepat untuk AC gedung ($\ge 5^\circ\text{C}$) vs pembekuan ($\lt 0^\circ\text{C}$).</p>
  <h4>Poin bahasan</h4><p>$\text{H}_2\text{O–LiBr}$ (refrigeran air, penyerap garam lithium bromida, vakum, batas beku $0^\circ\text{C}$) vs $\text{NH}_3\text{–H}_2\text{O}$ (refrigeran amonia, hingga $-40^\circ\text{C}$, butuh *rectifier*).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\text{H}_2\text{O–LiBr}$, perlu pencegahan bahaya kristalisasi garam bila larutan terlalu pekat dan dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $\text{H}_2\text{O–LiBr}$ untuk *chiller* AC air dingin ($7^\circ\text{C}$) dan pilih $\text{NH}_3\text{–H}_2\text{O}$ untuk aplikasi pendinginan di bawah $0^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena titik beku air adalah $0^\circ\text{C}$, chiller absorpsi $\text{H}_2\text{O–LiBr}$ tidak dapat dipakai sebagai *freezer* makanan; sebaliknya $\text{NH}_3\text{–H}_2\text{O}$ dapat bekerja hingga suhu sub-nol tetapi membutuhkan *rectifier* untuk memisahkan uap air yang terbawa. Latihan: sebutkan risiko korosi garam LiBr. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Diagram Dühring (*pressure–temperature–concentration*) penuh dirujuk ke ASHRAE Handbook.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan fluida kerja non-halokarbon dari Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Tertukar peran refrigeran dan penyerap pada sistem $\text{H}_2\text{O–LiBr}$ (air adalah refrigeran, bukan penyerap!).</p>
  </details>
  <details>
  <summary><h3>C. COP absorpsi dan batas Carnot termal tiga suhu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas teoretis kinerja mesin pendingin bertenaga panas yang bekerja pada $T_G$, $T_C$, dan $T_E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\text{COP}_{\text{abs,max}}$ dari tiga suhu reservoir dalam satuan Kelvin.</p>
  <h4>Poin bahasan</h4><p>Konsep mesin kalor Carnot ($T_G \to T_C$) menggerakkan kulkas Carnot ($T_E \to T_C$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP}_{\text{abs}} = \frac{\dot{Q}_E}{\dot{Q}_G + \dot{W}_{\text{pump}}}$; batas maksimum: $\text{COP}_{\text{abs,max}} = \left(\frac{T_E}{T_C - T_E}\right)\left(\frac{T_G - T_C}{T_G}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu bahwa semua suhu dikonversi ke Kelvin dan suhu buang *absorber* dianggap sama dengan kondensor $T_C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $T_G = 100^\circ\text{C}$ ($373{,}15\ \text{K}$), $T_C = 30^\circ\text{C}$ ($303{,}15\ \text{K}$), dan $T_E = 5^\circ\text{C}$ ($278{,}15\ \text{K}$), batas teoretisnya adalah $\text{COP}_{\text{abs,max}} = (278{,}15/25) \times (70/373{,}15) = 2{,}09$! Latihan: hitung batas maksimum bila $T_G$ naik menjadi $150^\circ\text{C}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Sistem *single-effect* nyata umumnya mencapai $35\text{–}40\%$ dari batas teoretis ($\text{COP}_{\text{abs}} \approx 0{,}65\text{–}0{,}80$).</p>
  <h4>Keterkaitan</h4><p>Memadukan dua prinsip Carnot dari Bab 2 dan Buku 62 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka mentah $\text{COP}_{\text{abs}} = 0{,}75$ terhadap $\text{COP}_{\text{VCR}} = 4{,}0$ tanpa membedakan bahwa input energinya berupa panas murah vs listrik.</p>
  </details>
  <details>
  <summary><h3>D. Chiller absorpsi single-effect vs double-effect</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemanfaatan kembali kalor kondensasi uap di *generator* kedua hampir menggandakan COP absorpsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kebutuhan suhu sumber panas dan rentang COP untuk konfigurasi *single-* vs *double-effect*.</p>
  <h4>Poin bahasan</h4><p>*Single-effect* ($T_G \approx 80\text{–}95^\circ\text{C}$, $\text{COP} \approx 0{,}7$) vs *double-effect* ($T_G \approx 140\text{–}170^\circ\text{C}$, $\text{COP} \approx 1{,}1\text{–}1{,}3$).</p>
  <h4>Definisi &amp; notasi</h4><p>Uap air dari *generator* tekanan tinggi dipakai sebagai pemanas bagi *generator* tekanan rendah (pemanfaatan panas bertingkat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tingkat suhu sumber panas buang pabrik sebelum memilih jumlah efek mesin absorpsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik berboiler uap jenuh tekanan $8\ \text{bar}$ ($\approx 170^\circ\text{C}$) dapat memasang *chiller* absorpsi *double-effect* ber-COP $1{,}2$, sementara air panas kolektor surya pelat datar ($85^\circ\text{C}$) hanya cocok bagi *single-effect*. Latihan: sebutkan mengapa *absorber* memerlukan menara pendingin berkapasitas besar. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Chiller *triple-effect* masih terbatas pada aplikasi khusus bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prinsip kaskade pemanfaatan suhu di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang *chiller* *double-effect* untuk sumber panas buang bersuhu $85^\circ\text{C}$ sehingga mesin tidak mampu membangkitkan uap cukup.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi panas buang industri dan trigenerasi (CCHP)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan termodinamika pemasangan *chiller* absorpsi pada pembangkit kogenerasi atau fasilitas panas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung total efisiensi pemanfaatan energi sistem trigenerasi (listrik + panas + dingin).</p>
  <h4>Poin bahasan</h4><p>Trigenerasi (*Combined Cooling, Heating, and Power* / CCHP), perbandingan energi primer terhadap VCR berbasis listrik grid.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penghematan energi primer terjadi ketika panas buang bernilai rendah menggantikan konsumsi listrik jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketersediaan panas buang sepanjang jam beban puncak pendinginan dan hitung daya menara pendingin tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah sakit atau pusat perbelanjaan yang sudah memiliki mesin gas CCHP memanfaatkan panas gas buang untuk menggerakkan *chiller* absorpsi AC, meningkatkan efisiensi bahan bakar total fasilitas melampaui $75\%$. Latihan: sebutkan dua kendala memakai tenaga surya termal langsung pada mesin absorpsi tanpa tangki penyangga. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian keekonomian gas alam vs tarif listrik PLN tidak dibahas di buku termodinamika ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 68 ke konsep siklus daya kogenerasi di Buku 66–67.</p>
  <h4>Kesalahan umum</h4><p>Membakar gas alam segar di boiler khusus hanya untuk menggerakkan *single-effect* ($\text{COP}=0{,}7$) ketika VCR listrik grid jauh lebih efisien secara energi primer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Siklus Refrigerasi Gas (Brayton Terbalik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas siklus pendinginan satu fase tanpa perubahan wujud fluida kerja yang banyak dipakai pada sistem udara pesawat terbang dan kriogenik awal.</p>
  <details>
  <summary><h3>A. Empat proses siklus Brayton terbalik pada diagram T–s</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri kompresi, pendinginan isobarik, ekspansi turbin, dan penyerapan kalor gas ideal pada diagram $T\text{-}s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan posisi garis isobarik pada siklus Brayton daya (Buku 66) vs siklus refrigerasi gas.</p>
  <h4>Poin bahasan</h4><p>1–2 kompresi gas, 2–3 pembuangan kalor isobarik di penukar kalor, 3–4 ekspansi melalui turbin penghasil kerja, 4–1 penyerapan kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja bersih siklus: $w_{\text{net,in}} = w_C - w_T = c_p[(T_2 - T_1) - (T_3 - T_4)]$; efek refrigerasi $q_L = c_p(T_1 - T_4)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan kedua kurva tekanan tetap $P_L$ dan $P_H$ yang melebar ke kanan atas pada diagram $T\text{-}s$, lalu jalankan siklus berlawanan arah jarum jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berbeda dari VCR yang memakai katup *throttling* isentalpik, siklus gas ideal **wajib** memakai turbin ekspansi (bukan katup!) karena gas ideal tidak mengalami pendinginan signifikan saat di-*throttle* ($\Delta T \approx 0$). Latihan: sebutkan mengapa suhu masuk turbin $T_3$ dan keluar turbin $T_4$ sangat rendah. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Asumsi udara standar dingin (*cold-air standard*, $c_p = 1{,}005\ \text{kJ/kg}\cdot\text{K}$, $k = 1{,}4$).</p>
  <h4>Keterkaitan</h4><p>Membalik langsung arah proses siklus Brayton daya pada Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Mengganti turbin ekspansi udara dengan katup ekspansi biasa pada analisis siklus gas ideal.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan COP sebagai fungsi rasio tekanan (rp) dan rasio panas jenis (k)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa COP siklus Brayton terbalik ideal turun drastis begitu rasio tekanan diperbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\text{COP}_R$ ideal dari rasio tekanan $r_p = P_H / P_L$ dan eksponen $k$.</p>
  <h4>Poin bahasan</h4><p>Relasi suhu isentropik $T_2/T_1 = T_3/T_4 = r_p^{(k-1)/k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP}_{R,\text{Brayton}} = \frac{1}{r_p^{(k-1)/k} - 1}$ (untuk $k = 1{,}4$ pada udara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan rasio tekanan $r_p$ dan cek bahwa saat $r_p$ naik untuk menurunkan suhu ruang dingin, COP justru semakin kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk udara ($k = 1{,}4$), pada $r_p = 3$ didapat $\text{COP}_R = 2{,}71$; pada $r_p = 4$ turun menjadi $2{,}06$; dan pada $r_p = 5$ anjlok ke $1{,}71$! Latihan: hitung $\text{COP}_R$ ideal bila $r_p = 6$ menggunakan gas helium monoatomik ($k = 1{,}67$). (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Bila menyertakan efisiensi isentropik kompresor dan turbin aktual, COP turun jauh di bawah $1{,}0$.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan secara kuantitatif alasan VCR dua-fase mendominasi pendinginan suhu ruang.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan rasio tekanan $r_p$ akan menaikkan efisiensi COP siklus gas.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan regenerator dan perluasan rentang suhu sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara penukar kalor balik (*regenerator*) memungkinkan siklus gas mencapai suhu kriogenik tanpa rasio tekanan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar letak regenerator dan menuliskan neraca energi pertukaran kalor internalnya.</p>
  <h4>Poin bahasan</h4><p>Pendinginan awal gas sebelum masuk turbin menggunakan gas dingin balik dari ruang dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada siklus regeneratif, suhu keluar turbin dapat turun jauh di bawah batas $T_4$ siklus tanpa regenerator pada $r_p$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai pasangan titik penukaran kalor internal agar jelas tidak ada energi yang keluar dari batas sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan regenerator, suhu gas sebelum masuk turbin diturunkan dari $300\ \text{K}$ menjadi $200\ \text{K}$, sehingga setelah ekspansi $r_p = 4$ gas keluar pada sekitar $135\ \text{K}$ ($-138^\circ\text{C}$) untuk keperluan pencairan gas. Latihan: sebutkan syarat agar regenerator layak dipasang. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Rincian siklus Linde–Hampson dan pencairan LNG bertekanan tinggi tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi analog regenerasi siklus Brayton Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat efektivitas penukar kalor regenerator sehingga mengasumsikan pendekatan suhu $0\ \text{K}$.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan kabin pesawat terbang (Air Cycle Machine)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan nyata mengapa industri aviasi masih mengandalkan siklus refrigerasi gas udara meski COP-nya rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan tiga keunggulan berat, keselamatan, dan integrasi *bleed air* pada pesawat terbang.</p>
  <h4>Poin bahasan</h4><p>Udara bertekanan dari kompresor mesin jet (*bleed air*) atau kompresor elektrik, *ram air heat exchanger*, *bootstrap air cycle machine*.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan mutlak: tidak beracun, tidak mudah terbakar, tidak perlu tangki refrigeran bocor, dan bobot sangat ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bobot total dan kemudahan pemeliharaan *Air Cycle Machine* terhadap sistem VCR penuh untuk ketinggian jelajah $11\ \text{km}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di pesawat komersial, udara tekan panas dari tahap kompresor mesin didinginkan udara luar di *ram air exchanger* lalu diekspansi melalui turbin ringan *bootstrap* hingga suhu mendekati $0^\circ\text{C}$ untuk mendinginkan kabin. Latihan: sebutkan mengapa kelembapan udara kabin harus dipisahkan sebelum masuk turbin. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur pneumatik avionik khusus per tipe pesawat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan aplikasi klasik terbaik dari siklus Bab 14A–B.</p>
  <h4>Kesalahan umum</h4><p>Menilai *Air Cycle Machine* gagal semata-mata karena COP-nya di bawah $1{,}0$ tanpa memperhitungkan berat dan keselamatan kabin pesawat.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memilih siklus gas vs siklus kompresi uap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan batasan termodinamika yang memisahkan wilayah aplikasi kedua siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan dua aplikasi spesifik di mana siklus gas tetap lebih unggul dari VCR.</p>
  <h4>Poin bahasan</h4><p>Perbandingan perubahan suhu besar (tidak isotermal) vs konstan, kerapatan daya berat, dan rentang suhu kriogenik.</p>
  <h4>Definisi &amp; notasi</h4><p>VCR unggul di rentang $-40^\circ\text{C}$ hingga $+120^\circ\text{C}$ (COP $2\text{–}6$); siklus gas unggul di suhu sangat rendah ($\lt -100^\circ\text{C}$) dan aviasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah tersedia fluida kerja dua-fase yang tidak membeku pada suhu target dan apakah bobot sistem menjadi kendala utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila Anda ingin mendinginkan ruang simpan sayuran di darat ($+4^\circ\text{C}$), VCR memakai kurang dari sepertiga daya listrik dibanding siklus udara terbuka. Latihan: sebutkan alasan sifat gas monoatomik (helium/neon) dipakai pada *cryocooler*. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis *pulse tube* atau *Stirling cryocooler* lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan siklus gas sebelum masuk ke sistem padat di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan AC rumah tangga berbasis udara terkompresi tanpa mempertimbangkan rendahnya COP dan bising turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sistem Pendinginan Termoelektrik (Peltier), Magnetokalorik, dan Inovasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau teknologi pendinginan non-konvensional tanpa kompresor gas beserta batas keekonomian dan angka mutunya.</p>
  <details>
  <summary><h3>A. Efek Peltier, Seebeck, pemanasan Joule, dan konduksi balik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme perpindahan kalor zat padat ketika arus searah melewati sambungan dua semikonduktor berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan neraca kalor sisi dingin modul termoelektrik (*TEC*) yang mencakup tiga efek bersaing.</p>
  <h4>Poin bahasan</h4><p>Kalor Peltier ($\alpha I T_c$), setengah pemanasan Joule internal ($\frac{1}{2}I^2 R$), dan konduksi balik Fourier ($K(T_h - T_c)$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{Q}_c = \alpha I T_c - \frac{1}{2} I^2 R - K(T_h - T_c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa jika arus $I$ dinaikkan berlebihan, suku kuadratik Joule $\frac{1}{2}I^2 R$ akan mendominasi dan sisi dingin justru memanas!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap modul Peltier memiliki nilai arus optimum $I_{\max}$ di atas mana tambahan arus listrik justru menurunkan kapasitas pendinginan bersih $\dot{Q}_c$. Latihan: sebutkan akibat jika kipas *heatsink* di sisi panas mati. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan diferensial efek Thomson tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta teknologi Bab 1D ke kategori penggerak listrik zat padat.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tegangan catu daya modul Peltier terus-menerus akan selalu membuat sisi dingin bertambah beku.</p>
  </details>
  <details>
  <summary><h3>B. Angka mutu material ZT dan batas COP termoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat listrik–termal bahan semikonduktor ($\text{Bi}_2\text{Te}_3$) terhadap COP maksimum modul Peltier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan antara angka mutu tak berdimensi $ZT$ dan kedekatan COP terhadap batas Carnot.</p>
  <h4>Poin bahasan</h4><p>Definisi $ZT = \frac{\alpha^2 T}{R K} = \frac{S^2 \sigma T}{k}$, nilai komersial $\text{Bi}_2\text{Te}_3$ ($ZT \approx 0{,}8\text{–}1{,}0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP}_{\max} = \frac{T_c}{T_h - T_c} \cdot \frac{\sqrt{1 + ZT_m} - T_h/T_c}{\sqrt{1 + ZT_m} + 1}$, dengan $T_m = (T_h + T_c)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai faktor pengali material terhadap COP Carnot untuk menilai kapan TEC dapat menyaingi VCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan material komersial $ZT \approx 1{,}0$ pada $\Delta T = 30\ \text{K}$, COP maksimum modul Peltier biasanya hanya berkisar $0{,}4\text{–}0{,}7$ — jauh di bawah kulkas kompresor VCR ($2{,}5\text{–}4{,}0$). Latihan: sebutkan nilai $ZT$ perkiraan yang dibutuhkan agar TEC menyamai efisiensi kulkas VCR. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Riset material *superlattice* dan *skutterudite* ($ZT \gt 2$) masih dalam tahap laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali batas Carnot Bab 2B ke teknologi semikonduktor.</p>
  <h4>Kesalahan umum</h4><p>Menjual gagasan 'AC ruangan Peltier hemat listrik' untuk menggantikan AC split kompresor pada beban ribuan watt.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi tepat guna modul Peltier dan batas keekonomiannya</h3></summary>
  <p><strong>Catatan:</strong> Memetakan niche teknik di mana kekompakan, tanpa getaran, dan ketepatan suhu mengalahkan rendahnya COP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi tiga skenario industri yang layak memakai pendingin termoelektrik.</p>
  <h4>Poin bahasan</h4><p>Pendinginan sensor optik/laser, kotak pendingin portabel mini ($\lt 50\ \text{W}$), pengatur suhu PCR laboratorium, dan reversibilitas pemanas/pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembalikan arah arus DC langsung membalik fungsi sisi dingin dan sisi panas tanpa katup *four-way*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan TEC untuk beban mikro berdaya rendah, presisi suhu tinggi, atau lingkungan ruang terbatas bebas getaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dioda laser telekomunikasi membutuhkan kendali suhu $\pm 0{,}1^\circ\text{C}$ berdaya hanya beberapa watt — modul Peltier menjadi pilihan tak tertandingi karena tanpa getaran mekanis dan merespons dalam hitungan detik. Latihan: sebutkan alasan kotak pendingin mobil Peltier cepat menguras aki bila dipakai terus. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sirip *heatsink* elektronik secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan batas kepraktisan teknologi di Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan modul Peltier untuk mendinginkan ruangan bervolume besar.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar pendinginan magnetokalorik dan elastokalorik</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan keluarga teknologi *caloric cooling* zat padat yang bekerja tanpa refrigeran gas sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan empat langkah siklus Brayton magnetik analog dengan siklus termodinamika gas.</p>
  <h4>Poin bahasan</h4><p>Efek magnetokalorik (perubahan suhu paduan gadolinium/LaFeSi saat diberi medan magnet), efek elastokalorik (paduan memori bentuk NiTi).</p>
  <h4>Definisi &amp; notasi</h4><p>Proses magnetisasi adiabatik (analog kompresi) memanaskan material; demagnetisasi adiabatik (analog ekspansi) mendinginkan material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa fluida pembawa kalor pada sistem kalorik hanya berupa air/glikol bertekanan atmosfer tanpa potensi GWP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prototipe pendingin magnetokalorik memanfaatkan roda magnet berputar dan *Active Magnetic Regenerator* (AMR) untuk mencapai beda suhu guna dengan efisiensi teoretis mendekati VCR tanpa kebocoran gas rumah kaca. Latihan: sebutkan satu hambatan komersial utama paduan magnetokalorik. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Teknologi kalorik masih dalam fase pra-komersial dan riset skala prototipe.</p>
  <h4>Keterkaitan</h4><p>Memberi perspektif masa depan atas isu lingkungan GWP Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pendingin magnetokalorik sudah tersedia murah dan siap menggantikan seluruh chiller gedung hari ini.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan ejector uap dan siklus adsorpsi padat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dua alternatif penggerak panas tingkat rendah selain absorpsi cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan bahan penyerap padat *adsorption* (silika gel/zeolit) dari larutan cair *absorption*.</p>
  <h4>Poin bahasan</h4><p>Siklus *adsorption* intermiten (suhu panas buang $60\text{–}85^\circ\text{C}$, $\text{COP} \approx 0{,}4\text{–}0{,}6$) dan *steam ejector* tanpa bagian bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelebihan *adsorption*: tidak ada risiko kristalisasi garam atau korosi larutan seperti pada LiBr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemakaian *adsorption* ketika suhu air panas buang terlalu rendah bagi *chiller* absorpsi konvensional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panas buang mesin kapal atau jaket air radiator bersuhu $70^\circ\text{C}$ cukup untuk menggerakkan modul *adsorption* silika gel–air, meski ukuran fisik bejana padatnya lebih besar per kW dingin. Latihan: sebutkan mengapa *adsorption* memakai minimal dua bejana (*bed*) bergantian. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Kinetika transfer massa pori zeolit dibahas pada literatur Teknik Kimia.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan siklus bertenaga panas Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan *COP* mesin *adsorption* bersuhu rendah melampaui mesin absorpsi *double-effect*.</p>
  </details>
  <details>
  <summary><h3>F. Matriks perbandingan seluruh teknologi refrigerasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel keputusan ringkas lintas enam keluarga teknologi pendinginan dari Bab 3 sampai Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih keluarga teknologi terbaik untuk kasus kapasitas, suhu, dan sumber energi apa pun.</p>
  <h4>Poin bahasan</h4><p>VCR, kaskade/CO2, absorpsi, gas (Brayton), termoelektrik (Peltier), dan kalorik/adsorpsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi pembanding: penggerak utama, rentang COP tipikal, rentang suhu dingin, skala daya, dan keunggulan utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks ini sebagai langkah penyaringan pertama (*technology screening*) sebelum masuk ke perhitungan detail komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk beban $100\ \text{kW}$ pada $7^\circ\text{C}$ dengan listrik PLN normal, VCR tetap pemenang biaya dan efisiensi; namun bila pabrik memiliki panas buang uap $150^\circ\text{C}$ gratis, absorpsi *double-effect* patut dikaji. Latihan: pilih teknologi terbaik untuk kotak penyimpanan vaksin portabel $15\ \text{W}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan penilaian biaya modal vendor per wilayah.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh bab teknologi pendinginan sebelum fokus penuh ke pompa kalor di Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menghafal angka COP satu teknologi di luar konteks rentang suhu dan jenis sumber energinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Termodinamika Pompa Kalor: Pemanasan, Pengeringan, dan Pemanas Air</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik sudut pandang dari penyerapan kalor menjadi penyediaan kalor berguna ($Q_H$) secara efisien untuk pemanas air dan pengeringan.</p>
  <details>
  <summary><h3>A. Relasi fundamental COP_HP = COP_R + 1 dan keunggulan atas pemanas resistif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa setiap 1 kWh listrik di pompa kalor dapat menghasilkan $3\text{–}5\ \text{kWh}$ panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan konsumsi listrik dan biaya operasi pompa kalor dibanding pemanas elemen listrik langsung.</p>
  <h4>Poin bahasan</h4><p>Pemanas resistif ($\text{COP} = 1{,}0$ maksimum) vs pompa kalor ($\dot{Q}_H = \dot{Q}_L + \dot{W}_{\text{in}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan energi listrik relatif terhadap pemanas listrik: $1 - \frac{1}{\text{COP}_{\text{HP}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan biaya listrik yang dihemat selama setahun untuk menunjukkan bahwa panas lingkungan $\dot{Q}_L$ diperoleh gratis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa kalor pemanas air dengan $\text{COP}_{\text{HP}} = 4{,}0$ hanya memakai $25\%$ listrik dibanding pemanas listrik resistif (penghematan **$75\%$**!) untuk memasok jumlah panas air yang persis sama. Latihan: hitung penghematan kWh/hari untuk kebutuhan panas $100\ \text{kWh/hari}$ jika $\text{COP}_{\text{HP}} = 3{,}5$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terhadap boiler gas memerlukan perhitungan harga per kWh termal dan faktor emisi grid lokal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung definisi Bab 1B ke aplikasi pemanasan nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira pompa kalor 'menciptakan' energi dari ketiadaan ketika melihat $\text{COP}_{\text{HP}} = 4{,}0$.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan optimasi pompa kalor vs mesin pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa dalam pompa kalor, kerja kompresor ikut menjadi keluaran berguna $\dot{Q}_H$ sementara suhu sumber berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan efek efisiensi kompresor $\eta_C$ pada $\text{COP}_{\text{HP}}$ dibanding $\text{COP}_R$.</p>
  <h4>Poin bahasan</h4><p>Peran suhu sumber panas $T_L$ (stabil vs fluktuatif), posisi *subcooling* sebagai penambah kalor berguna, dan fungsi katup *four-way* reversibel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pompa kalor, sebagian rugi gesekan kompresor tetap keluar sebagai panas di kondensor, namun $\text{COP}_{\text{HP}}$ tetap turun bila $\eta_C$ memburuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pompa kalor berdasarkan baik suhu keluaran yang diminta $T_H$ maupun fluktuasi suhu sumber panas $T_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat suhu sumber air luar naik dari $20^\circ\text{C}$ ke $30^\circ\text{C}$ (iklim tropis!), rasio tekanan kompresor turun sehingga $\text{COP}_{\text{HP}}$ pemanas air melonjak secara dramatis — menjadikan iklim tropis sangat menguntungkan bagi pompa kalor! Latihan: sebutkan perbedaan peran *receiver* pada pompa kalor reversibel. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katup *reversing four-way* mekanis secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis Bab 5A dan Bab 9B pada mode pemanasan.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem pemanas air pompa kalor hanya cocok di negara empat musim yang dingin.</p>
  </details>
  <details>
  <summary><h3>C. Sumber kalor: udara (ASHP), tanah (GSHP), dan air (WSHP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kestabilan suhu sumber panas dan konsekuensinya terhadap COP serta biaya modal instalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis sumber kalor yang paling tepat sesuai ketersediaan lahan dan kestabilan suhu.</p>
  <h4>Poin bahasan</h4><p>*Air-Source* (ASHP), *Ground-Source* (GSHP/geothermal dangkal), dan *Water-Source* (WSHP, termasuk pemanfaatan panas buang kondensor).</p>
  <h4>Definisi &amp; notasi</h4><p>Kestabilan suhu tanah/air dangkal sepanjang tahun mempersempit rentang $\Delta T$ sehingga menghasilkan SCOP lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi *trade-off* biaya pengeboran sumur/pipa tanah GSHP terhadap penghematan listrik jangka panjang dibanding ASHP sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hotel atau gedung perkantoran di daerah tropis dapat memakai **WSHP** (*water-to-water*) yang menyerap panas buang menara pendingin AC ($30\text{–}35^\circ\text{C}$) untuk memanaskan air mandi tamu ($55^\circ\text{C}$) dengan COP sangat tinggi sambil meringankan beban AC! Latihan: sebutkan dua kendala instalasi GSHP di kawasan padat kota. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Detail pemodelan perpindahan kalor lubang bor vertikal tanah tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Beririsan positif dengan konsep panas bumi dangkal (lihat Buku 28 untuk pembangkit geothermal suhu tinggi).</p>
  <h4>Kesalahan umum</h4><p>Memilih pompa kalor udara berkapasitas besar tanpa memeriksa potensi penurunan suhu sumber pada malam hari/ketinggian pegunungan.</p>
  </details>
  <details>
  <summary><h3>D. Kinerja musiman (SCOP/HSPF) dan siklus pencairan es (defrosting)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa COP katalog pada satu titik uji jarang sama dengan efisiensi rata-rata tahunan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan SCOP terhadap beban parsial, suhu lingkungan berubah, dan rugi *defrosting*.</p>
  <h4>Poin bahasan</h4><p>*Seasonal Coefficient of Performance* (SCOP), *Heating Seasonal Performance Factor* (HSPF), dan penumpukan bunga es saat $T_e \lt 0^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat koil luar membeku (*frosting*), tahanan termal dan rugi aliran udara meningkat tajam sehingga memerlukan pembalikan siklus sementara (*reverse-cycle defrost*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data SCOP terukur lintas titik suhu alih-alih hanya membandingkan COP puncak di satu suhu hangat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di iklim pegunungan lembap bersuhu udara $2\text{–}5^\circ\text{C}$, koil luar ASHP sering turun di bawah $0^\circ\text{C}$ sehingga mengembunkan dan membekukan uap air; energi *defrosting* memangkas COP musiman efektif sekitar $5\text{–}15\%$. Latihan: sebutkan mengapa masalah *defrosting* hampir tidak terjadi di pesisir tropis. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Standar uji SCOP regional (EN 14825 / AHRI 210/240) hanya dirujuk sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan evaluasi kondisi ambien Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penghematan energi tahunan pemanas air di dataran tinggi memakai COP puncak pada suhu udara $30^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi industri tropis: pengeringan hasil pertanian dan air panas hotel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua peluang pemakaian pompa kalor bernilai ekonomi tinggi di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodelkan neraca ganda (*dual-effect*) pengering pompa kalor yang mendinginkan untuk dehumidifikasi sekaligus memanaskan.</p>
  <h4>Poin bahasan</h4><p>Pengering pompa kalor (*heat pump dryer*) sistem tertutup untuk kopi, kakao, rempah, ikan; serta pemanas air domestik/hotel/rumah sakit.</p>
  <h4>Definisi &amp; notasi</h4><p>Udara lembap didinginkan di evaporator (uap air mengembun keluar) lalu dipanaskan ulang oleh kondensor di dalam satu ruang kering tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung *Specific Moisture Extraction Rate* (SMER, $\text{kg air/kWh}$) untuk menilai efisiensi termodinamika pengering pompa kalor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengering pompa kalor mampu menjaga suhu pengeringan rendah ($40\text{–}55^\circ\text{C}$) yang menjaga aroma dan kualitas bahan pangan sekaligus memotong konsumsi energi hingga $50\text{–}60\%$ dibanding pengering listrik biasa. Latihan: sebutkan manfaat tambahan jika kedua sisi dingin dan panas pompa kalor dipakai bersamaan (*simultaneous heating & cooling*). (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva laju pengeringan massa internal bahan pangan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus terpadu pemilihan pompa kalor pemanas air di Bab 19D.</p>
  <h4>Kesalahan umum</h4><p>Membuang udara keluar evaporator dingin ke lingkungan luar pada pengering pompa kalor tanpa memanfaatkan panas pemulihan kondensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pompa Kalor Suhu Tinggi dan Integrasi Panas Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas jangkauan pompa kalor ke rentang proses industri ($80\text{–}160^\circ\text{C}$) sebagai jalur dekarbonisasi pengganti boiler gas dan uap ringan.</p>
  <details>
  <summary><h3>A. Rentang suhu industri dan arsitektur high-temperature heat pump (HTHP)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kebutuhan panas proses makanan–minuman, tekstil, kertas, dan kimia ringan yang berada di bawah $160^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi batas teknis utama yang membedakan HTHP dari pompa kalor air mandi biasa.</p>
  <h4>Poin bahasan</h4><p>Suhu sumber panas buang ($30\text{–}80^\circ\text{C}$), suhu pasokan ($80\text{–}160^\circ\text{C}$), dan stabilitas termal oli/refrigeran.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memanfaatkan panas buang $60^\circ\text{C}$ untuk menghasilkan proses $120^\circ\text{C}$ ($\Delta T = 60\ \text{K}$), $\text{COP}_{\text{HP,Carnot}} = 393{,}15/60 = 6{,}55$ (aktual $\approx 2{,}8\text{–}3{,}8$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dahulu apakah ada panas buang pabrik yang stabil dan cukup dekat agar *temperature lift* tidak melampaui $60\text{–}70\ \text{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: industri pasteurisasi susu ($75\text{–}90^\circ\text{C}$) dan pencucian botol industri minuman merupakan kandidat HTHP terbaik karena tersedia aliran panas buang pendinginan secara serentak. Latihan: hitung $\text{COP}_{\text{HP,Carnot}}$ jika sumber $50^\circ\text{C}$ dan target $110^\circ\text{C}$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tungku peleburan logam atau semen bersuhu di atas $200^\circ\text{C}$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan batas Carnot Bab 2B pada skala industri menengah.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengangkat suhu dari udara luar dingin ($20^\circ\text{C}$) langsung ke uap $150^\circ\text{C}$ dalam satu tahap pompa kalor.</p>
  </details>
  <details>
  <summary><h3>B. Pilihan refrigeran suhu tinggi: R-1233zd(E), R-245fa, R-600, dan R-718</h3></summary>
  <p><strong>Catatan:</strong> Memilih fluida kerja yang memiliki suhu kritis cukup tinggi ($T_{\text{crit}} \gt 150^\circ\text{C}$) sehingga kondensasi tetap subkritikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan tekanan operasi, GWP, dan kelas keselamatan kandidat refrigeran HTHP.</p>
  <h4>Poin bahasan</h4><p>`R-1233zd(E)` ($T_{\text{crit}} = 166^\circ\text{C}$, GWP $1$, `A1`), `R-245fa` ($154^\circ\text{C}$, GWP $858$, sedang diganti), `R-600` (butana, $152^\circ\text{C}$, `A3`), dan `R-718` (uap air, $374^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat utama fluida HTHP: $T_{\text{crit}} \gt T_{\text{cond}} + 20\ ^\circ\text{C}$ agar panas laten kondensasi tetap besar dan tekanan moderat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kompatibilitas material elastomer dan kestabilan oli kompresor terhadap fluida pilihan pada suhu di atas $120^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `R-134a` tidak dapat dipakai untuk menghasilkan uap $110^\circ\text{C}$ karena titik kritisnya hanya $101^\circ\text{C}$; sebaliknya `R-245fa` dan pengganti rendah-GWP `R-1233zd(E)` beroperasi nyaman di bawah titik kritisnya dengan tekanan kondensor moderat. Latihan: sebutkan alasan butana (`R-600`) memerlukan aturan keselamatan ketat di ruang pabrik. (Sumber: [S-4] NIST REFPROP 10.0, 2018).</p>
  <h4>Batas Cakupan</h4><p>Data tekanan jenuh R-245fa tersedia hingga $60^\circ\text{C}$ di tabel Bab 7; untuk di atas $100^\circ\text{C}$ wajib memakai NIST REFPROP 10.0.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kriteria pemilihan fluida Bab 7A dan isu lingkungan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai R-410A atau R-134a untuk pompa kalor pasokan $120^\circ\text{C}$ tanpa mengecek suhu kritisnya.</p>
  </details>
  <details>
  <summary><h3>C. Pompa kalor penghasil uap (SGHP) dan Mechanical Vapor Recompression (MVR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep mengompresi langsung uap air bekas proses untuk menaikkan suhu jenuhnya tanpa refrigeran perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan siklus tertutup HTHP dari siklus terbuka MVR (*mechanical vapor recompression*).</p>
  <h4>Poin bahasan</h4><p>MVR (uap air langsung dikompresi, tanpa $\Delta T$ kondensor refrigeran) vs SGHP (pompa kalor tertutup memanaskan *flash vessel*).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena tidak ada penukar kalor antara refrigeran dan uap, MVR kerap mencapai COP efektif sangat tinggi ($4\text{–}8$) pada $\Delta T$ kecil ($10\text{–}25\ \text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih MVR bila proses menghasilkan uap air bersih dalam jumlah besar pada tekanan mendekati atmosfer (seperti evaporator konsentrasi susu/gula).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam industri pengolahan susu atau garam, uap yang keluar dari evaporator pada $100^\circ\text{C}$ ($1\ \text{bar}$) dikompresi sedikit menjadi $1{,}8\ \text{bar}$ ($117^\circ\text{C}$) lalu dipakai ulang memanaskan evaporator yang sama — menghemat $> 80\%$ energi boiler! Latihan: sebutkan kendala utama ukuran volumetrik kompresor uap MVR. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Pengendalian *desuperheating* injeksi kondensat pada MVR hanya dicatat sebagai prosedur dasar.</p>
  <h4>Keterkaitan</h4><p>Mengikat konsep kompresi uap air dengan pompa kalor suhu tinggi.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa kalor refrigeran tertutup yang mahal ketika uap proses sebenarnya dapat dikompresi langsung dengan MVR.</p>
  </details>
  <details>
  <summary><h3>D. Dampak dekarbonisasi: emisi HTHP vs boiler fosil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ambang intensitas karbon jaringan listrik agar penggantian boiler gas/batubara oleh HTHP benar-benar menurunkan emisi $\text{CO}_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor emisi per kWh termal: $EF_{\text{HP}} = EF_{\text{grid}} / \text{COP}_{\text{HP}}$.</p>
  <h4>Poin bahasan</h4><p>Intensitas karbon listrik grid ($\text{g CO}_2/\text{kWh}_e$), efisiensi boiler fosil ($\eta_b \approx 85\text{–}90\%$), dan titik impas emisi.</p>
  <h4>Definisi &amp; notasi</h4><p>HTHP lebih bersih daripada boiler gas ($\approx 220\ \text{g CO}_2/\text{kWh}_{\text{th}}$) jika $\frac{EF_{\text{grid}}}{\text{COP}_{\text{HP}}} \lt \frac{EF_{\text{fuel}}}{\eta_b}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan nilai intensitas karbon jaringan listrik negara/wilayah aktual dan efisiensi boiler eksisting untuk uji kejujuran emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan boiler gas ber-emisi $225\ \text{g CO}_2/\text{kWh}_{\text{th}}$ dan HTHP ber-COP $3{,}0$, listrik grid harus memiliki emisi di bawah $675\ \text{g CO}_2/\text{kWh}_e$ agar HTHP langsung menurunkan emisi — dan akan terus makin bersih seiring pertumbuhan EBT di jaringan! Latihan: hitung emisi HTHP bila grid mencapai $300\ \text{g CO}_2/\text{kWh}_e$ dan $\text{COP} = 3{,}5$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Analisis pajak karbon dan bauran pembangkitan nasional dirujuk ke rumpun Energi Terbarukan (Buku 35).</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan evaluasi emisi tidak langsung TEWI pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pompa kalor otomatis menghasilkan nol emisi karbon tanpa memeriksa sumber listrik jaringannya.</p>
  </details>
  <details>
  <summary><h3>E. Syarat keekonomian spark spread (rasio harga listrik terhadap gas)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ambang batas perbandingan harga energi agar HTHP lebih murah dioperasikan daripada boiler gas alam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan pertidaksamaan $\text{COP}_{\text{HP}} \gt \frac{\text{Harga Listrik}}{\text{Harga Gas}} \cdot \eta_b$ untuk uji kelayakan cepat.</p>
  <h4>Poin bahasan</h4><p>*Spark spread* (rasio harga $/\text{kWh}_e$ terhadap $/\text{kWh}_{\text{gas}}$) dan efisiensi boiler $\eta_b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik impas biaya bahan bakar: $\text{COP}_{\text{impas}} = \frac{p_e}{p_g} \cdot \eta_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio harga energi industri lokal terlebih dahulu sebelum mempresentasikan penghematan OPEX kepada manajemen pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika harga listrik industri adalah $2{,}5$ kali harga gas per kWh dan efisiensi boiler $0{,}88$, maka HTHP hanya perlu mencapai $\text{COP}_{\text{HP}} \gt 2{,}20$ agar biaya operasinya lebih murah dari boiler gas! Latihan: hitung $\text{COP}_{\text{impas}}$ bila rasio harga listrik/gas adalah $3{,}5$ dan $\eta_b = 0{,}85$. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan *CAPEX* dan biaya pemeliharaan dalam rumus titik impas OPEX sederhana ini.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek rekayasa dan keekonomian praktis pompa kalor industri.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga per kWh listrik vs per kWh gas secara mentah tanpa membagi harga listrik dengan COP pompa kalor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Analisis Hukum II dan Eksergi pada Siklus Refrigerasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani Buku 62 (Entropi) dan Buku 70 (Eksergi) dengan memetakan secara tepat komponen mana yang paling banyak menghancurkan kualitas energi pada siklus VCR.</p>
  <details>
  <summary><h3>A. Laju bangkitan entropi (Ṡ_gen) per komponen siklus VCR</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan neraca entropi volume atur pada keempat komponen untuk mengukur ketidakmbalikan proses secara lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\dot{S}_{\text{gen}}$ untuk kompresor, kondensor, katup ekspansi, dan evaporator.</p>
  <h4>Poin bahasan</h4><p>Neraca entropi tunak: $\dot{S}_{\text{gen}} = \dot{m}(s_{\text{out}} - s_{\text{in}}) - \sum \frac{\dot{Q}_k}{T_k} \ge 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup ekspansi adiabatik: $\dot{S}_{\text{gen,ev}} = \dot{m}(s_4 - s_3)$; kompresor adiabatik: $\dot{S}_{\text{gen,C}} = \dot{m}(s_{2a} - s_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh suhu batas $T_k$ dinyatakan dalam Kelvin (reservoir $T_H$ di kondensor dan $T_L$ di evaporator).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu komponen menghasilkan angka $\dot{S}_{\text{gen}} \lt 0$, dipastikan terjadi kekeliruan tanda perpindahan kalor atau pembacaan tabel entropi karena melanggar Hukum II Termodinamika. Latihan: tuliskan ekspresi $\dot{S}_{\text{gen}}$ untuk kondensor yang membuang $\dot{Q}_H$ ke lingkungan bersuhu $T_0$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Penurunan teoretis prinsip kenaikan entropi dirujuk kembali ke Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi teorema Gouy–Stodola di Subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu permukaan pipa dalam Celsius ke penyebut $\dot{Q}_k / T_k$.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Gouy–Stodola dan destruksi eksergi (Ẋ_d = T_0 · Ṡ_gen)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi laju bangkitan entropi menjadi daya kerja berguna yang terbuang percuma (kW).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\dot{X}_d$ setiap alat pada suhu lingkungan mati (*dead state*) $T_0$.</p>
  <h4>Poin bahasan</h4><p>Suhu acuan lingkungan $T_0$ (K), destruksi eksergi $\dot{X}_d$ (kW), dan kekekalan eksergi siklus tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{X}_{d,i} = T_0 \dot{S}_{\text{gen},i}$ (kW); total daya masuk: $\dot{W}_{\text{in}} = \dot{X}_{\text{produk}} + \sum \dot{X}_{d,i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa jumlah seluruh $\dot{X}_{d,i}$ ditambah eksergi refrigerasi berguna tepat sama dengan daya listrik masuk kompresor $\dot{W}_{\text{in}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lingkungan $T_0 = 303{,}15\ \text{K}$ ($30^\circ\text{C}$), laju bangkitan entropi kompresor $s_{\text{gen}} = 0{,}015\ \text{kJ/kg}\cdot\text{K}$ dengan $\dot{m} = 0{,}0703\ \text{kg/s}$ menghancurkan eksergi sebesar $\dot{X}_{d,C} = 303{,}15 \times 0{,}015 \times 0{,}0703 = 0{,}320\ \text{kW}$. Latihan: hitung persennya terhadap daya kompresor $2{,}23\ \text{kW}$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konsep penuh eksergi kimia dan fisika dibahas tersendiri di Buku 70.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung kerugian termodinamika menjadi satuan kW listrik yang mudah dipahami.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai $\dot{X}_d$ tidak bergantung pada pilihan suhu lingkungan mati $T_0$.</p>
  </details>
  <details>
  <summary><h3>C. Peringkat destruksi eksergi komponen dan prioritas perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan komponen mana yang layak diberi anggaran desain lebih besar untuk menaikkan COP paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurutkan persentase kontribusi destruksi eksergi tipikal keempat komponen utama VCR.</p>
  <h4>Poin bahasan</h4><p>Kompresor (paling besar akibat $\eta_C$), kondensor & evaporator (akibat $\Delta T$ eksternal), serta katup ekspansi (akibat *throttling*).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan lazim VCR komersial: **kompresor ($30\text{–}45\%$)**, **kondensor ($20\text{–}30\%$)**, **katup ekspansi ($15\text{–}25\%$)**, **evaporator ($10\text{–}20\%$)**.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan anggaran perbaikan pada komponen yang menyumbang porsi $\dot{X}_d$ terbesar (misal menaikkan $\eta_C$ kompresor atau luas permukaan kondensor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena katup ekspansi pada R-134a tidak menghasilkan kerja tetapi menghancurkan sekitar $15\text{–}25\%$ eksergi, menggantinya dengan *ejector* lebih relevan pada sistem bertekanan tinggi seperti CO2 daripada unit kulkas rumah tangga kecil. Latihan: sebutkan dampak memperkecil $\Delta T$ kondensor dari $12\ ^\circ\text{C}$ ke $6\ ^\circ\text{C}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Urutan peringkat dapat berubah drastis pada siklus suhu sangat rendah atau CO2 transkritikal.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan prioritas rekayasa pada desain Bab 6 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan biaya besar mengganti katup ekspansi isentalpik dengan ekspander mahal pada unit kecil sementara efisiensi kompresornya masih $60\%$.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Hukum II (efisiensi eksergetik η_II)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat kinerja sistem nyata terhadap batas terbaik yang diizinkan Hukum II Termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\eta_{\text{II}}$ dari rasio $\text{COP}$ aktual terhadap $\text{COP}_{\text{Carnot}}$.</p>
  <h4>Poin bahasan</h4><p>Definisi efisiensi eksergetik: $\eta_{\text{II}} = \frac{\dot{X}_{\text{produk}}}{\dot{W}_{\text{in}}} = \frac{\text{COP}_{R,\text{act}}}{\text{COP}_{R,\text{Carnot}}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{II}} = 1 - \frac{\sum \dot{X}_{d,i}}{\dot{W}_{\text{in}}}$, selalu bernilai antara $0$ dan $1$ ($0\text{–}100\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\eta_{\text{II}}$ ketika membandingkan mutu desain dua mesin pendingin yang bekerja pada suhu reservoir berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller $0/40^\circ\text{C}$ dengan $\text{COP}_R = 4{,}48$ ($\text{Carnot } 6{,}83$) memiliki $\eta_{\text{II}} = 65{,}6\%$ — jauh lebih baik secara rekayasa daripada kulkas $-20/40^\circ\text{C}$ dengan $\text{COP}_R = 2{,}0$ ($\text{Carnot } 4{,}22$, $\eta_{\text{II}} = 47{,}4\%$). Latihan: hitung $\eta_{\text{II}}$ untuk siklus absorpsi $\text{COP} = 0{,}75$ vs batas $2{,}09$. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis COP langsung saat menghitung tagihan listrik bulanan.</p>
  <h4>Keterkaitan</h4><p>Menutup metrik perbandingan kualitas sistem dari Bab 2B dan Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka COP mentah dua mesin pada suhu evaporasi berbeda lalu menyimpulkan mesin bersuhu lebih hangat 'jauh lebih bagus desainnya'.</p>
  </details>
  <details>
  <summary><h3>E. Peluang pemulihan kerja ekspansi: ekspander vs ejector</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan termodinamika teoretis mengganti katup isentalpik dengan turbin/ekspander atau *ejector*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan $q_L$ dan penurunan kerja bersih $w_{\text{net,in}}$ saat proses 3→4 diganti ekspansi isentropik.</p>
  <h4>Poin bahasan</h4><p>Ekspansi isentropik ($s_4 = s_3$, $h_{4s} \lt h_3$), kerja pulihan $w_T = h_3 - h_{4s}$, dan perbandingan praktis *ejector*.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggantian *throttling* oleh ekspander mengurangi $\dot{X}_d$ katup menjadi mendekati nol sekaligus memperpanjang segmen $q_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Timbang biaya mekanis, perawatan segel, dan kompleksitas kontrol ekspander terhadap nilai energi yang pulih per tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem R-134a $0/40^\circ\text{C}$, kehilangan potensi kerja akibat *throttling* hanya sekitar $3\text{–}4\ \text{kJ/kg}$, sehingga ekspander jarang ekonomis; sebaliknya pada CO2 transkritikal ($\Delta P \approx 65\ \text{bar}$), *ejector* jauh lebih menarik secara finansial. Latihan: sebutkan alasan *ejector* tidak memiliki poros yang perlu dirapatkan. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Rincian geometri *nozzle–diffuser ejector* berada di bidang Mekanika Fluida Kompresibel.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali bahasan Carnot Bab 2D dan CO2 Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pemasangan ekspander mampu menggandakan COP pada semua jenis refrigeran bertekanan rendah.</p>
  </details>
  <details>
  <summary><h3>F. Contoh audit eksergi lengkap VCR R-134a (10 kW)</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan verifikasi neraca eksergi global untuk satu kasus acuan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa konsistensi antara daya masuk kompresor, eksergi pendinginan, dan jumlah total destruksi eksergi.</p>
  <h4>Poin bahasan</h4><p>Kasus acuan R-134a $0^\circ\text{C}/40^\circ\text{C}$ ($\dot{Q}_L = 10\ \text{kW}$, $\eta_C = 0{,}80$, $\dot{W}_a = 2{,}23\ \text{kW}$), $T_L = 0^\circ\text{C}$, $T_0 = T_H = 30^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksergi berguna pendinginan: $\dot{X}_{Q_L} = \dot{Q}_L \left(\frac{T_0}{T_L} - 1\right) = 10 \left(\frac{303{,}15}{273{,}15} - 1\right) = 1{,}10\ \text{kW}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan $\dot{X}_{Q_L}$ dari $\dot{W}_a$ untuk menemukan total eksergi yang hancur di seluruh siklus, lalu cocokkan dengan penjumlahan $\sum \dot{X}_{d,i}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\dot{W}_a = 2{,}23\ \text{kW}$ dan $\dot{X}_{Q_L} = 1{,}10\ \text{kW}$, total destruksi eksergi siklus adalah **$1{,}13\ \text{kW}$** ($50{,}7\%$ daya listrik masuk terbuang sebagai irreversibilitas di kompresor, kondensor, katup, dan evaporator). Latihan: hitung efisiensi eksergetik siklus terhadap lingkungan $30^\circ\text{C}$. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Pada kasus ini $\Delta T$ eksternal ikut termasuk di dalam destruksi total sehingga angkanya lebih besar daripada destruksi internal semata.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis kuantitatif tertinggi sebelum bab penutup Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan suhu ruang dingin $T_L$ dari suhu evaporasi fluida $T_e$ saat menghitung eksergi berguna $\dot{X}_{Q_L}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Rekayasa, Verifikasi Hitungan, dan Studi Kasus Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa audit siklus, matriks batas validitas model, studi kasus pompa kalor tropis, serta posisi Buku 68 di dalam kurikulum.</p>
  <details>
  <summary><h3>A. Daftar periksa audit satuan, basis tabel, dan neraca energi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lima kesalahan perhitungan paling sering terjadi dalam laporan analisis siklus refrigerasi dan pompa kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan verifikasi cepat atas hasil perhitungan sendiri maupun spreadsheet pihak lain.</p>
  <h4>Poin bahasan</h4><p>Konsistensi basis entalpi (IIR/ASHRAE), suhu Kelvin vs Celsius, tekanan absolut vs *gauge*, $\text{COP} \lt \text{COP}_{\text{Carnot}}$, dan $q_L + w = q_H$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi wajib: $1\ \text{TR} = 3{,}517\ \text{kW}$; $1\ \text{bar} = 100\ \text{kPa}$; $T(\text{K}) = t(^\circ\text{C}) + 273{,}15$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kelima cek audit tersebut secara berurutan setiap kali menyelesaikan satu desain siklus baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah laporan menyebut $\text{COP}_R = 6{,}2$ untuk R-134a pada $-10^\circ\text{C}/40^\circ\text{C}$ ($\text{COP}_{\text{Carnot}} = 263{,}15/50 = 5{,}26$), dipastikan terdapat galat tabel atau asumsi salah. Latihan: audit pernyataan 'rasio tekanan $= 10/2 = 5$' bila kedua angka berasal dari *manifold gauge*. (Sumber: [S-1] Çengel dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi perangkat lunak REFPROP/EES resmi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh disiplin perhitungan dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil simulasi tanpa memeriksa satuan dasar dan batas Carnot.</p>
  </details>
  <details>
  <summary><h3>B. Matriks batas validitas seluruh model siklus di Buku 68</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi gugur utama untuk setiap pendekatan teoretis yang digunakan sepanjang buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan minimal satu keterbatasan dan model pengganti bagi tiap metode analisis inti.</p>
  <h4>Poin bahasan</h4><p>Carnot terbalik (tanpa $\Delta T$), VCR ideal ($\eta_C=1$, tanpa $\Delta P$), $P_{m,\text{opt}}=\sqrt{P_L P_H}$, korelasi gas cooler CO2, dan $\text{COP}_{\text{abs,max}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika asumsi utama dilanggar (misal suhu mendekati kritis atau $\Delta P$ pipa panjang), beralih ke model aktual dan data properti NIST REFPROP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan daftar asumsi di samping setiap hasil perhitungan COP atau laju aliran massa pada laporan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aturan praktis $P_m = \sqrt{P_L P_H}$ berlaku baik pada kompresi dua tahap murni, tetapi bergeser ketika terdapat beban evaporator menengah besar seperti pada rak supermarket Bab 12C. Latihan: sebutkan syarat gugurnya model gas ideal udara di Bab 14. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Simulasi transien dinamika penyalaan/pemadaman kompresor berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyatukan batasan yang tersebar dari Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\text{COP}_R$ satu tingkat ideal untuk menilai biaya listrik nyata tahunan.</p>
  </details>
  <details>
  <summary><h3>C. Alur kerja perancangan siklus dari beban termal ke pemilihan komponen</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan tujuh langkah sistematis bagi insinyur termal pemula maupun mahasiswa teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun kerangka laporan analisis refrigerasi atau pompa kalor yang runtut dan siap diaudit.</p>
  <h4>Poin bahasan</h4><p>Langkah: target $\dot{Q}$ & suhu $(T_L, T_H)$ $\to$ pilih $T_e, T_c$ ($\Delta T$) $\to$ pilih fluida (GWP/safety) $\to$ plot $P\text{-}h$ $\to$ hitung $\dot{m}, \dot{W}, \text{COP}$ $\to$ cek $r_p$ & $T_{2a}$ $\to$ audit eksergi/TEWI.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan awal pada suhu evaporasi dan jenis refrigeran menentukan seluruh ukuran kompresor dan biaya operasi jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta alur ini sebagai kerangka proyek akhir maupun studi kelayakan sistem pendingin/pemanas industri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika di langkah 6 ternyata $r_p = 11$ dan $T_{2a} = 135^\circ\text{C}$, alur segera berputar kembali ke langkah 4 untuk mengganti konfigurasi satu tingkat menjadi dua tingkat atau kaskade (Bab 10). Latihan: petakan nomor bab yang menangani tiap langkah. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengadaan vendor atau konstruksi sipil ruang mesin.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai sintesis menyeluruh struktur Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Memilih tipe kompresor terlebih dahulu sebelum menghitung rasio tekanan dan suhu evaporasi aktual.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus terpadu: pompa kalor pemanas air hotel tropis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh teori buku ke satu kasus nyata penyediaan air panas $55^\circ\text{C}$ untuk hotel di iklim tropis Indonesia ($T_{\text{amb}} = 30^\circ\text{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan secara kuantitatif opsi pemanas resistif, ASHP R-290/R-134a, dan CO2 *gas cooler*.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan air panas $12.000\ \text{L/hari}$ ($25^\circ\text{C} \to 55^\circ\text{C}$), kalor harian $Q_H = 12.000 \times 4{,}18 \times 30 / 3600 = 418\ \text{kWh}_{\text{th}}/\text{hari}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan pemanas resistif ($\text{COP}=1$): $418\ \text{kWh}_e/\text{hari}$. Dengan pompa kalor ($\text{COP}_{\text{HP}}=4{,}0$): hanya $104{,}5\ \text{kWh}_e/\text{hari}$ (hemat $313{,}5\ \text{kWh}_e/\text{hari}$!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi perbandingan teknis dengan tinjauan regulasi **Perpres No. 129 Tahun 2022** (hindari refrigeran HFC tinggi-GWP) dan batas muatan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kapasitas harian $418\ \text{kWh}_{\text{th}}$, pompa kalor menghemat lebih dari $114.000\ \text{kWh}$ listrik per tahun dibanding pemanas resistif — sekaligus pilihan refrigeran R-290 (`A3`, muatan terbatas), R-1234yf/R-32 (`A2L`), atau CO2 (`A1`) memastikan kepatuhan lingkungan jangka panjang. Latihan: hitung kapasitas daya pemanas rata-rata bila sistem beroperasi $10\ \text{jam/hari}$. (Sumber: [S-6] Perpres No. 129/2022).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan harga spesifik unit merek tertentu atau struktur tarif PLN per golongan pelanggan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1, Bab 8D, Bab 11E, dan Bab 16 menjadi satu studi keputusan lengkap.</p>
  <h4>Kesalahan umum</h4><p>Merancang pemanas air hotel skala besar hanya berdasarkan harga beli unit termurah tanpa membandingkan biaya listrik 10 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 68 terhadap Buku 49–60 dan Buku 61–72</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas antar-buku dalam cabang Konversi Energi dan Termofluida agar tidak terjadi pengulangan materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merujuk pembaca ke buku tetangga yang tepat untuk topik HVAC, pembakaran, atau eksergi lanjutan.</p>
  <h4>Poin bahasan</h4><p>Buku 61–62 (Hukum I–II), Buku 63 (zat murni), Buku 65 (aliran tunak), Buku 66–67 (Brayton & Rankine), Buku 69 (pembakaran), Buku 70 (eksergi), Buku 49–60 (HVAC/tata udara).</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 68 fokus ketat pada termodinamika siklus pendinginan dan pompa kalor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rujukan silang antar-buku alih-alih menyalin ulang bab penurunan sifat gas ideal atau perhitungan beban panas bangunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mendalami *cooling load* ruangan kantor, psikrometrik udara lembap, atau *ducting*, rujuk rumpun *Refrigerasi dan Tata Udara* (Buku 49–60); untuk teori eksergi umum di luar siklus refrigerasi, rujuk Buku 70 (*Eksergi: Kualitas Energi yang Sebenarnya*). Latihan: sebutkan buku rujukan untuk siklus turbin gas. (Sumber: [S-2] Moran dkk., 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan kurikulum universitas tertentu.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan `Batas Cakupan` tingkat buku pada bagian pembuka.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan bab panjang psikrometrik atau saluran udara ke dalam buku inti termodinamika siklus.</p>
  </details>
  <details>
  <summary><h3>F. Penutup: pertanyaan terbuka riset refrigeran rendah-GWP tropis</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan merumuskan tantangan rekayasa terbuka bagi pengembangan sistem pendingin dan pompa kalor di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan tiga topik riset terapan bernilai tinggi di iklim panas dan lembap.</p>
  <h4>Poin bahasan</h4><p>Optimasi *ejector* CO2 di suhu $35\text{–}40^\circ\text{C}$, sistem pengering pompa kalor hasil tani tropis, refrigeran HFO campuran non-flammable baru, dan pendingin kalorik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan pendinginan di negara tropis berkembang diperkirakan terus melonjak seiring urbanisasi dan rantai dingin pangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadikan pertanyaan terbuka ini sebagai pemantik topik tugas akhir, tesis, atau riset laboratorium teknik mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian eksperimental perbandingan COP dan suhu buang kompresor antara R-32, R-454B, dan R-290 pada suhu kondensasi tropis ($45\text{–}50^\circ\text{C}$) merupakan riset terapan yang langsung relevan bagi transisi industri Indonesia pasca-Perpres 129/2022. Latihan: rancang satu hipotesis uji untuk meningkatkan kinerja pompa kalor pengering kopi skala UKM. (Sumber: [S-3] ASHRAE, 2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan klaim hasil eksperimen baru yang belum terpublikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Buku 68 secara utuh dan berorientasi masa depan.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil optimasi refrigeran dari iklim dingin subtropis otomatis berlaku optimal pada kelembapan dan suhu tropis Indonesia.</p>
  </details>
</details>

<h2>Daftar Sumber Primer &amp; Rujukan Utama</h2>
<ul>
  <li><strong>[S-1]</strong> Çengel, Y. A., Boles, M. A., & Kanoğlu, M. (2024). <em>Thermodynamics: An Engineering Approach</em> (edisi ke-10). McGraw-Hill Education. ISBN-13: 978-1-266-15211-5 / 978-1-266-66448-9. <a href="https://www.mheducation.com/highered/product/thermodynamics-an-engineering-approach-cengel.html">McGraw-Hill</a></li>
  <li><strong>[S-2]</strong> Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (edisi ke-9). John Wiley &amp; Sons. ISBN-13: 978-1-119-39138-8. <a href="https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-engineering-thermodynamics-9th-edition-p-9781119391388">Wiley</a></li>
  <li><strong>[S-3]</strong> ASHRAE. (2025). <em>2025 ASHRAE Handbook — Fundamentals</em> (SI Edition). American Society of Heating, Refrigerating and Air-Conditioning Engineers. ISBN-13: 978-1-964173-11-5. <a href="https://www.ashrae.org">ASHRAE</a></li>
  <li><strong>[S-4]</strong> Lemmon, E. W., Bell, I. H., Huber, M. L., &amp; McLinden, M. O. (2018). <em>NIST Standard Reference Database 23: Reference Fluid Thermodynamic and Transport Properties — REFPROP, Version 10.0</em>. National Institute of Standards and Technology. DOI: 10.18434/T4/1502528. <a href="https://www.nist.gov/srd/refprop">NIST</a></li>
  <li><strong>[S-5]</strong> ASHRAE / UNEP Ozone Secretariat. (2018–2026). <em>ANSI/ASHRAE Standard 34 — Designation and Safety Classification of Refrigerants</em> (kelompok A1, A2L, A3, B2L dan GWP-100). <a href="https://ozone.unep.org/system/files/documents/UPDATED-Factsheet_ASHRAE_English_20180625_printer-11X17.pdf">UNEP/ASHRAE Factsheet</a></li>
  <li><strong>[S-6]</strong> Pemerintah Republik Indonesia. (2022). <em>Peraturan Presiden RI Nomor 129 Tahun 2022 tentang Pengesahan Amendment to the Montreal Protocol on Substances that Deplete the Ozone Layer, Kigali, 2016</em> (berlaku 1 November 2022; LN.2022/No.213). <a href="https://peraturan.bpk.go.id/Details/230496/perpres-no-129-tahun-2022">JDIH BPK</a></li>
  <li><strong>[S-7]</strong> Tabel Sifat Jenuh Refrigeran (basis IIR: $h_f = 200{,}00\ \text{kJ/kg}$ pada $0^\circ\text{C}$) untuk R-134a, R-22, R-290, R-1234yf, R-1234ze, dan R-245fa. <a href="https://www.dryertech.cn/en/data-refrigerants.html">DryerTech Data</a></li>
</ul>
