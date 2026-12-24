<h1>Hukum II Termodinamika: Entropi dan Efisiensi</h1>

<h2>Identitas dan Batas Cakupan Buku 62</h2>

<p><strong>Bidang / Cabang / Rumpun:</strong> 02. TEKNIK MESIN / 03. Konversi Energi dan Termofluida / Termodinamika Teknik.</p>
<p><strong>Level Pembaca:</strong> Mahasiswa sarjana teknik mesin tahap dasar-menengah dan praktisi rekayasa energi yang telah menguasai Hukum I Termodinamika dan tabel sifat zat murni.</p>
<p><strong>Batas Cakupan:</strong> Hukum II termodinamika: pernyataan Kelvin-Planck dan Clausius beserta ekuivalensinya; reservoir energi termal, mesin kalor, refrigerator, dan pompa kalor (COP); proses reversibel dan irreversibel; prinsip dan siklus Carnot; skala suhu termodinamika absolut (Kelvin); ketidaksamaan Clausius; definisi entropi sebagai sifat keadaan ($dS = (\delta Q/T)_{\text{int rev}}$); prinsip kenaikan entropi semesta lokal; perubahan entropi zat murni (diagram $T$-$s$ dan $h$-$s$ Mollier), zat tak-mampat (padatan dan cairan), dan gas ideal ($c_v, c_p$ konstan dan fungsi suhu, $p_r, v_r$); proses isentropik dan hubungan Gibbs ($T\,ds$); kerja aliran reversibel sistem terbuka ($-\int v\,dP$) dan kompresi politropik; neraca entropi sistem tertutup dan volume atur (tunak dan tak-tunak); efisiensi isentropik turbin, kompresor, pompa, nosel, dan diffuser; serta pengantar minimisasi pembangkitan entropi (EGM Bejan). <strong>TIDAK</strong> membahas analisis eksergi lengkap dan eksergi kimia (milik Buku 70), tidak membahas relasi Maxwell dan penurunan properti lanjut (milik Buku 63), tidak membahas rincian siklus daya/refrigerasi penuh (milik Buku 66-68), dan tidak membahas mekanika statistik (di luar cakupan seri ini).</p>

<h2>Daftar Bab Buku 62</h2>

<details>
<summary><h2>Bab 1: Keterbatasan Hukum I dan Arah Spontan Proses Termodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani konservasi energi dari Buku 61 menuju kebutuhan akan hukum pembatas arah proses. Fokus diletakkan pada perbedaan antara pemenuhan neraca energi dan kelayakan fisis suatu perubahan keadaan di dunia nyata.</p>
  <details>
  <summary><h3>A. Kekekalan Energi Versus Kelayakan Arah Proses</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat perlu (Hukum I) dari syarat cukup (Hukum II) dalam menilai suatu proses teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pemenuhan neraca energi Hukum I tidak menjamin suatu proses dapat berlangsung secara spontan atau siklis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan kuantitatif Hukum I yang hanya menghitung besar energi tanpa arah mutu</li>
    <li>Contoh proses mustahil yang tetap melestarikan energi total</li>
    <li>Peran Hukum II sebagai filter kelayakan fisis sebelum perancangan alat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi total $E$ (J atau kJ), kalor $Q$ (kJ), kerja $W$ (kJ). Suatu proses disebut layak secara termodinamika hanya bila memenuhi kedua hukum: $\Delta E = Q - W$ sekaligus batas arah Hukum II.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi awal dilakukan dua tahap: (1) uji neraca $\sum E_{\text{masuk}} - \sum E_{\text{keluar}} = \Delta E_{\text{sistem}}$; (2) periksa apakah transfer energi menuntut penurunan atau kenaikan kualitas energi secara spontan tanpa kerja luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kopi panas bermassa $0{,}25$ kg ($c = 4{,}18$ kJ/(kg·K)) pada $80^\circ\text{C}$ di ruang $25^\circ\text{C}$ tidak pernah naik sendiri ke $95^\circ\text{C}$ sambil mendinginkan udara ruang, meskipun energi yang dilepas udara sama persis dengan $0{,}25 \times 4{,}18 \times 15 = 15{,}675$ kJ. Latihan: Tentukan tiga proses pemanasan atau gesekan di bengkel mesin yang mematuhi Hukum I secara arah terbalik namun tidak pernah terjadi di alam.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas motivasi fisis Hukum II; tidak menurunkan rumus efisiensi atau entropi dan tidak mengulang formulasi lengkap neraca energi Buku 61.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: neraca energi sistem tertutup pada Buku 61. Mendukung perumusan Kelvin-Planck dan Clausius pada Bab 4. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-1; Moran dkk. (2018), Ch. 5 §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap proses dengan $\Delta E_{\text{total}} = 0$ otomatis mungkin terjadi di alam.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Kualitas Energi dan Degradasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hierarki mutu berbagai bentuk energi dari sudut pandang kemampuan menghasilkan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan bentuk energi berdasarkan derajat keterorganisasian dan kemudahan konversinya menjadi kerja poros.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan energi terorganisasi (kerja mekanis, listrik) dan energi termal tak terorganisasi</li>
    <li>Pengaruh tingkat suhu $T$ terhadap mutu energi termal</li>
    <li>Degradasi energi dari kerja menjadi kalor gesekan sebagai proses satu arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal berkualitas tinggi pada suhu sumber $T_H$ (K) dan berkualitas rendah pada suhu lingkungan $T_0$ (K). Kerja $W$ dipandang sebagai energi bermutu tertinggi karena dapat diubah seluruhnya menjadi kalor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeringkatan mutu: (1) identifikasi bentuk energi masuk (listrik, poros, kalor); (2) bandingkan suhu sumber terhadap suhu acuan lingkungan $T_0$; (3) tandai penurunan mutu jika kerja diubah menjadi energi dalam suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $100$ kJ energi listrik yang menggerakkan pemanas resistansi dapat diubah seluruhnya menjadi $100$ kJ kalor pada $300$ K, tetapi $100$ kJ kalor pada $300$ K tidak dapat diubah kembali menjadi $100$ kJ listrik. Latihan: Urutkan mutu energi $1$ MJ dari: (a) poros motor listrik, (b) uap jenuh pada $550$ K, dan (c) air hangat pada $315$ K di lingkungan $298$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai numerik eksergi atau kerja maksimum berguna (dibahas di Buku 70); batasannya hanya perbandingan kualitatif mutu energi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1A. Menjadi landasan konseptual efisiensi termal pada Bab 2. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-2; Borgnakke & Sonntag (2020), Ch. 6 §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai energi $1$ kJ pada suhu $1000$ K dengan $1$ kJ pada suhu $310$ K dari sisi daya guna.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Fenomena Spontan Satu Arah dalam Teknik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi proses nyata satu arah yang menjadi dasar perumusan postulat klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi minimal empat fenomena spontan searah pada instalasi mesin dan menjelaskan gaya penggerak masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan kalor akibat beda suhu $\Delta T$</li>
    <li>Ekspansi bebas gas menuju ruang vakum</li>
    <li>Pencampuran dua fluida dan difusi konsentrasi</li>
    <li>Disipasi gesekan mekanis dan viskos fluida</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya penggerak tidak seimbang: gradien suhu $\nabla T$ (K/m), beda tekanan $\Delta P$ (Pa), gradien konsentrasi $\nabla C$ (mol/m$^4$), serta tegangan geser $\tau$ (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi proses spontan: (1) catat keadaan awal dan akhir; (2) tentukan gradien pemicu utama; (3) uji apakah proses balik dapat terjadi spontan tanpa suplai kerja atau perubahan di lingkungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara bertekanan $500$ kPa dalam tangki $0{,}2\text{ m}^3$ yang bocor ke ruang $100$ kPa akan terus keluar hingga tekanan setimbang di $100$ kPa; gas tidak pernah memadat kembali ke tangki tanpa kompresor. Latihan: Petakan gaya penggerak pada sistem pengereman cakram mobil dan kopling selip kering.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan fenomena secara makroskopis; laju perpindahan kalor dan difusi dibahas pada rumpun Perpindahan Kalor dan Massa.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1B. Terhubung langsung dengan klasifikasi irreversibilitas pada Bab 5. Sumber: Moran dkk. (2018), Ch. 5 §5.1; Borgnakke & Sonntag (2020), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melabeli proses alami cepat seperti pendinginan di udara terbuka sebagai proses reversibel.</p>
  </details>
  <details>
  <summary><h3>D. Peran Hukum II dalam Penetapan Batas Kinerja Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fungsi praktis Hukum II sebagai plafon kinerja bagi siklus pembangkit dan pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana Hukum II menetapkan batas atas efisiensi termal dan batas atas COP tanpa memerlukan rincian mekanisme gesekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan efisiensi teoretis maksimum dan efisiensi aktual</li>
    <li>Fungsi tolok ukur untuk memisahkan kerugian desain dari batas alam</li>
    <li>Aplikasi awal pada turbin uap, motor bakar, dan pendingin ruangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi termal $\eta_{\text{th}}$ (tak berdimensi atau %), efisiensi maksimum teoretis $\eta_{\text{th,maks}}$, dan batas kerja keluar maksimum $W_{\text{maks}}$ (kJ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit awal mesin: (1) ukur kalor masuk $Q_H$ dan kerja bersih $W_{\text{net}}$; (2) hitung efisiensi aktual; (3) bandingkan dengan plafon Hukum II untuk mengetahui apakah ruang perbaikan masih ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah proposal mengklaim mesin kalor menerima $Q_H = 1000$ kJ dan membuang $Q_L = 0$ kJ sehingga menghasilkan $W = 1000$ kJ ($ \eta = 100\%$); klaim langsung ditolak karena melanggar batas Hukum II. Latihan: Jelaskan mengapa insinyur tidak mengejar efisiensi termal $100\%$ pada PLTU tenaga batubara meski isolasi termalnya diperbaiki.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menurunkan rumus $\eta_{\text{Carnot}} = 1 - T_L/T_H$ (Bab 6-7); fokus pada peran evaluatif Hukum II.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1A-1C. Mengantar ke pemodelan mesin kalor pada Bab 2. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3; Moran dkk. (2018), Ch. 5 §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi aktual rendah semata-mata akibat kebocoran isolasi tanpa memeriksa suhu operasi.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Terisolasi, Lingkungan, dan Semesta Termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas sistem dan lingkungan agar analisis arah proses selalu lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan sistem, lingkungan dekat, lingkungan jauh, dan sistem terisolasi (semesta) untuk keperluan Hukum II.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sistem fisik versus batas sistem imajiner</li>
    <li>Konsep lingkungan yang bebas gradien internal</li>
    <li>Kombinasi sistem ditambah lingkungan sebagai semesta terisolasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem tertutup $S_{\text{sis}}$, lingkungan $S_{\text{ling}}$, dan semesta $S_{\text{sem}} = S_{\text{sis}} + S_{\text{ling}}$ (nanti dinyatakan dalam kJ/K). Pada tahap ini batas diperlakukan melalui perpindahan kalor $Q$ dan kerja $W$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penetapan batas: (1) gambar garis batas putus-putus mengelilingi perangkat; (2) masukkan seluruh reservoir eksternal yang berinteraksi dalam perhitungan semesta; (3) pastikan tidak ada interaksi tak terhitung menembus batas terisolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor udara di bengkel yang dibatasi pada casing saja melepas kalor $Q_{\text{keluar}}$ ke udara bengkel; bila batas diperluas mencakup udara bengkel hingga suhu konstan, gabungan keduanya menjadi sistem terisolasi lokal. Latihan: Tentukan batas sistem tertutup dan semesta lokal untuk termos air panas yang perlahan mendingin di meja laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi kosmologis alam semesta; istilah semesta di sini merujuk pada sistem teknik terisolasi lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: konsep sistem tertutup Buku 61. Digunakan terus pada prinsip kenaikan entropi Bab 9. Sumber: Borgnakke & Sonntag (2020), Ch. 6 §6.1; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan batas sistem tepat di permukaan luar komponen tanpa memasukkan reservoir penerima kalor saat menilai spontanitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Reservoir Energi Termal, Mesin Kalor, dan Efisiensi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan blok pembangun klasik analisis Hukum II, yaitu reservoir termal bersuhu konstan dan mesin kalor siklis, termasuk formulasi efisiensi termal serta konvensi tanda yang konsisten.</p>
  <details>
  <summary><h3>A. Definisi dan Karakterisasi Reservoir Energi Termal</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sumber dan penampung kalor ideal bersuhu seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan reservoir energi termal (source dan sink) serta menilai kelayakan benda nyata dimodelkan sebagai reservoir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kapasitas kalor sangat besar ($m c \to \infty$) tanpa perubahan suhu</li>
    <li>Perbedaan sumber termal (source) dan penampung termal (sink)</li>
    <li>Contoh reservoir alam dan industri: atmosfer, laut, ruang bakar tunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu sumber $T_H$ (K), suhu penampung $T_L$ (K) dengan $T_H > T_L$. Kalor yang dilepas sumber atau diserap penampung tidak mengubah $T_H$ ataupun $T_L$ secara berarti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji model reservoir: (1) hitung rasio $\Delta T = Q / (m c)$; (2) bila $\Delta T \ll T_0$ (misalnya di bawah $0{,}5$ K), benda dapat didekati sebagai reservoir bersuhu konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air laut sebesar $10^7$ kg ($c = 4{,}0$ kJ/(kg·K)) menyerap kalor kondensor $4000$ kJ hanya mengalami kenaikan suhu $\Delta T = 4000 / (4 \times 10^7) = 0{,}0001$ K, sehingga sangat valid sebagai sink. Latihan: Uji apakah sebuah blok baja $5$ kg ($c = 0{,}49$ kJ/(kg·K)) yang menerima $100$ kJ layak dimodelkan sebagai reservoir.</p>
  <h4>Batas Cakupan</h4>
  <p>Reservoir diasumsikan seragam secara spasial tanpa gradien suhu internal; kasus gradien dibahas pada perpindahan kalor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1. Digunakan langsung sebagai pasangan batas mesin kalor pada Subbab 2B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-2; Borgnakke & Sonntag (2020), Ch. 6 §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodelkan tangki air pendingin kecil sebagai reservoir saat menerima beban kalor kontinu besar.</p>
  </details>
  <details>
  <summary><h3>B. Skema dan Ciri Umum Mesin Kalor Siklis</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan fungsi dasar mesin kalor dalam mengubah sebagian kalor menjadi kerja bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar diagram alir energi mesin kalor dan menyebutkan empat ciri wajib suatu mesin kalor siklis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerimaan kalor dari reservoir bersuhu tinggi $T_H$</li>
    <li>Konversi sebagian kalor menjadi kerja bersih $W_{\text{net,keluar}}$</li>
    <li>Pembuangan kalor sisa ke reservoir bersuhu rendah $T_L$</li>
    <li>Operasi siklis sehingga $\Delta U_{\text{siklus}} = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran tak bertanda (magnitudo): $Q_H > 0$ masuk dari sumber, $Q_L > 0$ keluar ke sink, $W_{\text{keluar}}$ kerja turbin/ekspansi, $W_{\text{masuk}}$ kerja pompa/kompresor, dan $W_{\text{net,keluar}} = W_{\text{keluar}} - W_{\text{masuk}} = Q_H - Q_L$ (kJ atau kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan skema: (1) tempatkan sumber $T_H$ di atas, sink $T_L$ di bawah, mesin (HE) di tengah; (2) beri panah masuk $Q_H$, panah keluar $Q_L$, dan panah kerja keluar $W_{\text{net,keluar}}$; (3) terapkan neraca siklis $Q_H - Q_L = W_{\text{net,keluar}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah PLTU sederhana menerima laju kalor $\dot{Q}_H = 200$ MW dari ketel dan membuang $\dot{Q}_L = 130$ MW di kondensor, sehingga daya bersihnya $\dot{W}_{\text{net,keluar}} = 200 - 130 = 70$ MW. Latihan: Gambarkan skema aliran daya untuk mesin yang memiliki $\dot{W}_{\text{turbin}} = 85$ MW, $\dot{W}_{\text{pompa}} = 2$ MW, dan $\dot{Q}_H = 240$ MW, lalu tentukan $\dot{Q}_L$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas rincian komponen pompa, ketel, dan turbin Rankine penuh (dibahas di Buku 66-68).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2A dan neraca energi siklis Buku 61. Menjadi dasar rumus efisiensi termal Subbab 2C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3; Moran dkk. (2018), Ch. 5 §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi tanda positif/negatif $Q_L$ sehingga menulis $W_{\text{net}} = Q_H + Q_L$ pada rumus magnitudo.</p>
  </details>
  <details>
  <summary><h3>C. Perumusan Efisiensi Termal Mesin Kalor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur proporsi kalor masuk yang berhasil diubah menjadi kerja bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efisiensi termal mesin kalor menggunakan bentuk kalor masuk-keluar maupun daya bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi umum $\eta_{\text{th}} = \text{hasil diinginkan} / \text{masukan yang dibayar}$</li>
    <li>Ekivalensi bentuk $W_{\text{net,keluar}}/Q_H$ dan $1 - Q_L/Q_H$</li>
    <li>Rentang nilai fisik $0 \le \eta_{\text{th}} < 1$ untuk mesin kalor nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi termal $\eta_{\text{th}} = \frac{W_{\text{net,keluar}}}{Q_H} = 1 - \frac{Q_L}{Q_H}$ (tak berdimensi atau persen), dengan $Q_H, Q_L, W_{\text{net,keluar}}$ seluruhnya bernilai positif (magnitudo) dalam kJ atau kW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) pastikan semua laju memiliki satuan seragam (kW atau MW); (2) hitung $W_{\text{net,keluar}} = Q_H - Q_L$ bila belum tersedia; (3) substitusi ke $\eta_{\text{th}} = W_{\text{net,keluar}}/Q_H$ dan nyatakan dalam desimal serta persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PLTU Subbab 2B dengan $\dot{Q}_H = 200$ MW dan $\dot{Q}_L = 130$ MW, $\eta_{\text{th}} = 1 - 130/200 = 0{,}35 = 35\%$. Latihan: Suatu mesin kalor bekerja dengan efisiensi $42\%$ dan menghasilkan daya bersih $126$ kW; hitung $\dot{Q}_H$ dan $\dot{Q}_L$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi termal siklus ideal maupun aktual berbasis kalor; tidak membahas efisiensi pembakaran atau nilai kalor bahan bakar (rumpun Motor Bakar).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2B. Akan dibandingkan dengan batas Carnot pada Bab 6-7. Sumber: Moran dkk. (2018), Ch. 5 §5.5; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kerja kotor turbin $W_{\text{turbin}}$ alih-alih kerja bersih $W_{\text{net,keluar}}$ pada pembilang efisiensi termal.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Konsep Mesin Kalor pada Pembangkit Uap Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan model abstrak HE dengan empat komponen fisik utama pembangkit uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan komponen ketel, turbin, kondensor, dan pompa ke dalam simbol $Q_H, W_{\text{keluar}}, Q_L, W_{\text{masuk}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketel uap sebagai penerima $Q_H$ dari gas pembakaran</li>
    <li>Turbin uap sebagai penghasil kerja poros $W_{\text{keluar}}$</li>
    <li>Kondensor sebagai pelepas $Q_L$ ke air pendingin</li>
    <li>Pompa sebagai penyerap kerja balik $W_{\text{masuk}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran massa uap $\dot{m}$ (kg/s), entalpi spesifik $h$ (kJ/kg), $\dot{Q}_H = \dot{m}(h_{\text{keluar ketel}} - h_{\text{masuk ketel}})$, $\dot{W}_{\text{net}} = \dot{W}_{\text{turbin}} - \dot{W}_{\text{pompa}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) identifikasi fluida kerja yang bersirkulasi (air-uap); (2) buat volume atur meliputi keempat alat; (3) jumlahkan seluruh kalor masuk di ketel dan kerja keluar bersih turbin dikurangi pompa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laju uap $10$ kg/s menerima kalor $2800$ kJ/kg di ketel ($\dot{Q}_H = 28.000$ kW), menghasilkan daya turbin $10.500$ kW, dan memerlukan pompa $200$ kW. Maka $\dot{W}_{\text{net}} = 10.300$ kW, $\dot{Q}_L = 17.700$ kW, dan $\eta_{\text{th}} = 10.300/28.000 = 36{,}79\%$. Latihan: Hitung ulang $\eta_{\text{th}}$ jika daya pompa meningkat menjadi $500$ kW pada $\dot{Q}_H$ tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain termohidrolik ketel dan kondensor tidak dibahas di sini; fokus hanya pada representasi kotak hitam Hukum II.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2C dan sistem aliran tunak Buku 61. Menjadi penghubung awal menuju siklus daya penuh di Buku 66. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3; Borgnakke & Sonntag (2020), Ch. 6 §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kondensor tidak perlu karena dianggap hanya membuang energi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Energi Terbuang dan Batas Penghematan Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menilai konsekuensi ekonomi dan lingkungan dari efisiensi termal yang terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara kenaikan efisiensi termal dengan pengurangan laju kalor buang dan konsumsi bahan bakar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepekaan konsumsi $\dot{Q}_H$ terhadap perubahan kecil $\eta_{\text{th}}$ pada daya tetap</li>
    <li>Besar kalor buang termal ke lingkungan per MW listrik</li>
    <li>Mengapa panas buang kondensor tidak dapat dihilangkan seluruhnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daya keluaran tetap $\dot{W}_{\text{net}}$ (MW), $\dot{Q}_H = \dot{W}_{\text{net}}/\eta_{\text{th}}$ dan $\dot{Q}_L = \dot{W}_{\text{net}}(1/\eta_{\text{th}} - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) tetapkan beban daya listrik konstan; (2) hitung $\dot{Q}_{H,1}$ dan $\dot{Q}_{H,2}$ untuk dua nilai efisiensi; (3) hitung persentase penghematan kalor masuk $\Delta \dot{Q}_H / \dot{Q}_{H,1} = 1 - \eta_1/\eta_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk daya tetap $500$ MW, menaikkan $\eta_{\text{th}}$ dari $35\%$ menjadi $40\%$ menurunkan $\dot{Q}_H$ dari $1428{,}6$ MW menjadi $1250{,}0$ MW (hemat $178{,}6$ MW atau $12{,}5\%$) dan menurunkan $\dot{Q}_L$ dari $928{,}6$ MW menjadi $750{,}0$ MW. Latihan: Hitung penghematan $\dot{Q}_H$ untuk pembangkit $300$ MW bila efisiensi naik dari $38\%$ ke $45\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis tarif listrik, harga bahan bakar, atau pajak karbon (ekonomi teknik berada di luar Buku 62).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2C-2D. Menyiapkan konteks pentingnya optimasi efisiensi pada Bab 17-18. Sumber: Moran dkk. (2018), Ch. 5 §5.5; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan bahan bakar secara langsung sebagai $\eta_2 - \eta_1$ persen alih-alih $1 - \eta_1/\eta_2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Refrigerator, Pompa Kalor, dan Koefisien Prestasi (COP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mesin kalor terbalik yang memindahkan kalor dari suhu rendah ke suhu tinggi dengan bantuan masukan kerja. Pembedaan tajam dibuat antara tujuan pendinginan (refrigerator) dan pemanasan (pompa kalor).</p>
  <details>
  <summary><h3>A. Prinsip Kerja Refrigerator dan Perpindahan Kalor Melawan Gradien</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan siklus pendingin yang menjaga ruang bersuhu rendah tetap dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan empat elemen siklus kompresi uap sederhana sebagai implementasi fisik refrigerator serta neraca energinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah aliran kalor dari ruang dingin $T_L$ menuju lingkungan hangat $T_H$</li>
    <li>Peran kerja poros kompresor $W_{\text{net,masuk}}$ agar proses mematuhi Hukum II</li>
    <li>Keseimbangan energi siklis $Q_H = Q_L + W_{\text{net,masuk}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju pendinginan (beban kalor diserap) $\dot{Q}_L$ (kW), laju pembuangan kalor ke ruang hangat $\dot{Q}_H$ (kW), dan daya masuk bersih $\dot{W}_{\text{net,masuk}}$ (kW). Semua dinyatakan sebagai magnitudo positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: (1) identifikasi ruang dingin sebagai sumber $T_L$; (2) tetapkan lingkungan pembuangan sebagai sink $T_H$; (3) terapkan neraca $\dot{Q}_H = \dot{Q}_L + \dot{W}_{\text{net,masuk}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lemari pendingin menyerap kalor $\dot{Q}_L = 3{,}6$ kW dari ruang $4^\circ\text{C}$ dengan daya kompresor $\dot{W}_{\text{net,masuk}} = 1{,}2$ kW, maka kalor yang dibuang ke dapur adalah $\dot{Q}_H = 3{,}6 + 1{,}2 = 4{,}8$ kW. Latihan: Tentukan daya kompresor suatu chiller jika kapasitas pendinginan $18$ kW dan kalor kondensor yang dilepas $23{,}5$ kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian sifat refrigeran, diagram $P$-$h$, dan katup ekspansi dipelajari pada rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2. Menjadi dasar perhitungan $\text{COP}_R$ pada Subbab 3B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-4; Borgnakke & Sonntag (2020), Ch. 6 §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa ruang tempat kondensor berada menerima total $Q_L + W_{\text{masuk}}$, bukan hanya $Q_L$.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Prestasi Refrigerator (COP_R)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan metrik kinerja pendinginan yang dapat bernilai lebih besar dari satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{COP}_R$ dan menjelaskan secara fisis mengapa nilainya tidak dibatasi maksimum 1 seperti $\eta_{\text{th}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan pemakaian istilah Coefficient of Performance dibanding efisiensi</li>
    <li>Bentuk rumus $\text{COP}_R = Q_L / W_{\text{net,masuk}}$</li>
    <li>Bentuk ekivalen berbasis rasio kalor $1 / (Q_H/Q_L - 1)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{COP}_R = \frac{Q_L}{W_{\text{net,masuk}}} = \frac{Q_L}{Q_H - Q_L} = \frac{1}{Q_H/Q_L - 1}$ (tak berdimensi, umumnya $2$ hingga $5$ pada sistem domestik dan komersial).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) pastikan $\dot{Q}_L$ dan $\dot{W}_{\text{net,masuk}}$ dalam satuan kW; (2) bagi kapasitas pendinginan dengan daya listrik atau poros bersih; (3) periksa konsistensi lewat $Q_H = Q_L (1 + 1/\text{COP}_R)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk lemari pendingin Subbab 3A ($\dot{Q}_L = 3{,}6$ kW, $\dot{W}_{\text{net,masuk}} = 1{,}2$ kW), diperoleh $\text{COP}_R = 3{,}6 / 1{,}2 = 3{,}0$. Latihan: Sebuah AC ruangan memiliki kapasitas pendinginan $2{,}64$ kW ($9000$ BTU/h) dan daya masuk $0{,}85$ kW; hitung $\text{COP}_R$ dan $\dot{Q}_H$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar label energi musiman seperti SEER atau CSPF lokal secara regulatif.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3A. Dibandingkan dengan $\text{COP}_{\text{HP}}$ pada Subbab 3C. Sumber: Moran dkk. (2018), Ch. 5 §5.6; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\text{COP}_R > 1$ melanggar Hukum I Termodinamika.</p>
  </details>
  <details>
  <summary><h3>C. Pompa Kalor dan Hubungan COP_HP = COP_R + 1</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan pemanasan ruang pada pompa kalor dari pendinginan pada refrigerator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan identitas aljabar antara $\text{COP}_{\text{HP}}$ dan $\text{COP}_R$ untuk siklus yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan hasil yang diinginkan: $Q_H$ pada pompa kalor versus $Q_L$ pada refrigerator</li>
    <li>Penurunan eksak $\text{COP}_{\text{HP}} = \text{COP}_R + 1$</li>
    <li>Keunggulan energi pompa kalor dibanding pemanas resistansi listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{COP}_{\text{HP}} = \frac{Q_H}{W_{\text{net,masuk}}} = \frac{Q_L + W_{\text{net,masuk}}}{W_{\text{net,masuk}}} = \text{COP}_R + 1$ (tak berdimensi, selalu $> 1$ untuk $Q_L > 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) pastikan apakah tujuan operasi adalah memanaskan ($Q_H$) atau mendinginkan ($Q_L$); (2) gunakan $\text{COP}_{\text{HP}} = Q_H/W_{\text{masuk}}$; (3) bila $\text{COP}_R$ diketahui untuk pasangan suhu sama, tambahkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin pendingin dengan $\text{COP}_R = 3{,}0$ bila dioperasikan sebagai pompa kalor pada kondisi yang sama menghasilkan $\text{COP}_{\text{HP}} = 3{,}0 + 1 = 4{,}0$, artinya $1$ kW listrik memindahkan $4{,}0$ kW kalor ke ruang hangat. Latihan: Suatu pompa kalor memasok $\dot{Q}_H = 12$ kW ke ruang pengering dengan daya kompresor $2{,}8$ kW; hitung $\text{COP}_{\text{HP}}$ dan $\text{COP}_R$ ekivalennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pompa kalor sumber tanah (geothermal) atau pompa kalor absorpsi berbahan bakar gas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3B. Batas teoretis maksimum kedua COP ditentukan pada Bab 7. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-4; Moran dkk. (2018), Ch. 5 §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\text{COP}_{\text{HP}} = \text{COP}_R$ atau mengurangkan $1$ alih-alih menambahkan $1$.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Satuan Kapasitas Pendinginan dalam Praktik</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan satuan teknik lapangan seperti ton refrigerasi (TR) dan BTU/h ke satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi satuan kapasitas pendinginan dan rasio efisiensi energi komersial (EER) ke kW dan COP tak berdimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $1\text{ TR} \approx 3{,}517$ kW ($12.000$ BTU/h)</li>
    <li>Hubungan EER (BTU/(h·W)) terhadap COP ($\text{COP} = \text{EER} / 3{,}412$)</li>
    <li>Pencegahan kesalahan pencampuran satuan daya listrik dan daya kalor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$1\text{ BTU/h} = 0{,}29307$ W, $1\text{ kW} = 3412{,}14$ BTU/h, $1\text{ TR} = 12.000\text{ BTU/h} = 3{,}5169$ kW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) ubah beban pendinginan ke kW dengan faktor $3{,}5169$ kW/TR atau $0{,}29307$ W/(BTU/h); (2) pastikan daya kompresor dalam kW; (3) hitung $\text{COP}_R = \dot{Q}_L(\text{kW})/\dot{W}_{\text{masuk}}(\text{kW})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chiller $10$ TR memiliki $\dot{Q}_L = 10 \times 3{,}5169 = 35{,}17$ kW. Bila daya listrik terukur $10{,}5$ kW, maka $\text{COP}_R = 35{,}17/10{,}5 = 3{,}35$ dan $\text{EER} = 3{,}35 \times 3{,}412 = 11{,}43$ BTU/(h·W). Latihan: Ubah AC $18.000$ BTU/h dengan daya $1{,}6$ kW ke dalam $\text{COP}_R$ dan kW pembuangan kondensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian sertifikasi AHRI atau SNI secara menyeluruh; fokus hanya pada konsistensi satuan untuk analisis Hukum II.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3B. Membantu pembaca menerjemahkan data katalog mesin ke latihan Bab 7 dan Bab 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-4; Borgnakke & Sonntag (2020), Ch. 6 §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi langsung angka BTU/h dengan kW dan menuliskannya sebagai COP.</p>
  </details>
  <details>
  <summary><h3>E. Pembanding Kinerja Sistem Pendingin dan Pemanas dalam Satu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek membiarkan pintu kulkas terbuka di ruang tertutup sebagai uji intuisi Hukum I dan II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa pengoperasian refrigerator dengan pintu terbuka justru memanaskan ruang tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan batas sistem meliputi seluruh ruangan terisolasi</li>
    <li>Energi masuk bersih sama dengan daya listrik kompresor $\dot{W}_{\text{listrik}}$</li>
    <li>Pembedaan dengan AC jendela yang membuang $\dot{Q}_H$ ke luar ruangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan energi dalam udara ruangan: $\frac{dU_{\text{ruang}}}{dt} = \dot{W}_{\text{listrik}} - \dot{Q}_{\text{rugi dinding}}$. Pada ruang adiabatik sempurna, $dU/dt = \dot{W}_{\text{listrik}} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: (1) tarik batas volume atur di dinding ruang terisolasi; (2) periksa semua energi yang melintasi batas; (3) abaikan $\dot{Q}_L$ dan $\dot{Q}_H$ karena keduanya terjadi di dalam batas ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kulkas $0{,}25$ kW yang pintunya terbuka di dapur tertutup adiabatik selama $2$ jam menambahkan energi $0{,}25 \times 2 \times 3600 = 1800$ kJ ke udara dapur sehingga suhu ruangan naik. Latihan: Mengapa AC portabel berselang tunggal tetap efektif mendinginkan ruangan hanya jika udara panas dibuang melalui selang keluar jendela?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek panas laten penguapan es di evaporator dalam model singkat udara kering.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3A-3C. Memperkuat pemahaman batas sistem dari Subbab 1E. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-4; Moran dkk. (2018), Ch. 5 §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai ruangan akan mendingin karena sisi depan evaporator mengeluarkan udara dingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pernyataan Kelvin-Planck, Clausius, dan Mesin Gerak Abadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan dua pernyataan klasik Hukum II Termodinamika, membuktikan ekuivalensi logis keduanya melalui kontradiksi, serta mengklasifikasikan mesin gerak abadi jenis pertama dan kedua.</p>
  <details>
  <summary><h3>A. Pernyataan Kelvin-Planck untuk Mesin Kalor</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan larangan konversi penuh kalor menjadi kerja dalam operasi siklis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan postulat Kelvin-Planck dengan tepat dan membedakan larangan siklis dari proses tunggal isotermal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi baku pernyataan Kelvin-Planck</li>
    <li>Syarat mutlak adanya minimal dua reservoir ($T_H$ dan $T_L$)</li>
    <li>Pembedaan proses tunggal ekspansi isotermal gas ideal dari siklus penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara matematis untuk mesin kalor siklis yang hanya berinteraksi dengan satu reservoir: $W_{\text{siklus}} \le 0$ (tidak mungkin $W_{\text{siklus}} > 0$ dengan $Q_L = 0$ dan $\eta_{\text{th}} = 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi klaim: (1) periksa apakah alat beroperasi dalam siklus; (2) hitung jumlah reservoir termal berbeda; (3) jika hanya satu reservoir dan $W_{\text{net,keluar}} > 0$, klaim melanggar Kelvin-Planck.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proses tunggal ekspansi isotermal reversibel gas ideal, $W = Q$, namun sistem tidak kembali ke keadaan awal. Untuk kembali secara siklis, sebagian kalor wajib dibuang ke suhu rendah. Latihan: Mengapa kapal laut tidak dapat berlayar terus-menerus hanya dengan mengekstrak kalor dari air laut ($Q_H$) dan membuang es ke belakang tanpa sumber energi lain?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyatakan postulat untuk operasi siklis makroskopis; tidak membahas fluktuasi mikroskopis Brownian.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2. Dipasangkan dengan pernyataan Clausius pada Subbab 4B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3; Moran dkk. (2018), Ch. 5 §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan Kelvin-Planck sebagai larangan $W = Q$ pada segala proses, padahal berlaku khusus untuk siklus dengan satu reservoir.</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan Clausius untuk Perangkat Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan larangan perpindahan kalor spontan dari benda dingin ke benda panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan postulat Clausius dengan tepat dan mengaitkannya dengan nilai $\text{COP}_R$ yang tidak dapat mencapai tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi baku pernyataan Clausius</li>
    <li>Makna frasa "tidak ada efek lain" dalam operasi siklis</li>
    <li>Implikasi $\text{COP}_R < \infty$ akibat keharusan $W_{\text{masuk}} > 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara matematis: tidak ada siklus yang satu-satunya efeknya memindahkan kalor $Q > 0$ dari $T_L$ ke $T_H > T_L$ tanpa $W_{\text{masuk}} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji klaim pendingin: (1) cek apakah suhu ruang yang didinginkan lebih rendah dari lingkungan; (2) cek apakah $\dot{W}_{\text{masuk}} = 0$; (3) jika keduanya benar tanpa perubahan lain, klaim melanggar Clausius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pendingin ruangan pasif yang diklaim mampu menurunkan suhu kamar dari $30^\circ\text{C}$ menjadi $20^\circ\text{C}$ saat udara luar $32^\circ\text{C}$ tanpa daya listrik maupun reaksi kimia melanggar Clausius. Latihan: Jelaskan perbedaan fisis antara pendinginan evaporatif di iklim kering (memanfaatkan gradien kelembapan) dengan pelanggaran Clausius.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transpor kalor kuantum; konteks sepenuhnya termodinamika teknik klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3. Dipakai dalam pembuktian ekuivalensi pada Subbab 4C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-4; Borgnakke & Sonntag (2020), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap refrigerator biasa melanggar Clausius karena memindahkan kalor dari dingin ke panas, padahal ia mengonsumsi kerja.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Ekuivalensi Pernyataan Kelvin-Planck dan Clausius</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara deduktif bahwa kedua postulat adalah dua wajah dari satu hukum alam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan melalui dua diagram gabungan bahwa pelanggaran Kelvin-Planck mengakibatkan pelanggaran Clausius dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti arah 1: pelanggaran KP (mesin $\eta = 100\%$) memicu pelanggaran Clausius</li>
    <li>Bukti arah 2: pelanggaran Clausius ($Q$ mengalir dingin ke panas) memicu pelanggaran KP</li>
    <li>Makna logis kesetaraan dua pernyataan negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan dua perangkat dalam satu batas imajiner: pada arah 1, $W = Q_H$ dari mesin pelanggar KP digunakan menggerakkan refrigerator biasa sehingga efek bersih hanyalah perpindahan $Q_L$ dari $T_L$ ke $T_H$. Pada arah 2, $Q_L$ dipompa balik dari $T_L$ ke $T_H$ tanpa kerja sehingga sistem gabungan menarik $Q_H - Q_L$ dari $T_H$ saja dan menghasilkan $W_{\text{net}} = Q_H - Q_L$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti grafis: (1) gambar mesin pelanggar di kiri dan mesin sah di kanan; (2) hubungkan keluaran kerja atau kalor sehingga interaksi ke salah satu reservoir saling meniadakan; (3) simpulkan kontradiksi terhadap pernyataan pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila mesin pelanggar KP mengambil $Q_H = 100$ kJ dan menghasilkan $W = 100$ kJ untuk menggerakkan refrigerator yang mengambil $Q_L = 300$ kJ dari $T_L$ dan membuang $Q_H' = 400$ kJ ke $T_H$, maka reservoir $T_H$ menerima bersih $300$ kJ langsung dari $T_L$ tanpa kerja eksternal. Latihan: Susun angka serupa untuk arah sebaliknya (pelanggar Clausius menghasilkan mesin $\eta = 100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti dilakukan secara makroskopis deduktif tanpa mengandaikan fungsi entropi terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4A dan 4B. Menegaskan kesatuan landasan menuju teorema Carnot di Bab 6. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-5; Moran dkk. (2018), Ch. 5 §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan hanya satu arah saja dan menganggap ekuivalensi sudah tuntas.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Mesin Gerak Abadi (PMM1 dan PMM2)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri khas usulan mesin mustahil berdasarkan hukum yang dilanggarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan Perpetual Motion Machine of the First Kind (PMM1) dari Second Kind (PMM2) pada studi kasus teknik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PMM1: menciptakan energi dari ketiadaan (melanggar Hukum I)</li>
    <li>PMM2: mengubah kalor satu reservoir penuh menjadi kerja (melanggar Hukum II)</li>
    <li>Strategi pemeriksaan klaim penghemat energi atau generator bebas bahan bakar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria diagnosis: PMM1 memiliki $E_{\text{keluar}} > E_{\text{masuk}}$ pada kondisi tunak ($\eta > 100\%$); PMM2 memiliki $E_{\text{keluar}} = E_{\text{masuk}}$ tetapi $\eta_{\text{th}} = 100\%$ atau $Q_L = 0$ pada siklus satu reservoir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit klaim mesin: (1) lakukan neraca energi Hukum I; bila keluar lebih besar dari masuk, klasifikasikan PMM1; (2) bila Hukum I cocok, uji arah kalor dan jumlah reservoir; bila melanggar KP atau Clausius, klasifikasikan PMM2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin uap yang memakai panas buang turbin untuk memanaskan air umpan hingga mendidih sempurna sehingga tidak perlu bahan bakar sekaligus tetap menghasilkan daya listrik diklasifikasikan sebagai PMM2 (atau PMM1 bila daya keluar melebihi kalor awal). Latihan: Klasifikasikan dua skema: (a) motor listrik memutar generator yang menyalakan kembali motor tersebut dan menyisakan daya lampu; (b) turbin gas tanpa pendinginan sama sekali dengan $\eta = 100\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PMM jenis ketiga (gesekan nol murni), cukup PMM1 dan PMM2 sesuai lingkup Hukum I dan II.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4A-4C. Menutup kerangka konseptual sebelum membahas reversibilitas pada Bab 5. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-6; Borgnakke & Sonntag (2020), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggolongkan mesin dengan efisiensi $95\%$ dari satu reservoir sebagai bukan PMM2; segala $\eta$ melebihi batas Carnot melanggar Hukum II.</p>
  </details>
  <details>
  <summary><h3>E. Pernyataan Hukum II dari Sudut Pandang Keterbatasan Aliran Kerja</h3></summary>
  <p><strong>Catatan:</strong> Merangkum implikasi operasional pernyataan klasik ke dalam aturan praktis insinyur mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan kedua postulat menjadi aturan batas perancangan alat konversi energi di industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada siklus daya tanpa media penolak kalor (kondensor, radiator, knalpot)</li>
    <li>Tidak ada sistem pendingin aktif tanpa pasokan kerja/energi berkualitas tinggi</li>
    <li>Konsekuensi terhadap ukuran fisik radiator dan menara pendingin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat operasional desain: $Q_L > 0$ untuk seluruh siklus daya; $W_{\text{masuk}} > 0$ (atau sumber kalor suhu lebih tinggi pada siklus absorpsi) untuk siklus pendingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tinjauan desain: (1) pastikan setiap siklus daya memiliki jalur pembuangan $Q_L$ ke reservoir $T_L$; (2) periksa kecukupan luas perpindahan kalor penolakan panas; (3) dokumentasikan batas suhu tertinggi dan terendah siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor bakar kendaraan selalu membutuhkan radiator atau sirip pendingin karena sekitar $60$-$70\%$ energi bahan bakar tidak dapat diubah menjadi kerja poros. Latihan: Identifikasi jalur pembuangan kalor $Q_L$ pada PLTG siklus terbuka, PLTU siklus tertutup, dan mesin diesel kapal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan manual perancangan radiator; fokus pada konsekuensi eksistensial dari Hukum II.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4A-4D. Menghantar langsung ke ide proses reversibel sebagai idealisasi batas pada Bab 5. Sumber: Moran dkk. (2018), Ch. 5 §5.2; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-3.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang siklus tertutup dengan asumsi kalor kondensor dapat di-nol-kan melalui isolasi sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Proses Reversibel, Irreversibel, dan Sumber Irreversibilitas Teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis proses ideal yang dapat dibalik tanpa jejak pada lingkungan versus proses nyata yang irreversibel, beserta sumber-sumber fisiknya di dalam perangkat mesin.</p>
  <details>
  <summary><h3>A. Definisi Proses Reversibel dan Uji Pembalikan Tanpa Jejak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi formal reversibilitas sebagai idealisasi pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan proses reversibel dan menjelaskan mengapa ia menghasilkan kerja maksimum serta menuntut kerja minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria sistem dan lingkungan kembali persis ke keadaan semula</li>
    <li>Peran proses reversibel sebagai tolok ukur matematis (seperti kurva ideal)</li>
    <li>Hubungan reversibilitas dengan kerja maksimum (ekspansi) dan minimum (kompresi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proses $1 \to 2$ reversibel bila ada lintasan balik $2 \to 1$ yang membuat $\Delta E_{\text{sis}} = 0$ dan tidak meninggalkan perubahan bersih di lingkungan ($Q_{\text{net,ling}} = 0, W_{\text{net,ling}} = 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji teoretis: (1) jalankan proses maju $1 \to 2$; (2) jalankan proses balik $2 \to 1$; (3) periksa apakah seluruh reservoir, massa, dan posisi pegas kembali identik tanpa sisa energi termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ayunan pendulum ideal tanpa hambatan udara dan gesekan poros kembali ke tinggi awalnya secara periodik, mendekati proses reversibel. Latihan: Jelaskan mengapa ekspansi gas melawan gaya pegas kuasi-statik tanpa gesekan mendekati reversibel dibandingkan ekspansi bebas ke ruang hampa.</p>
  <h4>Batas Cakupan</h4>
  <p>Proses reversibel tidak ada di alam dalam arti sempurna; dibahas sebagai batas asimtotik.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4. Dasar definisi reversibel internal dan eksternal pada Subbab 5E. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-7; Moran dkk. (2018), Ch. 5 §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu proses reversibel hanya karena sistemnya sendiri dapat dikembalikan ke keadaan awal dengan mengorbankan energi lingkungan.</p>
  </details>
  <details>
  <summary><h3>B. Gesekan Mekanis dan Disipasi Viskos Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber irreversibilitas yang mengubah kerja terorganisasi menjadi kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bagaimana gesekan padat dan viskositas fluida menurunkan kerja bersih mesin dan menaikkan suhu fluida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gesekan Coulomb pada cincin torak, bantalan, dan roda gigi</li>
    <li>Gesekan viskos internal pada aliran pipa, nosel, dan sudu turbin</li>
    <li>Sifat satu arah perubahan kerja menjadi energi dalam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya hilang gesekan poros $W_f = \tau_f \omega$ (W) dan rugi head fluida akibat gesekan viskos; seluruhnya berujung pada energi termal tak terpulihkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit rugi gesekan: (1) identifikasi pasangan permukaan bergerak relatif atau zona kecepatan tinggi fluida; (2) ukur kenaikan suhu lokal atau rugi tekanan; (3) kategorikan sebagai irreversibilitas internal perangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bantalan luncur yang mengalami torsi gesek $4$ N·m pada putaran $1500$ rpm ($\omega = 157{,}08$ rad/s), daya yang terdisipasi menjadi kalor adalah $4 \times 157{,}08 = 628{,}3$ W dan tidak dapat kembali menjadi torsi poros. Latihan: Hitung energi terdisipasi bila blok massa $20$ kg bergeser sejauh $5$ m di bidang datar dengan $\mu_k = 0{,}25$ ($g = 9{,}81$ m/s$^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus penurunan tekanan Darcy-Weisbach tidak dibahas mendalam di sini (milik rumpun Mekanika Fluida).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A. Digunakan lagi pada analisis rugi turbin dan kompresor Bab 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-7; Borgnakke & Sonntag (2020), Ch. 6 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gesekan hanya menggeser energi sementara tanpa mengurangi kerja berguna maksimum siklus.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi Bebas dan Ekspansi/Kompresi Tak Kuasi-Kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan irreversibilitas mekanis akibat laju gerak batas yang terlalu cepat atau tanpa hambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ekspansi bebas Joule dari ekspansi kuasi-setimbang serta mengidentifikasi dampaknya pada kerja batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi bebas gas menuju ruang hampa ($W = 0$)</li>
    <li>Penggunaan proses kuasi-setimbang (sangat lambat) untuk meminimalkan gelombang tekanan</li>
    <li>Ketidakseragaman tekanan lokal di depan piston yang bergerak cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspansi bebas adiabatik sistem terisolasi: $Q = 0$, $W = 0$, sehingga $\Delta U = 0$, sementara tekanan turun $P_2 < P_1$ secara tak terbalikkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) bandingkan tekanan gas $P$ terhadap tekanan lawan $P_{\text{ext}}$; (2) jika beda tekanan terbatas ($\Delta P$ besar), proses tak kuasi-setimbang dan irreversibel; (3) pada $P_{\text{ext}} = 0$, kerja batas sama dengan nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara dalam bejana $0{,}1\text{ m}^3$ pada $400$ kPa mengalami ekspansi bebas ke bejana vakum $0{,}1\text{ m}^3$ berdinding adiabatik. Karena $W=0$ dan $Q=0$, tekanan akhir menjadi $200$ kPa dan peluang menghasilkan kerja $P_1 V_1 \ln 2 = 27{,}73$ kJ lenyap. Latihan: Mengapa kompresi cepat torak motor menuntut kerja lebih besar daripada kompresi kuasi-setimbang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kuantitatif entropi ekspansi bebas hingga Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A dan definisi kerja batas Buku 61. Menjadi ilustrasi utama kenaikan entropi Bab 9. Sumber: Moran dkk. (2018), Ch. 5 §5.4; Borgnakke & Sonntag (2020), Ch. 6 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $W = \int P\,dV$ untuk ekspansi bebas ke vakum meskipun tekanan batas tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>D. Perpindahan Kalor Akibat Perbedaan Suhu Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa beda suhu besar antar fluida memperbesar irreversibilitas termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat perpindahan kalor reversibel ($\Delta T \to 0$) dan alasan kompromi luas penukar kalor di industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalor melewati beda suhu terbatas $\Delta T = T_H - T_L > 0$</li>
    <li>Idealisasi perpindahan kalor isotermal diferensial ($dT \to 0$)</li>
    <li>Tukar guling (trade-off) antara $\Delta T$ kecil dan ukuran fisik alat penukar kalor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perpindahan kalor konduksi/konveksi proporsional dengan $\Delta T$ ($\dot{Q} = U A \Delta T_{\text{lm}}$). Menurunkan $\Delta T \to 0$ pada $\dot{Q}$ tetap memaksa $A \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tinjauan: (1) catat suhu kedua sisi dinding penukar kalor; (2) ukur $\Delta T$ sebagai sumber irreversibilitas termal; (3) bandingkan apakah penurunan $\Delta T$ layak secara fisik dan ukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketel uap menerima kalor dari gas pembakaran $1200$ K menuju air mendidih $550$ K; beda suhu $650$ K ini menyebabkan degradasi mutu energi besar meskipun ketel terisolasi sempurna tanpa bocor panas keluar. Latihan: Mengapa penukar kalor ideal membutuhkan luas permukaan tak hingga bila $\Delta T = 0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kuantitatif pembangkitan entropi penukar kalor dipelajari di Bab 16 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5B. Terhubung erat dengan efisiensi siklus nyata pada Bab 6 dan optimasi Bejan di Bab 18. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-7; Bejan (1996), Ch. 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketel yang terisolasi baik dari atmosfer berarti bebas dari irreversibilitas perpindahan kalor.</p>
  </details>
  <details>
  <summary><h3>E. Reversibilitas Internal, Eksternal, dan Total</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan lokasi terjadinya irreversibilitas di dalam atau di luar batas sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan proses sebagai internally reversible, externally reversible, atau totally reversible.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Irreversibilitas internal di dalam batas sistem (gesekan fluida, pencampuran)</li>
    <li>Irreversibilitas eksternal di luar batas sistem (beda suhu di batas terhadap lingkungan)</li>
    <li>Syarat proses reversibel total: bebas irreversibilitas internal dan eksternal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi tiga tingkat: internally reversible (keadaan kuasi-setimbang di seluruh sistem tanpa gesekan), externally reversible (tidak ada $\Delta T$ terbatas antara batas sistem dan reservoir), totally reversible (keduanya terpenuhi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) tetapkan batas sistem secara tegas; (2) periksa gesekan, pencampuran, dan ekspansi bebas di dalam batas; (3) periksa apakah $T_{\text{batas}} = T_{\text{reservoir}}$ saat kalor menembus batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air mendidih secara kuasi-setimbang pada $100^\circ\text{C}$ di dalam wadah yang dipanaskan pelat $150^\circ\text{C}$. Jika batas hanya mencakup air, prosesnya internally reversible, namun tidak externally reversible karena ada beda $50^\circ\text{C}$ di batas luar. Latihan: Klasifikasikan proses pemanasan yang sama bila batas diperluas mencakup pelat $150^\circ\text{C}$ tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep ini akan langsung digunakan dalam definisi integral Clausius ($\delta Q/T$ dengan $T$ batas) di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A-5D. Penting untuk memahami ketepatan batas suhu pada neraca entropi Bab 16. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-7; Moran dkk. (2018), Ch. 5 §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas sistem tidak memengaruhi label reversibilitas internal versus eksternal.</p>
  </details>
  <details>
  <summary><h3>F. Pencampuran, Reaksi Kimia, dan Resistansi Listrik sebagai Irreversibilitas Lain</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi peta sumber irreversibilitas di luar gesekan dan perpindahan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa pencampuran dua fluida, pembakaran, dan pemanasan Joule bersifat satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencampuran air panas dan dingin tanpa kerja pemisah</li>
    <li>Hambatan listrik ($I^2 R$) mengubah kerja listrik langsung menjadi kalor</li>
    <li>Pembakaran bahan bakar sebagai reaksi kimia tak terbalikkan spontan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya disipasi listrik $P_{\text{Joule}} = I^2 R$ (W); seluruhnya setara dengan laju kalor yang masuk ke energi dalam penghantar tanpa arah balik spontan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) cek keberadaan resistor listrik, ruang campur, atau ruang bakar dalam perangkat; (2) tandai sebagai sumber irreversibilitas internal jika berada di dalam batas sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemanas air listrik berdaya $1500$ W ($I = 6{,}82$ A, $R = 32{,}26\,\Omega$) mengubah kerja listrik berkualitas tinggi menjadi kalor suhu $60^\circ\text{C}$; memanaskan kawat itu tidak akan menghasilkan arus $6{,}82$ A. Latihan: Sebutkan dua sumber irreversibilitas di dalam keran pencampur air mandi (mixer valve).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail entropi reaksi pembakaran dan termokimia tidak dibahas di Buku 62 (milik Buku 69-71).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5B-5E. Melengkapi seluruh inventaris irreversibilitas sebelum masuk ke siklus Carnot Bab 6. Sumber: Borgnakke & Sonntag (2020), Ch. 6 §6.4; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa katup pencampur adiabatik tetap irreversibel meskipun tidak ada kalor hilang ke luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Siklus Carnot dan Prinsip-Prinsip Carnot</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan siklus reversibel total paling terkenal dalam termodinamika, yaitu Siklus Carnot, serta membuktikan kedua prinsip Carnot yang menjadi landasan skala suhu termodinamika absolut.</p>
  <details>
  <summary><h3>A. Empat Proses Pembentuk Siklus Daya Carnot</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan tahapan reversibel total siklus Carnot pada diagram $P$-$v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan empat proses penyusun siklus daya Carnot dan mengidentifikasi arah kalor serta kerja di tiap tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1-2: Ekspansi isotermal reversibel ($T_H$ tetap, menerima $Q_H$)</li>
    <li>2-3: Ekspansi adiabatik reversibel ($T_H \to T_L$, $Q = 0$)</li>
    <li>3-4: Kompresi isotermal reversibel ($T_L$ tetap, melepas $Q_L$)</li>
    <li>4-1: Kompresi adiabatik reversibel ($T_L \to T_H$, $Q = 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram $P$-$v$: kurva isotermal ($Pv = C$ untuk gas ideal) lebih landai daripada kurva adiabatik ($Pv^k = C$). Luas tertutup kurva $1$-$2$-$3$-$4$-$1$ menyatakan kerja bersih $W_{\text{net,keluar}}$ (kJ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggambaran: (1) gambar dua isoterm $T_H$ (atas) dan $T_L$ (bawah); (2) hubungkan dengan dua kurva adiabatik yang lebih curam; (3) beri panah searah jarum jam untuk siklus daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gas ideal dengan $T_H = 800$ K dan $T_L = 300$ K, seluruh pemasukan kalor terjadi pada $800$ K dan seluruh penolakan kalor terjadi pada $300$ K sehingga tidak ada $\Delta T$ terbatas terhadap reservoir. Latihan: Tunjukkan secara geometris pada diagram $P$-$v$ mengapa menaikkan $T_H$ sambil menjaga $T_L$ tetap memperbesar luas kerja bersih.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram $T$-$s$ siklus Carnot baru diperkenalkan secara penuh di Bab 11; di sini analisis memakai diagram $P$-$v$.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5. Menjadi acuan analisis siklus Carnot terbalik pada Subbab 6B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-8; Moran dkk. (2018), Ch. 5 §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar siklus Carnot dengan proses isobarik atau isokhorik, padahal wajib dua isotermal dan dua adiabatik reversibel.</p>
  </details>
  <details>
  <summary><h3>B. Siklus Carnot Terbalik untuk Pendinginan dan Pemompaan Kalor</h3></summary>
  <p><strong>Catatan:</strong> Membalik arah keempat proses Carnot untuk menghasilkan kerja masuk dan perpindahan kalor dari $T_L$ ke $T_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan siklus Carnot terbalik dan membandingkan arah perpindahan energi terhadap siklus daya Carnot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan jarum jam pada diagram $P$-$v$</li>
    <li>Penerimaan $Q_L$ secara isotermal pada $T_L$ dan pelepasan $Q_H$ pada $T_H$</li>
    <li>Kebutuhan kerja bersih masuk $W_{\text{net,masuk}} = Q_H - Q_L$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua proses tetap reversibel total: 1-4 ekspansi adiabatik ($T_H \to T_L$), 4-3 ekspansi isotermal ($T_L$, serap $Q_L$), 3-2 kompresi adiabatik ($T_L \to T_H$), 2-1 kompresi isotermal ($T_H$, buang $Q_H$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) balik setiap panah proses siklus daya Carnot; (2) ubah tanda $Q_H$ menjadi keluar dan $Q_L$ menjadi masuk; (3) ubah $W_{\text{net}}$ menjadi kerja masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siklus Carnot terbalik yang membuang $Q_H = 500$ kJ pada $320$ K dan menyerap $Q_L = 400$ kJ pada $256$ K memerlukan $W_{\text{net,masuk}} = 100$ kJ sehingga $\text{COP}_R = 4{,}0$ dan $\text{COP}_{\text{HP}} = 5{,}0$. Latihan: Jelaskan mengapa pompa kalor nyata tidak dapat menggunakan proses ekspansi dua fase secara reversibel penuh seperti Carnot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelemahan praktis kondensor-kompresor uap basah secara detail (dibahas di rumpun Refrigerasi).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6A dan Bab 3. Dipakai pada pembuktian plafon COP di Bab 7. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-8; Borgnakke & Sonntag (2020), Ch. 6 §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap membalik siklus Carnot mengubah besaran rasio $Q_H/Q_L$ antara kedua reservoir yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Carnot Pertama: Batas Efisiensi Mesin Irreversibel</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tidak ada mesin kalor nyata yang mampu melampaui mesin reversibel pada suhu reservoir sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dan membuktikan Prinsip Carnot pertama menggunakan skenario kontradiksi terhadap Kelvin-Planck.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi prinsip: $\eta_{\text{th,irrev}} < \eta_{\text{th,rev}}$ antara $T_H$ dan $T_L$ yang sama</li>
    <li>Konstruksi bukti dengan mesin irreversibel dan mesin reversibel yang dibalik</li>
    <li>Makna praktis bahwa pengurangan irreversibilitas selalu meningkatkan efisiensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan pada $Q_H$ sama: jika diandaikan $W_{\text{irrev}} > W_{\text{rev}}$, pembalikan mesin reversibel memberikan selisih kerja positif $W_{\text{irrev}} - W_{\text{rev}} > 0$ hanya dari $T_L$, melanggar Kelvin-Planck.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: (1) operasikan kedua mesin dengan $Q_H$ identik; (2) balik mesin reversibel menjadi pompa kalor; (3) batalkan interaksi pada reservoir $T_H$; (4) tunjukkan bahwa sistem gabungan melanggar Kelvin-Planck.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika mesin reversibel antara $T_H$ dan $T_L$ memiliki efisiensi $45\%$, maka tidak ada mesin diesel, turbin gas, atau Rankine nyata di antara kedua suhu tersebut yang bisa mencapai $46\%$. Latihan: Lakukan bukti serupa jika diandaikan $\text{COP}_{R,\text{irrev}} > \text{COP}_{R,\text{rev}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk siklus daya di antara dua reservoir bersuhu konstan; siklus dengan suhu bervariasi dibahas pada rata-rata suhu Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6A-6B dan Bab 4. Melengkapi Prinsip Carnot kedua pada Subbab 6D. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-9; Moran dkk. (2018), Ch. 5 §5.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan mesin irreversibel bisa menyamai mesin reversibel; prinsip menyatakan harus lebih kecil ketat ($<$).</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Carnot Kedua: Independensi terhadap Fluida Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa seluruh mesin reversibel pada dua reservoir sama memiliki efisiensi identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa efisiensi mesin reversibel tidak bergantung pada jenis fluida kerja (udara, uap, helium) maupun konfigurasi mekanisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi prinsip: $\eta_{\text{th,rev},A} = \eta_{\text{th,rev},B}$</li>
    <li>Pembuktian silang dengan membalik salah satu mesin</li>
    <li>Implikasi universal: $\eta_{\text{th,rev}}$ hanya fungsi dari $(T_H, T_L)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua mesin reversibel $A$ dan $B$ di antara $T_H$ dan $T_L$: $\eta_A = \eta_B = f(T_H, T_L)$. Fluida kerja tidak muncul dalam fungsi $f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: (1) andaikan $\eta_A > \eta_B$; (2) balik mesin $B$ (sah karena $B$ reversibel); (3) kontradiksi Kelvin-Planck muncul; (4) tukar peran $A$ dan $B$ sehingga $\eta_B > \eta_A$ juga mustahil; simpulkan $\eta_A = \eta_B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin Carnot berfluida kerja gas helium dan mesin Carnot berfluida kerja uap air yang sama-sama beroperasi antara $900$ K dan $300$ K memiliki efisiensi persis sama, meskipun tekanan operasinya sangat berbeda. Latihan: Mengapa pernyataan ini sangat penting dalam pendefinisian skala suhu mutlak pada Bab 7?</p>
  <h4>Batas Cakupan</h4>
  <p>Kemandirian fluida hanya berlaku untuk efisiensi teoretis reversibel, bukan daya per satuan volume atau ukuran mesin nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6C. Menjadi jembatan langsung menuju skala suhu Kelvin di Bab 7. Sumber: Moran dkk. (2018), Ch. 5 §5.8; Borgnakke & Sonntag (2020), Ch. 6 §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fluida kerja dengan kalor jenis lebih tinggi otomatis memberikan efisiensi Carnot lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Kendala Praktis Implementasi Siklus Carnot di Industri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa siklus Carnot tidak dibangun secara langsung sebagai pembangkit komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan hambatan teknis utama dalam mewujudkan proses isotermal dan kompresi dua fase Carnot secara mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesulitan perpindahan kalor cepat secara isotermal pada piston</li>
    <li>Rasio kerja balik besar pada kompresi gas Carnot</li>
    <li>Keterbatasan pompa menangani campuran uap-cair basah dan batas metalurgi $T_H$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi tinggi membutuhkan $T_H$ tinggi dan $T_L$ rendah, namun siklus gas Carnot menghasilkan tekanan puncak sangat besar untuk kerja bersih per siklus kecil (mean effective pressure rendah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi kelayakan: (1) periksa laju perpindahan kalor pada langkah isotermal; (2) periksa fase fluida masuk kompresor/pompa; (3) bandingkan rasio kerja balik terhadap siklus praktis (Rankine/Brayton).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam pembangkit uap, kompresi isotermal atau isentropik campuran uap-cair ke keadaan cair jenuh memicu kavitasi serta keausan bilah kompresor, sehingga Rankine mengondensasikan seluruh uap menjadi cair penuh terlebih dahulu. Latihan: Bandingkan satu keunggulan teoretis dan dua kelemahan praktis siklus Carnot uap.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian perbaikan siklus Rankine dan Brayton (reheat, regenerasi) dipelajari pada Buku 66-68.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6A-6D. Memberi perspektif rekayasa nyata sebelum penurunan matematis Bab 7. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-8; Borgnakke & Sonntag (2020), Ch. 6 §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan insinyur menggunakan siklus Rankine karena efisiensi termalnya lebih tinggi daripada Carnot pada batas suhu yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Skala Suhu Termodinamika Absolut dan Efisiensi Maksimum Siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan skala suhu mutlak (Kelvin) dari Prinsip Carnot kedua, lalu merumuskan batas atas kinerja seluruh mesin kalor, refrigerator, dan pompa kalor sebagai fungsi murni suhu reservoir.</p>
  <details>
  <summary><h3>A. Penurunan Skala Suhu Termodinamika (Kelvin)</h3></summary>
  <p><strong>Catatan:</strong> Membangun skala suhu yang sama sekali bebas dari sifat fisis termometer tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan fungsional $(Q_H / Q_L)_{\text{rev}} = T_H / T_L$ berdasarkan dua mesin reversibel seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan umum $Q_H/Q_L = f(T_H, T_L)$ dari Prinsip Carnot kedua</li>
    <li>Sifat perkalian mesin seri melalui reservoir antara $T_M$</li>
    <li>Pilihan Kelvin: $\phi(T) = T$ sehingga $(Q_H/Q_L)_{\text{rev}} = T_H/T_L$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua mesin reversibel seri antara $T_1, T_2, T_3$: $(Q_1/Q_2)_{\text{rev}} = \phi(T_1)/\phi(T_2)$ dan $(Q_2/Q_3)_{\text{rev}} = \phi(T_2)/\phi(T_3)$, menghasilkan $(Q_1/Q_3)_{\text{rev}} = \phi(T_1)/\phi(T_3)$. Skala Kelvin memilih $\phi(T) = T$ dengan $T\text{ (K)} = T\text{ }(^\circ\text{C}) + 273{,}15$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi wajib: (1) seluruh rumus rasio kalor Carnot wajib memakai suhu mutlak (K atau R); (2) tambahkan $273{,}15$ pada Celsius (atau $273$ untuk taksiran cepat bila diminta); (3) periksa $T_H > T_L > 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin reversibel menyerap $Q_H = 1200$ kJ pada $600^\circ\text{C}$ ($873{,}15$ K) dan membuang kalor pada $27^\circ\text{C}$ ($300{,}15$ K). Kalor buang minimumnya $Q_L = 1200 \times (300{,}15/873{,}15) = 412{,}51$ kJ. Latihan: Tunjukkan berapa persen galat bila mahasiswa keliru memakai rasio $27/600$ dibandingkan $300{,}15/873{,}15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar metrologi ITS-90 atau definisi konstanta Boltzmann SI 2019 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6. Menjadi dasar seluruh perhitungan efisiensi dan COP Carnot di Subbab 7B-7D. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-10; Moran dkk. (2018), Ch. 5 §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusi suhu Celsius ($^\circ\text{C}$) secara langsung ke dalam rasio $T_L/T_H$.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Termal Carnot sebagai Plafon Mesin Kalor</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan efisiensi termal maksimum untuk dua reservoir tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\eta_{\text{th,rev}} = 1 - T_L/T_H$ dan menguji kelayakan klaim kinerja mesin kalor nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\eta_{\text{th,rev}} = 1 - T_L/T_H$</li>
    <li>Tiga kasus diagnosis: reversibel ($=$), irreversibel ($<$), mustahil ($>$)</li>
    <li>Alasan praktis mengapa $\eta_{\text{th,rev}} < 1$ karena $T_L = 0$ K tak terjangkau</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{th,rev}} = 1 - \frac{T_L}{T_H}$ dengan $T_H, T_L$ dalam Kelvin. Kriteria uji mesin: $\eta_{\text{th}} < \eta_{\text{th,rev}}$ (nyata/irreversibel), $= \eta_{\text{th,rev}}$ (reversibel), $> \eta_{\text{th,rev}}$ (mustahil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi klaim: (1) ubah $T_H$ dan $T_L$ ke K; (2) hitung $\eta_{\text{th,rev}}$; (3) hitung $\eta_{\text{th,klaim}} = W_{\text{net}}/Q_H$; (4) bandingkan kedua angka untuk memutuskan kelayakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin kalor beroperasi antara $800$ K dan $300$ K memiliki plafon Carnot $\eta_{\text{th,rev}} = 1 - 300/800 = 0{,}625 = 62{,}5\%$. Bila sebuah purwarupa diklaim menghasilkan $W = 700$ kJ dari $Q_H = 1000$ kJ ($70\%$), klaim dinyatakan mustahil karena melampaui $62{,}5\%$. Latihan: Tentukan suhu $T_H$ minimum yang diperlukan agar efisiensi Carnot mencapai $55\%$ bila $T_L = 298$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan perpindahan kalor waktu terbatas (dibahas sebagai efisiensi Curzon-Ahlborn secara singkat di Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7A dan Subbab 2C. Digunakan kembali pada pembandingan siklus di Bab 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-11; Borgnakke & Sonntag (2020), Ch. 6 §6.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan efisiensi Carnot $62{,}5\%$ sebagai efisiensi yang pasti dicapai oleh mesin diesel pada suhu puncak tersebut.</p>
  </details>
  <details>
  <summary><h3>C. COP Maksimum Refrigerator dan Pompa Kalor Carnot</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas atas kinerja siklus pendingin dan pemanas ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{COP}_{R,\text{rev}}$ dan $\text{COP}_{\text{HP,rev}}$ serta memvalidasi klaim mesin pendingin nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $\text{COP}_{R,\text{rev}} = 1/(T_H/T_L - 1) = T_L/(T_H - T_L)$</li>
    <li>Penurunan $\text{COP}_{\text{HP,rev}} = 1/(1 - T_L/T_H) = T_H/(T_H - T_L)$</li>
    <li>Pemeriksaan identitas $\text{COP}_{\text{HP,rev}} = \text{COP}_{R,\text{rev}} + 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{COP}_{R,\text{rev}} = \frac{T_L}{T_H - T_L}$ dan $\text{COP}_{\text{HP,rev}} = \frac{T_H}{T_H - T_L}$ (keduanya tak berdimensi, $T_H$ dan $T_L$ dalam K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) identifikasi suhu ruang dingin $T_L$ dan suhu pembuangan $T_H$ dalam K; (2) hitung plafon COP reversibel sesuai fungsi alat; (3) bandingkan $\text{COP}_{\text{aktual}}$ terhadap plafon tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Freezer beroperasi pada $-18^\circ\text{C}$ ($255{,}15$ K) di ruang $27^\circ\text{C}$ ($300{,}15$ K). Plafon $\text{COP}_{R,\text{rev}} = 255{,}15/(300{,}15 - 255{,}15) = 5{,}67$. Jika digunakan sebagai pompa kalor pada pasangan suhu sama, $\text{COP}_{\text{HP,rev}} = 300{,}15/45 = 6{,}67$. Latihan: Hitung daya listrik minimum untuk mempertahankan ruang dingin pada $2^\circ\text{C}$ saat beban kalor masuk $5$ kW dan udara luar $35^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada perpindahan kalor dengan beda suhu eksternal nol; refrigeran nyata membutuhkan $\Delta T$ tambahan di evaporator dan kondensor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7A dan Bab 3. Dipakai dalam perbandingan efisiensi perangkat pendingin pada Bab 16. Sumber: Moran dkk. (2018), Ch. 5 §5.10; Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $\text{COP}_{R,\text{rev}} = T_H/(T_H - T_L)$ yang sebenarnya milik pompa kalor.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Kinerja terhadap $T_H$ dan $T_L$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efektivitas menaikkan $T_H$ versus menurunkan $T_L$ pada siklus daya maupun pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan secara kalkulus diferensial parameter suhu mana yang memberi peningkatan efisiensi atau COP paling besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial $\partial \eta_{\text{rev}}/\partial T_H = T_L/T_H^2$ dan $\partial \eta_{\text{rev}}/\partial T_L = -1/T_H$</li>
    <li>Perbandingan pengaruh $\Delta T$ sama pada sisi panas dan sisi dingin</li>
    <li>Sensitivitas $\text{COP}_R$ ketika suhu evaporator turun drastis (kriogenik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $T_H > T_L$, berlaku $\left|\frac{\partial \eta_{\text{rev}}}{\partial T_L}\right| = \frac{1}{T_H} > \frac{T_L}{T_H^2} = \frac{\partial \eta_{\text{rev}}}{\partial T_H}$. Menurunkan $T_L$ sebesar $\Delta T$ menaikkan efisiensi Carnot lebih besar daripada menaikkan $T_H$ sebesar $\Delta T$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan: (1) tetapkan titik dasar $(T_H, T_L)$; (2) hitung $\eta_1$ untuk $T_H + \Delta T$ dan $\eta_2$ untuk $T_L - \Delta T$; (3) evaluasi kendala fisis (suhu lingkungan membatasi penurunan $T_L$, batas material membatasi kenaikan $T_H$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari dasar $T_H = 800$ K dan $T_L = 300$ K ($\eta = 62{,}50\%$): menaikkan $T_H$ sebesar $50$ K memberi $\eta = 1 - 300/850 = 64{,}71\%$ ($+2{,}21$ poin); menurunkan $T_L$ sebesar $50$ K memberi $\eta = 1 - 250/800 = 68{,}75\%$ ($+6{,}25$ poin). Latihan: Hitung persentase kenaikan daya listrik minimum refrigerator saat $T_L$ turun dari $260$ K ke $200$ K pada $T_H = 300$ K dan $\dot{Q}_L$ tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji batas termodinamika reversibel; analisis biaya material tahan suhu tinggi tidak dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7B-7C. Memberi intuisi kuat untuk strategi optimasi siklus uap/gas di Buku 66-68. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-11; Borgnakke & Sonntag (2020), Ch. 6 §6.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan menaikkan $T_H$ selalu lebih menguntungkan daripada menurunkan $T_L$ dalam besaran derajat yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Mesin Kalor Bertingkat (Seri/Cascade) pada Batas Reversibel</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem dua mesin reversibel berurutan yang berbagi reservoir perantara $T_M$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suhu antara $T_M$, kerja tiap tingkat, dan membuktikan efisiensi gabungan sama dengan satu mesin Carnot tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan kalor pada reservoir perantara ($Q_{L,1} = Q_{H,2}$)</li>
    <li>Kondisi suhu $T_M$ untuk pembagian kerja sama besar (rata-rata aritmetika)</li>
    <li>Kondisi suhu $T_M$ untuk efisiensi kedua tingkat sama besar (rata-rata geometrik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua mesin reversibel seri: $\eta_{\text{gab}} = 1 - T_L/T_H$. Jika $W_1 = W_2$, maka $T_M = (T_H + T_L)/2$. Jika $\eta_1 = \eta_2$, maka $T_M = \sqrt{T_H T_L}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian: (1) tulis $\eta_1 = 1 - T_M/T_H$ dan $\eta_2 = 1 - T_L/T_M$; (2) terapkan kendala ($W_1 = W_2$ atau $\eta_1 = \eta_2$); (3) hitung $T_M$, $W_1$, $W_2$, dan $\eta_{\text{gab}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua mesin Carnot seri bekerja antara $900$ K dan $300$ K. Agar $W_1 = W_2$, $T_M = (900 + 300)/2 = 600$ K ($\eta_1 = 33{,}33\%, \eta_2 = 50{,}0\%$). Agar $\eta_1 = \eta_2$, $T_M = \sqrt{900 \times 300} = 519{,}62$ K ($\eta_1 = \eta_2 = 42{,}26\%$). Keduanya menghasilkan $\eta_{\text{gab}} = 66{,}67\%$. Latihan: Hitung daya masing-masing mesin jika $Q_H = 1000$ kW pada kasus $T_M = 519{,}62$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan khusus siklus kombinasi PLTGU nyata dengan beda suhu penukar kalor dibahas di Buku 66-68.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7A-7B. Melatih manipulasi aljabar rasio kalor-suhu sebelum masuk ke integral Clausius Bab 8. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6 §6-11; Moran dkk. (2018), Ch. 5 §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan efisiensi secara langsung sebagai $\eta_{\text{gab}} = \eta_1 + \eta_2$ (yang benar adalah $1 - (1-\eta_1)(1-\eta_2)$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ketidaksamaan Clausius dan Sifat Keadaan Entropi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fondasi matematis kuantitatif Hukum II, yaitu ketidaksamaan Clausius, lalu menunjukkan bagaimana kesamaan pada siklus reversibel melahirkan sifat keadaan baru yang disebut entropi ($S$).</p>
  <details>
  <summary><h3>A. Penurunan dan Makna Ketidaksamaan Clausius</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan integral siklis $\oint \delta Q/T \le 0$ untuk sembarang siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketidaksamaan Clausius dan menafsirkan tanda sama dengan versus lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema mesin reversibel tambahan yang memasok kalor ke sistem siklis</li>
    <li>Penerapan pernyataan Kelvin-Planck pada sistem gabungan</li>
    <li>Makna tanda: $=0$ (reversibel internal), $<0$ (irreversibel), $>0$ (mustahil)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\oint \frac{\delta Q}{T_b} \le 0$ (kJ/K), di mana $T_b$ (K) adalah suhu mutlak pada batas sistem tempat $\delta Q$ berpindah, dengan konvensi $\delta Q > 0$ masuk ke sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji siklus: (1) bagi siklus menjadi proses-proses berbatas suhu konstan atau fungsi diketahui; (2) hitung $\sum Q_i / T_{b,i}$ dengan tanda kalor masuk positif dan keluar negatif; (3) uji hasil terhadap $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin menerima $Q_H = 1000$ kJ pada $T_H = 1000$ K dan membuang $Q_L = 600$ kJ pada $T_L = 400$ K. Integral Clausiusnya adalah $1000/1000 - 600/400 = 1{,}0 - 1{,}5 = -0{,}5$ kJ/K $< 0$, artinya siklus mungkin tetapi irreversibel. Latihan: Tentukan nilai maksimum $Q_L$ yang membuat siklus tersebut tepat reversibel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanda integral berlaku untuk batas tertutup; tidak boleh mengganti $T_b$ dengan suhu inti fluida bila terdapat beda suhu internal yang tidak seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7 dan Kelvin-Planck Bab 4. Menjadi landasan langsung pendefinisian entropi di Subbab 8B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-1; Moran dkk. (2018), Ch. 6 §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada kalor keluar atau memasukkan suhu Celsius ke penyebut $T_b$.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Entropi sebagai Sifat Keadaan Ekstensif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa integral $\int_1^2 (\delta Q/T)_{\text{int rev}}$ tidak bergantung pada lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan perubahan entropi $dS = (\delta Q/T)_{\text{int rev}}$ dan membedakan besaran ekstensif $S$ dari intensif $s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti independensi lintasan memakai dua lintasan reversibel $A, B$ dan lintasan balik $C$</li>
    <li>Definisi $dS = (\delta Q/T)_{\text{int rev}}$ dan $\Delta S = S_2 - S_1$</li>
    <li>Sifat entropi sebagai properti keadaan (tidak bergantung pada proses aktual)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Entropi total $S$ (kJ/K) dan entropi spesifik $s = S/m$ (kJ/(kg·K)). Untuk sembarang dua keadaan $1$ dan $2$: $S_2 - S_1 = \int_1^2 \left(\frac{\delta Q}{T}\right)_{\text{int rev}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung $\Delta S$ proses nyata: (1) catat keadaan awal $1$ dan akhir $2$; (2) abaikan lintasan irreversibel aktual untuk mencari $\Delta S$; (3) pilih satu lintasan reversibel internal imajiner dari $1$ ke $2$ lalu integralkan $\delta Q/T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu gas berawal pada $(P_1, T_1)$ dan berakhir pada $(P_2, T_2)$. Baik dicapai melalui ekspansi bebas adiabatik maupun ekspansi isotermal reversibel, perubahan entropinya $\Delta S = S_2 - S_1$ bernilai persis sama. Latihan: Mengapa penyebut $T$ pada definisi $dS = \delta Q/T$ wajib menyertakan keterangan "int rev"?</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi murni klasik makroskopis; interpretasi statistik Boltzmann $S = k_B \ln \Omega$ berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8A. Menghoreografikan seluruh Bab 9-16. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-1; Borgnakke & Sonntag (2020), Ch. 7 §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\Delta S = \int \delta Q/T$ untuk proses irreversibel tanpa menambahkan suku pembangkitan entropi $S_{\text{gen}}$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Khusus Perpindahan Kalor Isotermal Reversibel Internal</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan integral definisi entropi saat suhu batas sistem konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\Delta S = Q/T_0$ pada proses perubahan fase atau reservoir termal bersuhu tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengeluaran $T_0$ dari tanda integral saat suhu konstan</li>
    <li>Penerapan pada peleburan es, penguapan air pada tekanan tetap, dan reservoir</li>
    <li>Penerapan pada persamaan $S_{\text{ling}} = Q_{\text{ling}}/T_{\text{ling}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta S = \int_1^2 \frac{\delta Q}{T_0} = \frac{Q}{T_0}$ (kJ/K), dengan $Q > 0$ bila masuk ke benda/reservoir dan $Q < 0$ bila keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan suhu $T_0$ benar-benar tetap selama perpindahan $Q$; (2) konversi $T_0$ ke Kelvin; (3) bagi $Q$ (kJ) dengan $T_0$ (K) menggunakan tanda sesuai arah kalor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tekanan $101{,}325$ kPa, $2$ kg air cair jenuh menguap sempurna pada $100^\circ\text{C}$ ($373{,}15$ K) dengan kalor laten $h_{fg} = 2256{,}5$ kJ/kg ($Q = 4513$ kJ). Maka $\Delta S = 4513 / 373{,}15 = 12{,}094$ kJ/K. Latihan: Hitung perubahan entropi reservoir lingkungan pada $25^\circ\text{C}$ yang melepas kalor $600$ kJ ke mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika suhu zat berubah secara signifikan selama pemanasan (lihat Bab 13-14).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8B. Dipakai terus untuk menghitung $\Delta S_{\text{reservoir}}$ di Bab 9 dan Bab 16. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-1; Moran dkk. (2018), Ch. 6 §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\Delta S = Q/T$ saat memanaskan air cair dari $25^\circ\text{C}$ ke $90^\circ\text{C}$ padahal suhunya terus berubah.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Fundamental Antara Kalor dan Entropi</h3></summary>
  <p><strong>Catatan:</strong> Memutus miskonsepsi bahwa entropi identik dengan kalor yang tersimpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik fisis kalor $Q$ (fungsi lintasan) dan entropi $S$ (fungsi keadaan) secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$Q$ hanya ada di batas saat proses; $S$ adalah sifat zat yang tersimpan</li>
    <li>Kalor dapat dikonservasi pada ketiadaan kerja; entropi dapat dibangkitkan tetapi tidak dimusnahkan</li>
    <li>Proses adiabatik reversibel vs adiabatik irreversibel terhadap $\Delta S$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses adiabatik ($Q = 0$), $\Delta S = 0$ hanya jika reversibel internal; jika irreversibel, $Q = 0$ tetap menghasilkan $\Delta S > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembedaan: (1) uji apakah besaran bernilai nol pada proses adiabatik; (2) uji apakah besaran bergantung pada lintasan; (3) pastikan tidak menulis simbol $Q_2 - Q_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air dalam tangki terisolasi ($Q = 0$) yang diaduk dengan sudu berputar menerima kerja poros $W_{\text{aduk}}$; energi dalam dan suhunya naik sehingga entropinya naik ($\Delta S > 0$) meskipun tidak ada kalor masuk. Latihan: Mengapa istilah "aliran entropi" tetap boleh digunakan pada perpindahan kalor $Q/T_b$ namun "konservasi entropi" salah untuk proses nyata?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analogi cairan kalorik sejarah secara panjang lebar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8B-8C. Menghindari kekeliruan konseptual terbesar saat menyusun neraca entropi Bab 16. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-2; Borgnakke & Sonntag (2020), Ch. 7 §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan "adiabatik" dengan "isentropik" tanpa memeriksa syarat reversibilitas internal.</p>
  </details>
  <details>
  <summary><h3>E. Referensi Nol Entropi dan Makna Fisik Perubahan Entropi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan titik nol tabel properti uap/refrigeran serta arti fisis perbedaan $\Delta S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konvensi titik referensi entropi ($s = 0$) pada tabel teknik dan membedakannya dari entropi absolut zat murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya selisih $\Delta S = S_2 - S_1$ yang dibutuhkan pada proses tanpa reaksi kimia</li>
    <li>Konvensi referensi nol tabel uap air (cair jenuh pada $0{,}01^\circ\text{C}$) dan refrigeran ($-40^\circ\text{C}$)</li>
    <li>Pengantar singkat Hukum III Termodinamika (kristal murni pada $0$ K) sebagai acuan absolut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan entropi $\Delta s = s_2 - s_1$ (kJ/(kg·K)) invarian terhadap pergeseran konstanta referensi $s_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keamanan pembacaan tabel: (1) gunakan satu sumber tabel yang sama untuk $s_1$ dan $s_2$; (2) hindari mencampur tabel air dari dua standar referensi berbeda; (3) catat satuan kJ/(kg·K) atau kJ/(kmol·K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel uap air, $s_f = 0$ di titik tripel $0{,}01^\circ\text{C}$, sedangkan pada tabel gas ideal udara entropi acuan $s^\circ$ dimulai pada $0$ K; keduanya tetap valid untuk menghitung $s_2 - s_1$ di dalam tabelnya masing-masing. Latihan: Jika sebuah tabel baru menggeser semua nilai $s$ sebesar $+1{,}5$ kJ/(kg·K), bagaimana dampaknya terhadap perhitungan $\Delta s$ turbin?</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi kimia pembakaran membutuhkan entropi absolut $s^\circ$ pada $25^\circ\text{C}$ (dibahas di Buku 69-71).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8B. Menyiapkan pembacaan tabel properti zat murni pada Bab 10. Sumber: Moran dkk. (2018), Ch. 6 §6.3; Borgnakke & Sonntag (2020), Ch. 7 §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai $s = 0$ pada cairan jenuh $-40^\circ\text{C}$ di tabel refrigeran berarti ketiadaan gerak molekul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Prinsip Kenaikan Entropi dan Kriteria Arah Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan bentuk kuantitatif paling umum dari Hukum II, yaitu prinsip kenaikan entropi untuk sistem terisolasi dan sistem ditambah lingkungan, sebagai uji numerik spontanitas proses.</p>
  <details>
  <summary><h3>A. Penurunan Prinsip Kenaikan Entropi dari Ketidaksamaan Clausius</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana integral Clausius menghasilkan $\Delta S_{\text{sis}} \ge \int \delta Q/T_b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara perubahan entropi sistem, transfer entropi lewat kalor, dan pembangkitan entropi $S_{\text{gen}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus gabungan: lintasan aktual $1 \to 2$ dan lintasan balik reversibel internal $2 \to 1$</li>
    <li>Definisi $S_{\text{gen}} = \Delta S_{\text{sis}} - \int_1^2 \delta Q/T_b \ge 0$</li>
    <li>Tiga kriteria: $S_{\text{gen}} > 0$ (irreversibel), $=0$ (reversibel), $<0$ (mustahil)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = \Delta S_{\text{sis}} - \int_1^2 \frac{\delta Q}{T_b} \ge 0$ (kJ/K). Untuk sistem terisolasi ($\delta Q = 0$), $\Delta S_{\text{terisolasi}} = S_{\text{gen}} \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) hitung $\Delta S_{\text{sis}}$ dari properti awal dan akhir; (2) hitung integral kalor masuk dibagi suhu batas $T_b$ (K); (3) kurangkan untuk memperoleh $S_{\text{gen}}$ lalu uji tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu proses sistem tertutup, entropi sistem turun sebesar $-0{,}4$ kJ/K sementara kalor $Q = -300$ kJ dilepas pada suhu batas konstan $T_b = 500$ K. Maka $S_{\text{gen}} = -0{,}4 - (-300/500) = -0{,}4 + 0{,}6 = +0{,}2$ kJ/K $> 0$, sehingga proses sah dan irreversibel. Latihan: Evaluasi kelayakan proses dengan $\Delta S_{\text{sis}} = -0{,}8$ kJ/K pada kondisi $Q$ dan $T_b$ yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk volume atur berkecepatan aliran massa dipelajari terpisah pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8. Menjadi tulang punggung seluruh analisis proses tertutup dan sistem terisolasi di Bab 9-16. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-2; Moran dkk. (2018), Ch. 6 §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\Delta S_{\text{sis}} < 0$ pasti melanggar Hukum II, padahal yang dilarang adalah $S_{\text{gen}} < 0$.</p>
  </details>
  <details>
  <summary><h3>B. Kenaikan Entropi Sistem dan Lingkungan (Semesta Lokal)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip kenaikan entropi pada sistem terbuka ke lingkungan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $S_{\text{gen}} = \Delta S_{\text{sis}} + \Delta S_{\text{ling}}$ dan membedakannya dari entropi benda saja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perluasan batas agar mencakup reservoir lingkungan</li>
    <li>Persamaan $\Delta S_{\text{total}} = \Delta S_{\text{sis}} + \Delta S_{\text{ling}} = S_{\text{gen}} \ge 0$</li>
    <li>Mengapa pembekuan air atau pendinginan mesin tetap menaikkan entropi total</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = \Delta S_{\text{sis}} + \sum_k \frac{Q_{\text{res},k}}{T_{\text{res},k}} \ge 0$ (kJ/K), di mana $Q_{\text{res},k}$ positif bila masuk ke reservoir ke-$k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung $\Delta S_{\text{sis}}$; (2) untuk tiap reservoir eksternal, hitung $Q_{\text{masuk res}}/T_{\text{res}}$ (dalam K); (3) jumlahkan seluruh suku untuk mendapatkan pembangkitan entropi total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air $1$ kg membeku pada $0^\circ\text{C}$ ($273{,}15$ K, $h_{if} = 333{,}7$ kJ/kg) di ruang freezer $-15^\circ\text{C}$ ($258{,}15$ K). $\Delta S_{\text{air}} = -333{,}7/273{,}15 = -1{,}2217$ kJ/K, $\Delta S_{\text{freezer}} = +333{,}7/258{,}15 = +1{,}2927$ kJ/K, sehingga $S_{\text{gen}} = +0{,}0710$ kJ/K $> 0$. Latihan: Tentukan suhu ruang maksimum agar pembekuan spontan dapat terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan reservoir memiliki suhu seragam tanpa lapisan batas konduksi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9A. Digunakan langsung pada analisis perpindahan kalor antar reservoir di Subbab 9C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-2; Borgnakke & Sonntag (2020), Ch. 7 §7.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $T_{\text{benda}}$ alih-alih $T_{\text{reservoir}}$ saat menghitung $\Delta S_{\text{ling}}$.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan Entropi pada Perpindahan Kalor Antara Dua Reservoir</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi rugi mutu energi akibat beda suhu terbatas $\Delta T = T_H - T_L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $S_{\text{gen}} = Q(1/T_L - 1/T_H)$ dan menganalisis ketergantungannya pada besaran $\Delta T$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelepasan $Q$ dari $T_H$ dan penerimaan $Q$ oleh $T_L$</li>
    <li>Rumus eksak $S_{\text{gen}} = Q \frac{T_H - T_L}{T_H T_L}$</li>
    <li>Pengaruh dinding pemisah konduksi tanpa akumulasi energi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = \Delta S_H + \Delta S_L = -\frac{Q}{T_H} + \frac{Q}{T_L} = Q\frac{T_H - T_L}{T_H T_L}$ (kJ/K), atau laju $\dot{S}_{\text{gen}} = \dot{Q}\frac{T_H - T_L}{T_H T_L}$ (kW/K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan suhu kedua sisi $T_H > T_L$ dalam K; (2) periksa ketiadaan penumpukan energi di dinding; (3) substitusi ke rumus dan perhatikan $S_{\text{gen}} \to 0$ saat $T_H - T_L \to 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dinding tungku menyalurkan $\dot{Q} = 50$ kW dari sisi dalam $1000$ K ke ruang $300$ K. Maka $\dot{S}_{\text{gen}} = 50 \times (700 / 300000) = 0{,}1167$ kW/K. Latihan: Hitung laju pembangkitan entropi jika kalor $50$ kW tersebut dilewatkan antara $400$ K dan $300$ K, lalu bandingkan kedua nilai.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup kasus batas suhu tetap; variasi suhu kontinu di sepanjang penukar kalor dibahas di Bab 16 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9B. Menunjukkan secara numerik hubungan $\Delta T$ besar dengan degradasi energi. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-12; Bejan (1996), Ch. 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pembangkitan entropi dua dinding yang sama-sama melewatkan $50$ kW dan $\Delta T = 50$ K, padahal faktor $T_H T_L$ ikut menentukan.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Keseimbangan Termodinamika Berdasarkan Entropi Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip kenaikan entropi dengan kondisi setimbang sistem terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara konseptual mengapa sistem terisolasi berhenti berubah saat entropinya mencapai maksimum lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat $dS = 0$ dan $d^2 S < 0$ pada kesetimbangan sistem terisolasi</li>
    <li>Kesamaan suhu ($T_A = T_B$) sebagai syarat kesetimbangan termal dua subsistem</li>
    <li>Kesamaan tekanan ($P_A = P_B$) sebagai syarat kesetimbangan mekanis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua subsistem terisolasi $A$ dan $B$ dengan $U_A + U_B = \text{konstan}$: $dS = \left(\frac{1}{T_A} - \frac{1}{T_B}\right)dU_A = 0 \implies T_A = T_B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji kesetimbangan: (1) nyatakan energi total konstan; (2) tulis turunan pertama entropi total terhadap variabel pertukaran; (3) periksa apakah keadaan akhir benar-benar meniadakan gradien penggerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua blok logam terisolasi pada $T_1$ dan $T_2$ bertukar kalor hingga keduanya bersuhu sama $T_f$; bila suhu dipaksa menyimpang sedikit dari $T_f$, entropi total justru turun. Latihan: Tunjukkan bahwa jika $T_A < T_B$, maka $dS > 0$ menuntut $dU_A > 0$ (kalor mengalir dari $B$ ke $A$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kestabilan potensial Gibbs dan Helmholtz untuk sistem $(T, P)$ tetap berada di luar cakupan (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9A-9C. Menutup konsep arah proses dengan kondisi batas akhir (setimbang). Sumber: Moran dkk. (2018), Ch. 6 §6.5; Borgnakke & Sonntag (2020), Ch. 7 §7.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap entropi mencapai minimum pada keadaan setimbang sistem terisolasi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Arah Proses dan Kemustahilan melalui Uji $S_{\text{gen}}$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa praktis untuk memverifikasi kelayakan proses teknik dari data eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah suatu data pengujian laboratorium valid secara termodinamika memakai Hukum I sekaligus uji $S_{\text{gen}} \ge 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan uji ganda: neraca energi dan neraca entropi</li>
    <li>Interpretasi $S_{\text{gen}} < 0$ sebagai indikasi kesalahan pengukuran atau model</li>
    <li>Peran ketidakpastian alat ukur saat $S_{\text{gen}}$ sangat dekat ke nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat data eksperimen sah: $|E_{\text{masuk}} - E_{\text{keluar}} - \Delta E| \approx 0$ dan $S_{\text{gen}} \ge -\delta_{\text{ukur}}$ (dengan batas ideal $S_{\text{gen}} \ge 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit data: (1) uji neraca massa; (2) uji neraca energi; (3) cari nilai $s_1, s_2$ dari tabel properti; (4) hitung $S_{\text{gen}}$ dan bandingkan terhadap nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan uji turbin adiabatik menunjukkan $\dot{m} = 2$ kg/s dengan $s_{\text{masuk}} = 6{,}80$ kJ/(kg·K) dan $s_{\text{keluar}} = 6{,}65$ kJ/(kg·K). Diperoleh $\dot{S}_{\text{gen}} = 2(6{,}65 - 6{,}80) = -0{,}30$ kW/K $< 0$, sehingga klaim adiabatik tidak mungkin benar (ada bocor kalor keluar signifikan atau galat sensor). Latihan: Sebutkan dua kemungkinan penyebab fisik jika perhitungan uji turbin adiabatik menghasilkan $s_{\text{keluar}} < s_{\text{masuk}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perambatan ralat statistik sensor secara formal dibahas pada mata kuliah Pengukuran Teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9A-9D. Menghantar langsung ke pencarian nilai $s$ nyata di tabel properti pada Bab 10. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-2; Moran dkk. (2018), Ch. 6 §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemeriksaan pada Hukum I tanpa memeriksa tanda $S_{\text{gen}}$ pada hasil uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perubahan Entropi Zat Murni dan Pembacaan Tabel Properti</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan inti insinyur mesin dalam mengekstraksi nilai entropi spesifik $s$ untuk air, uap, dan refrigeran di daerah jenuh, campuran dua fase, uap panas lanjut, dan cairan terkompresi.</p>
  <details>
  <summary><h3>A. Pembacaan Entropi pada Daerah Cair Jenuh dan Uap Jenuh</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $s_f, s_g$, dan $s_{fg}$ dari tabel saturasi berdasarkan suhu atau tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan memanfaatkan relasi $s_{fg} = s_g - s_f = h_{fg}/T_{\text{sat}}$ pada tabel uap dan refrigeran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi kolom $s_f, s_{fg}, s_g$ pada tabel suhu dan tekanan jenuh</li>
    <li>Verifikasi konsistensi $s_{fg} = h_{fg}/T_{\text{sat}}$</li>
    <li>Penggunaan interpolasi linear di antara baris tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Entropi cair jenuh $s_f$, uap jenuh $s_g$, entropi penguapan $s_{fg} = s_g - s_f$ (kJ/(kg·K)), suhu jenuh $T_{\text{sat}}$ (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan: (1) identifikasi apakah yang diketahui $T$ atau $P$; (2) tentukan fase jenuh ($x = 0$ pakai $s_f$, $x = 1$ pakai $s_g$); (3) periksa satuan dan lakukan interpolasi linear bila nilai terletak di antara dua baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada air jenuh $P = 100$ kPa ($T_{\text{sat}} = 99{,}61^\circ\text{C} = 372{,}76$ K), $h_{fg} = 2257{,}5$ kJ/kg, sehingga $s_{fg} = 2257{,}5 / 372{,}76 = 6{,}056$ kJ/(kg·K). Latihan: Verifikasi nilai $s_{fg} = s_g - s_f$ menggunakan tabel air jenuh pada $P = 500$ kPa dan bandingkan dengan $h_{fg}/T_{\text{sat}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan struktur umum diagram fase Buku 63; fokus pada kolom entropi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: sifat zat murni Buku 63 dan Bab 8. Dasar perhitungan campuran dua fase pada Subbab 10B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-3; Moran dkk. (2018), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $h_{fg}$ dengan $T_{\text{sat}}$ dalam derajat Celsius untuk mengecek $s_{fg}$.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Entropi Campuran Cair-Uap Jenuh dengan Kualitas $x$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung entropi spesifik campuran dua fase dan menentukan kualitas uap dari nilai $s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rumus $s = s_f + x s_{fg}$ baik maju (mencari $s$) maupun mundur (mencari $x$ untuk mencari $h$ atau $u$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan linear kualitas uap $s = s_f + x s_{fg} = (1-x)s_f + x s_g$</li>
    <li>Identifikasi fase campuran lewat uji $s_f < s < s_g$</li>
    <li>Aplikasi kunci pada keluaran turbin uap isentropik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$x = \frac{s - s_f}{s_{fg}}$ (tak berdimensi, $0 \le x \le 1$), $s$ dalam kJ/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) buka tabel saturasi pada $P$ atau $T$ akhir; (2) bandingkan $s$ dengan $s_f$ dan $s_g$; (3) bila di antara keduanya, hitung $x = (s - s_f)/s_{fg}$; (4) gunakan $x$ tersebut untuk menghitung $h = h_f + x h_{fg}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap berekspansi secara isentropik ke $P_2 = 10$ kPa ($s_f = 0{,}6492$, $s_g = 8{,}1488$, $s_{fg} = 7{,}4996$ kJ/(kg·K)) dengan $s_2 = s_1 = 6{,}9000$ kJ/(kg·K). Maka $x_2 = (6{,}9000 - 0{,}6492)/7{,}4996 = 0{,}8335$ ($83{,}35\%$). Latihan: Dengan $h_f = 191{,}81$ dan $h_{fg} = 2392{,}1$ kJ/kg, hitung entalpi $h_2$ pada keadaan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk campuran dua fase dalam kesetimbangan termal dan tekanan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10A. Sangat sering dipakai pada perhitungan turbin uap Bab 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-3; Borgnakke & Sonntag (2020), Ch. 7 §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan selalu uap panas lanjut tanpa mengecek syarat $s > s_g$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Entropi Uap Panas Lanjut dan Interpolasi Ganda</h3></summary>
  <p><strong>Catatan:</strong> Mencari entropi dan suhu akhir pada daerah uap panas lanjut saat $(P, s)$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan interpolasi linear satu arah dan dua arah (interpolasi ganda) pada tabel uap panas lanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria uap panas lanjut: $s > s_g(P)$ atau $T > T_{\text{sat}}(P)$</li>
    <li>Interpolasi suhu $T_2$ dari pasangan diketahui $(P_2, s_2)$</li>
    <li>Penanganan nilai tekanan di antara dua sub-tabel tekanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus interpolasi linear: $y = y_1 + \frac{x - x_1}{x_2 - x_1}(y_2 - y_1)$, dengan variabel bebas $x = s$ atau $P$ dan terikat $y = T$ atau $h$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sistematis: (1) pastikan $s > s_g$ pada tekanan target; (2) temukan dua baris yang mengapit nilai $s$ ($s_a < s < s_b$); (3) interpolasi $T$ dan $h$ memakai fraksi $f = (s - s_a)/(s_b - s_a)$; (4) bila $P$ di antara dua blok, lakukan interpolasi terhadap $P$ sesudahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu tekanan blok uap panas lanjut, bila pada $300^\circ\text{C}$ diketahui $s = 7{,}1293$ ($h = 3051{,}6$) dan pada $350^\circ\text{C}$ diketahui $s = 7{,}2812$ ($h = 3162{,}2$), maka untuk $s = 7{,}2000$ diperoleh fraksi $f = (7{,}2000 - 7{,}1293)/(7{,}2812 - 7{,}1293) = 0{,}4654$, sehingga $T = 300 + 0{,}4654(50) = 323{,}3^\circ\text{C}$ dan $h = 3103{,}1$ kJ/kg. Latihan: Gunakan metode sama untuk mencari $h$ bila $s = 7{,}2500$ kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak REFPROP atau CoolProp sebagai pengganti tabel hanya disebut singkat sebagai alat bantu verifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10A-10B. Mendukung akurasi perhitungan kompresor dan turbin uap lanjut di Bab 17. Sumber: Moran dkk. (2018), Ch. 6 §6.3; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi jauh di luar rentang tekanan tabel atau salah menukar urutan nilai pengapit.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Cairan Terkompresi untuk Entropi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan entropi air bertekanan tinggi ketika tabel cairan terkompresi tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aproksimasi $s(T, P) \approx s_f(T)$ dan menilai batas keakuratannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan fisis ketidaksensitifan entropi cairan terhadap tekanan</li>
    <li>Aproksimasi standar $s(T, P) \approx s_f(T)$</li>
    <li>Perbandingan terhadap tabel cairan terkompresi pada tekanan $5$-$20$ MPa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$s(T, P) \approx s_f(T)$ (kJ/(kg·K)), karena perubahan volumetrik cairan sangat kecil sehingga suku $(\partial s/\partial P)_T = -(\partial v/\partial T)_P \approx 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan: (1) pastikan zat berada pada keadaan cair ($P > P_{\text{sat}}(T)$ atau $T < T_{\text{sat}}(P)$); (2) bila tabel cairan terkompresi tersedia, baca langsung; (3) bila tidak, buka tabel saturasi suhu pada $T$ aktual (bukan $P$) dan ambil $s_f(T)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air pada $60^\circ\text{C}$ dan $5$ MPa didekati dengan $s \approx s_f(60^\circ\text{C}) = 0{,}8313$ kJ/(kg·K); selisih terhadap nilai tabel cairan terkompresi ($0{,}8287$ kJ/(kg·K)) hanya sekitar $0{,}3\%$. Latihan: Jelaskan mengapa pada aproksimasi cairan terkompresi digunakan $s_f(T)$, bukan $s_f(P)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi ini melemah di dekat titik kritis cairan ketika kompresibilitas membesar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10A. Terhubung dengan pendekatan zat tak-mampat pada Bab 13. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-3; Borgnakke & Sonntag (2020), Ch. 7 §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $s_f(P)$ saat membaca sifat cairan terkompresi sehingga menghasilkan galat sangat besar.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Perubahan Entropi Zat Murni dalam Sistem Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pembacaan tabel properti dengan neraca energi dan entropi sistem tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan lengkap $(Q, W, \Delta S, S_{\text{gen}})$ untuk pemanasan atau pendinginan uap dalam tangki kaku atau silinder-piston.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan keadaan 1 dan 2 pada dua properti independen (misal $v_2 = v_1$ untuk tangki kaku)</li>
    <li>Perhitungan $Q = m(u_2 - u_1) + W$</li>
    <li>Evaluasi $\Delta S_{\text{sis}} = m(s_2 - s_1)$ dan $S_{\text{gen}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki kaku: $W = 0$, $v_2 = v_1$, $Q = m(u_2 - u_1)$, $\Delta S_{\text{sis}} = m(s_2 - s_1)$, dan $S_{\text{gen}} = m(s_2 - s_1) - Q/T_{\text{res}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terpadu: (1) kunci keadaan 1 dari data awal; (2) temukan dua properti independen keadaan 2; (3) cari $u_1, u_2, s_1, s_2$; (4) hitung $Q$ dari Hukum I; (5) hitung $S_{\text{gen}}$ dari Hukum II.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki kaku berisi $1$ kg campuran air pada $100^\circ\text{C}$ ($u_1 = 1500$ kJ/kg, $s_1 = 4{,}10$ kJ/(kg·K)) didinginkan oleh ruang $25^\circ\text{C}$ ($298{,}15$ K) hingga mencapai keadaan ($u_2 = 1200$ kJ/kg, $s_2 = 3{,}30$ kJ/(kg·K)). Maka $Q_{\text{keluar}} = 300$ kJ, $\Delta S_{\text{sis}} = -0{,}80$ kJ/K, $\Delta S_{\text{ling}} = 300/298{,}15 = +1{,}0062$ kJ/K, dan $S_{\text{gen}} = +0{,}2062$ kJ/K. Latihan: Tentukan nilai $S_{\text{gen}}$ bila suhu ruang pendingin $50^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan satu fluida kerja murni; campuran gas-uap udara lembap tidak dibahas di Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10A-10D dan Bab 9. Memberi kesiapan penuh untuk analisis grafis pada Bab 11. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-3; Moran dkk. (2018), Ch. 6 §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa perubahan kualitas $x$ pada tangki kaku saat suhu turun sehingga salah memilih nilai $u_2$ dan $s_2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagram T-s dan Diagram h-s (Mollier) untuk Analisis Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan entropi sebagai sumbu koordinat grafis untuk memvisualisasikan perpindahan kalor, proses isentropik, siklus daya, dan rugi gesekan turbin uap.</p>
  <details>
  <summary><h3>A. Anatomi Diagram T-s untuk Zat Murni</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kurva kubah saturasi, garis tekanan tetap, dan garis kualitas konstan pada bidang $T$-$s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar dan membaca arah pergeseran keadaan pada diagram $T$-$s$ untuk air dan refrigeran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kubah cair-uap jenuh dan titik kritis</li>
    <li>Letak garis isobarik ($P = \text{konstan}$) yang berimpit di daerah cairan</li>
    <li>Garis vertikal sebagai proses isentropik dan garis horizontal sebagai isotermal/isobarik dua fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu vertikal $T$ (K atau $^\circ\text{C}$), sumbu horizontal $s$ (kJ/(kg·K)). Untuk proses reversibel internal, $q_{\text{int rev}} = \int_1^2 T\,ds$ sama dengan luas daerah di bawah kurva proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membaca diagram $T$-$s$: (1) kenali garis kubah jenuh ($x=0$ di kiri, $x=1$ di kanan); (2) telusuri garis tekanan tetap dari cair terkompresi naik ke kanan; (3) identifikasi proses adiabatik reversibel sebagai garis vertikal lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proses ekspansi uap dalam turbin ideal bergerak vertikal ke bawah dari $(P_1, T_1)$ di daerah panas lanjut menuju $P_2$ di daerah dua fase; pada turbin nyata dengan gesekan, garis bergeser miring ke kanan bawah ($s_2 > s_1$). Latihan: Sketsakan kurva siklus Carnot pada diagram $T$-$s$ dan tunjukkan luas yang mewakili $q_H, q_L$, dan $w_{\text{net}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuatan numerik garis properti kubik untuk diagram $T$-$s$ dibahas pada Buku 63.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10. Menjadi dasar interpretasi luas kalor pada Subbab 11B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-5; Moran dkk. (2018), Ch. 6 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar proses ekspansi turbin nyata yang adiabatik miring ke kiri ($s_2 < s_1$).</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Luas di Bawah Kurva sebagai Kalor Reversibel Internal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram $T$-$s$ sebagai padanan termal dari diagram $P$-$v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kalor proses reversibel internal dan kerja bersih siklus langsung dari geometri diagram $T$-$s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi $w_{\text{int rev}} = \int P\,dv$ terhadap $q_{\text{int rev}} = \int T\,ds$</li>
    <li>Persegi panjang siklus Carnot pada diagram $T$-$s$</li>
    <li>Luas tertutup siklus sama dengan $w_{\text{net}}$ pada siklus reversibel internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$q_{\text{int rev}} = \int_1^2 T\,ds$ (kJ/kg), dengan $T$ wajib dalam Kelvin. Untuk siklus Carnot: $q_H = T_H(s_2 - s_1)$, $q_L = T_L(s_2 - s_1)$, dan $w_{\text{net}} = (T_H - T_L)(s_2 - s_1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung luas: (1) pastikan proses bersifat reversibel internal; (2) ubah semua suhu ke Kelvin; (3) hitung luas trapesium atau persegi panjang di bawah kurva menuju sumbu $T = 0$ K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siklus Carnot antara $T_H = 700$ K dan $T_L = 300$ K memiliki perubahan entropi $s_2 - s_1 = 0{,}8$ kJ/(kg·K). Luas persegi memberikan $w_{\text{net}} = (700 - 300) \times 0{,}8 = 320$ kJ/kg, $q_H = 700 \times 0{,}8 = 560$ kJ/kg, dan $\eta = 320/560 = 57{,}14\%$. Latihan: Tunjukkan bahwa luas di bawah garis $T = 0^\circ\text{C}$ tetap harus dihitung sampai $T = 0$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Luas di bawah kurva $T$-$s$ tidak sama dengan $q$ bila proses mengalami irreversibilitas internal seperti gesekan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11A. Berguna untuk menaksir efek suhu rata-rata pada Subbab 11C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-5; Borgnakke & Sonntag (2020), Ch. 7 §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur luas di bawah kurva $T$-$s$ terhadap garis dasar $T = 0^\circ\text{C}$ alih-alih $0$ K.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Suhu Rata-Rata Termodinamika Pemasukan Kalor</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi efisiensi siklus daya tak-isotermal seperti Rankine menggunakan konsep Carnot ekivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suhu rata-rata termodinamika $\bar{T}_H = q_H / \Delta s$ untuk memahami dampak reheat dan pemanasan air umpan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\bar{T}_H = \frac{1}{s_2 - s_1} \int_1^2 T\,ds = \frac{q_H}{s_2 - s_1}$</li>
    <li>Perbandingan efisiensi terhadap $\eta = 1 - \bar{T}_L / \bar{T}_H$</li>
    <li>Alasan fisika mengapa menaikkan tekanan ketel atau regenerasi menaikkan $\bar{T}_H$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{T}_H = \frac{h_2 - h_1}{s_2 - s_1}$ (K) untuk proses isobarik tunak reversibel internal pada ketel uap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) catat entalpi dan entropi masuk dan keluar ketel; (2) bagi $\Delta h$ dengan $\Delta s$ untuk memperoleh $\bar{T}_H$; (3) bandingkan dengan suhu puncak $T_{\text{maks}}$ untuk melihat potensi perbaikan siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air masuk ketel pada $h_1 = 200$ kJ/kg ($s_1 = 0{,}65$ kJ/(kg·K)) dan keluar sebagai uap panas lanjut pada $h_2 = 3400$ kJ/kg ($s_2 = 7{,}05$ kJ/(kg·K)). Maka $\bar{T}_H = 3200 / 6{,}40 = 500$ K. Jika $T_L = 300$ K, efisiensi siklus idealnya $1 - 300/500 = 40\%$. Latihan: Hitung kenaikan $\bar{T}_H$ jika air dipanaskan awal menjadi $h_1 = 600$ kJ/kg ($s_1 = 1{,}75$ kJ/(kg·K)).</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan jembatan konseptual menuju Buku 66 (Siklus Rankine); tidak merancang alat feedwater heater di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11B. Menghubungkan langsung efisiensi Carnot Bab 7 dengan siklus daya uap nyata. Sumber: Moran dkk. (2018), Ch. 6 §6.4; Borgnakke & Sonntag (2020), Ch. 7 §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika $(T_1 + T_2)/2$ pada ketel yang memuat perubahan fase, padahal harus memakai $\Delta h/\Delta s$.</p>
  </details>
  <details>
  <summary><h3>D. Diagram h-s (Mollier) untuk Analisis Turbin Uap dan Nosel</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan selisih tinggi vertikal diagram $h$-$s$ sebagai perubahan entalpi atau kerja turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca garis isobarik, isotermal, kualitas uap, dan menentukan penurunan entalpi isentropik $\Delta h_s$ pada diagram Mollier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal $h$ (kJ/kg) dan sumbu horizontal $s$ (kJ/(kg·K))</li>
    <li>Jarak vertikal = kerja turbin per satuan massa ($w_t = h_1 - h_2$)</li>
    <li>Representasi proses throttling (ekspansi isentalpik) sebagai garis horizontal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses adiabatik: penurunan vertikal $h_1 - h_{2s}$ adalah kerja isentropik ideal; garis miring ke kanan berakhir pada $h_2 > h_{2s}$ menunjukkan kerja aktual lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian Mollier: (1) plot titik 1 dari $(P_1, T_1)$; (2) tarik garis vertikal lurus turun hingga memotong garis $P_2$ untuk mendapatkan $h_{2s}$; (3) tarik garis miring ke kanan hingga $P_2$ pada $h_2$ aktual; (4) ukur rasio $(h_1 - h_2)/(h_1 - h_{2s})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uap masuk turbin pada $h_1 = 3350$ kJ/kg, turun vertikal ke $P_2$ di $h_{2s} = 2450$ kJ/kg ($\Delta h_s = 900$ kJ/kg), sedangkan keluaran aktual berada pada $h_2 = 2585$ kJ/kg ($\Delta h = 765$ kJ/kg). Rasio tinggi langsung memberi $\eta_T = 765/900 = 85\%$. Latihan: Tunjukkan lintasan katup ekspansi (throttling) isentalpik pada diagram $h$-$s$ dan jelaskan mengapa entropi bertambah.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram $h$-$s$ hanya berfokus pada daerah uap panas lanjut dan campuran basah atas; daerah cairan penuh jarang ditampilkan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11A dan Bab 10. Menyiapkan visualisasi langsung untuk efisiensi isentropik Bab 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-5; Borgnakke & Sonntag (2020), Ch. 7 §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proses throttling berjalan vertikal ke bawah (isentropik) alih-alih horizontal ke kanan (isentalpik).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Visual Diagram P-v, T-s, dan h-s dalam Satu Kasus</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan berpindah antar tiga representasi grafis utama teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan empat proses dasar (isokhorik, isobarik, isotermal, isentropik) secara konsisten pada diagram $P$-$v$, $T$-$s$, dan $h$-$s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan relatif kurva $v = \text{konstan}$ lebih curam dari $P = \text{konstan}$ di diagram $T$-$s$</li>
    <li>Identitas gradien $(\partial T/\partial s)_P = T/c_p$ dan $(\partial T/\partial s)_v = T/c_v$</li>
    <li>Pemilihan diagram paling informatif untuk tiap perangkat (torak, ketel, turbin)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $c_p > c_v$ pada gas ideal: $\left(\frac{\partial T}{\partial s}\right)_v = \frac{T}{c_v} > \frac{T}{c_p} = \left(\frac{\partial T}{\partial s}\right)_P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi diagram: (1) gunakan $P$-$v$ saat kerja batas $\int P\,dv$ menjadi fokus; (2) gunakan $T$-$s$ saat kalor $\int T\,ds$ dan efisiensi siklus menjadi fokus; (3) gunakan $h$-$s$ saat selisih entalpi turbin/nosel menjadi fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gas ideal udara ($c_p = 1{,}005$, $c_v = 0{,}718$ kJ/(kg·K)) di $T = 500$ K, kemiringan garis $v$-tetap pada $T$-$s$ adalah $500/0{,}718 = 696{,}4$ K$^2$·kg/kJ, lebih curam $1{,}4$ kali daripada garis $P$-tetap ($497{,}5$). Latihan: Sketsakan satu lintasan pemanasan isobarik diikuti ekspansi isentropik pada ketiganya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyinggung diagram $P$-$h$ refrigerasi (dibahas di rumpun Refrigerasi dan Tata Udara).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11A-11D. Menguatkan pemahaman hubungan diferensial $T\,ds$ di Bab 12. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-5; Moran dkk. (2018), Ch. 6 §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis isobarik lebih curam daripada isokhorik pada diagram $T$-$s$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Proses Isentropik dan Hubungan Gibbs (T ds)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial fundamental $T\,ds$ (hubungan Gibbs) yang memungkinkan perhitungan perubahan entropi zat apa pun tanpa perlu mengetahui rincian proses aktual, serta membahas ciri proses isentropik.</p>
  <details>
  <summary><h3>A. Definisi dan Syarat Terwujudnya Proses Isentropik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat cukup (adiabatik dan reversibel internal) dari sekadar kesamaan $s_2 = s_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dua cara terjadinya proses isentropik serta penggunaan model isentropik sebagai acuan ideal komponen aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proses adiabatik sekaligus reversibel internal ($\delta Q = 0, S_{\text{gen}} = 0 \implies \Delta S = 0$)</li>
    <li>Proses isentropik tak-adiabatik (pelepasan kalor tepat mengimbangi pembangkitan entropi)</li>
    <li>Fungsi model isentropik bagi turbin, kompresor, pompa, dan nosel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari neraca entropi: $\Delta S = \int \frac{\delta Q}{T_b} + S_{\text{gen}} = 0$. Kondisi baku teknik: $Q = 0$ dan $S_{\text{gen}} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi: (1) periksa apakah alat terisolasi ($Q = 0$); (2) periksa apakah irreversibilitas diabaikan; (3) jika $s_2 = s_1$ pada alat berpendingin, catat bahwa prosesnya isentropik tetapi tidak adiabatik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor udara berpendingin air dapat diatur laju pendinginannya sehingga kalor keluar $-Q/T_b$ tepat mengimbangi $+S_{\text{gen}}$ gesekan ($s_2 = s_1$), namun ini bukan proses adiabatik reversibel. Latihan: Mengapa turbin uap berkecepatan tinggi dengan isolasi baik sering didekati sebagai isentropik dalam tahap awal desain?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembandingan efisiensi isentropik komponen nyata baru dibahas penuh di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9 dan Bab 11. Landasan untuk penurunan hubungan Gibbs pada Subbab 12B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-4; Moran dkk. (2018), Ch. 6 §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap proses dengan $\Delta s = 0$ pasti adiabatik.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Persamaan Gibbs Pertama ($T ds = du + P dv$)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan Hukum I dan Hukum II menjadi satu persamaan diferensial antar properti murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan $T\,ds = du + P\,dv$ dan menjelaskan mengapa persamaan ini tetap sah untuk proses irreversibel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum I diferensial sistem tertutup: $\delta q_{\text{int rev}} - \delta w_{\text{int rev}} = du$</li>
    <li>Substitusi $\delta q_{\text{int rev}} = T\,ds$ dan $\delta w_{\text{int rev}} = P\,dv$</li>
    <li>Independensi lintasan karena seluruh suku adalah sifat keadaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$T\,ds = du + P\,dv$, atau dalam bentuk total $T\,dS = dU + P\,dV$, dengan satuan kJ/(kg·K) untuk $ds = \frac{du}{T} + \frac{P}{T}dv$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) pastikan sistem bersifat compressible sederhana (tanpa kerja listrik/magnetik tambahan); (2) nyatakan $du$ dan $P/T$ sebagai fungsi $(T, v)$ atau $(T, P)$; (3) integralkan antara keadaan 1 dan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemuaian gas ideal adiabatik bebas ($du = 0$, $T$ konstan), $ds = (P/T)dv = (R/v)dv$, sehingga walaupun proses aktual tidak kuasi-setimbang, integral $R\ln(v_2/v_1)$ tetap memberi perubahan entropi eksak. Latihan: Buktikan bahwa satuan dari $P\,dv/T$ (kPa·m$^3$/(kg·K)) identik dengan kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya untuk zat mampat sederhana tanpa efek permukaan, listrik, atau medan magnet.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12A dan Hukum I Buku 61. Pasangannya adalah persamaan Gibbs kedua pada Subbab 12C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-6; Borgnakke & Sonntag (2020), Ch. 7 §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak memakai $T\,ds = du + P\,dv$ pada proses irreversibel karena mengira diturunkan hanya untuk reversibel.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Persamaan Gibbs Kedua ($T ds = dh - v dP$)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan Gibbs pertama ke bentuk entalpi dan tekanan untuk aplikasi aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan $T\,ds = dh - v\,dP$ dan mengenali situasi saat bentuk kedua lebih praktis daripada bentuk pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi definisi entalpi $h = u + Pv \implies dh = du + P\,dv + v\,dP$</li>
    <li>Hasil $T\,ds = dh - v\,dP$ dan $ds = \frac{dh}{T} - \frac{v}{T}dP$</li>
    <li>Peran krusial pada analisis pompa ($ds=0 \implies dh=v\,dP$) dan penukar kalor ($dP=0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$T\,ds = dh - v\,dP$ (kJ/kg), atau dalam bentuk per mol $T\,d\bar{s} = d\bar{h} - \bar{v}\,dP$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memilih bentuk Gibbs: (1) pakai bentuk pertama jika volume tetap atau $u(T)$ mudah diintegralkan; (2) pakai bentuk kedua jika tekanan tetap, proses aliran isentropik, atau $h(T)$ mudah diintegralkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk proses isobarik ($dP = 0$), persamaan langsung tereduksi menjadi $ds = dh/T = c_p\,dT/T$. Untuk proses isentropik cairan ($ds = 0$), ia langsung memberi $dh = v\,dP$. Latihan: Tunjukkan secara aljabar bahwa pada tekanan $P_2 = P_1$, kedua bentuk Gibbs konsisten menghasilkan $q = \Delta h$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan relasi Maxwell dari bentuk diferensial Gibbs ini (ranah Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12B. Dipakai langsung di Bab 13, Bab 14, dan Bab 15. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-6; Moran dkk. (2018), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda positif pada suku $v\,dP$ sehingga menjadi $T\,ds = dh + v\,dP$.</p>
  </details>
  <details>
  <summary><h3>D. Penerapan Hubungan Gibbs pada Proses Isokhorik, Isobarik, dan Isotermal</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan $T\,ds$ menjadi rumus perubahan entropi untuk tiga lintasan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bentuk terintegrasi $\Delta s$ bagi proses $v$ tetap, $P$ tetap, dan $T$ tetap untuk fluida umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isokhorik ($dv = 0$): $ds = du/T$</li>
    <li>Isobarik ($dP = 0$): $ds = dh/T$</li>
    <li>Isotermal ($dT = 0$): $ds = (P/T)dv$ atau $-(v/T)dP$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi lintasan khusus: $\Delta s_v = \int_1^2 \frac{du}{T}$, $\Delta s_P = \int_1^2 \frac{dh}{T}$, dan $\Delta s_T = \frac{u_2 - u_1}{T} + \frac{1}{T}\int_1^2 P\,dv$ (untuk zat umum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat: (1) identifikasi variabel yang konstan sepanjang lintasan; (2) nol-kan diferensial variabel tersebut pada persamaan Gibbs yang sesuai; (3) periksa apakah $du$ atau $dh$ bergantung pada tekanan (pada gas ideal tidak, pada cairan/uap nyata iya).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penguapan air isobarik-isotermal, $ds = dh/T_{\text{sat}}$ langsung memberi $s_{fg} = h_{fg}/T_{\text{sat}}$ yang telah terverifikasi di Bab 10. Latihan: Tunjukkan bahwa untuk air yang dipanaskan pada $P = 1$ MPa tetap dari $100^\circ\text{C}$ ke $200^\circ\text{C}$, $\Delta s = \int dh/T$ dapat ditaksir dekat dengan $\Delta h / T_{\text{rata}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk eksplisit untuk padatan/cairan dan gas ideal dikembangkan masing-masing pada Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12B-12C. Menyiapkan integrasi eksplisit di dua bab berikutnya. Sumber: Borgnakke & Sonntag (2020), Ch. 7 §7.3; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\Delta s = c_p \ln(T_2/T_1)$ berlaku di daerah perubahan fase isobarik, padahal $c_p \to \infty$.</p>
  </details>
  <details>
  <summary><h3>E. Konsekuensi Isentropik pada Kemiringan Kurva dan Aliran Tunak</h3></summary>
  <p><strong>Catatan:</strong> Menguji sifat matematis garis $s = \text{konstan}$ pada cairan, uap, dan gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan $T\,ds = 0$ untuk memprediksi perubahan suhu saat tekanan naik atau turun secara isentropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kompresi isentropik: $du = -P\,dv > 0$ dan $dh = v\,dP > 0$</li>
    <li>Mengapa kenaikan suhu kompresi isentropik gas jauh lebih besar dari cairan</li>
    <li>Identitas gradien $(\partial h/\partial P)_s = v$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses isentropik ($ds = 0$): $\left(\frac{\partial h}{\partial P}\right)_s = v > 0$ dan $\left(\frac{\partial u}{\partial v}\right)_s = -P < 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prediksi fisik: (1) periksa volume spesifik $v$ fluida; (2) bila $v$ sangat kecil (air cair $\approx 0{,}001$ m$^3$/kg), kenaikan $h$ akibat $\Delta P$ sangat kecil; (3) bila $v$ besar (uap/gas), kenaikan $h$ dan $T$ sangat besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air cair ($v = 0{,}001$ m$^3$/kg) dinaikkan tekanannya sebesar $1000$ kPa secara isentropik hanya mengalami kenaikan entalpi $\Delta h \approx 1$ kJ/kg ($\Delta T \approx 0{,}2^\circ\text{C}$), sedangkan uap ($v = 0{,}5$ m$^3$/kg) mengalami kenaikan entalpi jauh lebih besar. Latihan: Jelaskan kaitan sifat ini dengan kecilnya daya pompa dibanding daya kompresor gas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi pompa/kompresor multi-tingkat di sini (masuk di Bab 15 dan rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12C. Mengantar ke rumus kerja aliran reversibel pada Bab 15. Sumber: Moran dkk. (2018), Ch. 6 §6.7; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio tekanan sama akan menaikkan suhu air cair sama drastisnya dengan udara.</p>
  </details>
  <details>
  <summary><h3>F. Konsistensi Satuan dan Pemeriksaan Mandiri Persamaan Gibbs</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca bebas dari galat faktor $10^3$ saat menggabungkan kPa, m$^3$/kg, J, dan kJ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan verifikasi dimensi eksak untuk kedua persamaan Gibbs dalam satuan SI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan $1\text{ kPa}\cdot\text{m}^3 = 1\text{ kJ}$ dan $1\text{ Pa}\cdot\text{m}^3 = 1\text{ J}$</li>
    <li>Kesetaraan satuan $s$ (kJ/(kg·K)) terhadap $u/T$ dan $Pv/T$</li>
    <li>Waspada terhadap penggunaan bar ($1\text{ bar} = 100\text{ kPa}$) dan MPa ($1000\text{ kPa}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek dimensi: $[T\,ds] = \text{K} \cdot \frac{\text{kJ}}{\text{kg}\cdot\text{K}} = \frac{\text{kJ}}{\text{kg}}$; $[P\,dv] = \text{kPa} \cdot \frac{\text{m}^3}{\text{kg}} = \frac{\text{kJ}}{\text{kg}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit satuan sebelum integrasi: (1) ubah seluruh tekanan ke kPa; (2) ubah volume spesifik ke m$^3$/kg; (3) pastikan $u$ dan $h$ dalam kJ/kg; (4) pastikan $T$ dalam K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung $v\,dP$ untuk air ($v = 0{,}0010$ m$^3$/kg) dari $P_1 = 0{,}1$ MPa ke $P_2 = 5$ MPa: ubah $\Delta P = 4900$ kPa sehingga $v\Delta P = 0{,}0010 \times 4900 = 4{,}9$ kJ/kg (bukan $4{,}9$ J/kg). Latihan: Verifikasi nilai $\Delta h = v\Delta P$ dalam kJ/kg bila $\Delta P$ diberikan sebesar $20$ bar dan $v = 0{,}00104$ m$^3$/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konversi ke satuan British (Btu, psia, R) karena seluruh buku memakai SI.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12B-12C. Menjadi kebiasaan wajib dalam perhitungan Bab 13-17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 1 §1-2 & Ch. 7 §7-6; Borgnakke & Sonntag (2020), Ch. 7 §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan tekanan dalam MPa ke rumus $v\,dP$ lalu langsung menjumlahkannya dengan $h$ dalam kJ/kg.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perubahan Entropi Zat Tak-Mampat (Padatan dan Cairan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus praktis perubahan entropi untuk zat padat dan cairan yang volumenya hampir tetap ($dv \approx 0$), serta menerapkannya pada proses pencampuran dan pendinginan logam/air.</p>
  <details>
  <summary><h3>A. Penurunan Rumus Entropi Zat Tak-Mampat</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan Gibbs pertama saat volume spesifik konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan $\Delta s = c_{\text{rata}} \ln(T_2/T_1)$ untuk cairan dan padatan dengan asumsi $dv = 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi zat tak-mampat: $dv = 0$ dan $c_p = c_v = c$</li>
    <li>Substitusi $du = c\,dT$ ke $ds = du/T$</li>
    <li>Integrasi dengan kalor jenis rata-rata $c_{\text{rata}}$ pada selang $[T_1, T_2]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$s_2 - s_1 = \int_1^2 \frac{c(T)}{T}\,dT \approx c_{\text{rata}} \ln\left(\frac{T_2}{T_1}\right)$ (kJ/(kg·K)), dengan $T_1, T_2$ wajib dalam Kelvin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan tidak ada perubahan fase di antara $T_1$ dan $T_2$; (2) cari nilai $c_{\text{rata}}$ pada suhu rata-rata $(T_1+T_2)/2$; (3) konversi suhu ke K lalu hitung $m c_{\text{rata}} \ln(T_2/T_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok baja $10$ kg ($c = 0{,}45$ kJ/(kg·K)) didinginkan dari $327^\circ\text{C}$ ($600{,}15$ K) ke $27^\circ\text{C}$ ($300{,}15$ K). Perubahan entropinya $\Delta S = 10 \times 0{,}45 \times \ln(300{,}15/600{,}15) = -3{,}118$ kJ/K. Latihan: Hitung perubahan entropi $5$ kg air cair ($c = 4{,}18$ kJ/(kg·K)) saat dipanaskan dari $20^\circ\text{C}$ ke $80^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk logam atau cairan di dekat titik lebur/didih di mana kalor laten mendominasi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12. Menjadi dasar analisis pencampuran zat padat-cair pada Subbab 13C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-7; Moran dkk. (2018), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\Delta S = m c (T_2 - T_1)/T_1$ tanpa logaritma natural saat beda suhu besar.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Isentropik pada Zat Tak-Mampat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsekuensi termal dari $\Delta s = 0$ bagi cairan dan padatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa proses isentropik murni pada zat tak-mampat bersifat isotermal ($T_2 = T_1$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $s_2 - s_1 = 0$ ke $c \ln(T_2/T_1) = 0$</li>
    <li>Implikasi $T_2 = T_1$ untuk model ideal pompa air</li>
    <li>Evaluasi kenaikan suhu kecil aktual pada pompa akibat rugi gesekan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model tak-mampat ideal: $s_2 = s_1 \implies \ln(T_2/T_1) = 0 \implies T_2 = T_1$. Kerja pompa ideal berasal dari $v\Delta P$, bukan perubahan suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) uji apakah model tak-mampat layak (cairan jauh dari titik kritis); (2) bila pompa dianggap isentropik, ambil $T_2 \approx T_1$ dan $\Delta h = v(P_2 - P_1)$; (3) untuk pompa nyata, hitung kenaikan suhu gesekan lewat $c\Delta T = w_p - v\Delta P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air $25^\circ\text{C}$ dipompa dari $100$ kPa ke $1000$ kPa secara isentropik memiliki $T_2 \approx 25^\circ\text{C}$ dan $w_p = 0{,}001003 \times 900 = 0{,}903$ kJ/kg. Bila daya poros aktual $1{,}2$ kJ/kg (efisiensi $75{,}2\%$), kelebihan $0{,}297$ kJ/kg menaikkan suhu air sekitar $0{,}071^\circ\text{C}$. Latihan: Tentukan kenaikan suhu air jika efisiensi pompa turun menjadi $50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kompresibilitas sangat kecil air pada tekanan ultra-tinggi (>50 MPa).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13A dan Subbab 12E. Digunakan ulang saat analisis pompa di Bab 15 dan 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-7; Borgnakke & Sonntag (2020), Ch. 7 §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pompa air bertekanan tinggi tidak menaikkan suhu air sedikit pun meskipun efisiensinya rendah.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan Entropi pada Quenching Logam dan Pencampuran Cairan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan Hukum I dan rumus entropi tak-mampat pada sistem terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suhu kesetimbangan akhir $T_f$ dan membuktikan $S_{\text{gen}} > 0$ pada pendinginan celup (quenching).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian $T_f$ dari neraca energi adiabatik $m_1 c_1 (T_1 - T_f) = m_2 c_2 (T_f - T_2)$</li>
    <li>Penjumlahan $\Delta S_{\text{total}} = m_1 c_1 \ln(T_f/T_1) + m_2 c_2 \ln(T_f/T_2)$</li>
    <li>Bukti ketidaksamaan bahwa $S_{\text{gen}}$ selalu positif bila $T_1 \ne T_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_f = \frac{m_1 c_1 T_1 + m_2 c_2 T_2}{m_1 c_1 + m_2 c_2}$ (K), dan $S_{\text{gen}} = m_1 c_1 \ln\frac{T_f}{T_1} + m_2 c_2 \ln\frac{T_f}{T_2} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terpadu: (1) pastikan wadah terisolasi dan tidak ada air yang mendidih; (2) hitung $T_f$ (dalam K atau $^\circ\text{C}$ untuk neraca, wajib K untuk logaritma); (3) hitung $\Delta S_1$, $\Delta S_2$, dan jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok besi $5$ kg ($c = 0{,}45$ kJ/(kg·K)) pada $400^\circ\text{C}$ ($673{,}15$ K) dicelup ke $20$ kg air ($c = 4{,}18$ kJ/(kg·K)) pada $20^\circ\text{C}$ ($293{,}15$ K). Diperoleh $T_f = 29{,}96^\circ\text{C}$ ($303{,}11$ K), $\Delta S_{\text{besi}} = -1{,}7952$ kJ/K, $\Delta S_{\text{air}} = +2{,}7930$ kJ/K, sehingga $S_{\text{gen}} = +0{,}9978$ kJ/K. Latihan: Ulangi jika media celup diganti minyak ($c = 2{,}0$ kJ/(kg·K)) bermassa sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tanpa pendidihan film uap lokal di permukaan logam panas; metalurgi transformasi fasa di luar Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13A dan Bab 9. Menjadi contoh klasik irreversibilitas perpindahan kalor dan pencampuran. Sumber: Moran dkk. (2018), Ch. 6 §6.5; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio logaritma $\ln(T_f/T_1)$ memakai suhu Celsius alih-alih Kelvin.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Aproksimasi $c_{\text{rata}}$ Versus Nilai Tabel Saturasi Cair</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi seberapa akurat model zat tak-mampat dibandingkan tabel properti air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selisih persentase $\Delta s$ air antara rumus $c_{\text{rata}} \ln(T_2/T_1)$ dan $s_f(T_2) - s_f(T_1)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang suhu rendah ($0$-$100^\circ\text{C}$) yang sangat akurat</li>
    <li>Penyimpangan yang meningkat mendekati suhu kritis air ($373{,}95^\circ\text{C}$)</li>
    <li>Aturan praktis pemilihan tabel vs rumus konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif $= \frac{|\Delta s_{\text{rumus}} - \Delta s_{\text{tabel}}|}{\Delta s_{\text{tabel}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji akurasi: (1) hitung $\Delta s_{\text{tabel}} = s_f(T_2) - s_f(T_1)$; (2) hitung $\Delta s_{\text{rumus}} = c_{\text{rata}}\ln(T_2/T_1)$; (3) pilih tabel bila selisih melebihi $1\%$ atau suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air dipanaskan dari $20^\circ\text{C}$ ($s_f = 0{,}2965$) ke $80^\circ\text{C}$ ($s_f = 1{,}0756$ kJ/(kg·K)) memberi $\Delta s_{\text{tabel}} = 0{,}7791$ kJ/(kg·K). Rumus dengan $c = 4{,}18$ kJ/(kg·K) memberi $4{,}18 \ln(353{,}15/293{,}15) = 0{,}7784$ kJ/(kg·K), galat hanya $0{,}09\%$. Latihan: Lakukan uji sama pada rentang $100^\circ\text{C}$ ke $250^\circ\text{C}$ memakai tabel air jenuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan untuk air cair; refrigeran atau oli memiliki variasi $c(T)$ berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13A dan Bab 10. Mengajarkan disiplin pemilihan model yang hemat waktu namun akurat. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-7; Borgnakke & Sonntag (2020), Ch. 7 §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $c = 4{,}18$ kJ/(kg·K) pada air cair dekat $300^\circ\text{C}$ saat nilai $c_p$ aktual telah melonjak di atas $5{,}5$ kJ/(kg·K).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Rugi Energi Akibat Pendinginan Terbuka dan Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model zat tak-mampat pada evaluasi pemanasan air di lingkungan sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pembangkitan entropi total saat wadah air panas atau komponen mesin mendingin menuju suhu lingkungan $T_0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalor dilepas benda $Q = m c (T_1 - T_0)$</li>
    <li>Perubahan entropi benda negatif dan lingkungan positif</li>
    <li>Aplikasi pada pemulihan panas buang cair industri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = m c \left[ \ln\left(\frac{T_0}{T_1}\right) + \frac{T_1 - T_0}{T_0} \right] > 0$ (kJ/K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) pastikan $T_1 > T_0 > 0$ (K); (2) substitusi $m, c, T_1, T_0$; (3) amati bahwa suku di dalam kurung selalu positif untuk $x = T_1/T_0 > 1$ karena $x - 1 > \ln x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki air panas $100$ kg ($c = 4{,}18$ kJ/(kg·K)) pada $85^\circ\text{C}$ ($358{,}15$ K) mendingin tanpa isolasi ke ruang $25^\circ\text{C}$ ($298{,}15$ K). Diperoleh $\Delta S_{\text{air}} = -76{,}64$ kJ/K, $\Delta S_{\text{ling}} = +84{,}12$ kJ/K, dan $S_{\text{gen}} = +7{,}48$ kJ/K. Latihan: Tentukan berapa kJ kalor yang terbuang dan jelaskan mengapa mengisolasi tangki meminimalkan $S_{\text{gen}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung laju pendinginan berbasis koefisien konveksi $h$ terhadap waktu (ranah Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13A-13C. Menyiapkan jalan menuju minimisasi pembangkitan entropi Bab 18. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-7; Bejan (1996), Ch. 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada suku $(T_1 - T_0)/T_0$ sehingga menghasilkan $S_{\text{gen}}$ bernilai negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perubahan Entropi Gas Ideal: Kalor Jenis Konstan dan Bervariasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dua persamaan entropi gas ideal (berbasis $T$-$v$ dan $T$-$P$), membandingkan pendekatan kalor jenis konstan terhadap fungsi suhu tabel gas ideal ($s^\circ$), serta menurunkan relasi isentropik dan tekanan/volume relatif ($p_r, v_r$).</p>
  <details>
  <summary><h3>A. Penurunan Dua Persamaan Entropi Gas Ideal</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan kedua persamaan Gibbs dengan persamaan keadaan $Pv = RT$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus umum $\Delta s$ gas ideal dalam pasangan variabel $(T, v)$ dan $(T, P)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk 1 (dari Gibbs I): $s_2 - s_1 = \int c_v(T)\frac{dT}{T} + R\ln(v_2/v_1)$</li>
    <li>Bentuk 2 (dari Gibbs II): $s_2 - s_1 = \int c_p(T)\frac{dT}{T} - R\ln(P_2/P_1)$</li>
    <li>Tanda berlawanan pada suku logaritma volume ($+$) dan tekanan ($-$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$s_2 - s_1 = s^\circ(T_2) - s^\circ(T_1) - R\ln\left(\frac{P_2}{P_1}\right)$ dan bentuk molar $\bar{s}_2 - \bar{s}_1 = \bar{s}^\circ(T_2) - \bar{s}^\circ(T_1) - R_u\ln\left(\frac{P_2}{P_1}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memilih bentuk: (1) gunakan bentuk $(T, v)$ bila data ruang silinder/volume diberikan; (2) gunakan bentuk $(T, P)$ bila data tekanan aliran diberikan; (3) periksa konsistensi satuan $R$ dan $c_p, c_v$ (kJ/(kg·K)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ekspansi isotermal gas ideal ($T_2 = T_1$), suku integral lenyap sehingga $\Delta s = R\ln(v_2/v_1) = -R\ln(P_2/P_1)$. Untuk udara ($R = 0{,}287$ kJ/(kg·K)) yang memuai dari $v_1$ ke $2v_1$ secara isotermal, $\Delta s = 0{,}287 \ln 2 = 0{,}1989$ kJ/(kg·K). Latihan: Buktikan bahwa kedua bentuk identik dengan mensubstitusi $v_2/v_1 = (T_2/T_1)(P_1/P_2)$ dan $c_p - c_v = R$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gas ideal jauh dari tekanan tinggi dan suhu rendah di mana faktor kompresibilitas $Z \ne 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12. Menjadi dasar langsung Subbab 14B-14E. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-8; Moran dkk. (2018), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda positif pada suku tekanan ($+R\ln(P_2/P_1)$) atau memakai suhu Celsius dalam $T_2/T_1$.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Kalor Jenis Konstan (Cold-Air-Standard)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan integral entropi gas ideal saat rentang suhu tidak terlalu lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\Delta s$ gas ideal menggunakan $c_{v,\text{rata}}$ dan $c_{p,\text{rata}}$ pada suhu rata-rata proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus bentuk $(T, v)$: $c_{v,\text{rata}}\ln(T_2/T_1) + R\ln(v_2/v_1)$</li>
    <li>Rumus bentuk $(T, P)$: $c_{p,\text{rata}}\ln(T_2/T_1) - R\ln(P_2/P_1)$</li>
    <li>Penggunaan rasio kalor jenis $k = c_p/c_v$ (udara $k \approx 1{,}4$ pada suhu ruang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk udara suhu ruang ($300$ K): $c_p = 1{,}005$, $c_v = 0{,}718$, $R = 0{,}287$ kJ/(kg·K), dan $k = 1{,}400$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) pastikan gas tetap berperilaku ideal; (2) ambil $c_p, c_v$ pada suhu rata-rata $(T_1+T_2)/2$ bila tersedia; (3) masukkan suhu dalam K dan rasio $P_2/P_1$ atau $v_2/v_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara dimampatkan dari $300$ K, $100$ kPa menjadi $500$ K, $600$ kPa. Dengan $c_p = 1{,}005$ kJ/(kg·K): $\Delta s = 1{,}005 \ln(500/300) - 0{,}287 \ln(600/100) = 0{,}5134 - 0{,}5142 = -0{,}0008$ kJ/(kg·K) (hampir isentropik). Latihan: Hitung ulang $\Delta s$ untuk kompresi sama jika $T_2 = 550$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Galat aproksimasi kalor jenis konstan membesar pada siklus motor bakar dan turbin gas ($T > 1000$ K).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14A. Dibandingkan terhadap tabel $s^\circ(T)$ pada Subbab 14C. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-8; Borgnakke & Sonntag (2020), Ch. 7 §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $c_p = 1{,}005$ untuk gas selain udara seperti CO$_2$, He, atau CH$_4$.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Eksak dengan Tabel Gas Ideal ($s^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi variasi $c_p(T)$ yang besar pada suhu tinggi memakai fungsi entropi acuan $s^\circ(T)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan nilai $s^\circ$ dari tabel udara/gas ideal untuk memperoleh $\Delta s$ akurat pada suhu tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $s^\circ(T) = \int_0^T \frac{c_p(T)}{T}\,dT$ (hanya fungsi suhu)</li>
    <li>Penggunaan $\Delta s = s_2^\circ - s_1^\circ - R\ln(P_2/P_1)$</li>
    <li>Penggabungan dengan $h(T)$ atau $u(T)$ dari tabel yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$s_2 - s_1 = s^\circ(T_2) - s^\circ(T_1) - R\ln\left(\frac{P_2}{P_1}\right)$ (kJ/(kg·K)), di mana $s^\circ$ tidak termasuk suku tekanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan: (1) buka tabel gas ideal (mis. Tabel A-17 udara di Çengel atau A-22 di Moran); (2) baca $s_1^\circ$ di $T_1$ dan $s_2^\circ$ di $T_2$ (lakukan interpolasi jika perlu); (3) kurangkan $R\ln(P_2/P_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara dipanaskan dari $300$ K ($s_1^\circ = 1{,}70203$) ke $1200$ K ($s_2^\circ = 3{,}17888$ kJ/(kg·K)) pada tekanan naik dari $100$ kPa ke $500$ kPa. Maka $\Delta s = (3{,}17888 - 1{,}70203) - 0{,}287\ln 5 = 1{,}47685 - 0{,}46191 = 1{,}01494$ kJ/(kg·K). Latihan: Bandingkan hasil ini dengan aproksimasi $c_p$ konstan di $300$ K dan jelaskan penyebab selisihnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup disosiasi molekul gas pada suhu di atas $2000$-$2500$ K.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14A-14B. Menjadi dasar metode $p_r$ dan $v_r$ di Subbab 14E. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-8; Moran dkk. (2018), Ch. 6 §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai $s^\circ$ langsung sebagai entropi $s$ tanpa menyertakan suku $-R\ln(P_2/P_1)$.</p>
  </details>
  <details>
  <summary><h3>D. Tiga Persamaan Isentropik Gas Ideal ($k$ Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan pangkat politropik khusus untuk proses isentropik gas ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan ketiga persamaan isentropik untuk mencari $T_2, P_2$, atau $v_2$ secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $(T, v)$: $T_2/T_1 = (v_1/v_2)^{k-1}$</li>
    <li>Hubungan $(T, P)$: $T_2/T_1 = (P_2/P_1)^{(k-1)/k}$</li>
    <li>Hubungan $(P, v)$: $P_2/P_1 = (v_1/v_2)^k \implies Pv^k = \text{konstan}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $k = c_p/c_v$ konstan: $\frac{T_2}{T_1} = \left(\frac{v_1}{v_2}\right)^{k-1} = \left(\frac{P_2}{P_1}\right)^{\frac{k-1}{k}}$ dan $\frac{P_2}{P_1} = \left(\frac{v_1}{v_2}\right)^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan proses isentropik dan gas ideal dengan $k$ konstan; (2) pilih salah satu dari tiga rumus sesuai pasangan variabel diketahui; (3) periksa arah rasio (kompresi menaikkan $T$ dan $P$, menurunkan $v$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara ($k = 1{,}4$) pada $300$ K dan $100$ kPa dimampatkan isentropik hingga $800$ kPa. Maka $T_{2s} = 300 \times (8)^{0{,}4/1{,}4} = 300 \times 1{,}8114 = 543{,}4$ K. Untuk rasio volume $v_1/v_2 = 10$, $T_{2s} = 300 \times 10^{0{,}4} = 753{,}6$ K. Latihan: Hitung suhu akhir gas helium ($k = 1{,}667$) pada kompresi rasio tekanan $8$ dari $300$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika proses mengandung gesekan, pendinginan, atau perpindahan kalor signifikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14B. Sangat luas dipakai pada analisis ideal turbin gas dan motor bakar (Buku 67-68). Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-8; Moran dkk. (2018), Ch. 6 §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik rasio volume sehingga kompresi isentropik malah menghasilkan suhu akhir lebih rendah.</p>
  </details>
  <details>
  <summary><h3>E. Metode Tekanan Relatif ($p_r$) dan Volume Relatif ($v_r$) untuk Akurasi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keadaan akhir isentropik gas ideal dengan tetap memperhitungkan variasi $c_p(T)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan kolom $p_r$ dan $v_r$ pada tabel gas ideal untuk menyelesaikan kompresi atau ekspansi isentropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $p_r = \exp(s^\circ / R)$ dan $v_r = T/p_r$</li>
    <li>Hubungan isentropik eksak: $P_2/P_1 = p_{r2}/p_{r1}$ dan $v_2/v_1 = v_{r2}/v_{r1}$</li>
    <li>Keunggulan dibanding asumsi $k = 1{,}4$ konstan pada rasio tekanan tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses isentropik ($s_2 = s_1$): $\frac{P_2}{P_1} = \frac{p_{r2}}{p_{r1}}$ dan $\frac{v_2}{v_1} = \frac{v_{r2}}{v_{r1}}$ (keduanya hanya fungsi suhu $T$ dan tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) baca $p_{r1}$ (atau $v_{r1}$) dari tabel pada $T_1$; (2) kalikan dengan rasio $P_2/P_1$ (atau $v_2/v_1$) untuk mendapatkan $p_{r2}$ (atau $v_{r2}$); (3) cari $T_2$ dan $h_2$ (atau $u_2$) pada tabel melalui interpolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara pada $T_1 = 300$ K ($p_{r1} = 1{,}386$) dimampatkan isentropik dengan rasio tekanan $P_2/P_1 = 10$. Maka $p_{r2} = 13{,}86$. Nilai ini sesuai dengan suhu akhir sekitar $T_{2s} \approx 574$ K pada tabel udara (dibanding $579{,}2$ K bila memakai $k = 1{,}4$ konstan). Latihan: Jelaskan mengapa rasio $p_r$ tidak boleh dipakai pada proses yang tidak isentropik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk proses isentropik; bila $\Delta s \ne 0$, kembali ke rumus Subbab 14C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14C-14D. Standar emas analisis kompresor dan turbin gas suhu tinggi. Sumber: Moran dkk. (2018), Ch. 6 §6.7; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $p_r$ adalah tekanan aktual berdimensi kPa, padahal besaran tak berdimensi untuk rasio saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kerja Aliran Reversibel Sistem Terbuka dan Proses Politropik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus kerja poros reversibel tunak ($w_{\text{rev}} = -\int v\,dP$), membandingkannya dengan kerja batas sistem tertutup ($\int P\,dv$), serta menganalisis efisiensi kompresor politropik dan pendinginan antar-tingkat.</p>
  <details>
  <summary><h3>A. Penurunan Kerja Aliran Tunak Reversibel ($-\int v dP$)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan Hukum I aliran tunak dengan persamaan Gibbs kedua pada proses reversibel internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan $w_{\text{rev}} = -\int_1^2 v\,dP - \Delta ke - \Delta pe$ dan memaknainya secara geometris pada diagram $P$-$v$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum I aliran tunak: $\delta q_{\text{rev}} - \delta w_{\text{rev}} = dh + dke + dpe$</li>
    <li>Substitusi $\delta q_{\text{rev}} = T\,ds = dh - v\,dP$</li>
    <li>Luas di sebelah kiri kurva $P$-$v$ sebagai besar kerja aliran reversibel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$w_{\text{rev}} = -\int_1^2 v\,dP - \Delta\left(\frac{V^2}{2}\right) - g\Delta z$ (kJ/kg). Bila $\Delta ke \approx 0$ dan $\Delta pe \approx 0$, $w_{\text{rev}} = -\int_1^2 v\,dP$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) pastikan sistem volume atur satu masuk-satu keluar tunak; (2) periksa apakah $\Delta ke$ dan $\Delta pe$ dapat diabaikan; (3) nyatakan $v(P)$ sepanjang lintasan lalu integralkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pompa air ($v = 0{,}001$ m$^3$/kg) dari $P_1 = 100$ kPa ke $P_2 = 5100$ kPa, $w_{\text{masuk,rev}} = v(P_2 - P_1) = 0{,}001 \times 5000 = 5{,}0$ kJ/kg. Bandingkan dengan uap jenuh/gas ($v$ ratusan kali lebih besar) yang menyerap kerja jauh lebih besar. Latihan: Tunjukkan dengan sketsa diagram $P$-$v$ perbedaan luas $\int P\,dv$ (di bawah kurva) dan $-\int v\,dP$ (di kiri kurva).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek kehilangan gesekan internal (ditambahkan lewat efisiensi isentropik pada Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12 dan Hukum I volume atur Buku 61. Digunakan untuk Bernoulli reversibel pada Subbab 15B. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-9; Moran dkk. (2018), Ch. 6 §6.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\int P\,dv$ untuk menghitung kerja poros turbin atau kompresor aliran tunak.</p>
  </details>
  <details>
  <summary><h3>B. Kaitan dengan Persamaan Bernoulli untuk Fluida Tak-Mampat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa persamaan Bernoulli klasik adalah kasus khusus Hukum I dan II aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan Bernoulli dari $w_{\text{rev}} = 0$ untuk fluida tak-mampat tanpa gesekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi aliran tunak, tak-mampat ($v = 1/\rho$ konstan), tanpa kerja poros ($w = 0$), reversibel</li>
    <li>Integrasi langsung $\frac{P_2 - P_1}{\rho} + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1) = 0$</li>
    <li>Alasan mengapa Bernoulli gagal bila terdapat rugi gesekan viskos besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{P}{\rho} + \frac{V^2}{2} + gz = \text{konstan}$ (J/kg atau m$^2$/s$^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah validasi: (1) pastikan tidak ada pompa/turbin ($w = 0$); (2) pastikan fluida cair berkecepatan rendah atau gas berkecepatan Mach $< 0{,}3$; (3) uji ketiadaan gesekan besar dan perpindahan kalor signifikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air ($ \rho = 1000$ kg/m$^3$) mengalir mendatar ($z_1 = z_2$) dari pipa berkecepatan $2$ m/s dan $200$ kPa menuju nosel ideal berkecepatan $12$ m/s. Tekanan keluar menjadi $P_2 = 200.000 - 0{,}5 \times 1000 \times (12^2 - 2^2) = 130.000$ Pa ($130$ kPa). Latihan: Sebutkan dua asumsi termodinamika yang dilanggar jika Bernoulli dipakai untuk nosel supersonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti materi Mekanika Fluida penuh (head loss, bilangan Reynolds, lapisan batas).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15A. Memberi jembatan lintas rumpun menuju Mekanika Fluida. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-9; Borgnakke & Sonntag (2020), Ch. 8 §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan Bernoulli melewati pompa atau pada aliran pipa panjang bergesekan tinggi tanpa suku head loss.</p>
  </details>
  <details>
  <summary><h3>C. Kerja Kompresi Gas Ideal: Isentropik, Politropik, dan Isotermal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan kerja ketiga lintasan kompresi gas untuk rasio tekanan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan mengurutkan $w_{\text{masuk}}$ antara kompresi isotermal ($n=1$), politropik ($1 < n < k$), dan isentropik ($n=k$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isotermal ($Pv = C$): $w_{\text{masuk}} = R T_1 \ln(P_2/P_1)$</li>
    <li>Politropik ($Pv^n = C, n \ne 1$): $w_{\text{masuk}} = \frac{n R T_1}{n - 1}\left[\left(\frac{P_2}{P_1}\right)^{(n-1)/n} - 1\right]$</li>
    <li>Isentropik ($n = k$): bentuk paling besar kerjanya karena $v$ lebih besar akibat pemanasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan kerja kompresi dari $P_1$ ke $P_2$: $w_{\text{isotermal}} < w_{\text{politropik}} < w_{\text{isentropik}}$ (semua pada aliran tunak reversibel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan nilai eksponen $n$; (2) gunakan bentuk logaritma jika $n = 1$; (3) gunakan bentuk pangkat jika $n \ne 1$ dengan $T_1$ dalam K; (4) bandingkan hasil numerik ketiga kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara ($R = 0{,}287$ kJ/(kg·K), $k = 1{,}4$) pada $300$ K dimampatkan dari $100$ kPa ke $800$ kPa: isotermal membutuhkan $0{,}287 \times 300 \times \ln 8 = 179{,}04$ kJ/kg; politropik ($n = 1{,}3$) membutuhkan $229{,}78$ kJ/kg; isentropik ($n = 1{,}4$) membutuhkan $244{,}53$ kJ/kg. Latihan: Mengapa kompresor industri berpendingin air selalu berusaha mendekati $n = 1$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini mengasumsikan gas ideal tanpa kehilangan tekanan katup atau volume celah (clearance).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15A dan Bab 14. Menjadi motivasi kompresi bertingkat pada Subbab 15D. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-10; Moran dkk. (2018), Ch. 6 §6.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus kerja batas sistem tertutup $\frac{P_2 v_2 - P_1 v_1}{1-n}$ tanpa faktor $n$ untuk kerja kompresor aliran tunak.</p>
  </details>
  <details>
  <summary><h3>D. Kompresi Bertingkat dengan Intercooling Optimal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kerja total kompresor gas berasio tekanan tinggi memakai pendinginan antara dua tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kondisi tekanan antara optimal $P_x = \sqrt{P_1 P_2}$ untuk meminimalkan kerja total dua tingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema: Kompresor 1 ($P_1 \to P_x$), Intercooler kembali ke $T_1$, Kompresor 2 ($P_x \to P_2$)</li>
    <li>Turunan minimum $d w_{\text{total}}/dP_x = 0 \implies P_x = \sqrt{P_1 P_2}$</li>
    <li>Kesamaan rasio tekanan tiap tingkat ($P_x/P_1 = P_2/P_x$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan pendinginan sempurna kembali ke $T_1$ dan $n$ sama: $P_x = \sqrt{P_1 P_2}$ dan $w_{\text{total,min}} = \frac{2n R T_1}{n-1}\left[\left(\frac{P_2}{P_1}\right)^{\frac{n-1}{2n}} - 1\right]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain awal: (1) hitung $P_x = \sqrt{P_1 P_2}$; (2) hitung kerja satu tingkat dari $P_1$ ke $P_x$; (3) kalikan $2$ untuk mendapatkan kerja total minimum; (4) bandingkan penghematan terhadap kompresi satu tingkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara dimampatkan politropik ($n = 1{,}3$) dari $100$ kPa, $300$ K ke $900$ kPa. Tanpa intercooling: $w = 246{,}39$ kJ/kg. Dengan intercooling optimal ($P_x = \sqrt{100 \times 900} = 300$ kPa): $w_{\text{total}} = 2 \times 107{,}70 = 215{,}40$ kJ/kg (hemat $31{,}06$ kJ/kg atau $12{,}8\%$). Latihan: Generalisasikan rumus tekanan optimal untuk kompresi $N$ tingkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi pressure drop intercooler nol dan pendinginan sempurna kembali ke $T_1$.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15C. Terhubung erat dengan siklus Brayton ber-intercooler (Buku 68) dan rumpun Kompresor. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-10; Moran dkk. (2018), Ch. 6 §6.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan tekanan antara sebagai rata-rata aritmetika $(P_1 + P_2)/2$ alih-alih rata-rata geometrik $\sqrt{P_1 P_2}$.</p>
  </details>
  <details>
  <summary><h3>E. Bukti Umum Bahwa Kompresor Ideal Menuntut Kerja Minimum Tanpa Irreversibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan kembali keunggulan proses reversibel internal pada kerja aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara analitis mengapa irreversibilitas selalu menambah kerja masuk kompresor atau mengurangi kerja keluar turbin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $w_{\text{aktual}} - w_{\text{rev}} = -\int T\,ds_{\text{gen}}$</li>
    <li>Pada turbin: sebagian kerja potensial hilang menjadi kalor gesekan</li>
    <li>Pada kompresor: kerja tambahan harus diberikan untuk mengatasi gesekan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara diferensial: $\delta w_{\text{rev}} - \delta w_{\text{aktual}} = T\,\delta s_{\text{gen}} \ge 0$ untuk proses aliran tunak pada lintasan keadaan setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sintesis: (1) catat tanda $w$ (positif untuk turbin keluar, negatif untuk kompresor masuk); (2) pastikan ketidaksamaan mengarah ke rugi ($w_{\text{turbin,akt}} \le w_{\text{turbin,rev}}$ dan $|w_{\text{komp,akt}}| \ge |w_{\text{komp,rev}}|$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin uap dengan rugi gesekan internal sebesar $T\,s_{\text{gen}} = 120$ kJ/kg hanya menghasilkan kerja $120$ kJ/kg lebih sedikit dibanding turbin reversibel dengan suhu dan entropi buang yang sama. Latihan: Jelaskan perbedaan fisis antara kerugian akibat gesekan internal ($s_{\text{gen}} > 0$) dan akibat pendinginan keluar ($q < 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kuantitatif kerja hilang ($I = T_0 S_{\text{gen}}$) secara penuh dibahas pada Buku 70 (Eksergi).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15A-15D. Mengantar langsung ke neraca entropi volume atur Bab 16 dan efisiensi isentropik Bab 17. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-10; Moran dkk. (2018), Ch. 6 §6.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka kalor yang timbul akibat gesekan di dalam turbin menambah daya poros keluar turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Neraca Entropi Sistem Tertutup dan Volume Atur</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan bentuk neraca laju entropi yang paling lengkap untuk sistem tertutup, aliran tunak, maupun pengisian/pengosongan tangki tak-tunak, termasuk aplikasi pada penukar kalor, ruang campur, dan turbin.</p>
  <details>
  <summary><h3>A. Bentuk Umum Neraca Entropi dan Tiga Mekanisme Transfer</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan neraca entropi dalam bentuk jumlah total maupun laju waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan transfer entropi lewat kalor ($Q/T_b$), lewat aliran massa ($m s$), dan pembangkitan internal ($S_{\text{gen}}$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Entropi tidak kekal: $S_{\text{masuk}} - S_{\text{keluar}} + S_{\text{gen}} = \Delta S_{\text{sistem}}$</li>
    <li>Bentuk laju: $\sum \frac{\dot{Q}_k}{T_k} + \sum \dot{m}_i s_i - \sum \dot{m}_e s_e + \dot{S}_{\text{gen}} = \frac{dS_{\text{VA}}}{dt}$</li>
    <li>Fakta bahwa kerja poros ($W$) dan kerja listrik tidak membawa entropi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{S}_{\text{masuk}} - \dot{S}_{\text{keluar}} + \dot{S}_{\text{gen}} = \frac{dS_{\text{sis}}}{dt}$ (kW/K atau W/K). Hanya kalor dan massa yang memindahkan entropi melintasi batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) tarik batas volume atur secara tegas; (2) daftarkan seluruh arus kalor masuk/keluar beserta $T_k$ batasnya; (3) daftarkan seluruh aliran massa masuk/keluar; (4) selesaikan untuk $\dot{S}_{\text{gen}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemanas listrik terisolasi tanpa bocor kalor ($\dot{Q} = 0$) dan tanpa aliran massa ($\dot{m} = 0$), daya listrik masuk membawa nol entropi, namun suhu dalam naik sehingga $\dot{S}_{\text{gen}} = dS_{\text{sis}}/dt > 0$. Latihan: Identifikasi suku mana yang nol pada: (a) tangki kaku tertutup terisolasi, (b) turbin adiabatik aliran tunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan transfer entropi difusi multikomponen kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9 dan Hukum I volume atur Buku 61. Menjadi template bagi seluruh Subbab 16B-16F. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-12; Moran dkk. (2018), Ch. 6 §6.5-6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku $\dot{W}/T$ ke dalam neraca entropi karena mengira kerja membawa entropi.</p>
  </details>
  <details>
  <summary><h3>B. Neraca Entropi Volume Atur Aliran Tunak (Single & Multi-Stream)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan neraca entropi saat $dS_{\text{VA}}/dt = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\dot{S}_{\text{gen}}$ untuk perangkat satu aliran dan banyak aliran pada kondisi operasi tunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum tunak: $\dot{S}_{\text{gen}} = \sum \dot{m}_e s_e - \sum \dot{m}_i s_i - \sum \frac{\dot{Q}_k}{T_k}$</li>
    <li>Kasus satu masuk-satu keluar: $\dot{S}_{\text{gen}} = \dot{m}(s_e - s_i) - \sum \frac{\dot{Q}_k}{T_k}$</li>
    <li>Kasus adiabatik satu aliran: $s_e \ge s_i$ (tanda $=$ bila reversibel)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran tunak adiabatik satu masuk-satu keluar: $\dot{S}_{\text{gen}} = \dot{m}(s_e - s_i) \ge 0$ (kW/K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) pastikan kondisi tunak ($\sum \dot{m}_i = \sum \dot{m}_e$); (2) cari seluruh $s_i, s_e$ dari tabel properti; (3) jika ada $\dot{Q}_k$, tentukan suhu batas $T_k$ (K) secara konsisten; (4) verifikasi $\dot{S}_{\text{gen}} \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara mengalir tunak sebesar $\dot{m} = 3$ kg/s melewati katup adiabatik (throttling) dari $P_1 = 500$ kPa ke $P_2 = 100$ kPa pada $T_1 = T_2 = 300$ K. Maka $\dot{S}_{\text{gen}} = 3 \times (-0{,}287 \ln(100/500)) = 3 \times 0{,}4619 = 1{,}3857$ kW/K. Latihan: Mengapa pada katup throttling suhu udara hampir tetap tetapi $\dot{S}_{\text{gen}}$ besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aliran transien saat start-up atau shut-down (dibahas di Subbab 16E).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16A. Dipakai langsung pada penukar kalor dan ruang campur di Subbab 16C-16D. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-12; Borgnakke & Sonntag (2020), Ch. 8 §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai tanda $+\dot{Q}_{\text{keluar}}/T$ atau lupa membedakan $\dot{Q}_{\text{masuk}}$ positif dari $\dot{Q}_{\text{keluar}}$ negatif.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan Entropi pada Penukar Kalor Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis rugi termodinamika akibat beda suhu antar dua aliran fluida di dalam penukar kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\dot{S}_{\text{gen}}$ penukar kalor shell-and-tube atau counter-flow dengan dua aliran terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas volume atur menyelubungi seluruh kulit luar terisolasi ($\dot{Q}_{\text{luar}} = 0$)</li>
    <li>Neraca energi menentukan laju massa atau suhu keluar fluida dingin</li>
    <li>Neraca entropi: $\dot{S}_{\text{gen}} = \dot{m}_1(s_{1e} - s_{1i}) + \dot{m}_2(s_{2e} - s_{2i})$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{S}_{\text{gen}} = \dot{m}_h (s_{h,e} - s_{h,i}) + \dot{m}_c (s_{c,e} - s_{c,i}) > 0$ (kW/K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terpadu: (1) pastikan tidak ada kebocoran panas keluar; (2) pakai neraca massa dan Hukum I untuk menutup satu variabel tak diketahui; (3) ambil $s$ keempat titik aliran; (4) jumlahkan $\Delta \dot{S}$ kedua aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air panas ($\dot{m}_h = 2$ kg/s, $c = 4{,}18$) turun dari $80^\circ\text{C}$ ($353{,}15$ K) ke $50^\circ\text{C}$ ($323{,}15$ K), memanaskan air dingin ($\dot{m}_c = 2$ kg/s) dari $20^\circ\text{C}$ ($293{,}15$ K) ke $50^\circ\text{C}$. Maka $\Delta \dot{S}_h = 2 \times 4{,}18 \ln(323{,}15/353{,}15) = -0{,}7422$ kW/K, $\Delta \dot{S}_c = +0{,}8153$ kW/K, sehingga $\dot{S}_{\text{gen}} = +0{,}0731$ kW/K. Latihan: Ulangi jika digunakan aliran berlawanan arah (counter-flow) yang memanaskan air dingin ke $70^\circ\text{C}$ dan mendinginkan air panas ke $30^\circ\text{C}$, lalu bandingkan $\dot{S}_{\text{gen}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang koefisien perpindahan kalor $U$ atau luas $A$ (ranah Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16B dan Bab 13. Menghubungkan langsung ke optimasi penukar kalor Bab 18. Sumber: Moran dkk. (2018), Ch. 6 §6.6; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\dot{S}_{\text{gen}} = 0$ pada penukar kalor terisolasi karena tidak ada kalor yang hilang ke lingkungan.</p>
  </details>
  <details>
  <summary><h3>D. Pembangkitan Entropi pada Ruang Pencampur Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi ruang campur (mixing chamber) tempat dua aliran fluida bertemu secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung keadaan campuran keluar dan $\dot{S}_{\text{gen}}$ untuk pencampuran air panas-dingin atau uap-cair.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga neraca sekaligus: massa, energi, dan entropi</li>
    <li>Entalpi campuran: $h_3 = (\dot{m}_1 h_1 + \dot{m}_2 h_2)/(\dot{m}_1 + \dot{m}_2)$</li>
    <li>Pembuktian $\dot{S}_{\text{gen}} = \dot{m}_3 s_3 - \dot{m}_1 s_1 - \dot{m}_2 s_2 > 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{S}_{\text{gen}} = \dot{m}_1(s_3 - s_1) + \dot{m}_2(s_3 - s_2) > 0$ (kW/K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) tentukan $\dot{m}_3 = \dot{m}_1 + \dot{m}_2$; (2) cari $h_3$ dari Hukum I; (3) tentukan fase dan $s_3$ dari $(P_3, h_3)$; (4) hitung $\dot{S}_{\text{gen}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air $1$ kg/s pada $20^\circ\text{C}$ ($h_1 = 83{,}9$, $s_1 = 0{,}2965$) dicampur dengan $1$ kg/s pada $60^\circ\text{C}$ ($h_2 = 251{,}2$, $s_2 = 0{,}8313$). Maka $h_3 = 167{,}55$ kJ/kg ($T_3 \approx 40^\circ\text{C}$, $s_3 \approx 0{,}5724$), menghasilkan $\dot{S}_{\text{gen}} = 2(0{,}5724) - 0{,}2965 - 0{,}8313 = +0{,}0170$ kW/K. Latihan: Mengapa pencampuran dua gas berbeda jenis pada $T$ dan $P$ yang sama tetap memiliki $\dot{S}_{\text{gen}} > 0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pencampuran kimia gas berbeda memerlukan entropi pencampuran molar (di luar bahasan fluida tunggal Buku 62).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16B-16C. Relevan untuk open feedwater heater di Buku 66. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-12; Borgnakke & Sonntag (2020), Ch. 8 §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil $s_3$ sebagai rata-rata massa dari $s_1$ dan $s_2$ (yang dirata-ratakan adalah $h$, bukan $s$).</p>
  </details>
  <details>
  <summary><h3>E. Neraca Entropi Aliran Tak-Tunak (Pengisian dan Pengosongan Tangki)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan bentuk integral waktu pada proses transien seperti pengisian tabung udara atau pengosongan tangki uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $S_{\text{gen}}$ selama selang waktu $\Delta t$ pada volume atur dengan massa awal dan akhir berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk terintegrasi: $(m_2 s_2 - m_1 s_1)_{\text{VA}} = \sum \frac{Q_k}{T_k} + \sum m_i s_i - \sum m_e s_e + S_{\text{gen}}$</li>
    <li>Kasus pengosongan tangki adiabatik ideal: $s_2 = s_1$ di dalam tangki</li>
    <li>Kasus pengisian tangki dari saluran tunak: $s_i$ masuk konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = (m_2 s_2 - m_1 s_1)_{\text{VA}} + m_e s_e - m_i s_i - \frac{Q}{T_b} \ge 0$ (kJ/K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terpadu: (1) selesaikan neraca massa $m_2 - m_1 = m_i - m_e$; (2) selesaikan Hukum I tak-tunak untuk mencari $T_2$ atau $Q$; (3) cari $s_1, s_2$ dan $s_i/s_e$; (4) substitusi ke neraca entropi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki adiabatik terisolasi berawal vakum ($m_1 = 0$) diisi udara dari saluran pada $T_i = 300$ K dan $P_i = 500$ kPa hingga tekanan tangki menyamai saluran $P_2 = P_i = 500$ kPa ($m_2 = 1$ kg). Dari Hukum I, $u_2 = h_i \implies T_2 = k T_i = 420$ K. Maka $S_{\text{gen}} = 1 \times (s_2 - s_i) = 1{,}005\ln(420/300) - 0 = +0{,}3381$ kJ/K. Latihan: Mengapa suhu akhir tangki naik $40\%$ meskipun tidak ada kalor masuk?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan satu ruang seragam (uniform-flow) tanpa distribusi gradien tekanan spasial di dalam tangki.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16A-16B. Melengkapi spektrum analisis neraca entropi di Buku 62. Sumber: Moran dkk. (2018), Ch. 6 §6.6; Borgnakke & Sonntag (2020), Ch. 8 §8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap entropi udara masuk sama dengan energi dalam $u_i$ alih-alih $s_i$ saluran suplai.</p>
  </details>
  <details>
  <summary><h3>F. Pemilihan Suhu Batas ($T_b$) yang Benar pada Neraca Entropi</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan ambiguitas terbesar saat menghitung suku $\dot{Q}/T_b$ pada komponen berpendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak pergeseran batas sistem dari casing alat menuju lingkungan jauh terhadap nilai $\dot{S}_{\text{gen}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tepat di permukaan luar alat ($T_b = T_{\text{permukaan}}$) hanya menangkap irreversibilitas internal</li>
    <li>Batas diperluas ke udara lingkungan ($T_b = T_0$) menangkap irreversibilitas internal + eksternal</li>
    <li>Bukti $\dot{S}_{\text{gen,total}} = \dot{S}_{\text{gen,alat}} + \dot{Q}_{\text{keluar}}(1/T_0 - 1/T_{\text{permukaan}})$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{S}_{\text{gen,total}} > \dot{S}_{\text{gen,alat}}$ selama $T_{\text{permukaan}} > T_0$ dan $\dot{Q}_{\text{keluar}} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit batas: (1) nyatakan secara eksplisit apakah batas di permukaan alat atau di udara sekitar $T_0$; (2) gunakan $T_b$ yang konsisten dengan batas tersebut; (3) cantumkan komponen mana yang diukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor melepas $\dot{Q}_{\text{keluar}} = 10$ kW dengan suhu permukaan $350$ K ke ruang $300$ K. Jika batas di permukaan ($T_b = 350$ K), kontribusi kalor ke $\dot{S}_{\text{gen}}$ adalah $+10/350 = 0{,}0286$ kW/K. Jika batas diperluas ke ruang ($T_b = 300$ K), kontribusinya $+10/300 = 0{,}0333$ kW/K (selisih $+0{,}0048$ kW/K adalah irreversibilitas perpindahan kalor eksternal). Latihan: Mengapa insinyur hampir selalu memperluas batas hingga $T_0$ saat menghitung rugi total?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan $T_0$ lingkungan standar dikaitkan lebih jauh pada definisi dead state di Buku 70.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16A-16B dan Subbab 5E. Menjaga ketelitian analisis pada studi kasus Bab 17-18. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-12; Moran dkk. (2018), Ch. 6 §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suhu fluida kerja di dalam pipa sebagai $T_b$ sementara menghitung kehilangan kalor ke udara ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efisiensi Isentropik Turbin, Kompresor, Pompa, Nosel, dan Diffuser</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan puncak terapan Buku 62 bagi insinyur teknik mesin: membandingkan kinerja aktual lima komponen aliran tunak adiabatik utama terhadap model isentropik idealnya.</p>
  <details>
  <summary><h3>A. Efisiensi Isentropik Turbin Uap dan Turbin Gas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat kerja turbin nyata terhadap ekspansi isentropik pada tekanan masuk dan keluar sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\eta_T$ baik untuk turbin uap (tabel) maupun turbin gas ($c_p$ konstan atau tabel $h$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\eta_T = \frac{w_a}{w_s} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}$</li>
    <li>Rentang nilai tipikal turbin industri ($70\%$ sampai $90\%$)</li>
    <li>Penggunaan $\eta_T$ untuk memprediksi suhu keluar $T_{2a}$ dan entropi $s_{2a}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_T = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}$ (tak berdimensi, $0 < \eta_T \le 1$). Untuk gas ideal dengan $c_p$ konstan: $\eta_T \approx \frac{T_1 - T_{2a}}{T_1 - T_{2s}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung turbin: (1) kunci keadaan masuk $(P_1, T_1) \to h_1, s_1$; (2) cari keadaan isentropik $(P_2, s_{2s} = s_1) \to h_{2s}$; (3) gunakan $\eta_T$ untuk mencari $h_{2a} = h_1 - \eta_T(h_1 - h_{2s})$ (atau sebaliknya); (4) hitung $\dot{W}_a = \dot{m}(h_1 - h_{2a})$ dan $\dot{S}_{\text{gen}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turbin uap dengan $h_1 = 3300$ kJ/kg, $h_{2s} = 2400$ kJ/kg, dan $\eta_T = 0{,}85$ menghasilkan kerja aktual $w_a = 0{,}85 \times (3300 - 2400) = 765$ kJ/kg dan $h_{2a} = 3300 - 765 = 2535$ kJ/kg. Latihan: Jika turbin gas ($k = 1{,}4, c_p = 1{,}005$) beroperasi dari $1200$ K, $1000$ kPa ke $100$ kPa dengan $\eta_T = 0{,}88$, hitung $T_{2s}$, $T_{2a}$, dan $w_a$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan turbin adiabatik dengan $\Delta ke, \Delta pe \approx 0$; rincian sudut sudu turbin ada di rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10, 11, 14, dan 16. Menjadi fondasi evaluasi siklus Brayton dan Rankine (Buku 66-68). Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-11; Moran dkk. (2018), Ch. 6 §6.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik rasio menjadi $w_s/w_a$ sehingga mendapatkan efisiensi turbin di atas $100\%$.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Isentropik Kompresor dan Pompa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kerja masuk ideal minimum terhadap kerja masuk aktual pada kompresor gas dan pompa cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\eta_C$ dan $\eta_P$ serta memahami mengapa posisi $w_s$ dan $w_a$ berbalik dibanding turbin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\eta_C = \frac{w_s}{w_a} = \frac{h_{2s} - h_1}{h_{2a} - h_1}$ (kompresor adiabatik)</li>
    <li>Bentuk khusus pompa cairan: $\eta_P = \frac{v(P_2 - P_1)}{h_{2a} - h_1}$</li>
    <li>Penggunaan efisiensi isotermal $\eta_{C,T} = w_T/w_a$ untuk kompresor berpendingin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_C = \frac{h_{2s} - h_1}{h_{2a} - h_1}$ dan $\eta_P = \frac{w_s}{w_a} = \frac{v(P_2 - P_1)}{w_a}$ (keduanya $\le 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan apakah kompresor adiabatik (pakai acuan isentropik) atau berpendingin (pakai acuan isotermal); (2) cari $w_s$; (3) hitung $w_a = w_s/\eta_C$ dan $h_{2a} = h_1 + w_a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor udara adiabatik menaikkan tekanan dari $100$ kPa ($300$ K) ke $800$ kPa dengan $T_{2s} = 543{,}4$ K ($w_s = 244{,}6$ kJ/kg) dan $\eta_C = 0{,}82$. Maka kerja aktualnya $w_a = 244{,}6 / 0{,}82 = 298{,}3$ kJ/kg dan $T_{2a} = 300 + 298{,}3/1{,}005 = 596{,}8$ K. Latihan: Hitung daya poros sebuah pompa air ($\dot{m} = 15$ kg/s, $v = 0{,}0010$ m$^3$/kg) dari $100$ kPa ke $4100$ kPa bila $\eta_P = 0{,}75$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efisiensi volumetrik atau mekanis poros penggerak motor listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17A dan Bab 15. Digunakan luas pada perencanaan instalasi udara bertekanan dan PLTU. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-11; Borgnakke & Sonntag (2020), Ch. 8 §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $w_a/w_s$ untuk kompresor sehingga makin besar gesekan terlihat makin efisien.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Isentropik Nosel</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kinerja nosel dalam mengubah entalpi fluida menjadi energi kinetik kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\eta_N$ dari rasio energi kinetik keluar aktual terhadap isentropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\eta_N = \frac{V_{2a}^2/2}{V_{2s}^2/2} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}$ (saat $V_1 \ll V_2$)</li>
    <li>Rentang efisiensi nosel yang tinggi ($90\%$ sampai $98\%$)</li>
    <li>Pengaruh gesekan pada naiknya suhu dan entropi keluar nosel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_N = \frac{V_{2a}^2}{V_{2s}^2} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}$ (dengan asumsi $V_1 \approx 0$, adiabatik, dan $\Delta pe = 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) cari $h_{2s}$ pada $(P_2, s_1)$; (2) hitung $V_{2s} = \sqrt{2000(h_1 - h_{2s})}$ (faktor $1000$ untuk kJ/kg ke J/kg); (3) hitung $h_{2a} = h_1 - \eta_N(h_1 - h_{2s})$ dan $V_{2a} = \sqrt{\eta_N} V_{2s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara masuk nosel pada $h_1 = 900$ kJ/kg ($V_1 \approx 0$) dan keluar pada $h_{2s} = 700$ kJ/kg ($\Delta h_s = 200$ kJ/kg) dengan $\eta_N = 0{,}94$. Maka $V_{2s} = \sqrt{2000 \times 200} = 632{,}5$ m/s, $h_{2a} = 900 - 0{,}94(200) = 712$ kJ/kg, dan $V_{2a} = \sqrt{0{,}94} \times 632{,}5 = 613{,}2$ m/s. Latihan: Mengapa penurunan kecepatan aktual ($3{,}05\%$) lebih kecil persentasenya daripada penurunan energi kinetik ($6\%$)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena gelombang kejut (normal shock) pada nosel supersonik (ranah dinamika gas).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17A. Penting untuk analisis nozel turbin uap dan mesin jet. Sumber: Moran dkk. (2018), Ch. 6 §6.8; Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $\Delta h$ (kJ/kg) dengan $1000$ sebelum menarik akar kuadrat kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Isentropik Diffuser</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja diffuser dalam memperlambat aliran untuk menaikkan tekanan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\eta_D$ dan membedakan titik akhir ideal $h_{2s}$ (pada $P_{2a}$ aktual) dari titik akhir aktual $h_{2a}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\eta_D = \frac{h_{2s} - h_1}{h_{2a} - h_1} \approx \frac{V_1^2/2 - (h_{2a} - h_{2s})}{V_1^2/2}$</li>
    <li>Alasan mengapa $h_{2a}$ sama dengan $h_1 + (V_1^2 - V_2^2)/2$ pada diffuser adiabatik</li>
    <li>Kebutuhan menjaga sudut divergensi kecil agar aliran tidak separasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_D = \frac{h_{2s} - h_1}{h_{2a} - h_1}$, dengan $h_{2a} = h_1 + \frac{V_1^2 - V_{2a}^2}{2000}$ (kJ/kg) dan $s_{2s} = s_1$ dievaluasi pada tekanan keluar aktual $P_{2a}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) cari $h_{2a}$ dari Hukum I adiabatik; (2) temukan tekanan keluar aktual $P_{2a}$ dari data atau dari $\eta_D$; (3) cari $h_{2s}$ pada $(P_{2a}, s_1)$; (4) hitung $\eta_D = (h_{2s} - h_1)/(h_{2a} - h_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Udara masuk diffuser pada $300$ K ($h_1 = 300{,}19$ kJ/kg) dan $200$ m/s, keluar dengan kecepatan sangat rendah ($V_{2a} \approx 0$). Maka $h_{2a} = 300{,}19 + 200^2/2000 = 320{,}19$ kJ/kg ($\Delta h_a = 20$ kJ/kg). Jika efisiensi diffuser $0{,}85$, maka $h_{2s} - h_1 = 0{,}85 \times 20 = 17{,}0$ kJ/kg ($T_{2s} \approx 316{,}9$ K) untuk memprediksi $P_{2a}$. Latihan: Hitung tekanan keluar aktual $P_{2a}$ bila $P_1 = 100$ kPa dan $k = 1{,}4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain geometri aerodinamis sudut divergensi diffuser secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17C. Melengkapi seluruh perangkat aliran pasif dan aktif utama. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-11; Borgnakke & Sonntag (2020), Ch. 8 §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $V_{2s}$ nosel secara langsung pada diffuser padahal definisi acuannya berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Gabungan Komponen pada Siklus Sederhana dan Rugi Entropi</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan efisiensi isentropik semua komponen menjadi satu audit kinerja siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana $\eta_T$ dan $\eta_C$ aktual secara serentak menekan efisiensi termal bersih siklus daya gas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung daya turbin berkurang dan daya kompresor meningkat</li>
    <li>Efek berlipat ganda terhadap rasio kerja balik (back-work ratio, BWR)</li>
    <li>Pengaitan langsung rugi kerja terhadap jumlah $\dot{S}_{\text{gen}}$ tiap komponen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{BWR} = \frac{w_C}{w_T}$ dan $\eta_{\text{th}} = \frac{w_T - w_C}{q_H}$. Pada siklus gas sederhana, $\eta_C$ dan $\eta_T$ rendah membuat BWR melonjak drastis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit terpadu: (1) selesaikan kompresor ($1 \to 2a$); (2) hitung $q_H$ ($2a \to 3$); (3) selesaikan turbin ($3 \to 4a$); (4) hitung $\eta_{\text{th}}$, BWR, dan $\dot{S}_{\text{gen}}$ masing-masing komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siklus turbin gas ideal memiliki $w_T = 600$ kJ/kg, $w_C = 240$ kJ/kg, $q_H = 900$ kJ/kg ($\text{BWR} = 0{,}40, \eta_{\text{th}} = 40\%$). Jika $\eta_T = 0{,}85$ dan $\eta_C = 0{,}80$, maka $w_{T,a} = 510$ kJ/kg, $w_{C,a} = 300$ kJ/kg, dan $q_{H,a}$ turun sedikit menjadi $840$ kJ/kg; hasilnya $\text{BWR} = 0{,}59$ dan $\eta_{\text{th}}$ jatuh menjadi $210/840 = 25\%$. Latihan: Hitung persentase penurunan kerja bersih dari contoh tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan studi penuh siklus Brayton regeneratif/reheat (dibahas khusus di Buku 68).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17A-17D. Menghantar ke optimasi desain termal Bab 18. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 7 §7-11; Moran dkk. (2018), Ch. 6 §6.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penurunan kecil $q_H$ akibat suhu keluar kompresor aktual $T_{2a}$ lebih tinggi dari $T_{2s}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pembangkitan Entropi dalam Desain Termal dan Batas Kesetimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membawa prinsip pembangkitan entropi keluar dari analisis pasif menuju alat desain aktif (Entropy Generation Minimization / EGM menurut Bejan) serta memperkenalkan batas efisiensi daya maksimum waktu terbatas.</p>
  <details>
  <summary><h3>A. Konsep Entropy Generation Minimization (EGM) Bejan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metodologi optimasi termodinamika sistem berukuran terbatas dan waktu terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan empat pilar metode EGM dan membedakannya dari analisis eksergi pasif semata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan analisis termodinamika murni versus penggabungan dengan perpindahan kalor dan fluida</li>
    <li>Bilangan pembangkitan entropi $N_s = \dot{S}_{\text{gen}} / \dot{S}_{\text{gen,acuan}}$</li>
    <li>Mengapa desain optimal selalu menyeimbangkan dua sumber irreversibilitas yang bersaing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi objektif EGM: minimalkan $\dot{S}_{\text{gen}} = \dot{S}_{\text{gen,termal}} + \dot{S}_{\text{gen,gesekan}}$ terhadap parameter geometri bebas (seperti diameter pipa $D$ atau luas sirip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah EGM: (1) bangun model $\dot{S}_{\text{gen}}$ sebagai fungsi eksplisit parameter desain $x$; (2) pisahkan suku rugi perpindahan kalor dan suku rugi gesekan aliran; (3) turunkan $d\dot{S}_{\text{gen}}/dx = 0$ untuk memperoleh $x_{\text{opt}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pipa aliran panas berdiameter $D$ untuk $\dot{m}$ dan beban kalor tetap, memperbesar $D$ menurunkan gesekan fluida ($\Delta P$) tetapi memperburuk konveksi ($\Delta T$), sehingga terdapat diameter optimum $D_{\text{opt}}$ yang meminimalkan $\dot{S}_{\text{gen}}$ total. Latihan: Sebutkan pasangan dua irreversibilitas bersaing pada penukar kalor bersirip.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus korelasi Nusselt/Reynolds detail (milik Perpindahan Kalor) maupun nilai moneter eksergoekonomi (Buku 70).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16 dan Bab 17. Memperluas cakrawala aplikasi Hukum II pada riset termal modern. Sumber: Bejan (1996), Ch. 1 & Ch. 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengecilan $\Delta T$ atau $\Delta P$ secara terpisah selalu menghasilkan desain optimal total.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Bejan (Be) dan Distribusi Irreversibilitas Termal vs Fluida</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan dominasi sumber kerugian menggunakan bilangan tak berdimensi Bejan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{Be} = \dot{S}_{\text{gen},\Delta T} / (\dot{S}_{\text{gen},\Delta T} + \dot{S}_{\text{gen},\Delta P})$ untuk memprioritaskan perbaikan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan Bejan ($0 \le \text{Be} \le 1$)</li>
    <li>Interpretasi $\text{Be} \to 1$ (dominasi perpindahan kalor) dan $\text{Be} \to 0$ (dominasi gesekan fluida)</li>
    <li>Kapan modifikasi permukaan atau fluida kerja menjadi efektif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Be} = \frac{\dot{S}_{\text{gen},\Delta T}}{\dot{S}_{\text{gen},\Delta T} + \dot{S}_{\text{gen},\Delta P}} = \frac{1}{1 + \Phi}$, dengan $\Phi = \dot{S}_{\text{gen},\Delta P} / \dot{S}_{\text{gen},\Delta T}$ (rasio irreversibilitas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) hitung kontribusi $\dot{S}_{\text{gen},\Delta T}$ dan $\dot{S}_{\text{gen},\Delta P}$; (2) hitung nilai $\text{Be}$; (3) bila $\text{Be} > 0{,}5$, fokuskan perbaikan pada pengurangan $\Delta T$; bila $\text{Be} < 0{,}5$, fokuskan pada penurunan rugi tekanan $\Delta P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu saluran pendingin elektronik memiliki $\dot{S}_{\text{gen},\Delta T} = 0{,}018$ W/K dan $\dot{S}_{\text{gen},\Delta P} = 0{,}002$ W/K, sehingga $\text{Be} = 0{,}018/0{,}020 = 0{,}90$. Strategi terbaik adalah menambah luas permukaan atau meningkatkan turbulensi lokal meskipun $\Delta P$ naik sedikit. Latihan: Tentukan nilai $\text{Be}$ jika $\Phi = 4$ dan berikan rekomendasi desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis satu saluran/komponen termal; simulasi CFD 3D berada di luar cakupan Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18A. Memberi metrik keputusan konkret bagi perancang penukar kalor. Sumber: Bejan (1996), Ch. 2 & Ch. 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah sirip berapat-rapat pada alat yang memiliki $\text{Be} = 0{,}10$ sehingga rugi tekanan memburuk tajam.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Mesin Endoreversibel pada Daya Keluaran Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Memahami kesenjangan antara efisiensi Carnot (daya nol) dan efisiensi pembangkit daya nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas batas Curzon-Ahlborn $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$ sebagai akibat perpindahan kalor waktu terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mesin Carnot sejati memiliki daya $\dot{W} \to 0$ (waktu siklus tak hingga)</li>
    <li>Model endoreversibel: inti Carnot reversibel terhubung lewat hambatan termal ke $T_H$ dan $T_L$</li>
    <li>Perbandingan $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$ terhadap data efisiensi pembangkit nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daya keluaran maksimum: $\eta_{\text{CA}} = 1 - \sqrt{\frac{T_L}{T_H}} < 1 - \frac{T_L}{T_H} = \eta_{\text{Carnot}}$ (suhu $T_H, T_L$ dalam K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan: (1) hitung $\eta_{\text{Carnot}}$; (2) hitung $\eta_{\text{CA}}$; (3) bandingkan dengan efisiensi pembangkit aktual di rentang suhu sumber-lingkungan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembangkit bekerja antara gas bakar $T_H = 850$ K dan pendingin $T_L = 300$ K memiliki $\eta_{\text{Carnot}} = 1 - 300/850 = 64{,}7\%$, sedangkan batas daya maksimum endoreversibelnya $\eta_{\text{CA}} = 1 - \sqrt{300/850} = 40{,}6\%$ (jauh lebih dekat dengan efisiensi PLTU nyata sekitar $36$-$42\%$). Latihan: Hitung $\eta_{\text{Carnot}}$ dan $\eta_{\text{CA}}$ untuk turbin gas dengan $T_H = 1400$ K dan $T_L = 300$ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan model ideal satu parameter; bukan batas universal ketat karena mesin nyata tetap bisa melampaui $\eta_{\text{CA}}$ bila dirancang tidak pada titik daya maksimum.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7 dan Bab 5. Menjelaskan mengapa insinyur tidak pernah mengejar $\eta_{\text{Carnot}}$ murni pada daya penuh. Sumber: Bejan (1996), Ch. 8 (Power Plants).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\eta_{\text{CA}}$ sebagai pengganti hukum alam $\eta_{\text{Carnot}}$, padahal hanya hasil optimasi model endoreversibel.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Batas Cakupan Menuju Analisis Eksergi (Buku 70)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan secara eksplisit pembangkitan entropi $\dot{S}_{\text{gen}}$ dengan konsep kerja hilang untuk transisi ke Buku 70.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan relasi Gouy-Stodola secara singkat sebagai penutup tanpa mengambil alih materi Buku 70.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi $S_{\text{gen}}$ sebagai ukuran kualitatif dan kuantitatif ketidakefisienan</li>
    <li>Pengantar satu kalimat teorema Gouy-Stodola: $\dot{X}_{\text{hancur}} = T_0 \dot{S}_{\text{gen}}$</li>
    <li>Peta sambungan materi ke Buku 63 (properti/Maxwell), Buku 66-68 (siklus), dan Buku 70 (eksergi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja hilang / eksergi hancur (pengantar): $\dot{I} = \dot{X}_{\text{hancur}} = T_0 \dot{S}_{\text{gen}}$ (kW), dengan $T_0$ suhu lingkungan referensi (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah transisi buku: (1) pastikan pembaca menguasai perhitungan $\dot{S}_{\text{gen}}$ di seluruh perangkat dasar; (2) tunjukkan bahwa pengalian dengan $T_0$ mengonversi kW/K menjadi daya hilang kW; (3) arahkan pembaca ke Buku 70 untuk analisis eksergi menyeluruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor dengan $\dot{S}_{\text{gen}} = 0{,}25$ kW/K di lingkungan $T_0 = 300$ K kehilangan potensi kerja sebesar $300 \times 0{,}25 = 75$ kW akibat irreversibilitas. Latihan: Susun tabel pemetaan singkat mengenai tiga hal yang diselesaikan Buku 62 dan tiga hal yang dilanjutkan di Buku 70.</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK menurunkan persamaan keseimbangan eksergi aliran, eksergi kimia, maupun efisiensi Hukum II lengkap (seluruhnya milik Buku 70).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16-17. Menegaskan batas antar buku di dalam rumpun Termodinamika Teknik. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 8 §8-2 (pengantar transisi); Moran dkk. (2018), Ch. 7 §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan perhitungan eksergi kimia bahan bakar dan analisis termoeconomics ke dalam buku entropi dasar.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mandiri Hukum II untuk Soal dan Proyek Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan protokol baku akhir agar insinyur terhindar dari kesalahan klasik Hukum II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa tujuh langkah dari penetapan batas sistem hingga uji kelayakan $S_{\text{gen}} \ge 0$ pada studi kasus utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi satuan SI dan suhu mutlak Kelvin di semua rumus rasio/logaritma</li>
    <li>Ketetapan batas sistem dan identitas jenis fluida (zat murni, tak-mampat, gas ideal)</li>
    <li>Uji konsistensi neraca massa, Hukum I, dan tanda $S_{\text{gen}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar cek 7 butir: (1) Batas & skema, (2) Asumsi model, (3) Suhu dalam K, (4) Konvensi tanda $Q, W$, (5) Nilai properti sumber tunggal, (6) Neraca Hukum I, (7) Uji $S_{\text{gen}} \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit akhir: (1) jalankan tujuh butir secara berurutan pada hasil perhitungan proyek atau tugas; (2) dokumentasikan asumsi yang dipakai; (3) jika $S_{\text{gen}} < 0$, berhenti dan periksa ulang butir 1 hingga 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit singkat pada rancangan kompresor udara kecil ($\dot{m} = 0{,}5$ kg/s, $T_1 = 27^\circ\text{C} \to T_2 = 240^\circ\text{C}$, $P_1 = 100 \to P_2 = 600$ kPa) memverifikasi $T$ dalam K ($300{,}15$ dan $513{,}15$ K), $c_p = 1{,}005$, $R = 0{,}287$, dan $\dot{S}_{\text{gen}} = 0{,}5(0{,}5389 - 0{,}5142) = +0{,}0124$ kW/K $> 0$ (sah secara fisis). Latihan: Terapkan 7 butir periksa untuk memverifikasi proposal turbin gas komersial yang diberikan brosur produsen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kode pengujian resmi ASME PTC untuk penerimaan pembangkit listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Seluruh Bab 1-18. Menutup buku dengan panduan praktis siap pakai di bangku kuliah maupun industri. Sumber: Çengel, Boles, & Kanoğlu (2019), Ch. 6-7; Moran dkk. (2018), Ch. 5-6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi tanda akhir $S_{\text{gen}}$ sebelum menyerahkan laporan desain termal.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bejan, A. (1996). <em>Entropy Generation Minimization: The Method of Thermodynamic Optimization of Finite-Size Systems and Finite-Time Processes</em>. Boca Raton, FL: CRC Press. ISBN 0-8493-9651-4.</li>
  <li>Borgnakke, C., &amp; Sonntag, R. E. (2020). <em>Fundamentals of Thermodynamics</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-72365-3.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed.). New York, NY: McGraw-Hill Education. ISBN 978-1-259-82267-4.</li>
  <li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (9th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-39138-8.</li>
</ul>
