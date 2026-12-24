<h1>Blueprint Buku 49: Siklus yang Mendinginkan: Refrigerasi Kompresi Uap</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas siklus refrigerasi kompresi uap sederhana dan modifikasi lanjutan: empat komponen utama (evaporator, kompresor, kondensor, katup ekspansi), diagram T-s dan p-h sebagai peta analisis keadaan, perhitungan efek refrigerasi, kerja kompresor, dan COP, sistem kaskade dan kompresi bertingkat dengan intercooling, multi-evaporator, pengendalian superheat dan subcooling, dasar pemilihan komponen, serta diagnosis gangguan operasional umum. Buku ini tidak membahas kimia lingkungan refrigeran dan regulasi ODP/GWP/F-gas (dibahas khusus di Blueprint Buku 50), psikrometrika dan beban pendinginan ruang tata udara secara rinci, perancangan CFD sudu kompresor sentrifugal, maupun sistem refrigerasi absorpsi.</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>Cengel, Y. A., Boles, M. A., & Kanoglu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (ed. ke-9). McGraw-Hill Education. ISBN 978-1-259-82267-4. (Rujukan utama Bab 11 tentang siklus refrigerasi kompresi uap, COP, kaskade, dan bertingkat).</li>
  <li>Stoecker, W. F., & Jones, J. W. (1982). <em>Refrigeration and Air Conditioning</em> (ed. ke-2). McGraw-Hill. ISBN 978-0-07-061619-6. (Rujukan komponen kompresor, evaporator, kondensor, dan pipa sistem refrigerasi).</li>
  <li>ASHRAE. (2021). <em>ASHRAE Handbook: Fundamentals</em>. American Society of Heating, Refrigerating and Air-Conditioning Engineers. ISBN 978-1-947192-92-8. (Rujukan tabel sifat refrigeran dan standar kinerja praktis).</li>
</ol>

<h2>Daftar Bab Buku 49</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Refrigerasi dan Siklus Carnot Terbalik</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Konsep Dasar Refrigerasi dan Siklus Carnot Terbalik: Menjelaskan bagaimana sistem refrigerasi memindahkan kalor secara kontinu dari ruang bertemperatur rendah ke lingkungan bertemperatur lebih tinggi dengan bantuan kerja mekanik hingga Menjelaskan urutan pembahasan dari siklus ideal, diagram p-h, empat komponen inti, modifikasi bertingkat, hingga perawatan praktis.</p>
<details>
<summary><h3>A. Pengertian Refrigerasi dan Arah Aliran Kalor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Menjelaskan bagaimana sistem refrigerasi memindahkan kalor secara kontinu dari ruang bertemperatur rendah ke lingkungan bertemperatur lebih tinggi dengan bantuan kerja mekanik. Batas: Hanya membahas neraca energi makro tanpa rincian komponen pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana sistem refrigerasi memindahkan kalor secara kontinu dari ruang bertemperatur rendah ke lingkungan bertemperatur lebih tinggi dengan bantuan kerja mekanik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep perpindahan kalor melawan gradien suhu menurut hukum kedua termodinamika.</li>
    <li>Perbedaan fungsi kulkas/refrigerator ($Q_L$) dan pompa kalor ($Q_H$).</li>
    <li>Contoh aplikasi: rantai dingin pangan, pendinginan ruangan, dan proses industri.</li>
    <li>Definisi satu ton refrigerasi ($1\text{ TR} \approx 3{,}517\text{ kW}$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju penyerapan kalor dari ruang dingin disebut kapasitas pendinginan ($\dot{Q}_L$, kW atau TR), sedangkan kalor yang dibuang ke lingkungan disebut laju penolakan kalor ($\dot{Q}_H$, kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca energi keadaan tunak: $$\dot{Q}_H = \dot{Q}_L + \dot{W}_{\text{in}}$$ dengan $1\text{ TR} = 3{,}517\text{ kW} = 12\,000\text{ Btu/jam}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>chiller</em> menyerap kalor $\dot{Q}_L = 35{,}17\text{ kW}$ ($10\text{ TR}$) dengan daya kompresor $\dot{W}_{\text{in}} = 10\text{ kW}$, sehingga kalor yang dibuang kondensor adalah $\dot{Q}_H = 35{,}17 + 10 = 45{,}17\text{ kW}$. Latihan: berapa $\dot{Q}_H$ jika kapasitas $5\text{ TR}$ dan $\dot{W}_{\text{in}} = 4{,}5\text{ kW}$? Jawaban: $22{,}09\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas neraca energi makro tanpa rincian komponen pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi definisi COP pada Subbab 1.B. [Rujukan: Cengel dkk. (2019), Bab 11.1]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mesin refrigerasi membuang kalor sama besar dengan yang diserap saja, padahal daya listrik kompresor ikut terbuang sebagai kalor di kondensor.</p>
</details>
<details>
<summary><h3>B. Koefisien Kinerja (COP) dan Rasio Efisiensi Energi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Mendefinisikan parameter kinerja sistem refrigerasi (COP, EER, SEER) serta menjelaskan mengapa nilainya dapat melebihi 1. Batas: Tidak membahas prosedur pengujian musiman SEER/CSPF laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan parameter kinerja sistem refrigerasi (COP, EER, SEER) serta menjelaskan mengapa nilainya dapat melebihi 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\text{COP}_R = \dot{Q}_L / \dot{W}_{\text{in}}$ dan $\text{COP}_{\text{HP}} = \dot{Q}_H / \dot{W}_{\text{in}}$.</li>
    <li>Hubungan $\text{COP}_{\text{HP}} = \text{COP}_R + 1$ pada sistem ideal yang sama.</li>
    <li>Konversi praktis ke satuan EER (Btu/(jam$\cdot$W)) untuk AC komersial.</li>
    <li>Mengapa COP &gt; 1 tidak melanggar hukum kekekalan energi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>COP (<em>Coefficient of Performance</em>) mengukur perbandingan energi yang diinginkan (kalor yang dipindahkan) terhadap energi kerja yang dibayar (daya kompresor), bukan efisiensi konversi kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{COP}_R = \frac{\dot{Q}_L}{\dot{W}_{\text{in}}}, \quad \text{EER} = 3{,}412 \times \text{COP}_R$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pendingin ruangan berkapasitas $12\,000\text{ Btu/jam}$ ($3{,}517\text{ kW}$) menarik daya $1{,}0\text{ kW}$. Maka $\text{COP}_R = 3{,}517$ dan $\text{EER} = 3{,}412 \times 3{,}517 \approx 12{,}0$. Latihan: hitung $\text{COP}_{\text{HP}}$ jika dipakai sebagai pemanas ideal. Jawaban: $4{,}517$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian musiman SEER/CSPF laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menilai seluruh modifikasi siklus pada Bab 8–12. [Rujukan: Cengel dkk. (2019), Bab 11.1–11.2]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan COP dengan efisiensi termal yang wajib di bawah 100 persen.</p>
</details>
<details>
<summary><h3>C. Siklus Refrigerasi Carnot Terbalik sebagai Batas Ideal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Menurunkan batas atas teoretis kinerja mesin pendingin yang bekerja di antara dua tandon suhu mutlak konstan. Batas: Hanya batas termodinamika ideal tanpa mempertimbangkan beda suhu penukar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas atas teoretis kinerja mesin pendingin yang bekerja di antara dua tandon suhu mutlak konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat proses reversibel: kompresi isentropik, pembuangan kalor isotermal, ekspansi isentropik, penyerapan kalor isotermal.</li>
    <li>Alasan $\text{COP}_{R,\text{rev}}$ turun tajam ketika selisih suhu ($T_H - T_L$) membesar.</li>
    <li>Keharusan memakai suhu mutlak dalam Kelvin (K).</li>
    <li>Mengapa siklus Carnot tidak praktis dibangun langsung secara mekanis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Carnot terbalik menetapkan kinerja maksimum yang mungkin dicapai mesin refrigerasi mana pun di antara suhu ruang dingin $T_L$ dan lingkungan $T_H$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{COP}_{R,\text{Carnot}} = \frac{T_L}{T_H - T_L}$$ dengan $T_L$ dan $T_H$ dalam kelvin (K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang dingin pada $-18\text{ }^\circ\text{C}$ ($255{,}15\text{ K}$) membuang kalor ke $35\text{ }^\circ\text{C}$ ($308{,}15\text{ K}$): $\text{COP}_{R,\text{Carnot}} = 255{,}15 / 53 \approx 4{,}81$. Latihan: berapa $\text{COP}_{R,\text{Carnot}}$ jika ruang dingin hanya $5\text{ }^\circ\text{C}$ ($278{,}15\text{ K}$)? Jawaban: $278{,}15/30 \approx 9{,}27$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya batas termodinamika ideal tanpa mempertimbangkan beda suhu penukar panas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding efisiensi eksergi bagi siklus kompresi uap nyata Bab 2–4. [Rujukan: Cengel dkk. (2019), Bab 11.2]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu Celsius langsung ke rumus Carnot sehingga muncul nilai negatif atau pembagian nol.</p>
</details>
<details>
<summary><h3>D. Dari Siklus Carnot ke Siklus Kompresi Uap</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Menjelaskan modifikasi praktis yang mengubah siklus Carnot basah yang sulit beroperasi menjadi siklus kompresi uap kering yang andal. Batas: Tidak membahas turbin <em>expander</em> khusus pada siklus $\text{CO}_2$ transkritikal industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan modifikasi praktis yang mengubah siklus Carnot basah yang sulit beroperasi menjadi siklus kompresi uap kering yang andal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah kompresi campuran cair-uap (<em>wet compression</em>) pada kompresor nyata.</li>
    <li>Penggantian turbin ekspansi dua fasa dengan katup ekspansi isentalpik murah.</li>
    <li>Penggeseran proses kompresi ke zona uap jenuh atau uap panas lanjut (<em>dry compression</em>).</li>
    <li>Kompromi rugi ireversibilitas terhadap kesederhanaan dan keandalan mekanis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Katup ekspansi bekerja pada entalpi konstan ($h_4 = h_3$), bukan entropi konstan, sehingga menghasilkan sedikit uap kilat (<em>flash gas</em>) yang menurunkan efek refrigerasi tetapi memangkas biaya investasi secara drastis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat tahap siklus ideal: (1-2) kompresi isentropik, (2-3) kondensasi isobarik, (3-4) ekspansi isentalpik, (4-1) evaporasi isobarik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada siklus ideal kompresi kering, keluaran evaporator berupa uap jenuh ($x_1 = 1$) sehingga cairan tidak merusak katup dan piston kompresor. Latihan: sebutkan dua alasan turbin ekspansi jarang dipakai pada kulkas rumah tangga. Jawaban: biaya mahal dan erosi cairan pada sudu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas turbin <em>expander</em> khusus pada siklus $\text{CO}_2$ transkritikal industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 1 dengan analisis keadaan lengkap Bab 2. [Rujukan: Cengel dkk. (2019), Bab 11.3]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira katup ekspansi menghasilkan kerja poros seperti turbin ekspansi.</p>
</details>
<details>
<summary><h3>E. Efisiensi Relatif terhadap Carnot (Efisiensi Hukum Kedua)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Memperkenalkan cara menilai seberapa baik sistem pendingin nyata mendekati batas ideal Carnot. Batas: Tidak menurunkan rumus penghancuran eksergi per komponen (dibahas di Bab 15).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan cara menilai seberapa baik sistem pendingin nyata mendekati batas ideal Carnot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efisiensi hukum kedua $\eta_{\text{II}} = \text{COP}_{R,\text{nyata}} / \text{COP}_{R,\text{Carnot}}$.</li>
    <li>Rentang nilai tipikal sistem komersial (30–55 persen dari Carnot).</li>
    <li>Peran suhu penguapan dan pengembunan efektif terhadap perbedaan suhu ruang.</li>
    <li>Penggunaan $\eta_{\text{II}}$ untuk mengidentifikasi peluang penghematan energi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi $\eta_{\text{II}}$, semakin kecil pemborosan energi akibat gesekan pipa, efisiensi kompresor rendah, dan pendekatan suhu penukar panas yang terlalu lebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\eta_{\text{II}} = \frac{\text{COP}_{R,\text{aktual}}}{\text{COP}_{R,\text{Carnot}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu <em>cold storage</em> pada $T_L = 255\text{ K}$ dan $T_H = 308\text{ K}$ ($\text{COP}_{\text{Carnot}} = 4{,}81$) memiliki $\text{COP}_{\text{aktual}} = 2{,}1$, maka $\eta_{\text{II}} = 2{,}1/4{,}81 \approx 43{,}7\%$. Latihan: berapa $\text{COP}_{\text{aktual}}$ jika $\eta_{\text{II}}$ dinaikkan ke 50%? Jawaban: $2{,}41$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus penghancuran eksergi per komponen (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi indikator pembanding antar-arsitektur siklus. [Rujukan: Cengel dkk. (2019), Bab 11.2]</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan COP dua sistem pada suhu kerja berbeda tanpa menormalkannya terhadap Carnot.</p>
</details>
<details>
<summary><h3>F. Peta Struktur Buku dan Konvensi Notasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Menjelaskan urutan pembahasan dari siklus ideal, diagram p-h, empat komponen inti, modifikasi bertingkat, hingga perawatan praktis. Batas: Tidak menyajikan tabel properti refrigeran cetak lengkap di dalam buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan urutan pembahasan dari siklus ideal, diagram p-h, empat komponen inti, modifikasi bertingkat, hingga perawatan praktis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik keadaan baku: 1 (masuk kompresor), 2 (keluar kompresor), 3 (keluar kondensor), 4 (masuk evaporator).</li>
    <li>Satuan SI baku: tekanan (kPa/MPa), suhu (°C/K), entalpi (kJ/kg), entropi (kJ/(kg$\cdot$K)), daya (kW).</li>
    <li>Batas cakupan terhadap Blueprint Buku 50 (kimia dan regulasi refrigeran).</li>
    <li>Cara membaca tabel properti refrigeran dan perangkat lunak seperti CoolProp/REFPROP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penomoran titik 1–2–3–4 menjaga konsistensi seluruh perhitungan energi per satuan massa ($q_L, w_{\text{in}}, q_H$) di sepanjang buku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$q_L = h_1 - h_4, \quad w_{\text{in}} = h_2 - h_1, \quad q_H = h_2 - h_3$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan laju aliran massa $\dot{m} = 0{,}05\text{ kg/s}$ dan $q_L = 160\text{ kJ/kg}$, kapasitas pendinginan $\dot{Q}_L = 0{,}05 \times 160 = 8{,}0\text{ kW}$. Latihan: hitung $\dot{W}_{\text{in}}$ jika $w_{\text{in}} = 40\text{ kJ/kg}$. Jawaban: $2{,}0\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan tabel properti refrigeran cetak lengkap di dalam buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan notasi untuk seluruh Bab 2 hingga Bab 18. [Rujukan: Cengel dkk. (2019), Bab 11.3; ASHRAE (2021), Bab 29]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan datum entalpi berbeda dari dua tabel sumber yang berlainan sehingga selisih $h$ salah.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Sifat Termodinamika Refrigeran dan Diagram T-s serta p-h</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Sifat Termodinamika Refrigeran dan Diagram T-s serta p-h: Mengajarkan cara membaca peta tekanan-entalpi (p-h) yang menjadi alat kerja utama insinyur refrigerasi hingga Mencegah kesalahan hitung akibat mencampur dua tabel refrigeran yang menggunakan titik acuan nol entalpi berbeda (IIR vs ASHRAE).</p>
<details>
<summary><h3>A. Membaca Kubah Jenuh pada Diagram p-h</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Mengajarkan cara membaca peta tekanan-entalpi (p-h) yang menjadi alat kerja utama insinyur refrigerasi. Batas: Tidak membahas perhitungan persamaan keadaan Helmholtz untuk membuat diagram p-h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan cara membaca peta tekanan-entalpi (p-h) yang menjadi alat kerja utama insinyur refrigerasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal tekanan logaritmik ($\log p$) dan sumbu horizontal entalpi ($h$).</li>
    <li>Garis cairan jenuh ($x=0$), uap jenuh ($x=1$), titik kritis, dan daerah dua fasa.</li>
    <li>Garis suhu konstan (isotermal), entropi konstan (isentropik), dan volume spesifik konstan.</li>
    <li>Mengapa garis horizontal mewakili perubahan entalpi langsung di evaporator dan kondensor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada diagram p-h, jarak horizontal langsung menunjukkan besar kalor atau kerja spesifik dalam kJ/kg sehingga sangat praktis untuk menilai efek refrigerasi ($h_1 - h_4$) secara visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daerah cairan terkompresi (<em>subcooled</em>) berada di kiri garis $x=0$, campuran cair-uap di dalam kubah, dan uap panas lanjut (<em>superheated</em>) di kanan garis $x=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan evaporator 200 kPa dan kondensor 1000 kPa, kedua proses digambarkan sebagai dua garis horizontal sejajar pada ordinat log tekanan masing-masing. Latihan: di daerah mana titik keluar katup ekspansi berada? Jawaban: di dalam kubah dua fasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan persamaan keadaan Helmholtz untuk membuat diagram p-h.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam pemetaan siklus pada Bab 3. [Rujukan: ASHRAE (2021), Bab 29; Cengel dkk. (2019), Bab 11.3]</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca garis suhu konstan di dalam kubah sebagai garis vertikal, padahal garis isotermal di dalam kubah mendatar mengikuti tekanan jenuh.</p>
</details>
<details>
<summary><h3>B. Memahami Diagram T-s dalam Analisis Siklus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Menggunakan diagram suhu-entropi (T-s) untuk memvisualisasikan irreversibilitas, pembuangan kalor, dan perbandingan terhadap persegi Carnot. Batas: Tidak membahas perhitungan eksergi termomekanis penuh di tiap titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan diagram suhu-entropi (T-s) untuk memvisualisasikan irreversibilitas, pembuangan kalor, dan perbandingan terhadap persegi Carnot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas di bawah kurva proses reversibel merepresentasikan kalor ($\int T\,ds$).</li>
    <li>Kompresi isentropik ideal tampak sebagai garis vertikal lurus ($s_2 = s_1$).</li>
    <li>Ekspansi katup (isentalpik) tampak sebagai garis putus-putus miring ke kanan ($s_4 &gt; s_3$).</li>
    <li>Pengenalan area <em>superheat horn</em> (tanduk panas lanjut) yang menambah kerja kompresi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proses throttling melalui katup ekspansi bersifat ireversibel sehingga menghasilkan kenaikan entropi ($s_4 - s_3 &gt; 0$) yang mengurangi efek refrigerasi dibandingkan ekspansi isentropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\Delta s_{\text{katup}} = s_4 - s_3 &gt; 0$$ (pada $h_4 = h_3$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peningkatan suhu kondensasi menaikkan sisi atas diagram T-s sekaligus memperlebar <em>superheat horn</em>, menambah kerja kompresor per kg refrigeran. Latihan: mengapa proses 1–2 nyata miring ke kanan? Jawaban: akibat kenaikan entropi dari ireversibilitas kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan eksergi termomekanis penuh di tiap titik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman visual diagram p-h pada Subbab 2.A. [Rujukan: Cengel dkk. (2019), Bab 11.3]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proses ekspansi isentalpik di katup tampak sebagai garis vertikal pada diagram T-s.</p>
</details>
<details>
<summary><h3>C. Hubungan Tekanan Jenuh dan Suhu Jenuh</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Menjelaskan ketergantungan satu-banding-satu antara tekanan dan suhu penguapan/pengembunan bagi refrigeran murni. Batas: Khusus refrigeran murni; <em>temperature glide</em> pada campuran zeotropik dibahas di Buku 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan satu-banding-satu antara tekanan dan suhu penguapan/pengembunan bagi refrigeran murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tekanan uap (<em>vapor pressure curve</em>) untuk refrigeran murni (contoh R-134a, R-32, amonia).</li>
    <li>Prinsip bahwa pengukur tekanan (<em>manifold gauge</em>) langsung memberi tahu suhu jenuh.</li>
    <li>Kebutuhan menghindari vakum ($p &lt; 101{,}3\text{ kPa}$) pada evaporator agar udara luar tidak bocor masuk.</li>
    <li>Batas tekanan kritis refrigeran (misalnya $\text{CO}_2$ rendah sekitar 31 °C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada zat murni di dalam kubah dua fasa, suhu dan tekanan tidak saling bebas; menaikkan tekanan kondensor otomatis menaikkan suhu pengembunan refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan absolut = tekanan ukur (<em>gauge</em>) + tekanan atmosfer: $$p_{\text{abs}} = p_{\text{gauge}} + 101{,}3\text{ kPa}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan ukur evaporator R-134a terbaca $191\text{ kPa(g)}$, maka $p_{\text{abs}} \approx 292\text{ kPa}$ yang bersesuaian dengan suhu jenuh sekitar $0\text{ }^\circ\text{C}$. Latihan: berapa $p_{\text{abs}}$ jika terbaca $900\text{ kPa(g)}$? Jawaban: $1001{,}3\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus refrigeran murni; <em>temperature glide</em> pada campuran zeotropik dibahas di Buku 50.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk membaca alat ukur teknisi di Bab 17. [Rujukan: ASHRAE (2021), Bab 29; Stoecker & Jones (1982), Bab 10]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tekanan ukur (<em>gauge</em>) langsung saat mencari nilai sifat pada tabel termodinamika tekanan absolut.</p>
</details>
<details>
<summary><h3>D. Kualitas Uap (Dryness Fraction) dan Flash Gas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Menghitung persentase massa uap (<em>flash gas</em>) yang langsung terbentuk sesaat refrigeran cair melewati katup ekspansi. Batas: Tidak membahas dinamika gelembung dua fasa di pipa kapiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase massa uap (<em>flash gas</em>) yang langsung terbentuk sesaat refrigeran cair melewati katup ekspansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kualitas uap $x = m_g / (m_f + m_g)$ dengan rentang $0 \le x \le 1$.</li>
    <li>Rumus $x_4$ dari entalpi masuk evaporator ($h_4 = h_3$) dan entalpi jenuh pada tekanan rendah.</li>
    <li>Mengapa <em>flash gas</em> tidak berkontribusi menyerap kalor penguapan di evaporator.</li>
    <li>Pengaruh <em>subcooling</em> dalam memperkecil nilai $x_4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi campuran dua fasa adalah rata-rata tertimbang entalpi cairan jenuh ($h_f$) dan uap jenuh ($h_g$) berdasarkan kualitas uap $x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$x_4 = \frac{h_4 - h_{f4}}{h_{g4} - h_{f4}} = \frac{h_4 - h_{f4}}{h_{fg4}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $h_4 = 100\text{ kJ/kg}$, $h_{f4} = 50\text{ kJ/kg}$, dan $h_{g4} = 250\text{ kJ/kg}$, maka $x_4 = (100 - 50)/(250 - 50) = 0{,}25$ (25 persen sudah berupa <em>flash gas</em>). Latihan: jika $h_4$ turun menjadi $90\text{ kJ/kg}$ akibat <em>subcooling</em>, berapa $x_4$? Jawaban: $0{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika gelembung dua fasa di pipa kapiler.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan <em>flash chamber</em> pada sistem bertingkat Bab 9. [Rujukan: Cengel dkk. (2019), Bab 11.3]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh cairan masuk evaporator menguap 100 persen di dalam ruang dingin.</p>
</details>
<details>
<summary><h3>E. Konsistensi Datum Entalpi dan Sumber Tabel</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Mencegah kesalahan hitung akibat mencampur dua tabel refrigeran yang menggunakan titik acuan nol entalpi berbeda (IIR vs ASHRAE). Batas: Hanya membahas konsistensi datum untuk perhitungan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan hitung akibat mencampur dua tabel refrigeran yang menggunakan titik acuan nol entalpi berbeda (IIR vs ASHRAE).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Datum IIR: $h_f = 200\text{ kJ/kg}$ dan $s_f = 1{,}0\text{ kJ/(kg}\cdot\text{K)}$ pada $0\text{ }^\circ\text{C}$.</li>
    <li>Datum ASHRAE: $h_f = 0\text{ Btu/lb}$ dan $s_f = 0$ pada $-40\text{ }^\circ\text{F}$ ($-40\text{ }^\circ\text{C}$).</li>
    <li>Mengapa selisih $\Delta h$ tetap identik bila semua titik diambil dari satu datum yang sama.</li>
    <li>Pentingnya mencantumkan sumber tabel atau pustaka komputasi (misalnya CoolProp).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena energi termodinamika selalu berupa selisih keadaan, nilai absolut $h$ tidak bermakna secara terpisah; namun seluruh titik 1, 2, 3, dan 4 wajib memakai satu referensi datum tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan tabel/aplikasi sama untuk semua titik, (2) periksa satuan kJ/kg, (3) pastikan nilai $h_3 &lt; h_1 &lt; h_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $h_1 = 398\text{ kJ/kg}$ diambil dari basis IIR dan $h_3 = 105\text{ kJ/kg}$ dari basis ASHRAE, selisih $h_1 - h_3$ menjadi tidak bermakna secara fisik. Latihan: mana yang lebih besar, $h_g$ pada datum IIR atau ASHRAE untuk R-134a pada $0\text{ }^\circ\text{C}$? Jawaban: datum IIR (karena ditambah offset $200\text{ kJ/kg}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konsistensi datum untuk perhitungan siklus.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dipatuhi dalam contoh perhitungan R-134a Bab 3 dan seluruh latihan lanjutan. [Rujukan: ASHRAE (2021), Bab 29]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai $h_1$ dari tabel web satu dan $h_3$ dari buku teks lain tanpa memeriksa konvensi titik nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Analisis Siklus Kompresi Uap Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Analisis Siklus Kompresi Uap Ideal: Menurunkan persamaan energi per satuan massa dan laju daya total untuk keempat komponen utama siklus kompresi uap ideal hingga Menghubungkan kebutuhan kapasitas pendinginan ($\dot{Q}_L$) dengan ukuran fisik kompresor (<em>displacement rate</em>).</p>
<details>
<summary><h3>A. Empat Persamaan Energi Siklus Ideal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Menurunkan persamaan energi per satuan massa dan laju daya total untuk keempat komponen utama siklus kompresi uap ideal. Batas: Mengabaikan perubahan energi kinetik dan potensial pada seluruh komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan energi per satuan massa dan laju daya total untuk keempat komponen utama siklus kompresi uap ideal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaporator: $q_L = h_1 - h_4$ dan $\dot{Q}_L = \dot{m} q_L$.</li>
    <li>Kompresor: $w_{\text{in}} = h_2 - h_1$ dan $\dot{W}_{\text{in}} = \dot{m} w_{\text{in}}$.</li>
    <li>Kondensor: $q_H = h_2 - h_3$ dan $\dot{Q}_H = \dot{m} q_H$.</li>
    <li>Katup ekspansi: $h_4 = h_3$ (proses isentalpik adiabatik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam siklus tunak tanpa rugi kalor pipa, jumlah energi masuk ($\dot{Q}_L + \dot{W}_{\text{in}}$) harus tepat sama dengan energi keluar ($\dot{Q}_H$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{COP}_R = \frac{q_L}{w_{\text{in}}} = \frac{h_1 - h_4}{h_2 - h_1}, \quad \dot{m} = \frac{\dot{Q}_L}{h_1 - h_4}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $h_1 = 398{,}6\text{ kJ/kg}$, $h_{2s} = 426{,}5\text{ kJ/kg}$, dan $h_3 = h_4 = 256{,}4\text{ kJ/kg}$ (basis IIR), maka $q_L = 142{,}2\text{ kJ/kg}$, $w_{\text{in}} = 27{,}9\text{ kJ/kg}$, dan $\text{COP}_R = 142{,}2 / 27{,}9 \approx 5{,}10$. Latihan: hitung laju massa $\dot{m}$ untuk $\dot{Q}_L = 14{,}22\text{ kW}$. Jawaban: $0{,}10\text{ kg/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan perubahan energi kinetik dan potensial pada seluruh komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi template dasar analisis Bab 4 hingga Bab 12. [Rujukan: Cengel dkk. (2019), Bab 11.3]</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $h_1 - h_3$ untuk kapasitas kondensor alih-alih $h_2 - h_3$ sehingga melupakan panas kompresi.</p>
</details>
<details>
<summary><h3>B. Langkah Lengkap Perhitungan Contoh R-134a</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Memandu pembaca menghitung satu siklus lengkap refrigeran R-134a dari suhu evaporator $-10\text{ }^\circ\text{C}$ hingga kondensor $40\text{ }^\circ\text{C}$. Batas: Nilai dibulatkan untuk ilustrasi pendidikan; gunakan CoolProp/ASHRAE untuk perhitungan desain resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memandu pembaca menghitung satu siklus lengkap refrigeran R-134a dari suhu evaporator $-10\text{ }^\circ\text{C}$ hingga kondensor $40\text{ }^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Tentukan $p_{\text{evap}}$ dan $p_{\text{cond}}$ dari suhu jenuh masing-masing.</li>
    <li>Langkah 2: Baca $h_1 = h_g(T_{\text{evap}})$ dan $s_1 = s_g(T_{\text{evap}})$.</li>
    <li>Langkah 3: Cari $h_{2s}$ pada $(p_{\text{cond}}, s_2 = s_1)$ di daerah uap panas lanjut.</li>
    <li>Langkah 4: Baca $h_3 = h_f(T_{\text{cond}})$, set $h_4 = h_3$, lalu hitung $q_L, w_{\text{in}}, q_H$, dan COP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh terstandar R-134a memberikan tolok ukur numerik yang mudah diverifikasi memakai tabel buku teks maupun perangkat lunak modern.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan jenuh R-134a: $T_{\text{evap}} = -10\text{ }^\circ\text{C} \approx 200{,}7\text{ kPa}$; $T_{\text{cond}} = 40\text{ }^\circ\text{C} \approx 1017\text{ kPa}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada basis IIR (ilustrasi tipikal): $h_1 \approx 392{,}7\text{ kJ/kg}$, $h_{2s} \approx 428{,}0\text{ kJ/kg}$, $h_3 = h_4 \approx 256{,}4\text{ kJ/kg}$. Efek refrigerasi $q_L = 136{,}3\text{ kJ/kg}$, kerja kompresor $w_s = 35{,}3\text{ kJ/kg}$, dan $\text{COP}_{R,\text{ideal}} \approx 3{,}86$. Latihan: hitung $\dot{W}_{\text{in}}$ jika $\dot{Q}_L = 10\text{ kW}$. Jawaban: $\approx 2{,}59\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai dibulatkan untuk ilustrasi pendidikan; gunakan CoolProp/ASHRAE untuk perhitungan desain resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi basis pembanding saat efisiensi isentropik ditambahkan pada Bab 4. [Rujukan: Cengel dkk. (2019), Contoh 11-1; ASHRAE (2021), Bab 29]</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari nilai $h_{2s}$ memakai suhu kondensor jenuh bukan tekanan kondensor pada kondisi entropi konstan $s_2 = s_1$.</p>
</details>
<details>
<summary><h3>C. Dampak Penurunan Suhu Evaporasi terhadap COP</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Menganalisis secara kuantitatif mengapa menurunkan suhu penguapan beberapa derajat langsung menurunkan kapasitas sekaligus efisiensi sistem. Batas: Asumsi efisiensi volumetrik konstan untuk ilustrasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis secara kuantitatif mengapa menurunkan suhu penguapan beberapa derajat langsung menurunkan kapasitas sekaligus efisiensi sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan volume spesifik gas hisap ($v_1$) yang menurunkan laju massa aliran kompresor.</li>
    <li>Peningkatan rasio tekanan ($r_p = p_{\text{cond}} / p_{\text{evap}}$).</li>
    <li>Penurunan kapasitas pendinginan secara tajam sekaligus kenaikan kerja spesifik per kg.</li>
    <li>Aturan praktis: penurunan $T_{\text{evap}}$ sebesar 1 °C dapat memangkas COP sekitar 2–4 persen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor berperpindahan tetap (<em>positive displacement</em>) menghisap volume gas hampir konstan; saat $T_{\text{evap}}$ turun, kerapatan uap anjlok sehingga massa refrigeran yang terpompa ikut berkurang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\dot{m} = \frac{\eta_v \dot{V}_d}{v_1}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika volume spesifik uap R-134a naik dari $0{,}077\text{ m}^3/\text{kg}$ ($0\text{ }^\circ\text{C}$) menjadi $0{,}100\text{ m}^3/\text{kg}$ ($-10\text{ }^\circ\text{C}$), laju massa terpompa pada laju volume sama turun sebesar $(1 - 0{,}077/0{,}100) = 23\%$. Latihan: apa dampaknya pada $\dot{Q}_L$? Jawaban: turun sekitar 25 persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi efisiensi volumetrik konstan untuk ilustrasi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan manfaat menjaga evaporator bersih dari bunga es (<em>frost</em>). [Rujukan: Stoecker & Jones (1982), Bab 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menyetel termostat terlalu dingin hanya menambah sedikit konsumsi listrik.</p>
</details>
<details>
<summary><h3>D. Dampak Kenaikan Suhu Kondensasi terhadap COP</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Menunjukkan bagaimana panas lingkungan berlebih atau kondensor kotor menaikkan tekanan buang dan memboroskan daya kompresor. Batas: Tidak membahas perhitungan beban kipas kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana panas lingkungan berlebih atau kondensor kotor menaikkan tekanan buang dan memboroskan daya kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan tekanan buang $p_{\text{cond}}$ menuntut kerja kompresi lebih besar.</li>
    <li>Pergeseran garis $h_3$ ke kanan mempersempit efek refrigerasi ($h_1 - h_4$).</li>
    <li>Peningkatan suhu buang (<em>discharge temperature</em>) yang mengancam stabilitas pelumas.</li>
    <li>Alasan kondensor berpendingin air (<em>cooling tower</em>) lebih efisien dibanding pendingin udara di iklim panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kenaikan suhu kondensasi sebesar 1 °C umumnya menaikkan konsumsi daya kompresor sekitar 2–3 persen sekaligus mengurangi kapasitas pendinginan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio tekanan kompresor: $$r_p = \frac{p_{\text{cond}}}{p_{\text{evap}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu kondensasi naik dari $40\text{ }^\circ\text{C}$ ($1017\text{ kPa}$) ke $50\text{ }^\circ\text{C}$ ($1318\text{ kPa}$) pada $p_{\text{evap}} = 200{,}7\text{ kPa}$, rasio tekanan melonjak dari $5{,}07$ ke $6{,}57$ (naik hampir 30 persen). Latihan: sebutkan penyebab lapangan naiknya suhu kondensasi. Jawaban: sirip kondensor kotor, kipas lemah, atau sirkulasi udara terhalang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan beban kipas kondensor.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari prosedur pemeliharaan rutin kondensor pada Bab 17. [Rujukan: Cengel dkk. (2019), Bab 11.4; Stoecker & Jones (1982), Bab 12]</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan unit <em>outdoor</em> AC di ruang tertutup tanpa aliran udara buang bebas.</p>
</details>
<details>
<summary><h3>E. Laju Aliran Massa dan Perhitungan Volume Langkah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Menghubungkan kebutuhan kapasitas pendinginan ($\dot{Q}_L$) dengan ukuran fisik kompresor (<em>displacement rate</em>). Batas: Mengabaikan penurunan kapasitas akibat rugi katup hisap kompresor nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kebutuhan kapasitas pendinginan ($\dot{Q}_L$) dengan ukuran fisik kompresor (<em>displacement rate</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung efek refrigerasi spesifik $q_L = h_1 - h_4$.</li>
    <li>Langkah 2: Tentukan laju massa $\dot{m} = \dot{Q}_L / q_L$.</li>
    <li>Langkah 3: Hitung laju aliran volume aktual $\dot{V}_1 = \dot{m} v_1$.</li>
    <li>Langkah 4: Bagi dengan efisiensi volumetrik $\eta_v$ untuk memperoleh kapasitas langkah kompresor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran kompresor ditentukan oleh volume gas hisap ($\dot{V}_1$), bukan oleh kapasitas daya motor saja; refrigeran bertekanan rendah membutuhkan kompresor jauh lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\dot{V}_{\text{langkah}} = \frac{\dot{Q}_L v_1}{\eta_v (h_1 - h_4)}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\dot{Q}_L = 10\text{ kW}$, $q_L = 140\text{ kJ/kg}$ ($\dot{m} = 0{,}0714\text{ kg/s}$), $v_1 = 0{,}10\text{ m}^3/\text{kg}$, dan $\eta_v = 0{,}80$: $\dot{V}_{\text{langkah}} = (0{,}0714 \times 0{,}10)/0{,}80 \approx 0{,}00893\text{ m}^3/\text{s}$ ($32{,}1\text{ m}^3/\text{jam}$). Latihan: berapa $\dot{V}_{\text{langkah}}$ jika $\eta_v = 0{,}70$? Jawaban: $\approx 36{,}7\text{ m}^3/\text{jam}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan penurunan kapasitas akibat rugi katup hisap kompresor nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis termodinamika Bab 3 dengan pemilihan kompresor Bab 5. [Rujukan: Stoecker & Jones (1982), Bab 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran kompresor hanya berdasarkan satuan PK/HP listrik tanpa memeriksa debit volumetrik gas hisap.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Siklus Kompresi Uap Nyata dan Ireversibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Siklus Kompresi Uap Nyata dan Ireversibilitas: Memperkenalkan efisiensi isentropik kompresor ($\eta_s$) untuk menghitung entalpi buang aktual ($h_{2a}$) dan daya poros nyata hingga Menguraikan bagaimana rugi gesekan aliran refrigeran di dalam saluran menurunkan tekanan efektif dan menambah kerja kompresor.</p>
<details>
<summary><h3>A. Efisiensi Isentropik Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Memperkenalkan efisiensi isentropik kompresor ($\eta_s$) untuk menghitung entalpi buang aktual ($h_{2a}$) dan daya poros nyata. Batas: Asumsi kompresor adiabatik; kehilangan panas ke udara ruang dihitung terpisah bila signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan efisiensi isentropik kompresor ($\eta_s$) untuk menghitung entalpi buang aktual ($h_{2a}$) dan daya poros nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara kerja isentropik ideal ($h_{2s} - h_1$) dan kerja aktual ($h_{2a} - h_1$).</li>
    <li>Rentang nilai tipikal $\eta_s$ kompresor nyata (0,65–0,85 tergantung jenis dan rasio tekanan).</li>
    <li>Dampak penurunan $\eta_s$ terhadap kenaikan suhu buang ($T_{2a}$) dan penurunan COP.</li>
    <li>Perbedaan efisiensi isentropik dengan efisiensi motor listrik ($\eta_{\text{motor}}$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi isentropik membandingkan kerja minimum kompresi ideal terhadap kerja kompresi aktual yang mencakup gesekan mekanis gas, kebocoran katup, dan turbulensi internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\eta_s = \frac{h_{2s} - h_1}{h_{2a} - h_1} \implies h_{2a} = h_1 + \frac{h_{2s} - h_1}{\eta_s}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh Bab 3.B ($h_1 = 392{,}7$, $h_{2s} = 428{,}0\text{ kJ/kg}$, $q_L = 136{,}3\text{ kJ/kg}$) dengan $\eta_s = 0{,}75$: $w_a = 35{,}3/0{,}75 \approx 47{,}1\text{ kJ/kg}$, $h_{2a} = 439{,}8\text{ kJ/kg}$, dan $\text{COP}_R = 136{,}3/47{,}1 \approx 2{,}89$ (turun 25 persen dari ideal). Latihan: hitung $w_a$ jika $\eta_s = 0{,}80$. Jawaban: $44{,}1\text{ kJ/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi kompresor adiabatik; kehilangan panas ke udara ruang dihitung terpisah bila signifikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan idealisasi Bab 3 dengan performa riil Bab 5. [Rujukan: Cengel dkk. (2019), Bab 11.4]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\eta_s$ ke $(h_{2s} - h_1)$ alih-alih membaginya sehingga kerja aktual tampak lebih kecil dari ideal.</p>
</details>
<details>
<summary><h3>B. Efisiensi Volumetrik dan Volume Ruang Rugi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Menjelaskan mengapa kompresor torak tidak pernah memompa 100 persen volume langkahnya akibat ekspansi ulang gas di ruang rugi (<em>clearance volume</em>). Batas: Rumus hanya menghitung efek ruang rugi; kebocoran cincin dan rugi tekanan katup menurunkan nilai lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kompresor torak tidak pernah memompa 100 persen volume langkahnya akibat ekspansi ulang gas di ruang rugi (<em>clearance volume</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio volume ruang rugi $c = V_{\text{clearance}} / V_{\text{langkah}}$.</li>
    <li>Penurunan $\eta_v$ seiring naiknya rasio tekanan ($p_{\text{cond}} / p_{\text{evap}}$).</li>
    <li>Pengaruh indeks politropik gas $n$ terhadap ekspansi ulang gas terjebak.</li>
    <li>Kapan efisiensi volumetrik jatuh begitu rendah hingga memerlukan kompresor bertingkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi volumetrik ruang rugi mengukur fraksi langkah hisap yang benar-benar terisi uap segar baru dari saluran evaporator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\eta_{v,c} = 1 + c - c \left(\frac{p_{\text{cond}}}{p_{\text{evap}}}\right)^{1/n}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kompresor dengan ruang rugi $c = 0{,}04$, $n = 1{,}15$, dan rasio tekanan $r_p = 6$: $\eta_{v,c} = 1 + 0{,}04 - 0{,}04(6)^{1/1{,}15} = 1{,}04 - 0{,}04(4{,}75) = 0{,}85$ (85 persen). Latihan: berapa $\eta_{v,c}$ jika $r_p = 10$? Jawaban: $\approx 0{,}74$ (74 persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus hanya menghitung efek ruang rugi; kebocoran cincin dan rugi tekanan katup menurunkan nilai lebih lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas rasio tekanan kompresor satu tingkat pada Bab 9. [Rujukan: Stoecker & Jones (1982), Bab 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitas kompresor tetap sama ketika digunakan pada suhu beku yang memiliki rasio tekanan sangat tinggi.</p>
</details>
<details>
<summary><h3>C. Superheat pada Saluran Hisap (Suction Superheat)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Membedakan <em>useful superheat</em> (di dalam evaporator untuk mencegah cairan masuk kompresor) dan <em>unwanted superheat</em> (di pipa hisap terbuka di luar ruang dingin). Batas: Tidak membahas <em>electronic expansion valve</em> (EEV) PID lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan <em>useful superheat</em> (di dalam evaporator untuk mencegah cairan masuk kompresor) dan <em>unwanted superheat</em> (di pipa hisap terbuka di luar ruang dingin).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang <em>superheat</em> normal pada katup ekspansi termostatik (tipikal 5–8 K).</li>
    <li>Manfaat utama: menjamin tidak terjadi <em>liquid slugging</em> di kompresor.</li>
    <li>Risiko <em>superheat</em> berlebih: suhu buang terlalu tinggi dan efisiensi volumetrik menurun.</li>
    <li>Peran insulasi termal pada pipa hisap untuk menekan <em>superheat</em> tak diinginkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat <em>superheat</em> adalah selisih antara suhu uap aktual keluar evaporator ($T_1$) dengan suhu jenuh pada tekanan hisap evaporator ($T_{\text{sat,evap}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\Delta T_{\text{sh}} = T_1 - T_{\text{sat,evap}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan evaporator R-134a setara $T_{\text{sat}} = -10\text{ }^\circ\text{C}$ dan termometer pipa keluar evaporator membaca $-4\text{ }^\circ\text{C}$, maka $\Delta T_{\text{sh}} = -4 - (-10) = 6\text{ K}$. Latihan: jika terbaca $5\text{ }^\circ\text{C}$, apakah <em>superheat</em> terlalu tinggi? Jawaban: ya ($15\text{ K}$), berisiko menaikkan suhu buang kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>electronic expansion valve</em> (EEV) PID lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter utama pengaturan TXV pada Bab 7 dan diagnosis gangguan Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 14; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>superheat</em> nol adalah ideal padahal satu tetes cairan masuk kompresor dapat merusak katup.</p>
</details>
<details>
<summary><h3>D. Subcooling pada Saluran Cair (Liquid Subcooling)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Menjelaskan keuntungan mendinginkan refrigeran cair beberapa derajat di bawah suhu kondensasi jenuh sebelum memasuki katup ekspansi. Batas: Terbatas pada pendinginan cairan tanpa penukar panas eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan mendinginkan refrigeran cair beberapa derajat di bawah suhu kondensasi jenuh sebelum memasuki katup ekspansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian <em>subcooling</em>: cairan murni bersuhu di bawah $T_{\text{sat,cond}}$.</li>
    <li>Peningkatan efek refrigerasi ($q_L = h_1 - h_4$) tanpa menambah kerja kompresor.</li>
    <li>Pencegahan terbentuknya gelembung uap (<em>flash gas</em>) prematur di dalam pipa cairan.</li>
    <li>Rentang <em>subcooling</em> tipikal (3–8 K) pada kondensor modern.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap peningkatan <em>subcooling</em> menggeser titik 3 dan 4 ke kiri pada diagram p-h sehingga memperbesar fraksi cairan yang mampu menyerap kalor penguapan di evaporator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\Delta T_{\text{sc}} = T_{\text{sat,cond}} - T_3, \quad \Delta q_L \approx c_{p,l} \Delta T_{\text{sc}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika panas jenis cairan R-134a $c_{p,l} \approx 1{,}5\text{ kJ/(kg}\cdot\text{K)}$ dan <em>subcooling</em> sebesar $6\text{ K}$, maka efek refrigerasi bertambah sekitar $1{,}5 \times 6 = 9\text{ kJ/kg}$ (naik ~6–7 persen tanpa kerja kompresor tambahan). Latihan: berapa $\Delta q_L$ untuk $\Delta T_{\text{sc}} = 4\text{ K}$? Jawaban: $6\text{ kJ/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pendinginan cairan tanpa penukar panas eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan secara sengaja dalam <em>liquid-line/suction-line heat exchanger</em> (SLHX) pada Bab 8. [Rujukan: Cengel dkk. (2019), Bab 11.4]</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipa cairan panjang melewati atap panas sehingga <em>subcooling</em> hilang dan refrigeran mendidih sebelum katup ekspansi.</p>
</details>
<details>
<summary><h3>E. Penurunan Tekanan di Pipa, Evaporator, dan Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Menguraikan bagaimana rugi gesekan aliran refrigeran di dalam saluran menurunkan tekanan efektif dan menambah kerja kompresor. Batas: Tidak membahas perhitungan kehilangan tekanan dua fasa Lockhart–Martinelli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana rugi gesekan aliran refrigeran di dalam saluran menurunkan tekanan efektif dan menambah kerja kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tekanan di saluran hisap (<em>suction line</em>) paling merugikan karena memperbesar volume spesifik $v_1$.</li>
    <li>Rugi tekanan di saluran buang (<em>discharge line</em>) menaikkan beban kompresor.</li>
    <li>Rugi tekanan pada evaporator dan kondensor menurunkan beda suhu efektif perpindahan kalor.</li>
    <li>Aturan praktis desain pipa: batas jatuh tekanan setara perubahan suhu jenuh 1–2 K.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gesekan pipa menggeser titik kerja pada diagram p-h: tekanan isap kompresor turun di bawah tekanan evaporator dan tekanan buang kompresor naik di atas tekanan kondensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kerugian relatif paling sensitif pada pipa hisap karena kerapatan gas rendah: $\Delta p = f \frac{L}{D} \frac{\rho v^2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jatuh tekanan 20 kPa pada pipa cairan bertekanan tinggi hampir tidak berpengaruh pada suhu jenuh, sedangkan jatuh tekanan 20 kPa pada pipa hisap R-134a ($-10\text{ }^\circ\text{C}$) dapat menurunkan suhu jenuh hingga hampir 2,5 K. Latihan: mana yang harus berdiameter lebih besar, pipa hisap atau pipa cairan? Jawaban: pipa hisap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kehilangan tekanan dua fasa Lockhart–Martinelli.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan ukuran pipa dan perangkap oli pada Bab 14. [Rujukan: Stoecker & Jones (1982), Bab 14; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pipa hisap terlalu sempit demi menghemat biaya tembaga sehingga mengorbankan COP selama belasan tahun.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kompresor Refrigerasi: Jenis dan Karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Kompresor Refrigerasi: Jenis dan Karakteristik: Menjelaskan prinsip kerja, konstruksi tertutup (<em>hermetic</em>, <em>semi-hermetic</em>, <em>open</em>), dan aplikasi utama kompresor torak hingga Menyusun kriteria praktis pemilihan jenis kompresor berdasarkan kapasitas, rasio tekanan, efisiensi beban parsial, dan kebutuhan sirkulasi oli.</p>
<details>
<summary><h3>A. Kompresor Torak (Reciprocating Compressor)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Menjelaskan prinsip kerja, konstruksi tertutup (<em>hermetic</em>, <em>semi-hermetic</em>, <em>open</em>), dan aplikasi utama kompresor torak. Batas: Tidak membahas analisis dinamika keseimbangan poros engkol multi-silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja, konstruksi tertutup (<em>hermetic</em>, <em>semi-hermetic</em>, <em>open</em>), dan aplikasi utama kompresor torak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak bolak-balik piston dengan katup hisap dan buang otomatis berbasis beda tekanan.</li>
    <li>Perbedaan tipe <em>hermetic</em> (kulkas/AC kecil), <em>semi-hermetic</em> (dapat diservis), dan <em>open</em> (amonia industri).</li>
    <li>Keunggulan: mampu menangani rasio tekanan tinggi dan biaya relatif terjangkau.</li>
    <li>Kelemahan: getaran lebih besar dan komponen bergerak rentan aus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor <em>hermetic</em> menyatukan motor dan pompa di dalam satu cangkang las kedap sehingga bebas kebocoran poros, sedangkan tipe <em>open</em> memerlukan sil mekanis poros tetapi mudah diganti motornya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya poros kompresor: $$\dot{W}_{\text{poros}} = \frac{\dot{W}_{\text{listrik}}}{\eta_{\text{motor}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit <em>semi-hermetic</em> berdaya listrik 15 kW dengan efisiensi motor 0,88 memberikan daya kompresi mekanik sekitar $15 \times 0{,}88 = 13{,}2\text{ kW}$. Latihan: mengapa kompresor <em>open</em> wajib dipakai untuk amonia? Jawaban: karena amonia bereaksi korosif dengan lilitan tembaga motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis dinamika keseimbangan poros engkol multi-silinder.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi perbandingan terhadap kompresor <em>scroll</em> dan <em>screw</em> pada Subbab 5.B–C. [Rujukan: Stoecker & Jones (1982), Bab 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kompresor <em>hermetic</em> ber-lilitan tembaga untuk sistem refrigeran amonia ($NH_3$).</p>
</details>
<details>
<summary><h3>B. Kompresor Scroll</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Menguraikan mekanisme kompresi halus dan efisien memakai dua spiral (satu diam, satu mengorbit) pada AC split, VRF, dan <em>chiller</em> kecil. Batas: Tidak membahas geometri involute spiral 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme kompresi halus dan efisien memakai dua spiral (satu diam, satu mengorbit) pada AC split, VRF, dan <em>chiller</em> kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak orbit spiral menjebak kantong gas dari tepi lalu memampatkannya ke pusat.</li>
    <li>Jumlah bagian bergerak sangat sedikit tanpa katup hisap/buang mekanis.</li>
    <li>Keunggulan: tingkat kebisingan rendah, getaran minim, dan toleransi ringan terhadap cairan sesaat.</li>
    <li>Keterbatasan kapasitas tunggal (umumnya hingga beberapa puluh TR, sering disusun paralel).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena tidak memiliki volume ruang rugi (<em>clearance volume</em>) konvensional, kompresor <em>scroll</em> memiliki efisiensi volumetrik tinggi dan aliran gas kontinu halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio volume terpasang (<em>built-in volume ratio</em>) menentukan rasio tekanan desain paling efisien bagi suatu model <em>scroll</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit AC rumah tangga modern berkapasitas 1–5 PK hampir seluruhnya beralih ke tipe <em>scroll</em> atau <em>rotary</em> karena kebisingan lebih rendah dan COP lebih baik dibanding torak lama. Latihan: sebutkan satu keuntungan ketiadaan katup hisap pada <em>scroll</em>. Jawaban: rugi aliran katup berkurang sehingga efisiensi meningkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri involute spiral 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan pengendalian kecepatan inverter pada Bab 13. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>scroll</em> tetap beroperasi efisien di luar rentang rasio tekanan desainnya tanpa <em>over/under-compression</em>.</p>
</details>
<details>
<summary><h3>C. Kompresor Ulir (Screw Compressor)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Menjelaskan prinsip kerja dua rotor ulir jantan dan betina yang cocok untuk beban menengah hingga besar di <em>cold storage</em> dan <em>chiller</em> komersial. Batas: Tidak membahas profil gigi asimetris rotor ulir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja dua rotor ulir jantan dan betina yang cocok untuk beban menengah hingga besar di <em>cold storage</em> dan <em>chiller</em> komersial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemampatan gas kontinu di sepanjang ruang ulir yang makin menyempit.</li>
    <li>Penggunaan sistem injeksi oli untuk pelumasan, perapatan celah, dan pendinginan gas.</li>
    <li>Pengaturan kapasitas halus menggunakan katup geser (<em>slide valve</em>) dari 10–100 persen.</li>
    <li>Kebutuhan <em>oil separator</em> berkinerja tinggi di sisi buang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor <em>screw</em> mampu bekerja pada rasio tekanan tinggi satu tingkat karena oli injeksi menyerap sebagian panas kompresi sehingga suhu buang tetap aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang kapasitas umum: sekitar 30 TR hingga 500 TR untuk sistem komersial dan industri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemisahan oli pada sistem <em>screw</em> sangat krusial; bila oli lolos terlalu banyak ke evaporator suhu rendah, transfer panas akan merosot tajam. Latihan: sebutkan tiga fungsi oli injeksi pada kompresor <em>screw</em>. Jawaban: pelumasan, perapatan celah rotor, dan pendinginan gas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil gigi asimetris rotor ulir.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan sistem pemisah dan pengembalian oli pada Bab 14. [Rujukan: Stoecker & Jones (1982), Bab 11; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kompresor <em>screw</em> tanpa memantau suhu dan kejernihan oli sirkulasi.</p>
</details>
<details>
<summary><h3>D. Kompresor Sentrifugal untuk Skala Besar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Memperkenalkan kompresor dinamik berkecepatan putar tinggi (<em>turbo</em>) yang mendominasi <em>chiller</em> gedung tinggi dan pusat data berkapasitas ratusan hingga ribuan TR. Batas: Tidak membahas desain aerodinamika sudu impeler 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan kompresor dinamik berkecepatan putar tinggi (<em>turbo</em>) yang mendominasi <em>chiller</em> gedung tinggi dan pusat data berkapasitas ratusan hingga ribuan TR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan kecepatan gas melalui impeler lalu diubah menjadi tekanan di <em>diffuser</em>.</li>
    <li>Keunggulan: bebas getaran, efisiensi puncak tinggi pada beban penuh, dan kapasitas sangat besar.</li>
    <li>Fenomena <em>surge</em> pada beban sangat rendah ketika aliran gas berbalik sesaat.</li>
    <li>Penggunaan <em>inlet guide vanes</em> (IGV) dan inverter VSD untuk mencegah <em>surge</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan kompresor perpindahan positif, rasio tekanan kompresor sentrifugal ditentukan oleh perubahan momentum kecepatan tangensial ujung impeler dan massa jenis refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan head politropik: $$H_p \propto u_{\text{impeler}}^2$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Refrigeran bermassa molekul besar (seperti R-134a atau R-1233zd) memungkinkan rasio tekanan tercapai dengan putaran impeler lebih rendah dibanding gas ringan seperti amonia. Latihan: apa bahaya utama pengoperasian di bawah batas beban minimum sentrifugal? Jawaban: fenomena <em>surge</em> yang memicu getaran dan lonjakan arus hebat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain aerodinamika sudu impeler 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan empat tipe kompresor utama. [Rujukan: Cengel dkk. (2019), Bab 11; Stoecker & Jones (1982), Bab 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kompresor sentrifugal untuk instalasi kecil berdebit rendah di mana rugi celah menjadi terlalu dominan.</p>
</details>
<details>
<summary><h3>E. Matriks Pemilihan Kompresor dan Manajemen Oli</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Menyusun kriteria praktis pemilihan jenis kompresor berdasarkan kapasitas, rasio tekanan, efisiensi beban parsial, dan kebutuhan sirkulasi oli. Batas: Bukan katalog pemilihan pabrikan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kriteria praktis pemilihan jenis kompresor berdasarkan kapasitas, rasio tekanan, efisiensi beban parsial, dan kebutuhan sirkulasi oli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala kecil (&lt;10 TR): <em>rotary</em> dan <em>scroll</em>.</li>
    <li>Skala menengah (10–200 TR): <em>scroll</em> paralel, torak <em>semi-hermetic</em>, atau <em>screw</em>.</li>
    <li>Skala besar (&gt;200 TR): <em>screw</em> besar atau sentrifugal.</li>
    <li>Kriteria kompatibilitas oli (mineral, POE, PAG) terhadap jenis refrigeran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan kompresor selalu menggabungkan kecocokan rentang kapasitas, kompatibilitas kimia refrigeran–oli, regulasi kapasitas beban parsial, dan kemudahan servis lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) tentukan $\dot{Q}_L$ dan $(T_{\text{evap}}, T_{\text{cond}})$, (2) hitung $r_p$ dan $\dot{V}_1$, (3) saring kandidat tipe, (4) evaluasi efisiensi beban parsial dan biaya siklus hidup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>chiller</em> gedung perkantoran berkapasitas 350 TR yang sering bekerja di beban 40–70 persen, kompresor sentrifugal VSD atau <em>screw</em> ganda memberi efisiensi musiman lebih baik dibanding satu unit tetap. Latihan: tipe kompresor apa yang paling umum untuk <em>cold room</em> $-20\text{ }^\circ\text{C}$ berkapasitas 15 kW? Jawaban: torak <em>semi-hermetic</em> atau <em>scroll</em> suhu rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan katalog pemilihan pabrikan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup pembahasan kompresor sebelum masuk ke penukar panas Bab 6. [Rujukan: Stoecker & Jones (1982), Bab 11; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur oli mineral dengan refrigeran HFC (seperti R-134a atau R-410A) yang tidak saling melarutkan sehingga oli menumpuk di evaporator.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Evaporator dan Kondensor (Penukar Kalor)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Evaporator dan Kondensor (Penukar Kalor): Menerapkan persamaan perpindahan kalor menyeluruh ($\dot{Q} = U A \Delta T_{\text{lm}}$) untuk menganalisis ukuran dan kinerja evaporator serta kondensor hingga Memperkenalkan keunggulan penukar kalor pelat patri (<em>brazed plate heat exchanger</em>, BPHE) kompak serta dampak <em>fouling factor</em> ($R_f$).</p>
<details>
<summary><h3>A. Prinsip Perpindahan Kalor dan Metode LMTD</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Menerapkan persamaan perpindahan kalor menyeluruh ($\dot{Q} = U A \Delta T_{\text{lm}}$) untuk menganalisis ukuran dan kinerja evaporator serta kondensor. Batas: Tidak menurunkan korelasi bilangan Nusselt didih/kondensasi dua fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan persamaan perpindahan kalor menyeluruh ($\dot{Q} = U A \Delta T_{\text{lm}}$) untuk menganalisis ukuran dan kinerja evaporator serta kondensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien perpindahan kalor menyeluruh $U$ (W/(m$^2\cdot$K)).</li>
    <li>Perhitungan beda suhu rata-rata logaritmik (LMTD) untuk aliran berlawanan arah.</li>
    <li>Pengaruh luas permukaan bersirip (<em>fin</em>) pada sisi udara yang memiliki resistansi termal dominan.</li>
    <li>Dampak fouling (debu, kerak air, lapisan oli) terhadap penurunan $U$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisi udara pada koil pendingin dan kondensor umumnya memiliki koefisien konveksi jauh lebih rendah daripada sisi refrigeran mendidih/mengembun sehingga luas permukaan diperbesar memakai sirip aluminium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\dot{Q} = U A \Delta T_{\text{lm}}, \quad \Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensor berpendingin air membuang $\dot{Q} = 100\text{ kW}$ dengan $U = 1000\text{ W/(m}^2\cdot\text{K)}$, $\Delta T_1 = 15\text{ K}$, dan $\Delta T_2 = 5\text{ K}$: $\Delta T_{\text{lm}} = (15-5)/\ln(3) \approx 9{,}10\text{ K}$, sehingga luas $A = 100\,000/(1000 \times 9{,}10) \approx 11{,}0\text{ m}^2$. Latihan: berapa $A$ jika kerak menurunkan $U$ menjadi $750\text{ W/(m}^2\cdot\text{K)}$? Jawaban: $\approx 14{,}7\text{ m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan korelasi bilangan Nusselt didih/kondensasi dua fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh Subbab 6.B–E. [Rujukan: Stoecker & Jones (1982), Bab 12–13; Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan beda suhu aritmetika sederhana ketika rasio $\Delta T_1 / \Delta T_2 &gt; 2$.</p>
</details>
<details>
<summary><h3>B. Jenis Evaporator: Ekspansi Kering vs Banjir (Flooded)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Membandingkan evaporator <em>Direct Expansion</em> (DX) dengan evaporator <em>flooded</em> dari sisi perpindahan kalor, muatan refrigeran, dan pengembalian oli. Batas: Tidak membahas desain pelat <em>baffle</em> sisi air di dalam <em>shell-and-tube</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan evaporator <em>Direct Expansion</em> (DX) dengan evaporator <em>flooded</em> dari sisi perpindahan kalor, muatan refrigeran, dan pengembalian oli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaporator DX: seluruh cairan menguap di dalam pipa, <em>superheat</em> dikontrol TXV.</li>
    <li>Evaporator <em>flooded</em>: pipa direndam cairan penuh untuk koefisien transfer panas maksimum.</li>
    <li>Kelebihan DX: muatan refrigeran sedikit dan pengembalian oli lebih mudah.</li>
    <li>Aplikasi <em>flooded</em>: <em>chiller</em> besar dan pabrik es amonia industri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada evaporator DX, bagian akhir pipa dipenuhi uap kering (<em>superheat zone</em>) yang menurunkan $U$ rata-rata tetapi melindungi kompresor dari cairan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaporator <em>flooded</em> membutuhkan pemisah cairan (<em>surge drum</em>) di atas bundel pipa untuk menahan cairan agar tidak terbawa ke kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah <em>chiller</em> berpendingin udara menggunakan evaporator <em>flooded</em> alih-alih DX, nilai pendekatan suhu (<em>approach</em>) dapat dipersempit dari ~5 K menjadi ~1–2 K sehingga menaikkan suhu penguapan dan COP. Latihan: mana yang membutuhkan muatan refrigeran lebih besar? Jawaban: evaporator <em>flooded</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pelat <em>baffle</em> sisi air di dalam <em>shell-and-tube</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan kontrol katup pelampung Bab 7. [Rujukan: Stoecker & Jones (1982), Bab 13]</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai evaporator <em>flooded</em> tanpa prosedur pembuangan oli berkala di dasar bejana (<em>oil pot</em>).</p>
</details>
<details>
<summary><h3>C. Kondensor Berpendingin Udara vs Berpendingin Air</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Membandingkan biaya modal, konsumsi air, suhu kondensasi operasi, dan perawatan antara kondensor udara (<em>air-cooled</em>) dan air (<em>water-cooled</em>). Batas: Tidak membahas perhitungan termodinamika kurva <em>cooling tower</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan biaya modal, konsumsi air, suhu kondensasi operasi, dan perawatan antara kondensor udara (<em>air-cooled</em>) dan air (<em>water-cooled</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondensor udara: sederhana, tanpa air, tetapi suhu kondensasi tinggi mengikuti suhu bola kering ($T_{\text{db}}$).</li>
    <li>Kondensor air + <em>cooling tower</em>: suhu kondensasi jauh lebih rendah mendekati suhu bola basah ($T_{\text{wb}}$).</li>
    <li>Kondensor evaporatif: menggabungkan penyemprotan air dan kipas udara dalam satu unit.</li>
    <li>Kebutuhan pengolahan air (<em>water treatment</em>) guna mencegah kerak dan bakteri <em>Legionella</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di daerah beriklim tropis, suhu bola basah ($T_{\text{wb}} \approx 25\text{–}28\text{ }^\circ\text{C}$) lebih rendah 5–8 °C dari suhu bola kering siang hari ($32\text{–}35\text{ }^\circ\text{C}$), memberi keuntungan COP besar bagi kondensor air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pendekatan kondensor udara tipikal: $$T_{\text{cond}} \approx T_{\text{udara,masuk}} + (10\text{–}15\text{ K})$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu udara luar siang hari $35\text{ }^\circ\text{C}$, kondensor udara sering bekerja pada $T_{\text{cond}} = 48\text{ }^\circ\text{C}$, sedangkan sistem <em>water-cooled</em> dapat bekerja di $35\text{–}38\text{ }^\circ\text{C}$. Latihan: sebutkan dua biaya tambahan pada sistem <em>water-cooled</em>. Jawaban: air penambah (<em>makeup water</em>) dan bahan kimia pengendali kerak/biologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan termodinamika kurva <em>cooling tower</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan COP tinggi pada <em>chiller</em> sentrifugal gedung besar. [Rujukan: Stoecker & Jones (1982), Bab 12; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perawatan kerak kalsium pada pipa kondensor air sehingga suhu buang melonjak dalam beberapa bulan.</p>
</details>
<details>
<summary><h3>D. Defrosting (Pencairan Bunga Es) pada Evaporator Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Menjelaskan mengapa embun beku (<em>frost</em>) menumpuk pada koil bersuhu di bawah 0 °C dan membandingkan metode pencairannya. Batas: Tidak membahas konfigurasi pipa katup solenoid <em>hot-gas defrost</em> rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa embun beku (<em>frost</em>) menumpuk pada koil bersuhu di bawah 0 °C dan membandingkan metode pencairannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembekuan uap air ruang dingin pada sirip evaporator membentuk lapisan isolator termal.</li>
    <li>Penurunan aliran udara kipas dan suhu penguapan akibat hambatan bunga es.</li>
    <li>Metode <em>defrost</em>: udara ruang (<em>off-cycle</em>), pemanas listrik (<em>electric heater</em>), dan gas panas (<em>hot-gas defrost</em>).</li>
    <li>Energi tambahan pencairan es yang menjadi beban balik ke ruang dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan bunga es bertindak sebagai isolator yang memaksa suhu penguapan turun makin dalam untuk menyerap kalor sama, menurunkan COP secara progresif hingga siklus <em>defrost</em> dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengendalian <em>defrost</em> dapat berbasis waktu tetap (<em>timer</em>) atau berbasis kebutuhan (<em>demand defrost</em> dari sensor suhu koil atau beda tekanan udara).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Hot-gas defrost</em> menyalurkan sebagian gas panas dari sisi buang kompresor langsung ke evaporator sehingga lebih hemat energi dibanding memanaskan kawat resistif listrik pada instalasi <em>cold storage</em> besar. Latihan: mengapa <em>off-cycle defrost</em> tidak cocok untuk ruang beku $-20\text{ }^\circ\text{C}$? Jawaban: karena udara ruang tetap jauh di bawah titik lebur es ($0\text{ }^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi pipa katup solenoid <em>hot-gas defrost</em> rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Krusial bagi efisiensi <em>cold storage</em> pangan dan diagnosis Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 13]</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan drainase panci tetesan air <em>defrost</em> atau membiarkan pemanas saluran beku sehingga es meluap kembali ke kipas.</p>
</details>
<details>
<summary><h3>E. Penukar Kalor Pelat (PHE) dan Faktor Kekotoran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Memperkenalkan keunggulan penukar kalor pelat patri (<em>brazed plate heat exchanger</em>, BPHE) kompak serta dampak <em>fouling factor</em> ($R_f$). Batas: Tidak membahas perhitungan jatuh tekanan antar-pelat bergelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan keunggulan penukar kalor pelat patri (<em>brazed plate heat exchanger</em>, BPHE) kompak serta dampak <em>fouling factor</em> ($R_f$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Desain kompak dengan aliran turbulen tinggi memberi koefisien $U$ jauh di atas <em>shell-and-tube</em>.</li>
    <li>Muatan refrigeran sangat kecil sehingga lebih aman untuk refrigeran mudah terbakar.</li>
    <li>Keterbatasan BPHE: tidak dapat dibongkar mekanis untuk disikat (memerlukan <em>chemical cleaning</em>).</li>
    <li>Tambahan hambatan termal akibat <em>fouling factor</em> dalam perhitungan $U_{\text{desain}}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi termal kotoran menurunkan koefisien perpindahan kalor bersih ($U_{\text{bersih}}$) menjadi koefisien desain ($U_{\text{kotor}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\frac{1}{U_{\text{kotor}}} = \frac{1}{U_{\text{bersih}}} + R_{f,\text{dalam}} + R_{f,\text{luar}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $U_{\text{bersih}} = 2000\text{ W/(m}^2\cdot\text{K)}$ ($1/U = 5{,}0 \times 10^{-4}$) dan total $R_f = 1{,}5 \times 10^{-4}\text{ m}^2\cdot\text{K/W}$, maka $1/U_{\text{kotor}} = 6{,}5 \times 10^{-4}$ sehingga $U_{\text{kotor}} \approx 1538\text{ W/(m}^2\cdot\text{K)}$ (turun 23 persen). Latihan: berapa luas tambahan yang dibutuhkan agar $\dot{Q}$ tetap sama? Jawaban: naik ~30 persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan jatuh tekanan antar-pelat bergelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi penukar panas sistem kompak dan <em>chiller</em> modern. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982), Bab 12]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang BPHE dengan saringan air kasar sehingga serpihan padat menyumbat permanen celah sempit antar-pelat.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Perangkat Ekspansi (Throttling Devices)</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Perangkat Ekspansi (Throttling Devices): Menjelaskan prinsip kerja pipa kapiler tetap berdiameter kecil yang murah dan umum dipakai pada kulkas rumah tangga serta AC split kecil hingga Menjelaskan secara ringkas pembentukan dua fasa cepat saat tekanan turun mendadak di sepanjang bukaan katup ekspansi.</p>
<details>
<summary><h3>A. Pipa Kapiler pada Sistem Kecil</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Menjelaskan prinsip kerja pipa kapiler tetap berdiameter kecil yang murah dan umum dipakai pada kulkas rumah tangga serta AC split kecil. Batas: Tidak menyajikan diagram empiris panjang kapiler ASHRAE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja pipa kapiler tetap berdiameter kecil yang murah dan umum dipakai pada kulkas rumah tangga serta AC split kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan tekanan melalui gesekan viskos dan percepatan aliran dua fasa di pipa panjang sempit.</li>
    <li>Keunggulan: tanpa bagian bergerak, biaya sangat rendah, tekanan seimbang otomatis saat mati.</li>
    <li>Kelemahan: tidak mampu menyesuaikan diri terhadap variasi beban dan suhu luar lebar.</li>
    <li>Sensitivitas ekstrem terhadap penyumbatan kotoran dan uap air membeku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipa kapiler memiliki hambatan aliran tetap; saat suhu kondensor turun atau beban evaporasi berubah, sistem tidak dapat menahan <em>superheat</em> secara akurat seperti katup ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diameter dalam tipikal 0,6–2,0 mm dengan panjang 0,5–4 m tergantung jenis refrigeran dan kapasitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kulkas rumah tangga berdaya 150 W menggunakan pipa kapiler karena tekanan hisap dan buang segera seimbang ketika kompresor berhenti, memudahkan torsi <em>start</em> motor kecil. Latihan: mengapa filter-drier wajib dipasang sebelum pipa kapiler? Jawaban: mencegah serpihan las atau kristal es menyumbat lubang sempit kapiler.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan diagram empiris panjang kapiler ASHRAE.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan TXV dan EEV pada Subbab 7.B–C. [Rujukan: Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong pipa kapiler sembarangan saat perbaikan tanpa mengukur panjang dan diameter pengganti sesuai spesifikasi.</p>
</details>
<details>
<summary><h3>B. Katup Ekspansi Termostatik (TXV / TEV)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Menguraikan mekanisme pengaturan aliran otomatis berbasis suhu <em>superheat</em> keluar evaporator menggunakan <em>sensing bulb</em>. Batas: Tidak membahas kurva karakteristik kapasitas <em>orifice</em> pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme pengaturan aliran otomatis berbasis suhu <em>superheat</em> keluar evaporator menggunakan <em>sensing bulb</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga gaya kesetimbangan diafragma: tekanan <em>bulb</em> ($p_b$), tekanan evaporator ($p_e$), dan gaya pegas ($p_s$).</li>
    <li>Perbedaan TXV penyeimbang dalam (<em>internal equalizer</em>) vs luar (<em>external equalizer</em>).</li>
    <li>Cara membaca perubahan <em>superheat</em> saat beban ruang mendingin atau memanas.</li>
    <li>Kapan TXV <em>external equalizer</em> wajib dipakai (rugi tekan evaporator &gt; ~15–20 kPa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TXV menjaga derajat <em>superheat</em> uap keluar evaporator hampir konstan sehingga mencegah cairan masuk kompresor sekaligus memaksimalkan pemanfaatan luas pipa evaporator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kesetimbangan gaya diafragma: $$p_b = p_e + p_s$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan jenuh di dalam <em>sensing bulb</em> (misalnya R-134a pada $-4\text{ }^\circ\text{C}$) lebih besar daripada $p_e + p_s$ (setara $-10\text{ }^\circ\text{C}$ plus 6 K pegas), katup membuka lebih lebar untuk menambah cairan. Latihan: kapan <em>external equalizer</em> wajib dipasang? Jawaban: bila jatuh tekanan melintasi evaporator besar sehingga $p_e$ di mulut masuk jauh lebih tinggi dari $p_e$ di sisi keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva karakteristik kapasitas <em>orifice</em> pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pengukuran <em>superheat</em> Bab 4.C. [Rujukan: Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <em>sensing bulb</em> TXV di bagian bawah pipa hisap (terkena genangan oli) atau tanpa diisolasi sehingga pembacaan suhu salah.</p>
</details>
<details>
<summary><h3>C. Katup Ekspansi Elektronik (EEV)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Memperkenalkan EEV berpenggerak motor <em>stepper</em> yang dikendalikan mikrokontroler untuk sistem AC inverter, VRF, dan <em>chiller</em> efisiensi tinggi. Batas: Tidak membahas penyetelan parameter PID mikrokontroler EEV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan EEV berpenggerak motor <em>stepper</em> yang dikendalikan mikrokontroler untuk sistem AC inverter, VRF, dan <em>chiller</em> efisiensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor suhu dan tekanan terpisah mengirim sinyal ke papan kendali PID.</li>
    <li>Keunggulan: mampu menjaga <em>superheat</em> lebih rendah (3–5 K) secara stabil tanpa berosilasi.</li>
    <li>Kemampuan bekerja baik pada rentang tekanan kondensor lebar (termasuk musim sejuk atau beban rendah).</li>
    <li>Respon cepat saat kompresor inverter mengubah kecepatan putar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengontrol bukaan katup secara digital terpisah dari tekanan pegas mekanis, EEV dapat beroperasi pada <em>head pressure</em> lebih rendah sehingga menghemat daya kompresor secara nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi pembukaan umum mencapai 500 langkah (<em>steps</em>) motor <em>stepper</em> untuk pengaturan aliran presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan batas <em>superheat</em> aman dari 7 K (TXV) menjadi 4 K (EEV) meningkatkan area basah efektif evaporator sehingga suhu penguapan naik sedikit dan COP sistem membaik. Latihan: sebutkan satu risiko utama EEV dibanding TXV. Jawaban: ketergantungan pada keandalan sensor elektronik dan pasokan listrik kendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan parameter PID mikrokontroler EEV.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan kompresor inverter pada Bab 13. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel sensor tekanan/suhu EEV tanpa pemeriksaan kalibrasi sehingga katup terbuka penuh terus-menerus.</p>
</details>
<details>
<summary><h3>D. Katup Pelampung dan Pemilihan Perangkat Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Memperkenalkan <em>float valve</em> untuk evaporator banjir (<em>flooded</em>) dan menyusun kriteria pemilihan cepat antar-perangkat ekspansi. Batas: Tidak membahas tabel pemilihan <em>orifice</em> katalog pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan <em>float valve</em> untuk evaporator banjir (<em>flooded</em>) dan menyusun kriteria pemilihan cepat antar-perangkat ekspansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip <em>low-side float valve</em> untuk menjaga tinggi cairan di <em>surge drum</em> evaporator <em>flooded</em>.</li>
    <li>Prinsip <em>high-side float valve</em> untuk menjaga kondensor bebas genangan cairan.</li>
    <li>Kriteria pemilihan kapasitas berdasarkan beda tekanan ($\Delta p = p_{\text{cond}} - p_{\text{evap}}$).</li>
    <li>Bahaya <em>oversizing</em> katup ekspansi (<em>hunting</em> / osilasi aliran).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan ukuran <em>orifice</em> katup ekspansi harus sesuai kapasitas desain dan selisih tekanan kerja; katup terlalu besar menyebabkan buka-tutup ekstrem (<em>hunting</em>) yang merusak stabilitas <em>superheat</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aliran massa melewati bukaan katup: $$\dot{m} = C_d A_o \sqrt{2 \rho_l \Delta p}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>chiller</em> banjir amonia 200 TR, <em>low-side float valve</em> menjaga permukaan cairan di separator tetap stabil tanpa memerlukan <em>superheat</em> tinggi. Latihan: apa akibat memilih TXV berkapasitas dua kali lipat kebutuhan? Jawaban: katup mudah berosilasi (<em>hunting</em>) antara terlalu kering dan terlalu banjir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel pemilihan <em>orifice</em> katalog pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan empat komponen utama sebelum masuk ke modifikasi siklus Bab 8. [Rujukan: Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang katup ekspansi terlalu besar untuk 'cadangan masa depan' sehingga kontrol <em>superheat</em> tidak pernah stabil.</p>
</details>
<details>
<summary><h3>E. Aliran Kritis dan Flash Gas di Dalam Katup</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Menjelaskan secara ringkas pembentukan dua fasa cepat saat tekanan turun mendadak di sepanjang bukaan katup ekspansi. Batas: Tidak menurunkan persamaan kecepatan suara campuran dua fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas pembentukan dua fasa cepat saat tekanan turun mendadak di sepanjang bukaan katup ekspansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan tekanan memicu pendidihan sesaat (<em>flashing</em>) di dalam nosel atau kapiler.</li>
    <li>Peningkatan volume spesifik campuran secara tajam membatasi laju aliran (<em>choked flow</em>).</li>
    <li>Mengapa keberadaan gelembung gas <em>sebelum</em> katup memangkas kapasitas katup drastis.</li>
    <li>Pemeriksaan jendela kaca (<em>sight glass</em>) di pipa cairan sebelum katup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Katup ekspansi dirancang untuk mengalirkan 100 persen cairan (<em>solid liquid</em>) di sisi masuknya; munculnya uap sebelum katup mengurangi densitas fluida masuk dan memicu bunyi mendesis serta turunnya kapasitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerapatan rata-rata campuran turun tajam begitu kualitas uap $x &gt; 0$ sehingga $\dot{m}$ berkurang pada bukaan sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada <em>sight glass</em> pipa cairan tampak aliran gelembung terus-menerus pada beban penuh, penyebab umumnya adalah kurang muatan refrigeran atau kurangnya <em>subcooling</em>. Latihan: apa tanda visual bahwa <em>sight glass</em> dipenuhi cairan murni? Jawaban: tampilan bening tanpa gelembung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan kecepatan suara campuran dua fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai indikator diagnosis gangguan pada Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 14; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira munculnya gelembung di <em>sight glass</em> sesaat setelah kompresor mati menandakan sistem pasti kekurangan refrigeran.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Modifikasi Siklus: Subcooling dan Penukar Kalor Internal (SLHX)</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Modifikasi Siklus: Subcooling dan Penukar Kalor Internal (SLHX): Menjelaskan bagaimana memasang penukar kalor antara pipa cairan panas dari kondensor dan pipa uap dingin dari evaporator meningkatkan <em>subcooling</em> sekaligus melindungi kompresor hingga Menyintesis dampak pergeseran titik 1 dan titik 3 terhadap area kerja siklus, suhu buang, kapasitas, dan COP.</p>
<details>
<summary><h3>A. Prinsip Liquid-Line/Suction-Line Heat Exchanger (SLHX)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Menjelaskan bagaimana memasang penukar kalor antara pipa cairan panas dari kondensor dan pipa uap dingin dari evaporator meningkatkan <em>subcooling</em> sekaligus melindungi kompresor. Batas: Efisiensi SLHX bergantung sifat spesifik fluida; tidak menguntungkan pada semua refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana memasang penukar kalor antara pipa cairan panas dari kondensor dan pipa uap dingin dari evaporator meningkatkan <em>subcooling</em> sekaligus melindungi kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transfer panas dari cairan hangat (titik 3) ke uap dingin (titik 1).</li>
    <li>Pergeseran titik 3' ke kiri (menambah <em>subcooling</em>) dan titik 1' ke kanan (menambah <em>superheat</em>).</li>
    <li>Neraca energi penukar kalor: $h_3 - h_{3'} = h_{1'} - h_1$.</li>
    <li>Mengapa efek SLHX dapat menaikkan atau justru sedikit menurunkan COP tergantung jenis refrigeran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SLHX memindahkan kalor secara internal tanpa membuangnya ke luar: memperbesar efek refrigerasi sekaligus menaikkan suhu masuk kompresor sehingga volume spesifik $v_{1'}$ dan suhu buang ikut naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$q_L' = (h_1 - h_{3'}) = (h_1 - h_3) + (h_{1'} - h_1), \quad h_3 - h_{3'} = h_{1'} - h_1$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika SLHX memindahkan kalor sebesar $10\text{ kJ/kg}$ dari cairan ke uap pada refrigeran R-134a, efek refrigerasi naik dari $140$ ke $150\text{ kJ/kg}$ (~7,1 persen) dengan catatan kenaikan kerja kompresor sedikit lebih kecil sehingga COP total sering meningkat tipis (1–3 persen). Latihan: berapa $h_{3'}$ jika $h_3 = 256\text{ kJ/kg}$ dan $h_{1'} - h_1 = 12\text{ kJ/kg}$? Jawaban: $244\text{ kJ/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi SLHX bergantung sifat spesifik fluida; tidak menguntungkan pada semua refrigeran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi modifikasi siklus paling sederhana sebelum sistem bertingkat Bab 9. [Rujukan: Cengel dkk. (2019), Bab 11.4; Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang SLHX pada refrigeran bersuhu buang sudah sangat tinggi (seperti amonia) sehingga merusak pelumas dan katup kompresor.</p>
</details>
<details>
<summary><h3>B. Efektivitas SLHX dan Kriteria Kapan Menguntungkan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Menunjukkan pengaruh efektivitas termal SLHX serta perbedaan respons antara refrigeran ber-COP tinggi (R-134a) dan refrigeran bersuhu buang tinggi (amonia/R-32). Batas: Tidak membahas perhitungan faktor gesekan tambahan pada pipa hisap SLHX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan pengaruh efektivitas termal SLHX serta perbedaan respons antara refrigeran ber-COP tinggi (R-134a) dan refrigeran bersuhu buang tinggi (amonia/R-32).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efektivitas penukar kalor internal ($\varepsilon$).</li>
    <li>Peran SLHX untuk memastikan <em>liquid-free suction</em> dan mencegah pembentukan gelembung di pipa cairan.</li>
    <li>Keuntungan besar SLHX pada R-134a, R-404A, dan $\text{CO}_2$ transkritikal.</li>
    <li>Kerugian SLHX pada amonia ($NH_3$) dan R-22 akibat lonjakan suhu buang kompresor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SLHX menguntungkan COP apabila kenaikan efek refrigerasi relatif lebih besar daripada kenaikan kerja kompresi spesifik akibat naiknya volume spesifik gas hisap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\varepsilon = \frac{T_{1'} - T_1}{T_3 - T_1}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika gas keluar evaporator $T_1 = -10\text{ }^\circ\text{C}$, cairan keluar kondensor $T_3 = 40\text{ }^\circ\text{C}$, dan gas keluar SLHX $T_{1'} = 15\text{ }^\circ\text{C}$, maka $\varepsilon = (15 - (-10))/(40 - (-10)) = 25/50 = 0{,}50$ (50 persen). Latihan: hitung $T_{1'}$ jika $\varepsilon = 0{,}40$. Jawaban: $10\text{ }^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan faktor gesekan tambahan pada pipa hisap SLHX.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemilihan komponen di Bab 14. [Rujukan: Stoecker & Jones (1982), Bab 14; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tambahan jatuh tekanan pada sisi uap SLHX yang bisa menghapus seluruh keuntungan efisiensi.</p>
</details>
<details>
<summary><h3>C. Dedicated Mechanical Subcooling</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Memperkenalkan skema <em>subcooling</em> eksternal memakai siklus refrigerasi kecil terpisah pada suhu evaporasi menengah untuk meningkatkan kapasitas sistem suhu rendah. Batas: Tidak membahas kontrol beban dinamis <em>subcooler</em> saat musim dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan skema <em>subcooling</em> eksternal memakai siklus refrigerasi kecil terpisah pada suhu evaporasi menengah untuk meningkatkan kapasitas sistem suhu rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip memindahkan sebagian beban pendinginan cairan ke siklus ber-COP lebih tinggi.</li>
    <li>Keuntungan signifikan pada <em>rack</em> supermarket dan <em>cold storage</em> besar.</li>
    <li>Peningkatan kapasitas pendinginan utama tanpa memperbesar kompresor utama.</li>
    <li>Kompleksitas tambahan berupa dua sirkuit refrigeran terpisah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena siklus <em>subcooler</em> bekerja pada suhu penguapan lebih tinggi (misalnya +5 °C dibanding -25 °C), COP siklus <em>subcooler</em> jauh lebih tinggi sehingga total COP sistem meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahan kapasitas sistem utama: $$\Delta \dot{Q}_L = \dot{m}_{\text{utama}} (h_3 - h_{3'})$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laju massa sistem utama $0{,}20\text{ kg/s}$ dan <em>subcooler</em> menurunkan entalpi cairan dari $260$ menjadi $210\text{ kJ/kg}$, kapasitas sistem utama melonjak sebesar $0{,}20 \times 50 = 10\text{ kW}$. Latihan: mengapa COP gabungan meningkat? Jawaban: karena sebagian kalor dipompa memakai siklus <em>subcooler</em> ber-rasio tekanan jauh lebih rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol beban dinamis <em>subcooler</em> saat musim dingin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembahasan ke <em>economizer</em> pada Bab 9. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>subcooler</em> pada suhu terlalu rendah hingga memicu pembekuan oli atau rugi daya berlebih.</p>
</details>
<details>
<summary><h3>D. Kondensor Subcooling Terintegrasi dan Pengelolaan Udara</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Menjelaskan bagaimana sebagian pipa bagian bawah kondensor berfungsi sebagai zona <em>subcooling</em> alami. Batas: Tidak membahas prosedur penimbangan muatan refrigeran spesifik merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana sebagian pipa bagian bawah kondensor berfungsi sebagai zona <em>subcooling</em> alami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran refrigeran kondensor: <em>desuperheating</em> -> kondensasi dua fasa -> <em>subcooling</em> cairan.</li>
    <li>Pentingnya sirkuit bawah kondensor menerima udara luar paling dingin.</li>
    <li>Pengaruh kemiringan pipa dan jebakan cairan terhadap tingkat <em>subcooling</em>.</li>
    <li>Bahaya <em>overcharging</em> refrigeran demi mengejar <em>subcooling</em> berlebihan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengisi refrigeran terlalu banyak memang membanjiri bagian bawah kondensor sehingga <em>subcooling</em> naik, tetapi hal itu menyempitkan area kondensasi aktif dan menaikkan tekanan buang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan muatan ideal memberi <em>subcooling</em> stabil 3–7 K pada beban desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondensor berpendingin udara bertipe <em>microchannel</em>, saluran <em>subcooling</em> terpisah di baris bawah sering meningkatkan <em>subcooling</em> 4–6 K tanpa menaikkan tekanan buang. Latihan: sebutkan gejala <em>overcharging</em> refrigeran. Jawaban: <em>subcooling</em> sangat tinggi disertai lonjakan tekanan kondensor dan arus kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur penimbangan muatan refrigeran spesifik merek.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan diagnosis muatan refrigeran Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 12; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah muatan refrigeran terus-menerus hanya karena melihat tekanan hisap sedikit rendah.</p>
</details>
<details>
<summary><h3>E. Ringkasan Pengaruh Subcooling dan Superheat pada Diagram p-h</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Menyintesis dampak pergeseran titik 1 dan titik 3 terhadap area kerja siklus, suhu buang, kapasitas, dan COP. Batas: Hanya membahas efek termodinamika siklus tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyintesis dampak pergeseran titik 1 dan titik 3 terhadap area kerja siklus, suhu buang, kapasitas, dan COP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan visual titik 3 ke kiri (<em>subcooling</em>) vs titik 1 ke kanan (<em>superheat</em>).</li>
    <li>Dampak positif <em>subcooling</em> selalu menaikkan $q_L$ dan COP tanpa menaikkan suhu buang.</li>
    <li>Dampak ganda <em>superheat</em>: melindungi kompresor tetapi menaikkan suhu buang.</li>
    <li>Ringkasan praktik terbaik pengaturan pada sistem komersial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari sudut pandang termodinamika murni, <em>subcooling</em> cairan adalah peningkatan kinerja yang 'gratis' jika diperoleh dari udara/air lingkungan yang lebih dingin, sedangkan <em>superheat</em> harus dijaga secukupnya saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap penurunan $h_3$ sebesar $\Delta h$ menaikkan $q_L$ sebesar tepat $\Delta h$ tanpa mengubah $w_{\text{in}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu siklus awal memiliki $q_L = 135\text{ kJ/kg}$ dan $w_{\text{in}} = 45\text{ kJ/kg}$ ($\text{COP} = 3{,}00$), penambahan <em>subcooling</em> sebesar $9\text{ kJ/kg}$ menaikkan $q_L$ ke $144\text{ kJ/kg}$ dan $\text{COP}$ ke $144/45 = 3{,}20$ (+6,7 persen). Latihan: hitung persen kenaikan jika $\Delta h = 6\text{ kJ/kg}$. Jawaban: +4,4 persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas efek termodinamika siklus tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bekal untuk memahami sistem dua tingkat pada Bab 9. [Rujukan: Cengel dkk. (2019), Bab 11.4]</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan suhu cairan keluar kondensor dengan suhu jenuh kondensor saat menghitung <em>subcooling</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Kompresi Bertingkat (Two-Stage) dan Intercooling</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 6 subbab (A s.d. F) dengan fokus pada Kompresi Bertingkat (Two-Stage) dan Intercooling: Menjelaskan keterbatasan fisik kompresor satu tingkat saat perbedaan suhu ruang beku dan lingkungan sangat lebar ($T_{\text{evap}} &lt; -25\text{ }^\circ\text{C}$) hingga Membandingkan secara kuantitatif kenaikan COP, penurunan suhu buang, dan penghematan listrik antara siklus tunggal dan dua tingkat pada aplikasi <em>cold storage</em>.</p>
<details>
<summary><h3>A. Mengapa Rasio Tekanan Tinggi Membutuhkan Dua Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Menjelaskan keterbatasan fisik kompresor satu tingkat saat perbedaan suhu ruang beku dan lingkungan sangat lebar ($T_{\text{evap}} &lt; -25\text{ }^\circ\text{C}$). Batas: Hanya mengulas konfigurasi dua tingkat refrigeran tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan fisik kompresor satu tingkat saat perbedaan suhu ruang beku dan lingkungan sangat lebar ($T_{\text{evap}} &lt; -25\text{ }^\circ\text{C}$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan suhu buang merusak oli pelumas dan katup kompresor.</li>
    <li>Penurunan tajam efisiensi volumetrik ($\eta_v$) akibat ekspansi ruang rugi.</li>
    <li>Peningkatan rasio tekanan total ($r_p = p_H / p_L &gt; 7\text{–}10$).</li>
    <li>Pembagian kerja menjadi dua kompresor seri: tingkat rendah (LP) dan tingkat tinggi (HP).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membagi rasio tekanan total ke dua tahap, setiap kompresor hanya memikul akar kuadrat dari rasio tekanan total sehingga suhu buang tetap aman dan efisiensi volumetrik meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan antara (<em>intermediate pressure</em>) optimum teoretis: $$p_i = \sqrt{p_L \times p_H}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $p_L = 100\text{ kPa}$ dan $p_H = 1600\text{ kPa}$ ($r_p = 16$), tekanan antara optimum adalah $p_i = \sqrt{100 \times 1600} = 400\text{ kPa}$, sehingga masing-masing tingkat hanya memikul rasio tekanan $4:1$. Latihan: hitung $p_i$ untuk $p_L = 80\text{ kPa}$ dan $p_H = 1280\text{ kPa}$. Jawaban: $320\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas konfigurasi dua tingkat refrigeran tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan sistem kaskade dua refrigeran pada Bab 10. [Rujukan: Cengel dkk. (2019), Bab 11.6]</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu kompresor torak biasa bekerja pada rasio tekanan 15:1 untuk ruang pembekuan cepat (<em>blast freezer</em>).</p>
</details>
<details>
<summary><h3>B. Flash Chamber dan Penghapusan Flash Gas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Menjelaskan fungsi <em>flash chamber</em> di antara dua katup ekspansi untuk membuang uap kilat ke tekanan antara sebelum memasuki evaporator. Batas: Tidak membahas desain diameter bejana pemisah <em>flash chamber</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi <em>flash chamber</em> di antara dua katup ekspansi untuk membuang uap kilat ke tekanan antara sebelum memasuki evaporator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan campuran dua fasa setelah katup pertama menjadi cairan murni dan uap jenuh.</li>
    <li>Uap kilat langsung dihisap oleh kompresor tingkat tinggi (HP) tanpa melewati evaporator.</li>
    <li>Peningkatan laju aliran refrigeran cair efektif yang mendinginkan evaporator.</li>
    <li>Neraca massa antara aliran tingkat rendah ($\dot{m}_L$) dan tingkat tinggi ($\dot{m}_H$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membuang <em>flash gas</em> di tekanan antara menghemat kerja kompresi karena uap tersebut tidak perlu diekspansikan hingga tekanan terendah lalu dikompresi ulang dari dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi uap di <em>flash chamber</em>: $$x_6 = \frac{h_6 - h_{f6}}{h_{g6} - h_{f6}}, \quad \dot{m}_L = (1 - x_6) \dot{m}_H$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\dot{m}_H = 0{,}50\text{ kg/s}$ dan kualitas uap di <em>flash chamber</em> adalah $x_6 = 0{,}20$, maka hanya $\dot{m}_L = 0{,}80 \times 0{,}50 = 0{,}40\text{ kg/s}$ cairan murni yang masuk evaporator, sementara $0{,}10\text{ kg/s}$ uap langsung naik ke tahap HP. Latihan: berapa $\dot{m}_L$ jika $x_6 = 0{,}15$? Jawaban: $0{,}425\text{ kg/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain diameter bejana pemisah <em>flash chamber</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan dasar neraca massa <em>mixing chamber</em> pada Subbab 9.C. [Rujukan: Cengel dkk. (2019), Bab 11.6]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan laju aliran massa pada kompresor LP dan HP sama besar dalam sistem ber-<em>flash chamber</em>.</p>
</details>
<details>
<summary><h3>C. Open Intercooler (Direct Contact) vs Closed Intercooler</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Membandingkan pendinginan gas buang kompresor LP menggunakan kontak langsung cairan refrigeran (<em>flash intercooler</em>) versus koil tertutup. Batas: Tidak membahas kontrol level pelampung ganda di dalam <em>intercooler</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pendinginan gas buang kompresor LP menggunakan kontak langsung cairan refrigeran (<em>flash intercooler</em>) versus koil tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Open intercooler</em>: mendinginkan gas buang LP hingga mendekati uap jenuh di tekanan antara $p_i$.</li>
    <li><em>Closed intercooler</em>: memakai koil <em>subcooling</em> cairan bertekanan tinggi tanpa menurunkan tekanannya.</li>
    <li>Manfaat pendinginan gas buang LP: memperkecil kerja kompresor HP dan menurunkan suhu buang akhir.</li>
    <li>Kapan <em>closed intercooler</em> dipilih (untuk menjaga tekanan cairan penuh di lantai atas/jarak jauh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>open intercooler</em>, pencampuran langsung gas panas LP dengan cairan di tekanan antara menghasilkan efisiensi termal sangat tinggi karena tanpa beda suhu dinding pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca energi <em>mixing chamber</em> (adiabatik): $$\dot{m}_H h_9 = \dot{m}_L h_2 + (\dot{m}_H - \dot{m}_L) h_3$$ (dengan asumsi keadaan keluar $h_9$ jenuh atau diketahui).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan suhu gas masuk HP melalui <em>intercooling</em> menurunkan volume spesifik gas masuk sehingga kerja kompresor HP berkurang signifikan. Latihan: mana yang membutuhkan pompa/tekanan ekstra lebih kecil untuk mengalirkan cairan ke evaporator lantai jauh? Jawaban: <em>closed intercooler</em> (karena cairan tetap di tekanan tinggi $p_H$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol level pelampung ganda di dalam <em>intercooler</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan luas pada pabrik es dan <em>cold storage</em> amonia industri. [Rujukan: Stoecker & Jones (1982), Bab 16; Cengel dkk. (2019), Bab 11.6]</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor <em>superheat</em> buang LP saat menghitung neraca massa penguapan cairan pendingin di <em>intercooler</em>.</p>
</details>
<details>
<summary><h3>D. Economizer Port pada Kompresor Screw dan Scroll</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Memperkenalkan konsep <em>vapor injection</em> / <em>economizer</em> terintegrasi di dalam satu kompresor <em>screw</em> atau <em>scroll</em> modern. Batas: Tidak membahas penentuan posisi sudut bukaan port di bodi kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep <em>vapor injection</em> / <em>economizer</em> terintegrasi di dalam satu kompresor <em>screw</em> atau <em>scroll</em> modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang tengah (<em>economizer port</em>) menyuntikkan uap tekanan antara dari <em>flash tank</em> atau <em>subcooler</em>.</li>
    <li>Peningkatan kapasitas pendinginan dan COP mendekati sistem dua tingkat dengan hanya satu badan kompresor.</li>
    <li>Menurunkan suhu buang kompresor saat operasi suhu beku ekstrem.</li>
    <li>Banyak dipakai pada unit pompa kalor iklim dingin dan <em>chiller</em> <em>screw</em> modern.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknologi <em>economizer</em> memberikan manfaat termodinamika hampir setara dua kompresor terpisah dalam tapak ruang dan biaya investasi yang jauh lebih ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peningkatan kapasitas <em>refrigerating effect</em> dapat mencapai 15–30 persen pada rasio tekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kompresor <em>screw</em> 100 TR pada $-25\text{ }^\circ\text{C}$ yang dilengkapi <em>plate economizer</em> mampu menaikkan kapasitas sekaligus menjaga suhu buang aman tanpa menambah unit kompresor <em>booster</em>. Latihan: apa fungsi utama gas injeksi yang masuk ke tengah ruang ulir <em>screw</em>? Jawaban: menambah massa refrigeran terkompresi tekanan tinggi sekaligus mendinginkan gas buang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan posisi sudut bukaan port di bodi kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kompresor Bab 5.C dengan efisiensi bertingkat Bab 9. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jalur <em>economizer</em> harus tetap dibuka penuh saat beban ringan dan rasio tekanan sangat rendah.</p>
</details>
<details>
<summary><h3>E. Perhitungan Neraca Energi dan COP Sistem Dua Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Menyusun prosedur hitung langkah-demi-langkah untuk menentukan daya LP, daya HP, kapasitas total, dan COP sistem kompresi bertingkat lengkap. Batas: Menggunakan asumsi kondisi tunak dan adiabatik pada <em>flash chamber</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur hitung langkah-demi-langkah untuk menentukan daya LP, daya HP, kapasitas total, dan COP sistem kompresi bertingkat lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung tekanan antara $p_i$ dan baca semua entalpi pada $p_L, p_i, p_H$.</li>
    <li>Langkah 2: Hitung laju aliran massa evaporator $\dot{m}_L = \dot{Q}_L / (h_1 - h_8)$.</li>
    <li>Langkah 3: Terapkan neraca energi <em>flash/mixing chamber</em> untuk mencari $\dot{m}_H$.</li>
    <li>Langkah 4: Hitung $\dot{W}_{\text{total}} = \dot{m}_L w_{\text{LP}} + \dot{m}_H w_{\text{HP}}$ dan $\text{COP}_R$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan siklus tunggal, total daya kompresor adalah penjumlahan dua aliran massa yang berbeda ($\dot{m}_L$ di LP dan $\dot{m}_H$ di HP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{COP}_R = \frac{\dot{Q}_L}{\dot{W}_{\text{LP}} + \dot{W}_{\text{HP}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\dot{Q}_L = 100\text{ kW}$, $\dot{W}_{\text{LP}} = 18\text{ kW}$, dan $\dot{W}_{\text{HP}} = 27\text{ kW}$, maka $\text{COP}_R = 100/(18 + 27) \approx 2{,}22$. Latihan: jika tanpa <em>intercooler</em> sistem satu tingkat memerlukan $55\text{ kW}$, berapa persen penghematan daya? Jawaban: $(55-45)/55 \approx 18{,}2\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan asumsi kondisi tunak dan adiabatik pada <em>flash chamber</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum beralih ke sistem dua refrigeran (kaskade) pada Bab 10. [Rujukan: Cengel dkk. (2019), Contoh 11-5]</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\dot{Q}_L$ dengan $(w_{\text{LP}} + w_{\text{HP}})$ langsung tanpa membedakan $\dot{m}_L$ dan $\dot{m}_H$.</p>
</details>
<details>
<summary><h3>F. Contoh Perbandingan Kinerja Satu Tingkat vs Dua Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.F: Membandingkan secara kuantitatif kenaikan COP, penurunan suhu buang, dan penghematan listrik antara siklus tunggal dan dua tingkat pada aplikasi <em>cold storage</em>. Batas: Tarif dan jam operasi bersifat ilustratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan secara kuantitatif kenaikan COP, penurunan suhu buang, dan penghematan listrik antara siklus tunggal dan dua tingkat pada aplikasi <em>cold storage</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario pembanding: suhu penguapan $-30\text{ }^\circ\text{C}$ dan suhu kondensasi $+40\text{ }^\circ\text{C}$.</li>
    <li>Evaluasi suhu buang kompresor terhadap batas aman oli pelumas.</li>
    <li>Perbandingan ukuran total volume langkah kompresor.</li>
    <li>Analisis pengembalian biaya tambahan (<em>payback</em>) dari penghematan listrik tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada beda suhu penguapan–kondensasi di atas 60 K, penghematan energi sistem dua tingkat hampir selalu mengompensasi kenaikan investasi awal kompresor dan <em>flash tank</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan energi tahunan: $$\Delta E = (\dot{W}_{1\text{-tingkat}} - \dot{W}_{2\text{-tingkat}}) \times T_{\text{operasi}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>cold storage</em> beroperasi 7000 jam/tahun dengan penghematan daya $10\text{ kW}$, energi listrik dihemat sebesar $10 \times 7000 = 70\,000\text{ kWh/tahun}$. Latihan: berapa penghematan biaya jika tarif Rp1.500/kWh? Jawaban: Rp105 juta/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tarif dan jam operasi bersifat ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan justifikasi bisnis nyata atas modifikasi Bab 9. [Rujukan: Stoecker & Jones (1982), Bab 16; Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga beli unit awal tanpa menghitung biaya listrik 10–15 tahun operasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Sistem Refrigerasi Kaskade (Cascade Systems)</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Sistem Refrigerasi Kaskade (Cascade Systems): Menjelaskan arsitektur sistem kaskade yang menggabungkan dua siklus refrigerasi dengan dua jenis refrigeran berbeda melalui penukar kalor antara hingga Menguraikan aspek keselamatan dasar pada refrigeran suhu sangat rendah seperti titik beku fluida, tekanan diam (<em>standstill pressure</em>), dan oli pelumas.</p>
<details>
<summary><h3>A. Prinsip Kerja Dua Siklus Terpisah dengan Cascade Condenser</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Menjelaskan arsitektur sistem kaskade yang menggabungkan dua siklus refrigerasi dengan dua jenis refrigeran berbeda melalui penukar kalor antara. Batas: Tidak membahas sistem kaskade tiga tingkat (<em>cryogenic</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan arsitektur sistem kaskade yang menggabungkan dua siklus refrigerasi dengan dua jenis refrigeran berbeda melalui penukar kalor antara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus bawah (<em>low-temperature cycle</em>, LTC) menyerap kalor ruang sangat dingin.</li>
    <li>Siklus atas (<em>high-temperature cycle</em>, HTC) menyerap kalor buangan LTC melalui <em>cascade heat exchanger</em>.</li>
    <li>Peran refrigeran berbeda (misalnya $\text{CO}_2$ di bawah dan amonia/R-404A di atas).</li>
    <li>Rentang suhu operasi tipikal: $-40\text{ }^\circ\text{C}$ hingga $-100\text{ }^\circ\text{C}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukar kalor kaskade berperan sekaligus sebagai kondensor bagi siklus bawah dan evaporator bagi siklus atas, dengan selisih suhu pendekatan (<em>approach</em>) umumnya 3–5 K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca energi penukar kalor kaskade: $$\dot{m}_B (h_2 - h_3) = \dot{m}_A (h_5 - h_8)$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika siklus bawah membuang kalor $120\text{ kW}$ dengan perubahan entalpi $240\text{ kJ/kg}$ pada siklus atas, maka laju aliran massa siklus atas adalah $\dot{m}_A = 120/240 = 0{,}50\text{ kg/s}$. Latihan: jika kalor buangan naik menjadi $144\text{ kW}$, berapa $\dot{m}_A$? Jawaban: $0{,}60\text{ kg/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kaskade tiga tingkat (<em>cryogenic</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan terhadap sistem dua tingkat satu refrigeran Bab 9. [Rujukan: Cengel dkk. (2019), Bab 11.5]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua fluida refrigeran bercampur fisik di dalam penukar kalor kaskade.</p>
</details>
<details>
<summary><h3>B. Rasio Laju Aliran Massa dan Perhitungan COP Kaskade</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Menurunkan persamaan rasio massa antara siklus atas dan bawah serta menghitung COP keseluruhan sistem kaskade. Batas: Asumsi penukar kalor kaskade terisolasi sempurna dari udara luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan rasio massa antara siklus atas dan bawah serta menghitung COP keseluruhan sistem kaskade.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio massa: $\dot{m}_A / \dot{m}_B = (h_2 - h_3)/(h_5 - h_8)$.</li>
    <li>Total daya input: $\dot{W}_{\text{in}} = \dot{W}_{\text{LP}} + \dot{W}_{\text{HP}}$.</li>
    <li>Mengapa COP kaskade selalu sedikit dipengaruhi oleh beda suhu pendekatan <em>cascade HX</em>.</li>
    <li>Contoh pemilihan suhu kondensasi siklus bawah dan evaporasi siklus atas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kinerja sistem kaskade meningkat ketika suhu perantara berada dekat rata-rata geometrik suhu mutlak penguapan bawah dan kondensasi atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{COP}_{\text{kaskade}} = \frac{\dot{Q}_L}{\dot{W}_{\text{bawah}} + \dot{W}_{\text{atas}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\dot{Q}_L = 80\text{ kW}$, $\dot{W}_{\text{bawah}} = 22\text{ kW}$, dan $\dot{W}_{\text{atas}} = 28\text{ kW}$, maka $\text{COP}_{\text{kaskade}} = 80/(22 + 28) = 1{,}60$. Latihan: hitung total kalor yang dibuang ke lingkungan oleh kondensor atas. Jawaban: $80 + 50 = 130\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi penukar kalor kaskade terisolasi sempurna dari udara luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan neraca energi Bab 3 dengan multi-siklus. [Rujukan: Cengel dkk. (2019), Contoh 11-4]</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan selisih suhu 3–5 K pada <em>cascade heat exchanger</em> saat membaca suhu jenuh siklus atas dan bawah.</p>
</details>
<details>
<summary><h3>C. Keunggulan Sistem Kaskade NH3/CO2 di Industri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Menjelaskan mengapa kombinasi amonia (atas) dan $\text{CO}_2$ (bawah) menjadi standar industri pangan modern yang aman dan ramah lingkungan. Batas: Regulasi dan sifat lingkungan refrigeran dibahas lebih lanjut di Blueprint Buku 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kombinasi amonia (atas) dan $\text{CO}_2$ (bawah) menjadi standar industri pangan modern yang aman dan ramah lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amonia tetap terkurung di ruang mesin luar sehingga aman dari kebocoran ke ruang produksi.</li>
    <li>$\text{CO}_2$ tidak beracun (di kadar rendah), tidak mudah terbakar, dan sangat kompak di suhu rendah.</li>
    <li>Pengurangan drastis total muatan amonia di pabrik (<em>low-charge ammonia</em>).</li>
    <li>Kedua fluida merupakan refrigeran alami dengan ODP = 0 dan GWP sangat rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi $\text{NH}_3/\text{CO}_2$ menggabungkan efisiensi unggul amonia di suhu sedang dengan kerapatan uap tinggi serta tekanan positif $\text{CO}_2$ di suhu sangat rendah ($-35$ hingga $-50\text{ }^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $-40\text{ }^\circ\text{C}$, tekanan jenuh $\text{CO}_2$ masih positif (~1000 kPa), sedangkan amonia sudah masuk vakum (~72 kPa) yang rawan kebocoran udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik pengolahan ikan beku modern, sistem kaskade $\text{NH}_3/\text{CO}_2$ menekan ukuran pipa uap hisap suhu rendah menjadi jauh lebih kecil dibanding sistem amonia murni. Latihan: sebutkan satu risiko utama jika tekanan $\text{CO}_2$ terlalu rendah di bawah titik tripelnya. Jawaban: terbentuk es kering (<em>dry ice</em>) pada $-56{,}6\text{ }^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Regulasi dan sifat lingkungan refrigeran dibahas lebih lanjut di Blueprint Buku 50.</p>
  <h4>Keterkaitan</h4>
  <p>Mencerminkan transisi industri refrigerasi ramah lingkungan. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan sistem $\text{CO}_2$ saat listrik padam tanpa unit pendingin kecil (<em>standstill cooling</em>) atau katup pelepas tekan karena tekanan diam $\text{CO}_2$ cepat melonjak.</p>
</details>
<details>
<summary><h3>D. Kaskade versus Dua Tingkat: Panduan Pemilihan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Membandingkan kapan sebaiknya memilih sistem dua tingkat satu refrigeran dan kapan harus beralih ke sistem kaskade. Batas: Tidak membahas <em>auto-cascade</em> campuran zeotropik khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kapan sebaiknya memilih sistem dua tingkat satu refrigeran dan kapan harus beralih ke sistem kaskade.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua tingkat unggul untuk $-20\text{ }^\circ\text{C}$ s.d. $-40\text{ }^\circ\text{C}$ (tanpa rugi beda suhu <em>cascade HX</em>).</li>
    <li>Kaskade wajib untuk $-45\text{ }^\circ\text{C}$ s.d. $-80\text{ }^\circ\text{C}$ (vaksin, laboratorium, kriogenik awal).</li>
    <li>Keunggulan kaskade dalam membatasi muatan refrigeran beracun/mudah terbakar.</li>
    <li>Perbedaan kompleksitas kontrol dan ketersediaan suku cadang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade selalu menderita kehilangan efisiensi kecil akibat beda suhu 3–5 K di penukar kalor antara, sehingga hanya dipilih ketika satu refrigeran tunggal tidak lagi mampu bekerja aman atau efisien di seluruh rentang suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang suhu kritis $\approx -40\text{ }^\circ\text{C}$ sering menjadi batas keputusan antara dua tingkat dan kaskade.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>freezer</em> penyimpanan vaksin $-80\text{ }^\circ\text{C}$, satu jenis refrigeran tidak mungkin memenuhi tekanan positif sekaligus tekanan kondensasi wajar sehingga sistem kaskade mutlak diperlukan. Latihan: mengapa sistem dua tingkat tidak memerlukan dua jenis refrigeran? Jawaban: karena satu refrigeran masih bekerja stabil di seluruh rentang suhu $-35$ s.d. $+40\text{ }^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>auto-cascade</em> campuran zeotropik khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum beralih ke multi-evaporator pada Bab 11. [Rujukan: Cengel dkk. (2019), Bab 11.5–11.6]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sistem kaskade mahal hanya untuk <em>chiller</em> air $+5\text{ }^\circ\text{C}$ yang cukup ditangani siklus tunggal.</p>
</details>
<details>
<summary><h3>E. Kendala Titik Tripel, Pembekuan, dan Tekanan Diam</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Menguraikan aspek keselamatan dasar pada refrigeran suhu sangat rendah seperti titik beku fluida, tekanan diam (<em>standstill pressure</em>), dan oli pelumas. Batas: Tidak membahas kode desain bejana tekan ASME Section VIII.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan aspek keselamatan dasar pada refrigeran suhu sangat rendah seperti titik beku fluida, tekanan diam (<em>standstill pressure</em>), dan oli pelumas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas titik beku refrigeran bawah (misal titik tripel $\text{CO}_2$ pada $-56{,}6\text{ }^\circ\text{C}$).</li>
    <li>Kenaikan tekanan diam saat sistem berhenti dan suhu ruang mesin naik.</li>
    <li>Pemilihan oli pelumas ber-titik tuang (<em>pour point</em>) sangat rendah.</li>
    <li>Kebutuhan katup pengaman (<em>pressure relief valve</em>, PRV) pada kedua sisi tekanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada suhu operasi ekstrem rendah, oli pelumas yang mengental tidak dapat kembali ke kompresor dan dapat menyumbat saluran kapiler atau katup ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan uap jenuh $\text{CO}_2$ pada suhu ruang $25\text{ }^\circ\text{C}$ mencapai sekitar $64\text{ bar}$ ($6{,}4\text{ MPa}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ruang mesin bersuhu $30\text{ }^\circ\text{C}$, pipa $\text{CO}_2$ yang terhenti wajib dirancang menahan tekanan tinggi atau dilengkapi <em>auxiliary condensing unit</em> untuk menjaga tekanan tetap aman. Latihan: apa fungsi utama katup PRV pada sistem kaskade? Jawaban: membuang kelebihan tekanan secara aman saat terjadi pemanasan tak terduga atau kegagalan pendinginan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode desain bejana tekan ASME Section VIII.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung aspek keselamatan instalasi Bab 14 dan Bab 17. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa tembaga biasa tipis pada sirkuit $\text{CO}_2$ yang tidak tahan tekanan diam tinggi.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Sistem Multi-Evaporator dan Beban Suhu Berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Sistem Multi-Evaporator dan Beban Suhu Berbeda: Menjelaskan tata letak beberapa evaporator paralel yang melayani beberapa ruang dingin ber-suhu sama dengan satu kompresor bersama hingga Menyelesaikan satu soal neraca massa dan energi lengkap untuk dua evaporator berbeda suhu yang berbagi satu kompresor dan kondensor.</p>
<details>
<summary><h3>A. Multi-Evaporator pada Suhu Evaporasi Sama</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Menjelaskan tata letak beberapa evaporator paralel yang melayani beberapa ruang dingin ber-suhu sama dengan satu kompresor bersama. Batas: Tidak membahas pengaturan kapasitas inverter khusus VRF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan tata letak beberapa evaporator paralel yang melayani beberapa ruang dingin ber-suhu sama dengan satu kompresor bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi cairan melalui katup ekspansi terpisah di tiap evaporator.</li>
    <li>Pengaturan suhu tiap ruang memakai katup solenoid (<em>liquid-line solenoid valve</em>) dan termostat.</li>
    <li>Keseimbangan jatuh tekanan cabang pipa agar tidak terjadi aliran timpang.</li>
    <li>Penerapan pada deretan <em>display case</em> supermarket.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena seluruh evaporator bekerja pada tekanan isap yang sama, sistem ini sederhana secara perpipaan tetapi mengharuskan kompresor mampu mengikuti variasi beban total ketika sebagian katup solenoid menutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total laju aliran massa kompresor: $$\dot{m}_{\text{total}} = \sum_{i=1}^{n} \dot{m}_i = \sum_{i=1}^{n} \frac{\dot{Q}_{L,i}}{h_1 - h_4}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga ruang dingin paralel berkapasitas 5 kW, 8 kW, dan 7 kW dilayani bersama dengan $q_L = 140\text{ kJ/kg}$ membutuhkan $\dot{m}_{\text{total}} = 20/140 \approx 0{,}143\text{ kg/s}$. Latihan: jika ruang 8 kW sedang mencapai suhu setel dan solenoidnya menutup, berapa laju aliran massa baru? Jawaban: $12/140 \approx 0{,}086\text{ kg/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan kapasitas inverter khusus VRF.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sebelum memasuki sistem multi-suhu pada Subbab 11.B. [Rujukan: Stoecker & Jones (1982), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu katup ekspansi bersama untuk dua evaporator berbeda beban sehingga salah satu ruang banjir cairan.</p>
</details>
<details>
<summary><h3>B. Multi-Evaporator Berbeda Suhu dengan Katup EPR</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Menjelaskan penggunaan <em>Evaporator Pressure Regulator</em> (EPR) untuk melayani ruang suhu sedang (+4 °C) dan suhu rendah (-18 °C) memakai satu kompresor. Batas: Tidak membahas desain pegas internal katup EPR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penggunaan <em>Evaporator Pressure Regulator</em> (EPR) untuk melayani ruang suhu sedang (+4 °C) dan suhu rendah (-18 °C) memakai satu kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor bekerja pada tekanan terendah sesuai kebutuhan ruang beku ($p_L$).</li>
    <li>Katup EPR menahan tekanan di evaporator suhu sedang ($p_M &gt; p_L$) agar produk segar tidak membeku.</li>
    <li>Kerugian termodinamika akibat <em>throttling</em> uap di katup EPR.</li>
    <li>Pengaruhnya terhadap COP keseluruhan dibanding sistem terpisah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun hemat investasi awal (satu kompresor), seluruh uap dari ruang suhu sedang ikut diekspansikan turun ke tekanan terendah lalu dikompresi ulang sehingga menyebabkan pemborosan energi listrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kerugian meningkat seiring makin besarnya selisih suhu kedua ruang dan makin dominannya beban ruang suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika beban ruang sayur (+4 °C) adalah 20 kW dan ruang daging beku (-18 °C) hanya 3 kW, memaksa satu kompresor bekerja di -25 °C demi ruang kecil sangat tidak efisien. Latihan: komponen apa yang menjaga tekanan evaporator sayur tidak ikut turun? Jawaban: katup EPR (<em>Evaporator Pressure Regulator</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pegas internal katup EPR.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan solusi <em>booster/multi-rack</em> pada Subbab 11.C. [Rujukan: Stoecker & Jones (1982), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai katup EPR untuk ruang suhu tinggi yang bebannya jauh lebih besar daripada ruang suhu rendah.</p>
</details>
<details>
<summary><h3>C. Pemisahan Rack Kompresor dan Sistem Booster Supermarket</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Memperkenalkan arsitektur <em>booster rack</em> modern di supermarket yang memisahkan kompresi suhu sedang (MT) dan suhu rendah (LT) dengan kondensor bersama. Batas: Tidak membahas sistem transkritikal $\text{CO}_2$ <em>booster</em> detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan arsitektur <em>booster rack</em> modern di supermarket yang memisahkan kompresi suhu sedang (MT) dan suhu rendah (LT) dengan kondensor bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor LT memompa uap ruang beku ke saluran hisap kompresor MT (mirip dua tingkat).</li>
    <li>Kompresor MT menangani beban pendingin minuman/sayur sekaligus buangan gas LT.</li>
    <li>Penghematan energi besar dibanding sistem EPR satu kompresor.</li>
    <li>Kemudahan perawatan dengan unit kompresor paralel (<em>multiple compressors</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur <em>booster</em> menghilangkan kerugian <em>throttling</em> EPR dan memberi redundansi karena bila satu kompresor pada <em>rack</em> gagal, unit paralel lain tetap menjaga produk tidak rusak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total beban di kondensor bersama: $$\dot{Q}_{\text{cond}} = \dot{Q}_{\text{MT}} + \dot{Q}_{\text{LT}} + \dot{W}_{\text{MT}} + \dot{W}_{\text{LT}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\dot{Q}_{\text{MT}} = 60\text{ kW}$, $\dot{Q}_{\text{LT}} = 25\text{ kW}$, $\dot{W}_{\text{MT}} = 22\text{ kW}$, dan $\dot{W}_{\text{LT}} = 10\text{ kW}$, kapasitas kondensor minimum adalah $117\text{ kW}$. Latihan: berapa persentase porsi beban LT terhadap total kalor kondensor? Jawaban: $(25+10)/117 \approx 29{,}9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem transkritikal $\text{CO}_2$ <em>booster</em> detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep dua tingkat Bab 9 dalam skala ritel modern. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pipa kondensor bersama terlalu kecil tanpa menghitung akumulasi daya kedua kelompok kompresor.</p>
</details>
<details>
<summary><h3>D. Katup Penyeimbang Aliran dan Kontrol Solenoid Pump-Down</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Menjelaskan siklus <em>pump-down</em> otomatis saat termostat ruang tercapai untuk menyimpan refrigeran di penerima cairan dan mencegah <em>liquid floodback</em>. Batas: Tidak menyajikan diagram pengawatan relai kontrol <em>pump-down</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan siklus <em>pump-down</em> otomatis saat termostat ruang tercapai untuk menyimpan refrigeran di penerima cairan dan mencegah <em>liquid floodback</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Termostat menutup katup solenoid cairan saat suhu ruang tercapai.</li>
    <li>Kompresor terus berjalan memompa sisa uap dari evaporator hingga sakelar tekanan rendah (<em>low-pressure switch</em>) mematikannya.</li>
    <li>Mencegah migrasi cairan refrigeran ke karter oli kompresor selama fase mati.</li>
    <li>Kebutuhan <em>liquid receiver</em> berkapasitas cukup menampung seluruh muatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus <em>pump-down</em> sangat meningkatkan umur pakai kompresor karena menghilangkan risiko <em>cold start</em> yang penuh cairan refrigeran di ruang silinder dan bak oli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelan <em>cut-out</em> tekanan rendah umumnya sedikit di atas tekanan atmosfer agar udara luar tidak terisap bila ada kebocoran kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>cold room</em> 10 kW dengan R-404A, ketika suhu tercapai katup solenoid menutup sehingga kompresor mengosongkan evaporator dalam 20–40 detik sebelum sakelar LP memutus kontaktor. Latihan: mengapa <em>pump-down</em> tidak cocok untuk unit ber-pipa kapiler? Jawaban: karena tidak memiliki katup solenoid maupun tangki penampung cairan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan diagram pengawatan relai kontrol <em>pump-down</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan tata letak <em>receiver</em> Bab 14 dan keandalan Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kompresor yang menyala-mati berulang saat <em>pump-down</em> selalu normal, padahal bisa menandakan katup solenoid bocor.</p>
</details>
<details>
<summary><h3>E. Contoh Perhitungan Daya Sistem Multi-Evaporator</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Menyelesaikan satu soal neraca massa dan energi lengkap untuk dua evaporator berbeda suhu yang berbagi satu kompresor dan kondensor. Batas: Asumsi pencampuran adiabatik tanpa rugi kalor pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal neraca massa dan energi lengkap untuk dua evaporator berbeda suhu yang berbagi satu kompresor dan kondensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung laju massa masing-masing cabang $\dot{m}_1 = \dot{Q}_1 / q_{L1}$ dan $\dot{m}_2 = \dot{Q}_2 / q_{L2}$.</li>
    <li>Langkah 2: Jumlahkan laju massa total $\dot{m}_{\text{tot}} = \dot{m}_1 + \dot{m}_2$.</li>
    <li>Langkah 3: Hitung entalpi campuran uap masuk kompresor ($h_{\text{mix}}$).</li>
    <li>Langkah 4: Hitung daya kompresor total dan $\text{COP}$ gabungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi campuran adiabatik dua arus uap hisap ditentukan oleh rata-rata tertimbang laju massanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$h_{\text{mix}} = \frac{\dot{m}_1 h_1 + \dot{m}_2 h_2}{\dot{m}_1 + \dot{m}_2}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\dot{m}_1 = 0{,}06\text{ kg/s}$ ($h_1 = 390\text{ kJ/kg}$) dan $\dot{m}_2 = 0{,}04\text{ kg/s}$ ($h_2 = 405\text{ kJ/kg}$), maka $h_{\text{mix}} = (0{,}06 \times 390 + 0{,}04 \times 405)/0{,}10 = 396\text{ kJ/kg}$. Latihan: hitung $\dot{W}_{\text{in}}$ jika entalpi keluar kompresor $446\text{ kJ/kg}$. Jawaban: $0{,}10 \times (446-396) = 5{,}0\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi pencampuran adiabatik tanpa rugi kalor pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan memperlihatkan penerapan prinsip neraca Bab 3. [Rujukan: Stoecker & Jones (1982), Bab 16; Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika biasa $(h_1 + h_2)/2$ tanpa pembobotan laju aliran massa.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Sistem Pompa Kalor dan Katup Empat Arah</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Sistem Pompa Kalor dan Katup Empat Arah: Menjelaskan bagaimana siklus kompresi uap yang sama dapat berfungsi sebagai pendingin ruangan atau pemanas ruangan/air hanya dengan membalik arah aliran hingga Menyatukan perbedaan prioritas rekayasa antara mesin pendingin ruang, <em>chiller</em>, dan <em>heat pump</em> pemanas.</p>
<details>
<summary><h3>A. Prinsip Kerja Pompa Kalor (Heat Pump) Bolak-Balik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Menjelaskan bagaimana siklus kompresi uap yang sama dapat berfungsi sebagai pendingin ruangan atau pemanas ruangan/air hanya dengan membalik arah aliran. Batas: Tidak membahas <em>ground-source</em> (<em>geothermal</em>) heat pump secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana siklus kompresi uap yang sama dapat berfungsi sebagai pendingin ruangan atau pemanas ruangan/air hanya dengan membalik arah aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada mode pemanas, koil dalam ruang menjadi kondensor dan koil luar menjadi evaporator.</li>
    <li>Hubungan kinerja: $\text{COP}_{\text{HP}} = \dot{Q}_H / \dot{W}_{\text{in}} = \text{COP}_R + 1$.</li>
    <li>Mengapa pompa kalor selalu jauh lebih hemat dibanding pemanas listrik resistif (<em>electric heater</em>, COP = 1).</li>
    <li>Aplikasi tropis: <em>heat pump water heater</em> (pemanas air hotel dan rumah sakit).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemanas air listrik resistif hanya mengubah 1 kWh listrik menjadi 1 kWh panas, sedangkan <em>heat pump</em> menyerap panas udara sekitar sehingga 1 kWh listrik dapat menghasilkan 3–4 kWh air panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\dot{Q}_H = \text{COP}_{\text{HP}} \times \dot{W}_{\text{in}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>heat pump water heater</em> dengan $\text{COP}_{\text{HP}} = 3{,}8$ yang membutuhkan pemanasan air $19\text{ kW}$ hanya menarik daya listrik $19/3{,}8 = 5{,}0\text{ kW}$ (hemat $14\text{ kW}$ dibanding pemanas listrik biasa). Latihan: berapa $\text{COP}_R$ pendinginan udara gratis yang ikut dihasilkan? Jawaban: $3{,}8 - 1 = 2{,}8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>ground-source</em> (<em>geothermal</em>) heat pump secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali definisi awal Bab 1.B ke aplikasi nyata. [Rujukan: Cengel dkk. (2019), Bab 11.7]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pompa kalor melanggar hukum kekekalan energi karena panas dihasilkan lebih besar dari daya listrik masuk.</p>
</details>
<details>
<summary><h3>B. Katup Pembalik Empat Arah (Reversing Valve)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Memperkenalkan mekanisme mekanis katup empat arah (<em>4-way valve</em>) yang menukar fungsi evaporator dan kondensor tanpa mematikan sambungan pipa. Batas: Tidak menyajikan diagram potongan internal piston geser pilot katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan mekanisme mekanis katup empat arah (<em>4-way valve</em>) yang menukar fungsi evaporator dan kondensor tanpa mematikan sambungan pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat saluran utama: buang kompresor, hisap kompresor, koil dalam, dan koil luar.</li>
    <li>Penggerak pilot solenoid menggunakan selisih tekanan gas refrigeran sendiri.</li>
    <li>Alasan pentingnya dua alat ekspansi terpisah atau <em>bi-flow TXV/EEV</em>.</li>
    <li>Penggunaan <em>suction accumulator</em> untuk melindungi kompresor saat perpindahan mode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat katup pembalik berpindah posisi (misalnya saat mode <em>defrost</em> koil luar), tekanan transien dan potensi cairan kembali ke kompresor meningkat sesaat sehingga diperlukan proteksi <em>accumulator</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kedua posisi kerja katup, sisi buang kompresor selalu tetap menjadi buang dan sisi hisap selalu tetap menjadi hisap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>AC <em>heat pump</em> menggunakan katup 4-arah untuk mencairkan bunga es di unit <em>outdoor</em> selama beberapa menit dengan mengalihkan gas panas sementara ke luar ruangan. Latihan: mengapa pipa kapiler tunggal sederhana tidak optimal pada pompa kalor bolak-balik tanpa <em>check valve</em>? Jawaban: karena ukuran hambatan optimum mode pendingin dan pemanas sering berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan diagram potongan internal piston geser pilot katup.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pembalikan dengan <em>defrosting</em> Bab 6.D. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang katup pembalik dengan posisi pipa hisap miring ke bawah sehingga cairan masuk ke piston pilot.</p>
</details>
<details>
<summary><h3>C. Pemulihan Panas Buangan (Heat Recovery) pada Chiller</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Menjelaskan peluang memanfaatkan kalor buangan kondensor (<em>heat rejection</em>) untuk memanaskan air sanitasi hotel, kolam renang, atau proses industri. Batas: Tidak membahas perhitungan ukuran tangki penyimpanan air panas (<em>buffer tank</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peluang memanfaatkan kalor buangan kondensor (<em>heat rejection</em>) untuk memanaskan air sanitasi hotel, kolam renang, atau proses industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan <em>desuperheater</em> kecil di sisi buang kompresor untuk memanaskan air suhu 55–65 °C.</li>
    <li>Pemanasan penuh melalui <em>heat recovery chiller</em> yang bekerja simultan mendinginkan dan memanaskan.</li>
    <li>Definisi <em>Total Efficiency Ratio</em> (TER) = $(\dot{Q}_L + \dot{Q}_H)/\dot{W}_{\text{in}}$.</li>
    <li>Nilai ekonomi tinggi di hotel tropis dan rumah sakit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di hotel tropis yang membutuhkan AC sekaligus air panas mandi sepanjang tahun, membuang panas kondensor ke udara bebas sambil menyalakan <em>boiler</em> air panas adalah pemborosan energi ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{TER} = \frac{\dot{Q}_L + \dot{Q}_{H,\text{pulih}}}{\dot{W}_{\text{in}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah <em>chiller</em> menyerap $100\text{ kW}$ pendinginan, menarik daya $25\text{ kW}$, dan seluruh $125\text{ kW}$ panas kondensor dimanfaatkan untuk memanaskan air, maka $\text{TER} = (100+125)/25 = 9{,}0$. Latihan: hitung <em>TER</em> jika hanya $50\text{ kW}$ panas <em>desuperheater</em> yang dimanfaatkan. Jawaban: $(100+50)/25 = 6{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ukuran tangki penyimpanan air panas (<em>buffer tank</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan nilai ekonomi sistem pendingin gedung pada Bab 16. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>desuperheater</em> pada suhu air masuk terlalu dingin hingga mengembunkan seluruh gas dan mengganggu tekanan kondensasi.</p>
</details>
<details>
<summary><h3>D. Pengaruh Suhu Lingkungan terhadap Kinerja Heat Pump</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Menjelaskan keterbatasan fisik pompa kalor udara (<em>air-source heat pump</em>) saat suhu udara luar turun mendekati atau di bawah titik beku. Batas: Tidak membahas siklus $\text{CO}_2$ transkritikal khusus pemanas air 80 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan fisik pompa kalor udara (<em>air-source heat pump</em>) saat suhu udara luar turun mendekati atau di bawah titik beku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan kerapatan udara dan uap refrigeran pada suhu evaporator rendah.</li>
    <li>Pembentukan bunga es di koil luar menurunkan aliran udara dan COP.</li>
    <li>Penggunaan <em>auxiliary electric heater</em> hanya saat suhu luar ekstrem.</li>
    <li>Keunggulan stabilitas iklim tropis untuk <em>heat pump</em> air panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan iklim subtropis dingin, iklim tropis Indonesia bersuhu udara 24–34 °C sepanjang tahun membuat <em>heat pump</em> air panas bekerja pada titik efisiensi puncak tanpa perlu <em>defrost</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>COP pompa kalor turun seiring meningkatnya perbedaan suhu ($T_{\text{cond}} - T_{\text{evap}}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghasilkan air panas 55 °C, pompa kalor di Jakarta ($T_{\text{udara}} = 28\text{ }^\circ\text{C}$) memiliki selisih suhu jauh lebih kecil dibanding di iklim dingin ($5\text{ }^\circ\text{C}$) sehingga COP bisa melampaui 4,0. Latihan: mengapa suhu air panas terlalu tinggi (&gt;65 °C) menurunkan COP secara tajam? Jawaban: karena tekanan kondensasi dan kerja kompresor melonjak tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas siklus $\text{CO}_2$ transkritikal khusus pemanas air 80 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemilihan aplikasi lokal. [Rujukan: Cengel dkk. (2019), Bab 11.7]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pompa kalor ber-suhu desain rendah untuk menghasilkan uap air panas 85 °C yang di luar amplop kerja kompresor.</p>
</details>
<details>
<summary><h3>E. Ringkasan Perbedaan Fokus Desain Pendingin vs Pemanas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Menyatukan perbedaan prioritas rekayasa antara mesin pendingin ruang, <em>chiller</em>, dan <em>heat pump</em> pemanas. Batas: Menutup pembahasan modifikasi termodinamika sebelum masuk ke kontrol kapasitas Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan perbedaan prioritas rekayasa antara mesin pendingin ruang, <em>chiller</em>, dan <em>heat pump</em> pemanas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada <em>chiller</em>: fokus memaksimalkan $\dot{Q}_L$ dengan meminimalkan $T_{\text{cond}}$.</li>
    <li>Pada <em>heat pump</em>: fokus memaksimalkan $\dot{Q}_H$ dengan memaksimalkan $T_{\text{evap}}$ sumber panas.</li>
    <li>Batas suhu amplop operasi kompresor (<em>compressor operating envelope</em>).</li>
    <li>Pentingnya perhitungan beban ganda pada proyek <em>heat recovery</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh sistem pendingin dan pompa kalor tunduk pada hukum termodinamika yang sama; hanya tujuan produk energi utamanya ($Q_L$ vs $Q_H$) yang bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan penghubung: $$\text{COP}_{\text{HP}} = \text{COP}_R + 1$$ (saat seluruh rugi panas kompresor masuk ke kondensor).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu unit yang digunakan untuk memanaskan air 40 kW pada COP pemanasan 4,0 menyerap daya $10\text{ kW}$ dan sekaligus mampu mendinginkan udara sebesar $30\text{ kW}$. Latihan: jika rugi panas cangkang kompresor ke udara luar adalah 2 kW, berapa $\dot{Q}_H$ aktual? Jawaban: $38\text{ kW}$ (COP pemanasan aktual 3,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan modifikasi termodinamika sebelum masuk ke kontrol kapasitas Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12 dengan optimasi kontrol inverter Bab 13. [Rujukan: Cengel dkk. (2019), Bab 11.7]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>heat recovery</em> memberi air panas gratis tanpa memperhatikan kenaikan tekanan kondensasi jika suhu air target terlalu tinggi.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kendali Kapasitas dan Penghematan Energi Beban Parsial</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Kendali Kapasitas dan Penghematan Energi Beban Parsial: Membandingkan dua metode pengaturan kapasitas klasik: pemutusan hidup-mati (<em>on-off</em>) dan pengalihan gas panas (<em>hot-gas bypass</em>) hingga Menguraikan penyebab dan solusi siklus hidup-mati terlalu cepat (<em>short-cycling</em>) yang memperpendek umur kompresor dan kontaktor.</p>
<details>
<summary><h3>A. On-Off Cycling vs Hot-Gas Bypass</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Membandingkan dua metode pengaturan kapasitas klasik: pemutusan hidup-mati (<em>on-off</em>) dan pengalihan gas panas (<em>hot-gas bypass</em>). Batas: Tidak membahas <em>anti-short-cycle timer</em> pengawatan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua metode pengaturan kapasitas klasik: pemutusan hidup-mati (<em>on-off</em>) dan pengalihan gas panas (<em>hot-gas bypass</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>On-off cycling</em>: sederhana dan murah, tetapi memicu lonjakan arus <em>start</em> dan fluktuasi suhu ruang.</li>
    <li>Batas jumlah <em>start/hour</em> untuk melindungi motor kompresor dari panas berlebih.</li>
    <li><em>Hot-gas bypass</em>: menjaga tekanan hisap agar koil tidak membeku, namun sangat boros energi.</li>
    <li>Mengapa metode modern beralih ke <em>variable speed drive</em> (VSD).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hot-gas bypass</em> menurunkan kapasitas pendinginan efektif tanpa menurunkan daya kompresor secara proporsional karena gas panas tetap harus dipompa ulang melewati kompresor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kapasitas <em>on-off</em> memiliki rasio waktu jalan (<em>duty cycle</em>) $d = t_{\text{on}} / (t_{\text{on}} + t_{\text{off}})$, maka kapasitas rata-rata $\dot{Q}_{\text{rata}} \approx d \cdot \dot{Q}_{\text{penuh}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit 10 kW yang bekerja 12 menit hidup dan 8 menit mati memiliki <em>duty cycle</em> $d = 12/20 = 0{,}60$ sehingga memasok kapasitas rata-rata $6\text{ kW}$. Latihan: mengapa <em>hot-gas bypass</em> hanya dipakai sebagai pengaman beban sangat rendah? Jawaban: karena COP anjlok tajam selama <em>bypass</em> aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>anti-short-cycle timer</em> pengawatan elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan kendali inverter pada Subbab 13.B. [Rujukan: Stoecker & Jones (1982), Bab 15]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>hot-gas bypass</em> sebagai metode kendali beban utama sepanjang hari sehingga tagihan listrik membengkak.</p>
</details>
<details>
<summary><h3>B. Variable Speed Drive (Inverter / VSD) pada Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Menjelaskan keuntungan termodinamika dan listrik penggunaan kompresor berkecepatan putar variabel (inverter) pada beban parsial. Batas: Tidak membahas harmonisa listrik VFD atau filter EMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan termodinamika dan listrik penggunaan kompresor berkecepatan putar variabel (inverter) pada beban parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyesuaikan kecepatan kompresor tepat mengikuti laju beban panas ruang.</li>
    <li>Pengurangan rugi siklus <em>start/stop</em> dan stabilitas suhu ruang ($\pm 0{,}5\text{ K}$).</li>
    <li>Efek positif penukar panas menjadi 'relatif lebih besar' pada beban parsial sehingga COP justru naik.</li>
    <li>Pengenalan metrik beban parsial terintegrasi IPLV (<em>Integrated Part-Load Value</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem inverter yang bekerja di beban 50 persen, seluruh luas evaporator dan kondensor tetap terpakai untuk beban separuh sehingga suhu evaporasi naik, suhu kondensasi turun, dan efisiensi melonjak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pembobotan IPLV (AHRI): $$\text{IPLV} = 0{,}01 A + 0{,}42 B + 0{,}45 C + 0{,}12 D$$ (A=100%, B=75%, C=50%, D=25% beban).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem AC inverter yang bekerja di beban 50% (C) dan 75% (B) mencakup <strong&gt;87 persen</strong> dari bobot jam operasi tahunan dalam indeks IPLV. Latihan: jika $\text{COP}$ di titik A/B/C/D adalah 3,0 / 4,0 / 4,8 / 4,2, hitung nilai IPLV-COP. Jawaban: $0{,}03 + 1{,}68 + 2{,}16 + 0{,}504 = 4{,}37$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harmonisa listrik VFD atau filter EMC.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan EEV pada Bab 7.C dan analisis LCOE pada Bab 16. [Rujukan: ASHRAE (2021); Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kompresor inverter pada frekuensi sangat rendah di luar batas pelumasan pabrikan sehingga bantalan kekurangan oli.</p>
</details>
<details>
<summary><h3>C. Unloader Silinder dan Slide Valve</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Memperkenalkan mekanisme pengaturan kapasitas bertahap pada kompresor torak (<em>cylinder unloading</em>) dan kontinu pada <em>screw</em> (<em>slide valve</em>). Batas: Tidak membahas skematik katup solenoid <em>unloader</em> hidraulik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan mekanisme pengaturan kapasitas bertahap pada kompresor torak (<em>cylinder unloading</em>) dan kontinu pada <em>screw</em> (<em>slide valve</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Cylinder unloading</em>: menahan katup hisap terbuka agar silinder tertentu tidak memampatkan gas.</li>
    <li>Keuntungan langkah bertingkat (misal 25%–50%–75%–100%) tanpa inverter.</li>
    <li><em>Slide valve</em> pada kompresor <em>screw</em>: menggeser lubang <em>bypass</em> internal ke sisi hisap.</li>
    <li>Penurunan efisiensi mekanik relatif saat <em>slide valve</em> dibuka di bawah 40 persen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mekanisme <em>unloader</em> mekanik memungkinkan kompresor besar berkecepatan tetap menyesuaikan kapasitas tanpa mematikan motor, namun penurunan daya tidak seproporsional inverter pada beban sangat rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kompresor torak 4-silinder dengan dua grup <em>unloader</em> dapat melayani 50% dan 100% beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompresor <em>screw</em> berkapasitas beban parsial 30 persen, pemakaian VSD umumnya menghemat listrik jauh lebih besar dibanding sekadar menggeser <em>slide valve</em>. Latihan: sebutkan satu batas operasi <em>unloader</em> silinder torak. Jawaban: suhu gas buang dapat naik karena pendinginan oleh gas segar berkurang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skematik katup solenoid <em>unloader</em> hidraulik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan kendali kompresor pada Bab 5. [Rujukan: Stoecker & Jones (1982), Bab 11 & 15]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira daya listrik kompresor turun tepat setengah ketika <em>slide valve</em> disetel pada kapasitas 50 persen.</p>
</details>
<details>
<summary><h3>D. Floating Head Pressure Control</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Menjelaskan strategi penghematan listrik dengan membiarkan tekanan kondensasi turun mengikuti suhu udara/air luar saat dingin atau malam hari. Batas: Tidak membahas kontrol kipas kondensor EC (<em>electronically commutated</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan strategi penghematan listrik dengan membiarkan tekanan kondensasi turun mengikuti suhu udara/air luar saat dingin atau malam hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mengunci tekanan kondensasi tinggi sepanjang tahun memboroskan daya kompresor.</li>
    <li>Penurunan batas minimum $p_{\text{cond}}$ tetap memperhatikan beda tekanan minimum yang dibutuhkan TXV.</li>
    <li>Keunggulan pasangan <em>floating head pressure</em> dengan EEV (tidak membutuhkan $\Delta p$ besar).</li>
    <li>Pengaturan kecepatan kipas kondensor atau <em>cooling tower</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memanfaatkan udara malam atau musim hujan yang lebih sejuk untuk menurunkan tekanan kondensor dapat memangkas konsumsi daya kompresor secara nyata tanpa menambah beban ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan penghematan: setiap penurunan $T_{\text{cond}}$ sebesar 1 K menghemat daya kompresor sekitar 2–3 persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu kondensasi rata-rata malam hari turun 5 K dari 42 °C ke 37 °C, daya kompresor <em>chiller</em> 100 kW dapat turun sekitar 10–15 kW selama jam sejuk. Latihan: komponen apa yang paling rawan kehilangan kapasitas bila tekanan kondensasi turun terlalu rendah? Jawaban: katup ekspansi TXV mekanik akibat berkurangnya $\Delta p$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol kipas kondensor EC (<em>electronically commutated</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil analisis Bab 3.D. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tekanan kondensasi turun drastis di bawah batas minimum tanpa EEV sehingga evaporator kekurangan cairan.</p>
</details>
<details>
<summary><h3>E. Stabilitas Siklus dan Pencegahan Short-Cycling</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Menguraikan penyebab dan solusi siklus hidup-mati terlalu cepat (<em>short-cycling</em>) yang memperpendek umur kompresor dan kontaktor. Batas: Tidak membahas pemodelan dinamika kontrol PID termostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan penyebab dan solusi siklus hidup-mati terlalu cepat (<em>short-cycling</em>) yang memperpendek umur kompresor dan kontaktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab umum: unit terlalu besar (<em>oversized</em>), termostat <em>deadband</em> sempit, atau aliran udara terhalang.</li>
    <li>Dampak mekanis: arus <em>start</em> tinggi memanaskan lilitan motor dan merusak kontak listrik.</li>
    <li>Pengaturan <em>deadband</em> (histeresis) termostat dan <em>minimum off-time</em> (3–5 menit).</li>
    <li>Penggunaan <em>buffer tank</em> air dingin kecil pada <em>chiller</em> bervolume air rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Short-cycling</em> memaksa kompresor sering mulai dari kondisi diam sebelum efisiensi minyak dan tekanan sistem stabil, membuang energi sekaligus meningkatkan keausan mekanik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interval waktu siklus total: $t_{\text{siklus}} = t_{\text{on}} + t_{\text{off}}$; disarankan tidak melebihi ~6 siklus/jam pada unit besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>chiller</em> 50 kW dengan volume air pipa sangat kecil, menambahkan tangki penyangga (<em>buffer tank</em>) 500 liter memperpanjang waktu jalan kompresor dari 2 menit menjadi &gt;10 menit. Latihan: hitung kenaikan suhu air 500 kg ($c_p = 4{,}18\text{ kJ/(kg}\cdot\text{K)}$) dalam 5 menit jika beban masuk 10 kW. Jawaban: $\Delta T = (10 \times 300)/(500 \times 4{,}18) \approx 1{,}44\text{ K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan dinamika kontrol PID termostatik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke praktik pemeliharaan keandalan Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 15; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kapasitas unit pendingin 2 kali lebih besar dari beban puncak untuk 'aman' sehingga unit terus mengalami <em>short-cycling</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Komponen Bantu, Perpipaan, dan Manajemen Oli</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Komponen Bantu, Perpipaan, dan Manajemen Oli: Menjelaskan fungsi komponen pelindung utama di dalam sirkuit refrigerasi untuk menjaga kemurnian fluida dan keselamatan kompresor hingga Menyusun prosedur dasar instalasi bersih sebelum sistem dinyalakan untuk pertama kalinya (<em>commissioning</em>).</p>
<details>
<summary><h3>A. Filter-Drier, Sight Glass, dan Akumulator Hisap</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Menjelaskan fungsi komponen pelindung utama di dalam sirkuit refrigerasi untuk menjaga kemurnian fluida dan keselamatan kompresor. Batas: Tidak membahas standar kimia <em>molecular sieve</em> pengering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi komponen pelindung utama di dalam sirkuit refrigerasi untuk menjaga kemurnian fluida dan keselamatan kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Filter-drier</em> di pipa cairan: menyaring partikel logam dan menyerap kelembapan air (<em>desiccant</em>).</li>
    <li><em>Sight glass</em> dengan indikator kelembapan warna (hijau kering, kuning basah).</li>
    <li><em>Suction line accumulator</em>: menahan cairan agar tidak masuk ke kompresor.</li>
    <li><em>Oil separator</em>: menangkap oli kabut dari gas buang dan mengembalikannya ke karter kompresor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Air terlarut di dalam refrigeran dapat membeku di katup ekspansi, membentuk asam korosif bersama oli POE, dan menyebabkan kegagalan isolasi motor (<em>acid burnout</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator <em>sight glass</em> hanya akurat untuk mendeteksi gelembung cairan pada kondisi beban tunak stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah perbaikan kebocoran atau penggantian kompresor terbakar, <em>filter-drier</em> wajib selalu diganti baru (dan memakai tipe <em>burnout</em> bila ada asam). Latihan: sebutkan perbedaan fungsi <em>liquid receiver</em> dan <em>suction accumulator</em>. Jawaban: <em>receiver</em> menyimpan cairan berlebih di sisi tekanan tinggi, sedangkan <em>accumulator</em> mencegah cairan masuk kompresor di sisi tekanan rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kimia <em>molecular sieve</em> pengering.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman empat komponen utama Bab 5–7. [Rujukan: Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <em>filter-drier</em> terbalik arah panah alirannya sehingga kotoran yang tertahan dapat lepas kembali saat tekanan berubah.</p>
</details>
<details>
<summary><h3>B. Perpipaan Refrigeran dan Kecepatan Aliran Pengembali Oli</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Menjelaskan prinsip kemiringan pipa dan ukuran diameter pipa vertikal (<em>riser</em>) agar oli pelumas selalu kembali lancar ke kompresor. Batas: Tidak menyajikan tabel ukuran pipa tembaga ASHRAE lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kemiringan pipa dan ukuran diameter pipa vertikal (<em>riser</em>) agar oli pelumas selalu kembali lancar ke kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan pipa horizontal searah aliran gas menuju kompresor (~1 cm per 1–2 m).</li>
    <li>Kecepatan gas minimum di <em>suction riser</em> vertikal agar oli terangkat naik melawan gravitasi.</li>
    <li>Pemasangan perangkap oli (<em>oil trap / U-trap</em>) di dasar pipa hisap vertikal panjang.</li>
    <li>Sistem <em>double suction riser</em> untuk beban yang berubah lebar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Oli pelumas tidak menguap di evaporator seperti refrigeran; oli harus diseret secara mekanis oleh kecepatan gas uap di pipa hisap kembali ke kompresor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: rugi tekanan pipa cairan dan hisap dijaga setara $\Delta T_{\text{sat}} \le 1\text{ K}$ (tanpa membuat pipa terlalu besar hingga kecepatan pengembalian oli gagal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pipa hisap vertikal dibuat terlalu lebar demi memangkas rugi gesekan, kecepatan gas turun pada beban parsial sehingga oli menumpuk di evaporator dan kompresor kekurangan pelumasan (<em>oil starvation</em>). Latihan: mengapa <em>P-trap</em> dipasang di dasar <em>suction riser</em>? Jawaban: membantu mengumpulkan oli agar terpercik dan terbawa naik oleh kecepatan gas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan tabel ukuran pipa tembaga ASHRAE lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan dampak rugi tekanan pipa dari Bab 4.E. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa hisap menanjak tanpa perangkap oli pada instalasi unit <em>outdoor</em> jauh di atas <em>indoor</em>.</p>
</details>
<details>
<summary><h3>C. Insulasi Pipa dan Pencegahan Kondensasi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Menjelaskan tujuan mengisolasi pipa hisap dingin serta cara menentukan ketebalan insulasi agar tidak terjadi pengembunan air di permukaan luar pipa. Batas: Tidak membahas perhitungan konduksi radial silinder multilayer penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan tujuan mengisolasi pipa hisap dingin serta cara menentukan ketebalan insulasi agar tidak terjadi pengembunan air di permukaan luar pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ganda insulasi: menekan <em>unwanted superheat</em> dan mencegah tetesan air kondensasi (<em>sweating</em>).</li>
    <li>Pemilihan material sel tertutup (<em>closed-cell elastomeric foam</em>).</li>
    <li>Pentingnya penutup uap (<em>vapor barrier</em>) dan lem sambungan rapat.</li>
    <li>Mengapa pipa buang panas kompresor umumnya tidak diisolasi (kecuali perlindungan sentuh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan luar insulasi harus selalu bersuhu sedikit di atas suhu titik embun (<em>dew point</em>) udara sekitar agar uap air ruangan tidak mengembun dan membasahi plafon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketebalan insulasi ditentukan oleh selisih suhu pipa terhadap udara, konduktivitas termal insulasi ($k$), dan kelembapan relatif (RH) ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iklim tropis Indonesia ($T = 30\text{ }^\circ\text{C}$, RH = 80%, titik embun $\approx 26\text{ }^\circ\text{C}$), pipa hisap bersuhu $5\text{ }^\circ\text{C}$ wajib memakai insulasi sel tertutup tebal minimal 19–25 mm dengan sambungan tertutup rapat. Latihan: mengapa insulasi terbuka pori tidak cocok untuk pipa dingin? Jawaban: uap air menembus masuk, mengembun di dalam, dan merusak nilai isolasi termal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan konduksi radial silinder multilayer penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pemborosan kapasitas dari <em>unwanted superheat</em> Bab 4.C. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan celah sambungan insulasi tanpa lem sehingga air menetes kontinu dan menimbulkan korosi di bawah insulasi.</p>
</details>
<details>
<summary><h3>D. Liquid Receiver dan Ruang Ekspansi Muatan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Menjelaskan fungsi tangki penampung cairan (<em>liquid receiver</em>) untuk menampung variasi muatan sistem dan memfasilitasi operasi <em>pump-down</em>. Batas: Tidak membahas regulasi sertifikasi bejana tekan nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi tangki penampung cairan (<em>liquid receiver</em>) untuk menampung variasi muatan sistem dan memfasilitasi operasi <em>pump-down</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga pasokan cairan murni stabil ke katup ekspansi di segala kondisi beban.</li>
    <li>Kapasitas keamanan: tidak boleh terisi 100 persen penuh cairan pada suhu ruang maksimum.</li>
    <li>Pemasangan katup pengaman (<em>PRV</em>) dan katup servis isolasi.</li>
    <li>Mengapa <em>receiver</em> biasanya tidak dibutuhkan pada sistem ber-pipa kapiler kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cairan refrigeran memuai tajam saat suhu naik; tangki <em>receiver</em> selalu disisakan ruang uap bebas (minimal ~20 persen) untuk mencegah lonjakan tekanan hidrostatik yang dapat meledakkan tangki.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas desain umum <em>receiver</em>: minimal 80 persen total muatan sistem pada batas volume pengisian aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem dengan muatan total 100 kg refrigeran ($\rho_l = 1200\text{ kg/m}^3$, volume cair $83{,}3\text{ L}$), ukuran <em>receiver</em> minimum yang aman terhadap batas pengisian 80% adalah $83{,}3 / 0{,}80 \approx 104\text{ L}$. Latihan: berapa batas pengisian maksimum tangki 150 L tersebut? Jawaban: $120\text{ L}$ cairan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi sertifikasi bejana tekan nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang operasi <em>pump-down</em> pada Subbab 11.D. [Rujukan: Stoecker & Jones (1982), Bab 14]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi penuh 100 persen tangki <em>receiver</em> dengan cairan saat servis sehingga tidak ada ruang ekspansi termal.</p>
</details>
<details>
<summary><h3>E. Evakuasi Vakum, Uji Kebocoran, dan Pengisian Refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Menyusun prosedur dasar instalasi bersih sebelum sistem dinyalakan untuk pertama kalinya (<em>commissioning</em>). Batas: Hanya mencakup garis besar prosedur; praktik keselamatan refrigeran mudah terbakar dibahas di Buku 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur dasar instalasi bersih sebelum sistem dinyalakan untuk pertama kalinya (<em>commissioning</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Uji tekan kebocoran memakai nitrogen kering (bukan oksigen!).</li>
    <li>Langkah 2: Evakuasi vakum dalam (target $\le 500\text{ micron}$) untuk membuang udara dan uap air.</li>
    <li>Langkah 3: Uji tahan vakum (<em>decay test</em>) memastikan tidak ada kebocoran mikro.</li>
    <li>Langkah 4: Pengisian refrigeran terukur menggunakan timbangan digital (cairan untuk campuran blend).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Udara adalah gas tak terkondensasi (<em>non-condensable gas</em>) yang akan menumpuk di kondensor, menaikkan tekanan buang secara permanen, dan memboroskan daya listrik kompresor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi satuan vakum: $$500\text{ micron} = 0{,}5\text{ mmHg} \approx 66{,}7\text{ Pa (absolut)}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tekanan vakum 500 micron, air mendidih pada suhu di bawah $0\text{ }^\circ\text{C}$ sehingga seluruh kelembapan sisa di pipa menguap dan terbuang oleh pompa vakum. Latihan: mengapa oksigen terkompresi dilarang keras dipakai untuk uji kebocoran? Jawaban: berisiko meledak hebat saat bereaksi dengan oli kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup garis besar prosedur; praktik keselamatan refrigeran mudah terbakar dibahas di Buku 50.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan keberhasilan operasi awal dan mencegah masalah Bab 17. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>purging</em> singkat memakai refrigeran alih-alih evakuasi pompa vakum sehingga udara dan air tetap tertinggal.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Analisis Eksergi dan Optimalisasi Siklus</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Analisis Eksergi dan Optimalisasi Siklus: Memperkenalkan konsep eksergi (energi berguna maksimum) untuk melokalisasi komponen mana dalam siklus pendingin yang paling banyak membuang potensi efisiensi hingga Menyusun alur kerja 5 langkah untuk mengaudit sistem refrigerasi eksisting memakai analisis energi dan eksergi.</p>
<details>
<summary><h3>A. Pengertian Eksergi dan Penghancuran Eksergi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Memperkenalkan konsep eksergi (energi berguna maksimum) untuk melokalisasi komponen mana dalam siklus pendingin yang paling banyak membuang potensi efisiensi. Batas: Tidak menurunkan persamaan eksergi kimiawi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep eksergi (energi berguna maksimum) untuk melokalisasi komponen mana dalam siklus pendingin yang paling banyak membuang potensi efisiensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan neraca energi (kekal) dan neraca eksergi (selalu berkurang akibat ireversibilitas).</li>
    <li>Hubungan penghancuran eksergi dengan pembangkitan entropi: $\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$.</li>
    <li>Mengidentifikasi urutan ireversibilitas komponen: kompresor, katup ekspansi, kondensor, evaporator.</li>
    <li>Penggunaan suhu lingkungan referensi ($T_0$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis energi (COP) hanya memberi tahu <em>seberapa baik</em> keseluruhan sistem bekerja, sedangkan analisis eksergi menunjukkan <em>di komponen mana</em> perbaikan paling berdampak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}} = T_0 \dot{m} \left(\sum s_{\text{out}} - \sum s_{\text{in}} - \frac{q}{T_b}\right)$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembangkitan entropi total sebuah katup ekspansi adalah $\dot{S}_{\text{gen}} = 0{,}015\text{ kW/K}$ pada suhu lingkungan $T_0 = 300\text{ K}$, maka penghancuran eksergi adalah $\dot{X}_{\text{dest}} = 300 \times 0{,}015 = 4{,}5\text{ kW}$ (setara tambahan kerja kompresor). Latihan: berapa $\dot{X}_{\text{dest}}$ jika suhu lingkungan $310\text{ K}$? Jawaban: $4{,}65\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan eksergi kimiawi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam indikator efisiensi hukum kedua dari Bab 1.E. [Rujukan: Cengel dkk. (2019), Bab 8 & 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen ber-rugi kalor kecil pasti bebas ireversibilitas, padahal katup ekspansi adiabatik justru memiliki penghancuran eksergi besar.</p>
</details>
<details>
<summary><h3>B. Penghancuran Eksergi pada Empat Komponen Utama</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Menghitung dan membandingkan porsi penghancuran eksergi di kompresor, katup ekspansi, kondensor, dan evaporator pada satu siklus nyata. Batas: Tidak membahas <em>thermoeconomic optimization</em> biaya per kW eksergi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan porsi penghancuran eksergi di kompresor, katup ekspansi, kondensor, dan evaporator pada satu siklus nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor: rugi gesekan internal gas dan ketidaksempurnaan mekanik.</li>
    <li>Katup ekspansi: ekspansi isentalpik bebas tanpa menghasilkan kerja.</li>
    <li>Kondensor dan evaporator: perpindahan kalor melintasi selisih suhu hingga ($\Delta T$).</li>
    <li>Langkah prioritas perbaikan: menaikkan $\eta_s$ kompresor dan memperkecil $\Delta T$ penukar panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Gouy–Stodola menegaskan bahwa seluruh potensi penghematan kerja kompresor berasal dari menekan pembangkitan entropi di keempat komponen secara proporsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total daya listrik yang dibutuhkan = daya minimum Carnot + jumlah penghancuran eksergi seluruh komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada siklus kompresi uap tipikal, kompresor dan katup ekspansi sering menyumbang 50–70 persen dari total penghancuran eksergi, sedangkan sisa 30–50 persen berasal dari selisih suhu kondensor dan evaporator. Latihan: komponen mana yang dapat dikurangi ireversibilitasnya dengan memperbesar luas penukar panas? Jawaban: kondensor dan evaporator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>thermoeconomic optimization</em> biaya per kW eksergi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi nilai tambah <em>subcooling</em> dan <em>intercooling</em>. [Rujukan: Cengel dkk. (2019), Bab 11.4]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecilkan ukuran kondensor untuk menghemat modal awal padahal justru melipatgandakan penghancuran eksergi seumur hidup.</p>
</details>
<details>
<summary><h3>C. Dampak Beda Suhu Pendekatan (Approach Temperature)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Menunjukkan secara kuantitatif hubungan antara ukuran fisik penukar panas, selisih suhu pendekatan, dan efisiensi siklus. Batas: Tidak membahas pemodelan optimasi numerik kurva biaya penukar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara kuantitatif hubungan antara ukuran fisik penukar panas, selisih suhu pendekatan, dan efisiensi siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>approach temperature</em> pada evaporator dan kondensor air.</li>
    <li>Pertukaran biaya: memperkecil <em>approach</em> dari 5 K menjadi 2 K membutuhkan penukar panas jauh lebih luas.</li>
    <li>Keuntungan efisiensi jangka panjang pada gedung berjam operasi tinggi.</li>
    <li>Titik optimum biaya total (investasi + listrik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penyempitan beda suhu <em>approach</em> sebesar 1 K pada evaporator atau kondensor menggeser siklus lebih dekat ke persegi Carnot ideal dan langsung memangkas kerja kompresor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: penghematan energi gabungan dari <em>approach</em> lebih ketat sering mencapai 2–3 persen per derajat kelvin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan <em>approach</em> kondensor dari 6 K menjadi 2 K menaikkan luas dan harga kondensor, namun pada <em>chiller</em> rumah sakit yang berjalan 8000 jam/tahun penghematan listrik sering mengembalikan biaya tambahan dalam 2–3 tahun. Latihan: apa dampak <em>fouling</em> kotoran terhadap <em>approach temperature</em>? Jawaban: memperlebar <em>approach</em> sehingga COP turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan optimasi numerik kurva biaya penukar panas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori LMTD Bab 6.A dengan keekonomian Bab 16. [Rujukan: Stoecker & Jones (1982), Bab 12–13]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengorbankan luas penukar panas demi harga beli awal paling murah pada sistem industri 24 jam.</p>
</details>
<details>
<summary><h3>D. Perbandingan Kinerja Antar-Arsitektur Siklus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Menyusun perbandingan terpadu efisiensi hukum kedua ($\eta_{\text{II}}$) dari siklus tunggal, SLHX, dua tingkat, hingga kaskade. Batas: Hanya mencakup perbandingan siklus kompresi uap mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun perbandingan terpadu efisiensi hukum kedua ($\eta_{\text{II}}$) dari siklus tunggal, SLHX, dua tingkat, hingga kaskade.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus tunggal sederhana: praktis dan murah untuk beda suhu sedang.</li>
    <li>Siklus dengan SLHX: peningkatan tipis pada refrigeran sesuai.</li>
    <li>Dua tingkat + <em>intercooler</em>: efisiensi tinggi untuk suhu beku dalam.</li>
    <li>Kaskade: solusi wajib pada suhu sangat rendah di bawah $-45\text{ }^\circ\text{C}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu arsitektur siklus yang terbaik di segala kondisi suhu; pilihan terbaik meminimalkan biaya siklus hidup (LCC) sembari menjaga suhu buang kompresor tetap aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan arsitektur mempertimbangkan rasio tekanan $r_p$, suhu buang $T_2$, kapasitas $\dot{Q}_L$, dan jam operasi tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada beda suhu 35 K (<em>air conditioning</em>), siklus tunggal ber-inverter sudah sangat optimal; pada beda suhu 70 K (<em>blast freezer</em>), siklus dua tingkat ber-<em>flash chamber</em> unggul jauh secara efisiensi dan keandalan. Latihan: sebutkan satu keunggulan siklus kaskade dibanding dua tingkat. Jawaban: dapat memakai dua refrigeran berbeda sesuai rentang tekanan terbaik masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup perbandingan siklus kompresi uap mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis keseluruhan Bab 3, 4, 8, 9, dan 10. [Rujukan: Cengel dkk. (2019), Bab 11.3–11.6]</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan arsitektur rumit berbiaya tinggi untuk aplikasi kecil berjam operasi singkat.</p>
</details>
<details>
<summary><h3>E. Ringkasan Langkah Analisis Eksergi Praktis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Menyusun alur kerja 5 langkah untuk mengaudit sistem refrigerasi eksisting memakai analisis energi dan eksergi. Batas: Tidak menggantikan jasa audit energi bersertifikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun alur kerja 5 langkah untuk mengaudit sistem refrigerasi eksisting memakai analisis energi dan eksergi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Ukur $p_1, T_1, p_2, T_2, p_3, T_3$ dan daya listrik aktual.</li>
    <li>Langkah 2: Hitung sifat termodinamika ($h, s$) dari satu datum tunggal.</li>
    <li>Langkah 3: Hitung laju massa $\dot{m}$, $\dot{Q}_L$, dan $\text{COP}_{\text{aktual}}$.</li>
    <li>Langkah 4: Hitung $\dot{X}_{\text{dest}}$ tiap komponen dan prioritaskan perbaikan terbesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit energi-eksergi berfokus pada perbedaan nyata antara data pengukuran lapangan dan kinerja desain awal untuk memprioritaskan tindakan korektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persentase kontribusi penghancuran eksergi komponen ke-$i$: $$y_i = \frac{\dot{X}_{\text{dest},i}}{\dot{X}_{\text{dest,total}}} \times 100\%$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika total penghancuran eksergi 20 kW dan kompresor menyumbang 9 kW, maka $y_{\text{komp}} = 9/20 \times 100\% = 45\%$, menandakan perbaikan/penggantian kompresor memberi dampak efisiensi terbesar. Latihan: komponen dengan $y_i = 5\%$ sebaiknya menjadi prioritas utama atau terakhir? Jawaban: terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan jasa audit energi bersertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke analisis ekonomi dan diagnosis lapangan Bab 16–17. [Rujukan: Cengel dkk. (2019), Bab 8]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu permukaan pipa tanpa insulasi atau kalibrasi sehingga hasil perhitungan entalpi tidak akurat.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Keekonomian, Biaya Siklus Hidup (LCC), dan Pemilihan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Keekonomian, Biaya Siklus Hidup (LCC), dan Pemilihan Sistem: Memecah total biaya kepemilikan sistem refrigerasi selama 15–20 tahun menjadi investasi awal, konsumsi listrik, dan pemeliharaan hingga Menyediakan panduan ringkas pemilihan teknologi pendingin mulai dari kulkas, AC split, VRF, <em>cold storage</em>, hingga <em>chiller</em> sentrifugal.</p>
<details>
<summary><h3>A. Struktur Biaya Siklus Hidup (Life-Cycle Cost)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Memecah total biaya kepemilikan sistem refrigerasi selama 15–20 tahun menjadi investasi awal, konsumsi listrik, dan pemeliharaan. Batas: Contoh mengabaikan tingkat diskonto dan eskalasi tarif listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah total biaya kepemilikan sistem refrigerasi selama 15–20 tahun menjadi investasi awal, konsumsi listrik, dan pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem pendingin komersial, biaya listrik seumur hidup sering mencapai 70–85 persen dari LCC.</li>
    <li>Porsi investasi awal (pembelian unit dan instalasi) umumnya hanya 10–20 persen.</li>
    <li>Biaya perawatan rutin, penggantian filter, dan perbaikan kebocoran.</li>
    <li>Mengapa mengejar harga beli termurah justru sering paling mahal secara total.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan pembelian mesin refrigerasi yang bijak menilai nilai sekarang bersih seluruh biaya selama umur teknis, bukan hanya harga faktur pembelian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{LCC} = \text{CAPEX} + \sum_{t=1}^{n} \frac{E_{\text{thn}} \cdot c_e + \text{OM}_t}{(1+r)^t}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem A seharga Rp100 juta menarik listrik Rp60 juta/tahun, sedangkan Sistem B ber-inverter seharga Rp130 juta hanya menarik listrik Rp45 juta/tahun (hemat Rp15 juta/tahun). Secara sederhana, selisih harga Rp30 juta sudah terbayar dalam 2 tahun operasi. Latihan: berapa penghematan kasar setelah 10 tahun? Jawaban: Rp120 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh mengabaikan tingkat diskonto dan eskalasi tarif listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alasan ekonomis penggunaan VSD dan penukar panas efisien. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih unit <em>chiller</em> atau <em>cold room</em> ber-COP rendah semata demi menekan anggaran belanja modal awal.</p>
</details>
<details>
<summary><h3>B. Menghitung Konsumsi Listrik Tahunan dari Beban Parsial</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Menunjukkan cara mengestimasi biaya listrik tahunan sistem pendingin berdasarkan profil jam beban dan indeks efisiensi musiman. Batas: Tidak menyusun simulasi energi gedung per jam (8760 jam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara mengestimasi biaya listrik tahunan sistem pendingin berdasarkan profil jam beban dan indeks efisiensi musiman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian jam operasi ekuivalen beban penuh (EFLH).</li>
    <li>Perbedaan estimasi kasar berbasis COP beban penuh vs COP musiman (IPLV/CSPF).</li>
    <li>Dampak iklim tropis Indonesia yang memiliki beban pendinginan tinggi sepanjang tahun.</li>
    <li>Konversi langsung kW listrik ke biaya rupiah per tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi biaya listrik tahunan jauh lebih akurat bila menggunakan efisiensi beban parsial rata-rata (IPLV/CSPF) daripada sekadar efisiensi beban puncak penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$E_{\text{thn}} = \frac{\dot{Q}_{L,\text{maks}} \times \text{EFLH}}{\text{COP}_{\text{musiman}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>chiller</em> 350 kW dengan EFLH = 2500 jam/tahun dan $\text{COP}_{\text{musiman}} = 4{,}5$ mengonsumsi listrik $E_{\text{thn}} = (350 \times 2500)/4{,}5 \approx 194\,444\text{ kWh/tahun}$. Latihan: jika $\text{COP}_{\text{musiman}}$ naik menjadi 5,5, berapa kWh yang dihemat? Jawaban: $\approx 35\,354\text{ kWh/tahun}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun simulasi energi gedung per jam (8760 jam).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan IPLV Bab 13.B dengan analisis finansial Bab 16.A. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan daya puncak kompresor langsung dengan 8760 jam penuh sehingga taksiran listrik terlalu besar.</p>
</details>
<details>
<summary><h3>C. Masa Pengembalian (Payback) Upgrade Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Mengajarkan perhitungan sederhana <em>simple payback period</em> untuk mengevaluasi kelayakan penambahan inverter, <em>heat recovery</em>, atau penukar panas baru. Batas: Bukan analisis NPV/IRR pajak penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan perhitungan sederhana <em>simple payback period</em> untuk mengevaluasi kelayakan penambahan inverter, <em>heat recovery</em>, atau penukar panas baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih biaya investasi tambahan ($\Delta \text{CAPEX}$).</li>
    <li>Penghematan biaya listrik bersih tahunan ($\Delta C_{\text{thn}}$).</li>
    <li>Ambang penerimaan industri umum (umumnya 1–4 tahun).</li>
    <li>Keterbatasan <em>simple payback</em> (tidak menghitung arus kas setelah balik modal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek perbaikan efisiensi (<em>retrofit</em>) dengan <em>payback</em> di bawah 3 tahun pada sistem berumur pakai 15 tahun memberikan tingkat pengembalian ekonomi sangat menarik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{SPB} = \frac{\Delta \text{CAPEX}}{\Delta C_{\text{thn}}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan sistem <em>heat recovery</em> seharga Rp150 juta pada <em>chiller</em> hotel menghemat gas pemanas air sebesar Rp75 juta/tahun. Maka $\text{SPB} = 150/75 = 2{,}0\text{ tahun}$. Latihan: jika tarif energi naik 20%, berapa lama <em>payback</em> barunya? Jawaban: $150/90 \approx 1{,}67\text{ tahun}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis NPV/IRR pajak penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung rekomendasi <em>retrofitting</em> Bab 17. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya listrik tambahan pompa atau kipas saat menghitung penghematan bersih proyek <em>retrofit</em>.</p>
</details>
<details>
<summary><h3>D. Dampak Kinerja Sistem terhadap Kebocoran Refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Menjelaskan mengapa pemeliharaan anti-bocor menghemat biaya operasional sekaligus menekan dampak lingkungan langsung (<em>direct emissions</em>). Batas: Klasifikasi ODP/GWP dan regulasi F-gas dibahas lengkap pada Blueprint Buku 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pemeliharaan anti-bocor menghemat biaya operasional sekaligus menekan dampak lingkungan langsung (<em>direct emissions</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan muatan refrigeran menurunkan kapasitas dan memaksa kompresor bekerja lebih lama.</li>
    <li>Biaya pengisian ulang refrigeran dan tenaga kerja teknisi.</li>
    <li>Tanggung jawab lingkungan terkait GWP (dirujuk ke Blueprint Buku 50).</li>
    <li>Jadwal deteksi kebocoran rutin memakai <em>electronic leak detector</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambal kebocoran selalu lebih murah dan lebih bertanggung jawab dibandingkan sekadar menambah refrigeran berulang kali (<em>topping up</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kebocoran tahunan tipikal sistem komersial tanpa pemeliharaan baik dapat mencapai 10–20 persen muatan total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu instalasi <em>cold storage</em> bermuatan 50 kg bocor 15% per tahun, pengelola kehilangan 7,5 kg refrigeran tiap tahun ditambah pemborosan listrik akibat sistem kekurangan muatan. Latihan: mengapa mengisi ulang tanpa mencari titik bocor berbahaya bagi lingkungan? Jawaban: refrigeran ber-GWP tinggi kembali lepas ke atmosfer.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi ODP/GWP dan regulasi F-gas dibahas lengkap pada Blueprint Buku 50.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemeliharaan mekanik dengan isu iklim Buku 50. [Rujukan: ASHRAE (2021); Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup lubang bocor sementara memakai pita perekat atau menunda perbaikan karena sistem masih terasa sedikit dingin.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Pemilihan Sistem Skala Rumah Tangga hingga Industri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Menyediakan panduan ringkas pemilihan teknologi pendingin mulai dari kulkas, AC split, VRF, <em>cold storage</em>, hingga <em>chiller</em> sentrifugal. Batas: Bukan dokumen spesifikasi tender resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan panduan ringkas pemilihan teknologi pendingin mulai dari kulkas, AC split, VRF, <em>cold storage</em>, hingga <em>chiller</em> sentrifugal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria 1: Kapasitas beban ($\dot{Q}_L$) dan profil jam kerja.</li>
    <li>Kriteria 2: Rentang suhu ($T_{\text{evap}}$ vs $T_{\text{cond}}$) menentukan tunggal vs dua tingkat vs kaskade.</li>
    <li>Kriteria 3: Pilihan pendinginan kondensor (udara vs air).</li>
    <li>Kriteria 4: Ketersediaan suku cadang dan kemampuan teknisi lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan sistem yang sukses menyeimbangkan efisiensi teknis, keamanan refrigeran, keandalan suku cadang, dan total biaya siklus hidup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur keputusan berurutan: kebutuhan suhu -> kapasitas -> jenis kompresor -> metode kondensasi -> kontrol kapasitas -> komponen pengaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gudang beku ikan $-25\text{ }^\circ\text{C}$ berkapasitas 80 kW di pesisir panas, sistem dua tingkat (atau <em>screw</em> ber-<em>economizer</em>) dengan kondensor evaporatif memberi kombinasi efisiensi dan keandalan terbaik. Latihan: sistem mana yang lebih cocok untuk kantor 5 lantai dengan banyak ruangan independen, AC <em>window</em> atau VRF? Jawaban: VRF (atau <em>chiller</em> dengan FCU terpisah).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan dokumen spesifikasi tender resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman praktis sebelum masuk ke diagnosis gangguan Bab 17. [Rujukan: Stoecker & Jones (1982), Bab 11–16; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin desain sistem kota besar ke daerah terpencil tanpa memeriksa kesiapan teknisi dan pasokan suku cadang.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Pengukuran Lapangan, Pemeliharaan, dan Troubleshooting</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengukuran Lapangan, Pemeliharaan, dan Troubleshooting: Mengajarkan prosedur praktis teknisi mengukur tekanan <em>manifold gauge</em> dan suhu pipa untuk menghitung <em>superheat</em> dan <em>subcooling</em> aktual hingga Menguraikan prosedur keselamatan dasar teknisi menghadapi tekanan tinggi, radang dingin (<em>frostbite</em>), kebocoran gas sesak napas, dan bahaya listrik.</p>
<details>
<summary><h3>A. Pengukuran Superheat dan Subcooling di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Mengajarkan prosedur praktis teknisi mengukur tekanan <em>manifold gauge</em> dan suhu pipa untuk menghitung <em>superheat</em> dan <em>subcooling</em> aktual. Batas: Tidak membahas keselamatan penanganan refrigeran mudah terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan prosedur praktis teknisi mengukur tekanan <em>manifold gauge</em> dan suhu pipa untuk menghitung <em>superheat</em> dan <em>subcooling</em> aktual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan <em>manifold gauge</em> sisi rendah (hisap) dan sisi tinggi (buang/cair).</li>
    <li>Pengukuran suhu permukaan pipa memakai termometer jepit (<em>clamp thermometer</em>) berisolasi.</li>
    <li>Konversi tekanan ukur ke suhu jenuh menggunakan tabel PT atau aplikasi digital.</li>
    <li>Interpretasi nilai <em>superheat</em> dan <em>subcooling</em> normal vs abnormal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi nilai <em>superheat</em> dan <em>subcooling</em> adalah 'stetoskop' utama teknisi refrigerasi untuk mendiagnosis kesehatan siklus tanpa membongkar mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\Delta T_{\text{sh}} = T_{\text{pipa hisap}} - T_{\text{sat}}(p_L), \quad \Delta T_{\text{sc}} = T_{\text{sat}}(p_H) - T_{\text{pipa cair}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $T_{\text{sat}}(p_L) = 2\text{ }^\circ\text{C}$, $T_{\text{pipa hisap}} = 8\text{ }^\circ\text{C}$, $T_{\text{sat}}(p_H) = 45\text{ }^\circ\text{C}$, dan $T_{\text{pipa cair}} = 39\text{ }^\circ\text{C}$, maka $\Delta T_{\text{sh}} = 6\text{ K}$ dan $\Delta T_{\text{sc}} = 6\text{ K}$ (kondisi sehat). Latihan: bagaimana jika $\Delta T_{\text{sh}} = 18\text{ K}$ dan $\Delta T_{\text{sc}} = 1\text{ K}$? Jawaban: tanda kuat kekurangan muatan refrigeran (<em>undercharged</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keselamatan penanganan refrigeran mudah terbakar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan definisi Bab 4.C dan 4.D ke lapangan. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu pipa menggunakan sensor inframerah pada permukaan tembaga mengilap sehingga pembacaan meleset parah.</p>
</details>
<details>
<summary><h3>B. Matriks Diagnosis Gangguan Umum (Troubleshooting)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Menyusun panduan membaca gejala tekanan rendah, tekanan tinggi, arus listrik, <em>superheat</em>, dan <em>subcooling</em> untuk lima gangguan paling sering terjadi. Batas: Hanya mencakup diagnosis siklus umum tanpa kode galat elektronik spesifik merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun panduan membaca gejala tekanan rendah, tekanan tinggi, arus listrik, <em>superheat</em>, dan <em>subcooling</em> untuk lima gangguan paling sering terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurang refrigeran (<em>undercharge</em>): $p_L$ rendah, $p_H$ rendah, SH tinggi, SC rendah.</li>
    <li>Kelebihan refrigeran (<em>overcharge</em>): $p_H$ tinggi, SC sangat tinggi, arus tinggi.</li>
    <li>Sumbatan aliran (<em>restriction/filter mampet</em>): $p_L$ rendah, SH tinggi, SC tinggi.</li>
    <li>Kondensor kotor / udara tak terkondensasi: $p_H$ sangat tinggi, arus tinggi, SC rendah/normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu pembacaan tekanan tunggal tidak pernah cukup untuk diagnosis; kombinasi minimal empat parameter ($p_L, p_H, \text{SH}, \text{SC}$) membedakan penyebab gangguan dengan akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan pemeriksaan $\Delta T$ udara melintasi koil evaporator (tipikal 8–12 K pada AC kenyamanan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan buang sangat tinggi namun <em>subcooling</em> rendah dan pipa cair hangat, penyebab biasanya kondensor kotor atau kipas kondensor rusak, bukan kelebihan refrigeran. Latihan: apa gejala khas <em>evaporator airflow</em> tersumbat (filter kotor)? Jawaban: $p_L$ rendah, SH rendah/turun (risiko cairan kembali), dan $\Delta T$ udara koil terlalu besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup diagnosis siklus umum tanpa kode galat elektronik spesifik merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh perilaku komponen Bab 5–7. [Rujukan: Stoecker & Jones (1982), Bab 14; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menambah refrigeran setiap kali melihat AC kurang dingin tanpa memeriksa kebersihan filter atau koil terlebih dahulu.</p>
</details>
<details>
<summary><h3>C. Deteksi Udara Tak Terkondensasi dan Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Menjelaskan tanda keberadaan udara asing (<em>non-condensables</em>) di dalam kondensor dan bahaya uap air terhadap keasaman oli kompresor. Batas: Tidak membahas prosedur pengujian kimia keasaman oli rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan tanda keberadaan udara asing (<em>non-condensables</em>) di dalam kondensor dan bahaya uap air terhadap keasaman oli kompresor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala udara terjebak: tekanan kondensasi melebihi tekanan jenuh suhu lingkungan dan jarum <em>gauge</em> bergetar.</li>
    <li>Pengujian sederhana perbandingan tekanan diam sistem dingin terhadap suhu ruang.</li>
    <li>Uji keasaman oli (<em>acid test kit</em>) pasca-gangguan panas berlebih.</li>
    <li>Tindakan perbaikan: <em>recovery</em>, perbaikan kebocoran, ganti <em>filter-drier</em>, dan evakuasi vakum ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Udara tidak dapat mengembun pada suhu kondensasi normal sehingga menempati ruang atas kondensor, mengurangi luas perpindahan kalor, dan menaikkan tekanan buang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem mati yang sudah mencapai kesetimbangan termal dengan suhu ruang $T_r$, tekanan ukur seharusnya sama tepat dengan $p_{\text{sat}}(T_r)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sistem R-134a diam pada suhu ruang $30\text{ }^\circ\text{C}$ ($p_{\text{sat}} \approx 770\text{ kPa}$ abs) namun pengukur menunjukkan $900\text{ kPa}$ abs, kemungkinan besar terdapat udara tak terkondensasi sebesar ~130 kPa di dalam sirkuit. Latihan: mengapa refrigeran tidak boleh langsung dibuang ke udara? Jawaban: melanggar etika dan regulasi lingkungan; wajib ditampung memakai mesin <em>recovery</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian kimia keasaman oli rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur evakuasi Bab 14.E. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tekanan diam tinggi selalu berarti kelebihan muatan refrigeran, padahal bisa disebabkan udara masuk saat servis sebelumnya.</p>
</details>
<details>
<summary><h3>D. Perawatan Preventif Rutin Evaporator dan Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Menyusun jadwal pembersihan berkala koil, saluran pembuangan, kipas, dan pemeriksaan kelistrikan untuk menjaga COP tetap prima. Batas: Tidak mencakup protokol keselamatan kerja di ketinggian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun jadwal pembersihan berkala koil, saluran pembuangan, kipas, dan pemeriksaan kelistrikan untuk menjaga COP tetap prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bulanan: pembersihan filter udara <em>indoor</em> dan pemeriksaan visual bunga es/kondensasi.</li>
    <li>Tiga-enam bulanan: pencucian sirip kondensor (hati-hati tidak menekuk sirip) dan cek arus motor.</li>
    <li>Tahunan: cek torsi terminal kabel, kondisi isolasi pipa, fungsi sakelar tekanan HP/LP, dan uji bocor.</li>
    <li>Pencatatan buku log suhu, tekanan, dan arus kompresor untuk mendeteksi tren penurunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondensor berdebu menaikkan suhu kondensasi secara perlahan tanpa langsung mematikan sistem, sehingga pemborosan energi listrik bisa terjadi bertahun-tahun bila tidak dibersihkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap pencucian kondensor kotor yang menurunkan suhu kondensasi 5 K mampu menghemat listrik sekitar 10–15 persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada instalasi <em>air-cooled chiller</em> berdaya listrik 50 kW, penurunan konsumsi daya sebesar 12 persen menghemat sekitar 6 kW secara terus-menerus selama jam kerja. Latihan: sebutkan risiko memakai <em>high-pressure washer</em> terlalu kencang langsung ke sirip aluminium tipis. Jawaban: sirip tertekuk dan menghambat aliran udara permanen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup protokol keselamatan kerja di ketinggian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga performa desain Bab 6. [Rujukan: ASHRAE (2021); Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memanggil teknisi ketika ruangan sudah panas total atau kompresor sudah terbakar.</p>
</details>
<details>
<summary><h3>E. Keselamatan Kerja Sistem Bertekanan dan Suhu Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Menguraikan prosedur keselamatan dasar teknisi menghadapi tekanan tinggi, radang dingin (<em>frostbite</em>), kebocoran gas sesak napas, dan bahaya listrik. Batas: Detail batas aman refrigeran mudah terbakar (A2L/A3) dan toksik (B1/B2L) dibahas penuh di Blueprint Buku 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan prosedur keselamatan dasar teknisi menghadapi tekanan tinggi, radang dingin (<em>frostbite</em>), kebocoran gas sesak napas, dan bahaya listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kacamata pelindung dan sarung tangan tahan dingin saat melepas selang <em>manifold</em>.</li>
    <li>Bahaya sesak napas (<em>asphyxiation</em>) akibat refrigeran lebih berat dari udara di ruang bawah tanah.</li>
    <li>Prosedur <em>lockout/tagout</em> (LOTO) sebelum membuka panel listrik kompresor.</li>
    <li>Kesiapan ventilasi darurat dan sensor kebocoran gas di ruang mesin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Refrigeran cair yang keluar ke tekanan atmosfer menguap seketika pada suhu di bawah titik beku air sehingga dapat menyebabkan cedera radang dingin (<em>frostbite</em>) pada kulit atau kebutaan jika mengenai mata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan katup pengaman (<em>PRV</em>) selalu mengarah ke area aman jauh dari jalur lintasan manusia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang mesin <em>cold storage</em> tertutup, kebocoran cepat puluhan kg refrigeran dapat mengusir oksigen di lantai bawah sehingga alarm detektor oksigen/refrigeran sangat vital. Latihan: mengapa refrigeran tidak boleh dipanaskan langsung dengan api obor (<em>torch</em>) untuk mempercepat pengisian? Jawaban: dapat memicu ledakan tabung atau dekomposisi gas beracun.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail batas aman refrigeran mudah terbakar (A2L/A3) dan toksik (B1/B2L) dibahas penuh di Blueprint Buku 50.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup praktik lapangan sebelum sintesis akhir Bab 18. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas selang pengisian cairan tanpa menutup katup servis atau tanpa sarung tangan pelindung.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Ringkasan Formula Inti dan Jembatan ke Buku 50</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Ringkasan Formula Inti dan Jembatan ke Buku 50: Menyatukan seluruh persamaan dasar dan modifikasi siklus refrigerasi dalam satu referensi cepat hingga Menyediakan satu soal studi kasus komprehensif untuk melatih integrasi seluruh konsep siklus ideal, nyata, kapasitas massa, ukuran kompresor, dan biaya listrik.</p>
<details>
<summary><h3>A. Peta Lengkap Rumus Siklus Kompresi Uap</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Menyatukan seluruh persamaan dasar dan modifikasi siklus refrigerasi dalam satu referensi cepat. Batas: Ringkasan tingkat konsep; tidak menggantikan manual pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh persamaan dasar dan modifikasi siklus refrigerasi dalam satu referensi cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas & COP: $q_L = h_1 - h_4$, $w_a = (h_{2s}-h_1)/\eta_s$, $\text{COP}_R = q_L / w_a$.</li>
    <li>Batas Carnot & hukum kedua: $\text{COP}_{\text{Carnot}} = T_L/(T_H - T_L)$, $\eta_{\text{II}} = \text{COP}/\text{COP}_{\text{Carnot}}$.</li>
    <li>Kompresi bertingkat: $p_i = \sqrt{p_L p_H}$, $\eta_{v,c} = 1 + c - c(p_H/p_L)^{1/n}$.</li>
    <li>Penukar kalor & eksergi: $\dot{Q} = U A \Delta T_{\text{lm}}$, $\dot{X}_{\text{dest}} = T_0 \dot{S}_{\text{gen}}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu siklus refrigerasi terkelola baik bila seluruh nilai sifat diambil dari satu datum entalpi konsisten, neraca energi tertutup seimbang, dan seluruh unit memakai satuan SI baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\dot{Q}_H = \dot{Q}_L + \dot{W}_{\text{in}}, \quad \text{COP}_{\text{HP}} = \text{COP}_R + 1$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan cepat: sebuah sistem memiliki $\dot{Q}_L = 20\text{ kW}$, $\dot{W}_{\text{in}} = 5\text{ kW}$, dan $T_0 = 300\text{ K}$. Hitung $\text{COP}_R$ dan $\dot{Q}_H$. Jawaban: $\text{COP}_R = 4{,}0$ dan $\dot{Q}_H = 25\text{ kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan tingkat konsep; tidak menggantikan manual pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1 hingga Bab 17. [Rujukan: Cengel dkk. (2019), Bab 11; Stoecker & Jones (1982)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan datum campur atau lupa mengubah °C ke K pada persamaan Carnot dan eksergi.</p>
</details>
<details>
<summary><h3>B. Jembatan ke Blueprint Buku 50: Memilih Refrigeran Masa Depan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Menjelaskan keterkaitan erat antara kinerja siklus termodinamika (Buku 49) dan dampak lingkungan serta keselamatan refrigeran (Buku 50). Batas: Tidak mengulas pasal regulasi Kigali atau F-gas di buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterkaitan erat antara kinerja siklus termodinamika (Buku 49) dan dampak lingkungan serta keselamatan refrigeran (Buku 50).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa R-134a dan R-404A secara bertahap digantikan refrigeran ber-GWP rendah.</li>
    <li>Dampak perubahan refrigeran terhadap rasio tekanan, suhu buang, dan desain komponen.</li>
    <li>Pengantar singkat kategori keselamatan ASHRAE (A1, A2L, A3, B2L).</li>
    <li>Sinergi efisiensi energi (emisi tidak langsung) dengan GWP rendah (emisi langsung).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi refrigeran modern memadukan kinerja termodinamika (COP tinggi), kelestarian atmosfer (ODP = 0, GWP rendah), dan keselamatan operasional (toksisitas dan sifat mudah terbakar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konsep TEWI (<em>Total Equivalent Warming Impact</em>) menjumlahkan emisi langsung akibat kebocoran dan emisi tidak langsung akibat konsumsi listrik kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Refrigeran dengan GWP sangat rendah tetapi memiliki COP jauh lebih buruk justru dapat menghasilkan emisi total lebih tinggi pada negara dengan jaringan listrik berbasis batu bara. Latihan: aspek mana yang dibahas mendalam di Buku 50? Jawaban: ODP, GWP, regulasi F-gas, <em>glide</em> campuran, dan standar keselamatan muatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pasal regulasi Kigali atau F-gas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan resmi menuju Blueprint Buku 50. [Rujukan: ASHRAE (2021); Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti refrigeran suatu mesin (<em>drop-in retrofit</em>) tanpa memeriksa kompatibilitas oli dan batas tekanan kerja komponen.</p>
</details>
<details>
<summary><h3>C. Arah Teknologi Pendingin Modern dan Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Memperkenalkan tren inovasi seperti siklus $\text{CO}_2$ transkritikal, kompresor <em>magnetic bearing</em> bebas oli, dan pendinginan cerdas berbasis IoT. Batas: Hanya tinjauan konseptual tren industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan tren inovasi seperti siklus $\text{CO}_2$ transkritikal, kompresor <em>magnetic bearing</em> bebas oli, dan pendinginan cerdas berbasis IoT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompresor sentrifugal <em>magnetic bearing</em>: tanpa gesekan oli, efisiensi beban parsial sangat tinggi.</li>
    <li>Siklus $\text{CO}_2$ transkritikal untuk supermarket dan pemanas air industri.</li>
    <li>Pemantauan jarak jauh berbasis IoT untuk deteksi kebocoran dan penurunan COP sejak dini.</li>
    <li>Konsep <em>district cooling</em> untuk kawasan perkantoran terpadu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan oli pelumas pada kompresor bantalan magnetik sekaligus menghilangkan masalah penurunan perpindahan kalor akibat lapisan oli di evaporator dan kondensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeliharaan prediktif IoT memantau rasio $\Delta T_{\text{approach}}$ dan arus per TR dari waktu ke waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>chiller</em> <em>magnetic bearing</em> bebas oli dapat mencapai efisiensi sangat tinggi di beban 30–60 persen tanpa lonjakan arus <em>start</em> besar. Latihan: sebutkan satu tantangan utama siklus $\text{CO}_2$ transkritikal di iklim tropis. Jawaban: tekanan buang sangat tinggi (hingga ~90–110 bar) dan perlunya <em>gas cooler</em> atau <em>ejector</em> efisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan konseptual tren industri.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan masa depan teknologi refrigerasi. [Rujukan: ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teknologi mahal bebas oli selalu layak secara ekonomi untuk semua toko atau rumah tinggal kecil.</p>
</details>
<details>
<summary><h3>D. Kesalahan Analisis Paling Umum dalam Desain Refrigerasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Merangkum daftar 7 kesalahan paling fatal agar pembaca dapat menghindarinya sejak tahap perhitungan awal maupun pemasangan. Batas: Berlaku untuk seluruh siklus kompresi uap mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum daftar 7 kesalahan paling fatal agar pembaca dapat menghindarinya sejak tahap perhitungan awal maupun pemasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa konversi tekanan <em>gauge</em> ke absolut dan °C ke K.</li>
    <li>Mencampur datum entalpi dari dua sumber tabel berbeda.</li>
    <li>Mengabaikan <em>superheat</em>, <em>subcooling</em>, dan rugi tekanan pipa hisap.</li>
    <li>Mengukur kinerja hanya pada beban penuh tanpa memeriksa beban parsial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin verifikasi angka dan batas fisik sejak awal desain jauh lebih murah dibandingkan memperbaiki sistem yang gagal dingin atau boros listrik setelah terpasang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa verifikasi: satuan konsisten -> datum tunggal -> neraca energi cocok ($\dot{Q}_H = \dot{Q}_L + \dot{W}$) -> suhu buang aman -> pengembalian oli terjamin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perhitungan sebuah siklus menghasilkan $\dot{Q}_H &lt; \dot{Q}_L$, pasti ada kesalahan tanda atau salah baca entalpi pada langkah sebelumnya. Latihan: apa batas suhu buang kompresor tipikal agar oli tidak rusak? Jawaban: umumnya diupayakan di bawah ~110–120 °C (tergantung tipe oli dan pabrikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh siklus kompresi uap mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum catatan peringatan dari Bab 1 hingga Bab 17. [Rujukan: Stoecker & Jones (1982); Cengel dkk. (2019)]</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai keluaran perangkat lunak tanpa memeriksa kewajaran fisis nilai suhu, tekanan, dan COP.</p>
</details>
<details>
<summary><h3>E. Latihan Sintesis Akhir Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Menyediakan satu soal studi kasus komprehensif untuk melatih integrasi seluruh konsep siklus ideal, nyata, kapasitas massa, ukuran kompresor, dan biaya listrik. Batas: Asumsi mengabaikan rugi motor listrik eksternal dan jatuh tekanan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan satu soal studi kasus komprehensif untuk melatih integrasi seluruh konsep siklus ideal, nyata, kapasitas massa, ukuran kompresor, dan biaya listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data kasus: ruang dingin $\dot{Q}_L = 35\text{ kW}$, $T_{\text{evap}} = -10\text{ }^\circ\text{C}$, $T_{\text{cond}} = 40\text{ }^\circ\text{C}$, R-134a.</li>
    <li>Sifat (ilustrasi datum IIR): $h_1 = 392{,}7\text{ kJ/kg}$, $v_1 = 0{,}0996\text{ m}^3/\text{kg}$, $h_{2s} = 428{,}0\text{ kJ/kg}$, $h_3 = h_4 = 256{,}4\text{ kJ/kg}$.</li>
    <li>Efisiensi isentropik $\eta_s = 0{,}75$, efisiensi volumetrik $\eta_v = 0{,}78$, operasi 6000 jam/tahun.</li>
    <li>Hitung $\dot{m}$, $\dot{W}_{\text{aktual}}$, $\dot{Q}_H$, $\text{COP}_R$, $\dot{V}_{\text{langkah}}$, dan energi listrik tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan integrasi akhir memastikan pembaca mampu menempuh seluruh alur desain awal refrigerasi dari kebutuhan ruang hingga taksiran daya dan biaya tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan hitung: $q_L = h_1 - h_4 \rightarrow \dot{m} = \dot{Q}_L/q_L \rightarrow w_a = (h_{2s}-h_1)/\eta_s \rightarrow \dot{W}_a = \dot{m} w_a \rightarrow \text{COP}_R \rightarrow \dot{V}_{\text{langkah}} = \dot{m} v_1 / \eta_v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyelesaian lengkap: $q_L = 136{,}3\text{ kJ/kg}$; $\dot{m} = 35/136{,}3 \approx 0{,}2568\text{ kg/s}$; $w_a = 35{,}3/0{,}75 \approx 47{,}07\text{ kJ/kg}$; $\dot{W}_a = 0{,}2568 \times 47{,}07 \approx 12{,}09\text{ kW}$; $\dot{Q}_H = 35 + 12{,}09 = 47{,}09\text{ kW}$; $\text{COP}_R = 35/12{,}09 \approx 2{,}89$; $\dot{V}_{\text{langkah}} = (0{,}2568 \times 0{,}0996)/0{,}78 \approx 0{,}0328\text{ m}^3/\text{s}$ ($118\text{ m}^3/\text{jam}$); $E_{\text{thn}} = 12{,}09 \times 6000 \approx 72\,540\text{ kWh/tahun}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi mengabaikan rugi motor listrik eksternal dan jatuh tekanan pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Blueprint Buku 49. [Rujukan: Cengel dkk. (2019), Bab 11; ASHRAE (2021)]</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan $\eta_v$ saat menghitung volume langkah kompresor sehingga ukuran unit terpilih kekecilan.</p>
</details>
</details>
