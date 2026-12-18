<h1>Anuitas Bertumbuh, Anuitas Variabel, dan Perpetuitas</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> anuitas bertumbuh dan variabel — peningkatan aritmetika serta geometrika, anuitas menurun, tingkat bunga berubah, anuitas bertangga, dan perpetuitas (anuitas kekal) termasuk model Gordon; anuitas level menjadi milik Buku 06, penurunan formula perpetuitas melalui limit formal kalkulus berada di cabang Calculus, dan arus kas tak berpola menjadi milik Buku 09.</p>

<p><strong>Pustaka Rujukan Utama:</strong> <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017), <em>Mathematics of Investment and Credit</em> (7th ed.)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019), <em>Mathematical Interest Theory</em> (3rd ed.)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022), <em>Principles of Managerial Finance</em> (16th ed.)</a>.</p>

<details>
<summary><h2>Bab 1: Gagasan Anuitas Bertumbuh dan Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membedakan arus kas seragam (level) dari arus kas yang berubah menurut pola aritmetika maupun geometrika, sekaligus menegaskan batas cakupan Buku 08 terhadap anuitas level (Buku 06). Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Pengertian pembayaran periodik berubah dari waktu ke waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan barisan pembayaran periodik tidak seragam dari anuitas level konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus kas periodik R_t bergantung pada indeks periode t = 1, 2, ..., n.</li>
    <li>Motivasi nyata: gaji tahunan, dividen perusahaan, biaya perawatan mesin.</li>
    <li>Pembedaan antara pola perubahan tetap nominal dan tetap persentase.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anuitas variabel adalah rangkaian arus kas pada interval tetap dengan besar pembayaran R_t yang tidak konstan sepanjang n periode (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap nilai R_t pada garis waktu t = 1 hingga t = n sebelum memilih rumus ringkas.</p>
  <ul>
    <li>Identifikasi apakah selisih R_t - R_{t-1} konstan (aritmetika).</li>
    <li>Identifikasi apakah rasio R_t / R_{t-1} konstan (geometrika).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan [100, 120, 140, 160] memiliki selisih konstan +20 (aritmetika), sedangkan [100, 105, 110,25, 115,76] memiliki rasio konstan 1,05 (geometrika 5%).</p>
  <ul>
    <li>Latihan: klasifikasikan barisan pembayaran [200, 220, 242, 266,2] (geometrika g = 10%).</li>
    <li>Latihan: klasifikasikan [500, 450, 400, 350] (aritmetika menurun q = -50).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan struktur pola pembayaran; anuitas level konstan tetap menjadi milik Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengelompokan rumus pada Bab 2 hingga Bab 9. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Indeks waktu dan posisi arus kas (akhir vs awal periode)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan konvensi waktu t = 1 (anuitas biasa/immediate) dibanding t = 0 (anuitas jatuh tempo/due) untuk pembayaran bertumbuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anuitas biasa: pembayaran pertama R_1 jatuh di t = 1.</li>
    <li>Anuitas jatuh tempo: pembayaran pertama R_1 jatuh di t = 0.</li>
    <li>Hubungan faktor konversi: PV_due = (1 + i) · PV_ord.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tingkat bunga efektif per periode i, faktor diskonto v = 1/(1 + i) memindahkan setiap arus kas R_t mundur satu periode (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis indeks t tepat di bawah tiap nilai R_t pada garis waktu agar pangkat faktor diskonto tidak meleset satu periode.</p>
  <ul>
    <li>Tentukan tanggal evaluasi fokus (t = 0 atau t = n).</li>
    <li>Cocokkan jumlah faktor v antara R_1 dan tanggal evaluasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran awal Rp1.000 tumbuh 4% selama 5 tahun pada i = 10%. Jika dibayar akhir tahun (ordinary), PV = 4.075,90; jika dibayar awal tahun (due), PV = 4.483,49.</p>
  <ul>
    <li>Latihan: hitung rasio PV_due / PV_ord pada i = 8% (1,08).</li>
    <li>Latihan: tentukan nilai t pembayaran terakhir anuitas due 5 periode (t = 4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsistensi posisi waktu; anuitas ditunda dibahas pada bab khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai di seluruh penurunan nilai sekarang (Bab 2) dan nilai akhir (Bab 3). Sumber: Vaaler dkk. (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering adalah membiarkan pangkat (1+g) ikut masuk saat mengonversi dari ordinary ke due; cukup kalikan total PV dengan (1+i).</p>

  </details>

  <details>
  <summary><h3>C. Hubungan pertumbuhan nominal, inflasi, dan daya beli riil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan tingkat pertumbuhan pembayaran g dengan tingkat inflasi π agar nilai kas terukur dalam daya beli nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat bunga nominal i vs tingkat bunga riil r_riil.</li>
    <li>Persamaan Fisher: 1 + i = (1 + r_riil)(1 + π).</li>
    <li>Arus kas yang tumbuh tepat sebesar inflasi (g = π) ekuivalen dengan anuitas level pada bunga riil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika R_t = R_1 (1 + π)^{t-1} didiskontokan pada i, maka (1 + π)/(1 + i) = 1/(1 + r_riil) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan Fisher untuk mengubah soal penyesuaian inflasi menjadi masalah anuitas sederhana.</p>
  <ul>
    <li>Hitung r_riil = (1 + i)/(1 + π) - 1.</li>
    <li>Hitung nilai sekarang memakai bunga riil r_riil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: i = 10,25% dan inflasi π = 5% memberi (1,1025)/(1,05) - 1 = 0,05 = 5,00% bunga riil eksak (bukan sekadar selisih kasar 5,25%).</p>
  <ul>
    <li>Latihan: hitung bunga riil eksak saat i = 8,12% dan π = 4% (3,96%).</li>
    <li>Latihan: jelaskan kapan pendekatan r_riil ≈ i - π cukup akurat (saat keduanya kecil).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis inflasi dibatasi sebagai aplikasi langsung anuitas bertumbuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Buku 08 dengan konsep tingkat bunga efektif di Buku 01–05. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Pola garis waktu untuk aritmetika, geometrika, dan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembacaan diagram garis waktu tiga tipe arus kas sebelum menulis rumus penjumlahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe aritmetika: R_t = P + (t - 1)Q.</li>
    <li>Tipe geometrika: R_t = R_1 (1 + g)^{t-1}.</li>
    <li>Tipe campuran/bertangga: konstan beberapa tahun lalu melompat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap arus kas diskret hingga periode ke-n dapat dinyatakan secara eksak melalui penjumlahan PV = Σ_{t=1}^n R_t (1 + i)^{-t} (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gambarkan minimal tiga periode awal (t = 1, 2, 3) dan periode akhir (t = n) pada garis waktu.</p>
  <ul>
    <li>Catat nilai R_1, R_2, R_3.</li>
    <li>Pilih rumus tertutup hanya bila pola R_t berlaku tanpa jeda sepanjang 1..n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pola [100, 100, 100, 150, 150] tidak boleh langsung memakai satu rumus geometrika; pecah menjadi dua anuitas level terpisah.</p>
  <ul>
    <li>Latihan: tulis rumus umum R_t untuk [200, 250, 300, 350] (R_t = 200 + 50(t-1)).</li>
    <li>Latihan: tulis rumus umum R_t untuk [200, 220, 242] (R_t = 200(1,1)^{t-1}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada pengenalan visual pola garis waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dekomposisi arus kas kompleks di Bab 6. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Notasi aktuaria dasar: (Ia)_n, (Da)_n, dan v^t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal simbol baku internasional untuk anuitas meningkat dan menurun aritmetika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(Ia)_n: nilai sekarang pembayaran 1, 2, ..., n di t = 1..n.</li>
    <li>(Da)_n: nilai sekarang pembayaran n, n-1, ..., 1 di t = 1..n.</li>
    <li>Identitas simetri: (Ia)_n + (Da)_n = (n + 1) · a_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi standar aktuaria mendefinisikan (Ia)_n = (ä_n - n v^n) / i dan (Da)_n = (n - a_n) / i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami arti tiap indeks simbol agar tidak tertukar antara anuitas biasa dan jatuh tempo.</p>
  <ul>
    <li>Gunakan a_n untuk pembayaran akhir periode.</li>
    <li>Gunakan ä_n = (1+i)a_n untuk pembayaran awal periode.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cek simetri untuk i = 6%, n = 5: a_5 = 4,21, jumlah (n+1)a_5 = 25,27.</p>
  <ul>
    <li>Latihan: tulis pembayaran periode ke-3 pada (Ia)_5 (3 satuan).</li>
    <li>Latihan: tulis pembayaran periode ke-3 pada (Da)_5 (3 satuan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengenalan simbol; penurunan lengkap disajikan pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa seragam di seluruh Bab 8 hingga Bab 18. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan batas cakupan terhadap Buku 06 dan kalkulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan batas jelas bahwa penurunan limit perpetuitas memakai kalkulus menjadi milik cabang Calculus, sedangkan buku ini fokus pada pemakaian keuangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anuitas level seragam: Buku 06.</li>
    <li>Anuitas bertumbuh, variabel, perpetuitas: Buku 08.</li>
    <li>Arus kas umum tak berpola dan persamaan nilai: Buku 09.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas disiplin memastikan setiap rumus buku ini siap pakai dalam valuasi aset, pensiun, dan pinjaman bertumbuh (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah arus kas berpola teratur (Buku 08) atau acak sepenuhnya (Buku 09).</p>
  <ul>
    <li>Jika R_t konstan → Buku 06.</li>
    <li>Jika R_t berpola aritmetika/geometrika/kekal → Buku 08.</li>
    <li>Jika R_t tidak berpola → Buku 09.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemetaan: dividen tumbuh 5% selamanya → perpetuitas bertumbuh (Buku 08); proyek dengan kas masuk [−500, 120, 310, 90, 420] → arus kas umum (Buku 09).</p>
  <ul>
    <li>Latihan: arahkan cicilan rumah tetap Rp5 juta/bulan ke buku yang tepat (Buku 06).</li>
    <li>Latihan: arahkan sewa naik Rp2 juta setiap tahun ke buku yang tepat (Buku 08).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kebersihan struktur seri Matematika Keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan langsung masuk penurunan nilai sekarang pada Bab 2. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Nilai Sekarang Anuitas Bertumbuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan rumus nilai sekarang (PV) anuitas bertumbuh geometrika baik untuk kasus umum i ≠ g maupun kasus khusus i = g. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Penurunan deret geometri nilai sekarang anuitas bertumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup PV anuitas geometrika dari jumlah deret geometri hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV = R_1/(1+i) + R_1(1+g)/(1+i)^2 + ... + R_1(1+g)^{n-1}/(1+i)^n.</li>
    <li>Rasio deret q = (1+g)/(1+i).</li>
    <li>Penyederhanaan penyebut 1 - q = (i - g)/(1+i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku: PV = R_1 · [1 - ((1+g)/(1+i))^n] / (i - g) untuk i ≠ g (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik R_1/(1+i) keluar sebagai suku pertama deret, lalu terapkan rumus jumlah n suku deret geometri.</p>
  <ul>
    <li>Substitusikan a = R_1/(1+i) dan q = (1+g)/(1+i).</li>
    <li>Sederhanakan pembilang dan penyebut hingga bersih dari pecahan bertingkat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 1.000, i = 10%, g = 4%, n = 5 memberi q = 1,04/1,10 = 0,945455, q^5 = 0,755346, sehingga PV = 1.000 × (1 - 0,755346) / 0,06 = 4.075,90.</p>
  <ul>
    <li>Latihan: cek langsung penjumlahan 5 suku terdiskonto secara manual dan bandingkan terhadap 4.075,90.</li>
    <li>Latihan: sebutkan suku ke-3 yang didiskontokan (1.000×1,04^2 / 1,10^3).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus biasa i ≠ g; kasus i = g ditangani di Subbab 2B.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk proyeksi nilai akhir di Bab 3. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Kasus khusus saat tingkat bunga sama dengan pertumbuhan (i = g)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani singularitas pembagian nol (0/0) ketika i = g dengan menjumlahkan n suku bernilai sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika i = g, setiap suku bernilai tepat R_1/(1+i).</li>
    <li>Tidak ada pembagian dengan nol karena rasio q = 1.</li>
    <li>Rumus sederhana: PV = n · R_1 / (1 + i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat i = g, deret PV menjadi n suku konstan yang identik sehingga PV = n · R_1 / (1 + i) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah i == g terlebih dahulu sebelum memasukkan angka ke penyebut (i - g).</p>
  <ul>
    <li>Bandingkan i dan g sampai desimal penuh.</li>
    <li>Jika sama persis, gunakan PV = n·R_1 / (1+i).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 1.000, i = 5%, g = 5%, n = 6 memberi PV = 6 × 1.000 / 1,05 = 5.714,29.</p>
  <ul>
    <li>Latihan: hitung PV untuk R_1 = 2.000, i = g = 8%, n = 4 (7.407,41).</li>
    <li>Latihan: jelaskan mengapa tiap suku bernilai sama saat i = g (pertumbuhan saling meniadakan diskonto).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menangani tepat satu kasus batas i = g.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat pembagian nol pada perhitungan otomatis maupun manual. Sumber: Broverman (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan pernah memaksakan rumus (i - g) saat i = g; langsung beralih ke n·R_1/(1+i).</p>

  </details>

  <details>
  <summary><h3>C. Kasus pertumbuhan melampaui diskonto (g &gt; i)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa rumus tetap sah dipakai ketika g &gt; i karena pembilang dan penyebut sama-sama negatif sehingga hasil tetap positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio q = (1+g)/(1+i) &gt; 1.</li>
    <li>Pembilang 1 - q^n &lt; 0 dan penyebut i - g &lt; 0.</li>
    <li>Nilai sekarang bernilai positif dan lebih besar dari n·R_1/(1+i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk anuitas berjangka hingga (n &lt; ∞), kondisi g &gt; i tetap menghasilkan PV bernilai positif dan hingga (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alternatif bebas tanda negatif: tulis PV = R_1 · [((1+g)/(1+i))^n - 1] / (g - i).</p>
  <ul>
    <li>Cek apakah g &gt; i.</li>
    <li>Balik urutan pengurangan di pembilang dan penyebut agar keduanya positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 1.000, i = 5%, g = 10%, n = 4 memberi PV = 1.000 × [(1,10/1,05)^4 - 1] / 0,05 = 4.090,37.</p>
  <ul>
    <li>Latihan: hitung PV untuk R_1 = 500, i = 4%, g = 8%, n = 3 (1.498,49).</li>
    <li>Latihan: jelaskan perbedaan kasus g &gt; i pada jangka hingga vs perpetuitas (pada perpetuitas nilai menjadi tak hingga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada jangka waktu hingga n &lt; ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kontras tajam terhadap syarat konvergensi perpetuitas di Bab 5. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Anuitas bertumbuh jatuh tempo (pembayaran awal periode)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan PV anuitas bertumbuh ketika arus kas pertama jatuh tepat pada t = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV_due = (1 + i) · PV_ord.</li>
    <li>Suku pertama R_1 tidak didiskontokan sama sekali.</li>
    <li>Berlaku untuk seluruh hubungan i &gt; g, i = g, maupun g &gt; i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap pembayaran maju satu periode lebih awal, nilai sekarangnya meningkat sebesar faktor (1 + i) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV_ord terlebih dahulu lalu kalikan hasilnya dengan (1 + i).</p>
  <ul>
    <li>Pastikan R_1 jatuh pada t = 0.</li>
    <li>Kalikan PV_ord × (1 + i) sekali saja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 1.000, i = 10%, g = 4%, n = 5 memiliki PV_ord = 4.075,90, maka PV_due = 4.483,49.</p>
  <ul>
    <li>Latihan: hitung PV_due saat R_1 = 1.000, i = g = 5%, n = 6 (hasil: tepat 6.000,00!).</li>
    <li>Latihan: verifikasi alasan PV_due saat i = g tepat sama dengan n·R_1.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan posisi awal vs akhir periode.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada kasus sewa tahunan yang dibayar di muka. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan bertahap dan uji sensitivitas g</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat seberapa sensitif PV terhadap perubahan kecil tingkat pertumbuhan g sebesar 1–2 persen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan g = 0% (anuitas level), g = 2%, g = 4%, dan g = 6% pada i = 10%, n = 5.</li>
    <li>Makin tinggi g, makin besar porsi nilai dari pembayaran tahun-tahun akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PV anuitas bertumbuh merupakan fungsi naik ketat terhadap tingkat pertumbuhan g untuk setiap R_1 &gt; 0 dan n ≥ 2 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan R_1, i, dan n tetap, lalu variasikan g untuk membentuk tabel sensitivitas ringkas.</p>
  <ul>
    <li>g = 0%: 3.790,79</li>
    <li>g = 4%: 4.075,90</li>
    <li>g = 6%: 4.226,68</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan g dari 0% ke 4% menaikkan PV dari 3.790,79 ke 4.075,90 (naik sekitar 7,6%).</p>
  <ul>
    <li>Latihan: hitung persentase kenaikan PV saat g naik dari 4% ke 6%.</li>
    <li>Latihan: jelaskan mengapa sensitivitas terhadap g makin tajam pada tenor n lebih panjang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas numerik diskret sederhana tanpa turunan parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menuju perhitungan nilai akhir (FV) pada Bab 3. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Nilai Akhir Anuitas Bertumbuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan nilai anuitas bertumbuh ke tanggal jatuh tempo t = n untuk perencanaan dana pensiun, dana pendidikan, dan tabungan berkala naik. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Penurunan FV dari PV melalui faktor pemajemukan (1+i)^n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan rumus FV anuitas bertumbuh langsung dengan mengalikan PV dengan (1 + i)^n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FV = PV · (1 + i)^n.</li>
    <li>Bentuk tertutup: FV = R_1 · [(1+i)^n - (1+g)^n] / (i - g).</li>
    <li>Untuk kasus i = g: FV = n · R_1 · (1 + i)^{n-1}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akumulasi nilai akhir di t = n dari anuitas bertumbuh biasa dirumuskan FV = R_1 · [(1+i)^n - (1+g)^n] / (i - g) untuk i ≠ g (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan rumus PV dengan (1+i)^n lalu distribusikan ke dalam tanda kurung.</p>
  <ul>
    <li>Cek apakah i ≠ g.</li>
    <li>Evaluasi (1+i)^n dan (1+g)^n secara presisi sebelum mengurangkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 1.000, i = 10%, g = 4%, n = 5 memberi FV = 1.000 × (1,10^5 - 1,04^5) / 0,06 = 6.564,28.</p>
  <ul>
    <li>Latihan: verifikasi FV = PV × 1,10^5 menggunakan PV = 4.075,90.</li>
    <li>Latihan: hitung FV saat i = g = 5%, R_1 = 1.000, n = 6 (7.657,69).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada setoran akhir periode (ordinary).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 untuk aplikasi akumulasi tabungan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Menentukan setoran pertama R_1 untuk target dana akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik rumus FV untuk menemukan setoran tahun pertama R_1 ketika target dana masa depan sudah ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_1 = FV_target · (i - g) / [(1+i)^n - (1+g)^n].</li>
    <li>Strategi praktis menaikkan setoran mengikuti proyeksi kenaikan gaji.</li>
    <li>Perbandingan beban R_1 terhadap setoran level konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menaikkan setoran sebesar g tiap periode, beban setoran awal R_1 jauh lebih ringan dibanding anuitas level untuk target FV yang sama (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor akumulasi FV untuk R_1 = 1 terlebih dahulu, lalu bagi target FV dengan faktor tersebut.</p>
  <ul>
    <li>Hitung faktor F_g = [(1+i)^n - (1+g)^n]/(i - g).</li>
    <li>Hitung R_1 = FV_target / F_g.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target FV = 100.000 dalam 5 tahun pada i = 10%, g = 4%. Karena faktor per 1.000 adalah 6.564,28, maka R_1 = 100.000 / 6,56 = 15.233,95.</p>
  <ul>
    <li>Latihan: hitung setoran tahun ke-5 dari R_1 tersebut.</li>
    <li>Latihan: bandingkan dengan setoran level konstan untuk target sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan pajak atas bunga tabungan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam soal cerita dana pendidikan Bab 15. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Nilai akhir anuitas bertumbuh jatuh tempo (setoran awal periode)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan rumus FV ketika setoran pertama dilakukan di t = 0 sehingga seluruh dana berbunga satu periode ekstra.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FV_due = FV_ord · (1 + i).</li>
    <li>Cocok untuk tabungan otomatis awal bulan/tahun.</li>
    <li>Selisih bunga tambahan = i · FV_ord.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setoran awal periode menghasilkan nilai akumulasi akhir sebesar (1 + i) kali setoran akhir periode (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu langkah perkalian dengan (1 + i) setelah menghitung FV_ord.</p>
  <ul>
    <li>Pastikan setoran terakhir terjadi di t = n - 1 dan evaluasi di t = n.</li>
    <li>Kalikan FV_ord × (1 + i).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data Subbab 3A (FV_ord = 6.564,28), bila disetor di awal tahun diperoleh FV_due = 7.220,71.</p>
  <ul>
    <li>Latihan: hitung selisih rupiah antara setoran awal dan akhir tahun (656,43).</li>
    <li>Latihan: hitung FV_due untuk i = g = 5%, R_1 = 1.000, n = 6 (8.040,57).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada satu kali pergeseran periode.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada tabel perbandingan skenario tabungan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Tabel akumulasi saldo tahun demi tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rumus tertutup FV dengan menyusun tabel saldo berjalan dari t = 1 hingga t = n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: t | Saldo Awal | Bunga | Setoran R_t | Saldo Akhir.</li>
    <li>Saldo akhir tahun ke-n harus tepat sama dengan rumus FV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekonsiliasi saldo akhir lewat tabel rekursif membuktikan rumus tertutup bebas dari galat pangkat maupun pembulatan dini (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bunga dari saldo akhir tahun sebelumnya lalu tambahkan setoran R_t tahun berjalan.</p>
  <ul>
    <li>Tahun 1: saldo awal 0, bunga 0, setoran R_1.</li>
    <li>Tahun t: saldo akhir = saldo_{t-1}(1+i) + R_1(1+g)^{t-1}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ringkas (R_1=1.000, i=10%, g=4%): t=1 → 1.000,00; t=2 → 1.100 + 1.040 = 2.140,00; t=3 → 2.354 + 1.081,60 = 3.435,60.</p>
  <ul>
    <li>Latihan: lanjutkan baris t = 4 dan t = 5 (saldo t = 5 tepat 6.564,28).</li>
    <li>Latihan: hitung total bunga yang diperoleh selama 5 tahun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format tabel verifikasi hingga tenor pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian sebelum masuk kajian perpetuitas di Bab 4. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Total setoran kumulatif dibanding total bunga diperoleh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan komponen setoran murni dari komponen bunga majemuk pada nilai akhir FV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total setoran = R_1 [(1+g)^n - 1] / g (untuk g ≠ 0).</li>
    <li>Total bunga = FV - Total setoran.</li>
    <li>Makin panjang n, makin dominan porsi bunga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan pertumbuhan setoran g &gt; 0, total uang masuk sendiri merupakan jumlah deret geometri ber-rasio (1 + g) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total pokok yang disetor secara terpisah lalu kurangkan dari nilai akhir FV.</p>
  <ul>
    <li>Hitung Σ R_t.</li>
    <li>Kurangkan dari FV untuk memperoleh bunga bersih.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (R_1=1.000, g=4%, n=5): total setoran = 1.000 × (1,04^5 - 1) / 0,04 = 5.416,32. Dengan FV = 6.564,28, total bunga = 1.147,96.</p>
  <ul>
    <li>Latihan: hitung persentase bunga terhadap FV pada contoh di atas.</li>
    <li>Latihan: jelaskan efek bila g dinaikkan ke 8%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dekomposisi pokok vs bunga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka konsep arus kas kekal di Bab 4. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Perpetuitas Tetap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas anuitas kekal (perpetuitas) dengan pembayaran konstan R tanpa batas waktu—seperti saham preferen atau dana abadi (endowment)—dan membuktikan mengapa nilai sekarangnya tetap hingga. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Definisi perpetuitas dan rumus PV = R / i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami arti pembayaran selamanya dan menerapkan rumus klasik nilai sekarang perpetuitas tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tenor tak hingga (n → ∞).</li>
    <li>Syarat konvergensi: tingkat diskonto efektif i &gt; 0.</li>
    <li>Rumus: PV = R / i (ordinary) dan PV_due = R / i + R = R(1+i)/i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tingkat bunga positif i &gt; 0, suku v^n = (1 + i)^{-n} menuju 0 saat n → ∞ sehingga PV = lim_{n→∞} R(1 - v^n)/i = R / i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan periode pembayaran R dan tingkat bunga efektif i sudah seragam sebelum membagi.</p>
  <ul>
    <li>Ubah i tahunan ke i bulanan bila R dibayar bulanan.</li>
    <li>Hitung PV = R / i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dana beasiswa abadi sebesar 1.000 per tahun pada i = 8% memerlukan modal awal PV = 1.000 / 0,08 = 12.500,00. Jika pembayaran pertama hari ini (due), PV_due = 13.500,00.</p>
  <ul>
    <li>Latihan: hitung harga saham preferen berdividen tetap Rp120/tahun pada imbal hasil 6% (Rp2.000).</li>
    <li>Latihan: jelaskan mengapa FV perpetuitas selalu tak hingga.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penurunan limit formal berbasis kalkulus dijelaskan di cabang Calculus; di sini dipakai sebagai rumus kerja keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus khusus g = 0 bagi perpetuitas bertumbuh di Bab 5. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan perpetuitas biasa dan perpetuitas jatuh tempo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara intuitif bahwa PV perpetuitas due tepat lebih besar sebesar satu pembayaran R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpetuitas ordinary: pembayaran di t = 1, 2, 3, ...</li>
    <li>Perpetuitas due: pembayaran di t = 0, 1, 2, ...</li>
    <li>PV_due = R + R/i = R/d (dengan d = i/(1+i)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah satu arus kas hari ini sebesar R di atas perpetuitas ordinary langsung memberi PV_due = R + PV_ord = R(1 + i)/i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan trik tambah R di depan agar lebih cepat dan bebas salah pembulatan.</p>
  <ul>
    <li>Hitung PV_ord = R/i.</li>
    <li>Tambahkan R satu kali.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = 1.000, i = 8%. PV_ord = 12.500,00. PV_due = 12.500,00 + 1.000,00 = 13.500,00 (cocok dengan 12.500 × 1,08).</p>
  <ul>
    <li>Latihan: verifikasi PV_due = R / d dengan d = 0,08/1,08.</li>
    <li>Latihan: tentukan dana abadi bulanan Rp5 juta jika dibayar awal bulan pada i = 0,5%/bulan (Rp1.005 juta).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas posisi awal vs akhir periode.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada soal dana abadi Bab 15. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Menghitung tingkat imbal hasil tersirat i = R / PV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik rumus perpetuitas untuk menemukan tingkat imbal hasil (yield) yang diberikan suatu instrumen kekal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: i = R / PV.</li>
    <li>Contoh klasik: dividend yield saham preferen.</li>
    <li>Hubungan terbalik antara harga pasar PV dan tingkat bunga i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika harga pasar perpetuitas adalah PV dan pembayaran tahunannya R, maka tingkat pengembalian efektifnya tepat i = R / PV (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi pembayaran tahunan dengan harga pasar saat ini.</p>
  <ul>
    <li>Pastikan PV tidak termasuk pembayaran yang baru saja jatuh tempo.</li>
    <li>Hitung i = R / PV dalam persen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saham preferen membayar dividen tetap 80/tahun diperdagangkan pada harga 1.000. Imbal hasil tersiratnya adalah i = 80 / 1.000 = 8,00%.</p>
  <ul>
    <li>Latihan: bila harga pasar naik ke 1.250, hitung imbal hasil baru (6,40%).</li>
    <li>Latihan: jelaskan mengapa harga perpetuitas turun saat suku bunga pasar naik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan fitur penarikan kembali (callable).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi risiko suku bunga obligasi/instrumen jangka panjang. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Perpetuitas ditunda (deferred perpetuity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai arus kas kekal yang baru mulai membayar beberapa tahun di masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika pembayaran pertama di t = m + 1, maka nilai di t = m adalah R/i.</li>
    <li>Nilai di t = 0 diperoleh dengan mendiskontokan mundur m periode: PV = (R/i)·(1+i)^{-m}.</li>
    <li>Peringatan umum: hati-hati selisih 1 antara waktu mulai bayar dan pangkat diskonto.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang perpetuitas yang ditunda m periode (arus kas pertama pada t = m + 1) adalah PV = (R / i) · v^m (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu nilai perpetuitas tepat 1 periode sebelum pembayaran pertama, lalu tarik mundur ke t = 0.</p>
  <ul>
    <li>Tentukan t_1 (tanggal bayar pertama).</li>
    <li>Set m = t_1 - 1, lalu kalikan (R/i) dengan (1+i)^{-m}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dana abadi 1.000/tahun dibayar mulai akhir tahun ke-4 (t = 4) pada i = 8%. Nilai di t = 3 adalah 12.500,00. Didiskontokan 3 periode ke t = 0: 12.500 / 1,08^3 = 9.922,90.</p>
  <ul>
    <li>Latihan: bila bayar pertama di t = 6 (m = 5), hitung PV di t = 0 pada i = 8% (8.507,29).</li>
    <li>Latihan: cek bahwa saat m = 0 rumus kembali ke R/i.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penundaan bulat m periode.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam kasus dana pensiun tertunda di Bab 15. Sumber: Broverman (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan klasik adalah memakai m = 4 alih-alih m = 3 ketika pembayaran pertama jatuh di t = 4; ingat perpetuitas ordinary selalu bernilai satu periode sebelum kas pertama.</p>

  </details>

  <details>
  <summary><h3>E. Pendekatan perpetuitas untuk anuitas sangat panjang (n besar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa dekat nilai anuitas berjangka panjang (mis. 50 atau 100 tahun) terhadap nilai perpetuitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat absolut: R/i - PV_n = (R/i)·v^n.</li>
    <li>Pada suku bunga tinggi, anuitas 50 tahun sudah hampir identik dengan perpetuitas.</li>
    <li>Berguna untuk taksiran cepat kelayakan nilai aset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa nilai dari seluruh pembayaran setelah tahun ke-n tepat sama dengan nilai sekarang perpetuitas tertunda (R/i)v^n (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor v^n untuk mengetahui persentase nilai perpetuitas yang sudah tertangkap dalam n tahun pertama.</p>
  <ul>
    <li>Hitung porsi tertangkap = 1 - v^n.</li>
    <li>Hitung sisa ekor = v^n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada i = 8%: setelah n = 30 tahun, v^{30} = 0,0994 (≈ 9,94% sisa). Setelah n = 50 tahun, v^{50} = 0,0213 (97,87% nilai perpetuitas sudah tertangkap!).</p>
  <ul>
    <li>Latihan: hitung sisa persen nilai perpetuitas setelah 20 tahun pada i = 10% (1,10^{-20} ≈ 14,86%).</li>
    <li>Latihan: bandingkan pada i = 2% (sisa jauh lebih besar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan taksiran cepat untuk n besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi pengantar ke perpetuitas bertumbuh di Bab 5. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perpetuitas Bertumbuh (Model Gordon)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas perpetuitas tetap menjadi perpetuitas bertumbuh pada laju konstan g—populer sebagai Gordon Growth Model dalam valuasi dividen. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Rumus PV = R_1 / (i - g) dan syarat wajib i &gt; g</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus perpetuitas bertumbuh serta memahami mengapa syarat ketat i &gt; g tidak boleh dilanggar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_1 = pembayaran pertama di t = 1 (sering ditulis D_1 = D_0(1+g)).</li>
    <li>Syarat konvergensi: i &gt; g agar (1+g)/(1+i) &lt; 1.</li>
    <li>Jika g ≥ i, deret divergen (nilai menjadi tak hingga).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Gordon menetapkan nilai sekarang perpetuitas bertumbuh sebagai PV = R_1 / (i - g) dengan syarat mutlak i &gt; g (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan apakah soal memberi pembayaran yang baru saja lewat (R_0) atau pembayaran tahun depan (R_1).</p>
  <ul>
    <li>Jika diketahui R_0, hitung dulu R_1 = R_0(1 + g).</li>
    <li>Periksa bahwa i &gt; g sebelum membagi R_1 / (i - g).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 1.000, i = 10%, g = 4% memberi PV = 1.000 / (0,10 - 0,04) = 16.666,67.</p>
  <ul>
    <li>Latihan: jika diketahui D_0 = 500, g = 5%, i = 10%, hitung PV (D_1 = 525 → PV = 10.500).</li>
    <li>Latihan: jelaskan mengapa i = 6%, g = 8% tidak boleh dimasukkan ke rumus R_1/(i-g) (menghasilkan angka negatif yang tak masuk akal!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pertumbuhan konstan satu tahap; model dua tahap dibahas di Subbab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi penilaian saham di cabang Pasar Modal. Sumber: Zutter &amp; Smart (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering di valuasi dividen ialah memakai D_0 langsung di pembilang tanpa mengalikannya dengan (1 + g) untuk memperoleh D_1.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung imbal hasil tersirat i = R_1/PV + g</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik model Gordon untuk memecahkan tingkat imbal hasil atau tingkat pertumbuhan tersirat g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>i = (R_1 / PV) + g = dividend yield + capital gain yield.</li>
    <li>g = i - (R_1 / PV).</li>
    <li>Memisahkan keuntungan dari kas berjalan vs kenaikan harga masa depan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada perpetuitas bertumbuh ekuilibrium, total imbal hasil terdiri atas imbal hasil arus kas (R_1/PV) ditambah laju pertumbuhan g (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan dua variabel diketahui untuk mengisolasi i atau g secara aljabar.</p>
  <ul>
    <li>Uji kembali apakah i hasil akhir lebih besar dari g.</li>
    <li>Interpretasikan kedua komponen imbal hasil secara terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aset berharga PV = 20.000 dengan proyeksi pembayaran pertama R_1 = 1.000 dan g = 4% memberi i = 1.000/20.000 + 0,04 = 0,05 + 0,04 = 9,00%.</p>
  <ul>
    <li>Latihan: bila i = 12%, PV = 25.000, dan R_1 = 1.500, hitung g tersirat (12% - 6% = 6%).</li>
    <li>Latihan: verifikasi syarat i &gt; g.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pertumbuhan konstan sepanjang masa.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 dengan konsep yield pada Buku 16. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas ekstrem PV terhadap selisih (i - g)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa selisih (i - g) yang sempit memicu lonjakan harga drastis dari perubahan kecil i atau g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika i - g mengecil dari 4% ke 2%, PV berlipat ganda.</li>
    <li>Ketika i - g menyempit ke 1%, kesalahan estimasi g 0,5% mengubah PV sebesar 50%–100%.</li>
    <li>Menjelaskan volatilitas harga aset bertumbuh tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elastisitas nilai PV terhadap perubahan selisih spread s = i - g berbanding terbalik 1/s (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV pada tiga skenario g (optimistis, dasar, pesimistis) sebelum membuat keputusan valuasi.</p>
  <ul>
    <li>Skenario dasar: g = 4% → PV = 16.666,67</li>
    <li>Skenario g = 6% → PV = 25.000,00</li>
    <li>Skenario g = 8% → PV = 50.000,00</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat g naik dari 4% ke 8% pada i = 10%, nilai melesat 3× lipat dari 16.666,67 menjadi 50.000,00!</p>
  <ul>
    <li>Latihan: hitung PV saat g = 9% pada i = 10% (100.000,00).</li>
    <li>Latihan: sebutkan mengapa asumsi g jangka panjang lazim dibatasi tidak melampaui pertumbuhan ekonomi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas skenario diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman risiko estimasi pada valuasi aset. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Perpetuitas bertumbuh dua tahap (nilai terminal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai aset yang tumbuh cepat selama n tahun pertama lalu melambat stabil pada laju g_2 selamanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (t = 1..n): anuitas bertumbuh hingga dengan laju g_1.</li>
    <li>Tahap 2 (t = n+1..∞): perpetuitas bertumbuh laju g_2 dengan nilai terminal TV_n = R_{n+1}/(i - g_2).</li>
    <li>PV total = PV_tahap1 + TV_n / (1+i)^n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi dua tahap mengatasi kendala syarat i &gt; g_1 pada masa pertumbuhan cepat awal asalkan laju stabil akhir memenuhi i &gt; g_2 (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Tahap 1 dan Nilai Terminal Tahap 2 secara terpisah di dua baris bersih sebelum menjumlahkan.</p>
  <ul>
    <li>Hitung R_{n+1} = R_n (1 + g_2).</li>
    <li>Diskontokan TV_n tepat n periode ke t = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_0 = 100 tumbuh 15% selama 2 tahun (R_1=115, R_2=132,25), lalu tumbuh 4% selamanya pada i = 10%. R_3 = 132,25×1,04 = 137,54. TV_2 = 137,54/0,06 = 2.292,33. PV = 115/1,1 + (132,25 + 2.292,33)/1,21 = 104,55 + 2.003,79 = 2.108,34.</p>
  <ul>
    <li>Latihan: cek bagian mana yang menyumbang porsi lebih besar (nilai terminal ~95%!).</li>
    <li>Latihan: perhatikan apakah g_1 boleh lebih besar dari i (boleh pada tahap 1 hingga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup model perpetuitas dua tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke pemodelan arus kas proyek di Buku 09. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Perpetuitas bertumbuh negatif (arus kas menyusut konstan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai rumus sama untuk arus kas yang menyusut dengan laju tetap g &lt; 0 (mis. cadangan tambang atau mesin menua).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi g negatif ke i - g menghasilkan i + |g| di penyebut.</li>
    <li>Syarat konvergensi otomatis terpenuhi bila i &gt; 0 dan g &lt; 0.</li>
    <li>Nilai aset lebih rendah dari perpetuitas tetap R_1/i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g = -d &lt; 0, PV = R_1 / (i + d) tetap konvergen secara eksak bahkan bila i mendekati nol (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan tanda negatif pada g dengan kurung tegas agar tidak salah mengurangkan.</p>
  <ul>
    <li>Tulis i - (-d) = i + d.</li>
    <li>Verifikasi bahwa PV lebih kecil daripada R_1/i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus kas tahun depan 1.000 diperkirakan menyusut 5%/tahun selamanya pada i = 10%. PV = 1.000 / (0,10 - (-0,05)) = 1.000 / 0,15 = 6.666,67 (jauh di bawah perpetuitas tetap 10.000).</p>
  <ul>
    <li>Latihan: hitung PV untuk R_1 = 500, i = 8%, g = -2% (500/0,10 = 5.000).</li>
    <li>Latihan: sebutkan satu contoh bisnis dengan arus kas menyusut konstan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi penurunan konstan selamanya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan masuk ke anuitas variabel umum di Bab 6. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Anuitas Variabel Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik memecah arus kas variabel yang tidak mengikuti satu pola tunggal—seperti pola bertangga, periodik jeda, atau gabungan level + bertumbuh. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Prinsip dekomposisi (memecah menjadi blok anuitas standar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan jadwal kas rumit menjadi jumlah dua atau lebih blok anuitas sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap blok dievaluasi terpisah lalu dijumlahkan pada tanggal fokus sama.</li>
    <li>Prinsip aditivitas nilai waktu uang.</li>
    <li>Menghindari kebutuhan menghafal rumus khusus untuk setiap skenario.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang penjumlahan dua barisan arus kas sama dengan penjumlahan nilai sekarang masing-masing barisan pada tanggal fokus yang sama (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu lalu pisahkan arus kas menjadi lapisan horizontal atau potongan blok waktu.</p>
  <ul>
    <li>Identifikasi blok konstan dasar.</li>
    <li>Tandai blok tambahan di atasnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran [100, 100, 150, 150] pada i = 5% dapat dipecah menjadi: Blok 1 level 100 (t = 1..4) + Blok 2 level 50 tertunda (t = 3..4).</p>
  <ul>
    <li>Latihan: tunjukkan cara memecah [200, 200, 200, 300, 400] menjadi dua bagian sederhana.</li>
    <li>Latihan: pastikan tidak ada periode yang terhitung ganda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai dekomposisi blok berpola; arus acak sepenuhnya milik Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi strategi utama pada Bab 7 hingga Bab 9. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Anuitas bertangga (step-up dan step-down)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai arus kas yang konstan selama blok m periode lalu naik tetap atau turun tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembayaran konstan RpX di blok 1, lalu RpY di blok 2, dst.</li>
    <li>Tiap blok dihitung dengan PV anuitas level lalu didiskontokan ke t = 0.</li>
    <li>Cocok untuk kontrak sewa multi-tahun atau kenaikan gaji berkala.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blok kedua yang dimulai pada t = m + 1 didiskontokan kembali m periode memakai v^m (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis batas waktu (awal, akhir) setiap blok tangga dengan jelas.</p>
  <ul>
    <li>Hitung PV_1 untuk t = 1..m.</li>
    <li>Hitung PV_2 lokal di t = m lalu kalikan v^m.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sewa 100/thn untuk tahun 1–3 dan 120/thn untuk tahun 4–6 pada i = 6%. PV_1 = 100·a_3 = 267,30. PV_2 = 120·a_3 / 1,06^3 = 269,32. Total = 536,62.</p>
  <ul>
    <li>Latihan: cek hasil dekomposisi alternatif 100·a_6 + 20·a_3·v^3 (harus identik!).</li>
    <li>Latihan: tafsirkan kapan blok tangga lebih mudah daripada blok bertumpuk.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua hingga tiga tingkat tangga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan kasus kontrak sewa Bab 15. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Anuitas dengan jeda pembayaran (payment holiday)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani jadwal pembayaran yang berhenti sementara selama beberapa periode di tengah tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan sebagai anuitas penuh dikurangi blok pembayaran yang hilang.</li>
    <li>Lebih cepat daripada menghitung dua blok kiri dan kanan terpisah.</li>
    <li>Contoh nyata: cuti cicilan atau renovasi gedung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PV dengan jeda pada t = a..b sama dengan PV_penuh(1..n) - PV_jeda(a..b) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan bunga tetap berjalan selama masa jeda kecuali soal menyatakan bebas bunga.</p>
  <ul>
    <li>Hitung PV anuitas penuh.</li>
    <li>Kurangkan PV blok periode yang dilewati.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran 500/thn selama 5 tahun tetapi tahun ke-3 dilewati pada i = 6%. PV = 500·a_5 - 500/1,06^3 = 1.686,37.</p>
  <ul>
    <li>Latihan: cek hasil penjumlahan langsung t = 1, 2, 4, 5.</li>
    <li>Latihan: tentukan nilai PV bila jeda terjadi di tahun ke-2 dan ke-3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suku bunga tetap berlaku selama jeda.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke Bab 7 (tingkat bunga berubah). Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Anuitas periodik setiap k tahun (bukan tiap tahun)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai pembayaran yang muncul lebih jarang daripada periode pemajemukan bunga (mis. setiap 2 atau 3 tahun).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung bunga efektif setara per k periode: i_k = (1 + i)^k - 1.</li>
    <li>Ganti i dengan i_k dan gunakan jumlah pembayaran m.</li>
    <li>Alternatif: bandingkan dengan faktor a_n / s_k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengonversi suku bunga ke interval pembayaran k tahun menjadikan rumus anuitas standar langsung berlaku (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung i_k = (1 + i)^k - 1 terlebih dahulu sebelum menerapkan rumus anuitas.</p>
  <ul>
    <li>Tentukan jarak antar pembayaran k.</li>
    <li>Hitung m = total banyak pembayaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran 1.000 pada t = 2, 4, 6 (3 kali bayar) pada i = 5%/thn. Bunga efektif 2 tahunan i_2 = 1,05^2 - 1 = 0,1025. PV = 1.000·a_{3, 10,25%} = 2.475,95.</p>
  <ul>
    <li>Latihan: cek dengan penjumlahan manual 1.000(1,05^{-2} + 1,05^{-4} + 1,05^{-6}).</li>
    <li>Latihan: hitung i_3 bila i = 4%/thn (12,486%).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pada kelipatan bulat periode bunga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterkaitan dengan arus kas tak seragam di Buku 09. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Validasi hasil dekomposisi dengan penjumlahan langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan bahwa cara dekomposisi apa pun selalu menghasilkan nilai PV identik dengan penjumlahan manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih minimal satu kasus uji ber-tenor pendek (n ≤ 4).</li>
    <li>Cocokkan hasil dekomposisi hingga 2 angka di belakang koma.</li>
    <li>Selisih besar menandakan kesalahan pangkat diskonto v^m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena penjumlahan berhingga bersifat asosiatif dan komutatif, setiap partisi sah wajib menghasilkan nilai identik (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji silang dua cara berbeda untuk memastikan tidak ada pembayaran tertinggal atau ganda.</p>
  <ul>
    <li>Hitung lewat dekomposisi blok.</li>
    <li>Hitung lewat Σ R_t (1+i)^{-t}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cek Subbab 6C: dekomposisi = 1.686,37; jumlah langsung t=1,2,4,5 = 1.686,37 (identik!).</p>
  <ul>
    <li>Latihan: lakukan uji silang serupa pada contoh sewa Subbab 6B.</li>
    <li>Latihan: identifikasi penyebab galat bila dua metode berbeda selisih tepat satu kali pembayaran.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 dan mengantar pembaca ke Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian perhitungan pada bab-bab selanjutnya. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Anuitas dengan Tingkat Bunga Berubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani situasi realistis di mana suku bunga berubah di tengah tenor anuitas sehingga kita wajib mendiskontokan tiap segmen memakai faktor kumulatifnya. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Faktor diskonto berantai saat i berubah di tengah tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai sekarang ketika bunga bernilai i_1 pada tahun 1..k dan i_2 pada tahun k+1..n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus kas segmen 1 hanya memakai i_1.</li>
    <li>Arus kas segmen 2 didiskontokan dulu pakai i_2 ke t = k, lalu pakai i_1 ke t = 0.</li>
    <li>PV = PV_1(i_1) + PV_2(i_2) · (1 + i_1)^{-k}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang total wajib memakai faktor diskonto berantai (1 + i_1)^{-k}(1 + i_2)^{-(t-k)} untuk t &gt; k (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah memakai rata-rata sederhana (i_1 + i_2)/2 atau memakai i_2 langsung dari t = 0!</p>
  <ul>
    <li>Bagi garis waktu tepat pada tanggal perubahan suku bunga t = k.</li>
    <li>Tarik segmen 2 ke t = k dengan i_2, lalu tarik ke t = 0 dengan i_1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran 1.000/thn selama 4 tahun. Bunga i_1 = 5% (tahun 1–2), i_2 = 8% (tahun 3–4). PV = 1.000·a_{2,5%} + 1.000·a_{2,8%}·(1,05)^{-2} = 3.476,88.</p>
  <ul>
    <li>Latihan: bandingkan terhadap hasil salah memakai i_2 langsung untuk tahun 3–4 (berbeda!).</li>
    <li>Latihan: sebutkan faktor diskonto bagi arus kas di t = 4.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perubahan bunga diskret per segmen tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat bagi perhitungan FV bunga berubah di Subbab 7B. Sumber: Broverman (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan klasik adalah mendiskontokan pembayaran tahun 3–4 memakai (1 + i_2)^{-4}; pembayaran tetap melewati bunga i_1 pada dua tahun pertama.</p>

  </details>

  <details>
  <summary><h3>B. Nilai akhir (FV) dengan suku bunga berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memindahkan saldo akhir segmen pertama maju melewati segmen kedua dengan bunga baru i_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FV = FV_1(i_1)·(1 + i_2)^{n-k} + FV_2(i_2).</li>
    <li>Sama persis dengan PV · (1 + i_1)^k (1 + i_2)^{n-k}.</li>
    <li>Uji balik silang antara PV dan FV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh dana terkumpul di t = k akan terus berbunga dengan laju baru i_2 selama n - k periode tersisa (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung saldo tepat saat bunga berubah (t = k), majemukkan ke t = n dengan i_2, lalu tambahkan akumulasi setoran segmen 2.</p>
  <ul>
    <li>Hitung saldo akhir segmen 1 di t = k.</li>
    <li>Majemukkan selama (n - k) tahun dengan i_2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lanjutan Subbab 7A (R = 1.000, i_1 = 5% 2 thn, i_2 = 8% 2 thn): saldo di t = 2 adalah 1.000(1,05 + 1) = 2.050. Dimajemukkan 2 thn di 8%: 2.050×1,08^2 = 2.391,12. Tambah segmen 2 (1.000×1,08 + 1.000 = 2.080). Total FV = 4.471,12.</p>
  <ul>
    <li>Latihan: cek konsistensi PV × 1,05^2 × 1,08^2 (harus tepat 4.471,12!).</li>
    <li>Latihan: hitung FV bila i_2 turun menjadi 4%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya dua segmen bunga dalam satu contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesimetrian PV dan FV dalam matematika bunga. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Tiga segmen perubahan suku bunga berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas metode berantai ke jadwal tiga periode suku bunga berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen 1: (1+i_1)^{-t}.</li>
    <li>Segmen 2: (1+i_1)^{-k_1} (1+i_2)^{-(t-k_1)}.</li>
    <li>Segmen 3: (1+i_1)^{-k_1} (1+i_2)^{-(k_2-k_1)} (1+i_3)^{-(t-k_2)}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor akumulasi majemuk bersifat perkalian berurutan (multiplicative chain) melintasi tiap segmen waktu (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teknik 'tarik mundur satu segmen per langkah' dari kanan ke kiri (t = n → k_2 → k_1 → 0).</p>
  <ul>
    <li>Mulai dari segmen paling kanan.</li>
    <li>Tambahkan segmen kiri sambil mendiskontokan sisa saldo.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 pembayaran Rp1.000 di t=1,2,3 dengan bunga tahun ke-1 = 4%, ke-2 = 6%, ke-3 = 8%. PV = 1000/1,04 + 1000/(1,04·1,06) + 1000/(1,04·1,06·1,08) = 2.708,57.</p>
  <ul>
    <li>Latihan: hitung faktor diskonto t = 3 (1,190592).</li>
    <li>Latihan: cek apakah rata-rata aritmetika 6% memberi angka persis sama (tidak, sedikit berbeda).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur rantai diskonto diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kurva suku bunga di bab valuasi obligasi. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Tingkat bunga berubah tiap periode pada anuitas bertumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan pertumbuhan pembayaran g dengan suku bunga tahunan yang ikut berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung nilai pembayaran R_t terlebih dahulu.</li>
    <li>Kalikan dengan faktor diskonto kumulatif v(t).</li>
    <li>Tidak ada satu rumus tertutup tunggal; gunakan tabel kompak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat i_t dan g sama-sama bervariasi per periode, metode tabel arus kas terdiskonto PV = Σ R_t · v(t) paling akurat dan transparan (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel 4 kolom: t, R_t, Faktor v(t), dan Nilai Sekarang R_t·v(t).</p>
  <ul>
    <li>Isi kolom R_t = R_1(1+g)^{t-1}.</li>
    <li>Kalikan tiap baris dengan faktor v(t) masing-masing.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (R_1=100, g=5%, bunga 6% di t=1, 8% di t=2): t=1 → 100/1,06 = 94,34; t=2 → 105/(1,06·1,08) = 91,72. Total PV = 186,06.</p>
  <ul>
    <li>Latihan: tambahkan baris t = 3 jika bunga tahun ke-3 = 10%.</li>
    <li>Latihan: cek konsistensi terhadap PV segmen berurutan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penanganan praktis berbasis tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah pada arus kas umum di Buku 09. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan bunga tetap ekuivalen vs bunga berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung satu tingkat bunga tunggal ekuivalen (i_eq) yang menghasilkan PV sama dengan skenario bunga berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisikan v_eq = (PV_berubah / PV_tanpa_bunga)^{1/n} (pendekatan) atau selesaikan persamaan nilai.</li>
    <li>Membantu membandingkan dua tawaran bank dengan profil bunga berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bunga efektif rata-rata geometrik (1 + i_eq)^n = ∏_{t=1}^n (1 + i_t) mencocokkan nilai akumulasi tunggal, tetapi belum tentu mencocokkan PV anuitas persis (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan antara bunga rata-rata geometrik untuk satu kas tunggal dengan IRR untuk banyak arus kas.</p>
  <ul>
    <li>Hitung ∏ (1+i_t).</li>
    <li>Bandingkan hasil PV memakai bunga rata-rata geometrik terhadap PV eksak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari Subbab 7C (4%, 6%, 8%): geometrik = (1,04·1,06·1,08)^{1/3} - 1 = 5,987%. Memakai 5,987% pada a_3 memberi 2.673,65 (sangat dekat dengan eksak 2.691,82, tapi tidak identik!).</p>
  <ul>
    <li>Latihan: jelaskan mengapa arus kas lebih awal memberi bobot lebih besar pada bunga awal.</li>
    <li>Latihan: tutup Bab 7 dengan meninjau perbedaan bunga tetap vs berubah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan yield eksak (IRR) menjadi fokus Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan beralih ke anuitas aritmetika di Bab 8. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Anuitas Naik Tetap Nominal (Aritmetika)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas anuitas yang pembayarannya meningkat dengan jumlah rupiah tetap Q setiap periode, termasuk rumus (Ia)_n dan contoh umum P, P+Q, ..., P+(n-1)Q. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Anuitas meningkat baku 1, 2, ..., n dan rumus (Ia)_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus tertutup standar aktuaria untuk pembayaran 1, 2, ..., n pada akhir tiap periode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembayaran R_t = t untuk t = 1..n.</li>
    <li>Rumus: (Ia)_n = (ä_n - n v^n) / i.</li>
    <li>Hubungan dengan anuitas jatuh tempo: (Ia)_n = (1+i)(Ia)_n (notasi ä).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengalikan deret (Ia)_n dengan (1+i) lalu mengurangkan (Ia)_n sendiri, diperoleh identitas (Ia)_n = (ä_n - n v^n) / i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung a_n terlebih dahulu, kalikan (1+i) untuk mendapat ä_n, kurangkan n·v^n, lalu bagi dengan i.</p>
  <ul>
    <li>Hitung v^n = (1+i)^{-n}.</li>
    <li>Hitung ä_n = (1 - v^n) / d atau (1+i)a_n.</li>
    <li>Evaluasi (ä_n - n v^n) / i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: i = 6%, n = 5. Pembayaran [100, 200, 300, 400, 500] (P=100, Q=100) memberi PV = 100·(Ia)_5 = 1.214,69.</p>
  <ul>
    <li>Latihan: cek langsung penjumlahan 100/1,06 + 200/1,06^2 + ... + 500/1,06^5.</li>
    <li>Latihan: hitung (Ia)_4 pada i = 8% (8,062).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk peningkatan aritmetika standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan dasar rumus umum P + (t-1)Q pada Subbab 8B. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Anuitas aritmetika umum: P, P+Q, P+2Q, ..., P+(n-1)Q</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rumus universal nilai sekarang untuk sembarang pembayaran awal P dan kenaikan tetap Q.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi: P·a_n + Q·[(a_n - n v^n) / i].</li>
    <li>Suku pertama menangani dasar konstan P.</li>
    <li>Suku kedua menangani tangga kenaikan 0, Q, 2Q, ..., (n-1)Q.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk arus kas R_t = P + (t - 1)Q, berlaku PV = P · a_n + Q · (a_n - n v^n) / i (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan P dari Q dengan jelas agar tidak terjadi hitung ganda suku Q pada tahun pertama.</p>
  <ul>
    <li>Identifikasi R_1 = P dan selisih tetap Q = R_2 - R_1.</li>
    <li>Substitusikan ke rumus P·a_n + Q·(a_n - n v^n)/i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran [500, 600, 700, 800] (P = 500, Q = 100, i = 8%, n = 4) memberi PV = 2.121,07.</p>
  <ul>
    <li>Latihan: verifikasi bahwa jika P = Q, rumus kembali ke P·(Ia)_n.</li>
    <li>Latihan: hitung PV untuk [300, 350, 400, 450] pada i = 6% (1.286,81).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kenaikan positif Q &gt; 0; penurunan Q &lt; 0 diulas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk analisis kontrak sewa naik nominal. Sumber: Vaaler dkk. (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menulis P = 400 jika R_1 = 500; gunakan selalu P = R_1 agar bentuk (a_n - n v^n)/i tepat bernilai 0 pada t = 1.</p>

  </details>

  <details>
  <summary><h3>C. Nilai akhir anuitas aritmetika (Is)_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung akumulasi dana di t = n ketika setoran bertambah tetap Q setiap periode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(Is)_n = (1+i)^n · (Ia)_n = (s̈_n - n) / i.</li>
    <li>Untuk pola umum: FV = P·s_n + Q·(s_n - n)/i.</li>
    <li>Sangat mudah dihitung tanpa pangkat v^n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akumulasi akhir anuitas aritmetika memenuhi FV = P·s_n + Q·(s_n - n)/i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung s_n = ((1+i)^n - 1)/i lebih dulu lalu masukkan ke rumus kedua suku.</p>
  <ul>
    <li>Hitung s_n.</li>
    <li>Evaluasi P·s_n + Q·(s_n - n)/i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = 500, Q = 100, i = 8%, n = 4 memberi FV = 2.885,70.</p>
  <ul>
    <li>Latihan: cek langsung saldo berjalan [500, 600, 700, 800] pada bunga 8%.</li>
    <li>Latihan: hitung FV untuk P = 100, Q = 100, i = 6%, n = 5 (1.625,53).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada setoran akhir periode.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi dengan perpetuitas aritmetika pada Subbab 8D. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Perpetuitas aritmetika meningkat (P/i + Q/i^2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai sekarang arus kas kekal yang naik nominal tetap Q setiap tahun selamanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit n → ∞ dari P·a_n + Q·(a_n - n v^n)/i.</li>
    <li>Karena lim n·v^n = 0 untuk i &gt; 0, diperoleh PV = P/i + Q/i^2.</li>
    <li>Tidak ada syarat i &gt; Q karena pertumbuhan nominal selalu kalah dari eksponensial i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang perpetuitas aritmetika konvergen untuk setiap i &gt; 0 dengan rumus PV = P/i + Q/i^2 (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan menjadi modal dasar P/i ditambah modal penopang kenaikan Q/i^2.</p>
  <ul>
    <li>Uji i &gt; 0.</li>
    <li>Hitung P/i dan Q/i^2 terpisah lalu jumlahkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beasiswa tahun pertama 1.000 naik tetap 100/thn selamanya pada i = 10%. Modal awal = 1.000/0,10 + 100/0,01 = 10.000 + 10.000 = 20.000,00.</p>
  <ul>
    <li>Latihan: hitung PV untuk P = 500, Q = 50, i = 5% (10.000 + 20.000 = 30.000).</li>
    <li>Latihan: tafsirkan mengapa Q dibagi i^2 (setiap kenaikan Q memicu perpetuitas baru sebesar Q/i).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk arus kas meningkat tetap selamanya.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam terhadap syarat ketat i &gt; g pada perpetuitas geometrika. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Contoh aritmetika vs geometrika pada pembayaran awal sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pertumbuhan linear P + (t-1)Q terhadap pertumbuhan majemuk R_1(1+g)^{t-1} untuk tenor pendek dan panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Awalnya hampir sama bila Q = g·R_1.</li>
    <li>Setelah beberapa periode, geometrika melesat jauh di atas aritmetika.</li>
    <li>Uji numerik pada t = 1, 5, dan 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pertumbuhan persentase positif g &gt; 0 pada akhirnya akan melampaui kenaikan nominal tetap Q sebesar apa pun (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai pembayaran R_t maupun PV pada kedua model.</p>
  <ul>
    <li>Set R_1 = 1.000, Q = 50 (5% awal) vs g = 5%.</li>
    <li>Bandingkan R_5 dan R_{10}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t=5: aritmetika = 1.200 vs geometrika = 1.215,51. Pada t=10: aritmetika = 1.450 vs geometrika = 1.551,33. Makin panjang tenor, gap makin melebar.</p>
  <ul>
    <li>Latihan: hitung R_{20} untuk keduanya (1.950 vs 2.526,95).</li>
    <li>Latihan: jelaskan kapan model aritmetika lebih realistis (mis. sewa naik nominal tetap per kontrak).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 dan masuk kembali ke pendalaman geometrika Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu memilih model pertumbuhan yang paling sesuai konteks. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Anuitas dengan Pertumbuhan Geometrika</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperdalam variasi lanjutan anuitas geometrika: pertumbuhan lebih sering dari setahun, konversi tingkat bunga nominal, serta penentuan parameter tenor n dan laju g. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Pembayaran bertumbuh bulanan/kuartalan dengan bunga nominal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan rumus geometrika ketika frekuensi pembayaran m kali per tahun dan bunga dinyatakan sebagai APR nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi bunga: i_m = j^{(m)} / m.</li>
    <li>Konversi pertumbuhan: pastikan g per periode pembayaran (bukan per tahun bila berbeda).</li>
    <li>Total periode: N = m × tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rumus anuitas geometrika berlaku sah asalkan R_1, i, g, dan N memakai satuan periode yang seragam (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung i_m dan g_m terlebih dahulu sebelum memasukkan ke rumus PV atau FV.</p>
  <ul>
    <li>Tentukan m (12 untuk bulanan, 4 untuk kuartalan).</li>
    <li>Cek apakah pertumbuhan terjadi setiap bulan atau hanya sekali setahun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setoran awal 100/bln tumbuh 0,5%/bln selama 12 bln pada i = 1%/bln. PV = 100 × [1 - (1,005/1,01)^12] / (0,01 - 0,005) = 1.156,30.</p>
  <ul>
    <li>Latihan: hitung bunga tahunan efektif dari i = 1%/bln (12,68%).</li>
    <li>Latihan: sebutkan perbedaan jika pertumbuhan 6% hanya terjadi tiap ulang tahun polis (perlu blok tahunan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menekankan keseragaman satuan periode.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke kasus pertumbuhan tahunan dengan pembayaran bulanan di Subbab 9B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Pembayaran bulanan tetap setahun namun naik tahunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan gaji/sewa bulanan yang tetap sepanjang 12 bulan lalu naik g% setiap awal tahun baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah 12 pembayaran bulanan tiap tahun menjadi satu pembayaran tahunan setara di akhir tahun.</li>
    <li>Terapkan rumus anuitas geometrika tahunan memakai bunga efektif tahunan i_eff.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi menjadi anuitas blok tahunan bernilai setara menghilangkan kebutuhan menjumlahkan 12×n suku terpisah (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai tahunan setara Y_1 = R_bln · s_{12, i_m}, lalu masukkan Y_1 ke rumus geometrika tahunan.</p>
  <ul>
    <li>Hitung i_eff = (1 + i_m)^{12} - 1.</li>
    <li>Hitung FV/PV memakai Y_1, i_eff, g, dan jumlah tahun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sewa 10/bln naik 5%/thn dengan bunga 0,5%/bln (i_eff = 6,1678%). Setara akhir tahun ke-1: Y_1 = 10 × (1,005^12 - 1)/0,005 = 123,356. PV selama 3 tahun dihitung dari Y_1 dengan i_eff dan g = 5%.</p>
  <ul>
    <li>Latihan: hitung Y_1 jika sewa dibayar awal bulan (kalikan 1,005).</li>
    <li>Latihan: verifikasi bahwa metode ini identik dengan penjumlahan 36 suku bulanan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Skenario praktis paling sering dijumpai pada kontrak sewa dan gaji.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung berguna untuk soal cerita Bab 15 dan Bab 18. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Mencari banyaknya periode n pada anuitas bertumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan eksponen n memakai logaritma ketika target PV/FV, R_1, i, dan g diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi rasio q^n = [(1+g)/(1+i)]^n.</li>
    <li>Ambil logaritma natural ln kedua ruas.</li>
    <li>Pembulatan ke atas untuk memastikan target tercapai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari PV = R_1[1 - q^n]/(i - g), diperoleh n = ln[1 - PV(i - g)/R_1] / ln[(1+g)/(1+i)] (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dulu apakah PV &lt; R_1/(i - g) saat i &gt; g; jika tidak, target tidak akan pernah tercapai meski n tak hingga.</p>
  <ul>
    <li>Hitung batas perpetuitas PV_max = R_1/(i-g).</li>
    <li>Hitung n dengan ln lalu bulatkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan R_1=1.000, i=10%, g=4%, batas perpetuitas 16.666,67. Untuk target PV = 10.000: q = 1,04/1,10, n = ln(1 - 0,6)/ln(q) = -0,9163 / -0,05609 ≈ 16,34 periode (17 periode penuh).</p>
  <ul>
    <li>Latihan: cek apa yang terjadi bila target PV = 20.000 (di atas batas perpetuitas, tidak ada solusi n).</li>
    <li>Latihan: gunakan i = g = 5% untuk mencari n dari PV = 10.000, R_1 = 1.000 (n = 10,5 periode).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk persamaan eksplisit satu variabel n.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keterampilan logaritma dari cabang Aljabar. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menaksir tingkat pertumbuhan g tersirat secara numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan g saat PV, R_1, i, dan n diketahui lewat metode coba-coba terarah (interpolasi linear).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena g muncul di pembilang maupun penyebut berpangkat n, tidak ada rumus tertutup sederhana.</li>
    <li>Pilih dua tebakan g_1 dan g_2 yang mengapit PV target.</li>
    <li>Lakukan interpolasi linear satu langkah untuk akurasi tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear g ≈ g_1 + (PV_target - PV_1)/(PV_2 - PV_1) · (g_2 - g_1) menghasilkan taksiran g rapat dalam 1–2 iterasi (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tebakan awal g = 0% (anuitas level) untuk mengetahui apakah g positif atau negatif.</p>
  <ul>
    <li>Hitung PV(g_1) di bawah target dan PV(g_2) di atas target.</li>
    <li>Terapkan interpolasi linear.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 5, i = 10%, R_1 = 1.000, PV_target = 4.000. Di g = 0%: PV = 3.790,79. Di g = 4%: PV = 4.077,57. Interpolasi: g ≈ 0 + (4.000 - 3.790,79)/(4.077,57 - 3.790,79) × 4% ≈ 2,92%.</p>
  <ul>
    <li>Latihan: uji kembali nilai g = 2,92% ke rumus PV (sangat dekat ke 4.000!).</li>
    <li>Latihan: persempit interval bila dibutuhkan ketelitian 0,01%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pendekatan numerik manual tanpa solver perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode serupa untuk mencari yield di Buku 09 dan Buku 16. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Hubungan pertumbuhan geometrika dengan rumus valuasi aset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan bagaimana anuitas bertumbuh menjadi jembatan menuju valuasi obligasi dan ekuitas di rumpun 04.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Obligasi: anuitas level (kupon) + nilai tebus.</li>
    <li>Saham bertumbuh: perpetuitas bertumbuh (g &gt; 0) atau dua tahap.</li>
    <li>Anuitas pensiun terindeks inflasi: geometrika dengan g = π.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir seluruh instrumen keuangan berjangka panjang merupakan kombinasi linier anuitas level, bertumbuh, dan kas tunggal (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi komponen arus kas instrumen sebelum memilih rumus valuasi.</p>
  <ul>
    <li>Jika arus kas konstan hingga jatuh tempo → level.</li>
    <li>Jika naik persen konstan selamanya → Gordon.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket pensiun 20 tahun dengan kenaikan tahunan sesuai inflasi 3% menggunakan PV anuitas geometrika n = 20, g = 3%.</p>
  <ul>
    <li>Latihan: klasifikasikan arus kas kupon obligasi (anuitas level).</li>
    <li>Latihan: klasifikasikan proyeksi dividen tumbuh 4%/thn (perpetuitas bertumbuh).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 dan menuju anuitas menurun pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumpun 02 ke rumpun 04 (Pasar Modal). Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Anuitas Menurun dan Arus Kas Menyusut</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arus kas yang mengecil seiring waktu—baik menurun tetap nominal (Da)_n seperti bunga pinjaman pokok tetap, maupun menyusut persentase konstan. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Rumus (Da)_n untuk pembayaran n, n-1, ..., 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan memakai rumus nilai sekarang anuitas menurun standar (Da)_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_t = n - t + 1 untuk t = 1..n.</li>
    <li>Rumus: (Da)_n = (n - a_n) / i.</li>
    <li>Muncul alami pada jadwal pelunasan pokok rata (equal principal).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku aktuaria menyatakan (Da)_n = (n - a_n) / i untuk arus kas akhir periode n, n-1, ..., 1 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung a_n terlebih dahulu, kurangkan dari n, lalu bagi dengan i.</p>
  <ul>
    <li>Verifikasi suku pertama = n dan suku terakhir = 1.</li>
    <li>Hitung (n - a_n)/i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran [500, 400, 300, 200, 100] (Q = -100, i = 6%, n = 5) memberi PV = 100·(Da)_5 = 1.312,73.</p>
  <ul>
    <li>Latihan: cek identitas simetri (Ia)_5 + (Da)_5 = 6·a_5 pada i = 6%.</li>
    <li>Latihan: hitung (Da)_4 pada i = 8% (8,60).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada penurunan aritmetika standar.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada perhitungan jadwal angsuran pokok tetap Buku 10. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Anuitas menurun umum: P, P-D, ..., P-(n-1)D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus umum di mana pembayaran terakhir tidak jatuh menjadi tepat 1 atau D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi: P·a_n - D·(a_n - n v^n)/i.</li>
    <li>Pastikan pembayaran terakhir P - (n-1)D ≥ 0 bila semua kas masuk.</li>
    <li>Menggunakan kembali rumus Bab 8B dengan Q = -D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus umum aritmetika tetap berlaku penuh untuk Q = -D negatif: PV = P·a_n - D·(a_n - n v^n)/i (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek nilai pembayaran terakhir R_n = P - (n-1)D terlebih dahulu agar tidak tanpa sengaja menjadi negatif.</p>
  <ul>
    <li>Tentukan P = R_1 dan D = R_1 - R_2 &gt; 0.</li>
    <li>Hitung R_n dan PV.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus kas [1.000, 800, 600, 400] (P=1.000, D=200, i=6%, n=4). R_4 = 400 &gt; 0. PV = 2.476,00.</p>
  <ul>
    <li>Latihan: hitung PV untuk [500, 400, 300] pada i = 5% (1.098,15).</li>
    <li>Latihan: periksa apakah tanda minus dipasang pada Q.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh arus kas positif atau nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 dan Bab 10 dalam satu rumus terpadu. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Nilai akhir anuitas menurun (Ds)_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung akumulasi dana ketika setoran makin kecil dari tahun ke tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(Ds)_n = (n(1+i)^n - s_n) / i.</li>
    <li>FV_umum = P·s_n - D·(s_n - n)/i.</li>
    <li>Lebih banyak uang disetor di awal sehingga bunga bekerja lebih lama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dibanding anuitas meningkat dengan total setoran sama, anuitas menurun selalu menghasilkan nilai akhir FV lebih besar karena modal masuk lebih awal (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan (Da)_n dengan (1+i)^n atau pakai rumus langsung (n(1+i)^n - s_n)/i.</p>
  <ul>
    <li>Hitung s_n.</li>
    <li>Evaluasi P·s_n - D·(s_n - n)/i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setoran [500, 400, 300, 200, 100] (total 1.500) di i = 6% memberi FV = 1.756,72, lebih besar dibanding setoran naik [100..500] (1.625,53)!</p>
  <ul>
    <li>Latihan: hitung selisih bunga tambahan akibat menyetor lebih besar di awal.</li>
    <li>Latihan: jelaskan makna nilai waktu uang di balik selisih tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada setoran akhir periode.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menonjolkan keunggulan waktu uang pada perencanaan tabungan. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Arus kas menyusut persentase tetap (g &lt; 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan penyusutan output tambang, royalti lagu, atau pendapatan mesin tua dengan rasio turun konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi g = -d &lt; 0 ke rumus geometrika Bab 2.</li>
    <li>Rasio q = (1 - d)/(1 + i) &lt; 1 selalu lebih kecil dari 1.</li>
    <li>PV selalu lebih kecil dari anuitas level.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus PV geometrika berlaku mulus untuk g = -d negatif: PV = R_1 · [1 - ((1-d)/(1+i))^n] / (i + d) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti (i - g) menjadi (i + d) dan (1 + g) menjadi (1 - d).</p>
  <ul>
    <li>Pastikan 0 &lt; d &lt; 1.</li>
    <li>Evaluasi q = (1-d)/(1+i).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendapatan mesin 1.000 turun 10%/thn selama 4 tahun pada i = 8%. PV = 2.876,37.</p>
  <ul>
    <li>Latihan: hitung R_4 pada contoh (729,00).</li>
    <li>Latihan: cek hasil PV perpetuitas tak hingga saat n → ∞ (1.000/0,18 = 5.555,56).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model penurunan eksponensial diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada perbandingan metode penyusutan saldo menurun (Buku 10–13). Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan efek arah arus kas (naik vs rata vs turun)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga profil dengan total pembayaran nominal identik (mis. 1.500 selama 5 tahun).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil turun [500..100]: PV dan FV PALING besar.</li>
    <li>Profil rata [300..300]: PV dan FV di tengah.</li>
    <li>Profil naik [100..500]: PV dan FV PALING kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin besar porsi arus kas diterima di awal periode, semakin tinggi baik nilai sekarang maupun nilai akhirnya untuk setiap i &gt; 0 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun perbandingan tiga baris untuk total nominal identik 1.500 pada i = 6%.</p>
  <ul>
    <li>Turun: PV = 1.312,73</li>
    <li>Rata: PV = 1.263,71</li>
    <li>Naik: PV = 1.214,69</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Meski ketiganya berjumlah nominal sama persis 1.500, profil turun bernilai 98,04 lebih tinggi secara PV dibanding profil naik!</p>
  <ul>
    <li>Latihan: cek selisih FV ketiga profil pada i = 6%.</li>
    <li>Latihan: jelaskan implikasi bagi penjadwalan pembayaran proyek.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 sebelum masuk tabel perbandingan dan kesalahan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi inti nilai waktu uang. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perbandingan Aritmetika, Geometrika, dan Perpetuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun rujukan silang antar keempat model utama Buku 08—anuitas level, aritmetika, geometrika, dan perpetuitas—agar pembaca tidak keliru memilih rumus. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Matriks ciri pembayaran dan rumus tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rumus R_t, PV, FV, dan syarat berlaku dari empat keluarga anuitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Level: R konstan, a_n.</li>
    <li>Aritmetika: selisih Q tetap, (Ia)_n atau (Da)_n.</li>
    <li>Geometrika: rasio (1+g) tetap, perlu cek i ≠ g.</li>
    <li>Perpetuitas: n → ∞, perlu i &gt; 0 (atau i &gt; g).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan ciri barisan langsung mengunci pilihan rumus yang sah tanpa tebak-tebakan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selisih (R_2 - R_1) dan rasio (R_2 / R_1) sebelum membuka tabel rumus.</p>
  <ul>
    <li>Jika selisih tetap → aritmetika.</li>
    <li>Jika rasio tetap → geometrika.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [100, 110, 121] selisihnya 10 lalu 11 (bukan aritmetika), rasio 1,10 konstan (geometrika 10%).</p>
  <ul>
    <li>Latihan: tentukan model untuk [100, 110, 120] (aritmetika Q = 10).</li>
    <li>Latihan: sebutkan syarat agar perpetuitas geometrika konvergen (i &gt; g).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan batas formula Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan cepat seluruh latihan Bab 13–14. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Syarat konvergensi pada setiap kasus batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum tiga kondisi batas kritis: i = 0, i = g, dan g ≥ i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>i = 0: PV menjadi jumlah nominal biasa Σ R_t.</li>
    <li>i = g (jangka hingga): PV = n·R_1/(1+i).</li>
    <li>g ≥ i (perpetuitas): divergen (PV = ∞).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui perilaku batas mencegah galat pembagian nol maupun hasil negatif tak masuk akal (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiga cek batas di margin lembar kerja.</p>
  <ul>
    <li>Cek i &gt; 0.</li>
    <li>Cek i ≠ g.</li>
    <li>Untuk n = ∞, cek i &gt; g.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada i = 0%, R_1 = 100, Q = 100, n = 4, PV langsung 100+200+300+400 = 1.000.</p>
  <ul>
    <li>Latihan: hitung PV saat i = 0%, R_1 = 200, n = 5 (1.000).</li>
    <li>Latihan: jelaskan mengapa i = 5%, g = 5%, n = ∞ divergen (jumlah tak hingga suku konstan positif).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus batas matematis yang relevan secara praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan umum pada Bab 12. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Uji banding total nilai jangka pendek vs panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat pergeseran dominasi antar model seiring memanjangnya tenor n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di n kecil (2–3 tahun), perbedaan aritmetika vs geometrika kecil.</li>
    <li>Di n besar (20+ tahun), geometrika dan perpetuitas mendominasi.</li>
    <li>Perbandingan numerik langsung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan laju eksponensial dibanding linear menjadi amat signifikan di atas 10 periode (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan PV pada n = 5 dan n = 20 untuk R_1 = 100, i = 8%.</p>
  <ul>
    <li>n = 5: Q=5 vs g=5% hampir berimpit.</li>
    <li>n = 20: geometrika jauh melampaui aritmetika.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada i=8%, R_1=100, n=20: aritmetika Q=5 memberi 1.327,26, sedangkan geometrika g=5% memberi 1.435,80.</p>
  <ul>
    <li>Latihan: hitung selisih kedua angka tersebut.</li>
    <li>Latihan: bandingkan dengan perpetuitas bertumbuh g=5% (3.333,33).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi numerik tenor menengah-panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan asumsi dalam soal valuasi nyata. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menaksir porsi nilai dari 10 tahun pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur berapa persen total perpetuitas berasal dari arus kas satu dekade pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Porsi 10 thn = 1 - ((1+g)/(1+i))^{10}.</li>
    <li>Saat g tinggi mendekati i, porsi nilai jangka jauh sangat besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Makin kecil spread (i - g), makin besar risiko ketidakpastian karena nilai terkonsentrasi di masa depan jauh (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor q^{10} untuk beberapa nilai g.</p>
  <ul>
    <li>g=0%, i=10%: sisa = 38,55%.</li>
    <li>g=5%, i=10%: sisa = 62,88%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada i=10% dan g=5%, hampir 63% nilai perpetuitas bertumbuh justru datang dari tahun ke-11 hingga selamanya!</p>
  <ul>
    <li>Latihan: hitung porsi 10 tahun pertama saat g = 0%, i = 10% (61,45%).</li>
    <li>Latihan: jelaskan arti bagi risiko saham bertumbuh tinggi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis risiko durasi kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung ke konsep durasi obligasi di rumpun 04. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa cepat pemilihan rumus sebelum menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan 3 langkah verifikasi model sebelum menekan tombol kalkulator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Pastikan frekuensi R dan i sama.</li>
    <li>2. Pastikan pola R_t (level/aritmetika/geometrika).</li>
    <li>3. Pastikan tanggal evaluasi (ordinary/due/deferred).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pemeriksaan singkat ini mengeliminasi sebagian besar kesalahan fatal sebelum perhitungan angka dimulai (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tiga label tersebut di baris pertama setiap jawaban.</p>
  <ul>
    <li>Tandai satuan periode.</li>
    <li>Tandai jenis rumus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'bulanan | geometrika | ordinary | n=12, i=1%, g=0,5%'.</p>
  <ul>
    <li>Latihan: tulis label 3 langkah untuk soal dividen tahunan tumbuh 4% selamanya mulai tahun depan.</li>
    <li>Latihan: lakukan hal serupa untuk sewa dibayar di muka.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum masuk klinik kesalahan umum Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan tetap bagi Bab 13–18. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Anuitas Bertumbuh dan Perpetuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengidentifikasi lima kesalahan perhitungan paling sering terjadi—dari salah memakai R_0 untuk R_1, pembagian nol saat i = g, hingga salah pangkat penundaan—beserta cara memperbaikinya. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Memakai R_0 langsung sebagai pembilang model Gordon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki galat paling terkenal di valuasi dividen: lupa mengalikan pembayaran terakhir R_0 dengan (1+g).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembilang wajib R_1 = R_0(1+g).</li>
    <li>Kesalahan mengecilkan nilai sebesar faktor 1/(1+g).</li>
    <li>Tanda soal: kata 'baru saja dibayar' = R_0; 'tahun depan' = R_1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Gordon memformulasikan PV dari arus kas pertama di t = 1, bukan t = 0 (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari kata kunci waktu di soal sebelum menulis pembilang.</p>
  <ul>
    <li>Jika 'baru dibayar' → kalikan (1+g).</li>
    <li>Jika 'akan dibayar 1 tahun lagi' → pakai langsung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_0 = 100, g = 5%, i = 10%. Salah: 100/0,05 = 2.000. Benar: 105/0,05 = 2.100 (selisih tepat 100!).</p>
  <ul>
    <li>Latihan: tentukan pembilang benar jika dividen Rp250 baru saja dibagikan dan g = 4% (Rp260).</li>
    <li>Latihan: cek selisih persen akibat salah memakai D_0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi R_1.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan di seluruh soal perpetuitas. Sumber: Zutter &amp; Smart (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu uji apakah kata kerja soal berbentuk lampau (baru dibayar → D_0) atau mendatang (akan dibayar → D_1).</p>

  </details>

  <details>
  <summary><h3>B. Memaksakan rumus (i - g) saat i = g atau g &gt; i pada perpetuitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari pembagian nol dan harga negatif tidak masuk akal saat syarat konvergensi dilanggar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>i = g pada jangka hingga → pakai n·R_1/(1+i).</li>
    <li>g ≥ i pada perpetuitas → laporkan divergen (tak hingga).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut negatif pada perpetuitas berarti deret membesar tanpa batas sehingga PV tidak berhingga (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai i dan g di baris terpisah sebelum membagi.</p>
  <ul>
    <li>Cek i - g &gt; 0 untuk n = ∞.</li>
    <li>Cek i - g ≠ 0 untuk n &lt; ∞.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = 100, i = 6%, g = 8%, n = ∞. Jawaban keliru: 100/(0,06-0,08) = -5.000. Jawaban benar: tidak konvergen (PV → ∞).</p>
  <ul>
    <li>Latihan: perbaiki perhitungan untuk R_1 = 100, i = 6%, g = 6%, n = 5 (PV = 471,70).</li>
    <li>Latihan: jelaskan arti finansial nilai divergen.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menguatkan kembali Subbab 2B dan 5A.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari jawaban absurditas negatif. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Mencampur persen tahunan i dengan pertumbuhan bulanan g</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki ketidakcocokan satuan waktu antara suku bunga dan laju pertumbuhan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan periode i, g, dan n wajib seragam.</li>
    <li>Jika bunga tahunan 12% nominal bulanan, pakai i = 1%/bln.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakcocokan satuan waktu membuat rasio (1+g)/(1+i) kehilangan makna ekonomis (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan di samping tiap angka (mis. '/bln' atau '/thn').</p>
  <ul>
    <li>Samakan semua satuan ke interval pembayaran.</li>
    <li>Baru hitung rasio q.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1=100/bln, g=0,5%/bln, i=12%/thn (nominal bulanan). Salah: memakai 0,12 - 0,005. Benar: memakai 0,01 - 0,005 = 0,005.</p>
  <ul>
    <li>Latihan: konversi i = 8%/thn nominal kuartalan (2%/kuartal).</li>
    <li>Latihan: cek efek pada penyebut bila salah memakai satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sangat sering muncul di soal aplikasi tabungan bulanan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah selisih puluhan persen pada hasil akhir. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Salah pangkat diskonto m pada perpetuitas ditunda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan menggunakan pangkat t_1 alih-alih (t_1 - 1) saat mendiskontokan perpetuitas tertunda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembayaran pertama di t_1 menghasilkan PV lokal di t_1 - 1.</li>
    <li>Jadi diskonto ke t = 0 memakai pangkat (t_1 - 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perpetuitas ordinary bernilai satu periode tepat sebelum pembayaran pertamanya (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gambar titik 'Nilai R/i' tepat satu langkah di sebelah kiri panah R pertama.</p>
  <ul>
    <li>Tentukan t_1 dari soal.</li>
    <li>Hitung m = t_1 - 1 lalu terapkan v^m.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran pertama di akhir tahun ke-5 (t_1 = 5). Nilai R/i berada di t = 4, sehingga PV = (R/i)·v^4 (bukan v^5!).</p>
  <ul>
    <li>Latihan: tentukan pangkat m bila pembayaran pertama di akhir tahun ke-3 (m = 2).</li>
    <li>Latihan: cek saat t_1 = 1 (m = 0 → R/i).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus perpetuitas tertunda.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 4D. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Salah mengonversi PV anuitas bertumbuh biasa ke jatuh tempo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kekeliruan mengganti R_1 menjadi R_1(1+g) alih-alih mengalikan PV dengan (1+i).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda ordinary dan due adalah menggeser waktu 1 periode lebih awal.</li>
    <li>Pengali konversi selalu (1 + i), bukan (1 + g).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memajukan seluruh arus kas satu periode berarti menghilangkan satu faktor diskonto v = 1/(1+i) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis PV_due = (1 + i) · PV_ord di setiap konversi.</p>
  <ul>
    <li>Jangan ubah nilai R_1.</li>
    <li>Kalikan hasil akhir PV_ord dengan (1 + i).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1=1.000, i=10%, g=4%, n=5. Salah: mengalikan 1,04. Benar: mengalikan 1,10 sehingga PV_due = 4.483,49.</p>
  <ul>
    <li>Latihan: buktikan pada kasus n = 1 bahwa PV_due = R_1 (karena PV_ord = R_1/(1+i)).</li>
    <li>Latihan: cek hasil salah jika dikali (1+g).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konversi posisi waktu pada anuitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi antara Bab 2D dan Bab 3C. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>F. Uji kewajaran cepat batas atas dan bawah hasil perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan cek kewajaran 10 detik: hasil PV bertumbuh harus berada di antara PV level dan n·R_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk g &gt; 0 dan i &gt; 0: PV_level &lt; PV_bertumbuh.</li>
    <li>Untuk g &lt; 0: PV_bertumbuh &lt; PV_level.</li>
    <li>Semua PV arus kas positif wajib &gt; 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan batas kewajaran menangkap 90% kesalahan tekan tombol kalkulator sebelum jawaban diserahkan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selalu hasil Anda terhadap PV anuitas level R_1·a_n.</p>
  <ul>
    <li>Hitung cepat R_1·a_n.</li>
    <li>Pastikan posisi PV_bertumbuh sesuai tanda g.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1=1.000, i=10%, n=5 memberi PV_level = 3.790,79. Maka PV dengan g = +4% wajib &gt; 3.790,79 (hasil benar 4.077,57, wajar!).</p>
  <ul>
    <li>Latihan: apakah hasil PV = 3.200 masuk akal untuk g = +4% di atas? (tidak, di bawah level!).</li>
    <li>Latihan: sebutkan batas bawah PV arus kas positif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 sebelum latihan intensif Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Standar kendali mutu akhir. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Anuitas Bertumbuh dan Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terstruktur mencakup PV/FV geometrika, kasus i = g, anuitas aritmetika naik/turun, dan dekomposisi tangga lengkap dengan kunci numerik terverifikasi. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Latihan PV geometrika (i &gt; g, i = g, dan g &gt; i)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketiga cabang rumus PV geometrika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: R_1=1.000, i=8%, g=3%, n=5.</li>
    <li>Soal 2: R_1=1.000, i=g=6%, n=5.</li>
    <li>Soal 3: R_1=1.000, i=5%, g=9%, n=4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga soal menguji pemilihan rumus tepat menurut hubungan i terhadap g (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan dulu relasi i vs g di baris pertama tiap jawaban.</p>
  <ul>
    <li>S1 pakai i &gt; g.</li>
    <li>S2 pakai i = g.</li>
    <li>S3 pakai g &gt; i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci terverifikasi: S1 = 4.220,35; S2 = 4.716,98; S3 = 4.032,79.</p>
  <ul>
    <li>Latihan: ubah ketiga soal menjadi anuitas jatuh tempo (kalikan 1+i).</li>
    <li>Latihan: cek kewajaran tiap hasil terhadap PV level.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Paket latihan PV geometrika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Latihan FV geometrika dan penentuan setoran awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penghitungan nilai akhir dan pencarian R_1 dari target dana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: R_1=2.000, i=9%, g=4%, n=6.</li>
    <li>Soal 2: target FV = 50.000, i=8%, g=3%, n=5, cari R_1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembalikan rumus FV menjadi kunci perencanaan tabungan bertahap (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor akumulasi terlebih dahulu untuk meminimalkan galat.</p>
  <ul>
    <li>S1: gunakan FV = R_1[(1+i)^n - (1+g)^n]/(i-g).</li>
    <li>S2: bagi target dengan faktor FV per 1 rupiah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci terverifikasi: S1 = 16.471,24; S2: faktor per 1 = 6,20 → R_1 = 8.063,11.</p>
  <ul>
    <li>Latihan: hitung setoran tahun ke-5 pada S2.</li>
    <li>Latihan: verifikasi S1 dengan PV × 1,09^6.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Paket latihan FV geometrika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 3. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Latihan anuitas aritmetika naik dan turun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantapkan penggunaan (Ia)_n, (Da)_n, dan rumus umum P + (t-1)Q.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: [200, 300, 400, 500], i=7%.</li>
    <li>Soal 2: [600, 500, 400, 300], i=7%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan jelas P dan Q menjamin akurasi aritmetika naik maupun turun (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi P = R_1 dan Q = R_2 - R_1.</p>
  <ul>
    <li>S1: P=200, Q=+100.</li>
    <li>S2: P=600, Q=-100.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci terverifikasi: S1 = 1.156,91; S2 = 1.552,85.</p>
  <ul>
    <li>Latihan: hitung FV masing-masing soal di t = 4.</li>
    <li>Latihan: cek mengapa S2 &gt; S1 meski keduanya berjumlah nominal 1.800 vs 1.400.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Paket latihan aritmetika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 8 dan Bab 10. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Latihan anuitas bertangga dan bunga berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan dekomposisi blok dengan faktor diskonto berantai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal: R = 400 (t=1,2 pada i_1=5%), R = 500 (t=3,4 pada i_2=8%).</li>
    <li>Hitung PV di t = 0 dan FV di t = 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memadukan teknik Bab 6B dan Bab 7A (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diskontokan segmen 2 ke t = 2 dengan 8%, lalu ke t = 0 dengan 5%.</p>
  <ul>
    <li>PV_1 = 400·a_{2,5%}.</li>
    <li>PV_2 = 500·a_{2,8%}·1,05^{-2}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci terverifikasi: PV_1 = 743,76, PV_2 = 808,74, Total PV = 1.552,50.</p>
  <ul>
    <li>Latihan: hitung FV = PV × 1,05^2 × 1,08^2.</li>
    <li>Latihan: cek manual dengan tabel saldo.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan gabungan bertangga &amp; bunga berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6–7. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan audit silang seluruh kunci Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi setiap jawaban dengan uji batas kewajaran dan cek penjumlahan manual singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kewajaran PV terhadap PV level.</li>
    <li>Uji identitas PV × faktor akumulasi = FV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin audit mandiri memastikan rumus maupun aritmatika keduanya akurat (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu sampel per jenis soal secara manual.</p>
  <ul>
    <li>Cek S1 13A terhadap level 1.000·a_{5,8%} = 3.992,71 (&lt; 4.212,35, sah!).</li>
    <li>Cek 13D PV_2 &gt; 0 dan &lt; 1.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh kunci 13A–D cocok eksak hingga 2 angka desimal terhadap perhitungan deret penuh.</p>
  <ul>
    <li>Latihan: ulangi salah satu soal dengan mengganti i menjadi 10%.</li>
    <li>Latihan: tulis catatan singkat satu kesalahan yang paling perlu dihindari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dan membuka latihan perpetuitas Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Kesiapan penuh menuju Bab 14. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Perpetuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih soal perpetuitas tetap, perpetuitas jatuh tempo, perpetuitas tertunda, model Gordon, serta perpetuitas dua tahap. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Latihan perpetuitas tetap dan yield tersirat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan PV = R/i dan i = R/PV pada skenario dana abadi dan saham preferen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: R=2.500/thn, i=5%.</li>
    <li>Soal 2: harga saham preferen 1.600, dividen tetap 128/thn.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal dasar memperkuat kecepatan evaluasi perpetuitas tetap (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung langsung tanpa pembulatan antara.</p>
  <ul>
    <li>S1: PV = 2.500/0,05.</li>
    <li>S2: i = 128/1.600.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: S1 = 50.000,00 (due: 52.500,00); S2 = 8,00%.</p>
  <ul>
    <li>Latihan: hitung modal S1 bila dibayar bulanan (Rp2.500/12 per bln, i=0,4%/bln).</li>
    <li>Latihan: jelaskan efek kenaikan i ke 10% pada PV S1 (turun separuh menjadi 25.000).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar perpetuitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 4A–C. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Latihan perpetuitas ditunda (deferred)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penentuan pangkat diskonto m = t_1 - 1 secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal: beasiswa kekal 5.000/thn, bayar pertama di t = 6, i = 8%.</li>
    <li>Hitung PV di t = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai lokal di t = 5 adalah R/i, lalu didiskontokan 5 periode ke t = 0 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu singkat menandai t = 5 dan t = 6.</p>
  <ul>
    <li>m = 6 - 1 = 5.</li>
    <li>PV_5 = 5.000 / 0,08 = 62.500.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: PV_0 = 62.500 / 1,08^5 = 42.536,45.</p>
  <ul>
    <li>Latihan: hitung ulang jika pembayaran pertama maju ke t = 3 (m = 2 → 53.583,68).</li>
    <li>Latihan: sebutkan mengapa bukan dibagi 1,08^6.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan penundaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 4D. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Latihan model Gordon (D_0 vs D_1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pembedaan tegas antara dividen terakhir D_0 dan dividen proyeksi D_1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: D_0 = 400, g = 5%, i = 11%.</li>
    <li>Soal 2: D_1 = 420, g = 5%, i = 11%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua soal sengaja dirancang menghasilkan jawaban identik untuk menegaskan relasi D_1 = D_0(1+g) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung D_1 dulu pada Soal 1.</p>
  <ul>
    <li>D_1 = 400 × 1,05 = 420.</li>
    <li>PV = 420 / (0,11 - 0,05).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: keduanya menghasilkan PV = 420 / 0,06 = 7.000,00.</p>
  <ul>
    <li>Latihan: hitung PV bila D_0 = 400, g = 3%, i = 11% (412/0,08 = 5.150,00).</li>
    <li>Latihan: cari imbal hasil tersirat bila harga pasar = 6.000 dan D_1 = 420, g = 5% (12,00%).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan Gordon.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5A–B. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Latihan perpetuitas bertumbuh dua tahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan valuasi dua tahap lengkap hingga nilai terminal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D_0 = 100, tumbuh 20% untuk tahun 1–2, lalu tumbuh 5% selamanya; i = 10%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji kombinasi tahap cepat dan nilai terminal Gordon (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung D_1, D_2, D_3, lalu TV_2.</p>
  <ul>
    <li>D_1 = 120, D_2 = 144, D_3 = 144×1,05 = 151,20.</li>
    <li>TV_2 = 151,20 / 0,05 = 3.024,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: PV = 120/1,10 + (144 + 3.024)/1,21 = 109,09 + 2.618,18 = 2.727,27.</p>
  <ul>
    <li>Latihan: hitung berapa persen PV berasal dari TV_2 (≈ 87,9%).</li>
    <li>Latihan: cek ulang D_3 memakai g_2 = 5% (bukan g_1 = 20%!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan dua tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5D. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Latihan perpetuitas aritmetika meningkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus P/i + Q/i^2 pada skenario pemeliharaan infrastruktur kekal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya pemeliharaan tahun ke-1 = 2.000, naik tetap 200/thn selamanya; i = 8%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan kesederhanaan perpetuitas aritmetika terhadap model Gordon (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua suku terpisah lalu jumlahkan.</p>
  <ul>
    <li>Modal dasar = 2.000 / 0,08 = 25.000.</li>
    <li>Modal kenaikan = 200 / 0,08^2 = 31.250.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: Total PV = 25.000 + 31.250 = 56.250,00.</p>
  <ul>
    <li>Latihan: hitung PV bila Q = 0 (25.000).</li>
    <li>Latihan: bandingkan dengan biaya tumbuh 10% (tidak konvergen!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 dan membuka soal cerita Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Lengkap mencakup seluruh keluarga perpetuitas. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Dana Pendidikan, Pensiun, dan Sewa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan tiga skenario perencanaan keuangan pribadi paling umum—dana pendidikan, tabungan pensiun terindeks inflasi, dan kontrak sewa—ke model anuitas bertumbuh. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Dana pendidikan kuliah dengan kenaikan biaya tahunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dana awal yang dibutuhkan saat ini untuk membiayai 4 tahun kuliah yang biayanya naik g% per tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tahun ke-1 = 20.000 (due di awal kuliah), naik 6%/thn selama 4 tahun.</li>
    <li>Bunga tabungan pendidikan i = 8%/thn.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aplikasi klasik anuitas bertumbuh jatuh tempo (PV_due) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV_ord lalu kalikan (1 + i).</p>
  <ul>
    <li>PV_ord = 72.041,75</li>
    <li>PV_due = PV_ord × 1,08.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: PV_due = 77.805,09.</p>
  <ul>
    <li>Latihan: hitung berapa biaya kuliah tahun ke-4 (23.820,32).</li>
    <li>Latihan: bandingkan terhadap total nominal 4 tahun (87.492,32).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi biaya kuliah hanya terjadi 4 tahun tanpa biaya hidup.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2D. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Rencana tabungan pensiun dengan setoran naik sesuai gaji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan setoran tahun pertama untuk mencapai target dana pensiun dengan kenaikan setoran 4%/thn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target FV = 500.000 dalam 20 tahun, bunga 8%/thn, setoran naik 4%/thn.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengurangi beban setoran muda dengan menyelaraskan kenaikan setoran terhadap gaji (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor FV per 1 lalu bagi target FV.</p>
  <ul>
    <li>F_g = (1,08^{20} - 1,04^{20}) / 0,04 = 61,75.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: R_1 = 500.000 / 61,75 = 8.097,71 per tahun.</p>
  <ul>
    <li>Latihan: bandingkan terhadap setoran level konstan (500.000 / 45,76 = 10.926,11).</li>
    <li>Latihan: hitung setoran tahun ke-20.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model tabungan bebas pajak.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Kontrak sewa gedung naik tetap nominal tiap tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua opsi pembayaran sewa 5 tahun: bayar sekaligus di muka vs cicil tahunan naik tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sewa tahun ke-1 = 100.000, naik tetap 10.000/thn selama 5 tahun, diskonto i = 8%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan rumus aritmetika Bab 8B untuk pengambilan keputusan tunai vs bertahap (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan PV kontrak cicil terhadap tawaran bayar di muka.</p>
  <ul>
    <li>P = 100.000, Q = 10.000, i = 8%, n = 5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: PV_ord = 472.995,26. Jika dibayar awal tahun (due), PV_due = 510.834,88.</p>
  <ul>
    <li>Latihan: jika pemilik menawarkan bayar lunas Rp460.000 di awal, opsi mana lebih hemat? (bayar lunas dibanding PV_due!).</li>
    <li>Latihan: cek total nominal 5 tahun (Rp600.000).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya pemeliharaan dan pajak sewa.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 8B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Dana abadi beasiswa tahunan yang menyesuaikan inflasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan modal endowment yang cukup membiayai beasiswa naik 3%/thn selamanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beasiswa tahun depan = 50.000, inflasi g = 3%, imbal hasil dana abadi i = 7%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan langsung perpetuitas bertumbuh model Gordon (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_1 / (i - g).</p>
  <ul>
    <li>i - g = 0,07 - 0,03 = 0,04.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: Modal awal wajib = 50.000 / 0,04 = 1.250.000,00.</p>
  <ul>
    <li>Latihan: bandingkan dengan modal tanpa penyesuaian inflasi (50.000 / 0,07 = 714.285,71).</li>
    <li>Latihan: jelaskan arti selisih modal Rp535.714,29.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi imbal hasil bersih konstan 7%.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5A. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi batas asumsi soal cerita keuangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sensitivitas jawaban terhadap perubahan inflasi, imbal hasil, dan pajak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji skenario bunga turun 1%.</li>
    <li>Catat dampak biaya administrasi/pajak atas hasil investasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan keuangan nyata menuntut rentang skenario (dasar, optimistis, konservatif) alih-alih satu angka tunggal (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu catatan risiko utama pada setiap rekomendasi akhir.</p>
  <ul>
    <li>Bandingkan hasil i = 7% vs i = 6% pada Subbab 15D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Subbab 15D, bila imbal hasil bersih turun 1% saja dari 7% ke 6%, modal wajib melonjak dari 1.250.000 menjadi 50.000/0,03 = 1.666.666,67 (+33,3%!).</p>
  <ul>
    <li>Latihan: hitung kenaikan modal pada Subbab 15D bila inflasi naik 1% menjadi 4% (sama: 1.666.666,67!).</li>
    <li>Latihan: simpulkan risiko terbesar dana abadi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum analisis jangka panjang Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan nalar pengambilan keputusan. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Nilai saat n Besar dan Sensitivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji perilaku asimtotik rumus anuitas bertumbuh saat n membesar serta sensitivitas hasil terhadap spread (i - g). Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Konvergensi PV anuitas bertumbuh menuju perpetuitas bertumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kecepatan konvergensi PV_n menuju R_1/(i - g) saat i &gt; g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa nilai = (R_1/(i-g)) · ((1+g)/(1+i))^n.</li>
    <li>Makin besar (i - g), makin cepat konvergensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk i &gt; g, rasio PV_n / PV_∞ tepat sama dengan 1 - q^n dengan q = (1+g)/(1+i) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai q^n pada n = 10, 20, dan 50.</p>
  <ul>
    <li>i=10%, g=4% → q = 0,9455.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 20: q^{20} = 0,3257 (67,4% tercapai). Pada n = 50: q^{50} = 0,0608 (93,9% tercapai).</p>
  <ul>
    <li>Latihan: hitung porsi tercapai pada n = 10 (42,9%).</li>
    <li>Latihan: bandingkan kecepatan bila g = 0% (q = 0,9091, jauh lebih cepat!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku ketat saat i &gt; g.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan Bab 5. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas spread tipis pada n panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati bahaya ketidakstabilan angka saat selisih (i - g) mendekati nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada i = 7% dan g = 6%, spread hanya 1%.</li>
    <li>Kecilnya perubahan g sebesar 0,5% dapat mengubah PV sangat tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas relatif PV perpetuitas bertumbuh sebesar 1/(i - g) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rentang PV pada g = 5,5%, 6,0%, dan 6,5% untuk R_1 = 100, i = 7%.</p>
  <ul>
    <li>g=5,5%: PV=6.666,67.</li>
    <li>g=6,0%: PV=10.000,00.</li>
    <li>g=6,5%: PV=20.000,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hanya bergeser +0,5% pada g, nilai melonjak 2× lipat dari 10.000 menjadi 20.000!</p>
  <ul>
    <li>Latihan: hitung PV bila g = 5,0% (5.000,00).</li>
    <li>Latihan: sebutkan mengapa valuator konservatif memakai g terminal moderat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah overvaluasi aset. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Mengukur porsi kontribusi periode awal vs akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan lokasi nilai antara anuitas menurun, level, dan bertumbuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anuitas menurun: nilai terkonsentrasi di tahun-tahun awal.</li>
    <li>Anuitas bertumbuh: nilai terkonsentrasi di tahun-tahun akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi waktu arus kas menentukan seberapa tahan aset terhadap perubahan suku bunga (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio PV(5 thn pertama) / PV(10 thn).</p>
  <ul>
    <li>R_1=100, i=8%, g=5%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total PV 10 thn = 818,36; 5 thn pertama = 437,95 (~53,6% dari nilai total).</p>
  <ul>
    <li>Latihan: hitung rasio yang sama untuk anuitas level g = 0% (~59,5%).</li>
    <li>Latihan: tafsirkan mengapa rasio g=5% lebih kecil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dasar intuitif bagi konsep durasi Macauley.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke analisis risiko obligasi. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Efek perubahan i sebesar ±1% pada kedua model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan elastisitas harga terhadap guncangan suku bunga pada perpetuitas tetap vs bertumbuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada g = 0%, i = 10%→9% menaikkan PV +11,1%.</li>
    <li>Pada g = 5%, i = 10%→9% menaikkan PV +25,0%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perpetuitas bertumbuh jauh lebih rentan terhadap kenaikan suku bunga dibanding perpetuitas tetap (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase perubahan (PV_baru - PV_lama) / PV_lama.</p>
  <ul>
    <li>Tetap: 1/0,09 vs 1/0,10.</li>
    <li>Bertumbuh: 1/0,04 vs 1/0,05.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika suku bunga naik 10%→11%, perpetuitas tetap turun -9,1%, sedangkan perpetuitas bertumbuh g=5% anjlok -16,7%!</p>
  <ul>
    <li>Latihan: hitung penurunan bila g = 7% saat i naik 10%→11% (-25,0%!).</li>
    <li>Latihan: rangkum aturan hubungan antara g dan sensitivitas bunga.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pola risiko suku bunga dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian kuantitatif Bab 16. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan pedoman konservatif dalam proyeksi n besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tiga aturan praktis saat memodelkan arus kas jangka sangat panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Jangan menetapkan g jangka panjang melebihi inflasi + pertumbuhan riil wajar.</li>
    <li>2. Selalu laporkan tabel sensitivitas ±1% untuk i dan g.</li>
    <li>3. Cek apakah porsi nilai terminal sudah wajar (&lt; 80% bila memungkinkan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin asumsi konservatif melindungi hasil valuasi dari bias optimisme berlebih (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan catatan rentang i dan g pada setiap kesimpulan valuasi.</p>
  <ul>
    <li>Tampilkan nilai tengah dan rentang bawah–atas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pelaporan baik: 'Nilai modal berkisar Rp1,00–1,67 juta (skenario dasar Rp1,25 juta pada i=7%, g=3%)'.</p>
  <ul>
    <li>Latihan: buat pelaporan rentang serupa untuk salah satu soal Bab 15.</li>
    <li>Latihan: identifikasi parameter paling sensitif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum sintesis Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Standar penyajian profesional. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Anuitas Bertumbuh dan Tetap</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan anuitas level, anuitas bertumbuh, dan perpetuitas dalam satu masalah utuh menggunakan prinsip aditivitas nilai waktu uang. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Pola arus kas hibrida: level lalu bertumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai proyek yang menghasilkan kas konstan 3 tahun pertama lalu tumbuh 5%/thn selama 4 tahun berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok 1: R = 1.000 pada t = 1..3 (level).</li>
    <li>Blok 2: tumbuh 5% mulai t = 4..7 (R_4 = 1.050).</li>
    <li>PV total = PV_1 + PV_2 · v^3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan blok menurut perubahan aturan pertumbuhan menjaga perhitungan tetap bersih dan mudah diverifikasi (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik Blok 2 ke t = 3 terlebih dahulu, lalu diskontokan 3 tahun ke t = 0.</p>
  <ul>
    <li>Hitung PV_1 = 1.000·a_{3,8%}.</li>
    <li>Hitung PV_2 lokal = pv_geom(1050, 0.08, 0.05, 4).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci pada i = 8%: PV_1 = 2.577,10, PV_2 di t=0 = 2.960,86, Total = 5.537,96.</p>
  <ul>
    <li>Latihan: cek nilai R_7 (1.215,51).</li>
    <li>Latihan: jumlahkan manual t = 1..7 untuk verifikasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pola hibrida dua fase hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan model tiga fase pada Subbab 17B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Pola tiga fase: tumbuh cepat, tetap, lalu perpetuitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun jadwal nilai aset lengkap dengan tiga segmen waktu berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (t=1..2): tumbuh 10%.</li>
    <li>Fase 2 (t=3..4): datar (level).</li>
    <li>Fase 3 (t=5..∞): perpetuitas tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi mundur dari Fase 3 ke Fase 1 selalu aman digunakan untuk berapa pun banyaknya segmen (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai dari kanan ke kiri pada titik pergantian fase.</p>
  <ul>
    <li>TV_4 = R_5 / i.</li>
    <li>Diskontokan TV_4 dan Fase 2 ke t = 2, lalu ke t = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (R_1=100, i=10%): R_2=110, R_3=R_4=R_5=110. TV_4 = 110/0,10 = 1.100. PV = 100/1,1 + 110/1,21 + 110/1,331 + (110+1.100)/1,4641 = 90,91 + 90,91 + 82,64 + 826,45 = 1.090,91.</p>
  <ul>
    <li>Latihan: cek apakah hasil lebih sederhana bila disadari R_2..∞ adalah perpetuitas tetap 110 mulai t=2 (100/1,1 + 1.100/1,1 = 1.090,91!).</li>
    <li>Latihan: hargai kekuatan penyederhanaan pola.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh gabungan tiga fase.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji fleksibilitas pemikiran model. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan arus masuk bertumbuh dengan arus keluar tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai sekarang bersih (PV bersih) dari selisih arus masuk naik dan biaya tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV_bersih = PV_masuk(geometrika) - PV_keluar(level).</li>
    <li>Mudah dibandingkan langsung tanpa membuat tabel panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip linearitas memungkinkan perhitungan PV bersih dengan mengurangkan langsung kedua rumus tertutup (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanggal fokus dan tingkat diskonto i sama pada kedua komponen.</p>
  <ul>
    <li>Hitung PV masuk.</li>
    <li>Hitung PV keluar lalu kurangkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (i = 8%, n = 5): pendapatan R_1 = 1.000 tumbuh 6%/thn; biaya tetap 800/thn. PV_masuk = 4.461,31, PV_keluar = 3.194,17, PV_bersih = 1.267,14.</p>
  <ul>
    <li>Latihan: cek tahun berapa pendapatan pertama melampaui biaya (sudah sejak tahun 1: 1.000 &gt; 800).</li>
    <li>Latihan: bandingkan jika biaya ikut naik 3%/thn.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>NPV proyek lengkap dengan investasi awal I_0 menjadi ranah Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke evaluasi proyek. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Rekonsiliasi nilai sekarang terhadap nilai akhir gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan konsistensi perhitungan gabungan lewat identitas FV_total = PV_total · (1+i)^n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap metode benar wajib memenuhi FV = PV(1+i)^n.</li>
    <li>Satu perbedaan besar berarti ada satu blok yang salah pangkat diskonto.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji identitas PV–FV adalah alat audit paling ampuh untuk masalah arus kas multi-blok (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung FV langsung masing-masing blok lalu cocokkan dengan PV_total·(1+i)^n.</p>
  <ul>
    <li>Gunakan data contoh Subbab 17C.</li>
    <li>Bandingkan FV_masuk - FV_keluar terhadap PV_bersih·1,08^5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: PV_bersih = 1.267,14; dikali 1,08^5 = 1.861,84 (cocok persis dengan FV_masuk - FV_keluar!).</p>
  <ul>
    <li>Latihan: lakukan cek serupa untuk Subbab 17A.</li>
    <li>Latihan: jadikan ini langkah penutup wajib soal multi-fase.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian menuju kajian kasus Bab 18. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan batas transisi ke Buku 09 (Arus Kas Umum)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan suatu masalah tidak lagi efisien diselesaikan sebagai gabungan anuitas dan harus berpindah ke Buku 09.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola bersegmen rapi ≤ 3 blok → Buku 08.</li>
    <li>Arus kas berubah acak setiap tahun tanpa pola → Buku 09.</li>
    <li>Persamaan nilai dengan tanggal fokus fleksibel → Buku 09.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode tepat menyeimbangkan efisiensi rumus tertutup dengan fleksibilitas arus kas bebas (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai apakah jumlah blok dekomposisi sudah melebihi jumlah periode itu sendiri.</p>
  <ul>
    <li>Jika blok ≤ 3 → pakai rumus Buku 08.</li>
    <li>Jika acak → tabel arus kas Buku 09.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus kas proyek [−1.000, 180, 420, 310, 650, 90] sebaiknya langsung memakai Buku 09.</p>
  <ul>
    <li>Latihan: arahkan proyek dengan 2 blok teratur ke buku tepat (Buku 08).</li>
    <li>Latihan: sebutkan judul Buku 09 (Arus Kas Umum dan Persamaan Nilai).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terakhir Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi mulus ke Buku 09. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Valuasi Dana Abadi Bertumbuh</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memadukan seluruh keterampilan Buku 08 dalam satu kajian kasus lengkap: merancang dan mengaudit dana abadi (endowment) kampus dengan beasiswa bertumbuh, jeda dua tahun pembangunan, serta uji sensitivitas. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi kebutuhan dana abadi dan asumsi finansial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan seluruh parameter kasus secara eksplisit sebelum memulai perhitungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beasiswa pertama Rp100 juta cair akhir tahun ke-3 (jeda 2 tahun persiapan).</li>
    <li>Naik 4%/thn selamanya mengikuti inflasi pendidikan.</li>
    <li>Imbal hasil investasi dana abadi i = 8%/thn bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh angka kasus berada dalam kondisi konvergensi sah karena i = 8% &gt; g = 4% (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat parameter (R_3, g, i, t_1) pada satu blok spesifikasi.</p>
  <ul>
    <li>t_1 = 3, maka penundaan m = 2.</li>
    <li>R_3 = 100 juta, g = 4%, i = 8%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Struktur: tidak ada penarikan di t = 1 dan t = 2; penarikan mulai t = 3 (100 juta), t = 4 (104 juta), t = 5 (108,16 juta), dst.</p>
  <ul>
    <li>Latihan: tulis nilai penarikan di t = 6 (112,49 juta).</li>
    <li>Latihan: cek apakah i &gt; g terpenuhi (ya, spread 4%).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi bebas pajak dan imbal hasil konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Masukan bagi perhitungan modal di Subbab 18B. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung modal awal wajib pada t = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah modal endowment yang harus dihimpun saat ini agar dana abadi berjalan selamanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai lokal di t = 2: PV_2 = R_3 / (i - g) = 100 / 0,04 = 2.500 juta.</li>
    <li>Diskontokan 2 periode ke t = 0: PV_0 = 2.500 / 1,08^2 = 2.143,35 juta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi model Gordon dan penundaan m = 2 langsung menghasilkan kebutuhan modal t = 0 secara eksak (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai lokal tepat 1 tahun sebelum beasiswa pertama cair.</p>
  <ul>
    <li>PV_2 = 100 / 0,04 = 2.500 juta.</li>
    <li>PV_0 = 2.500 / 1,1664 = 2.143,35 juta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi saldo: t=0: 2.143,35 → t=1: 2.314,81 → t=2: 2.500,00 → t=3: 2.500×1,08 - 100 = 2.600,00 (= tepat 104 / 0,04!).</p>
  <ul>
    <li>Latihan: verifikasi saldo akhir t = 4 setelah penarikan 104 juta (2.704 juta = tepat 108,16 / 0,04!).</li>
    <li>Latihan: tafsirkan mengapa saldo pokok harus terus naik 4%/thn.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi saldo rekursif mengonfirmasi keberlanjutan tak terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan dengan uji skenario pada Subbab 18C. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Alternatif penghimpunan dana lewat setoran tahunan (t = 0..2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berapa donasi tahunan rata selama 3 kali setor agar mencapai target saldo 2.500 juta di t = 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alternatif: donatur menyetor 3 kali (t = 0, 1, 2) alih-alih sekaligus.</li>
    <li>Gunakan faktor FV anuitas level s_{3, 8%} = 3,2464.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memecah penggalangan dana ke beberapa termin tetap memanfaatkan target PV_2 = 2.500 juta sebagai jangkar (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi target FV di t = 2 dengan s_{3, 8%}.</p>
  <ul>
    <li>s_{3, 8%} = (1,08^3 - 1)/0,08 = 3,2464.</li>
    <li>Setoran = 2.500 / 3,2464.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: donasi tahunan = 770,08 juta per tahun di t = 0, 1, 2 (total nominal 2.310,25 juta, lebih kecil dari 2.500 juta karena bunga kerja selama masa tunggu).</p>
  <ul>
    <li>Latihan: cek saldo di t = 2: 770,08×1,08^2 + 770,08×1,08 + 770,08 = 2.500,00 juta.</li>
    <li>Latihan: bandingkan dengan menyetor sekaligus 2.143,35 juta di t = 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya satu opsi pembiayaan alternatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterhubungan kembali ke anuitas level. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas terhadap perubahan imbal hasil dan inflasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketahanan dana abadi saat imbal hasil turun 1% atau inflasi naik 1%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spread dasar = 8% - 4% = 4% → PV_0 = 2.143,35 juta.</li>
    <li>Spread turun ke 3% (i=7%, g=4%) → PV_2 = 3.333,33 juta.</li>
    <li>Spread naik ke 5% (i=9%, g=4%) → PV_2 = 2.000,00 juta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan spread 1% meningkatkan kebutuhan modal lokal sebesar +33,3%, menegaskan risiko utama dana abadi jangka panjang (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel tiga skenario untuk dilaporkan kepada pengurus yayasan.</p>
  <ul>
    <li>Konservatif (i=7%, g=4%): PV_0 = 2.911,46 juta.</li>
    <li>Dasar (i=8%, g=4%): PV_0 = 2.143,35 juta.</li>
    <li>Optimistis (i=9%, g=4%): PV_0 = 1.683,36 juta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang modal t = 0 yang harus disiapkan agar aman berada di kisaran 1,68–2,91 miliar rupiah (titik dasar 2,14 miliar).</p>
  <ul>
    <li>Latihan: hitung PV_2 bila inflasi melonjak ke 6% pada i = 8% (5.000 juta!).</li>
    <li>Latihan: sarankan satu kebijakan cadangan (mis. plafon kenaikan beasiswa maks 4%).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis skenario diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan simpulan akhir pada Subbab 18E. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Rangkuman kesiapan dan penutup Buku 08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan hasil kajian kasus dan menegaskan peralihan menuju Buku 09 (Arus Kas Umum dan Persamaan Nilai).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh tujuan kasus tercapai: modal dasar 2.143,35 juta terverifikasi berkelanjutan.</li>
    <li>Keterbatasan model: imbal hasil riil di pasar berfluktuasi setiap tahun.</li>
    <li>Buku berikutnya (Buku 09) menangani arus kas tidak berpola dan penyeimbangan persamaan nilai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kajian kasus ini merangkum seluruh pilar Buku 08: pertumbuhan geometrika, penundaan waktu, perpetuitas Gordon, verifikasi saldo, dan analisis sensitivitas (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Akhiri buku dengan tabel ringkas parameter akhir dan rekomendasi praktis.</p>
  <ul>
    <li>Catat batas asumsi bebas pajak &amp; bunga tetap.</li>
    <li>Arahkan pembaca ke Buku 09 untuk kasus arus kas bebas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga capaian utama Buku 08 telah tuntas: (1) menguasai rumus tertutup aritmetika/geometrika, (2) menilai perpetuitas secara sah, dan (3) mengaudit hasil melalui verifikasi saldo dan uji sensitivitas.</p>
  <ul>
    <li>Latihan: susun satu refleksi perbedaan utama Buku 06, Buku 08, dan Buku 09.</li>
    <li>Latihan: simpan daftar rumus utama untuk referensi Buku 09–10.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumpun 02 Buku 08 langsung ke Buku 09. Sumber: Broverman (2017).</p>

  </details>

</details>
