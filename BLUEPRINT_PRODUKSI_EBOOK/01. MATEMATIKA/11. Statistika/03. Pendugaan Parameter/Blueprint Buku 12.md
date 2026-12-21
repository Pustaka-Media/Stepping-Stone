<h1>Selang Kepercayaan: Konsep, Konstruksi, dan Interpretasi</h1>

<p>Cetak biru ini merancang buku <strong>Selang Kepercayaan: Konsep, Konstruksi, dan Interpretasi</strong> (Buku 12, Cabang 11. Statistika, Rumpun 03. Pendugaan Parameter). Fokus utama buku ini adalah fondasi pendugaan selang untuk satu rata-rata populasi: konsep pivot dan margin galat, tafsiran frequentist taraf kepercayaan, daftar salah tafsir populer, konstruksi selang-z (varian diketahui dan koreksi FPC), selang-t Student (varian tak diketahui), pertukaran taraf kepercayaan dan ukuran contoh, penentuan ukuran sampel minimum, batas kepercayaan satu sisi (LCB/UCB), dualitas dengan uji hipotesis, kesalahan umum, latihan terpadu, keputusan mutu, serta kajian kasus konsumsi listrik rumah tangga.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Pendugaan titik (sifat tak bias, konsisten, MLE) berada pada Buku 10–11. Selang kepercayaan untuk proporsi, selisih dua rata-rata, data berpasangan, varians, dan nisbah dua varians berada pada Buku 13. Pengujian hipotesis formal (nilai-p, kesalahan Tipe I/II, kuasa uji) berada pada Rumpun 04.</p>

<h2>Daftar Bab Buku 12</h2>
<ol>
<li>Bab 1: Gagasan selang kepercayaan (6 subbab)</li>
<li>Bab 2: Tafsiran taraf kepercayaan (5 subbab)</li>
<li>Bab 3: Salah tafsir selang (5 subbab)</li>
<li>Bab 4: Selang kepercayaan rata-rata dengan varian diketahui (6 subbab)</li>
<li>Bab 5: Selang kepercayaan rata-rata dengan varian tak diketahui (5 subbab)</li>
<li>Bab 6: Pengaruh taraf kepercayaan (5 subbab)</li>
<li>Bab 7: Pengaruh ukuran contoh (6 subbab)</li>
<li>Bab 8: Menentukan ukuran contoh yang perlu (5 subbab)</li>
<li>Bab 9: Selang kepercayaan satu sisi (5 subbab)</li>
<li>Bab 10: Hubungan selang dan uji hipotesis (6 subbab)</li>
<li>Bab 11: Tabel langkah penyusunan selang (5 subbab)</li>
<li>Bab 12: Kesalahan umum selang (5 subbab)</li>
<li>Bab 13: Latihan selang rata-rata (6 subbab)</li>
<li>Bab 14: Latihan ukuran contoh (5 subbab)</li>
<li>Bab 15: Soal cerita selang berat produk (5 subbab)</li>
<li>Bab 16: Menaksir lebar selang (6 subbab)</li>
<li>Bab 17: Selang dan keputusan mutu (5 subbab)</li>
<li>Bab 18: Kajian kasus selang konsumsi listrik rumah (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan selang kepercayaan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan konsep pendugaan selang sebagai jawaban atas keterbatasan penduga titik yang tidak mencantumkan ketidakpastian sampling.</p>

  <details>
  <summary><h3>A. Dari penduga titik menuju selang ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa satu angka rata-rata sampel x̄ saja belum cukup untuk menggambarkan parameter populasi μ yang tidak diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan penduga titik tunggal tanpa ukuran galat</li>
    <li>Komponen utama selang: penduga titik ± margin galat (ME)</li>
    <li>Hubungan langsung galat baku (SE) dengan lebar selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan (confidence interval, CI) adalah rentang acak [L, U] yang dibangun dari data sampel sedemikian rupa sehingga memuat parameter populasi θ dengan tingkat keberhasilan jangka panjang tertentu (1 − α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka umum dua sisi simetris: penduga titik ± (nilai kritis) × (galat baku penduga).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata berat kemasan sampel n = 16 adalah x̄ = 502 g dengan σ = 8 g (SE = 2,0 g). Alih-alih hanya melapor 502 g, selang kepercayaan 95% melapor [502 − 3,92; 502 + 3,92] = [498,08; 505,92] g. Latihan: identifikasi tiga komponen penyusun selang tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsep dasar selang satu rata-rata; proporsi dan selisih dua populasi dibahas di Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep pendugaan titik Buku 10–11 dan sebaran sampel Rumpun 02. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan x̄ = 502 g seolah-olah itu pasti nilai μ populasi sejati tanpa mencantumkan margin galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi margin galat (ME) dan nilai kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran faktor ketepatan (nilai kritis) dari ukuran keragaman sampling (galat baku).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ME = nilai kritis × SE</li>
    <li>Tiga pengendali ME: taraf kepercayaan (1−α), simpangan baku, dan ukuran sampel n</li>
    <li>Makna setengah lebar selang (half-width)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin galat (margin of error, ME) adalah setengah lebar selang kepercayaan simetris: ME = (U − L) / 2. Untuk distribusi Normal baku, nilai kritis adalah z_{α/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE terlebih dahulu (σ/√n atau s/√n), tentukan nilai kritis sesuai α = 1 − C, lalu kalikan keduanya untuk memperoleh ME.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada σ = 8 g dan n = 16: untuk taraf 95% (α = 0,05, z_{0,025} = 1,9600), ME = 1,96 × 2,0 = 3,92 g. Bila lebar total selang adalah 7,84 g, maka ME = 3,92 g. Latihan: hitung ME jika σ naik menjadi 12 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk selang simetris dua sisi; selang varians asimetris dibahas pada Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan Bab 4 hingga Bab 8. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan margin galat (setengah lebar) dengan lebar penuh selang (U − L).</p>

  </details>

  <details>
  <summary><h3>C. Besaran acak pivot dan konstruksi probabilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ide besaran pivot (pivotal quantity) yang distribusinya tidak bergantung pada parameter tak diketahui μ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa Z = (X̄ − μ)/(σ/√n) disebut besaran pivot</li>
    <li>Membalik pertidaksamaan −z_{α/2} ≤ Z ≤ z_{α/2}</li>
    <li>Transisi dari pernyataan peluang acak ke selang terhitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran pivot Q(X; θ) adalah fungsi dari sampel X dan parameter θ yang distribusi peluangnya bebas dari θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari P(−z_{α/2} ≤ (X̄ − μ)/SE ≤ z_{α/2}) = 1 − α, kalikan SE, lalu isolasikan μ di tengah pertidaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari P(−1,96 ≤ (X̄ − μ)/2 ≤ 1,96) = 0,95 diperoleh P(X̄ − 3,92 ≤ μ ≤ X̄ + 3,92) = 0,95. Batas acak berubah menjadi selang angka begitu data sampel x̄ diamati. Latihan: ulangi pembalikan untuk α = 0,10 (z_{0,05} = 1,6449).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif tanpa teori optimalitas selang terpendek UMP.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori probabilitas cabang 10 dengan statistika inferensial. Sumber: Casella &amp; Berger (2002, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira μ sendiri yang merupakan peubah acak bergerak di dalam pertidaksamaan frequentist.</p>

  </details>

  <details>
  <summary><h3>D. Batas ketidakpastian sampling vs. galat non-sampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ketidakpastian acak yang ditangkap oleh selang kepercayaan dari bias metode pengumpulan data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang kepercayaan hanya mengukur galat acak sampling</li>
    <li>Bias seleksi, bias respons, dan salah ukur tidak otomatis mengecil saat n naik</li>
    <li>Pentingnya desain sampel acak sebelum menghitung CI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validitas cakupan (1 − α) bertumpu pada asumsi sampel acak sederhana (SRS) yang bebas bias sistematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kualitas rancangan pengambilan data sebelum menafsirkan lebar selang kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei sukarela daring terhadap 10.000 responden memberi ME sangat sempit, namun tetap bisa sangat bias bila tidak mewakili populasi sasaran. Latihan: sebutkan satu sumber bias non-sampling yang tidak dapat diperbaiki oleh selang kepercayaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan survei dan eksperimen lengkap berada di Rumpun 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejujuran interpretasi di seluruh Bab 2–18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selang yang sangat sempit otomatis membuktikan hasil survei bebas bias.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menyusun selang dari tiga angka ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyusunan selang kepercayaan Normal sederhana dan penulisan batas bawah serta atas secara rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi x̄, SE, dan z_{α/2}</li>
    <li>Perhitungan L = x̄ − ME dan U = x̄ + ME</li>
    <li>Pencatatan taraf kepercayaan dan satuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format baku laporan selang mencantumkan taraf kepercayaan, batas bawah, batas atas, dan satuan fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L = x̄ − z_{α/2}·(σ/√n) dan U = x̄ + z_{α/2}·(σ/√n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x̄ = 120, σ = 15, n = 25 (SE = 3,0) dan taraf 95%: ME = 1,96 × 3,0 = 5,88, sehingga CI 95% adalah [114,12; 125,88]. Latihan: susun selang 90% dan 99% dari data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sementara σ diketahui dan distribusi Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar perhitungan rinci Bab 4. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi σ dengan √n dan justru menggunakan σ langsung sebagai galat baku.</p>

  </details>

  <details>
  <summary><h3>F. Menghubungkan selang kepercayaan dengan peta Rumpun 03–04</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi Buku 12 dalam rangkaian pendugaan selang dan uji hipotesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 12: konsep inti dan selang satu rata-rata (z &amp; t)</li>
    <li>Buku 13: proporsi, selisih dua rata-rata, varians, dan nisbah varians</li>
    <li>Rumpun 04: uji hipotesis sebagai pasangan dual selang kepercayaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan 100(1 − α)% dan uji hipotesis dua sisi pada taraf α merupakan dua wajah matematis dari besaran uji yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Buku 12 untuk menguasai fondasi konsep sebelum memperluas rumus ke kasus multi-parameter di Buku 13.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila selang 95% untuk μ adalah [498,08; 505,92] g, nilai target μ_0 = 500 g berada di dalam selang (tidak ditolak pada α = 0,05), sedangkan μ_0 = 510 g berada di luar selang (ditolak). Latihan: uji status μ_0 = 495 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan cepat; formalisasi dualitas dibahas kembali pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan peta jalan jelas ke Buku 13 dan Rumpun 04. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari selang kepercayaan dan uji hipotesis sebagai dua topik terpisah tanpa kaitan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Tafsiran taraf kepercayaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah makna frequentist dari 'kepercayaan 95%' sebagai tingkat cakupan jangka panjang dari prosedur berulang, bukan peluang pada satu selang yang sudah dihitung.</p>

  <details>
  <summary><h3>A. Arti frekuensi jangka panjang prosedur berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan tafsiran baku taraf kepercayaan 95% secara tepat dalam kerangka statistika frequentist.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sebelum sampel diambil (batas acak) vs. sesudah dihitung (selang tetap)</li>
    <li>Jika 100 sampel acak ditarik, sekitar 95 selang memuat μ sejati</li>
    <li>Setiap sampel menghasilkan titik pusat x̄ dan selang berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taraf kepercayaan C = 1 − α mengukur keandalan prosedur: proporsi selang yang akan memuat parameter tetap θ jika pengambilan sampel dan konstruksi selang diulang terus-menerus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kalimat baku: 'Dengan tingkat kepercayaan 95%, prosedur ini menghasilkan selang [L, U] yang mencakup rata-rata populasi μ.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada simulasi 200 sampel independen dengan taraf 95%, harapan banyaknya selang yang memuat μ adalah 0,95 × 200 = 190 selang (dan ~10 selang meleset). Latihan: hitung harapan jumlah selang meleset pada 500 ulangan dengan taraf 90%.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan frequentist standar; interpretasi interval kredibel Bayesian berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk menangkal salah tafsir Bab 3. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatakan 'parameter μ berubah-ubah dan memiliki peluang 95% berada di dalam [L, U]'.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan 'sebelum data' dan 'sesudah data'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa probabilitas hilang ketika nilai sampel konkret sudah dimasukkan ke batas [L, U].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum sampling: [X̄ − ME, X̄ + ME] adalah selang acak</li>
    <li>Sesudah sampling: [498,08; 505,92] adalah bilangan tetap</li>
    <li>Secara tetap, μ ada di dalamnya (indikator 1) atau tidak (indikator 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kerangka frequentist, parameter μ adalah konstanta tetap. Begitu data x̄ teramati, [L, U] juga menjadi tetap sehingga pernyataan μ ∈ [L, U] bernilai benar atau salah secara pasti (peluang 1 atau 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebut 'tingkat kepercayaan 95% pada metodenya' ketika menafsirkan satu selang terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menganalogikan dengan lemparan koin tertutup: sebelum lempar, peluang angka = 0,5; setelah koin jatuh dan tertutup, koin sudah pasti angka atau gambar — ketidakpastian kita ada pada pengetahuan, bukan pada perubahan fisik koin. Latihan: tulis ulang kalimat salah menjadi benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan filsafat probabilitas subjektif secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pembedaan probabilitas acak vs. kepercayaan Bab 1C. Sumber: Casella &amp; Berger (2002, Bab 9); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menulis 'peluang μ berada antara 498,08 dan 505,92 adalah 95%'.</p>

  </details>

  <details>
  <summary><h3>C. Tingkat cakupan empiris dalam simulasi sampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kinerja nyata selang kepercayaan lewat eksperimen berulang ketika asumsi Normal terpenuhi maupun meleset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio cakupan (coverage probability) = jumlah selang memuat μ / total ulangan</li>
    <li>Keselarasan cakupan empiris ≈ 95% pada data Normal</li>
    <li>Penurunan cakupan bila distribusi sangat menceng dan n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat cakupan aktual adalah P_θ(θ ∈ [L(X), U(X)]), yang idealnya sama dengan taraf nominal (1 − α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tiap simulasi ke-m: tarik sampel, hitung [L_m, U_m], cek apakah L_m ≤ μ ≤ U_m, lalu hitung proporsi keberhasilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 100 simulasi selang t 95% untuk data eksponensial kecil (n = 5) hanya 89 selang yang memuat μ, maka cakupan aktualnya hanya 89% (lebih rendah dari nominal 95%). Latihan: jelaskan mengapa menaikkan n memperbaiki cakupan aktual lewat Teorema Batas Pusat.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian konseptual simulasi tanpa menyertakan kode perangkat lunak panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan asumsi distribusi Bab 4–5 dengan keandalan praktis. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira taraf kepercayaan nominal 95% selalu tepat 95% meski asumsi sampel acak atau normalitas dilanggar parah.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan taraf kepercayaan dengan pilihan α</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan taraf kepercayaan umum (90%, 95%, 99%) menjadi peluang gagal cakupan α dan ekor α/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>C = 90% ↔ α = 0,10 ↔ α/2 = 0,05</li>
    <li>C = 95% ↔ α = 0,05 ↔ α/2 = 0,025</li>
    <li>C = 99% ↔ α = 0,01 ↔ α/2 = 0,005</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total peluang meleset (non-coverage) α dibagi sama rata ke ekor kiri dan ekor kanan untuk selang dua sisi simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung α = 1 − C, lalu bagi dua menjadi α/2 sebelum mencari kuantil z atau t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk taraf 95%, luas di luar selang adalah 5%, yaitu 2,5% di ekor kiri dan 2,5% di ekor kanan, sehingga kuantil atas z_{0,025} = Φ^{-1}(0,975) = 1,9600. Latihan: tentukan nilai kuantil probabilitas kumulatif yang dicari pada tabel untuk C = 98%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus selang dua sisi; selang satu sisi menggunakan α penuh di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketepatan pembacaan tabel z dan t pada Bab 4 dan Bab 5. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari z_{0,05} = 1,6449 untuk selang dua sisi 95% karena lupa membagi α dengan 2.</p>

  </details>

  <details>
  <summary><h3>E. Komunikasi hasil kepercayaan ke audiens non-teknis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kalimat laporan populer yang tetap akurat secara statistik tanpa membingungkan pembaca awam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya laporan ringkas untuk manajemen dan masyarakat umum</li>
    <li>Penghindaran kata 'pasti' atau 'peluang 95%' pada μ tunggal</li>
    <li>Contoh redaksi benar untuk produk dan survei</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komunikasi profesional menjaga keseimbangan antara keterbacaan awam dan ketepatan makna statistika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola: 'Dari sampel n = [...], rata-rata populasi diperkirakan berada antara [L] dan [U] [satuan] (tingkat kepercayaan 95%).'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah 'Kami 95% yakin nilai asli berubah-ubah antara 498 dan 506 g' menjadi 'Berdasarkan sampel 16 kemasan, rata-rata berat populasi diperkirakan antara 498,08 dan 505,92 g pada tingkat kepercayaan 95%.' Latihan: tulis kalimat laporan untuk konsumsi listrik rumah tangga.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar komunikasi hasil inferensi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat narasi bagi Bab 15, Bab 17, dan Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis seolah-olah selang 95% memuat 95% individu populasi (lihat Bab 3B).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Salah tafsir selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas lima salah tafsir paling umum terhadap selang kepercayaan beserta contoh tandingan numerik untuk mematahkannya.</p>

  <details>
  <summary><h3>A. Mengira ada peluang 95% untuk μ di satu selang tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan meluruskan kesalahan penafsiran frequentist paling populer di buku maupun laporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa μ bersifat tetap dan bukan peubah acak</li>
    <li>Perbedaan peluang prosedur vs. peluang satu realisasi</li>
    <li>Cara merevisi kalimat yang keliru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam teori frequentist, probabilitas melekat pada prosedur acak berulang sebelum sampel ditarik, bukan pada satu hasil numerik akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti frasa 'peluang μ berada di [L, U] adalah 95%' dengan 'metode ini memiliki tingkat kepercayaan 95%'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua analis menarik sampel berbeda dan menghasilkan [10, 14] dan [16, 20]. Mustahil keduanya sekaligus punya peluang 95% berisi nilai μ tetap yang sama — salah satu atau keduanya jelas meleset! Latihan: identifikasi bagian kalimat salah pada sebuah kutipan laporan survei.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dengan interval kredibel Bayesian hanya disinggung satu kalimat sebagai konteks.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan tafsiran Bab 2A–2B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan istilah 'peluang' pada parameter μ sesudah selang angka dihitung.</p>

  </details>

  <details>
  <summary><h3>B. Menyamakan selang kepercayaan μ dengan sebaran 95% data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan selang kepercayaan rata-rata (x̄ ± z·σ/√n) dari rentang 95% individu populasi (x̄ ± 1,96·σ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CI menyempit menuju 0 seiring n membesar</li>
    <li>Rentang 95% individu justru stabil mendekati μ ± 1,96σ</li>
    <li>Beda faktor pembagi √n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan menaksir lokasi parameter μ, sedangkan selang toleransi/prediksi menaksir tempat tinggal individu X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan lebar keduanya: CI selebar 2·z·σ/√n, jauh lebih sempit daripada sebaran individu 2·z·σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinggi badan dewasa μ ≈ 168 cm, σ = 8 cm. Untuk n = 100 (SE = 0,8 cm), CI 95% bagi μ adalah [166,43; 169,57] cm, tetapi 95% individu dewasa tersebar jauh lebih lebar di kisaran [152,32; 183,68] cm! Latihan: hitung rasio lebar kedua selang untuk n = 64.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar pembedaan konseptual tanpa menurunkan rumus interval prediksi lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekacauan tafsir yang sangat merugikan di pengendalian mutu Bab 17. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan '95% pelanggan menghabiskan waktu antara 14,5 dan 15,5 menit' dari selang kepercayaan rata-rata.</p>

  </details>

  <details>
  <summary><h3>C. Mengira selang 95% pasti memuat 95% sampel baru x̄</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa probabilitas rata-rata sampel baru x̄_baru jatuh di dalam CI lama justru kurang dari 95% (sekitar 83%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sumber ketidakpastian independen: x̄_lama dan x̄_baru</li>
    <li>Varians selisih x̄_baru − x̄_lama adalah 2σ²/n</li>
    <li>Perhitungan cepat peluang cakupan ulang ≈ 83,4%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang sebuah rata-rata sampel independen baru X̄_baru (berukuran sama n) berada di dalam selang 95% sampel pertama adalah P(|X̄_baru − X̄_lama| ≤ 1,96σ/√n) = P(|Z| ≤ 1,96/√2) ≈ 0,834.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagikan nilai kritis z_{0,025} = 1,96 dengan √2 = 1,4142 untuk memperoleh 1,3859, lalu baca Φ(1,3859) − Φ(−1,3859) ≈ 0,834.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua survei pemilu independen berukuran n = 400 masing-masing memiliki ME ±4,9%. Survei kedua tidak punya peluang 95% mendarat di dalam CI survei pertama — peluangnya sekitar 83,4%. Latihan: hitung peluang tersebut untuk taraf kepercayaan 99% (z = 2,5758).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk dua sampel acak independen berukuran sama n dengan σ diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Menajamkan pemahaman tentang keacakan pusat selang x̄. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah penelitian replikasi gagal bila x̄_baru jatuh sedikit di luar selang 95% penelitian awal.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir tumpang tindih dua selang kepercayaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan anggapan bahwa tumpang tindih tipis antara dua CI 95% otomatis berarti dua rata-rata populasi tidak berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumpang tindih penuh ≠ sama, tidak tumpang tindih → pasti berbeda</li>
    <li>Tumpang tindih tipis bisa tetap signifikan pada uji dua sampel α = 0,05</li>
    <li>Selalu gunakan selang selisih dua rata-rata (Buku 13) untuk perbandingan formal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua selang 95% yang sedikit bertumpang tindih masih dapat menghasilkan selang selisih 95% yang seluruhnya bebas dari nol karena varians selisih menggabungkan dua galat secara kuadratik (√(SE_1² + SE_2²)), bukan linear (SE_1 + SE_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menilai beda dua kelompok hanya dari tepi dua CI terpisah; hitung selang untuk μ_1 − μ_2 (Buku 13).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua kelompok independen sama-sama memiliki SE = 1,0, jumlah dua ME = 3,92, padahal ME selisih = 1,96·√2 = 2,77. Jadi selisih pusat sebesar 3,20 tampak bertumpang tindih pada CI terpisah, tetapi sebenarnya signifikan pada α = 0,05! Latihan: hitung rasio 2 / √2 = √2 ≈ 1,414.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuitif; rumus lengkap selang selisih ada pada Buku 13 Bab 4–5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengingat penting sebelum melangkah ke Buku 13. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'tidak ada beda nyata' setiap kali ujung dua selang kepercayaan sedikit bersentuhan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mengoreksi empat kalimat salah tafsir populer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan penyuntingan cepat empat pernyataan keliru tentang selang kepercayaan menjadi redaksi baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi kesalahan probabilitas parameter</li>
    <li>Koreksi kesalahan selang rata-rata vs. individu</li>
    <li>Koreksi kesalahan bias non-sampling dan tumpang tindih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan mengoreksi kalimat salah tafsir menguji pemahaman konseptual terdalam terhadap Bab 1–3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi jenis salah tafsirnya terlebih dahulu, lalu tulis perbaikan satu kalimat yang padat dan tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah: '95% mobil memiliki konsumsi bahan bakar di [11,8; 12,4] km/L (CI 95% rata-rata).' Benar: 'Dengan kepercayaan 95%, rata-rata konsumsi bahan bakar seluruh populasi mobil diperkirakan berada di [11,8; 12,4] km/L.' Latihan: koreksi pernyataan 'Karena CI tumpang tindih tipis, kedua obat sama efektifnya.'</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konseptual berbahasa Indonesia baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok konsep Bab 1–3 sebelum rumus konstruksi Bab 4–5. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah angka batas CI padahal kesalahannya terletak pada tafsir redaksionalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Selang kepercayaan rata-rata dengan varian diketahui</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi, syarat keberlakuan, dan verifikasi selang kepercayaan z untuk satu rata-rata populasi μ ketika simpangan baku populasi σ diketahui.</p>

  <details>
  <summary><h3>A. Rumus selang-z satu rata-rata dan syarat berlakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan rumus x̄ ± z_{α/2} · (σ / √n) pada populasi Normal atau sampel besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: sampel acak sederhana (SRS)</li>
    <li>Syarat 2: σ diketahui pasti (misal dari data historis stabil/instrumen)</li>
    <li>Syarat 3: populasi Normal atau n cukup besar (CLT)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak berukuran n dengan σ diketahui, selang kepercayaan 100(1 − α)% bagi μ adalah [x̄ − z_{α/2}·(σ/√n), x̄ + z_{α/2}·(σ/√n)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE = σ/√n; tentukan z_{α/2} dari tabel Normal baku; hitung ME = z_{α/2}·SE; sajikan [x̄ − ME, x̄ + ME].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengisian botol memiliki σ = 8 mL diketahui dari spesifikasi mesin. Sampel n = 16 memberi x̄ = 502 mL. SE = 8/4 = 2,0 mL. Untuk taraf 95%: ME = 1,96 × 2,0 = 3,92 mL, CI 95% = [498,08; 505,92] mL. Latihan: hitung CI 95% bila σ = 8 mL dan n = 64.</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam praktik nyata σ jarang diketahui; bila tidak diketahui gunakan distribusi t (Bab 5).</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan aplikasi langsung pivot Normal Bab 1C. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus z dengan mengganti σ menjadi s pada sampel kecil (n < 30).</p>

  </details>

  <details>
  <summary><h3>B. Menentukan nilai kritis z_{α/2} untuk taraf bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca nilai kritis z_{α/2} baik untuk taraf lazim (90%, 95%, 99%) maupun taraf khusus (misal 80%, 98%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan fungsi kumulatif Φ(z) = 1 − α/2</li>
    <li>Tabel nilai kunci: 90% (1,6449), 95% (1,9600), 99% (2,5758)</li>
    <li>Pengecekan simetri Φ(−z) = α/2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kritis z_{α/2} adalah titik di sumbu Normal baku yang menyisakan luas ekor kanan tepat sebesar α/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p = (1 + C)/2, lalu cari z sedemikian hingga luas kiri kurva Normal baku sama dengan p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk taraf 98% (C = 0,98): p = 1,98/2 = 0,9900 → z_{0,01} = 2,3263. Untuk taraf 80%: p = 0,9000 → z_{0,10} = 1,2816. Latihan: temukan nilai kritis z untuk taraf 92%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus tabel Normal baku Z ~ N(0, 1).</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah seluruh perhitungan Bab 4, Bab 6, Bab 8, dan Bab 9. Sumber: Walpole et al. (2012, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dua ekor sehingga mencari luas kiri 0,95 (1,6449) untuk selang dua sisi 95%.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Teorema Batas Pusat saat populasi tak Normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan selang-z tetap layak dipakai untuk data miring dengan sampel besar (n ≥ 30–50).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran CLT menjamin X̄ hampir Normal pada n besar</li>
    <li>Semakin miring data, semakin besar n yang diperlukan</li>
    <li>Pengecekan visual histogram atau boxplot sampel sebelum percaya pada CI-z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun populasi asal tidak Normal, distribusi sampling X̄ mendekati Normal(μ, σ²/n) seiring membesarnya ukuran sampel n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa grafik sampel: jika ada pencilan ekstrem atau kemencengan tajam, pastikan n cukup besar (sering > 40–50).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu layanan bank menceng kanan dengan σ = 12 menit. Untuk n = 100 (SE = 1,2 mnt), CLT memastikan hampiran Normal kuat sehingga CI 95% adalah x̄ ± 1,96(1,2) = x̄ ± 2,35 menit. Latihan: jelaskan mengapa n = 8 tidak memadai jika data sangat menceng kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian pembuktian CLT berada di cabang Probabilitas (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat normalitas dengan realitas data miring Buku 03. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ambang 'n ≥ 30' sebagai hukum ajaib yang menjamin normalitas X̄ pada populasi sangat ekstrem.</p>

  </details>

  <details>
  <summary><h3>D. Selang-z untuk populasi berhingga (koreksi FPC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan faktor koreksi populasi berhingga √((N−n)/(N−1)) ketika sampel diambil tanpa pengembalian melebihi 5% populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan FPC penting: bila rasio sampling n/N > 0,05</li>
    <li>Efek FPC selalu mempersempit lebar selang</li>
    <li>Mengabaikan FPC saat N sangat besar (hasil ≈ 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat mengambil n sampel tanpa pengembalian dari populasi berhingga N, galat baku menjadi SE_FPC = (σ/√n)·√((N − n)/(N − 1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio n/N terlebih dahulu; bila > 5%, kalikan faktor koreksi √((N−n)/(N−1)) ke dalam SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei terhadap n = 100 rumah dari satu desa berisi N = 400 rumah (rasio 25% > 5%): FPC = √(300/399) = 0,8671, sehingga ME menyusut 13,3%! Sebaliknya bila N = 100.000, FPC = 0,9995 (boleh diabaikan). Latihan: hitung FPC untuk n = 50, N = 250.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel acak sederhana tanpa pengembalian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus baku Bab 4A untuk kasus survei lokal kecil. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai koreksi FPC pada sampel dengan pengembalian atau bila N sudah sangat besar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terhitung tiga variasi selang-z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan tiga soal selang-z: taraf 90%, taraf 95%, dan kasus dengan koreksi populasi berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi perhitungan SE = σ/√n</li>
    <li>Pembulatan akhir konsisten dua desimal</li>
    <li>Penulisan simpulan satu kalimat baku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengulangan tiga konteks berbeda melatih kecepatan identifikasi parameter dan ketepatan operasi aritmetika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis diketahui (x̄, σ, n, C) → hitung SE → tentukan z → hitung ME → sajikan [L, U] dan simpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data x̄=502, σ=8, n=16: (a) 90%: [502−3,29; 502+3,29] = [498,71; 505,29]; (b) 95%: [498,08; 505,92]; (c) 99%: [496,85; 507,15]. Latihan: tambahkan skenario N=64 (FPC=√(48/63)=0,8729) pada taraf 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh soal mengasumsikan σ diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan transisi menuju selang-t Bab 5. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan SE terlalu dini sebelum dikalikan z_{α/2}.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran dan audit hasil selang-z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi simetri selang terhadap x̄ serta konsistensi lebar terhadap 2·z·SE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek titik tengah (L + U)/2 = x̄</li>
    <li>Cek setengah lebar (U − L)/2 = ME</li>
    <li>Cek batas domain fisik (misal waktu atau berat tidak boleh negatif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit aritmetika cepat memastikan tidak ada kesalahan tanda tambah/kurang maupun pembagian √n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata dari kedua batas selang yang Anda tulis dan pastikan sama persis dengan x̄.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada selang [498,08; 505,92], titik tengah = 502,00 (cocok dengan x̄) dan setengah lebar = 3,92 = 1,96×2,0 (cocok). Jika batas bawah berat keluar −2,5 g pada data kecil, tandai bahwa asumsi Normal perlu ditinjau. Latihan: audit selang [18,2; 23,8] bila diketahui x̄ = 20,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit numerik manual dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan kendali mutu untuk seluruh latihan Bab 13. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah memeriksa apakah x̄ berada tepat di tengah batas bawah dan atas selang simetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Selang kepercayaan rata-rata dengan varian tak diketahui</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan selang kepercayaan t Student ketika simpangan baku populasi σ tidak diketahui sehingga diganti dengan simpangan baku sampel s.</p>

  <details>
  <summary><h3>A. Distribusi t Student dan derajat bebas (df = n − 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa mengganti σ dengan s memunculkan ekor lebih tebal yang dimodelkan oleh distribusi t dengan df = n − 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber ketidakpastian tambahan akibat menaksir σ dari sampel s</li>
    <li>Bentuk simetris lonceng t berpusat di 0 namun berekor lebih tebal dari Z</li>
    <li>Konvergensi t_{df} → Z saat df membesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila X_1, ..., X_n acak dari populasi Normal(μ, σ²), maka statistik T = (X̄ − μ) / (S / √n) mengikuti distribusi t Student dengan derajat bebas df = n − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung df = n − 1; cari nilai kritis t_{α/2, df} dari tabel t; hitung SE = s/√n; bentuk selang [x̄ − t·SE, x̄ + t·SE].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel n = 16 (df = 15) memiliki x̄ = 24,6 dan s = 3,2. Diperoleh SE = 3,2/4 = 0,80 dan t_{0,025; 15} = 2,1314. Maka ME = 1,71 dan CI 95% = [22,89; 26,31]. Latihan: bandingkan ME ini dengan ME jika salah memakai z = 1,96 (1,57).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail penurunan densitas t berada di cabang Probabilitas dan Rumpun 02.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama inferensi rata-rata nyata dalam praktik penelitian. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan df = n alih-alih df = n − 1 saat membaca tabel t.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan lebar selang-t terhadap selang-z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi tambahan lebar selang akibat pemakaian t_{α/2, n−1} dibanding z_{α/2} pada n = 5, 10, 20, 30, 100.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>t_{0,025, df} selalu > 1,9600 untuk semua df berhingga</li>
    <li>Perbedaan mencolok pada sampel kecil (n ≤ 15)</li>
    <li>Selisih menyusut tajam di atas n = 50</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio t_{α/2, n−1} / z_{α/2} mengukur biaya ketidakpastian akibat tidak diketahuinya σ populasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai t_{0,025, df} dengan 1,9600 untuk melihat persentase pelebaran selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada taraf 95%: untuk n=10 (df=9), t = 2,2622 (+15,4% lebih lebar dari z=1,96); untuk n=16 (df=15), t = 2,1314 (+8,7%); untuk n=30 (df=29), t = 2,0452 (+4,3%). Latihan: hitung rasio pelebaran pada n=25 (df=24, t=2,0639).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan pada taraf dua sisi 95%.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa penggunaan t tetap disarankan sekalipun n = 30. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'di atas n = 30 gunakan z saja' padahal perangkat lunak modern selalu tepat memakai t.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan asumsi normalitas dan ketahanan prosedur t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah sampel memenuhi syarat kelayakan selang-t menggunakan inspeksi grafik (boxplot/histogram).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n < 15: hindari bila ada kemencengan kuat atau pencilan</li>
    <li>15 ≤ n < 40: tahan terhadap kemencengan ringan tanpa pencilan berat</li>
    <li>n ≥ 40: cukup tahan bahkan untuk data jelas menceng</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur selang-t bersifat cukup tangguh (robust) terhadap penyimpangan ringan dari normalitas kecuali bila terdapat pencilan ekstrem pada sampel kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum percaya pada selang-t, gambar dotplot atau boxplot sampel untuk mencari pencilan atau ekor tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel kecil n = 8 berisi [10, 11, 12, 12, 13, 13, 14, 45], satu pencilan 45 menggelembungkan x̄ maupun s sehingga selang-t tidak layak; gunakan analisis ganda atau metode median nonparametrik. Latihan: tentukan kelayakan selang-t pada sampel simetris n = 12 tanpa pencilan.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji formal Shapiro–Wilk dan bootstrap berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan EDA Buku 03 ke tahap prasyarat inferensi Buku 12. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan rumus selang-t secara mekanis pada sampel kecil berpencilan ekstrem.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung selang-t langsung dari data mentah kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan alur lengkap dari angka mentah: hitung x̄, s (pembagi n−1), SE, t_{α/2, n−1}, dan CI 95%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib memakai pembagi n − 1 pada s</li>
    <li>Menjaga presisi minimal 4 desimal selama langkah antara</li>
    <li>Konfirmasi posisi x̄ di tengah batas selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur dari data mentah mengintegrasikan statistika deskriptif (Buku 02) dengan inferensi selang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar data → hitung x̄ dan s → hitung SE = s/√n → baca tabel t untuk df = n−1 → bentuk [L, U].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu reaksi (detik, n = 10): [2,1; 2,3; 2,4; 2,5; 2,6; 2,7; 2,8; 2,9; 3,0; 3,2] → x̄ = 2,65, s = 0,3408, SE = 0,1078. Dengan df = 9, t_{0,025; 9} = 2,2622, maka ME = 0,2438 dan CI 95% = [2,41; 2,89] detik. Latihan: hitung ulang untuk taraf 90%.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sampel kecil manual tanpa perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pembuka sebelum Bab 13 dan kajian kasus Bab 18. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan s dari 0,3408 menjadi 0,3 sebelum menghitung SE sehingga batas selang meleset.</p>

  </details>

  <details>
  <summary><h3>E. Memilih antara selang-z dan selang-t secara tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan keputusan satu langkah antara penggunaan z dan t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>σ populasi diketahui pasti → gunakan z</li>
    <li>σ tidak diketahui (diganti s) → selalu gunakan t dengan df = n − 1</li>
    <li>Pengecekan khusus jika n tidak ada pada baris tabel t cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas: gunakan t kapan pun simpangan baku dihitung dari sampel itu sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tabel t cetak tidak memuat nilai df tepat (misal df = 43), ambil baris konservatif df terdekat di bawahnya (df = 40) atau hitung dengan fungsi perangkat lunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penelitian mengukur kadar protein dari 45 sampel susu dengan rata-rata dan simpangan baku sampel: σ tidak diketahui → wajib pakai t (df = 44, t_{0,025;44} ≈ 2,0154). Latihan: tentukan uji z atau t pada 3 skenario industri berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Pohon keputusan khusus satu rata-rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan fondasi tabel Bab 11. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan distribusi z secara otomatis hanya karena sampel berisi lebih dari 30 pengamatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pengaruh taraf kepercayaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi pertukaran klasik (trade-off) antara tingkat kepercayaan (keandalan cakupan) dan ketepatan/presisi (kesempitan lebar selang) ketika ukuran sampel n tetap.</p>

  <details>
  <summary><h3>A. Pertukaran keandalan (C) vs. presisi (lebar selang)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara visual dan numerik bahwa menaikkan taraf kepercayaan memperlebar selang bila n tidak ditambah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Taraf 90% → 95% → 99% menaikkan z_{α/2} dari 1,645 → 1,960 → 2,576</li>
    <li>Semakin yakin selang memuat μ, semakin kurang presisi lokasinya</li>
    <li>Ekstrem tak berguna: selang kepercayaan 100% adalah (−∞, +∞)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan n dan σ tetap, lebar selang sebanding langsung dengan nilai kritis: W(C) = 2 · z_{(1−C)/2} · (σ/√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio nilai kritis dua taraf kepercayaan untuk memperoleh rasio pelebaran selang secara instan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 95% ke 99%, z naik dari 1,9600 ke 2,5758 (rasio 1,314 → selang melebar +31,4%!). Pada contoh σ=8, n=16: 90% selebar 6,58, 95% selebar 7,84, 99% selebar 10,30. Latihan: hitung rasio penyempitan saat turun dari 95% ke 90% (0,839).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada n dan σ tetap; cara mempersempit sekaligus menjaga C dibahas di Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung Bab 7. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menginginkan kepercayaan 99% sekaligus selang sangat sempit tanpa bersedia menambah ukuran sampel n.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan grafis tiga selang bertumpuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara visual posisi selang 90%, 95%, dan 99% yang semuanya berpusat pada x̄ yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga selang konsentris berpusat di x̄</li>
    <li>Selang 90% seluruhnya berada di dalam selang 95%, dan 95% di dalam 99%</li>
    <li>Penentuan apakah nilai target μ_0 berada di dalam hanya pada taraf tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penumpukan selang menunjukkan secara intuitif mengapa suatu nilai target bisa ditolak di taraf 90% namun masih tercakup di taraf 99%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan satu garis sumbu horizontal dengan tanda x̄ di tengah, lalu gambar tiga pita sejajar dari terpendek (90%) ke terpanjang (99%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh x̄=502, σ=8, n=16: nilai target μ_0 = 506 berada di luar selang 90% [498,71; 505,29] dan sedikit di luar selang 95% [498,08; 505,92], tetapi masih di dalam selang 99% [496,85; 507,15]. Latihan: tentukan status μ_0 = 505 pada ketiga taraf.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi visual garis bilangan satu dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 6 dengan dualitas uji hipotesis Bab 10. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selang kepercayaan 99% lebih sempit daripada 90% karena 'lebih akurat'.</p>

  </details>

  <details>
  <summary><h3>C. Memilih taraf kepercayaan sesuai risiko keputusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan taraf C (90%, 95%, atau 99%) berdasarkan besarnya konsekuensi kesalahan bila selang meleset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>90% cocok untuk studi eksploratif awal berbiaya rendah</li>
    <li>95% menjadi standar konvensi umum lintas disiplin</li>
    <li>99% dipakai pada keputusan keselamatan kritis (farmasi, penerbangan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada aturan matematis yang mewajibkan angka 95%; pilihan C adalah keputusan kebijakan risiko.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan pertanyaan praktis: 'Seberapa mahal kerugiannya jika selang ini gagal mencakup μ sejati?'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei awal minat pasar produk baru cukup memakai 90% demi efisiensi biaya, sedangkan penentuan batas aman kandungan racun obat memerlukan 99%. Latihan: pilih taraf yang paling tepat untuk (a) riset prototipe internal, (b) sertifikasi kekuatan jembatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan kebijakan risiko kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 17 tentang keputusan mutu. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai taraf 95% secara buta untuk semua masalah tanpa mempertimbangkan biaya kegagalan cakupan.</p>

  </details>

  <details>
  <summary><h3>D. Efek taraf kepercayaan pada selang-t sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan lonjakan pelebaran yang jauh lebih tajam saat menaikkan C dari 95% ke 99% pada sampel kecil (t dibanding z).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada df = 5, t_{0,005}/t_{0,025} jauh lebih besar dari 1,314</li>
    <li>Ekor tebal t memperbesar biaya peningkatan kepercayaan</li>
    <li>Pentingnya menaikkan n jika menginginkan C = 99%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena distribusi t memiliki ekor lebih berat, kenaikan taraf kepercayaan dari 95% ke 99% memicu pelebaran relatif lebih besar pada df kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio t_{0,005, df} / t_{0,025, df} dan bandingkan dengan rasio Normal 1,314.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada df = 9 (n = 10): t_{0,025} = 2,2622 dan t_{0,005} = 3,2498 (rasio = 1,437, naik +43,7% — lebih tajam dari +31,4% pada z!). Latihan: cek rasio tersebut pada df = 29.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan khusus selang dua sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan temuan Bab 5B dan Bab 6A. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan dari 95% ke 99% selalu memperlebar selang sekitar 31% pada semua ukuran sampel.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menghitung ulang tiga taraf kepercayaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Berlatih mengonversi satu hasil ME_95 menjadi ME_90 dan ME_99 tanpa mengulang seluruh perhitungan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ME_90 = ME_95 × (1,6449 / 1,9600)</li>
    <li>ME_99 = ME_95 × (2,5758 / 1,9600)</li>
    <li>Verifikasi titik tengah tetap tak berubah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama n dan σ tidak berubah, mengonversi antar-taraf kepercayaan cukup mengalikan ME dengan rasio nilai kritisnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat dua konstanta praktis: ×0,839 (ke 90%) dan ×1,314 (ke 99%) khusus selang-z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diketahui CI 95% = [76,08; 83,92] (x̄ = 80, ME_95 = 3,92), maka ME_90 ≈ 3,92 × 0,8392 = 3,29 → [76,71; 83,29], dan ME_99 ≈ 3,92 × 1,3142 = 5,15 → [74,85; 85,15]. Latihan: konversikan CI 95% [194,0; 206,0] ke taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor rasio tetap hanya berlaku untuk selang-z.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi trik praktis pemeriksaan cepat Bab 16. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor tetap 1,314 pada selang-t sampel kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pengaruh ukuran contoh</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis hukum akar kuadrat (1/√n) yang mengatur penyempitan lebar selang kepercayaan saat ukuran sampel diperbesar.</p>

  <details>
  <summary><h3>A. Hukum 1/√n: memangkas galat separuh butuh 4× sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa margin galat ME menyusut berbanding terbalik dengan akar kuadrat ukuran sampel n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan proporsional ME ∝ 1/√n</li>
    <li>Efek 4× n → ME turun menjadi 1/2</li>
    <li>Efek 9× n → ME turun menjadi 1/3; 100× n → 1/10</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena SE = σ/√n, menggandakan ukuran sampel menjadi k·n akan mempersempit lebar selang sebesar faktor 1/√k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengecilkan ME sebesar faktor r (misal 1/2), kalikan ukuran sampel n dengan (1/r)² (misal 4×).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada σ=8, taraf 95%: n=16 memberi ME=3,92; n=64 (4×) memberi ME=1,96; n=144 (9×) memberi ME=1,31. Latihan: berapa kali lipat sampel harus ditambah untuk mengecilkan ME dari ±6 menjadi ±2?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi σ tetap dan sampel acak sederhana independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rumus perencanaan ukuran sampel Bab 8. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan ukuran sampel n (2×) akan memotong margin galat tepat separuhnya.</p>

  </details>

  <details>
  <summary><h3>B. Hasil yang makin mengecil (diminishing returns)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa penambahan 50 sampel pada tahap awal jauh lebih efektif daripada menambah 50 sampel saat n sudah besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva cekung penurunan ME terhadap n</li>
    <li>Perbandingan loncatan n: 10→60 vs. 500→550</li>
    <li>Implikasi biaya-manfaat dalam survei lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turunan |d(ME)/dn| = (z·σ)/(2·n^{3/2}) mengecil sangat cepat saat n membesar, menghasilkan fenomena manfaat marginal yang menurun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selisih ΔME sebelum dan sesudah tambahan anggaran sampel untuk menilai kelayakan biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan z=1,96 dan σ=10: naik dari n=16 (ME=4,90) ke n=64 (ME=2,45) memangkas 2,45 poin dengan 48 sampel. Naik dari n=400 (ME=0,98) ke n=448 (ME=0,93) hanya memangkas 0,05 poin untuk 48 sampel yang sama! Latihan: hitung penghematan ME dari n=25 ke n=100 vs. n=100 ke n=175.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis efisiensi biaya sederhana tanpa optimasi desain bertahap.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pengambilan keputusan anggaran survei Bab 14 &amp; Bab 17. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah ribuan sampel tanpa menghitung betapa tipis pengurangan margin galat tambahannya.</p>

  </details>

  <details>
  <summary><h3>C. Efek ganda ukuran contoh pada selang-t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua jalur penyempitan selang-t saat n naik: penyebut √n membesar sekaligus nilai kritis t_{α/2, n−1} mengecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sampel kecil, kenaikan n memangkas ME lebih cepat dari 1/√n</li>
    <li>Jalur 1: 1/√n menyusut</li>
    <li>Jalur 2: t_{α/2, df} turun mendekati z_{α/2}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari selang-z (di mana z konstan), pada selang-t faktor kritis ikut mengecil seiring bertambahnya derajat bebas df = n − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio (t_2 / √n_2) ÷ (t_1 / √n_1) untuk melihat penyempitan eksak selang-t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan s=10 tetap pada 95%: n=10 (df=9, t=2,2622) memberi ME=7,15; n=40 (df=39, t=2,0227) memberi ME=3,20. Rasionya lebih kecil dari 0,5 karena t juga ikut turun! Latihan: hitung rasio tepat kedua ME tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sementara nilai s sama pada kedua ukuran sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas hukum akar kuadrat Bab 7A ke kasus nyata σ tak diketahui. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui nilai kritis t ketika membandingkan lebar selang pada dua ukuran sampel berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir batas lebar minimum yang realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kapan pengumpulan data lebih lanjut tidak lagi masuk akal secara biaya dibanding ketepatan yang dicapai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan ME terhadap ketelitian alat ukur</li>
    <li>Target ketepatan yang relevan secara bisnis (practical precision)</li>
    <li>Menghentikan penambahan sampel ketika ME sudah lebih halus dari kebutuhan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan statistik tidak perlu melampaui batas resolusi praktis alat ukur atau ambang keputusan bisnis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan toleransi praktis E_target di awal proyek sebelum merencanakan pengumpulan sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika timbangan toko hanya akurat hingga ±5 gram, memaksakan sampel besar agar ME rata-rata berat menjadi ±0,1 gram adalah pemborosan sumber daya. Latihan: tentukan batas presisi praktis untuk survei waktu tunggu layanan pelanggan.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip perencanaan penelitian praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke rumus invers ukuran sampel Bab 8. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan target margin galat sekecil mungkin tanpa mengaitkannya dengan konteks keputusan nyata.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat perbandingan faktor k pada lebar selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan rasio perubahan ME untuk berbagai kelipatan ukuran sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n baru = 4n → ME × 0,5</li>
    <li>n baru = 16n → ME × 0,25</li>
    <li>Mencari kelipatan n agar ME turun 20% (×0,8 → n × 1/0,64 = 1,5625)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai rasio 1/√k memungkinkan estimasi dampak ukuran sampel secara cepat tanpa kalkulator penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus k = (ME_lama / ME_baru)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika n = 40 menghasilkan ME = ±5,0 dan diinginkan ME = ±2,5, maka k = (5/2,5)² = 4 → butuh n = 160. Jika diinginkan ME = ±4,0, maka k = (5/4)² = 1,5625 → butuh n = ⌈62,5⌉ = 63. Latihan: tentukan n bila ME = ±6,0 ingin dipangkas menjadi ±4,0 dari n awal 36.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus selang-z; selang-t memerlukan iterasi kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan jembatan langsung menuju Bab 8. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan hasil sampel ke bawah (62) yang justru gagal memenuhi target ME maksimum.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa pengaruh ukuran contoh terhadap ketahanan normalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum manfaat ganda menaikkan n: mempersempit selang sekaligus memperkuat hampiran Normal CLT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manfaat 1: presisi lebih tinggi (ME kecil)</li>
    <li>Manfaat 2: asumsi normalitas populasi makin tidak ketat</li>
    <li>Manfaat 3: daya tahan terhadap pencilan tunggal makin membaik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sampel acak secara simultan meningkatkan akurasi lokasi maupun validitas cakupan nominal (1 − α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu bahwa n besar tidak memperbaiki bias pengumpulan data (Bab 1D).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel n = 100 dari data waktu antre miring, selain ME menyusut menjadi 1/√100 = 0,1·z·s, distribusi sampling X̄ juga jauh lebih halus dan simetris dibandingkan n = 10. Latihan: sebutkan satu hal yang TIDAK membaik walau n diperbesar 100 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis konseptual Bab 4–7.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum perhitungan ukuran sampel Bab 8. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran sampel besar dapat memperbaiki kuesioner yang pertanyaannya mengarahkan jawaban.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Menentukan ukuran contoh yang perlu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur terbalik perencanaan penelitian: menghitung ukuran sampel minimum n yang diperlukan untuk mencapai target margin galat E pada taraf kepercayaan C.</p>

  <details>
  <summary><h3>A. Rumus ukuran sampel minimum dengan pembulatan ke atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus n = (z_{α/2} · σ / E)² dan menerapkan aturan pembulatan selalu ke atas (ceiling).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan aljabar dari z_{α/2}·(σ/√n) ≤ E</li>
    <li>Mengapa wajib membulatkan ke atas walau pecahannya 0,01</li>
    <li>Pola perubahan n saat E dibagi dua (4× n)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar margin galat tidak melebihi batas target E pada taraf kepercayaan 100(1 − α)%, ukuran sampel minimum adalah n = ⌈(z_{α/2} · σ / E)²⌉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan z_{α/2}, σ, dan E dengan satuan sama → kuadratkan → bulatkan ke bilangan bulat terdekat di atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan σ = 8 g dan taraf 95% (z = 1,9600): untuk E = 2 g, n = (1,96 × 8 / 2)² = 61,46 → bulatkan ke atas menjadi **62** sampel! Untuk E = 1 g, n = **246** sampel (4× lipat). Untuk taraf 99% dan E = 2 g, n = **107** sampel. Latihan: hitung n untuk σ = 12, E = 3, taraf 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan perkiraan awal σ populasi dari studi pendahuluan atau literatur.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan invers langsung dari rumus Bab 4A. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan 61,46 menjadi 61 sehingga margin galat aktual sedikit melanggar batas E = 2 g.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir σ sementara bila belum diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tiga sumber taksiran konservatif σ saat data historis belum tersedia: studi percontohan, rentang R/4, dan literatur terdahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber 1: simpangan baku s dari studi pilot (n ≈ 15–30)</li>
    <li>Sumber 2: aturan rentang kasar σ ≈ (Maks − Min) / 4</li>
    <li>Sumber 3: literatur serupa dengan faktor aman konservatif (+10–20%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena n sebanding dengan σ², meremehkan σ sebesar 20% akan membuat ukuran sampel yang direncanakan terlalu kecil sebesar 36%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila ragu di antara dua taksiran σ, pilih nilai yang lebih besar agar target margin galat tetap tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya listrik rumah berkisar Rp200–Rp600 ribu (R = 400), taksiran kasar σ ≈ 400/4 = 100 ribu. Untuk E = 25 ribu pada taraf 95%: n = (1,96×100/25)² = 61,46 → 62 rumah. Latihan: hitung dampak terhadap n bila ternyata σ asli adalah 120 ribu.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik perencanaan awal sebelum pengumpulan data utama.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan aturan R/4 dari Buku 02 Bab 16A dalam desain survei. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak angka σ terlalu kecil agar anggaran sampel tampak murah.</p>

  </details>

  <details>
  <summary><h3>C. Penyesuaian iteratif memakai distribusi t untuk sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan satu–dua langkah iterasi nilai kritis t_{α/2, n−1} bila hasil awal n dari rumus z lebih kecil dari 30.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung n_0 memakai z_{α/2}</li>
    <li>Langkah 2: ganti z dengan t_{α/2, n_0−1} dan hitung n_1</li>
    <li>Berhenti saat n_k stabil tidak berubah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika hasil awal n_0 kecil, memakai z meremehkan kebutuhan sampel; iterasi t memberikan angka aman yang lebih realistis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan n_1 = ⌈(t_{α/2, n_0−1} · s / E)²⌉, lalu ulangi sekali lagi jika n_1 berbeda dari n_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal s = 5, E = 2,5, taraf 95%: rumus z memberi n_0 = (1,96×5/2,5)² = 15,37 → 16. Pakai t_{0,025;15} = 2,1314 → n_1 = (2,1314×2)² = 18,17 → 19. Cek ulang t_{0,025;18} = 2,1009 → n_2 = (2,1009×2)² = 17,66 → 18 (konvergen di n = 18–19!). Latihan: terapkan satu iterasi t untuk s=4, E=2, C=95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya diperlukan jika hasil awal n_0 < 30–40.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi perencanaan sampel kecil dengan Bab 5. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung berhenti di hasil rumus z padahal jumlah sampel yang disarankan hanya 12.</p>

  </details>

  <details>
  <summary><h3>D. Menyesuaikan n untuk populasi berhingga dan tingkat respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan koreksi populasi berhingga (FPC) untuk survei kecil serta mengompensasi perkiraan responden yang tidak menjawab.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus FPC terbalik: n_FPC = n_0 / (1 + (n_0 − 1)/N)</li>
    <li>Kompensasi non-respons: n_kirim = ⌈n_target / tingkat_respons⌉</li>
    <li>Pentingnya menjaga sampel akhir terisi penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya r% kuesioner yang kembali, peneliti harus mengirim lebih banyak undangan sebesar faktor 1/r agar jumlah jawaban sah tetap memenuhi n_target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n_0 (tak hingga) → koreksi FPC bila n_0/N > 5% → bagi dengan perkiraan tingkat respons r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei memerlukan n_0 = 62 dari populasi N = 200. Koreksi FPC memberi n_FPC = 62 / (1 + 61/200) = 47,5 → 48 responden. Bila tingkat respons diperkirakan 80%, maka undangan yang dikirim = ⌈48/0,80⌉ = 60 orang. Latihan: hitung undangan kirim untuk n_target = 100 dengan respons 65%.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sementara non-respons tidak membawa bias sistematis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4D dan perencanaan operasional Bab 14. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim tepat 48 kuesioner padahal tidak semua responden akan mengembalikan jawaban.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menyusun tabel biaya vs. presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat tabel perbandingan kebutuhan n dan biaya untuk tiga target margin galat (E = 1, 2, 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung n untuk E = 4, E = 2, E = 1</li>
    <li>Kalikan dengan biaya per pengamatan</li>
    <li>Pilih kombinasi optimal antara anggaran dan presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel keputusan biaya–presisi memudahkan diskusi penetapan ukuran sampel dengan pimpinan proyek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan 4 kolom: Target E, Nilai n Minimum, Total Biaya, dan Penilaian Kelayakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan σ=8, taraf 95%, biaya Rp50 rb/sampel: E=4 → n=16 (Rp800 rb); E=2 → n=62 (Rp3,1 jt); E=1 → n=246 (Rp12,3 jt). Terlihat mengecilkan E dari 2 ke 1 menambah biaya Rp9,2 juta! Latihan: lengkapi tabel yang sama untuk taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Perencanaan anggaran sederhana satu parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung sebelum Bab 14. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan anggaran sampel dulu tanpa mengecek margin galat yang realistis dicapai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Selang kepercayaan satu sisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan batas kepercayaan bawah (LCB) dan batas kepercayaan atas (UCB) ketika peneliti hanya peduli pada salah satu arah risiko parameter μ.</p>

  <details>
  <summary><h3>A. Batas kepercayaan bawah (LCB) untuk jaminan minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang satu sisi (−∞, ∞) berbentuk [x̄ − z_α·SE, +∞) atau [x̄ − t_{α, df}·SE, +∞) untuk menjamin ambang minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh risiko α diletakkan di ekor kiri (tidak dibagi dua)</li>
    <li>Contoh: daya tahan baterai minimum, kuat tekan beton minimum</li>
    <li>Penggunaan nilai kritis z_α (misal 95% → 1,6449)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas kepercayaan bawah (lower confidence bound, LCB) 100(1 − α)% bagi μ adalah L = x̄ − z_α·(σ/√n) (atau pakai t_{α, n−1}), menyatakan μ ≥ L dengan tingkat kepercayaan 1 − α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan bagi α dengan 2! Untuk taraf 95%, gunakan z_{0,05} = 1,6449 (atau t_{0,05, df}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji daya tahan lampu (n=16, df=15): x̄=24,6 ribu jam, s=3,2 ribu jam (SE=0,80). Batas bawah 95% memakai t_{0,05;15} = 1,7531: L = 24,6 − 1,40 = 23,20 ribu jam (selang [23,20; +∞)). Latihan: bandingkan dengan batas bawah dua sisi 95% (22,89).</p>

  <h4>Batas Cakupan</h4>
  <p>Arah satu sisi wajib ditentukan dari masalah bisnis SEBELUM data dilihat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4–5 ke uji hipotesis satu arah Rumpun 04. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai z_{0,025} = 1,96 untuk batas kepercayaan satu sisi 95%.</p>

  </details>

  <details>
  <summary><h3>B. Batas kepercayaan atas (UCB) untuk ambang maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun batas atas U = x̄ + z_α·SE (atau pakai t_{α, df}) untuk risiko maksimum seperti kadar polutan atau waktu tunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh risiko α diletakkan di ekor kanan</li>
    <li>Contoh: kadar logam berat air, tingkat cacat, waktu tunggu darurat</li>
    <li>Selang berbentuk (−∞, U] (atau [0, U] bila variabel nonnegatif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas kepercayaan atas (upper confidence bound, UCB) 100(1 − α)% bagi μ adalah U = x̄ + z_α·(σ/√n), menyatakan μ ≤ U dengan tingkat kepercayaan 1 − α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan z_α·SE (atau t_{α, df}·SE) ke x̄ dan biarkan batas bawah terbuka (atau dibatasi 0 secara fisik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kadar zat terlarut sampel air (n=25, df=24): x̄=4,2 ppm, s=1,0 ppm (SE=0,20). Batas atas 95% memakai t_{0,05;24} = 1,7109: U = 4,2 + 0,342 = 4,54 ppm. Bila baku mutu maksimum 5,0 ppm, aman pada kepercayaan 95%. Latihan: hitung batas atas 99% untuk data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus keputusan satu arah risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pendamping langsung keputusan mutu Bab 17. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah batas satu sisi menjadi dua sisi setelah melihat data mengarah ke satu sisi (p-hacking visual).</p>

  </details>

  <details>
  <summary><h3>C. Hubungan batas satu sisi 95% dengan selang dua sisi 90%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesamaan nilai kritis antara batas satu sisi 100(1 − α)% dan titik ujung selang dua sisi 100(1 − 2α)%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekor tunggal α = 0,05 identik dengan salah satu ekor dari 2α = 0,10</li>
    <li>Keduanya sama-sama memakai z = 1,6449</li>
    <li>Kelebihan menghemat lebar karena memfokuskan risiko ke satu arah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah dari selang dua sisi 90% tepat sama nilainya dengan LCB satu sisi 95%, karena ekor kiri keduanya sama-sama seluas 5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas praktis: LCB_{95%} = L_{dua sisi, 90%} dan UCB_{95%} = U_{dua sisi, 90%}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x̄=502, σ=8, n=16: selang dua sisi 90% adalah [499,37; 504,63]. Maka LCB 95% = 499,37 (μ ≥ 499,37) dan UCB 95% = 504,63 (μ ≤ 504,63). Latihan: verifikasi hubungan LCB 97,5% dengan selang dua sisi 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesetaraan eksak berlaku untuk distribusi simetris z dan t.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman Bab 2D dan Bab 9A–9B. Sumber: Casella &amp; Berger (2002, Bab 9); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung mengapa batas bawah satu sisi 95% tampak lebih ketat (lebih tinggi) dari batas bawah dua sisi 95%.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan kapan satu sisi sah secara etis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pemilihan arah satu sisi didorong oleh fisika/regulasi masalah, bukan keinginan mempersempit selang semata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria sah: arah satunya tidak relevan secara risiko keputusan</li>
    <li>Kriteria tak sah: memilih arah setelah mengintip posisi x̄</li>
    <li>Bila ragu, selalu gunakan selang dua sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah aturan dari dua sisi ke satu sisi setelah melihat hasil sampel merusak tingkat cakupan sejati dari 95% menjadi lebih rendah (sekitar 90%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan dan dokumentasikan pilihan satu sisi atau dua sisi dalam protokol penelitian sebelum pengambilan sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik kabel hanya terancam bahaya bila kuat putus kabel terlalu RENDAH (bukan terlalu tinggi) → LCB sah ditetapkan sebelumnya. Sebaliknya untuk uji obat baru yang bisa lebih baik atau lebih buruk → wajib dua sisi. Latihan: tentukan pilihan satu sisi atau dua sisi untuk konsumsi daya listrik lampu baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Etika metodologi inferensi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin pelaporan sebelum uji hipotesis Rumpun 04. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas satu sisi semata-mata agar angka batas tampak lebih dekat ke target manajemen.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menyusun LCB dan UCB dua skenario</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas satu sisi z dan t secara akurat lalu menuliskan kalimat kesimpulan jaminan satu arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: LCB umur pakai komponen elektronik</li>
    <li>Skenario 2: UCB waktu tunggu antrean darurat</li>
    <li>Cek penggunaan z_α atau t_{α, df} tanpa dibagi dua</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan berpasangan memastikan tidak terjadi tertukarnya arah tambah (+) dan kurang (−).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk LCB kurangkan α·SE; untuk UCB tambahkan α·SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu darurat (n=36, x̄=8,5 mnt, σ=3,0 mnt, SE=0,50 mnt): UCB 95% = 8,5 + 1,6449(0,50) = 9,32 menit. Simpulan: dengan kepercayaan 95%, rata-rata waktu tunggu tidak melebihi 9,32 menit. Latihan: hitung LCB 95% untuk berat isi botol (n=25, x̄=501 g, s=4 g).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual satu parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum dualitas uji hipotesis Bab 10. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda sehingga menulis UCB lebih kecil dari x̄ atau LCB lebih besar dari x̄.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Hubungan selang dan uji hipotesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teorema dualitas antara selang kepercayaan 100(1 − α)% dan uji hipotesis dua sisi pada taraf signifikansi α, sekaligus memperlihatkan keunggulan informasi CI dibanding nilai-p tunggal.</p>

  <details>
  <summary><h3>A. Aturan dualitas: μ_0 di dalam CI ↔ gagal tolak H_0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan selang kepercayaan dua sisi 100(1 − α)% untuk mengambil keputusan uji hipotesis H_0: μ = μ_0 vs. H_1: μ ≠ μ_0 pada taraf α.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>μ_0 ∈ [L, U] ⇔ |t_hit| ≤ t_{α/2, df} ⇔ gagal tolak H_0</li>
    <li>μ_0 ∉ [L, U] ⇔ |t_hit| > t_{α/2, df} ⇔ tolak H_0</li>
    <li>Kesetaraan eksak untuk selang-z maupun selang-t satu sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan 100(1 − α)% berisi tepat seluruh himpunan nilai μ_0 yang tidak akan ditolak oleh uji hipotesis dua sisi pada taraf signifikansi α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai hipotesis μ_0 terhadap [L, U]: bila di luar, tolak H_0 pada taraf α; bila di dalam, gagal tolak H_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari CI 95% = [498,08; 505,92] g (x̄=502, σ=8, n=16): H_0: μ = 500 berada di dalam → gagal tolak H_0 (z = 1,00); H_0: μ = 495 berada di luar → tolak H_0 pada α = 0,05 (z = 3,50). Latihan: uji H_0: μ = 507 g langsung dari selang tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji formal nilai-p dan kuasa uji dibahas lengkap pada Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 12 dengan pembuka Rumpun 04. Sumber: Casella &amp; Berger (2002, Bab 9); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur uji satu sisi pada α = 0,05 dengan selang kepercayaan dua sisi 95%.</p>

  </details>

  <details>
  <summary><h3>B. Signifikansi statistik vs. signifikansi praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan hasil 'berbeda secara statistik' (nol di luar CI) dari hasil 'berarti secara praktis' (jarak efek cukup besar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sampel raksasa dapat menolak H_0 meski selisih sangat kecil dan tak penting</li>
    <li>Selang kepercayaan langsung memperlihatkan besaran efek nyata</li>
    <li>Pentingnya membandingkan seluruh CI terhadap ambang manfaat minimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Signifikansi praktis menilai apakah seluruh rentang nilai masuk akal di dalam selang kepercayaan cukup besar untuk mengubah keputusan nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bukan hanya apakah μ_0 di luar selang, melainkan seberapa jauh tepi selang dari μ_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Obat penurun tekanan darah diuji pada n = 50.000 orang dan menghasilkan selang 95% penurunan [0,2; 0,4] mmHg. Secara statistik signifikan (0 di luar selang!), tetapi secara klinis hampir tidak berarti! Latihan: evaluasi CI [4,5; 12,0] poin kenaikan nilai ujian jika biaya program cukup tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi praktis konseptual tanpa analisis utilitas ekonomi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai tambah utama CI di atas uji hipotesis biner. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai-p kecil otomatis membuktikan bahwa sebuah program memiliki dampak bisnis besar.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa CI lebih informatif daripada keputusan ya/tidak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan informasi yang tersaji dalam satu baris CI terhadap keputusan 'Tolak/Gagal Tolak H_0'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CI menunjukkan estimasi titik, rentang ketidakpastian, dan besar efek sekaligus</li>
    <li>Nilai yang sangat lebar memperingatkan 'belum cukup data' meski gagal tolak H_0</li>
    <li>Menghindari salah tafsir 'gagal tolak = μ sama dengan μ_0'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua penelitian yang sama-sama 'gagal menolak H_0: μ = 0' bisa memiliki makna sangat berbeda: satu dengan CI sempit [−0,1; +0,1] (bukti kuat efek kecil), satu lagi dengan CI sangat lebar [−20; +20] (bukti tidak memadai).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan selalu selang kepercayaan di samping nilai-p bila menguji hipotesis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Studi A menghasilkan CI [−0,2; 0,3] g dan Studi B menghasilkan [−15,0; 18,0] g. Keduanya gagal menolak μ = 0, namun hanya Studi A yang cukup presisi untuk menyimpulkan efek mendekati nol. Latihan: jelaskan makna selang lebar bagi pengambil keputusan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan pelaporan inferensi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan rekomendasi modern asosiasi statistika (ASA). Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'tidak ada efek sama sekali' dari CI yang sangat lebar semata karena memuat angka nol.</p>

  </details>

  <details>
  <summary><h3>D. Kesesuaian selang satu sisi dengan uji satu arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan LCB 100(1 − α)% dengan uji ekor kanan H_1: μ > μ_0 dan UCB dengan uji ekor kiri H_1: μ < μ_0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H_1: μ > μ_0 ditolak pada α bila μ_0 < LCB</li>
    <li>H_1: μ < μ_0 ditolak pada α bila μ_0 > UCB</li>
    <li>Konsistensi penggunaan nilai kritis α penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas satu sisi menjaga kesetaraan penuh dengan daerah penolakan uji hipotesis satu arah pada taraf α yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah H_1: untuk H_1 '>' gunakan LCB; untuk H_1 '<' gunakan UCB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengklaim rata-rata daya tahan lampu > 23 ribu jam pada α = 0,05, gunakan LCB 95% Bab 9A ([23,20; +∞)): karena 23 < 23,20, H_0: μ ≤ 23 ditolak. Latihan: uji klaim H_1: μ < 5,0 ppm memakai UCB 95% = 4,54 ppm (Bab 9B).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus uji satu sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 langsung ke pengujian klaim Rumpun 04. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai LCB untuk menguji klaim 'kurang dari' (arah terbalik).</p>

  </details>

  <details>
  <summary><h3>E. Latihan membalik selang kepercayaan menjadi uji hipotesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Berlatih menyimpulkan hasil uji berbagai nilai μ_0 dari satu selang kepercayaan tanpa menghitung ulang statistik uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tiga nilai μ_0 berbeda dari satu CI 95%</li>
    <li>Prediksi arah nilai-p (< 0,05 vs. > 0,05)</li>
    <li>Penjelasan alasan berbasis jarak terhadap titik pusat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu selang kepercayaan 95% sekaligus melakukan uji dua sisi untuk tak hingga banyaknya kandidat nilai μ_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai ketiga nilai μ_0 pada garis bilangan terhadap [L, U].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari CI 95% konsumsi listrik = [322,19; 361,81] kWh (Bab 18): μ_0=320 → tolak H_0 (p < 0,05); μ_0=350 → gagal tolak (p > 0,05); μ_0=365 → tolak H_0 (p < 0,05). Latihan: lakukan hal sama untuk μ_0 = 330 dan 360.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus uji dua sisi taraf α = 1 − C.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis praktis kajian kasus Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai-p dapat dihitung tepat hanya dari batas CI (tanpa x̄ dan SE, hanya bisa diketahui < α atau ≥ α).</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa konsistensi antara kesimpulan CI dan nilai-p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaudit laporan ilmiah apakah keputusan dari selang kepercayaan selaras dengan nilai-p yang dilaporkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila p < 0,05 (dua sisi), μ_0 wajib berada di luar CI 95%</li>
    <li>Bila p ≥ 0,05, μ_0 wajib berada di dalam CI 95%</li>
    <li>Deteksi ketidakselarasan akibat beda asumsi σ atau uji satu sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan silang CI dan nilai-p dengan cepat mendeteksi kesalahan ketik maupun perbedaan asumsi uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu apakah kedua bukti menunjuk arah keputusan yang identik pada taraf α sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan menyebut 'CI 95% untuk μ = [10,2; 14,8], tolak H_0: μ = 12 (p = 0,03)'. Ini kontradiktif karena 12 jelas berada di dalam [10,2; 14,8]! Latihan: identifikasi dua penyebab teknis yang mungkin (misal salah tulis atau memakai uji satu sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit literasi inferensi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok konseptual-teoretis sebelum tabel ringkasan Bab 11. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil uji dan selang kepercayaan dengan taraf α berbeda tanpa menjelaskannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel langkah penyusunan selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh prosedur penyusunan selang kepercayaan satu rata-rata (z, t, FPC, LCB/UCB, dan ukuran sampel) ke dalam satu peta alur kerja terstruktur.</p>

  <details>
  <summary><h3>A. Kolom pemilihan metode: z, t, dan koreksi FPC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks keputusan cepat dari kondisi data (σ diketahui/tidak, n, populasi berhingga) menuju rumus yang sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: σ diketahui, N besar → rumus z</li>
    <li>Baris 2: σ tidak diketahui → rumus t (df = n − 1)</li>
    <li>Baris 3: n/N > 0,05 → kalikan FPC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks pemilihan mengeliminasi kebingungan memilih nilai kritis z atau t pada soal ujian maupun proyek nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi status σ → cek ukuran sampel &amp; grafik → cek rasio n/N → pilih rumus selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 'σ diketahui, n=16, Normal → x̄ ± z_{α/2}·(σ/√n)'; 'σ tak diketahui, n=25, s=48 → x̄ ± t_{α/2, 24}·(s/√n)'. Latihan: tambahkan baris untuk target ukuran sampel n.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus satu rata-rata populasi (Buku 12); multi-parameter berada di Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum rumus inti Bab 4, Bab 5, Bab 8, dan Bab 9. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tabel z pada baris yang seharusnya memakai t.</p>

  </details>

  <details>
  <summary><h3>B. Urutan enam langkah kerja standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan daftar periksa 6 langkah baku dari pembacaan soal hingga kalimat simpulan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Rumuskan parameter target (μ) dan satuan</li>
    <li>2. Periksa asumsi (SRS, normalitas/n, σ)</li>
    <li>3. Hitung x̄, SE, dan nilai kritis</li>
    <li>4. Hitung ME dan [L, U]</li>
    <li>5. Verifikasi titik tengah &amp; batas</li>
    <li>6. Tulis kesimpulan kontekstual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur 6 langkah seragam memastikan tidak ada prasyarat atau satuan yang terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keenam langkah sebagai templat baku penyelesaian setiap soal Bab 13–15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal berat produk Bab 15: (1) μ = rata-rata berat bersih (g); (2) SRS, n=36, σ=6 g; (3) x̄=498,5, SE=1,0, z=1,96; (4) ME=1,96 → [496,54; 500,46] g; (5) tengah=498,5; (6) kesimpulan mutu. Latihan: terapkan 6 langkah pada Bab 5D.</p>

  <h4>Batas Cakupan</h4>
  <p>Templat kerja manual tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penyelesaian tugas Bab 13–18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke langkah 4 tanpa memeriksa langkah 2 (syarat asumsi).</p>

  </details>

  <details>
  <summary><h3>C. Tabel nilai kritis referensi cepat (z dan t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan tabel ringkas nilai kritis z dan beberapa df penting t pada taraf 90%, 95%, dan 99%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>z: 90% (1,6449), 95% (1,9600), 99% (2,5758)</li>
    <li>t dua sisi pada df = 9, 15, 19, 24, 29, ∞</li>
    <li>Pengingat perbedaan α dua sisi vs. satu sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaruh nilai kritis utama berdampingan memudahkan pemeriksaan cepat dan memperlihatkan konvergensi t → z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konfirmasi jumlah ekor (1 sisi vs. 2 sisi) sebelum membaca kolom tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris contoh (95% dua sisi): df=9 (2,2622), df=15 (2,1314), df=24 (2,0639), df=29 (2,0452), df=∞ (1,9600). Latihan: lengkapi baris 90% dua sisi untuk df=15 dan df=24.</p>

  <h4>Batas Cakupan</h4>
  <p>Cuplikan tabel nilai kritis utama untuk referensi belajar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pengecekan latihan Bab 13–15. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca kolom satu sisi ketika mengerjakan soal dua sisi.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kelengkapan rumus dan notasi pada tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tabel rujukan untuk memastikan konsistensi simbol populasi (μ, σ) vs. sampel (x̄, s) serta pembulatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol parameter selalu huruf Yunani atau berindeks jelas</li>
    <li>Simbol statistik sampel memakai x̄, s, n</li>
    <li>Pembagi √n selalu berada tepat di bawah σ atau s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin notasi mencegah salah baca rumus saat berpindah dari Buku 12 ke Buku 13.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap baris tabel: apakah ada tanda akar √ yang terlewat pada n?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koreksi salah tulis umum 'SE = s / n' menjadi 'SE = s / √n' sebelum tabel dicetak sebagai lembar bantu belajar. Latihan: periksa apakah semua selang satu sisi mencantumkan α penuh (bukan α/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit internal lembar rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi terhadap Bab 12. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis μ ± z·SE (seharusnya x̄ ± z·SE) sebagai rumus batas kepercayaan.</p>

  </details>

  <details>
  <summary><h3>E. Contoh pengisian templat pada satu soal penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan pengisian seluruh 6 langkah baku dalam satu kotak kerja ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data contoh: suhu ruang server n=20 (df=19)</li>
    <li>Pengisian lengkap dari asumsi hingga kesimpulan</li>
    <li>Format siap ditiru untuk laporan praktikum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu contoh terisi utuh mempermudah pembaca mengadopsi alur kerja tanpa kebingungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti format baris demi baris pada latihan mandiri berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n=20 (df=19), x̄=21,4 °C, s=1,2 °C → SE=0,2683, t_{0,025;19}=2,0930, ME=0,56, CI 95%=[20,84; 21,96] °C. Latihan: salin format untuk data n=25.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tunggal lengkap satu rata-rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan keterangan satuan derajat Celsius pada baris kesimpulan akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum kesalahan teknis dan konseptual yang paling sering muncul dalam penyusunan selang kepercayaan beserta langkah koreksi cepatnya.</p>

  <details>
  <summary><h3>A. Lupa membagi √n atau memakai s² alih-alih s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan fatal saat menghitung galat baku SE = σ/√n atau s/√n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai s langsung menghasilkan rentang individu, bukan CI rata-rata</li>
    <li>Memasukkan varians s² langsung ke rumus SE membuat lebar melambung kuadratik</li>
    <li>Cek satuan SE wajib sama dengan satuan x̄</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku rata-rata berdimensi sama dengan data asli dan selalu jauh lebih kecil dari s sebesar faktor 1/√n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai SE terhadap s: pastikan SE = s / √n < s untuk semua n > 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n=25 dan s=10 (s²=100): SE benar = 10/5 = 2,0. Salah pakai s²/√n menghasilkan 20,0 (10× terlalu lebar!); salah pakai s/n menghasilkan 0,40 (5× terlalu sempit!). Latihan: cek rumus mana yang salah bila diperoleh ME = 19,6 untuk n=25, s=10.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu aritmetika dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 4A dan Bab 5A. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira SE adalah singkatan dari simpangan baku sampel s.</p>

  </details>

  <details>
  <summary><h3>B. Memakai z untuk sampel kecil dengan s (σ tak diketahui)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besarnya selisih kurang cakupan ketika z = 1,96 dipaksakan menggantikan t pada sampel kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang terlalu sempit sehingga cakupan aktual < 95%</li>
    <li>Contoh dramatis pada n = 5 (df = 4: t = 2,7764 vs. z = 1,9600)</li>
    <li>Solusi: selalu gunakan t saat memakai s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti t dengan z pada df kecil membuat selang secara sistematis terlalu percaya diri (overconfident).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu asal angka simpangan baku: dari populasi (pakai z) atau dari sampel (pakai t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n=5 (df=4), t_{0,025;4} = 2,7764 — hampir 42% lebih besar dari 1,96! Memakai z menghasilkan selang yang hanya mencakup sekitar 88% (bukan 95%). Latihan: hitung selisih persen lebar selang pada n = 8 (df = 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus selang satu rata-rata dengan asumsi Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang prinsip Bab 5B dalam bentuk audit kesalahan. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai hafalan 1,96 untuk semua tugas tanpa memeriksa apakah σ benar-benar diketahui.</p>

  </details>

  <details>
  <summary><h3>C. Salah membulatkan ukuran sampel ke bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa hasil n = 61,2 wajib dibulatkan ke 62 (bukan 61) agar batas galat E tidak terlampaui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji balik margin galat aktual pada n = 61 vs. n = 62</li>
    <li>Konsekuensi pelanggaran spesifikasi presisi survei</li>
    <li>Aturan tunggal: fungsi ceiling ⌈·⌉</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ME(n) turun secara monoton terhadap n; membulatkan ke bawah selalu menaikkan ME melebihi target E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek balik: substitusikan bilangan bulat n hasil pembulatan ke rumus ME = z·σ/√n dan pastikan ME ≤ E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada σ=8, E=2, 95%: n=61 memberi ME = 1,96×8/√61 = 2,0076 (> 2,00, gagal!), sedangkan n=62 memberi ME = 1,9913 (≤ 2,00, lolos!). Latihan: buktikan kegagalan pembulatan ke bawah untuk kasus target E = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus rumus ukuran sampel minimum Bab 8A.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas disiplin perencanaan Bab 8A. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan matematika biasa (0,49 turun, 0,50 naik) pada perhitungan ukuran sampel.</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan selang-t pada sampel kecil berpencilan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana satu nilai salah ketik menghancurkan pusat dan lebar selang kepercayaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan simultan x̄ dan s oleh satu titik</li>
    <li>Wajib cek grafik sebelum menghitung CI</li>
    <li>Solusi: verifikasi sumber data dan laporkan analisis ganda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun teori t agak tahan terhadap kemencengan ringan, satu pencilan parah pada n < 15 dapat menggeser selang menjauh dari populasi sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan pemeriksaan boxplot wajib pada langkah 2 sebelum memasukkan angka ke rumus selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 10 waktu reaksi, satu salah ketik 2,5 menjadi 25,0 detik menaikkan x̄ dari 2,65 menjadi 4,90 dan meledakkan s dari 0,34 menjadi 7,06 detik sehingga CI 95% membengkak tak masuk akal! Latihan: tulis perbaikan etisnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi audit EDA Buku 03 ke inferensi Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 03 Bab 7–8 ke Bab 5C buku ini. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung CI otomatis dari spreadsheet tanpa melihat data mentah terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa perbaikan cepat empat titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan cek akhir 4 titik (Rumus z/t, SE, Pembulatan, Tafsir) sebelum melaporkan selang kepercayaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Status σ sesuai pilihan z vs. t?</li>
    <li>2. SE memakai s/√n bukan s atau s²?</li>
    <li>3. Ukuran sampel dibulatkan ke atas?</li>
    <li>4. Narasi memakai 'kepercayaan prosedur', bukan 'peluang μ'?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat cek sederhana menangkap lebih dari 90% kesalahan lazim mahasiswa dan praktisi pemula.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat cek pada setiap hasil latihan Bab 13–15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jawaban memuat 'peluang μ di [498, 505] adalah 95% dengan n=12, z=1,96', cek 1 dan cek 4 langsung menandai dua cacat untuk diperbaiki. Latihan: audit satu hasil laporan selang buatan teman.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu manual tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok kesalahan umum sebelum paket latihan Bab 13–15. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek angka perkalian terakhir tanpa memeriksa kebenaran konsepnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan selang rata-rata</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpadu ini melatih penyusunan selang kepercayaan z, t, satu sisi, FPC, serta audit tafsiran melalui enam paket soal bertingkat.</p>

  <details>
  <summary><h3>A. Paket soal selang-z (σ diketahui)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dua soal selang-z pada taraf 90% dan 99% beserta verifikasi titik tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: n=36, x̄=104, σ=12, C=90%</li>
    <li>Soal 2: n=100, x̄=52,4, σ=8,0, C=99%</li>
    <li>Penulisan simpulan konteks dan satuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengasah ketepatan pemilihan nilai kritis z dan ketelitian pembulatan dua desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE = σ/√n, kalikan z_{α/2}, lalu bentuk [x̄ − ME, x̄ + ME].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal 1: SE=2,0, ME=1,6449×2=3,29, CI 90%=[100,71; 107,29]. Soal 2: SE=0,8, ME=2,5758×0,8=2,06, CI 99%=[50,34; 54,46]. Latihan: hitung ulang Soal 1 untuk taraf 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus σ diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai z_{0,025} = 1,96 untuk soal bertaraf 90%.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal selang-t (σ tak diketahui)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang-t dua sisi dari ringkasan data sampel berukuran sedang dan kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: n=16 (df=15), x̄=78,4, s=6,0, C=95%</li>
    <li>Soal 2: n=25 (df=24), x̄=12,5, s=2,5, C=95%</li>
    <li>Cek perbedaan lebar bila dibandingkan z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan derajat bebas df = n − 1 merupakan kunci keabsahan selang-t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan df = n − 1, cari t_{α/2, df}, hitung SE = s/√n, lalu susun [L, U].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal 1: SE=1,5, t=2,1314, ME=3,20, CI 95%=[75,20; 81,60]. Soal 2: SE=0,5, t=2,0639, ME=1,03, CI 95%=[11,47; 13,53]. Latihan: hitung selang 99% untuk Soal 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi data sampel tidak mengandung pencilan ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca baris df = n alih-alih df = n − 1.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal selang satu sisi (LCB dan UCB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas kepercayaan bawah dan atas 95% dengan α penuh tanpa dibagi dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: LCB 95% daya tahan baterai (n=25, x̄=14,2 jam, s=1,5 jam)</li>
    <li>Soal 2: UCB 95% kadar gula (n=36, x̄=112, σ=9)</li>
    <li>Menuliskan keputusan terhadap ambang batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan α penuh menghemat lebar margin galat pada risiko satu arah yang ditetapkan sebelum sampling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai t_{0,05; 24} = 1,7109 untuk Soal 1 dan z_{0,05} = 1,6449 untuk Soal 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal 1: SE=0,30, LCB = 14,2 − 1,7109(0,30) = 13,69 jam (uji klaim ≥ 13 jam: tercapai!). Soal 2: SE=1,5, UCB = 112 + 1,6449(1,5) = 114,47. Latihan: ubah Soal 1 menjadi taraf 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus keputusan satu arah.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 9. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi α menjadi 0,025 pada batas kepercayaan satu sisi.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek balik dualitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kunci Bab 13A–13C sekaligus menunjukkan keputusan uji hipotesis dua sisi padanannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek titik tengah (L + U)/2 = x̄</li>
    <li>Cek ME = (U − L)/2</li>
    <li>Contoh keputusan uji H_0: μ = μ_0 dari CI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan balik menjamin bebas salah hitung sekaligus melatih dualitas CI–uji hipotesis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh angka kunci selaras dengan nilai kritis tabel referensi Bab 11C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal 13B-1 ([75,20; 81,60]): titik tengah 78,40 (tepat!), ME=3,20. Nilai target μ_0 = 75 berada di tepi bawah (ditolak sedikit pada α=0,05), sedangkan μ_0 = 80 berada di dalam (gagal tolak). Latihan: uji μ_0 = 100 pada Soal 13A-1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan manual tanpa skrip.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan dualitas Bab 10. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan verifikasi titik tengah dan satuan hasil akhir.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat FPC pada survei terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan koreksi populasi berhingga pada sampel lokal berukuran besar relatif terhadap populasi N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa rasio n/N > 5%</li>
    <li>Hitung faktor FPC = √((N−n)/(N−1))</li>
    <li>Bandingkan lebar sebelum dan sesudah FPC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FPC memperlihatkan keuntungan ketepatan saat sebagian besar populasi berhasil disurvei.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan SE biasa dengan FPC lalu hitung ulang ME.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari populasi N = 200 UMKM, disurvei n = 50 (rasio 25% > 5%): x̄ = 18,0 jt, σ = 4,0 jt. Tanpa FPC: SE = 0,5657, ME_95 = 1,11 jt. Dengan FPC = √(150/199) = 0,8682: SE_FPC = 0,4911, ME_95 = 0,96 jt (lebih presisi 13,2%). Latihan: hitung ulang bila N = 1000.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel acak tanpa pengembalian.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4D. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi 1 pada penyebut N − 1 di dalam akar FPC.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran dan audit kalimat tafsir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis ulang kalimat simpulan untuk Soal 13A–13B dengan redaksi frequentist yang baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas dari salah tafsir 'peluang μ'</li>
    <li>Mencantumkan taraf kepercayaan, n, dan satuan</li>
    <li>Satu kalimat padat siap masuk laporan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka selang yang tepat kehilangan nilainya bila disertai kalimat tafsir yang keliru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap kalimat kesimpulan dengan daftar periksa Bab 12E poin 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Soal 13B-2: 'Berdasarkan sampel acak n = 25, rata-rata populasi diperkirakan berada antara 11,47 dan 13,53 satuan dengan tingkat kepercayaan 95%.' Latihan: tulis kalimat serupa untuk Soal 13C-1 (batas bawah).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan komunikasi ilmiah tertulis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum latihan ukuran sampel Bab 14. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kata 'rata-rata populasi' sehingga pembaca mengira itu rentang individu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan ukuran contoh</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan ukuran sampel minimum untuk berbagai target presisi, taraf kepercayaan, iterasi t, serta penyesuaian populasi berhingga dan non-respons.</p>

  <details>
  <summary><h3>A. Paket soal n minimum dasar (z)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n = ⌈(z_{α/2}·σ/E)²⌉ untuk tiga kombinasi taraf kepercayaan dan margin galat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: σ=10, E=2, C=95%</li>
    <li>Soal 2: σ=10, E=2, C=99%</li>
    <li>Soal 3: σ=10, E=1, C=95%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan menegaskan secara langsung pola 4× lipat sampel saat margin galat dipangkas separuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai pecahan terlebih dahulu, lalu terapkan fungsi ceiling (bulatkan ke atas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal 1: (1,96×10/2)² = 96,04 → **97**. Soal 2: (2,5758×10/2)² = 165,87 → **166**. Soal 3: (1,96×10/1)² = 384,16 → **385** (nyaris 4× Soal 1!). Latihan: cek berapa ME aktual pada n = 96 vs. n = 97.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus satu rata-rata dengan σ diketahui/ditaksir.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji materi Bab 8A. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan 96,04 ke 96 karena menganggap pecahan 0,04 terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal memakai taksiran rentang R/4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan n minimum saat hanya rentang perkiraan minimum–maksimum yang diketahui peneliti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi awal σ ≈ (Maks − Min)/4</li>
    <li>Perhitungan n lalu uji kepekaan bila σ ternyata +20% lebih besar</li>
    <li>Rekomendasi angka aman untuk proposal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila data pilot belum ada, taksiran rentang menjadi titik awal yang praktis dan transparan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis asumsi σ = R/4 secara eksplisit di samping hasil n agar dapat ditinjau ulang kelak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tempuh kiriman diperkirakan 2–10 hari (R=8 → σ ≈ 2,0 hari). Untuk E=0,5 hari pada 95%: n = (1,96×2/0,5)² = 61,46 → 62 kiriman. Bila σ sebenarnya 2,4 hari (+20%): n = 88,5 → 89 kiriman. Latihan: susun estimasi untuk rentang harga Rp100–Rp300 ribu dan E = Rp10 ribu.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik perencanaan awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 8B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mengecek dampak kesalahan taksiran σ terhadap ukuran sampel.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal iterasi t untuk sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan dua langkah iterasi distribusi t ketika n_0 awal dari rumus z jatuh di bawah 30.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dengan n_0 dari z_{0,025} = 1,96</li>
    <li>Perbarui memakai t_{0,025, n_0−1}</li>
    <li>Berhenti saat nilai bulat stabil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi memastikan ukuran sampel kecil tetap memenuhi target E ketika σ harus ditaksir dari sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bulatkan setiap iterasi ke atas sebelum membaca derajat bebas iterasi berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s=6, E=3, C=95%: n_0 = (1,96×2)² = 15,37 → 16. Pakai t_{0,025;15} = 2,1314: n_1 = (4,2629)² = 18,17 → 19. Cek t_{0,025;18} = 2,1009: n_2 = (4,2018)² = 17,66 → 18. Pilih aman n = 19. Latihan: ulangi untuk s=3, E=1,5, C=90%.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sampel kecil target < 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8C secara penuh. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai n_0 = 16 langsung tanpa memperhitungkan ekor tebal t.</p>

  </details>

  <details>
  <summary><h3>D. Paket soal FPC dan tingkat respons survei</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan koreksi populasi berhingga N dengan faktor tingkat respons r% dalam satu soal survei nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung n_0 → koreksi FPC → bagi tingkat respons r</li>
    <li>Verifikasi akhir jumlah jawaban kembali ≥ n_FPC</li>
    <li>Catatan transparansi asumsi non-respons</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua penyesuaian ini bekerja berlawanan arah: FPC memperkecil n, sedangkan non-respons memperbesar undangan kirim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan FPC terlebih dahulu pada target responden sah, baru bagi dengan r untuk menghitung jumlah undangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target n_0 = 97 pada koperasi beranggota N = 300: n_FPC = 97/(1 + 96/300) = 73,48 → 74 responden sah. Bila tingkat respons diperkirakan 70%, kirim ⌈74/0,70⌉ = 106 kuesioner! Latihan: hitung undangan kirim jika respons turun ke 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi non-respons bersifat acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8D. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan operasi atau lupa membulatkan ke atas setelah membagi tingkat respons.</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan dan pemeriksaan efisiensi anggaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi seluruh hasil Bab 14A–14D beserta cek balik margin galat aktual dan kelayakan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi ME aktual ≤ E pada semua n final</li>
    <li>Perbandingan biaya n=97 vs. n=385</li>
    <li>Rekomendasi praktis saat dana terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rencana ukuran sampel harus lulus cek balik matematis sekaligus realistis terhadap anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika n optimal melampaui anggaran, diskusikan dua opsi: longgarkan E atau turunkan C dari 99% ke 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 14A-1, ME(97) = 1,96×10/√97 = 1,990 ≤ 2,00 (lulus). Jika dana hanya cukup untuk 50 sampel, maka E realistis yang tercapai pada 95% adalah 1,96×10/√50 = 2,77 (bukan 2,00). Latihan: hitung E realistis bila n dibatasi 80 sampel pada C = 99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kelayakan biaya satu parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita berat produk Bab 15. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong jumlah sampel demi anggaran sambil tetap menjanjikan margin galat lama yang sudah mustahil tercapai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita selang berat produk</h2></summary>

<p><strong>Catatan:</strong> Bab studi soal cerita ini menerapkan konstruksi selang-z, selang satu sisi, dan ukuran sampel pada pengendalian mutu pengisian kemasan 500 gram.</p>

  <details>
  <summary><h3>A. Membaca konteks spesifikasi dan data sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi parameter μ, spesifikasi label 500 g, simpangan baku mesin historis σ = 6 g, serta sampel acak n = 36.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi asumsi proses stabil dan sampel acak</li>
    <li>Catat target label μ_0 = 500 g</li>
    <li>Beda antara batas rata-rata produksi dan batas tiap kemasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah mutu pengisian membedakan apakah rata-rata proses melenceng (diuji dengan CI μ) dari sebaran tiap kemasan individu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan diketahui: n = 36, x̄ = 498,5 g, σ = 6,0 g, target μ_0 = 500,0 g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengisi kopi bekerja otomatis dengan σ historis = 6,0 g. Tim mutu menimbang n = 36 kantong acak dan memperoleh rata-rata x̄ = 498,5 g (kurang 1,5 g dari label). Pertanyaan: apakah ini hanya variasi acak atau indikasi mesin perlu dikalibrasi ulang? Latihan: hitung SE = 6/√36.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis pengendalian mutu dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap identifikasi Bab 11B. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan mesin rusak hanya karena x̄ = 498,5 < 500 tanpa menghitung margin galat.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun selang 95% dan 99% bagi rata-rata berat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung CI 95% dan CI 99% untuk memeriksa apakah nilai label 500 g masih berada di dalam rentang wajar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SE = 6/√36 = 1,0 g</li>
    <li>CI 95%: 498,5 ± 1,96 = [496,54; 500,46] g</li>
    <li>CI 99%: 498,5 ± 2,58 = [495,92; 501,08] g</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan nilai target 500 g di dalam CI 95% menandakan sampel belum memberi bukti kuat bahwa rata-rata proses berbeda dari 500 g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus x̄ ± z_{α/2}·(σ/√n) dan bandingkan posisi 500 g terhadap kedua batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE = 1,0 g. CI 95% = [496,54; 500,46] g (500 g masih masuk!). Pada taraf 90% (z=1,6449): [496,86; 500,14] g (500 g juga masih masuk!). Latihan: bagaimana kesimpulan jika n = 100 juga menghasilkan x̄ = 498,5 g? (SE=0,6, batas atas 95% = 499,68 < 500 → kalibrasi!).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengawasan mutu dasar tanpa peta kendali X̄-R (wilayah teknik industri).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4A dan Bab 10A dalam satu kasus nyata. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 95% kantong di gudang memiliki berat antara 496,54 dan 500,46 g.</p>

  </details>

  <details>
  <summary><h3>C. Menilai risiko hukum dengan batas kepercayaan bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung LCB 95% untuk memastikan kepatuhan rata-rata isi kemasan terhadap batas bawah regulasi 496 g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan satu sisi bawah karena risiko hukum ada di kekurangan isi</li>
    <li>LCB 95% = 498,5 − 1,6449(1,0) = 496,86 g</li>
    <li>Perbandingan terhadap ambang regulasi 496 g</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk inspeksi perlindungan konsumen, fokus tunggal pada batas bawah memastikan rata-rata bersih tidak jatuh di bawah ambang minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan z_{0,05} = 1,6449 (α penuh satu sisi) dan bandingkan LCB dengan batas regulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh LCB 95% = 496,86 g > 496,0 g (aman terhadap batas regulasi pada taraf 95%). Namun karena tepi bawahnya cukup dekat ke 496 g, pengawasan berkala tetap disarankan. Latihan: hitung ukuran sampel agar ME 95% menyusut menjadi ±0,5 g (n = 554).</p>

  <h4>Batas Cakupan</h4>
  <p>Inspeksi rata-rata proses; proporsi kantong di bawah batas minimum memerlukan sebaran individu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 9A dan Bab 8A. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai CI dua sisi untuk mengklaim perlindungan konsumen tanpa membedakan arah risiko.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan keputusan operasional dan jadwal sampel baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan rekomendasi berimbang bagi manajer produksi berdasarkan kedua temuan CI dan LCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan saat ini: belum ada bukti cukup untuk menghentikan lini</li>
    <li>Catatan kewaspadaan: pusat sampel 1,5 g di bawah target</li>
    <li>Rencana sampel lebih besar bila deviasi 1,5 g dianggap merugikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan mutu yang cerdas menyeimbangkan risiko salah kalibrasi (false alarm) terhadap risiko melewatkan kekurangan isi nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan ringkasan temuan 2 kalimat dan 1 rencana pemantauan lanjutan yang terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi: lini produksi terus berjalan namun jadwalkan pemeriksaan lanjutan n = 100 minggu depan untuk mempersempit ME menjadi ±1,18 g agar selisih kecil −1,5 g dapat dideteksi tegas. Latihan: hitung berapa ME pada n = 144 dengan σ = 6 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi manajerial kontekstual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung Bab 17 tentang keputusan mutu. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan 'mesin sempurna' hanya karena 500 g masih berada tipis di dalam batas atas CI 95%.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat laporan singkat audit mutu kemasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh angka audit (n, x̄, σ, SE, CI 95%, LCB 95%, keputusan) dalam tabel ringkas satu blok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan satuan gram dan tanggal inspeksi</li>
    <li>Pencatatan asumsi σ historis terverifikasi</li>
    <li>Simpan sebagai pembanding inspeksi bulan berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi rapi memungkinkan pelacakan tren pergeseran rata-rata proses dari waktu ke waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun 5 baris label–nilai padat disertai 1 baris rekomendasi tindakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsip: 'n=36 | x̄=498,50 g | σ=6,00 g | CI 95%=[496,54; 500,46] g | LCB 95%=496,86 g | Status: Pantau lanjutan n=100.' Latihan: tambahkan baris estimasi proporsi individu di bawah 488 g (z = −2).</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan mutu sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum pendalaman estimasi lebar Bab 16. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan sumber angka σ = 6 g sehingga audit berikutnya bingung apakah memakai z atau t.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir lebar selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih heuristik cepat untuk memperkirakan lebar selang kepercayaan serta menguji kewajaran angka margin galat sebelum maupun sesudah perhitungan rinci.</p>

  <details>
  <summary><h3>A. Aturan cepat CI 95% ≈ x̄ ± 2 · (s / √n)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pembulatan z ≈ 2 untuk menaksir margin galat 95% di luar kepala secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketepatan hampiran 2,0 vs. 1,96 (galat hanya +2%)</li>
    <li>Lebih dekat lagi ke t_{0,025, df} pada n ≈ 25–60</li>
    <li>Penggunaan saat rapat untuk cek cepat laporan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ukuran sampel sedang hingga besar (n ≥ 20), nilai kritis taraf 95% selalu berada di sekitar angka 2,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Akar n kira-kira → bagi s dengan √n → kalikan 2 untuk mendapat perkiraan cepat ME_95.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 25 (√n = 5) dan s = 10: taksiran cepat ME_95 ≈ 2 × (10/5) = 4,0 (eksak t: 2,0639 × 2 = 4,13; eksak z: 3,92). Latihan: taksir ME_95 secara cepat untuk n = 100, s = 15 (hasil ≈ 3,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya alat cek kewajaran cepat, bukan angka laporan akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah literasi numerik praktis di lapangan. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan ×2 pada sampel sangat kecil n = 4 (t eksak = 3,1824 → meremehkan lebar 37%).</p>

  </details>

  <details>
  <summary><h3>B. Menaksir s dari rentang untuk memperkirakan lebar selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan heuristik s ≈ R/4 dengan ME_95 ≈ 2s/√n menghasilkan rumus supercepat ME_95 ≈ R / (2√n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan: 2 × (R/4) / √n = R / (2√n)</li>
    <li>Kegunaan saat hanya Min, Maks, dan n yang diketahui</li>
    <li>Deteksi instan ME yang terlalu sempit atau mustahil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran hampir lonceng tanpa pencilan berat, lebar penuh selang kepercayaan 95% rata-rata kira-kira sebesar R / √n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi rentang R dengan √n untuk menaksir lebar total (U − L) secara kilat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel n = 16 dengan nilai berkisar 60–100 (R = 40): taksiran lebar penuh CI 95% ≈ 40/√16 = 10 (±5 di sekitar x̄). Bila sebuah laporan mengklaim ME hanya ±0,5, itu mencurigakan! Latihan: uji taksiran ini pada data n = 25, rentang 20–60.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku kasar untuk data hampir simetris tanpa nilai ekstrem jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 02 Bab 16A dengan Bab 16A buku ini. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus cepat R/(2√n) pada data berpencilan ekstrem.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali lebar selang yang tidak wajar atau mustahil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaudit laporan untuk mendeteksi selang kepercayaan terlalu sempit (indikasi lupa √n) atau terlalu lebar (indikasi pakai s²).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika ME ≈ 2s → kemungkinan besar lupa membagi √n</li>
    <li>Jika ME > R/2 → periksa apakah keliru memakai varians s²</li>
    <li>Jika L dan U tak simetris pada CI rata-rata → cek salah ketik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji proporsi antara ME dan rentang data R segera menangkap salah ketik faktor √n atau satuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ME yang dilaporkan terhadap s dan R: normalnya ME_95 berada jauh di bawah s (sebesar ≈ 2/√n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan menyebut n = 100, s = 5, tetapi CI 95% = [40; 60] (ME = 10!). Karena 10 = 2 × s (bukan 2×5/10 = 1,0), analis hampir pasti lupa membagi dengan √100. Latihan: diagnosis kesalahan jika n = 25, s = 4, dan CI 95% = [48,4; 51,6] (cek: tepat!).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kewajaran numerik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengawal ketelitian terhadap kesalahan Bab 12A. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka perangkat lunak mentah tanpa memeriksa rasio ME terhadap s.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir dampak menggabungkan dua sampel terhadap lebar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan penyempitan selang ketika dua batch sampel berukuran sama digabung menjadi satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan dua batch n sama → 2n → ME menyusut faktor 1/√2 ≈ 0,707 (−29,3%)</li>
    <li>Penggabungan 4 batch → ME menyusut separuh (−50%)</li>
    <li>Syarat kedua batch berasal dari populasi homogen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui rasio 0,707 membantu merencanakan apakah penambahan batch kedua sudah cukup mempersempit selang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan ME satu batch dengan 0,707 untuk menaksir ME gabungan dua batch setara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batch pertama (n=20) memberi ME = ±4,0. Jika ditambah Batch kedua (n=20) dengan kondisi proses sama, perkiraan ME gabungan ≈ 4,0 × 0,707 = ±2,83. Latihan: perkirakan ME jika ditambah 2 batch lagi (total 4 batch).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bila proses homogen tanpa pergeseran rata-rata antar-batch.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hukum 1/√n Bab 7A pada pengambilan data bertahap. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penggabungan dua batch yang rata-ratanya jauh berbeda tetap otomatis mengecilkan s.</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit cepat lima hasil selang kepercayaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kewajaran lima laporan selang kepercayaan hanya menggunakan taksiran kepala tanpa kalkulator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek simetri pusat x̄</li>
    <li>Cek aturan ME ≈ 2s/√n</li>
    <li>Tandai dugaan kesalahan (lupa √n, salah satuan, salah taraf)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan menaksir dengan cepat menumbuhkan naluri statistik yang kuat di situasi rapat nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 'Wajar' atau 'Cacat' beserta dugaan penyebab untuk masing-masing laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan: 'n=64, x̄=50, s=8, CI 95%=[42; 58]'. Taksiran: 2×8/8 = 2,0 → harusnya [48; 52], bukan [42; 58] (lupa √64!). Latihan: audit 'n=25, x̄=100, s=10, CI 95%=[96,1; 103,9]' (wajar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan audit cepat manual.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan kesiapan pembaca menghadapi laporan nyata Bab 17–18. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Terlalu terpaku pada 4 desimal tanpa melihat kesalahan orde besaran 10× lipat.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah lebar selang sesuai kebutuhan keputusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah lebar selang akhir sudah cukup sempit untuk menjawab pertanyaan bisnis secara tegas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang yang melintasi ambang target → hasil belum konklusif</li>
    <li>Selang seluruhnya di satu sisi ambang → bukti tegas</li>
    <li>Langkah jika selang masih terlalu lebar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan yang memadai diukur dari apakah selang mampu memisahkan wilayah 'menguntungkan' dari wilayah 'merugikan'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar ambang keputusan pada garis bilangan yang sama dengan [L, U] untuk menilai ketegasan bukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target efisiensi mesin = 80%. Bila CI 95% = [76%; 85%], bukti belum tegas karena mencakup nilai di bawah maupun di atas 80%. Bila CI = [82%; 86%], bukti sudah tegas melampaui target! Latihan: tentukan apakah CI [490; 510] tegas untuk ambang 500.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar langsung keputusan mutu Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum aplikasi industri Bab 17. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan target tercapai hanya karena titik tengah x̄ sudah sedikit melampaui ambang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Selang dan keputusan mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan tiga kategori keputusan berbasis posisi selang kepercayaan terhadap spesifikasi mutu: Terima, Tolak, dan Tunda/Perlu Data Tambahan.</p>

  <details>
  <summary><h3>A. Peta tiga zona keputusan terhadap ambang batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi posisi selang kepercayaan [L, U] terhadap standar target T menjadi tiga wilayah keputusan objektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona Terima: seluruh CI di wilayah aman</li>
    <li>Zona Tolak: seluruh CI di wilayah gagal</li>
    <li>Zona Abu-abu: target T berada di dalam CI (perlu sampel tambahan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan tiga zona memaksa pengambil keputusan mengakui ketidakpastian alih-alih membuat keputusan tergesa-gesa di zona abu-abu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua ujung L dan U terhadap batas target T: aman jika L > T (untuk syarat minimum) atau U < T (untuk syarat maksimum).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Syarat minimum kekuatan kawat T = 100 N: Pemasok A [104; 112] N → Terima; Pemasok B [88; 96] N → Tolak; Pemasok C [97; 105] N → Tunda (tambah sampel!). Latihan: klasifikasikan tiga pemasok lain untuk syarat maksimum cacat T = 2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Kerangka keputusan deskriptif–inferensial tanpa analisis kurva operasi penerimaan (OC curve).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan Bab 16F ke standar keputusan industri. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan Pemasok C (x̄ = 101 N) seolah sama amannya dengan Pemasok A hanya karena keduanya rata-rata > 100 N.</p>

  </details>

  <details>
  <summary><h3>B. Mengaitkan risiko keputusan dengan taraf 90%, 95%, 99%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan pilihan taraf kepercayaan pada aturan tiga zona sesuai tingkat risiko kegagalan produk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Produk kritis keselamatan → gunakan CI 99% (zona abu-abu lebih lebar)</li>
    <li>Produk konsumen umum → gunakan CI 95%</li>
    <li>Prototipe internal → gunakan CI 90%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memperbesar taraf kepercayaan memperlebar zona hati-hati sehingga membutuhkan bukti lebih kuat sebelum sebuah produk dinyatakan lolos.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan taraf C dan ambang T sebelum pengujian dimulai agar keputusan bebas bias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada komponen rem kendaraan, batas bawah kepercayaan 99% lebih tepat dipakai agar risiko menerima batch rapuh ditekan hingga ≤ 1%. Latihan: jelaskan konsekuensi menaikkan C terhadap kemungkinan jatuh di zona abu-abu.</p>

  <h4>Batas Cakupan</h4>
  <p>Kebijakan risiko mutu kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip Bab 6C ke pengendalian mutu nyata. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan taraf kepercayaan secara diam-diam dari 99% ke 90% agar batch yang berada di zona abu-abu tampak 'lolos'.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur biaya salah keputusan vs. biaya sampel tambahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya menambah sampel saat berada di zona abu-abu terhadap potensi kerugian mengirim produk cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerugian garansi/penarikan produk jauh melampaui biaya uji laboratorium</li>
    <li>Contoh perbandingan biaya uji 20 unit tambahan</li>
    <li>Keputusan rasional untuk keluar dari zona abu-abu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika hasil berada di zona abu-abu, informasi tambahan memiliki nilai ekonomi tinggi bila mencegah kesalahan keputusan mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya sampel tambahan n_tambahan dan bandingkan terhadap risiko kerugian batch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu batch obat bernilai Rp500 juta berada di zona abu-abu setelah n = 10 uji. Menguji 20 sampel tambahan seharga Rp4 juta (< 1% nilai batch) jauh lebih bijak daripada menebak Terima atau Tolak. Latihan: tentukan keputusan terbaik untuk batch baut murah.</p>

  <h4>Batas Cakupan</h4>
  <p>Penalaran biaya–manfaat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perencanaan ukuran sampel Bab 8E ke keputusan bisnis. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menolak atau menerima batch bernilai besar di zona abu-abu tanpa mempertimbangkan biaya uji lanjutan.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan batas mutu rata-rata vs. toleransi unit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan ulang bahwa selang kepercayaan μ hanya menjamin rata-rata batch, bukan setiap unit individual di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata lolos (CI > T) masih bisa memiliki unit cacat bila σ besar</li>
    <li>Kewajiban memeriksa distribusi individu (Buku 02–03)</li>
    <li>Solusi menurunkan variabilitas proses s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi pelanggan berlaku bagi setiap produk yang diterima pelanggan, sehingga pemantauan rata-rata wajib diiringi pemantauan simpangan baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan s (dan min/maks sampel) di samping CI rata-rata dalam laporan mutu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Panjang baut harus 50 ± 1 mm. Batch dengan CI rata-rata [49,9; 50,1] mm tampak ideal, namun bila s = 2,0 mm, sekitar 62% baut individual justru gagal lolos spesifikasi! Latihan: hitung persen baut gagal bila s = 0,5 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembedaan konseptual; interval toleransi statistik berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kembali pelajaran penting Bab 3B pada konteks pabrik. Sumber: Montgomery &amp; Runger (2018, Bab 8); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mensertifikasi seluruh unit bebas cacat hanya berdasarkan sempitnya selang kepercayaan rata-rata.</p>

  </details>

  <details>
  <summary><h3>E. Contoh ringkas memo keputusan mutu tiga pemasok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun memo keputusan mutu satu paragraf yang jelas, objektif, dan siap dieksekusi tim pengadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel status 3 pemasok (Terima/Tolak/Tunda)</li>
    <li>Saran aksi konkret untuk pemasok zona abu-abu</li>
    <li>Lampiran ringkasan parameter uji (n, x̄, s, C)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memo keputusan ringkas mengikat bukti statistik dengan tindakan operasional tanpa jargon berlebihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan tiga elemen: putusan tegas, bukti selang kepercayaan, dan syarat tindak lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 'Pemasok A diterima (CI 95% [104; 112] N > 100 N); Pemasok B ditolak ([88; 96] N < 100 N); Pemasok C ditunda menunggu uji tambahan 20 sampel ([97; 105] N melintasi 100 N).' Latihan: tambahkan satu kalimat catatan sebaran individu.</p>

  <h4>Batas Cakupan</h4>
  <p>Templat komunikasi industri tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi transisi mulus ke kajian kasus penutup Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka selang tanpa mencantumkan putusan tegas apa yang harus dilakukan tim pengadaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus selang konsumsi listrik rumah</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alur kerja Buku 12 secara utuh pada sampel acak n = 25 rumah tangga untuk menduga rata-rata konsumsi listrik bulanan (kWh) tanpa mengetahui σ populasi.</p>

  <details>
  <summary><h3>A. Membaca konteks survei dan memeriksa asumsi data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rancangan sampel acak n = 25 rumah tangga, satuan kWh/bulan, ketiadaan nilai ekstrem ekstrem, serta pemilihan distribusi t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter target: μ = rata-rata konsumsi listrik per rumah (kWh/bulan)</li>
    <li>Asumsi: SRS, σ tidak diketahui → gunakan distribusi t (df = 24)</li>
    <li>Cek awal tidak ada pencilan ekstrem merusak normalitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh kesimpulan kajian kasus berdiri di atas validitas sampel acak dan ketiadaan pencatatan keliru (misal meteran rusak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun profil awal: n = 25, df = 24, x̄ = 342,0 kWh, s = 48,0 kWh, tidak ada pencilan parah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan utilitas lokal mengambil sampel acak n = 25 rumah pada blok hunian menengah: rata-rata 342,0 kWh/bulan, simpangan baku 48,0 kWh/bulan. Inspeksi boxplot menunjukkan bentuk hampir simetris di rentang 245–435 kWh tanpa pencilan. Latihan: cek rasio R/4 = 190/4 = 47,5 vs. s = 48,0 (sangat wajar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset sintetis realistis skala lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap awal Bab 5C dan Bab 11B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan distribusi z dengan dalih n = 25 sudah mendekati 30.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung selang-t 90%, 95%, dan 99% lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku SE, nilai kritis t_{df=24}, ME, dan ketiga selang kepercayaan dua sisi secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SE = 48 / √25 = 9,60 kWh</li>
    <li>Taraf 95%: t_{0,025;24} = 2,0639 → ME = 19,81 kWh</li>
    <li>Perbandingan pelebaran dari 90% hingga 99%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan tiga taraf berdampingan memudahkan diskusi keseimbangan risiko dan presisi bersama pemangku kepentingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan SE = 9,60 kWh untuk ketiga taraf lalu kalikan masing-masing nilai kritis t_{α/2; 24}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan df = 24 dan SE = 9,60: (a) 90% (t=1,7109): [325,58; 358,42] kWh; (b) 95% (t=2,0639): [322,19; 361,81] kWh; (c) 99% (t=2,7969): [315,15; 368,85] kWh. Latihan: hitung UCB satu sisi 95% (pakai t_{0,05;24} = 1,7109).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi selang satu rata-rata dengan σ tak diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5A, Bab 6A, dan Bab 9B. Sumber: Walpole et al. (2012, Bab 9); Montgomery &amp; Runger (2018, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui nilai kritis t saat berpindah dari taraf 95% ke 99%.</p>

  </details>

  <details>
  <summary><h3>C. Menguji klaim kapasitas dan merencanakan sampel baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan dualitas CI untuk menguji klaim μ = 360 kWh serta menghitung n baru guna mencapai ME = ±10 kWh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dualitas uji H_0: μ = 360 kWh terhadap CI 95% [322,19; 361,81]</li>
    <li>Kebutuhan sampel baru untuk target E = 10 kWh pada 95%</li>
    <li>Estimasi total beban untuk 1.000 rumah di kawasan tersebut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan 95% dapat langsung dipakai baik untuk menguji klaim target maupun memprediksi batas beban agregat 1.000 rumah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua batas CI dengan 1.000 rumah untuk memperoleh estimasi selang total beban kawasan (MWh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 360 kWh masih di dalam CI 95% [322,19; 361,81], klaim μ = 360 belum ditolak pada α = 0,05. Untuk 1.000 rumah, total beban diperkirakan [322,2; 361,8] MWh/bulan. Untuk memangkas ME menjadi ±10 kWh (dengan s≈48): n = ⌈(1,96×48/10)²⌉ = ⌈88,51⌉ = **89** rumah (atau 92 dengan koreksi t). Latihan: hitung n untuk E = ±15 kWh.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sementara s stabil mendekati 48 kWh.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 8A, Bab 8C, dan Bab 10A dalam satu kasus nyata. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 6); Walpole et al. (2012, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan batas atas saja tanpa menunjukkan rentang beban minimum bagi perencanaan pasokan listrik.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan eksekutif satu halaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai ringkasan singkat berisi tujuan, tabel tiga taraf, tafsir akurat, dan rekomendasi rencana sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalimat pembuka langsung menyebut CI 95% dan satuannya</li>
    <li>Tafsiran frequentist baku tanpa salah sebut 'peluang μ'</li>
    <li>Rekomendasi konkret menambah menjadi 90 rumah bila butuh ME ±10 kWh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan eksekutif padat menyajikan angka penting beserta keterbatasan asumsi secara transparan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 1 paragraf ringkasan diikuti 1 tabel 3 baris taraf kepercayaan dan 1 butir rencana aksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pembuka: 'Berdasarkan sampel acak 25 rumah, rata-rata konsumsi listrik bulanan kawasan diperkirakan antara 322,19 dan 361,81 kWh (kepercayaan 95%, s = 48 kWh). Untuk mencapai ketepatan ±10 kWh dalam perencanaan gardu, survei perlu diperluas menjadi minimal 89–92 rumah.' Latihan: tambahkan catatan kaki asumsi SRS.</p>

  <h4>Batas Cakupan</h4>
  <p>Format laporan naratif dan tabel ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan standar komunikasi Bab 2E dan Bab 17E. Sumber: Montgomery &amp; Runger (2018, Bab 8); Moore, McCabe, &amp; Craig (2021, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa '95% rumah tangga mengonsumsi antara 322 dan 362 kWh'.</p>

  </details>

  <details>
  <summary><h3>E. Arsip verifikasi dan jembatan menuju Buku 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan cek balik seluruh angka Bab 18 dan menghubungkan ke perluasan multi-parameter Buku 13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi titik tengah seluruh 3 selang tepat = 342,00</li>
    <li>Verifikasi semua cek daftar periksa Bab 12E lolos</li>
    <li>Pengantar ke proporsi, selisih dua rata-rata, dan varians di Buku 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi akhir menjaga ketertelusuran data sebelum tim beralih ke analisis perbandingan dua kawasan di Buku 13.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek (L+U)/2 = 342,00 dan (U−L)/2 = t·9,60 untuk ketiga baris taraf kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi 95%: (322,19 + 361,81)/2 = 342,00 (tepat!), ME = 19,81 = 2,0639 × 9,60 (tepat!). Status: selesai dan siap diperluas ke perbandingan dua kawasan maupun proporsi rumah tangga hemat energi pada Buku 13. Latihan: simpan prosedur 5 subbab ini sebagai templat studi survei.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 12 langsung ke pembuka Buku 13. Sumber: Walpole et al. (2012, Bab 9); Casella &amp; Berger (2002, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi titik tengah dan konvensi derajat bebas sebelum mengarsipkan laporan.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (Edisi ke-2). Pacific Grove, CA: Duxbury.</li>
<li>Montgomery, D. C., &amp; Runger, G. C. (2018). <em>Applied Statistics and Probability for Engineers</em> (Edisi ke-7). Hoboken, NJ: Wiley.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2012). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Boston: Pearson.</li>
</ul>
