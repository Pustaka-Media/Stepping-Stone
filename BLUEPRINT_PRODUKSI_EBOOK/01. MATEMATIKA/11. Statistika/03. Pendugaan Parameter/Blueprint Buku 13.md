<h1>Selang Kepercayaan untuk Proporsi, Selisih, dan Varians</h1>

<p>Cetak biru ini merancang buku <strong>Selang Kepercayaan untuk Proporsi, Selisih, dan Varians</strong> (Buku 13, Cabang 11. Statistika, Rumpun 03. Pendugaan Parameter). Buku ini memperluas fondasi selang kepercayaan satu rata-rata (Buku 12) ke seluruh parameter inferensial utama tingkat S1: proporsi populasi (Wald, Agresti–Coull, Wilson, Aturan 3), perencanaan ukuran sampel proporsi, selisih dua rata-rata independen (sampel besar z, pooled t, Welch t), selisih data berpasangan (paired t), beda dua proporsi (Wald &amp; Agresti–Caffo), varians dan simpangan baku (χ²), serta nisbah dua varians (F), dilengkapi pohon keputusan, daftar kesalahan umum, latihan terpadu, kajian kasus dua mesin, dan literasi pembacaan keluaran perangkat lunak.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Konsep dasar selang kepercayaan, tafsiran frequentist, dan selang satu rata-rata berada pada Buku 12. Pengujian hipotesis formal (uji z, t, proporsi, χ², F, nilai-p, dan kuasa uji) berada pada Rumpun 04. Kode pemrograman R/Python untuk grafik dan otomatisasi berada pada bidang Ilmu Komputer.</p>

<h2>Daftar Bab Buku 13</h2>
<ol>
<li>Bab 1: Selang kepercayaan proporsi (6 subbab)</li>
<li>Bab 2: Selang proporsi dengan koreksi (5 subbab)</li>
<li>Bab 3: Menentukan ukuran contoh untuk proporsi (5 subbab)</li>
<li>Bab 4: Selang selisih dua rerata contoh besar (6 subbab)</li>
<li>Bab 5: Selang selisih dua rerata contoh kecil (5 subbab)</li>
<li>Bab 6: Selang selisih berpasangan (5 subbab)</li>
<li>Bab 7: Selang beda dua proporsi (6 subbab)</li>
<li>Bab 8: Selang varians dan simpangan baku (5 subbab)</li>
<li>Bab 9: Selang nisbah dua varians (5 subbab)</li>
<li>Bab 10: Memilih rumus yang tepat (5 subbab)</li>
<li>Bab 11: Tabel rumus selang (5 subbab)</li>
<li>Bab 12: Kesalahan umum selang khusus (5 subbab)</li>
<li>Bab 13: Latihan proporsi (6 subbab)</li>
<li>Bab 14: Latihan selisih rerata (5 subbab)</li>
<li>Bab 15: Soal cerita perbandingan dua kelas (5 subbab)</li>
<li>Bab 16: Menaksir selisih nyata (5 subbab)</li>
<li>Bab 17: Selang dan keputusan anggaran (5 subbab)</li>
<li>Bab 18: Kajian kasus selang beda dua mesin (5 subbab)</li>
<li>Bab 19: Menyusun selang dari keluaran perangkat (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Selang kepercayaan proporsi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperluas konsep selang kepercayaan Buku 12 ke parameter proporsi populasi p menggunakan pendekatan Normal (selang Wald) beserta syarat ukuran sampelnya.</p>

  <details>
  <summary><h3>A. Penduga proporsi p̂ dan galat baku √(p̂(1−p̂)/n)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang kepercayaan Wald p̂ ± z_{α/2}·√(p̂(1−p̂)/n) untuk proporsi populasi p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi p populasi vs. p̂ = x/n sampel</li>
    <li>Penggunaan galat baku taksiran SE = √(p̂(1−p̂)/n)</li>
    <li>Syarat keberhasilan–kegagalan np̂ ≥ 10 dan n(1−p̂) ≥ 10</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat x keberhasilan dalam n percobaan Bernoulli independen, maka penduga titik proporsi adalah p̂ = x/n dan selang Wald 100(1 − α)% adalah p̂ ± z_{α/2}·√(p̂(1−p̂)/n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek syarat np̂ ≥ 10 dan n(1−p̂) ≥ 10 → hitung SE → kalikan z_{α/2} → sajikan [L, U] (dibatasi pada [0, 1]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei n = 200 mahasiswa mendapati x = 120 menyukai jadwal pagi (p̂ = 0,60). Cek: np̂=120 ≥ 10, n(1−p̂)=80 ≥ 10. SE = √(0,6×0,4/200) = 0,0346. CI 95% = 0,60 ± 0,0679 = [0,5321; 0,6679] (53,2%–66,8%). Latihan: hitung CI 90% untuk data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika np̂ atau n(1−p̂) &lt; 10, gunakan koreksi Agresti–Coull atau Wilson pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep umum selang-z Buku 12 Bab 4 ke data kategorik biner. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat pada SE sehingga memakai p̂(1−p̂)/n langsung.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa syarat np̂ dan n(1−p̂) sebelum memakai Wald</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan hampiran Normal gagal bekerja pada proporsi ekstrem mendekati 0 atau 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku cakupan Wald memburuk saat p dekat 0,05 atau 0,95</li>
    <li>Gejala keluar batas fisik [L &lt; 0 atau U &gt; 1]</li>
    <li>Kewajiban beralih ke Bab 2 saat n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang umum kelayakan selang Wald adalah min(x, n − x) ≥ 10 (atau ≥ 15 menurut beberapa penulis konservatif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah sukses x dan gagal n − x terlebih dahulu sebelum memakai rumus p̂ ± z·SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2 cacat dari n = 20 unit (p̂ = 0,10), syarat gagal (x = 2 &lt; 10). Selang Wald 95% menghasilkan [−0,0315; 0,2315] — batas bawah negatif mustahil untuk proporsi! Latihan: tentukan apakah Wald layak untuk x = 12, n = 40.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi batas kelayakan Normal; alternatif akurat dibahas pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan penerapan rumus di Bab 12A. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong batas bawah negatif menjadi 0 saja lalu mengklaim cakupan tetap tepat 95%.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa selang proporsi memakai z, bukan t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa selang proporsi standar tidak memakai distribusi t Student.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ragam Bernoulli σ² = p(1−p) sepenuhnya ditentukan oleh p sendiri</li>
    <li>Tidak ada parameter σ independen kedua seperti pada data kontinu</li>
    <li>Penggantian σ dengan √(p̂(1−p̂)) bersifat asimtotik Normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena data biner hanya memiliki satu parameter p, distribusi pendekatan bakunya adalah Normal baku Z (atau skor Wilson), bukan distribusi t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan z_{α/2} (1,6449; 1,9600; 2,5758) pada rumus selang proporsi sampel besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 200 dengan p̂ = 0,60, tidak ada parameter varians bebas untuk ditaksir terpisah, sehingga nilai kritis 95% tetap z_{0,025} = 1,9600. Latihan: jelaskan mengapa syarat ukuran sampel lebih ketat pada proporsi dekat 0,02 dibanding 0,50.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuitif; uji eksak Clopper–Pearson berbasis Binomial berada di luar lingkup S1 dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan Bab 1 Buku 13 dari Bab 5 Buku 12. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari nilai t_{0,025, n−1} saat mengerjakan selang proporsi.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan margin galat proporsi dalam poin persen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis kalimat tafsiran selang kepercayaan proporsi yang jernih dalam satuan persen maupun poin persen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda 5 poin persen dari perubahan relatif 5%</li>
    <li>Penyajian lazim berita: '60% ± 6,8 poin persen'</li>
    <li>Tafsiran frequentist tetap berlaku pada prosedur berulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin galat proporsi ME = z_{α/2}·√(p̂(1−p̂)/n) lazim dilaporkan dalam poin persen (×100%) di samping batas [L, U].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi batas bawah dan atas ke persen satu desimal bila n ≤ 1.000.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari CI [0,5321; 0,6679], tulis: 'Dengan kepercayaan 95%, proporsi seluruh mahasiswa yang menyukai jadwal pagi diperkirakan antara 53,2% dan 66,8% (60,0% ± 6,8 poin persen).' Latihan: ubah CI [0,185; 0,275] ke format poin persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan survei publik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan disiplin komunikasi Buku 12 Bab 2E. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan '60% ± 6,8%' dengan maksud 6,8% dari 60% (seharusnya poin persen absolut).</p>

  </details>

  <details>
  <summary><h3>E. Selang proporsi dengan koreksi populasi berhingga (FPC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan faktor √((N−n)/(N−1)) bila survei proporsi tanpa pengembalian mencakup &gt; 5% populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat n/N &gt; 0,05</li>
    <li>Efek mempersempit margin galat survei lokal</li>
    <li>Contoh pemilu lingkungan/kampus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_FPC = √(p̂(1−p̂)/n) · √((N − n)/(N − 1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n/N terlebih dahulu; kalikan FPC hanya jika melampaui 0,05.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei n = 200 dari N = 800 mahasiswa (25% &gt; 5%): FPC = √(600/799) = 0,8666. ME turun dari 0,0679 menjadi 0,0588 (±5,9 poin persen). Latihan: hitung FPC untuk n = 100 dari N = 500.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel acak tanpa pengembalian.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan FPC rata-rata Buku 12 Bab 4D. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan FPC ketika menyurvei separuh dari seluruh populasi kecil.</p>

  </details>

  <details>
  <summary><h3>F. Latihan cepat dan uji kelayakan Wald pada tiga kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengecekan syarat np̂ ≥ 10 dan perhitungan CI proporsi pada tiga proporsi berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus p̂ = 0,50 (n = 100)</li>
    <li>Kasus p̂ = 0,15 (n = 200)</li>
    <li>Kasus p̂ = 0,04 (n = 50 → gagal Wald!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit syarat wajib dilakukan sebelum menghitung satu angka pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa x dan n − x; hitung CI hanya pada kasus yang lolos, dan arahkan kasus gagal ke Bab 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus 1: x=50, n=100 → SE=0,0500, CI 95%=[0,4020; 0,5980]. Kasus 3: x=2, n=50 → x &lt; 10, wajib gunakan metode Wilson/Agresti–Coull (Bab 2). Latihan: hitung Kasus 2 (x=30, n=200).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar sebelum koreksi Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1A ke Bab 2. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap melaporkan selang Wald pada kasus p̂ = 0,04, n = 50.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Selang proporsi dengan koreksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas metode perbaikan selang proporsi ketika n kecil atau p dekat 0/1: metode Agresti–Coull (plus-four), selang skor Wilson, dan catatan koreksi kontinuitas.</p>

  <details>
  <summary><h3>A. Metode Agresti–Coull (plus-four) untuk hitung manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan koreksi sederhana tambah 2 sukses dan 2 gagal agar cakupan aktual jauh lebih stabil mendekati 95%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus p̃ = (x + 2)/(n + 4) pada taraf 95%</li>
    <li>Generalisasi z²/2 sukses dan z²/2 gagal untuk taraf bebas</li>
    <li>Jaminan selalu berada di dalam [0, 1] lebih baik daripada Wald</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode Agresti–Coull (plus-four) menambahkan 2 pengamatan sukses dan 2 gagal buatan (total ñ = n + 4) sebelum menerapkan rumus Wald standar pada taraf 95%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p̃ = (x+2)/(n+4), SE_AC = √(p̃(1−p̃)/(n+4)), lalu sajikan p̃ ± z_{α/2}·SE_AC (pangkas ke [0, 1] jika masih melewati batas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2, n = 20 (kasus gagal Wald Bab 1B): p̃ = 4/24 = 0,1667, SE_AC = 0,0761. CI 95% Agresti–Coull = [0,0176; 0,3158] (bandingkan Wald [−0,0315; 0,2315]!). Latihan: hitung CI 95% plus-four untuk x = 0, n = 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat direkomendasikan untuk perhitungan tangan pada n ≥ 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi solusi langsung bagi kegagalan Wald Bab 1B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan 4 ke penyebut tanpa menambahkan 2 ke pembilang.</p>

  </details>

  <details>
  <summary><h3>B. Selang skor Wilson (Wilson score interval)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang skor Wilson yang bebas masalah batas negatif/lebih dari 1 dan menjadi standar emas perangkat lunak modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari pembalikan |(p̂ − p)/√(p(1−p)/n)| ≤ z_{α/2}</li>
    <li>Titik pusat sedikit tertarik ke arah 0,50 (shrinkage)</li>
    <li>Bentuk asimetris alami dekat 0 atau 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang Wilson memiliki pusat (p̂ + z²/(2n))/(1 + z²/n) dan setengah lebar [z/(1+z²/n)]·√(p̂(1−p̂)/n + z²/(4n²)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor penyebut D = 1 + z²/n, pusat, dan setengah lebarnya; tidak pernah menghasilkan batas di luar [0, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2, n = 20 (p̂ = 0,10, z = 1,9600): D = 1,1921, pusat = 0,1645, setengah lebar = 0,1366, sehingga CI 95% Wilson = [0,0279; 0,3010] — selalu positif dan akurat! Latihan: bandingkan lebar Wilson vs. Agresti–Coull pada x=2, n=20.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus eksak tanpa koreksi kontinuitas; varian koreksi Yates disinggung di Bab 2C.</p>

  <h4>Keterkaitan</h4>
  <p>Standar baku fungsi prop.test tanpa koreksi di perangkat lunak. Sumber: Casella &amp; Berger (2002, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik tengah selang Wilson selalu sama persis dengan p̂.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi kontinuitas (±0,5/n) dan aturan nol sukses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal koreksi kontinuitas untuk pendekatan Binomial→Normal serta 'Aturan 3' saat x = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan ±0,5/n memperlebar ME agar lebih konservatif</li>
    <li>Aturan praktis 3/n ketika x = 0 (batas atas 95% ≈ 3/n)</li>
    <li>Kapan cukup pakai Wilson alih-alih koreksi kontinuitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila dalam n percobaan tidak ditemukan satu pun kejadian (x = 0), batas atas kepercayaan 95% pendekatan eksak memenuhi p ≤ 1 − 0,05^{1/n} ≈ 3/n (Rule of Three).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x = 0 dan n ≥ 30, taksir batas atas 95% langsung dengan 3/n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 100 pasien uji coba obat, tidak satu pun mengalami efek samping berat (x = 0). Risiko sejati belum tentu 0%: batas atas 95% ≈ 3/100 = 3% (eksak 1 − 0,05^{1/100} = 2,95%). Latihan: hitung batas atas 95% bila x = 0 dari n = 60 produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan 3 khusus taraf 95% dan x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman penting dalam uji keselamatan &amp; mutu nol-cacat. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'risiko pasti 0%' hanya karena 0 kejadian muncul dalam 50 sampel.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan cakupan: Wald vs. Agresti–Coull vs. Wilson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketiga metode dari sisi kemudahan hitung manual, jaminan rentang [0, 1], dan akurasi cakupan empiris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wald: termudah tetapi gagal pada p ekstrem atau n kecil</li>
    <li>Agresti–Coull: hampir semudah Wald dengan cakupan jauh lebih baik</li>
    <li>Wilson: paling akurat &amp; standar emas perangkat lunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sampel kecil dan p mendekati 0 atau 1, Wilson dan Agresti–Coull menjaga tingkat cakupan aktual dekat 95%, sedangkan Wald sering anjlok di bawah 85%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Agresti–Coull untuk hitung tangan cepat dan Wilson untuk laporan akhir berbasis perangkat lunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2, n = 20: Wald [−0,0315; 0,2315] (batas negatif), Agresti–Coull [0,0175; 0,3158], Wilson [0,0279; 0,3010]. Pada n besar (x = 120, n = 200), ketiga metode nyaris berimpit! Latihan: sebutkan kapan ketiga metode memberi selisih &lt; 0,005.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi perbandingan kualitatif–numerik tiga metode utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan panduan pemilihan selang proporsi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memilih Wald untuk kasus ekstrem hanya karena rumusnya lebih pendek.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat tiga metode pada kasus cacat rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil Wald, Agresti–Coull, dan Wilson pada n = 25 dengan x = 1 cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung p̂ = 0,04 dan cek syarat Wald gagal</li>
    <li>Hitung batas bawah &amp; atas Agresti–Coull</li>
    <li>Hitung batas Wilson dan beri rekomendasi laporan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu cacat dari 25 unit menguji seluruh kemampuan menjaga batas nonnegatif dan kejujuran cakupan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan ketiga hasil dalam satu tabel 3 baris berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = 1, n = 25 (p̂ = 0,04): Wald memberi [−0,0368; 0,1168] (cacat fisik); Agresti–Coull (p̃ = 3/29 = 0,1034) memberi [0; 0,2143] (dipangkas di 0); Wilson memberi [0,0071; 0,1954] (paling rapi!). Latihan: terapkan Aturan 3 bila x berubah menjadi 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan satu proporsi kejadian jarang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum perencanaan ukuran sampel proporsi Bab 3. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan batas bawah negatif tanpa memberi peringatan atau beralih metode.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Menentukan ukuran contoh untuk proporsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan rumus ukuran sampel minimum untuk survei proporsi menggunakan pendekatan konservatif (p* = 0,50) maupun perkiraan awal p* dari literatur.</p>

  <details>
  <summary><h3>A. Kasus terburuk konservatif (p* = 0,50)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n = ⌈z²_{α/2} · 0,25 / E²⌉ ketika tidak ada perkiraan awal mengenai proporsi populasi p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa p(1−p) mencapai nilai maksimum 0,25 tepat di p = 0,50</li>
    <li>Jaminan batas atas ME ≤ E apa pun nilai p sebenarnya</li>
    <li>Angka klasik survei nasional: E = 3% → n ≈ 1.068</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena fungsi g(p) = p(1 − p) mencapai puncak maksimum 0,25 pada p = 0,50, rumus konservatif n = ⌈z²_{α/2}·0,25 / E²⌉ selalu mencukupi untuk segala nilai p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan z_{α/2} dan E dalam desimal (bukan persen bulat!), lalu bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada taraf 95% (z = 1,9600): untuk E = 0,04 (4 poin persen), n = ⌈1,96²×0,25/0,04²⌉ = <strong>601</strong>. Untuk E = 0,03 (3 poin persen), n = ⌈1,96²×0,25/0,03²⌉ = <strong>1.068</strong>. Latihan: hitung n untuk E = 0,05 pada taraf 95% (385).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk survei acak sederhana populasi besar.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 8 Buku 12 untuk parameter proporsi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan E = 4 alih-alih 0,04 ke rumus sehingga hasil n meleset 10.000 kali lipat.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan perkiraan awal p* untuk menghemat sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi ukuran sampel yang dibutuhkan bila studi terdahulu menunjukkan proporsi jauh dari 0,50 (misal p* = 0,20 atau 0,85).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus n = ⌈z²_{α/2} · p*(1−p*) / E²⌉</li>
    <li>Perbandingan penghematan p* = 0,20 vs. p* = 0,50 (−36%)</li>
    <li>Risiko bila p sebenarnya lebih dekat ke 0,50 dari dugaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila informasi awal kredibel meyakinkan p jauh dari 0,50, faktor p*(1−p*) &lt; 0,25 langsung memangkas kebutuhan biaya survei.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih nilai p* yang paling dekat ke 0,50 dari rentang dugaan agar tetap aman (konservatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk E = 0,04 dan taraf 95%: dengan p* = 0,50 butuh n = <strong>601</strong>; dengan p* = 0,20 (p*(1−p*) = 0,16) hanya butuh n = <strong>385</strong> (hemat 36%!). Latihan: hitung penghematan bila p* = 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai bila ada bukti awal kredibel tentang kisaran p.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pendekatan konservatif Bab 3A. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai p* = 0,05 padahal kisaran nyata belum pasti (berpotensi membuat ME jauh lebih lebar dari target).</p>

  </details>

  <details>
  <summary><h3>C. Hukum 4× lipat dan efek taraf kepercayaan pada survei</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak memangkas E separuh (4× n) dan menaikkan taraf dari 95% ke 99% (+72,7% n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E dibagi dua → n dikali 4</li>
    <li>Naik C 95% → 99% → rasio (2,5758/1,9600)² ≈ 1,727</li>
    <li>Perencanaan tabel anggaran survei</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena z masuk dalam pangkat dua, kenaikan nilai kritis dari 95% ke 99% menaikkan ukuran sampel sebesar 72,7% (jauh lebih besar dari 31,4% pada lebar selang!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel 3×3 kombinasi C (90%, 95%, 99%) dan E (5%, 3%, 2%) untuk presentasi anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p* = 0,50 dan E = 0,05: 90% butuh 271, 95% butuh 385, dan 99% butuh 664 responden. Latihan: hitung kebutuhan n untuk E = 0,02 pada taraf 95% (2.401).</p>

  <h4>Batas Cakupan</h4>
  <p>Populasi besar tanpa FPC.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 7A dan Bab 8E Buku 12. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira naik dari 95% ke 99% hanya butuh tambahan sampel 31%.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi populasi berhingga dan non-respons survei proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan n untuk populasi terbatas N dan perkiraan persentase responden yang tidak mengisi survei.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus n_FPC = n_0 / (1 + (n_0−1)/N)</li>
    <li>Kompensasi tingkat respons r%</li>
    <li>Menjaga keakuratan hasil survei organisasi/kampus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada survei internal (misal N = 500 karyawan), koreksi FPC secara signifikan mengurangi jumlah responden yang harus dikumpulkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n_0 → terapkan FPC → bagi perkiraan tingkat respons r → bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika n_0 = 385 (E=5%, 95%) pada populasi N = 500: n_FPC = 385/(1 + 384/500) = 217,76 → 218 karyawan. Jika tingkat respons 75%, undang ⌈218/0,75⌉ = 291 karyawan. Latihan: hitung ulang bila N = 1.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi non-respons acak tanpa bias.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1E ke perencanaan sampel. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah setelah membagi tingkat respons.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membandingkan dua skenario survei</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kebutuhan sampel akhir untuk dua proposal riset berbeda anggaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proposal A: konservatif p*=0,50, E=4%, 95%</li>
    <li>Proposal B: studi awal p*=0,85, E=4%, 95%</li>
    <li>Rekomendasi keputusan bijak bila ragu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan berdampingan memperjelas biaya asumsi p* terhadap risiko melesetnya target ME.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua nilai n lalu uji apa yang terjadi pada ME Proposal B jika ternyata p aktual = 0,50.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proposal A butuh n = <strong>601</strong>. Proposal B butuh n = ⌈1,96²×0,85×0,15/0,04²⌉ = 307. Namun jika p asli ternyata 0,50, sampel 307 hanya memberi ME = 1,96×0,5/√307 = ±5,6% (melanggar target 4%!). Latihan: cari n untuk p*=0,70, E=4%, 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi sensitivitas perencanaan survei.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pengantar sebelum Bab 13. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih angka n terkecil tanpa menghitung risiko bila asumsi p* meleset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Selang selisih dua rerata contoh besar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi selang kepercayaan untuk selisih dua rata-rata populasi independen (μ_1 − μ_2) ketika kedua sampel besar atau σ_1, σ_2 diketahui.</p>

  <details>
  <summary><h3>A. Rumus selang-z untuk μ_1 − μ_2 dan galat baku gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan galat baku SE = √(σ_1²/n_1 + σ_2²/n_2) dan menyusun selang kepercayaan selisih dua rata-rata independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat varians selisih dua peubah acak independen: Var(X̄_1 − X̄_2) = σ_1²/n_1 + σ_2²/n_2</li>
    <li>Mengapa varians DIJUMLAHKAN walau rata-ratanya DIKURANGKAN</li>
    <li>Rumus CI: (x̄_1 − x̄_2) ± z_{α/2}·SE</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua sampel independen berukuran n_1 dan n_2 dengan σ_1, σ_2 diketahui (atau keduanya sampel besar), selang kepercayaan 100(1 − α)% bagi μ_1 − μ_2 adalah (x̄_1 − x̄_2) ± z_{α/2}·√(σ_1²/n_1 + σ_2²/n_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua sampel benar-benar independen → hitung selisih titik → hitung SE dengan menjumlahkan dua rasio varians → kalikan z_{α/2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua lini produksi: n_1=50, x̄_1=102, σ_1=6; n_2=40, x̄_2=98, σ_2=5. Selisih = 4,0. SE = √(36/50 + 25/40) = √(0,72+0,625) = 1,1597. CI 95% = 4,0 ± 1,96(1,1597) = [1,73; 6,27] (seluruhnya positif → lini 1 lebih tinggi!). Latihan: balikkan urutan (μ_2 − μ_1).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel independen; data berpasangan dibahas di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas selang-z satu rata-rata Buku 12 Bab 4 ke dua populasi. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan varians (σ_1²/n_1 − σ_2²/n_2) saat mencari galat baku selisih.</p>

  </details>

  <details>
  <summary><h3>B. Menafsirkan posisi angka nol di dalam selang selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan posisi angka 0 relatif terhadap [L, U] untuk menyimpulkan arah keunggulan atau ketidakpastian antara dua kelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh CI &gt; 0 → μ_1 &gt; μ_2 pada taraf α</li>
    <li>Seluruh CI &lt; 0 → μ_1 &lt; μ_2 pada taraf α</li>
    <li>CI melintasi 0 → belum cukup bukti membedakan keduanya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena hipotesis tanpa perbedaan adalah μ_1 − μ_2 = 0, nilai nol menjadi titik acuan utama selang selisih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai angka 0 pada garis bilangan terhadap [L, U] sebelum menulis simpulan perbandingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 4A, CI 95% = [1,73; 6,27] seluruhnya di kanan 0 → bukti kuat μ_1 &gt; μ_2. Bila CI = [−0,80; 3,20], angka 0 berada di dalam sehingga perbedaan belum meyakinkan secara statistik pada taraf 95%. Latihan: tafsirkan CI 95% = [−5,4; −1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas uji dua sampel pada taraf α = 1 − C.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 12 Bab 10A dengan perbandingan dua populasi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua populasi pasti sama persis ketika selang selisih memuat angka nol.</p>

  </details>

  <details>
  <summary><h3>C. Substitusi s_1 dan s_2 pada dua sampel besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kelayakan hampiran z memakai s_1, s_2 ketika n_1 dan n_2 besar (sering ≥ 40).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas taksiran varians pada sampel besar</li>
    <li>Kewajiban cek tidak ada pencilan ekstrem pada kedua grafik</li>
    <li>Keunggulan tetap memakai Welch t pada perangkat lunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika kedua sampel besar tanpa pencilan parah, s_1²/n_1 + s_2²/n_2 menaksir σ_1²/n_1 + σ_2²/n_2 dengan cukup tepat sehingga z dan Welch t hampir identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan bahwa pendekatan Normal-z dipakai berdasarkan ukuran sampel besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei n_1 = 120 dan n_2 = 150, perbedaan nilai kritis z = 1,9600 dibanding Welch t (df ≈ 250, t ≈ 1,9695) kurang dari 0,5%. Latihan: cek apakah n_1 = 10, n_2 = 10 boleh memakai hampiran z (tidak → wajib Bab 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan asimtotik sampel besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung terhadap rumus Welch Bab 5. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran z ketika salah satu sampel kecil (misal n_1 = 100, n_2 = 8).</p>

  </details>

  <details>
  <summary><h3>D. Alokasi ukuran sampel seimbang vs. timpang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa membagi total anggaran N = n_1 + n_2 sama rata (n_1 = n_2) meminimalkan SE bila σ_1 ≈ σ_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan SE untuk (50, 50) vs. (20, 80) pada total N = 100</li>
    <li>Efisiensi desain seimbang (balanced design)</li>
    <li>Alokasi Neyman bila σ_1 ≠ σ_2 (n_1/n_2 ≈ σ_1/σ_2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan total sampel tetap N dan ragam serupa, selang selisih paling sempit dicapai ketika kedua kelompok berukuran seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 1/n_1 + 1/n_2 untuk membandingkan efisiensi relatif dua rencana alokasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika σ_1 = σ_2 = 10 dan total N = 100: alokasi (50, 50) memberi √(1/50 + 1/50) = 0,200 → SE = 2,00. Alokasi timpang (20, 80) memberi √(1/20 + 1/80) = 0,250 → SE = 2,50 (+25% lebih lebar!). Latihan: bandingkan (40, 60) vs. (50, 50).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus desain eksperimen perbandingan dua kelompok independen.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan sampel Buku 12 Bab 8. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 80% sampel pada kelompok baru lalu hanya menyisakan 20% pada kelompok kontrol.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat dan verifikasi simetri selang selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung CI 95% dan 99% untuk selisih dua rata-rata serta membalik tanda saat urutan kelompok ditukar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek titik tengah (L + U)/2 = x̄_1 − x̄_2</li>
    <li>Menukar kelompok membalik [L, U] menjadi [−U, −L]</li>
    <li>Penulisan satuan pada kesimpulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penukaran label Kelompok 1 dan Kelompok 2 membalik arah tanda seluruh selang tanpa mengubah lebarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan secara tegas di awal: 'selisih didefinisikan sebagai Kelompok A dikurangi Kelompok B'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 4A: CI 95% (μ_1 − μ_2) = [1,73; 6,27], maka CI 95% (μ_2 − μ_1) = [−6,27; −1,73]. Pada taraf 99%: 4,0 ± 2,5758(1,1597) = [1,01; 6,99]. Latihan: hitung CI 90% untuk data tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sampel besar independen.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan studi kasus Bab 15 dan Bab 18. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan definisi urutan pengurangan sehingga tanda kesimpulan terbalik.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi independensi dua kelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sampel independen sejati dari data berpasangan agar tidak memilih rumus yang keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kelompok subjek berbeda secara acak → independen</li>
    <li>Subjek sama diukur sebelum dan sesudah → berpasangan (Bab 6)</li>
    <li>Keluarga/kembar/kiri-kanan → cek kemungkinan korelasi pasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus √(σ_1²/n_1 + σ_2²/n_2) hanya sah bila tidak ada korelasi antara pengamatan di kelompok 1 dan kelompok 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Apakah tiap baris data di kelompok 1 berpasangan alami dengan tepat satu baris di kelompok 2?'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skor tes sebelum dan sesudah pelatihan dari 30 karyawan yang sama bukan dua sampel independen — wajib dianalisis dengan selisih d_i berpasangan (Bab 6). Latihan: klasifikasikan 3 pasangan skenario sebagai independen atau berpasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan awal menuju Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan fatal Bab 12B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus dua sampel independen pada data sebelum–sesudah sehingga menghilangkan kekuatan pengurangan varians.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Selang selisih dua rerata contoh kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas selang kepercayaan t dua sampel independen berukuran kecil untuk dua kasus: varian populasi sama (pooled t) dan varian tak sama (Welch t).</p>

  <details>
  <summary><h3>A. Selang-t gabungan (pooled t) bila σ_1 = σ_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung varians gabungan s_p² dan menyusun selang (x̄_1 − x̄_2) ± t_{α/2, n_1+n_2−2} · s_p·√(1/n_1 + 1/n_2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus s_p² = [(n_1−1)s_1² + (n_2−1)s_2²] / (n_1 + n_2 − 2)</li>
    <li>Derajat bebas total df = n_1 + n_2 − 2</li>
    <li>Syarat praktis kesamaan varians: rasio s_max / s_min ≤ 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika asumsi σ_1 = σ_2 wajar, dua simpangan baku sampel digabung menjadi satu penduga efisien s_p dengan derajat bebas n_1 + n_2 − 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio s_max/s_min ≤ 2 → hitung s_p² → hitung SE = s_p·√(1/n_1+1/n_2) → baca t_{α/2, df}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas 1 (n=12, x̄=78, s=6) vs. Kelas 2 (n=12, x̄=72, s=5): rasio s=1,2 ≤ 2. s_p² = (11×36 + 11×25)/22 = 30,50, s_p = 5,52. SE = 2,2546, df = 22, t = 2,0739, ME = 4,68 → CI 95% = [1,32; 10,68]. Latihan: cek nilai tengah selang (6,00).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi normalitas kedua populasi dan varians setara.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama metode Welch pada Bab 5B. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan s_1 dan s_2 biasa (bukan varians berbobot derajat bebas) saat n_1 ≠ n_2.</p>

  </details>

  <details>
  <summary><h3>B. Selang-t Welch bila σ_1 ≠ σ_2 (rekomendasi umum)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus SE Welch dan derajat bebas Satterthwaite yang tetap valid tanpa mengasumsikan σ_1 = σ_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SE = √(s_1²/n_1 + s_2²/n_2)</li>
    <li>Rumus derajat bebas Welch–Satterthwaite df_W</li>
    <li>Aturan konservatif manual: df = min(n_1−1, n_2−1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode Welch adalah pilihan bawaan modern yang sangat aman karena tidak mengharuskan pengujian pendahuluan kesamaan varians.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE Welch; untuk kerja manual cepat pakai df konservatif = min(n_1−1, n_2−1), atau gunakan rumus Satterthwaite untuk presisi penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada cuplikan awal studi kasus dua mesin Bab 18 (n_1=n_2=16, x̄_1=100,8, s_1=1,8; x̄_2=99,4, s_2=1,6): SE = 0,6021, df_W = 29,6 (≈ 29), t = 2,0435, ME = 1,23 → CI 95% = [0,17; 2,63]. Latihan: bandingkan dengan df konservatif = 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail pembulatan ke bawah pada df_W bila membaca tabel cetak.</p>

  <h4>Keterkaitan</h4>
  <p>Direkomendasikan sebagai default oleh buku ajar modern. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pooled t secara paksa ketika n_1 ≠ n_2 dan rasio simpangan baku sangat timpang.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa pooled t berbahaya saat n kecil memiliki s besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan distorsi tingkat cakupan ketika kelompok berukuran lebih kecil justru memiliki varians jauh lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus klasik: n_1 = 8, s_1 = 15 vs. n_2 = 40, s_2 = 3</li>
    <li>s_p² didominasi oleh kelompok besar ber-varians kecil</li>
    <li>Risiko selang terlalu sempit dan gagal mencakup μ_1 − μ_2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika ukuran sampel timpang dan varians berlawanan arah, pooled t menghasilkan SE palsu terlalu kecil yang merusak tingkat cakupan 95%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Welch t kapan pun rasio n berbeda jauh atau rasio varians tampak tidak seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika n_1=8 (s_1=15) dan n_2=40 (s_2=3), pooled t memberi SE jauh lebih kecil dari Welch SE = √(225/8 + 9/40) = 5,33. Solusi aman mutlak: pakai Welch! Latihan: hitung pooled SE pada kasus itu dan bandingkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kerentanan dua sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan memilih Welch sebagai default pada Bab 10. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pooled t semata-mata karena lebih mudah dihafal.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan normalitas dan pencilan pada dua sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan inspeksi boxplot berdampingan sebelum menggunakan pooled t maupun Welch t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedua kelompok diperiksa secara terpisah (bukan digabung!)</li>
    <li>Bahaya satu nilai ekstrem pada salah satu kelompok</li>
    <li>Alternatif uji nonparametrik bila sangat menceng</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat normalitas berlaku bagi masing-masing subpopulasi secara terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar boxplot berdampingan kedua sampel sebelum memasukkan x̄ dan s ke rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel kecil n_1 = n_2 = 9, bila satu pengamatan di kelompok 1 menyimpang jauh (pencilan), ia mendongkrak s_1 dan memiringkan x̄_1 sehingga memengaruhi CI. Latihan: sebutkan protokol pelaporan ganda bila pencilan tersebut sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Inspeksi visual prasyarat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan EDA Buku 03 Bab 4A ke inferensi dua sampel. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu histogram gabungan dua kelompok lalu mengira bimodalitasnya berarti gagal normalitas.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membandingkan hasil pooled t vs. Welch t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan selang kepercayaan kedua metode pada data dua kelompok seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan lebar selang saat n_1 = n_2 dan s_1 ≈ s_2</li>
    <li>Kesimpulan praktis bahwa keduanya hampir identik saat seimbang</li>
    <li>Penulisan alasan pemilihan metode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat n_1 = n_2 dan varians serupa, pooled t dan Welch t menghasilkan angka SE yang identik secara aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan kesamaan SE keduanya untuk data Bab 5A, lalu catat perbedaan kecil pada derajat bebas df.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 5A (n_1=n_2=12, s_1=6, s_2=5): SE pooled = SE Welch = 2,2546; df pooled = 22 vs. df Welch = 21,3 (hampir sama!). Latihan: buktikan secara aljabar mengapa SE pooled = SE Welch bila n_1 = n_2.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dua metode utama sampel kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum analisis data berpasangan Bab 6. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pooled t dan Welch t selalu memberi hasil yang jauh berbeda pada semua dataset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Selang selisih berpasangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi selang kepercayaan t satu sampel atas selisih individu d_i = x_{1i} − x_{2i} pada desain berpasangan (sebelum–sesudah atau blok acak).</p>

  <details>
  <summary><h3>A. Mereduksi dua kolom berpasangan menjadi satu kolom d_i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung d_i, rata-rata selisih d̄, dan simpangan baku selisih s_d untuk menyusun selang d̄ ± t_{α/2, n−1} · (s_d / √n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi selisih per pasangan: d_i = Sesudah − Sebelum</li>
    <li>Derajat bebas df = n − 1 (n = banyaknya PASANGAN, bukan 2n!)</li>
    <li>Kesetaraan penuh dengan selang-t satu rata-rata Buku 12 Bab 5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n pasangan berkolerasi (x_{1i}, x_{2i}), parameter target adalah rata-rata selisih μ_d = μ_1 − μ_2 dengan selang 100(1 − α)%: d̄ ± t_{α/2, n−1}·(s_d/√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan baris demi baris → hitung d̄ dan s_d → cek normalitas kolom d_i saja → hitung CI-t dengan df = n − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Program pelatihan diikuti n = 15 karyawan (df = 14) dengan d̄ = 3,4 poin dan s_d = 2,1 poin. SE_d = 2,1/√15 = 0,5422, t_{0,025;14} = 2,1448, ME = 1,16 → CI 95% = [2,24; 4,56] poin (seluruhnya &gt; 0 → efektif!). Latihan: balik definisi menjadi Sebelum − Sesudah.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus data berpasangan 1-ke-1 dengan n pasangan independen antar-subjek.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas selang-t satu rata-rata Buku 12 Bab 5 ke data berpasangan. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan df = 2n − 2 seolah-olah ada dua sampel independen terpisah.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa desain berpasangan mempersempit selang secara drastis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara matematis peran korelasi ρ positif antar-pasangan dalam memangkas varians selisih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Var(X_1 − X_2) = σ_1² + σ_2² − 2ρσ_1σ_2</li>
    <li>Semakin tinggi korelasi individu ρ, semakin kecil s_d</li>
    <li>Efisiensi besar menghilangkan keragaman bawaan antar-orang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap subjek menjadi pembanding bagi dirinya sendiri, suku −2ρσ_1σ_2 langsung menghapus variasi antar-individu yang besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan ukuran s_d terhadap s_1 dan s_2 untuk menilai keuntungan desain berpasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila skor awal dan akhir memiliki σ_1 = σ_2 = 10 dengan korelasi ρ = 0,85: jika salah memakai rumus independen, s_selisih = √200 = 14,14; dengan berpasangan, s_d = √(200 − 170) = 5,48 (menyusut lebih dari 60%!). Latihan: hitung s_d bila ρ = 0,50.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi korelasi positif antar-pasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan desain blok dibandingkan independen Bab 5. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis data berpasangan memakai uji independen sehingga membuang informasi korelasi dan memperlebar CI.</p>

  </details>

  <details>
  <summary><h3>C. Kapan pasangan harus diperiksa sebagai nilai selisih d_i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan bahwa pemeriksaan normalitas dan pencilan cukup dilakukan pada satu kolom selisih d_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>X_1 dan X_2 masing-masing boleh saja bimodal atau miring</li>
    <li>Yang wajib hampir Normal adalah kolom selisih d_i</li>
    <li>Contoh pemeriksaan outlier pada 1 pasangan yang gagal merespons</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi normalitas selang berpasangan berlaku pada distribusi populasi selisih D = X_1 − X_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu dotplot/boxplot atas d_i sebelum menghitung CI 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun nilai ujian awal berkisar lebar dari 40 sampai 95, bila hampir semua siswa naik 2–5 poin, kolom d_i sangat rapat dan simetris! Latihan: identifikasi pasangan anomali pada d = [2, 3, 3, 4, 4, 5, −12].</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnostik visual satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pemeriksaan EDA Buku 03 pada kolom d_i. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak metode berpasangan hanya karena skor mentah X_1 tampak miring, padahal d_i sudah simetris.</p>

  </details>

  <details>
  <summary><h3>D. Berbagai bentuk desain berpasangan di luar sebelum–sesudah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola pasangan lain: kembar, komponen kiri–kanan, dua alat ukur pada objek sama, dan blok acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua laboratorium menguji sampel darah yang sama</li>
    <li>Dua ban berbeda dipasang pada roda kiri dan kanan mobil sama</li>
    <li>Rancangan dua perlakuan pada pasien/petak bersebelahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemasangan tidak harus berupa waktu sebelum–sesudah; setiap unit yang berbagi kondisi lingkungan/subjek yang sama menciptakan pasangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kedua pengukuran terhubung oleh satu identitas objek yang sama (ID unit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepuluh teknisi masing-masing mencoba Keyboard A dan Keyboard B dalam urutan acak → data berpasangan (n = 10 pasangan, df = 9). Latihan: beri satu contoh desain berpasangan di bidang pertanian.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan blok acak lengkap k &gt; 2 perlakuan berada pada Rumpun 04–05.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan rancangan penelitian Bab 4F. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka hanya studi 'sebelum–sesudah' yang termasuk data berpasangan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terhitung penuh dari dua kolom mentah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal data berpasangan lengkap mulai dari pengurangan baris demi baris hingga tafsir angka nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n = 6 pasangan pengamatan waktu tempuh dua rute</li>
    <li>Hitung d_i, d̄, s_d, SE_d, dan CI 95% (df = 5)</li>
    <li>Putusan apakah terdapat perbedaan nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan kecil memastikan penguasaan alur dari tabel mentah hingga simpulan kontekstual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom Rute A, Rute B, dan d = A − B; verifikasi Σd_i/n = d̄.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute A: [22, 25, 28, 24, 30, 27], Rute B: [20, 23, 25, 24, 26, 24] → d = [2, 2, 3, 0, 4, 3] (n=6, df=5). d̄ = 14/6 = 2,33 mnt, s_d = 1,3663, SE_d = 0,5578, t_{0,025;5} = 2,5706, ME = 1,43 → CI 95% = [0,90; 3,77] mnt. Latihan: cek apakah angka 0 masuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual sampel kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum perbandingan dua proporsi Bab 7. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata A dan B lalu langsung mencari selang tanpa membuat kolom selisih d_i.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Selang beda dua proporsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyusunan selang kepercayaan selisih dua proporsi populasi independen (p_1 − p_2) menggunakan hampiran Normal dan koreksi Agresti–Caffo.</p>

  <details>
  <summary><h3>A. Rumus selang Wald untuk p_1 − p_2 dan galat bakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun (p̂_1 − p̂_2) ± z_{α/2}·√(p̂_1(1−p̂_1)/n_1 + p̂_2(1−p̂_2)/n_2) dengan kedua kelompok independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa CI dua proporsi TIDAK memakai p̂ gabungan (pooled)</li>
    <li>Syarat masing-masing kelompok: minimal 10 sukses dan 10 gagal</li>
    <li>Penafsiran angka nol dalam selang selisih proporsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang kepercayaan beda dua proporsi, p_1 dan p_2 dibiarkan bebas sehingga galat baku dihitung langsung dari p̂_1 dan p̂_2 masing-masing kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keempat jumlah (x_1, n_1−x_1, x_2, n_2−x_2) ≥ 10 → hitung p̂_1, p̂_2 → hitung SE tanpa pooling → kalikan z_{α/2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kampanye A: 90/150 klik (p̂_1 = 0,60); Kampanye B: 72/150 klik (p̂_2 = 0,48). Selisih = +0,12 (+12 poin persen). SE = √(0,24/150 + 0,2496/150) = 0,0571. CI 95% = [0,0080; 0,2320] (0,8 hingga 23,2 poin persen → A unggul!). Latihan: cek ulang untuk taraf 90%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari uji hipotesis H_0: p_1 = p_2 yang memakai proporsi gabungan p̂_gab.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1 Buku 13 ke perbandingan dua populasi kategorik. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan proporsi gabungan p̂_gab dalam galat baku selang kepercayaan (itu hanya untuk uji H_0: p_1 = p_2).</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Agresti–Caffo (tambah 1 sukses &amp; 1 gagal per grup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode plus-four terbagi (x_1+1, n_1+2 dan x_2+1, n_2+2) saat salah satu sel memiliki &lt; 10 kejadian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan 2 pengamatan buatan di tiap kelompok (total +4)</li>
    <li>Stabilitas cakupan 95% yang jauh lebih baik dari Wald</li>
    <li>Menghindari batas di luar [−1, +1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode Agresti–Caffo menyesuaikan proporsi tiap kelompok menjadi p̃_i = (x_i + 1)/(n_i + 2) lalu memasukkan keduanya ke rumus SE standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koreksi ini saat salah satu dari x_1, n_1−x_1, x_2, atau n_2−x_2 kurang dari 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Efek samping: Obat A 2/30 vs. Obat B 6/30. Wald mentah tidak valid. Agresti–Caffo memakai p̃_1 = 3/32 = 0,0938 dan p̃_2 = 7/32 = 0,2188; selisih = −0,1250, SE = 0,0894 → CI 95% = [−0,3002; +0,0502]. Latihan: hitung untuk 1/20 vs. 5/20.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel independen taraf 95% (dan berlaku umum pada taraf berdekatan).</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan metode Agresti–Coull Bab 2A. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan 2 sukses dan 2 gagal di SETIAP kelompok (total +8) bukannya +1/+1 per kelompok.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan poin persen dan signifikansi praktis A/B testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan selang [L, U] proporsi menjadi keputusan bisnis nyata pada uji coba A/B produk digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah positif kecil (+0,2 poin persen) vs. biaya migrasi besar</li>
    <li>Membedakan 'terbukti beda' dari 'layak diterapkan'</li>
    <li>Pengingat satuan poin persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam A/B testing, keputusan penerapan mengacu pada batas bawah selang kepercayaan selisih konversi dibanding ambang keuntungan minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan batas bawah L terhadap kenaikan minimum yang layak secara ekonomi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila CI 95% kenaikan konversi halaman baru adalah [+0,008; +0,032] (+0,8 s.d. +3,2 poin persen) dan biaya pembaruan balik modal mulai kenaikan +0,5 poin persen, maka pembaruan layak diluncurkan! Latihan: ubah keputusan jika CI = [−0,002; +0,025].</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi praktis pengujian A/B sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan inferensi dua proporsi dengan Bab 10B Buku 12. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan selang beda proporsi sebagai 'persen relatif' alih-alih poin persen.</p>

  </details>

  <details>
  <summary><h3>D. Ukuran sampel per kelompok untuk beda dua proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir ukuran sampel seimbang n per kelompok untuk mencapai target margin galat E pada selisih p_1 − p_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus konservatif p_1* = p_2* = 0,50 → n = ⌈z²·0,50 / E²⌉ per kelompok</li>
    <li>Dua kali lebih besar daripada n satu proporsi</li>
    <li>Alasan mengapa A/B testing butuh ribuan kunjungan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena varians selisih dua kelompok berukuran sama adalah 2× varians satu kelompok, rumus konservatif menjadi n = ⌈z²_{α/2} · 0,50 / E²⌉ per grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n per grup lalu kalikan 2 untuk memperoleh total pengamatan seluruh eksperimen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada taraf 95% dan target E = 0,04 (4 poin persen) untuk selisih p_1 − p_2: n = ⌈1,96²×0,50/0,04²⌉ = 1.201 per grup (total 2.402 subjek!). Latihan: hitung kebutuhan bila E = 0,02.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan konservatif seimbang n_1 = n_2.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3A ke eksperimen dua kelompok. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor 0,25 (rumus satu proporsi) sehingga sampel yang disiapkan hanya separuh kebutuhan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membandingkan dua kelompok tak seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung CI 95% beda dua proporsi ketika n_1 ≠ n_2 dan memeriksa keempat syarat keberhasilan–kegagalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok 1: 48/80 (p̂_1 = 0,60); Kelompok 2: 90/200 (p̂_2 = 0,45)</li>
    <li>Verifikasi min(x, n−x) ≥ 10</li>
    <li>Kesimpulan perbandingan dua arah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus SE tetap berlaku tepat saat n_1 ≠ n_2 karena masing-masing menggunakan penyebut ukurannya sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah merata-ratakan n_1 dan n_2; pakai masing-masing penyebut secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih = 0,15. SE = √(0,24/80 + 0,2475/200) = √(0,003+0,0012375) = 0,0651. CI 95% = 0,15 ± 1,96(0,0651) = [0,0224; 0,2776]. Latihan: hitung ulang bila Kelompok 1 memakai p̂_1 = 0,55.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dua sampel independen.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan paket latihan Bab 13. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p_1 − p_2 tidak dapat dihitung jika ukuran kedua sampel berbeda.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa batas logis [−1, +1] dan asumsi sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kedua batas selang berada di dalam selang fisik [−1, +1] dan sampel ditarik secara independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua proporsi tidak mungkin melampaui +1 atau kurang dari −1</li>
    <li>Kewaspadaan terhadap data proporsi berpasangan (McNemar)</li>
    <li>Pencatatan n_1 dan n_2 secara lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi yang diukur pada responden sama dua kali (sebelum vs. sesudah) bersifat berpasangan dan tidak boleh memakai rumus independen Bab 7A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek independensi subjek sekaligus rentang fisik [−1, +1] pada hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei terhadap 100 orang yang sama menanyakan 'setuju sebelum debat' dan 'setuju sesudah debat' tidak independen. Latihan: sebutkan syarat sahnya rumus Bab 7A.</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi asumsi dua proporsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum selang varians Bab 8. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus selisih dua proporsi independen pada panel responden yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Selang varians dan simpangan baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi selang kepercayaan asimetris untuk varians populasi σ² dan simpangan baku σ menggunakan distribusi khi-kuadrat (χ²) dengan df = n − 1.</p>

  <details>
  <summary><h3>A. Distribusi χ² dan pivot (n − 1)S² / σ²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan selang kepercayaan varians [(n−1)s² / χ²_{α/2}, (n−1)s² / χ²_{1−α/2}].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat miring kanan distribusi χ² (hanya bernilai positif)</li>
    <li>Perhatian urutan pembagi: χ² besar di batas BAWAH, χ² kecil di batas ATAS!</li>
    <li>Tarik akar kuadrat kedua batas untuk memperoleh selang σ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sampel acak berukuran n berasal dari populasi Normal(μ, σ²), maka besaran (n − 1)S² / σ² berdistribusi khi-kuadrat dengan derajat bebas df = n − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (n−1)s² → cari dua kuantil ekor χ²_{α/2, df} (besar) dan χ²_{1−α/2, df} (kecil) → bagi (n−1)s² dengan nilai besar untuk L dan nilai kecil untuk U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel n = 20 (df = 19) memiliki s = 3,2 (s² = 10,24). Kuantil χ²_{0,975;19} = 8,9065 dan χ²_{0,025;19} = 32,8523. CI 95% untuk σ² = [5,92; 21,84]; ditarik akar → CI 95% untuk σ = [2,43; 4,67]. Latihan: cek apakah s²=10,24 berada di tengah? (Tidak, selang asimetris!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat peka terhadap pelanggaran asumsi normalitas!</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pendugaan lokasi Buku 12 dengan pendugaan keragaman. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar letak kedua pembagi χ² sehingga batas bawah justru lebih besar dari batas atas.</p>

  </details>

  <details>
  <summary><h3>B. Memahami asimetri selang varians dan simpangan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa s² tidak pernah berada tepat di tengah selang kepercayaan khi-kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang χ² selalu lebih panjang di sisi kanan daripada sisi kiri</li>
    <li>Tidak bisa ditulis dalam bentuk s² ± ME</li>
    <li>Penarikan akar menjaga urutan batas karena fungsi akar monoton naik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena distribusi khi-kuadrat menceng ke kanan dan σ² berada di penyebut pivot, hasil pembalikannya selalu membentuk selang yang tak simetris di sekitar s².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan langsung pasangan batas [L, U] (jangan mencoba menuliskan margin galat ±).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 8A (s² = 10,24): jarak bawah 10,24 − 5,92 = 4,32, sedangkan jarak atas 21,84 − 10,24 = 11,60 (hampir 3× lebih panjang!). Latihan: periksa apakah asimetri ini berkurang pada df = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Karakteristik alami distribusi χ².</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan salah bentuk penulisan di Bab 12C. Sumber: Casella &amp; Berger (2002, Bab 9); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha menulis CI varians sebagai s² ± setengah lebar.</p>

  </details>

  <details>
  <summary><h3>C. Kepekaan ekstrem selang χ² terhadap ketidaknormalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa selang khi-kuadrat jauh lebih rapuh terhadap ekor berat/pencilan dibandingkan selang-t rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada perlindungan CLT yang menyelamatkan kurtosis pada varians</li>
    <li>Cakupan nominal 95% bisa anjlok ke 60–75% pada data berekor berat</li>
    <li>Kewajiban memeriksa histogram/QQ-plot sebelum memakai χ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari selang-t yang tangguh untuk n ≥ 30–40, selang χ² untuk σ² tetap sangat tidak valid pada populasi miring atau berekor berat berapa pun ukuran n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selang χ² hanya bila data tampak cukup Normal tanpa pencilan berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel dari sebaran eksponensial (ekor kanan panjang), cakupan aktual selang χ² 95% hanya berkisar 70–75% bahkan ketika n = 100! Latihan: sebutkan metode alternatif nonparametrik konseptual (bootstrap/jackknife) bila data sangat tak Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan metodologis utama tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan EDA Buku 03 ke keamanan inferensi varians. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan selang χ² pada data gaji atau waktu tunggu yang jelas menceng kanan.</p>

  </details>

  <details>
  <summary><h3>D. Batas kepercayaan satu sisi untuk varians maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun batas kepercayaan atas (UCB) untuk σ² dan σ guna mengendalikan konsistensi proses produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kuantil ekor kiri χ²_{1−α, df} untuk batas atas σ²</li>
    <li>Contoh spesifikasi simpangan baku maksimum mesin</li>
    <li>Satu sisi bawah memakai χ²_{α, df}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas kepercayaan 100(1 − α)% bagi σ² adalah U = (n − 1)s² / χ²_{1−α, df}, menyatakan σ² ≤ U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan menggunakan kuantil kecil (kiri) di penyebut untuk memperoleh batas atas terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mesin Bab 8A (n=20, df=19, s²=10,24): pada satu sisi 95%, χ²_{0,95;19} = 10,1170, sehingga UCB σ² = 19,23 dan UCB σ = 4,39. Latihan: hitung UCB σ pada taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus aplikasi risiko satu arah keragaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 Buku 12 ke varians. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kuantil ekor kanan besar di penyebut saat mencari batas atas varians.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat dan verifikasi satuan varians vs. σ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal CI 95% untuk σ² dan σ serta memeriksa kebenaran posisi s² di dalam [L, U].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data n = 15 (df = 14), s = 4,0 mm</li>
    <li>Cek wajib: L &lt; s² &lt; U</li>
    <li>Tarik akar kedua batas untuk satuan mm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan CI varians adalah [satuan]², dan setelah diakarkan kembali menjadi [satuan].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan nilai s² jatuh di dalam [L, U] (meski tidak tepat di tengah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n=15 (df=14), s²=16,0 mm²: χ²_{0,975;14} = 5,6287, χ²_{0,025;14} = 26,1189. CI 95% σ² = [8,58; 39,80] mm²; CI 95% σ = [2,93; 6,31] mm. Latihan: cek bahwa 16,0 berada di antara L dan U.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan satu varians populasi Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan fondasi menuju nisbah dua varians Bab 9. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan batas CI varians seolah-olah itu adalah selang simpangan baku (lupa menarik akar).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Selang nisbah dua varians</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi selang kepercayaan rasio dua varians populasi (σ_1² / σ_2²) dan rasio simpangan baku (σ_1 / σ_2) menggunakan distribusi F Fisher–Snedecor.</p>

  <details>
  <summary><h3>A. Distribusi F dan rumus selang nisbah σ_1² / σ_2²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang kepercayaan [(s_1²/s_2²) / f_{α/2; df1,df2}, (s_1²/s_2²) · f_{α/2; df2,df1}] bagi rasio dua varians independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat resiprokal kuantil F: f_{1−α/2; df1,df2} = 1 / f_{α/2; df2,df1}</li>
    <li>Makna angka 1 di dalam selang nisbah (varians belum terbukti berbeda)</li>
    <li>Tarik akar kuadrat kedua batas untuk nisbah σ_1 / σ_2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua sampel independen berasal dari populasi Normal, rasio (S_1²/σ_1²) / (S_2²/σ_2²) mengikuti distribusi F dengan derajat bebas (n_1 − 1, n_2 − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio r = s_1²/s_2² → cari f_{α/2; df1, df2} dan f_{α/2; df2, df1} → bagi r untuk batas bawah, kali r untuk batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua mesin: n_1=10, s_1=4,0 (s_1²=16); n_2=10, s_2=2,5 (s_2²=6,25). Rasio r = 2,56. Dengan df=(9,9), f_{0,025;9,9} = 4,0260 → CI 95% (σ_1²/σ_2²) = [0,64; 10,31]; untuk σ_1/σ_2 = [0,80; 3,21]. Angka 1 masih tercakup! Latihan: balik rasio menjadi σ_2²/σ_1².</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus dua sampel independen dari populasi Normal; sangat peka terhadap ketidaknormalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8 untuk perbandingan keragaman dua populasi. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan derajat bebas (df_1, df_2) saat membaca tabel F untuk sampel tak sama besar.</p>

  </details>

  <details>
  <summary><h3>B. Menafsirkan posisi angka 1 (bukan angka 0!)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keputusan perbandingan dua keragaman berdasarkan apakah angka 1 berada di dalam atau di luar selang rasio.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua rata-rata memakai patokan 0; nisbah dua varians memakai patokan 1</li>
    <li>CI seluruhnya &gt; 1 → σ_1² &gt; σ_2²</li>
    <li>CI memuat 1 → belum cukup bukti varians berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio dua varians bernilai sama (σ_1² = σ_2²) tepat sama dengan angka 1, bukan 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tandai angka 1,0 pada garis bilangan saat menafsirkan selang F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 9A, CI 95% = [0,64; 10,31] sangat lebar dan memuat angka 1,0 — meski s_1² tampak 2,56× lebih besar, pada n = 10 bukti itu belum cukup kuat. Latihan: tafsirkan CI 95% = [1,45; 8,20].</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas uji-F dua sampel pada taraf α.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan patokan Bab 4B (angka 0) dari Bab 9B (angka 1). Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari apakah angka 0 berada di dalam selang nisbah varians (rasio dua varians selalu positif!).</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan sifat resiprokal tabel F saat df_1 ≠ df_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kuantil ekor kiri F tanpa membutuhkan tabel ekor kiri tersendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat: f_{1−α/2; df1, df2} = 1 / f_{α/2; df2, df1}</li>
    <li>Batas bawah = (s_1²/s_2²) / f_{α/2; df1, df2}</li>
    <li>Batas atas = (s_1²/s_2²) × f_{α/2; df2, df1}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat resiprokal memungkinkan satu tabel ekor kanan F dipakai penuh untuk memperoleh kedua ujung selang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis eksplisit dua nilai kritis f_atas1 = f_{0,025; df1, df2} dan f_atas2 = f_{0,025; df2, df1} sebelum mengalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n_1=12 (df_1=11) dan n_2=15 (df_2=14): f_{0,025;11,14} = 3,0946 dan f_{0,025;14,11} = 3,3588. Batas bawah membagi dengan nilai pertama, batas atas mengalikan nilai kedua. Latihan: cek bahwa 1 / f_{0,025;14,11} = f_{0,975;11,14}.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus tabel ekor kanan distribusi F.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketepatan penggunaan tabel cetak. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu nilai f yang sama untuk membagi dan mengalikan ketika n_1 ≠ n_2.</p>

  </details>

  <details>
  <summary><h3>D. Kepekaan distribusi F terhadap pelanggaran normalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingatkan risiko sangat tinggi memakai selang F untuk memilih antara pooled t dan Welch t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji F sangat rapuh bila data miring atau berekor berat</li>
    <li>Rekomendasi modern: langsung pakai Welch t (Bab 5B) tanpa uji F pendahuluan</li>
    <li>Alternatif lebih tangguh (Levene/Brown–Forsythe) dibahas di Rumpun 04</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakstabilan selang F pada data non-Normal menjadikan penggunaan rutin uji F sebagai prasyarat pooled t tidak lagi dianjurkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selang F hanya bila tujuan riset memang menduga rasio keragaman dua populasi Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua sampel kecil berasal dari sebaran ber-ekor berat, selang F 95% dapat menandai 'berbeda' terlalu sering (false positive > 20%). Latihan: jelaskan mengapa Box menyatakan 'memakai uji F sebelum uji-t seperti berlayar dengan perahu kertas untuk menguji badai'.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan metodologis praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan rekomendasi Bab 5B dan Bab 8C. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menjalankan selang F sebelum memilih rumus selisih rata-rata pada data tak Normal.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat nisbah dua varians dan konversi ke σ_1/σ_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal nisbah varians dengan ukuran sampel berbeda dan menafsirkan nisbah simpangan bakunya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: n_1=12 (s_1=5,0), n_2=15 (s_2=3,0)</li>
    <li>Hitung CI 95% untuk σ_1²/σ_2² dan σ_1/σ_2</li>
    <li>Simpulkan apakah kedua mesin punya keragaman berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan menguji penguasaan urutan derajat bebas (11, 14) vs. (14, 11) serta penarikan akar batas akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu catat df_1 dan df_2 berdampingan agar tidak tertukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>r = 25/9 = 2,7778. f_{0,025;11,14} = 3,0946, f_{0,025;14,11} = 3,3588. CI 95% rasio varians = [0,90; 9,33]; rasio σ = [0,95; 3,05]. Latihan: evaluasi posisi angka 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dua varians independen Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum pohon keputusan Bab 10. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan nilai rasio varians sebagai rasio simpangan baku tanpa menarik akar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih rumus yang tepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun pohon keputusan cepat yang menghubungkan jenis data (biner vs. numerik), jumlah populasi (1 vs. 2), struktur sampel (independen vs. berpasangan), dan parameter target ke rumus CI Buku 12–13.</p>

  <details>
  <summary><h3>A. Pohon keputusan: tipe data → jumlah grup → parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih rumus tepat melalui tiga pertanyaan berurutan dalam kurang dari 10 detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanya 1: data kategorik biner (proporsi) atau numerik (rata-rata/varians)?</li>
    <li>Tanya 2: satu populasi atau dua populasi?</li>
    <li>Tanya 3: bila dua populasi numerik, independen atau berpasangan?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Salah memilih rumus dari awal adalah kesalahan yang lebih fatal daripada salah pembulatan angka di akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti tiga cabang pertanyaan secara berurutan sebelum menulis rumus pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'membandingkan proporsi cacat dua pabrik berbeda' → biner → 2 populasi → Bab 7 (p̂_1 − p̂_2). 'Mengukur efektivitas diet pada 20 orang sama' → numerik → 2 pengukuran berpasangan → Bab 6 (selang-t d̄). Latihan: tentukan rumus untuk 3 skenario acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus seluruh rumus Buku 12 dan Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan peta keputusan Bab 1 hingga Bab 9. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rumus hanya berdasarkan kata kunci pertama tanpa mengecek apakah sampel berpasangan atau independen.</p>

  </details>

  <details>
  <summary><h3>B. Kapan wajib mengaktifkan koreksi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga pemicu koreksi: Agresti–Coull/Wilson (proporsi kecil), FPC (n/N &gt; 5%), dan Welch (dua sampel kecil).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x atau n−x &lt; 10 → beralih ke Bab 2 atau Bab 7B</li>
    <li>n/N &gt; 0,05 tanpa pengembalian → kalikan FPC</li>
    <li>σ_1 dan σ_2 tak diketahui → selalu utamakan Welch t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali pemicu koreksi menjaga tingkat cakupan nominal 95% tetap akurat pada kondisi data nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga pemicu secara singkat sebelum memasukkan angka ke kalkulator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila survei hanya menemukan 3 responden positif dari 40 orang, langsung aktifkan Wilson/Agresti–Coull. Bila 20% populasi disurvei tanpa pengembalian, aktifkan FPC. Latihan: identifikasi pemicu koreksi pada kasus n_1=12 (s_1=8) dan n_2=40 (s_2=2).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan praktis tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengecekan syarat Bab 1, Bab 5, dan Bab 7. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemicu syarat dan memakai rumus dasar Wald untuk semua ukuran sampel.</p>

  </details>

  <details>
  <summary><h3>C. Memilih patokan pembanding: 0, 1, atau nilai target θ_0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan angka referensi tepat untuk menguji apakah terdapat bukti perbedaan dari masing-masing jenis selang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu rata-rata / satu proporsi → bandingkan dengan target klaim μ_0 atau p_0</li>
    <li>Selisih (μ_1−μ_2, μ_d, p_1−p_2) → bandingkan dengan angka 0</li>
    <li>Nisbah (σ_1²/σ_2²) → bandingkan dengan angka 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Patokan pengujian bergantung pada apakah dua parameter dibandingkan lewat pengurangan (identitas 0) atau pembagian (identitas 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis patokan acuan di samping kanan selang sebelum menyimpulkan 'ada perbedaan'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada CI selisih proporsi [0,02; 0,22], angka 0 di luar → beda nyata. Pada CI rasio varians [0,64; 10,31], angka 1 di dalam → belum terbukti beda. Latihan: tentukan angka patokan untuk CI μ_d = [−1,2; +3,5].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengambilan keputusan dualitas cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan Bab 9B. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan patokan angka 0 pada selang kepercayaan rasio varians.</p>

  </details>

  <details>
  <summary><h3>D. Menilai ketangguhan asumsi normalitas tiap rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeringkat keempat keluarga selang menurut tingkat ketahanannya terhadap penyimpangan normalitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paling tangguh: proporsi Wilson/Agresti–Coull &amp; selang-t n besar</li>
    <li>Menengah: Welch t / paired t pada n sedang</li>
    <li>Paling rapuh: selang χ² (varians) dan F (nisbah varians)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui urutan kerapuhan membantu analis memprioritaskan pemeriksaan histogram pada kasus χ² dan F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda bintang kehati-hatian ekstra setiap kali menyusun selang untuk σ² atau σ_1²/σ_2².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data miring n = 45, selang-t rata-rata masih cukup aman dipakai, tetapi selang χ² simpangan baku TIDAK aman dipakai. Latihan: urutkan 3 skenario dari paling aman hingga paling rapuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan metodologis kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan peringatan Bab 5C, Bab 8C, dan Bab 9D. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua selang kepercayaan sama-sama terlindungi oleh Teorema Batas Pusat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mengklasifikasikan lima soal cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rumus, distribusi, derajat bebas, dan angka patokan untuk lima skenario soal berbeda tanpa menghitung angka akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan pemilihan rumus yang tepat di bawah tekanan waktu</li>
    <li>Pencantuman syarat utama yang perlu dicek</li>
    <li>Verifikasi terhadap pohon keputusan Bab 10A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan memilih metode di langkah pertama adalah separuh kemenangan penyelesaian soal statistika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 4 kolom: Soal, Parameter, Distribusi/Rumus, Syarat Utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario: 'Membandingkan proporsi kelulusan 2 fakultas (n_1=80, n_2=120)' → p_1 − p_2 | Normal-z (Bab 7A) | Cek keempat jumlah ≥ 10. Latihan: klasifikasikan skenario 'estimasi ragam mesin tunggal n=20'.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konseptual pemilihan metode.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menggunakan tabel rujukan lengkap Bab 11. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mulai menghitung rata-rata sebelum mengidentifikasi jenis parameter dan hubungannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel rumus selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh rumus selang kepercayaan dari Buku 12 dan Buku 13 ke dalam satu tabel referensi komprehensif beserta derajat bebas, syarat, dan patokannya.</p>

  <details>
  <summary><h3>A. Matriks rumus parameter tunggal (μ, p, σ²)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan baris lengkap untuk μ (z &amp; t), p (Wald, AC, Wilson), serta σ²/σ (χ²) dalam satu pandangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi notasi α dan α/2</li>
    <li>Pencantuman rumus SE dan nilai kritis masing-masing</li>
    <li>Catatan syarat keberlakuan tiap baris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu tabel kompak memangkas risiko salah salin rumus atau salah derajat bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cetak atau simpan tabel ini sebagai referensi cepat selama latihan Bab 13–19.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris proporsi Wilson mencantumkan penyebut 1 + z²/n dan pusat bergeser; baris varians χ² mencantumkan penyebut χ² besar di kiri dan kecil di kanan. Latihan: tambahkan kolom 'Bentuk Simetris?' (Ya/Tidak).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan satu parameter Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–3 dan Bab 8 bersama Buku 12. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi z_{α/2} pada selang satu sisi.</p>

  </details>

  <details>
  <summary><h3>B. Matriks rumus dua parameter (selisih dan nisbah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan baris lengkap untuk μ_1−μ_2 (z, pooled t, Welch t), μ_d (paired t), p_1−p_2 (Wald, AC), dan σ_1²/σ_2² (F).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat bebas masing-masing rumus tertera tegas</li>
    <li>Pencantuman angka patokan 0 vs. 1</li>
    <li>Pemisahan jelas independen vs. berpasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel berdampingan mempermudah pembedaan pooled t (df = n_1+n_2−2) dari Welch t (df_W) dan paired t (df = n−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi baris df setiap kali membaca tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paired t: df = n_pasangan − 1, patokan 0. Nisbah varians: df = (n_1−1, n_2−1), patokan 1. Latihan: periksa rumus mana yang memiliki dua nilai kritis berbeda (χ² dan F).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan dua parameter Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 4–7 dan Bab 9. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan df = n_1 + n_2 − 2 untuk data berpasangan.</p>

  </details>

  <details>
  <summary><h3>C. Matriks rumus ukuran sampel minimum (μ dan p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan rumus n minimum untuk satu rata-rata, satu proporsi, dan selisih dua proporsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua rumus wajib menggunakan pembulatan ke atas (ceiling)</li>
    <li>Faktor 0,25 untuk 1 proporsi vs. 0,50 per grup untuk 2 proporsi</li>
    <li>Tambahan koreksi FPC dan non-respons</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan mencegah salah pakai konstanta 0,25 vs. 0,50 dalam perencanaan survei.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kolom 'Asumsi Awal' untuk mencatat apakah σ atau p* berasal dari studi pilot atau batas konservatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1 rata-rata: ⌈(zσ/E)²⌉; 1 proporsi konservatif: ⌈0,25z²/E²⌉; 2 proporsi konservatif seimbang: ⌈0,50z²/E²⌉ per grup. Latihan: bandingkan ketiga rumus pada z=1,96, E=0,04 (dengan σ=0,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman Bab 3, Bab 7D, dan Buku 12 Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan perencanaan sampel lintas buku. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua rumus ukuran sampel cukup memakai pembulatan matematika biasa.</p>

  </details>

  <details>
  <summary><h3>D. Cek silang konsistensi notasi pada seluruh tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tabel agar seluruh parameter (μ, p, σ²), statistik (x̄, p̂, s²), dan nilai kritis akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol akar kuadrat pada seluruh SE</li>
    <li>Simbol α/2 pada dua sisi vs. α pada satu sisi</li>
    <li>Tanda + dan − benar pada batas bawah dan atas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan satu kali memastikan seluruh tabel rujukan bebas salah cetak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan satu contoh numerik dari tiap bab terhadap rumus di tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji baris F: batas bawah membagi f_{α/2; df1,df2}, batas atas mengalikan f_{α/2; df2,df1}. Cocok dengan Bab 9A! Latihan: uji baris χ² pada df=19.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit internal dokumen rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keterpaduan sebelum daftar kesalahan umum Bab 12. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa meletakkan tanda kurung di sekitar (n − 1) atau (n_1 + n_2 − 2).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan satu baris keluaran penting per kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan contoh format baris laporan standar untuk tiap keluarga selang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format satu kalimat padat berisi CI, C, n, dan simpulan patokan</li>
    <li>Konsistensi dua desimal (numerik) dan tiga desimal (proporsi)</li>
    <li>Kesiapan diteruskan ke laporan Bab 17–19</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format standar mempercepat penulisan bab hasil penelitian maupun memo manajemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin templat kalimat dan ganti angka sesuai data Anda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'CI 95% selisih proporsi p_1 − p_2 = [0,008; 0,232] (n_1=n_2=150, Wald); seluruhnya &gt; 0 sehingga Kampanye A unggul.' Latihan: tulis format satu baris untuk rasio varians Bab 9A.</p>

  <h4>Batas Cakupan</h4>
  <p>Templat komunikasi ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke Bab 12 dan Bab 19. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka mentah tanpa menuliskan apa yang dikurangi (grup 1 − grup 2) atau dibagi (grup 1 / grup 2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum selang khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi empat kekeliruan teknis yang paling sering terjadi pada selang proporsi, selisih dua sampel, varians χ², dan rasio F beserta koreksinya.</p>

  <details>
  <summary><h3>A. Memakai Wald pada proporsi ekstrem atau n kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kegagalan selang Wald dan menunjukkan perbaikan instan memakai Wilson atau Agresti–Coull.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala batas negatif atau &gt; 1</li>
    <li>Cakupan aktual jatuh di bawah nominal 95%</li>
    <li>Solusi: pindah ke Bab 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan Wald terjadi karena asumsi hampiran Normal diuji pada terlalu sedikit kejadian sukses/gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung x dan n − x; tolak Wald begitu salah satunya &lt; 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus x = 1, n = 25 memberi batas bawah Wald −0,037 (mustahil!), sedangkan Wilson memberi [+0,007; +0,195] yang sah dan akurat. Latihan: audit kasus x = 28, n = 30 (gagal = 2 &lt; 10!).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 1–2.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan Bab 1B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek x ≥ 10 dan lupa mengecek n − x ≥ 10 ketika proporsi dekat 100%.</p>

  </details>

  <details>
  <summary><h3>B. Memperlakukan data berpasangan sebagai independen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kerugian presisi (melebarnya SE) ketika data sebelum–sesudah salah dihitung memakai rumus independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya pengurangan −2ρσ_1σ_2</li>
    <li>Risiko salah menyimpulkan 'tidak ada beda' (false negative)</li>
    <li>Perbaikan: buat kolom d_i dan pakai Bab 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan ini mengabaikan struktur desain eksperimen dan menggandakan galat acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu apakah kedua kolom memiliki ID objek yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 6B (ρ = 0,85), kesalahan memakai rumus independen membuat ME membengkak lebih dari 2,5× lipat! Latihan: periksa kembali satu soal berpasangan apakah df sudah tepat n − 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 4F dan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan tersering dalam tugas perbandingan dua kondisi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dan s tiap kolom terpisah tanpa pernah menghitung selisih baris d_i.</p>

  </details>

  <details>
  <summary><h3>C. Menukar pembagi χ² atau memakai s² ± ME untuk varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki dua salah langkah klasik pada selang varians dan nisbah F.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>χ² besar masuk ke penyebut batas BAWAH (L), χ² kecil ke batas ATAS (U)</li>
    <li>Tidak ada bentuk simetris ± ME pada χ² maupun F</li>
    <li>Selalu tarik akar untuk mengembalikan satuan simpangan baku σ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan menukar penyebut menghasilkan selang terbalik di mana L &gt; U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu: pastikan L &lt; s² &lt; U (dan 1 nilai di dalam [L, U] untuk rasio s_1²/s_2²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh CI varians = [25,4; 6,2], pembagi χ² pasti tertukar! Nilai yang sah adalah [6,2; 25,4] mm² (dan CI σ = [2,49; 5,04] mm). Latihan: periksa urutan kuantil F pada Bab 9C.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketelitian aritmetika sebelum latihan Bab 13–14. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat batas CI varians ketika soal menanyakan simpangan baku σ.</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan pooled proporsi p̂_gab untuk selang kepercayaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rumus galat baku uji hipotesis H_0: p_1 = p_2 dari rumus selang kepercayaan p_1 − p_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji H_0: p_1 = p_2 mengasumsikan p_1 = p_2 → pakai p̂_gab</li>
    <li>Selang kepercayaan tidak mengasumsikan p_1 = p_2 → jangan pakai p̂_gab</li>
    <li>Koreksi selisih angka terutama bila p̂_1 jauh dari p̂_2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada konstruksi CI beda dua proporsi, kedua proporsi sampel dipertahankan terpisah di dalam akar SE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ada dua pasang p̂_1(1−p̂_1)/n_1 + p̂_2(1−p̂_2)/n_2 terpisah di bawah tanda akar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila p̂_1 = 0,80 dan p̂_2 = 0,20 dengan n_1 = n_2 = 100, p̂_gab = 0,50 memberi SE = 0,0707, padahal SE CI benar = √(0,16/100 + 0,16/100) = 0,0566 (20% lebih kecil!). Latihan: jelaskan kapan perbedaan kedua SE paling kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembedaan teknis khusus dua proporsi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7A terhadap salah hafal rumus Rumpun 04. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus SE uji hipotesis ke dalam perhitungan selang kepercayaan dua proporsi.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa akhir empat titik untuk selang khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan cek cepat empat titik sebelum menutup setiap perhitungan Buku 13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Pilihan rumus sesuai tipe data &amp; struktur pasangan?</li>
    <li>2. Syarat koreksi (Wilson/AC/Welch/FPC) sudah dicek?</li>
    <li>3. L &lt; titik duga &lt; U dan satuan konsisten?</li>
    <li>4. Patokan pembanding benar (0 untuk selisih, 1 untuk rasio)?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa ringkas menjaga kualitas laporan lintas tujuh jenis rumus berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat cek pada setiap paket latihan Bab 13–15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat memeriksa CI rasio varians, cek 4 langsung mengingatkan agar membandingkan batas terhadap angka 1 (bukan 0). Latihan: audit satu jawaban beda dua proporsi memakai 4 cek ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu manual tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum blok latihan Bab 13–15. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung berpindah ke soal berikutnya tanpa memverifikasi L &lt; penduga titik &lt; U.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan proporsi</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpadu ini menguji penguasaan selang Wald, Agresti–Coull, Wilson, Aturan 3, ukuran sampel proporsi, dan beda dua proporsi.</p>

  <details>
  <summary><h3>A. Soal selang proporsi sampel besar (Wald)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung CI 95% dan 99% dari survei n = 400 dengan x = 220 suara mendukung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p̂ = 0,55, cek x = 220 dan n−x = 180 ≥ 10</li>
    <li>SE = √(0,55×0,45/400) = 0,0249</li>
    <li>Pelaporan dalam format poin persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan memastikan ketepatan hitung akar dan pembulatan tiga desimal proporsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan hasil baik dalam desimal maupun persen satu desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p̂=0,55, SE=0,0249. CI 95% = 0,55 ± 0,0488 = [0,5012; 0,5988] (50,1%–59,9%). Latihan: tentukan apakah klaim mayoritas (&gt;50%) didukung di taraf 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel besar lolos syarat Wald.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan p̂ menjadi 0,6 sehingga menggeser pusat selang 5 poin persen.</p>

  </details>

  <details>
  <summary><h3>B. Soal koreksi Agresti–Coull dan Wilson (kejadian jarang)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan CI 95% untuk x = 3 cacat dari n = 30 sampel menggunakan kedua metode koreksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti syarat Wald gagal (x = 3 &lt; 10)</li>
    <li>Agresti–Coull: p̃ = 5/34</li>
    <li>Perbandingan dengan selang skor Wilson</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan keduanya langsung mengasah pemahaman bahwa kedua metode bebas masalah batas negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung masing-masing secara rapi lalu sajikan berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>AC: p̃=5/34=0,1471, SE=0,0607 → [0,0280; 0,2661]. Wilson (D=1+1,96²/30=1,1281): [0,0346; 0,2562]. Latihan: uji Aturan 3 jika x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kejadian jarang taraf 95%.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan selang Wald mentah saat x = 3.</p>

  </details>

  <details>
  <summary><h3>C. Soal ukuran sampel survei proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan n minimum untuk target E = 0,03 (95%) dengan p* konservatif 0,50 serta skenario p* = 0,25.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konservatif: n = 1.068</li>
    <li>Dengan p* = 0,25: n = 801</li>
    <li>Penyesuaian jika tingkat respons 80%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan menekankan aturan ceiling dan perhitungan biaya undangan survei.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan nilai pecahan sebelum dibulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p*=0,50 → 1,96²×0,25/0,03² = 1.067,11 → <strong>1.068</strong> responden (dengan respons 80%: kirim 1.335). p*=0,25 → 1,96²×0,1875/0,03² = 800,33 → <strong>801</strong> responden. Latihan: hitung ulang dengan FPC untuk populasi N = 2.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Perencanaan survei satu proporsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 3. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan 1.067,11 turun ke 1.067.</p>

  </details>

  <details>
  <summary><h3>D. Soal beda dua proporsi independen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun CI 95% untuk membandingkan tingkat kepuasan dua cabang toko (Cabang A: 140/200; Cabang B: 112/200).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p̂_A = 0,70, p̂_B = 0,56, selisih = +0,14</li>
    <li>SE tanpa pooling</li>
    <li>Kesimpulan terhadap angka nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang beda dua proporsi langsung menunjukkan rentang keunggulan nyata Cabang A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keempat nilai x dan n−x ≥ 10 sebelum menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE = √(0,21/200 + 0,2464/200) = 0,0478. CI 95% = 0,14 ± 0,0936 = [0,0464; 0,2336]. Seluruhnya &gt; 0 → Cabang A lebih tinggi! Latihan: hitung dengan Agresti–Caffo.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua proporsi independen sampel besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 7. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan proporsi gabungan p̂_gab = 252/400 = 0,63 untuk menghitung SE.</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan dan cek balik seluruh paket proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil Bab 13A–13D terhadap batas [0, 1] atau [−1, +1] serta menguji titik tengah Wald.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek titik tengah CI simetris Wald</li>
    <li>Cek asimetri alami pada Wilson</li>
    <li>Cek pembulatan ke atas pada Bab 13C</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan akhir mencegah kesalahan tanda dan batas yang merusak keandalan laporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap soal memakai daftar periksa Bab 12E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 13A, p̂ = 0,55 berada tepat di tengah CI Wald; pada Bab 13B, pusat Wilson sedikit tertarik ke atas mendekati 0,50 (normal dan tepat). Latihan: cek ulang angka 1.335 undangan kirim.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kendali mutu Bab 12E. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada angka kalkulator tanpa memastikan satuan persen atau desimal konsisten.</p>

  </details>

  <details>
  <summary><h3>F. Menulis kalimat simpulan publik siap pakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah keempat angka hasil Bab 13A–13D menjadi kalimat Bahasa Indonesia baku bagi pembaca awam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas salah tafsir peluang parameter</li>
    <li>Mencantumkan poin persen jelas</li>
    <li>Menyertakan taraf kepercayaan dan n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat publik yang jelas meningkatkan nilai guna analisis proporsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 1 kalimat padat untuk masing-masing soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh 13D: 'Dengan tingkat kepercayaan 95%, tingkat kepuasan Cabang A diperkirakan 4,6 hingga 23,4 poin persen lebih tinggi dibandingkan Cabang B (n = 200 per cabang).' Latihan: tulis kalimat serupa untuk hasil Bab 13B (Wilson).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan komunikasi survei.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum latihan selisih rerata Bab 14. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan lebar selang dan hanya menyebut 'Cabang A menang 14%'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan selisih rerata</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penyelesaian soal selang selisih dua rata-rata untuk ketiga kasus: sampel besar (z), sampel kecil independen (pooled/Welch t), dan data berpasangan (paired t).</p>

  <details>
  <summary><h3>A. Soal dua sampel besar independen (z)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun CI 95% selisih gaji rata-rata dua kota (n_1=64, x̄_1=8,4 jt, σ_1=2,0; n_2=49, x̄_2=7,6 jt, σ_2=1,4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih titik = 0,80 jt</li>
    <li>SE = √(4/64 + 1,96/49) = 0,3202 jt</li>
    <li>Interpretasi posisi angka 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Varians dijumlahkan dari dua kelompok independen untuk mengukur ketidakpastian selisih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung masing-masing σ²/n terlebih dahulu, jumlahkan, baru tarik akar kuadrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE = √(0,0625 + 0,0400) = 0,3202. CI 95% = 0,80 ± 0,63 = [0,17; 1,43] juta rupiah (seluruhnya &gt; 0). Latihan: hitung ulang pada taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sampel besar independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengurangkan varians: √(0,0625 − 0,0400) = 0,15.</p>

  </details>

  <details>
  <summary><h3>B. Soal dua sampel kecil independen (pooled dan Welch)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan perbandingan dua teknik produksi (n_1=10, x̄_1=52,4, s_1=4,0; n_2=12, x̄_2=49,2, s_2=3,5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek rasio simpangan baku 4,0/3,5 = 1,14 ≤ 2</li>
    <li>Hitung s_p² (df = 20) dan bandingkan dengan Welch t</li>
    <li>Putusan terhadap angka nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyelesaikan kedua metode pada data serupa menegaskan kekonsistenan keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE dan df masing-masing metode lalu bandingkan batas bawah serta batas atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pooled (df=20): s_p²=(9×16+11×12,25)/20=13,9375, s_p=3,7333, SE=1,5981, t=2,0860 → CI 95%=3,20 ± 3,33 = [-0,13; 6,53]. (Melintasi 0 tipis!). Latihan: verifikasi Welch df ≈ 18,1.</p>

  <h4>Batas Cakupan</h4>
  <p>Sampel kecil independen Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan df = 10 + 12 = 22 (lupa mengurangi 2).</p>

  </details>

  <details>
  <summary><h3>C. Soal data berpasangan (sebelum–sesudah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung CI 95% atas penurunan waktu tempuh (n = 12 pasangan, d̄ = −4,8 menit, s_d = 3,6 menit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>df = 12 − 1 = 11</li>
    <li>SE_d = 3,6 / √12 = 1,0392 menit</li>
    <li>Kesimpulan penghematan waktu terhadap 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang negatif seluruhnya berarti waktu tempuh setelah perubahan berkurang secara meyakinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanda minus pada d̄ dipertahankan konsisten dengan definisi (Sesudah − Sebelum).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t_{0,025;11} = 2,2010, ME = 2,29. CI 95% = [-7,09; -2,51] menit (waktu turun 2,5 s.d. 7,1 menit!). Latihan: tafsirkan jika definisi dibalik (Sebelum − Sesudah).</p>

  <h4>Batas Cakupan</h4>
  <p>Data berpasangan dengan d_i hampir Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai df = 22 alih-alih df = 11.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan perbandingan presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa titik tengah ketiga selang Bab 14A–14C serta membandingkan pengaruh ukuran sampel dan korelasi pasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek (L+U)/2 tepat sama dengan selisih titik</li>
    <li>Cek batas nol pada masing-masing simpulan</li>
    <li>Pengingat memilih Welch bila ragu pada rasio s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi titik tengah mencegah salah tanda saat mengurangkan rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan tabel 3 baris: Kasus, Metode, df, CI 95%, Status 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 14A (z, nol di luar), 14B (t df=20, nol di dalam tipis), 14C (paired t df=11, nol di luar). Latihan: jelaskan tindakan logis berikutnya untuk kasus 14B yang belum tegas.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman Bab 4–6. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan menit atau juta rupiah pada baris kesimpulan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membalik tanda dan efek taraf 99%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang Bab 14A dan 14C pada taraf 99% untuk mengamati pelebaran terhadap posisi angka 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfirmasi titik tengah tetap tidak berubah</li>
    <li>Periksa apakah status nol berubah di taraf lebih ketat</li>
    <li>Tulis simpulan keputusan yang jujur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan taraf ke 99% menguji seberapa kokoh bukti perbedaan dua kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan SE dengan nilai kritis 99% masing-masing distribusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 14C (df=11, t_{0,005;11} = 3,1058): ME = 3,23 → CI 99% = [-8,03; -1,57] menit (tetap seluruhnya negatif!). Latihan: cek status nol 14A pada taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sensitivitas taraf kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita perbandingan dua kelas Bab 15. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai kritis 99% untuk df=11 sama dengan z=2,5758.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita perbandingan dua kelas</h2></summary>

<p><strong>Catatan:</strong> Bab studi soal cerita ini menerapkan selang selisih dua rata-rata (Welch/pooled t) dan nisbah dua varians (F) pada evaluasi dua kelas yang diajar dengan metode berbeda.</p>

  <details>
  <summary><h3>A. Membaca konteks dua kelas dan memilih desain analisis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kedua kelas terdiri dari siswa berbeda (independen) serta mencatat n, x̄, dan s masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas Eksperimen: n_1=20, x̄_1=81,5, s_1=7,2</li>
    <li>Kelas Kontrol: n_2=18, x̄_2=75,0, s_2=9,0</li>
    <li>Identifikasi status independen dan tak diketahui σ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama memastikan tidak ada siswa yang mengikuti kedua kelas sekaligus sehingga model independen Bab 5 sah dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio s_max/s_min = 9,0/7,2 = 1,25 (cukup dekat, namun Welch t tetap aman).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data akhir semester: Kelas Eksperimen unggul titik duga +6,5 poin dengan simpangan baku sedikit lebih rapat (7,2 vs. 9,0). Pertanyaan: apakah keunggulan ini melampaui variasi acak dan berapa besar rentang wajarnya? Latihan: tuliskan parameter target μ_1 − μ_2.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus pendidikan sintetis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10A dalam skenario akademik nyata. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan metode baru lebih unggul 6,5 poin tanpa mengukur ketidakpastian sampling.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun selang-t Welch 95% untuk selisih nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung SE Welch, derajat bebas Satterthwaite df_W, dan CI 95% bagi μ_1 − μ_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SE = √(7,2²/20 + 9,0²/18) = √(2,592 + 4,500) = 2,6631</li>
    <li>df_W ≈ 32,6</li>
    <li>CI 95% = 6,50 ± ME</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan menunjukkan batas bawah dan batas atas keunggulan nyata metode baru pada populasi siswa serupa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE terlebih dahulu, tentukan df_W, lalu susun [L, U].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE = 2,6631. df_W = 32,6. Dengan t_{0,025;32} = 2,0369 (konservatif): ME = 5,42 → CI 95% = [1,08; 11,92] poin. Latihan: bandingkan dengan hasil pooled t (df=36).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain dua sampel independen.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 5B pada kasus utuh. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan df = 17 konservatif tanpa mengecek betapa dekatnya dengan df_W = 32,6.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa selang nisbah varians kedua kelas (F)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun CI 95% untuk σ_1²/σ_2² guna memeriksa apakah kelas eksperimen juga benar-benar lebih seragam nilainya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>r = 7,2² / 9,0² = 51,84 / 81,0 = 0,64</li>
    <li>df = (19, 17)</li>
    <li>Uji posisi angka 1 pada selang rasio</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengevaluasi rasio varians melengkapi evaluasi rata-rata agar aspek pemerataan belajar ikut terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat resiprokal F untuk memperoleh batas bawah dan atas rasio varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan f_{0,025;19,17} = 2,6331 dan f_{0,025;17,19} = 2,5670: CI 95% (σ_1²/σ_2²) = [0,24; 1,64]. Angka 1 masih di dalam → belum terbukti keragaman berbeda! Latihan: tarik akar untuk rasio σ_1/σ_2.</p>

  <h4>Batas Cakupan</h4>
  <p>Dengan asumsi kedua kelas cukup Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9A secara paralel dengan Bab 5B. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode baru pasti menyeragamkan nilai siswa hanya karena s_1 = 7,2 &lt; s_2 = 9,0.</p>

  </details>

  <details>
  <summary><h3>D. Menilai signifikansi praktis dan rekomendasi sekolah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan bukti CI rata-rata (+1,1 s.d. +11,9 poin) dengan catatan biaya pelatihan guru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan minimal terpercaya ≈ +1,1 poin (masih agak lebar)</li>
    <li>Belum ada bukti kuat perbedaan keragaman</li>
    <li>Saran uji lanjutan dengan sampel lebih besar atau desain acak penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan pendidikan mempertimbangkan sekaligus batas bawah efek, biaya implementasi, dan kemungkinan faktor perancu non-acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 1 paragraf simpulan seimbang berisi rentang manfaat dan catatan keterbatasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas Eksperimen unggul secara statistik (0 di luar CI 95%), namun karena batas bawahnya baru +1,1 poin dan pengajar/jadwal mungkin berbeda, disarankan uji lanjutan satu semester lagi sebelum adopsi penuh sekolah. Latihan: ubah rekomendasi bila batas bawah mencapai +6,0 poin.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kebijakan pendidikan kontekstual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 13 dengan Bab 10B Buku 12. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim metode baru 'terbukti menaikkan nilai 6,5 poin untuk semua sekolah' dari satu eksperimen kelas.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat laporan perbandingan dua kelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan ringkasan angka lengkap kedua kelas, kedua selang (Welch t &amp; F), dan catatan asumsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas n, x̄, s masing-masing kelas</li>
    <li>Baris CI 95% μ_1−μ_2 dan σ_1²/σ_2²</li>
    <li>Catatan batasan non-acak jika relevan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan rapi siap dilampirkan dalam rapat evaluasi kurikulum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi titik tengah CI selisih = 6,50 dan posisi 1 di dalam CI rasio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 'μ_1−μ_2: CI 95% [+1,08; +11,92] poin (Welch t, nol di luar); σ_1²/σ_2²: CI 95% [0,24; 1,64] (F, satu di dalam).' Latihan: tambahkan baris perbandingan taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan ringkas satu blok.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum Bab 16 tentang taksiran selisih nyata. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencatat satuan poin atau urutan pengurangan (Eksperimen − Kontrol).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir selisih nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah penalaran untuk menilai batas besaran efek nyata (effect size) dan kewajaran lebar selang selisih maupun rasio sebelum melakukan keputusan besar.</p>

  <details>
  <summary><h3>A. Aturan cepat selang 95% selisih dua proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir ME_95 untuk beda dua proporsi berukuran sama n dengan batas atas konservatif √2 / √n ≈ 1,4 / √n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan: 1,96 × √(0,25/n + 0,25/n) = 1,96 × 0,707/√n ≈ 1,39/√n</li>
    <li>Cek cepat saat membaca berita survei dua kandidat</li>
    <li>Perbandingan dengan batas 1/√n satu proporsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua kelompok independen seimbang berukuran n, margin galat 95% selisih dua proporsi tidak pernah melebihi ≈ 1,39/√n (paling aman: 1,4/√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Akar n kelompok → bagi 1,4 dengan √n untuk mendapat batas atas ME selisih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua survei masing-masing n = 400 (√400 = 20), ME selisih maksimum ≈ 1,4/20 = 0,07 (7 poin persen!). Maka selisih 4 poin persen (52% vs. 48%) masih berada nyaman di dalam derau sampling! Latihan: taksir ME selisih untuk n = 100 per grup (14 poin persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas atas konservatif khusus dua sampel independen seimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas heuristik cepat Buku 12 Bab 16 ke perbandingan dua proporsi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih 52% vs. 48% pada dua sampel n = 100 sudah bukti kemenangan telak.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir batas bawah efek yang masih mungkin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memfokuskan mata pada ujung selang yang paling dekat ke angka nol (efek konservatif minimum) sebelum bertindak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika CI = [+0,5; +15,0], rencana anggaran harus tahan bahkan bila efek asli cuma +0,5!</li>
    <li>Mengabaikan titik tengah sebagai satu-satunya angka proyeksi</li>
    <li>Menilai risiko skenario terburuk (worst-case plausible)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam keputusan investasi atau medis, batas selang terdekat ke nol menggambarkan skenario manfaat terlemah yang masih masuk akal menurut data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan proyek pada angka batas bawah L terlebih dahulu (bukan hanya x̄_1 − x̄_2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluncuran fitur baru punya CI kenaikan laba [+Rp2 jt; +Rp40 jt]/bulan dengan biaya perawatan Rp5 jt/bulan. Karena skenario wajar terendah (+Rp2 jt) masih di bawah biaya Rp5 jt, risiko rugi masih nyata! Latihan: evaluasi ambang kelayakan bila biaya Rp1 jt/bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis risiko berbasis ujung selang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 17 tentang keputusan anggaran. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun anggaran balik modal hanya dari batas atas optimis selang kepercayaan.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali selisih statistik besar vs. efek kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besar efek terstandar sederhana d ≈ (x̄_1 − x̄_2) / s_p untuk memisahkan signifikansi statistik dari makna praktis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Patokan kasar Cohen: d ≈ 0,2 (kecil), 0,5 (sedang), 0,8 (besar)</li>
    <li>Mengapa CI sangat sempit pada n = 10.000 tetap bisa berarti d = 0,05</li>
    <li>Menghindari bias 'sampel raksasa'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek terstandar Cohen's d = (x̄_1 − x̄_2)/s_p menyatakan selisih dua rata-rata dalam satuan simpangan baku gabungan, bebas ukuran sampel n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi selisih titik dengan s_p untuk melihat seberapa besar pergeseran relatif terhadap keragaman alami.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 15 (x̄_1−x̄_2 = 6,5, s_p ≈ 8,1): d ≈ 6,5/8,1 = 0,80 (efek terstandar besar!). Sebaliknya bila selisih 0,5 poin pada s = 10 (d = 0,05), meski signifikan di n = 50.000, efek nyatanya nyaris tak terasa. Latihan: hitung d untuk Bab 5A.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ringkas effect size deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10B Buku 12. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai selang yang jauh dari 0 karena n raksasa dengan besarnya efek nyata.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir kewajaran lebar selang nisbah varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati mengapa selang F hampir selalu tampak sangat lebar pada sampel kecil (n &lt; 20).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians jauh lebih sulit ditaksir presisi dibanding rata-rata</li>
    <li>Pada n = 10, CI 95% rasio varians mudah membentang 15× lipat</li>
    <li>Pentingnya menaikkan n bila keragaman merupakan target utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n_1 = n_2 = 10, rasio f_{0,025;9,9}² = 4,026² = 16,2 → batas atas selang rasio selalu sekitar 16 kali lipat batas bawahnya!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta 16× pada n=10 untuk tidak kaget atau salah curiga saat menghitung selang F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 9A (n_1=n_2=10): batas bawah 0,64 dan batas atas 10,31 (rasio 10,31/0,64 = 16,2 tepat = f²!). Untuk memangkas rasio itu ke bawah 3×, butuh n ≥ 50 per kelompok! Latihan: hitung rasio batas atas/bawah pada n_1=n_2=15 (df=14).</p>

  <h4>Batas Cakupan</h4>
  <p>Karakteristik presisi alami distribusi F.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan lebarnya hasil Bab 9A dan Bab 15C. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka ada salah hitung hanya karena selang rasio varians sampel kecil sangat lebar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menilai empat selang selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan mana dari empat proyek yang paling layak didanai berdasarkan batas bawah efek, ukuran n, dan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek A: [+2; +4] (pasti kecil namun stabil)</li>
    <li>Proyek B: [−1; +25] (potensi besar tetapi belum pasti)</li>
    <li>Proyek C: [+6; +12] (pasti melampaui biaya Rp4)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menilai rentang penuh menghasilkan keputusan alokasi sumber daya yang jauh lebih rasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan batas bawah masing-masing proyek terhadap biaya tetap Rp4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek C jelas terbaik karena bahkan skenario terburuknya (+6) sudah melampaui biaya (+4). Proyek B layak uji percontohan lanjutan karena batas atasnya tinggi namun belum cukup bukti. Latihan: putuskan kelayakan Proyek D ([−8; −2]).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penalaran keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung Bab 17. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih Proyek B semata-mata karena memiliki batas atas paling tinggi (+25).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Selang dan keputusan anggaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoperasionalkan selang selisih rata-rata dan selisih proporsi dalam keputusan anggaran: memilih satu pemasok, mengevaluasi proyek percontohan, dan menghitung proyeksi total biaya.</p>

  <details>
  <summary><h3>A. Memproyeksikan selisih total anggaran dari CI selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalikan kedua ujung CI selisih rata-rata dengan volume unit tahunan N untuk menghitung selang penghematan/tambahan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi minimum = N × L dan maksimum = N × U</li>
    <li>Contoh penghematan bahan bakar armada 100 truk</li>
    <li>Menjaga satuan mata uang jelas (juta/miliar rupiah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi anggaran berbasis selang memberikan rentang realistis bagi tim keuangan dibandingkan satu angka tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua batas [L, U] per unit dengan jumlah unit populasi N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji coba ban hemat energi pada 20 truk memberi CI 95% penghematan [0,8; 2,4] juta Rp/truk/tahun. Untuk armada 100 truk, penghematan tahunan diperkirakan antara Rp80 juta dan Rp240 juta! Latihan: evaluasi kelayakan bila harga upgrade total Rp100 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sementara volume N bersifat tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Buku 12 Bab 18C ke keputusan selisih dua opsi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kelayakan anggaran hanya memakai titik tengah Rp160 juta tanpa memeriksa skenario bawah Rp80 juta.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung selang penghematan konversi pada e-commerce</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah selang beda proporsi konversi (p_1 − p_2) menjadi rentang tambahan transaksi dan pendapatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan pesanan = jumlah pengunjung × CI selisih proporsi</li>
    <li>Kalikan rata-rata nilai transaksi untuk estimasi omzet</li>
    <li>Contoh keputusan peluncuran desain baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menerjemahkan poin persen menjadi nilai rupiah mempermudah pimpinan menilai signifikansi bisnis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan proporsi sudah dalam desimal sebelum dikalikan jumlah pengunjung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 50.000 pengunjung/bulan dan CI 95% kenaikan konversi [+0,004; +0,016], tambahan pesanan = 200 hingga 800/bulan. Pada nilai rata-rata Rp250 rb/pesanan, tambahan omzet = Rp50 jt s.d. Rp200 jt/bulan. Latihan: hitung ulang jika jumlah pengunjung hanya 10.000/bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi pendapatan sederhana tanpa efek elastisitas harga.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7C ke kalkulasi finansial nyata. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan persen bulat (0,4 bukan 0,004) dengan jumlah pengunjung sehingga proyeksi membengkak 100×.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur anggaran sampel bila hasil masih melintasi ambang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan lanjut/berhenti (go/no-go) saat batas bawah selang belum menutup biaya investasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario L &gt; biaya: lanjutkan (Go)</li>
    <li>Skenario U &lt; biaya: hentikan (No-Go)</li>
    <li>Skenario L &lt; biaya &lt; U: perluas uji pilot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip tiga zona Buku 12 Bab 17 berlaku langsung dengan mengganti batas target T menjadi titik impas (break-even).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik impas pada garis bilangan terhadap [L, U].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada armada truk Bab 17A (CI [Rp80 jt; Rp240 jt]), bila biaya upgrade Rp100 jt, titik impas ada di dalam selang → bijak menambah sampel uji coba menjadi 40–50 truk dulu sebelum membeli penuh! Latihan: putuskan bila biaya upgrade Rp60 jt.</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan manajerial bertahap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kerangka tiga zona Buku 12 Bab 17A. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan proyek potensial semata karena batas bawahnya sedikit di bawah biaya tanpa mempertimbangkan uji tambahan.</p>

  </details>

  <details>
  <summary><h3>D. Menimbang keragaman biaya (nisbah varians) dalam anggaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pemasok dengan biaya rata-rata sama tetapi varians lebih kecil sering lebih disukai untuk kestabilan arus kas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko lonjakan biaya tak terduga pada σ besar</li>
    <li>Peran CI rasio varians dalam mengevaluasi stabilitas pemasok</li>
    <li>Keseimbangan lokasi dan risiko</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran operasional membutuhkan prediktabilitas tinggi, bukan sekadar rata-rata rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan baik selang selisih rata-rata maupun selang rasio varians dalam evaluasi pemasok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasok A dan B sama-sama berbiaya rata-rata Rp50 jt/bulan, namun bila CI rasio varians σ_A²/σ_B² = [0,15; 0,60] (seluruhnya &lt; 1), Pemasok A jelas lebih stabil dan aman bagi likuiditas. Latihan: tafsirkan kondisi bila CI rasio memuat 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangan risiko operasional dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi aplikasi finansial nyata bagi Bab 9. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga rata-rata sambil mengabaikan variabilitas keterlambatan dan biaya tak terduga.</p>

  </details>

  <details>
  <summary><h3>E. Templat memo rekomendasi anggaran berbasis selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun format memo 4 baris (Opsi, CI 95% Selisih, Rentang Rupiah, Putusan) untuk rapat keuangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencantuman eksplisit skenario bawah dan atas</li>
    <li>Penandaan asumsi ukuran populasi N</li>
    <li>Rekomendasi Go / No-Go / Uji Lanjutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memo terstruktur menghilangkan bias angka tunggal dalam perencanaan anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi keempat baris secara padat tanpa menyembunyikan lebar ketidakpastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 'Opsi Desain Baru | CI 95% p_1−p_2: [+0,4%; +1,6%] | Dampak: +Rp50–200 jt/bln | Biaya: Rp30 jt/bln | Putusan: Go.' Latihan: tulis memo serupa untuk kasus armada truk.</p>

  <h4>Batas Cakupan</h4>
  <p>Format komunikasi keuangan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar menuju kajian kasus Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengajukan proposal biaya dengan menjanjikan satu angka pasti tanpa rentang kepercayaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus selang beda dua mesin</h2></summary>

<p><strong>Catatan:</strong> Bab studi kasus ini menerapkan analisis ganda lengkap (selang-t Welch untuk selisih rata-rata μ_1 − μ_2 dan selang F untuk rasio varians σ_1²/σ_2²) pada perbandingan dua mesin pengisi kemasan.</p>

  <details>
  <summary><h3>A. Membaca konteks dua mesin dan memeriksa asumsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi sampel independen Mesin A dan Mesin B (masing-masing n = 16), satuan gram, dan ketiadaan pencilan berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin A: n_1=16, x̄_1=100,8 g, s_1=1,8 g</li>
    <li>Mesin B: n_2=16, x̄_2=99,4 g, s_2=1,6 g</li>
    <li>Target label kemasan: 100,0 g</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua aspek mutu diuji bersama: akurasi pusat (apakah μ_A − μ_B = 0) dan konsistensi presisi (apakah σ_A²/σ_B² = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ringkas kedua mesin lalu cek rasio s_max/s_min = 1,8/1,6 = 1,125.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih pusat = 100,8 − 99,4 = +1,40 g. Inspeksi histogram kedua mesin menunjukkan bentuk hampir simetris tanpa pencilan ekstrem, sehingga baik Welch t maupun selang F layak diterapkan. Latihan: cek apakah masing-masing mesin dekat target 100,0 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset sintetis realistis skala pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap awal Bab 10A. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan nilai x̄ tanpa memeriksa apakah simpangan baku kedua mesin berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung CI 95% selisih rata-rata (Welch t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung SE Welch, derajat bebas Welch–Satterthwaite df_W, dan CI 95% untuk μ_A − μ_B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SE = √(1,8²/16 + 1,6²/16) = 0,6021 g</li>
    <li>df_W = 29,6 (≈ 29)</li>
    <li>CI 95% = [0,17; 2,63] g</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh selang berada di atas angka nol sehingga Mesin A mengisi lebih berat secara meyakinkan pada taraf 95%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE, df_W, lalu susun (x̄_A − x̄_B) ± t_{0,025, df_W}·SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE = 0,6021, t_{0,025; 29,6} = 2,0435, ME = 1,23 → CI 95% = [0,17; 2,63] g. Karena 0 di luar selang, terbukti μ_A &gt; μ_B! Latihan: periksa apakah selang 99% masih bebas dari angka 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua sampel independen Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5B pada kasus produksi. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai z = 1,96 karena lupa bahwa σ_A dan σ_B tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung CI 95% nisbah varians kedua mesin (F)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang F untuk rasio σ_A²/σ_B² dan σ_A/σ_B dengan df = (15, 15).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>r = 1,8² / 1,6² = 3,24 / 2,56 = 1,2656</li>
    <li>df = (15, 15)</li>
    <li>Evaluasi posisi angka 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil uji rasio varians memastikan apakah perbedaan kedua mesin terletak pada kalibrasi pusat atau juga pada keausan mekanik (variabilitas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari f_{0,025;15,15}, bagi r untuk batas bawah, dan kalikan r untuk batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan f_{0,025;15,15} = 2,8621: CI 95% rasio varians = [0,44; 3,62]; rasio σ = [0,66; 1,90]. Angka 1 berada di tengah → tidak ada bukti presisi berbeda! Latihan: hitung ulang jika s_A = 3,2 dan s_B = 1,6.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi normalitas kedua mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9A pada kasus produksi. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuduh Mesin A sudah aus hanya karena s_A = 1,8 lebih besar 0,2 g dari s_B = 1,6.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun kesimpulan kalibrasi dan biaya bahan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan perbedaan +1,4 g menjadi dampak biaya kelebihan isi (overfill) pada produksi 100.000 kemasan/bulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan isi Mesin A dibanding Mesin B: 0,17 s.d. 2,63 g per kemasan</li>
    <li>Untuk 100.000 kemasan: selisih 17 kg hingga 263 kg bahan baku/bulan</li>
    <li>Saran tindakan: kalibrasi ulang setelan titik tengah Mesin A menuju 100,0 g</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data selang kepercayaan membuktikan bahwa perbaikan yang dibutuhkan adalah kalibrasi sederhana titik tengah, bukan penggantian komponen mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan batas selang selisih dengan volume produksi bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 100.000 kemasan/bulan, selisih isi A−B adalah [17,0; 263,0] kg/bulan (estimasi titik 140 kg). Solusi hemat: turunkan setelan kalibrasi Mesin A sebesar ~0,8 g ke target 100,0 g! Latihan: hitung dampak finansial bila harga bahan Rp80.000/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi teknik operasional sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan prinsip keputusan anggaran Bab 17A. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti seluruh mekanik Mesin A padahal konsistensi variansnya tidak terbukti berbeda dari Mesin B.</p>

  </details>

  <details>
  <summary><h3>E. Arsip hasil analisis lengkap dua mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter, kedua selang (Welch t &amp; F), cek balik, dan rekomendasi dalam satu blok laporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi titik tengah CI selisih = +1,40 g</li>
    <li>Verifikasi posisi 1 di dalam CI rasio F</li>
    <li>Siap dibandingkan dengan keluaran perangkat lunak di Bab 19</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi terstruktur memudahkan validasi silang manual terhadap perangkat lunak statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan seluruh input dan keluaran dalam satu tabel ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsip: 'n_A=n_B=16 | CI 95% μ_A−μ_B = [0,17; 2,63] g (Welch, 0 di luar) | CI 95% σ_A²/σ_B² = [0,44; 3,62] (F, 1 di dalam).' Latihan: konfirmasikan kesimpulan tetap sama bila menggunakan pooled t (df=30).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup studi kasus dua mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan uji langsung pada Bab 19. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi arah pengurangan (A − B) saat melaporkan kelebihan isi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Menyusun selang dari keluaran perangkat</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini melatih cara membaca, memverifikasi, dan melaporkan selang kepercayaan dari keluaran standar perangkat lunak statistik (R, Python/SciPy, Minitab, Excel) tanpa salah membaca opsi bawaan.</p>

  <details>
  <summary><h3>A. Membaca keluaran t.test / Welch t dan selang satu sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan angka kunci (estimate, df, conf.int, p-value) pada blok teks keluaran perangkat lunak dan mencocokkannya dengan hitungan tangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi apakah default memakai Welch (var.equal = FALSE)</li>
    <li>Mengecek arah pengurangan (Group 1 minus Group 2)</li>
    <li>Mencocokkan conf.int dengan titik tengah dan nilai-p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat lunak mempercepat perhitungan, tetapi tanggung jawab memeriksa asumsi, df, dan urutan pengurangan tetap berada di tangan analis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa empat baris keluaran secara berurutan: nama metode, df, taraf kepercayaan &amp; [L, U], dan urutan grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keluaran Welch t untuk Bab 18 menampilkan <code>df = 29.6</code>, <code>95 percent confidence interval: 0.1714  2.6286</code>, <code>mean of x = 100.8, mean of y = 99.4</code>. Verifikasi manual Bab 18B cocok persis! Latihan: periksa angka df jika opsi diubah menjadi <code>var.equal = TRUE</code> (df = 30).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan keluaran tekstual agnostik; sintaks pemrograman penuh berada di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh hitungan manual Buku 12–13 dengan praktik kerja modern. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin keluaran perangkat lunak langsung ke laporan tanpa mengecek grup mana yang dikurangi.</p>

  </details>

  <details>
  <summary><h3>B. Membaca keluaran selang proporsi (Wilson vs. koreksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keluaran proporsi dengan dan tanpa koreksi kontinuitas Yates serta mengonfirmasi taraf kepercayaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan angka kecil prop.test(correct=TRUE) vs. FALSE</li>
    <li>Mencocokkan jumlah sukses x dan total n pada baris input</li>
    <li>Penggunaan selang Wilson saat n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak paket perangkat lunak secara bawaan mengaktifkan koreksi kontinuitas sehingga selangnya sedikit lebih lebar dibanding rumus Wilson murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat nama metode tepat (misal 'Wilson score interval tanpa koreksi kontinuitas') di catatan kaki laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = 2, n = 20, fungsi Wilson tanpa koreksi memberi [0,0279; 0,3010] (identik dengan Bab 2B), sedangkan dengan koreksi kontinuitas sedikit lebih lebar [0,0175; 0,3313]. Latihan: periksa keluaran proporsi untuk x = 120, n = 200.</p>

  <h4>Batas Cakupan</h4>
  <p>Literasi bacaan keluaran statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2B dan Bab 2C ke keluaran praktis. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung mengapa hasil perangkat lunak berbeda tipis dari hitungan tangan padahal hanya berbeda opsi koreksi.</p>

  </details>

  <details>
  <summary><h3>C. Membaca keluaran uji rasio varians (var.test / F)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi baris rasio sampel, df pembilang dan penyebut, serta batas CI 95% rasio varians dari keluaran perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan baris <code>ratio of variances</code> sesuai urutan grup A/B</li>
    <li>Mengecek kedua nilai df (n_1−1, n_2−1)</li>
    <li>Menarik akar bila laporan meminta nisbah simpangan baku σ_1/σ_2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian perangkat melaporkan rasio varians σ_1²/σ_2², sebagian lain melaporkan rasio simpangan baku σ_1/σ_2 — wajib dibaca labelnya!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konfirmasi label 'variance ratio' vs. 'standard deviation ratio' sebelum menafsirkan angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 18C, <code>ratio of variances = 1.2656</code>, <code>num df = 15, denom df = 15</code>, <code>95% CI: [0,4422, 3,6223]</code>. Tarik akar untuk memperoleh rasio simpangan baku. Latihan: cek apakah titik 1,2656 jatuh di dalam selang.</p>

  <h4>Batas Cakupan</h4>
  <p>Literasi pembacaan keluaran statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 dan Bab 18C ke keluaran perangkat. Sumber: Montgomery &amp; Runger (2018, Bab 8 &amp; 10); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin CI rasio varians sebagai CI rasio simpangan baku tanpa membaca labelnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyalin hasil perangkat lunak menjadi narasi laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari penempelan tangkapan layar mentah dengan merangkum angka kunci ke dalam tabel dan kalimat baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan rapi 2 desimal (numerik) atau 3–4 desimal (proporsi)</li>
    <li>Terjemahan label bahasa Inggris ke Bahasa Indonesia baku</li>
    <li>Pencantuman metode, df, n, dan satuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan profesional menyajikan intisari hasil yang sudah dirapikan, bukan blok teks mentah kalkulator atau terminal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu tabel ringkas berisi Estimasi Titik, CI 95%, Metode/df, dan Kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih menempel teks mentah terminal, tulis: 'Berdasarkan uji Welch t (df = 29,6), rata-rata isi Mesin A diperkirakan 0,17 hingga 2,63 g lebih tinggi dibanding Mesin B (kepercayaan 95%, n_A = n_B = 16).' Latihan: ubah satu keluaran <code>prop.test</code> menjadi kalimat baku serupa.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar presentasi hasil inferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 11E dan Buku 12 Bab 18D. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Montgomery &amp; Runger (2018, Bab 8 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempel teks mentah 12 angka desimal (seperti <code>0.1714285714</code>) ke dalam laporan eksekutif.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit akhir sebelum publikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup rangkaian Buku 12–13 dengan daftar periksa 5 poin audit keluaran perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Jumlah n &amp; df sesuai jumlah data valid (tanpa baris kosong)</li>
    <li>2. Taraf kepercayaan (95%) &amp; arah (2 sisi vs. 1 sisi) tepat</li>
    <li>3. Urutan pengurangan/pembagian grup sesuai narasi</li>
    <li>4. Metode koreksi tercatat (Welch/Wilson/AC/FPC)</li>
    <li>5. Kesimpulan bebas salah tafsir frequentist</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit akhir 5 poin meminimalkan risiko salah konfigurasi opsi default perangkat lunak sebelum laporan terbit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kelima poin satu per satu pada setiap laporan analisis selang kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila output menunjukkan <code>df = 14</code> padahal tabel berisi 20 baris data, audit poin 1 langsung mengungkap adanya 5 baris kosong yang diam-diam terlewati perangkat lunak! Latihan: selesaikan satu simulasi audit 5 poin pada laporan perbandingan dua mesin Bab 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Rumpun 03 Pendugaan Parameter (Buku 12–13).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 13 dan membuka jalan langsung ke Rumpun 04 Uji Hipotesis. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 7 &amp; 8); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai keluaran komputer secara mutlak tanpa pernah memeriksa kesesuaian n dan df.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (Edisi ke-2). Pacific Grove, CA: Duxbury.</li>
<li>Montgomery, D. C., &amp; Runger, G. C. (2018). <em>Applied Statistics and Probability for Engineers</em> (Edisi ke-7). Hoboken, NJ: Wiley.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2012). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Boston: Pearson.</li>
</ul>
