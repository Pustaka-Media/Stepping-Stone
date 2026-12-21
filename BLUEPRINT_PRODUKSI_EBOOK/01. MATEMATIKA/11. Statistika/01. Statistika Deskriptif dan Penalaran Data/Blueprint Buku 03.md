<h1>Analisis Data Eksploratif dan Visualisasi Data</h1>

<p>Cetak biru ini merancang buku <strong>Analisis Data Eksploratif dan Visualisasi Data</strong> (Buku 03, Cabang 11. Statistika, Rumpun 01. Statistika Deskriptif dan Penalaran Data). Buku ini menyajikan alur lengkap analisis data eksploratif (EDA) menurut paradigma Tukey: inspeksi pola sebelum pengujian, histogram dan bentuk sebaran, boxplot lima angka, perbandingan beberapa kelompok, diagram sebar dan empat atribut hubungan bivariat, aturan deteksi pencilan (1,5·IQR, 3·IQR, skor-z) beserta investigasinya, diagram batang bertumpuk/bersebelahan, transformasi tampilan (logaritma, akar kuadrat, laju per kapita), perancangan papan ringkas data, kesalahan umum eksplorasi, latihan terpadu, serta kajian kasus penjualan bulanan.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Dasar pengumpulan data dan tabel awal berada pada Buku 01; ukuran pemusatan dan penyebaran numerik dirinci pada Buku 02; pengujian hipotesis dan model regresi berada pada Rumpun 04 dan Rumpun 05; visualisasi berbasis kode pemrograman interaktif berada pada bidang Ilmu Komputer.</p>

<h2>Daftar Bab Buku 03</h2>
<ol>
<li>Bab 1: Gagasan eksplorasi data (6 subbab)</li>
<li>Bab 2: Histogram dan bentuk sebaran (5 subbab)</li>
<li>Bab 3: Boxplot dan lima angka penting (5 subbab)</li>
<li>Bab 4: Membandingkan beberapa kelompok (6 subbab)</li>
<li>Bab 5: Diagram sebar untuk dua peubah (5 subbab)</li>
<li>Bab 6: Pola hubungan pada diagram sebar (5 subbab)</li>
<li>Bab 7: Deteksi pencilan dengan aturan (6 subbab)</li>
<li>Bab 8: Memeriksa pencilan yang berarti (5 subbab)</li>
<li>Bab 9: Diagram batang bertumpuk dan bersebelahan (5 subbab)</li>
<li>Bab 10: Transformasi tampilan data (6 subbab)</li>
<li>Bab 11: Menyusun papan ringkas data (5 subbab)</li>
<li>Bab 12: Kesalahan umum eksplorasi (5 subbab)</li>
<li>Bab 13: Latihan membaca histogram (6 subbab)</li>
<li>Bab 14: Latihan boxplot (5 subbab)</li>
<li>Bab 15: Soal cerita pemeriksaan hasil panen (5 subbab)</li>
<li>Bab 16: Menaksir bentuk sebaran (6 subbab)</li>
<li>Bab 17: Tabel pola dan maknanya (5 subbab)</li>
<li>Bab 18: Kajian kasus eksplorasi data penjualan bulanan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan eksplorasi data</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan filosofi Analisis Data Eksploratif (EDA) menurut John W. Tukey: memeriksa bentuk, pola, anomali, dan konteks data secara visual sebelum melompat ke perhitungan ringkas atau uji inferensi formal.</p>

  <details>
  <summary><h3>A. Mengenali pola sebelum menguji hipotesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan eksplorasi data (menemukan struktur dan pertanyaan) dari analisis konfirmatori (menguji hipotesis yang sudah ditetapkan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat fokus EDA: lokasi, sebaran, bentuk, dan pencilan</li>
    <li>Mengapa grafik selalu didahulukan sebelum ringkasan satu angka</li>
    <li>Bahaya melompat ke uji statistik saat pola data belum dilihat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis Data Eksploratif (EDA) adalah pendekatan pemeriksaan data melalui ringkasan sederhana dan grafik agar struktur tersembunyi, kemencengan, kelompok terpisah, maupun pencilan terlihat jelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja 4 tahap: (1) cek jenis peubah; (2) gambar grafik distribusi tunggal; (3) periksa anomali dan celah; (4) lanjutkan ke grafik hubungan dua peubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kuartet Anscombe menunjukkan empat himpunan data (n=11) dengan x̄=9, ȳ=7,5, dan korelasi r=0,816 yang identik, tetapi grafiknya sangat berbeda: linear, lengkung kuadratik, pencilan vertikal, dan satu titik pengungkit tunggal. Latihan: sebutkan minimal dua hal yang tidak tampak dari tabel rata-rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian hipotesis atau nilai-p (Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ukuran numerik Buku 02 ke inspeksi visual menyeluruh. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung rata-rata atau korelasi tanpa pernah menggambar sebaran data mentah.</p>

  </details>

  <details>
  <summary><h3>B. Memilih grafik sesuai jenis dan jumlah peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan pasangan grafik yang tepat untuk satu atau dua peubah kategorik maupun numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu numerik: histogram, boxplot, dotplot</li>
    <li>Satu kategorik: diagram batang (frekuensi/proporsi)</li>
    <li>Dua numerik: diagram sebar; satu kategorik + satu numerik: boxplot berdampingan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecocokan antara skala peubah dan jenis grafik menentukan apakah pembaca dapat menangkap pola dengan cepat dan akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan peran dan jenis tiap peubah (kategorik vs. numerik) terlebih dahulu sebelum memilih geometri grafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data nilai ujian (numerik) di 3 kelas (kategorik), grafik terbaik adalah boxplot berdampingan, bukan diagram lingkaran atau grafik garis berurutan. Latihan: tentukan grafik tepat untuk (a) distribusi harga rumah, (b) hubungan jam belajar dan nilai, (c) pangsa pasar 4 merek.</p>

  <h4>Batas Cakupan</h4>
  <p>Grafik interaktif berbasis kode Python/R berada pada bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta navigasi untuk Bab 2 hingga Bab 9. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan grafik garis untuk menghubungkan kategori yang tidak memiliki urutan waktu atau skala.</p>

  </details>

  <details>
  <summary><h3>C. Membaca konteks, satuan, dan sumber data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan audit visual awal terhadap judul, label sumbu, satuan ukur, ukuran sampel n, dan periode pengumpulan data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar elemen wajib sebuah grafik informatif</li>
    <li>Mengapa grafik tanpa n dan satuan tidak layak ditafsirkan</li>
    <li>Memeriksa apakah ada nilai hilang (missing value) yang tersembunyi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik yang sah secara statistik harus bersifat mandiri (self-contained): pembaca mampu memahami siapa subjeknya, berapa n, dan apa satuannya tanpa menebak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca secara berurutan: judul → sumbu mendatar → sumbu tegak (apakah mulai dari 0?) → legenda → catatan kaki sumber dan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grafik batang berjudul 'Penjualan Naik Tajam' tanpa satuan (unit atau juta rupiah) dan dengan sumbu tegak dimulai dari 95 hingga 100 membuat kenaikan 3% tampak seperti naik tiga kali lipat. Latihan: periksa 4 elemen wajib pada satu grafik berita.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada literasi pembacaan grafik statis.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir sumbu yang diperdalam pada Bab 12B. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membaca bentuk puncak grafik tanpa mengecek label sumbu dan skalanya.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun dugaan awal (hipotesis kerja) dari pola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan pertanyaan lanjutan yang terukur berdasarkan pola yang tampak pada grafik eksploratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan deskripsi objektif pola dari klaim sebab-akibat</li>
    <li>Menulis dugaan yang bisa diuji dengan data tambahan</li>
    <li>Menghindari over-interpreting pada sampel sangat kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temuan eksploratif menghasilkan dugaan kerja (working hypothesis), bukan pembuktian kausal final.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format dua kalimat: 'Terlihat pola [deskripsi objektif]; perlu diperiksa lebih lanjut apakah [dugaan terukur] pada sampel baru.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diagram sebar menunjukkan waktu pengiriman meningkat tajam pada pesanan berat > 15 kg. Dugaan kerja: kemungkinan ada perubahan armada kurir untuk paket > 15 kg. Latihan: rumuskan satu dugaan kerja dari histogram dua puncak (bimodal).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain eksperimen pembuktian kausal dibahas pada Rumpun 01 Buku 01 dan Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar interpretasi tabel pola Bab 17. Sumber: Tukey (1977, Bab 1–2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah pengamatan kebetulan pada n = 8 menjadi kesimpulan sebab-akibat umum.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat inspeksi visual lima langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rutinitas 5 langkah (Bentuk, Pusat, Sebaran, Pencilan, Konteks) pada ringkasan data kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penilaian simetris vs. menceng vs. dua puncak</li>
    <li>Estimasi lokasi khas dan rentang kasar</li>
    <li>Tanda tanya kontekstual atas titik terpencil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rutinitas 5 langkah memastikan tidak ada fitur utama sebaran yang terlewat saat memindai grafik pertama kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 5 baris singkat berlabel: Bentuk, Pusat, Sebaran, Pencilan, dan Pertanyaan Lanjutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebaran waktu tempuh 25 pekerja: simetris antara 15–35 menit dengan pusat ≈ 25 menit, ditambah 1 pekerja menempuh 75 menit. Pertanyaan: apakah pekerja itu tinggal di luar kota atau salah catat jam berangkat? Latihan: lakukan 5 langkah pada data berat 20 paket.</p>

  <h4>Batas Cakupan</h4>
  <p>Penaksiran visual awal tanpa perhitungan uji normalitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pola pikir untuk latihan histogram Bab 13 dan boxplot Bab 14. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Tukey (1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyebut 'grafiknya tinggi di tengah' tanpa menaksir pusat, lebar, atau anomali.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran pola terhadap domain masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah pola yang terlihat secara visual masuk akal secara fisik, ekonomi, atau ilmiah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola batas nol alami (umur, pendapatan, waktu tunggu)</li>
    <li>Efek pembulatan angka (digit heaping) pada survei</li>
    <li>Deteksi batas buatan seperti nilai maksimum ujian 100</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas domain alami maupun instrumen sering membentuk penumpukan batang di tepi kiri atau tepi kanan grafik (efek lantai/langit-langit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan sebelum menafsirkan: adakah nilai yang secara logis tidak mungkin (negatif) atau dibatasi batas atas instrumen?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei umur responden menunjukkan batang melonjak tepat di angka 30, 35, 40, dan 45 (digit heaping akibat pembulatan perkiraan). Nilai ujian sulit sering menumpuk di 100 karena batas atas skor (ceiling effect). Latihan: sebutkan satu fenomena dengan batas lantai nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Inspeksi logis tingkat deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pemahaman bentuk sebaran pada Bab 2 dan Bab 16. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan lonjakan pada kelipatan angka 5 sebagai fenomena populasi nyata padahal hanya efek pembulatan responden.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Histogram dan bentuk sebaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara membangun dan membaca histogram, membedakan sebaran simetris, menceng, dan berekor panjang, serta mengatur lebar kelas (bin width) tanpa mendistorsi pola.</p>

  <details>
  <summary><h3>A. Sebaran simetris, unimodal, dan berbentuk lonceng</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri visual sebaran simetris unimodal serta membedakannya dari sebaran seragam (datar) dan bimodal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan cermin kiri dan kanan terhadap puncak tengah</li>
    <li>Perbandingan simetris lonceng vs. simetris datar (seragam)</li>
    <li>Kecocokan x̄ ≈ Me ≈ Mo pada grafik simetris unimodal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Histogram membagi rentang numerik menjadi kelas bersebelahan tanpa celah, dengan tinggi batang menyatakan frekuensi, frekuensi relatif, atau kerapatan (densitas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kelas seragam lebar p, tinggi batang sebanding dengan f_j. Jika lebar kelas berbeda, wajib memakai skala kerapatan f_j / (N·p) agar luas batang mencerminkan proporsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data tinggi badan 100 mahasiswa berkisar 150–185 cm dengan puncak tunggal di 165–170 cm dan ekor kiri-kanan seimbang (simetris unimodal). Pada kelas 5 cm: frekuensi [4, 10, 22, 28, 22, 10, 4], N=100. Latihan: sketsakan histogram datar (seragam) untuk 60 lemparan dadu adil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi densitas kernel kontinu (KDE).</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan tabel frekuensi Buku 01–02 ke representasi luas visual. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tinggi frekuensi mentah ketika lebar kelas histogram tidak seragam sehingga kelas lebar tampak membesar semu.</p>

  </details>

  <details>
  <summary><h3>B. Sebaran menceng kanan dan menceng kiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan arah kemencengan histogram berdasarkan arah memanjangnya ekor data, bukan lokasi puncaknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menceng kanan (positif): ekor panjang ke nilai besar</li>
    <li>Menceng kiri (negatif): ekor panjang ke nilai kecil</li>
    <li>Contoh alami: gaji (menceng kanan), umur pensiun (menceng kiri)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah kemencengan (skewness) selalu dinamai mengikuti arah ekor yang tipis dan memanjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jarak puncak ke nilai maksimum vs. ke nilai minimum, serta cek tanda selisih x̄ − Me (positif → menceng kanan, negatif → menceng kiri).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu tunggu (menit) dengan kelas 0–4 (f=18), 5–9 (f=14), 10–14 (f=6), 15–19 (f=3), 20–24 (f=2), 25–29 (f=1) memiliki ekor memanjang ke kanan (menceng kanan). Latihan: berikan satu contoh variabel akademik yang cenderung menceng kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis visual kualitatif; koefisien kemencengan momen ketiga (g_1) hanya disebut sekilas bila perlu.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan aturan urutan Mo lebih kecil dari Me dan x̄ di Buku 02 Bab 1D. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menamai sebaran yang bertumpuk di kiri dan berekor ke kanan sebagai 'menceng kiri' karena melihat lokasi puncaknya.</p>

  </details>

  <details>
  <summary><h3>C. Sebaran berekor panjang dan multi-puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sebaran berekor tebal/panjang (heavy-tailed) dari kemencengan biasa serta mengidentifikasi celah kosong antar-puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekor panjang akibat kejadian ekstrem jarang</li>
    <li>Arti celah kosong (gap) di antara dua gugus batang</li>
    <li>Rekomendasi memisahkan subpopulasi pada histogram bimodal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran berekor panjang memiliki lebih banyak pengamatan jauh dari pusat dibanding lonceng Normal. Dua puncak terpisah mengindikasikan campuran dua kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati dua hal: (1) apakah ada batang kecil terisolasi jauh di ujung sumbu? (2) Apakah ada beberapa kelas berfrekuensi nol memisahkan dua bukit?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ukuran file unduhan server didominasi dokumen < 2 MB (85%), tetapi memiliki ekor tipis hingga 500 MB (file video). Rata-rata akan melambung jauh melampaui mayoritas pengguna. Latihan: usulkan variabel pembeda bila histogram nilai ujian memiliki dua puncak di 55 dan 85.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan distribusi Pareto atau campuran parametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemilihan transformasi logaritma pada Bab 10. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan celah kosong antar-kelompok dan tetap melaporkan satu rata-rata gabungan.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh lebar kelas (bin width) dan aturan Sturges</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana kelas terlalu sempit memunculkan derau bergerigi sedangkan kelas terlalu lebar menyembunyikan puncak penting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis Sturges: k ≈ 1 + 3,322·log₁₀(n)</li>
    <li>Aturan akar kuadrat: k ≈ √n</li>
    <li>Sensitivitas visual terhadap perubahan lebar kelas p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan jumlah kelas k menyeimbangkan detail (varians rendah) dan kehalusan pola utama (bias rendah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panduan awal k ≈ ⌈1 + 3,322·log₁₀(n)⌉ atau k ≈ ⌈√n⌉, lalu uji satu variasi sedikit lebih sempit dan satu sedikit lebih lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 50: aturan Sturges memberi k ≈ 1 + 3,322(1,699) = 6,64 → 7 kelas; aturan √n memberi 7,07 → 7 kelas. Pada rentang data R = 42, lebar kelas yang rapi adalah p = 6 atau 7 (bukan p = 1 yang membuat histogram bergerigi atau p = 25 yang hanya berisi 2 batang). Latihan: hitung saran k untuk n = 100 dan n = 200.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan rumus Freedman–Diaconis berbasis estimasi asimtotik galat kuadrat terintegrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kepekaan modus berkelompok Buku 02 Bab 5D ke visualisasi. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat satu setting lebar kelas bawaan perangkat lunak lalu menyimpulkan tidak ada pola bimodal.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa konsistensi histogram dengan tabel frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi total luas/frekuensi batang serta kesesuaian batas kelas agar histogram tidak menyesatkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek Σf_j = n dan Σ(frekuensi relatif) = 100%</li>
    <li>Pastikan tidak ada batang melompati sumbu yang tidak kontinu</li>
    <li>Bandingkan lokasi puncak dengan tabel kelas modus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Histogram yang akurat merepresentasikan seluruh n pengamatan tepat satu kali tanpa celah skala di sumbu mendatar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan tinggi seluruh batang frekuensi dan cocokkan dengan n yang tertulis di judul grafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tabel frekuensi N = 40 menghasilkan tinggi batang [4, 8, 14, 10, 4], jumlah 4+8+14+10+4 = 40 (konsisten). Apabila ada batang yang dihilangkan karena nilai ekstremnya jauh, grafik menjadi bias dan melanggar aturan skala kontinu. Latihan: cek histogram yang memakai skala densitas apakah total luas batangnya = 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit grafik dua dimensi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan latihan histogram Bab 13. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong rentang sumbu mendatar sehingga batang kecil di ekor ekstrem terbuang tanpa keterangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Boxplot dan lima angka penting</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konstruksi, anatomi, dan interpretasi diagram kotak-garis (boxplot) Tukey berbasis lima angka penting serta deteksi visual pencilan.</p>

  <details>
  <summary><h3>A. Anatomi boxplot Tukey: kotak, garis median, dan kumis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar dan membaca lima komponen utama boxplot: Q_1, Median, Q_3, batas kumis (whisker), dan titik pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar/panjang kotak = IQR (paruh tengah 50% data)</li>
    <li>Garis di dalam kotak menandai median Q_2</li>
    <li>Kumis memanjang hingga data terjauh di dalam pagar 1,5·IQR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boxplot menampilkan ringkasan lima angka secara ringkas: kotak membentang dari Q_1 ke Q_3, garis tengah adalah Me, kumis berakhir pada pengamatan nyata terakhir di dalam [Q_1 − 1,5·IQR, Q_3 + 1,5·IQR], dan titik di luarnya digambar terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung Q_1, Me, Q_3, IQR; (2) hitung pagar bawah dan atas; (3) tentukan ujung kumis dari DATA NYATA di dalam pagar (bukan nilai pagarnya!); (4) tandai titik di luar pagar sebagai simbol terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data terurut (n=9): [10, 12, 13, 14, 15, 16, 17, 19, 32]. Di sini Q_1=12,5, Me=15, Q_3=18, IQR=5,5. Pagar atas = 18 + 1,5(5,5) = 26,25. Ujung kumis atas berhenti pada data nyata 19 (bukan 26,25!), dan titik 32 digambar sebagai pencilan. Latihan: gambar boxplot untuk [4, 6, 6, 8, 10, 12, 16, 24].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada boxplot klasik Tukey; variasi violin plot hanya disebut sebagai perbandingan konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan ringkasan lima angka Buku 02 Bab 6E ke bentuk grafis. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar ujung kumis tepat di nilai pagar 1,5·IQR padahal tidak ada pengamatan di angka tersebut.</p>

  </details>

  <details>
  <summary><h3>B. Membaca kemencengan dari panjang kotak dan kumis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai simetri dan arah kemencengan sebaran melalui letak garis median di dalam kotak serta perbandingan panjang dua kumis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetris: median di tengah kotak dan dua kumis seimbang</li>
    <li>Menceng kanan: jarak Q_3 − Me > Me − Q_1 dan kumis atas lebih panjang</li>
    <li>Menceng kiri: jarak Me − Q_1 > Q_3 − Me dan kumis bawah lebih panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boxplot merangkum arah ekor tanpa bergantung pada pemilihan lebar bin seperti histogram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua rasio visual: (Me − Q_1) vs. (Q_3 − Me), lalu panjang kumis bawah vs. kumis atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Q_1 = 20, Me = 24, Q_3 = 38, kumis bawah = 16 (panjang 4), kumis atas = 58 (panjang 20): paruh atas kotak (14) jauh lebih lebar dari paruh bawah (4) dan kumis atas 5 kali lebih panjang → menceng kanan tegas. Latihan: deskripsikan bentuk boxplot dengan Min=10, Q_1=40, Me=55, Q_3=60, Maks=63.</p>

  <h4>Batas Cakupan</h4>
  <p>Boxplot tidak dapat memperlihatkan sebaran bimodal secara jelas (keterbatasan utama).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap wajib pembacaan histogram Bab 2. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan boxplot tunggal saja untuk menyimpulkan bahwa sebaran hanya memiliki satu puncak.</p>

  </details>

  <details>
  <summary><h3>C. Keterbatasan boxplot terhadap data bimodal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dua sebaran yang sangat berbeda (misal unimodal datar vs. bimodal U) dapat menghasilkan boxplot identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Boxplot menyembunyikan celah kosong di dalam rentang [Q_1, Q_3]</li>
    <li>Contoh dua himpunan data dengan lima angka sama tetapi bentuk beda</li>
    <li>Alasan memadukan histogram/dotplot bersama boxplot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena boxplot hanya menggunakan 5 titik kuartil dan ekstrem, informasi densitas lokal di dalam masing-masing kuartal tidak terlihat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dataset kecil atau sedang yang penting, periksa minimal satu histogram atau dotplot pendamping sebelum menyimpulkan unimodalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data A merata di [0, 100] dan Data B terbelah dua kutub di sekitar 15–25 dan 75–85 dapat sama-sama memiliki Q_1≈25, Me≈50, Q_3≈75. Boxplotnya hampir identik, padahal histogram langsung memperlihatkan dua bukit terpisah. Latihan: buat dua data 8 angka yang punya lima angka sama namun bentuk berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan konseptual tanpa plugin grafis violin/beeswarm.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan batas interpretasi visual dari Bab 1E dan Bab 2C. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Tukey (1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan data 'berbentuk lonceng simetris' hanya dari sebuah boxplot yang tampak simetris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil pembacaan lima angka dan status pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun format tabel ringkas untuk mendokumentasikan hasil boxplot dalam laporan teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format satu baris: n, Min, Q_1, Me, Q_3, Maks, IQR, Jumlah Pencilan</li>
    <li>Pencantuman konvensi kuartil yang digunakan</li>
    <li>Daftar nilai pencilan di luar pagar bawah/atas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi numerik pendamping menjamin pembaca dapat memverifikasi angka eksak yang kadang sulit dibaca presisi dari sumbu grafik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan tabel ringkas tepat di bawah atau di samping boxplot saat melaporkan perbandingan kelompok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 3A (n=9): Min=10, Q_1=12,5, Me=15, Q_3=18, Maks=32, IQR=5,5, Pagar=[4,25; 26,25], Pencilan atas: {32}. Latihan: lengkapi tabel ringkas untuk data nilai ujian Kelas A dan Kelas B dari Buku 02.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelaporan deskriptif standar satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat pencatatan latihan Bab 14 dan kajian kasus Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan gambar boxplot tanpa mencantumkan ukuran sampel n sehingga stabilitas kuartil tidak dapat dinilai.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menggambar dan mengaudit boxplot manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuatan boxplot berskala akurat serta memeriksa tiga kesalahan gambar umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib memakai skala sumbu linear berjarak seragam</li>
    <li>Garis median sesuai posisi numeriknya (bukan selalu di tengah kotak)</li>
    <li>Pemisahan simbol pencilan ringan (1,5·IQR) vs. ekstrem (3·IQR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boxplot berskala benar menjaga proporsi jarak antara Q_1, Me, Q_3, dan ujung kumis sesuai satuan aslinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis sumbu bernomor terlebih dahulu; tandai titik Q_1, Me, Q_3; bentuk kotak; tarik kumis ke titik data nyata di dalam pagar; plot pencilan dengan titik terbuka atau bintang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data [2, 3, 4, 4, 5, 5, 6, 12, 20] (n=9): Q_1=3,5, Me=5, Q_3=9, IQR=5,5, pagar atas=17,25. Kumis atas berhenti di 12, titik 20 menjadi pencilan. Perhatikan jarak 5→9 lebih lebar dari 3,5→5 sehingga median tampak dekat ke sisi kiri kotak. Latihan: cek apakah titik 20 juga melampaui pagar ekstrem 3·IQR (25,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Tukey dengan simbol lingkaran/bintang sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan keterampilan grafis sebelum masuk ke perbandingan multi-kelompok Bab 4. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar seluruh kotak dengan panjang yang sama saat membandingkan beberapa kelompok padahal skala sumbunya berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Membandingkan beberapa kelompok</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik visualisasi perbandingan dua atau lebih kelompok melalui boxplot berdampingan, histogram bertumpuk/bersejajar, dan pemeriksaan tumpang tindih antarkelompok.</p>

  <details>
  <summary><h3>A. Boxplot berdampingan dengan satu skala sumbu bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dan membaca beberapa boxplot sejajar pada satu sumbu nilai yang identik untuk membandingkan lokasi, lebar, dan pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak sumbu bersama (shared axis)</li>
    <li>Perbandingan langsung garis median antar-kelompok</li>
    <li>Perbandingan tinggi/lebar kotak IQR dan panjang kumis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boxplot berdampingan (side-by-side boxplot) adalah alat paling efisien untuk membandingkan 2 hingga 10 kelompok numerik secara serentak tanpa menumpuk tinta grafik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sejajarkan seluruh boxplot pada satu sumbu numerik, urutkan kelompok secara bermakna (misal menaik berdasarkan median, bukan abjad sembarang), dan cantumkan n di label setiap kelompok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan waktu tunggu tiga loket: Loket 1 (Me=6 mnt, IQR=2), Loket 2 (Me=6 mnt, IQR=8), Loket 3 (Me=11 mnt, IQR=3). Sekilas tampak Loket 1 paling cepat dan konsisten, Loket 2 tidak menentu, dan Loket 3 konsisten tetapi lambat. Latihan: urutkan ketiga loket menurut prioritas perbaikan layanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan visual deskriptif; uji ANOVA formal berada di Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas boxplot tunggal Bab 3 ke perbandingan lintas kategori. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua boxplot yang dicetak berdampingan dengan rentang sumbu Y berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Menilai tumpang tindih kotak IQR antarkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca seberapa besar pergeseran lokasi relatif terhadap keragaman internal masing-masing kelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumpang tindih penuh: perbedaan median kecil relatif terhadap IQR</li>
    <li>Kotak tidak saling tumpang tindih: indikasi awal perbedaan substansial</li>
    <li>Mengapa ukuran sampel n tetap perlu diperhatikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menilai beda antar-median selalu membutuhkan konteks sebaran (IQR atau s): selisih 5 poin sangat besar bila IQR = 2, tetapi kecil bila IQR = 30.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa secara visual apakah median Kelompok A jatuh di dalam kotak [Q_1, Q_3] Kelompok B atau di luarnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Kelas X (Me=78, IQR=6) dibandingkan Kelas Y (Me=74, IQR=28), median Kelas X masih berada nyaman di dalam kotak Kelas Y (banyak siswa tumpang tindih). Sebaliknya bila Kelas Y memiliki IQR=4, hampir seluruh siswa Kelas X melampaui kuartil atas Kelas Y. Latihan: evaluasi tumpang tindih dua cabang penjualan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penilaian visual awal sebelum uji beda dua sampel (uji-t/Mann–Whitney).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip Buku 02 Bab 15 ke visualisasi komparatif. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua kelompok berbeda nyata hanya karena garis mediannya tidak tepat sejajar pada piksel grafik.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur urutan kelompok berdasarkan median atau waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan keterbacaan perbandingan banyak kelompok dengan mengurutkan kategori secara logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kronologis untuk peubah waktu (bulan, kuartal, tahun)</li>
    <li>Urutan median untuk kategori nominal (cabang, merek, wilayah)</li>
    <li>Kemudahan melihat tren naik-turun atau peringkat terbaik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurutan kategori yang bermakna mengubah deretan batang/kotak acak menjadi cerita visual yang langsung terbaca dalam hitungan detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan alami jika kategori ordinal/waktu; gunakan urutan median naik/turun jika kategori nominal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tujuh cabang toko yang diurutkan menurut abjad menghasilkan grafik bergerigi membingungkan. Setelah diurutkan dari median omzet tertinggi ke terendah, langsung terlihat tiga cabang papan atas terpisah jauh dari empat cabang bawah. Latihan: tentukan aturan pengurutan terbaik untuk 12 bulan penjualan dan untuk 6 program studi.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain tata letak visual statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip tata letak papan ringkas data Bab 11. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan urutan alfabet bawaan pada perbandingan peringkat lebih dari 5 kelompok.</p>

  </details>

  <details>
  <summary><h3>D. Histogram bersejajar (faceted) untuk perbandingan bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan panel kecil sejajar dengan skala X dan Y konsisten untuk membandingkan bentuk sebaran yang tidak tertangkap boxplot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan melihat bimodalitas dan celah pada masing-masing kelompok</li>
    <li>Syarat sumbu horizontal dan lebar bin identik</li>
    <li>Penggunaan frekuensi relatif (%) saat ukuran kelompok n_j berbeda jauh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila ukuran sampel antar-kelompok berbeda jauh (misal n_1 = 40 vs. n_2 = 400), gunakan sumbu tegak persentase (frekuensi relatif) atau kerapatan agar kedua histogram sebanding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci rentang X, lebar bin p, dan konversi tinggi batang ke persen per kelompok sebelum menaruh panel berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai ujian Kelas Pagi (n=30) dan Kelas Malam (n=150) jika diplot memakai frekuensi mentah akan membuat Kelas Pagi tampak kerdil. Dengan skala persen per kelas, keduanya langsung sebanding dan memperlihatkan apakah Kelas Malam bimodal. Latihan: jelaskan mengapa histogram bertumpuk lebih sulit dibaca dari panel sejajar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada 2–4 panel perbandingan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan kekuatan histogram Bab 2 dengan perbandingan Bab 4. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan dua histogram bersejajar dengan lebar kelas berbeda atau skala frekuensi mentah saat n berbeda jauh.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan tiga kelompok dengan metrik dan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung serta menafsirkan perbandingan tiga kelompok dari tabel ringkas lima angka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi kelompok terbaik menurut lokasi (median)</li>
    <li>Identifikasi kelompok paling konsisten menurut lebar (IQR)</li>
    <li>Identifikasi kelompok dengan risiko pencilan ekstrem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan terbaik memisahkan kriteria pusat (rata-rata/median tertinggi) dari kriteria keandalan (IQR terkecil, bebas pencilan bawah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 3 baris × 6 kolom (Kelompok, n, Me, IQR, Min, Maks) lalu tulis satu rekomendasi singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasok A (Me=5 hari, IQR=1, Maks=7), Pemasok B (Me=4 hari, IQR=5, Maks=18), Pemasok C (Me=6 hari, IQR=1, Maks=8). Pemasok B paling cepat di nilai tengah tetapi berisiko keterlambatan hingga 18 hari; Pemasok A menawarkan keseimbangan kecepatan dan keandalan terbaik. Latihan: pilih pemasok bila denda keterlambatan > 10 hari sangat besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengambilan keputusan deskriptif tanpa simulasi risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kembali prinsip Buku 02 Bab 10 ke skenario banyak kelompok. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kelompok hanya dari median terendah sambil mengabaikan kumis atas yang sangat panjang.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa ukuran sampel timpang antar-kelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mewaspadai kesimpulan berlebihan ketika salah satu kelompok hanya berisi sedikit pengamatan (misal n < 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakstabilan kuartil dan pencilan pada sampel kecil</li>
    <li>Mencantumkan n secara eksplisit di setiap label kelompok</li>
    <li>Alternatif titik data mentah (strip plot) bila n < 15</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boxplot yang digambar dari n = 5 hanya meringkas 5 angka menjadi 5 parameter — menampilkan titik data mentah langsung justru lebih jujur dan informatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa n setiap kelompok; beri peringatan visual atau tampilkan titik individual untuk kelompok berukuran n < 10–15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelompok D hanya berisi 4 pengamatan [50, 52, 54, 90] sehingga bentuk kotak dan deteksi pencilannya sangat rapuh terhadap 1 data tambahan. Latihan: tentukan kapan lebih baik memakai dotplot/strip plot dibandingkan boxplot.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan praktis literasi visual S1.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit kewajaran visual sebelum pindah ke hubungan dua peubah Bab 5. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Tukey (1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fakta bahwa salah satu kelompok pembanding hanya memiliki 4 pengamatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Diagram sebar untuk dua peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan dan pembacaan diagram sebar (scatterplot) untuk mengeksplorasi hubungan antara dua peubah kuantitatif, termasuk penentuan sumbu X–Y dan pengelompokan warna/simbol.</p>

  <details>
  <summary><h3>A. Penentuan peubah penjelas (X) dan respons (Y)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan peubah mendatar (X) dan peubah tegak (Y) secara konsisten sesuai alur penalaran masalah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah penjelas/independen diletakkan di sumbu mendatar (X)</li>
    <li>Peubah respons/dependen diletakkan di sumbu tegak (Y)</li>
    <li>Kasus simetris ketika kedua peubah setara perannya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram sebar memetakan setiap pasangan pengamatan (x_i, y_i) sebagai satu titik pada bidang Kartesius untuk memperlihatkan pola asosiasi bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Apakah perubahan X digunakan untuk memahami/memprediksi Y?' Jika ya, tempatkan X pada sumbu mendatar dan Y pada sumbu tegak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data jam belajar (X) dan nilai ujian (Y), jam belajar ditempatkan di sumbu X dan nilai ujian di sumbu Y. Pada pasangan tinggi badan ayah dan tinggi badan anak, ayah lazim di sumbu X dan anak di sumbu Y. Latihan: tentukan sumbu X dan Y untuk (a) luas rumah dan harga, (b) suhu luar dan konsumsi listrik AC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan persamaan garis regresi kuadrat terkecil (Rumpun 05).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan bivariat setelah eksplorasi univariat Bab 1–4. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar sumbu X dan Y sembarangan sehingga pembaca bingung mana prediktor dan mana luaran.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan skala sumbu dan rasio aspek grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih batas rentang sumbu X dan Y agar sebaran titik memanfaatkan ruang grafik dengan proporsional tanpa memicu ilusi visual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanfaatkan rentang data tanpa ruang kosong berlebihan</li>
    <li>Perbedaan kebutuhan mulai dari nol pada diagram batang vs. diagram sebar</li>
    <li>Pengaruh peregangan sumbu terhadap kesan kemiringan tren</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari diagram batang (yang wajib mulai dari nol karena mengkode panjang), diagram sebar mengkode posisi titik sehingga rentang sumbu difokuskan di sekitar rentang pengamatan yang relevan dengan label tegas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rentang [min − 5%, max + 5%] untuk masing-masing sumbu sambil tetap mencantumkan angka batas dengan jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika data berat badan orang dewasa berkisar 45–95 kg dan tinggi 150–190 cm, memaksa sumbu mulai dari 0 memadatkan seluruh titik di sudut kanan atas sehingga pola halus sulit terlihat. Latihan: jelaskan efek memanjangkan sumbu X dua kali lebih lebar terhadap kesan visual kemiringan titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip proporsi visual statis dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar kritis terhadap manipulasi sumbu Bab 12B. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa sumbu X–Y selalu mulai di 0 atau sebaliknya meregangkan sumbu untuk menyamarkan keragaman vertikal.</p>

  </details>

  <details>
  <summary><h3>C. Membaca gugus titik, densitas lokal, dan titik terpencil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi daerah padat titik, celah kosong, serta titik terisolasi yang menyimpang dari awan utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan klaster alami pada awan titik</li>
    <li>Deteksi titik ekstrem di X (leverage potensial) vs. di Y (pencilan vertikal)</li>
    <li>Kasus penumpukan titik identik (overplotting)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu titik yang menyimpang jauh pada arah vertikal atau mendatar dapat mengubah arah dan kekuatan rangkuman numerik seperti korelasi secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai grafik dari kiri ke kanan sambil mencatat dua hal: kepadatan utama awan titik dan koordinat (x, y) titik yang berdiri sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 20 pesanan pengiriman, 19 titik berada di jarak 1–10 km (waktu 15–40 mnt), sedangkan 1 titik berada di (50 km, 180 mnt). Titik itu tampak jauh di kanan atas dan perlu diperiksa apakah memang satu rute luar kota. Latihan: bedakan titik terpencil di (5 km, 150 mnt) vs. (50 km, 180 mnt).</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuisi leverage tanpa matriks topi (hat matrix) regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemeriksaan titik menyimpang dengan Bab 7 dan Bab 8. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satu titik terpencil di sudut kanan atas yang tampak sendirian di luar awan utama.</p>

  </details>

  <details>
  <summary><h3>D. Menambahkan dimensi ketiga lewat warna atau simbol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkaya diagram sebar dua peubah dengan satu peubah kategorik pembeda (misal kelompok/jenis) menggunakan warna atau bentuk titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan maksimal 3–4 warna/simbol kontras agar tidak semrawut</li>
    <li>Menemukan pola yang sebelumnya tersembunyi (paradoks Simpson visual)</li>
    <li>Pembuatan legenda jelas dan ramah buta warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram sebar berkelompok menampilkan triplet (x_i, y_i, g_i) dengan membedakan simbol/warna titik menurut kategori g_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar dulu seluruh titik secara netral, lalu beri simbol berbeda (bulat, segitiga, silang) menurut kategori dan periksa apakah masing-masing kelompok membentuk tren terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gabungan data dua mesin, hubungan suhu dan cacat tampak acak. Setelah diberi warna biru (Mesin A) dan merah (Mesin B), tampak kedua mesin punya tren naik yang jelas tetapi Mesin B beroperasi pada rentang suhu lebih tinggi. Latihan: usulkan satu kasus lain di mana pemisahan warna mengubah simpulan awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 1 peubah kategorik tambahan tanpa grafik 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca mengenali variabel perancu (confounding) di Bab 6 dan Bab 12C. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai 12 warna berbeda yang mirip pada satu diagram sebar sehingga mata pembaca tidak mampu membedakan kelompoknya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelengkapan pasangan data (x_i, y_i)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada pasangan yang pincang (salah satu nilai kosong) atau terbalik urutannya saat dipetakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah titik n sama dengan jumlah pasangan lengkap</li>
    <li>Verifikasi dua-tiga koordinat titik kunci secara manual</li>
    <li>Catatan bila ada nilai hilang yang dikeluarkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram sebar hanya memplot pengamatan yang memiliki nilai sah pada kedua peubah X dan Y sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan total titik terlihat dengan ukuran tabel asli; jika ada perbedaan, nyatakan jumlah pasangan tak lengkap yang tidak terplot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel berisi 30 siswa tetapi 2 siswa tidak mengikuti ujian sehingga nilai Y kosong; grafik harus mencatat 'n = 28 pasangan lengkap'. Latihan: cek koordinat titik tertinggi dan terendah pada diagram sebar buatan untuk memastikan sumbu tidak tertukar.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi visual data bivariat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum analisis pola hubungan Bab 6. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan kolom X dan kolom Y secara terpisah di spreadsheet sehingga merusak pasangan baris aslinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pola hubungan pada diagram sebar</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih deskripsi sistematis empat atribut pola bivariat pada diagram sebar: arah, bentuk, kekuatan, dan keberadaan anomali.</p>

  <details>
  <summary><h3>A. Arah hubungan: positif, negatif, dan tanpa arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah nilai Y cenderung naik, turun, atau tidak berpola seiring bertambahnya nilai X.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Positif: awan titik miring ke kanan atas</li>
    <li>Negatif: awan titik miring ke kiri bawah (turun ke kanan)</li>
    <li>Tanpa arah jelas: awan datar/bulat menyebar acak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah hubungan menggambarkan kecenderungan umum perubahan Y saat X meningkat dari kiri ke kanan pada sumbu mendatar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup mata sejenak lalu bayangkan garis pita utama dari kiri ke kanan: naik (positif), turun (negatif), atau datar (nihil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hubungan luas lantai (m²) dengan harga rumah cenderung positif. Hubungan usia kendaraan dengan harga jual bekas cenderung negatif. Hubungan nomor urut absen dengan tinggi badan tidak berpola arah. Latihan: tentukan arah dugaan untuk (a) kecepatan mobil vs. waktu tempuh, (b) suhu vs. penjualan es.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi arah visual tanpa perhitungan koefisien korelasi Pearson.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasa baku deskripsi diagram sebar Bab 5. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'tidak ada hubungan sama sekali' pada pola melengkung simetris berbentuk huruf U hanya karena arah lurusnya datar.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk hubungan: linear, melengkung, dan bertingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan hubungan garis lurus dari kurva melengkung (kuadratik, eksponensial, asimtotik) agar tidak salah memilih ringkasan linear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linear: titik mengikuti pita lurus</li>
    <li>Lengkung monoton: naik melambat (logaritmik) atau makin curam (eksponensial)</li>
    <li>Lengkung non-monoton: puncak/lembah seperti parabolik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk hubungan menentukan apakah metode garis lurus (seperti korelasi Pearson r) layak dipakai atau justru menyesatkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kemiringan pita titik tetap konstan dari ujung kiri ke ujung kanan. Bila berubah jelas, klasifikasikan sebagai nonlinear/melengkung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Efektivitas belajar naik cepat pada 1–3 jam pertama lalu melandai setelah 6 jam (lengkung asimtotik/menjenuhkan). Dosis obat terlalu rendah atau terlalu tinggi sama-sama kurang efektif (lengkung U terbalik). Latihan: berikan satu contoh pola eksponensial sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi bentuk secara grafis sebelum transformasi Bab 10 atau pemodelan regresi Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir korelasi r ≈ 0 pada data melengkung. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa menarik garis lurus pada pola jelas melengkung hanya demi melaporkan satu angka r.</p>

  </details>

  <details>
  <summary><h3>C. Kekuatan hubungan dan sebaran vertikal di sekitar pita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kekuatan pola (kuat, sedang, lemah) dari seberapa rapat titik mengelilingi kurva utama relatif terhadap rentang Y.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuat: pita titik sempit dan sangat rapat</li>
    <li>Sedang: tren terlihat jelas namun titik cukup tersebar</li>
    <li>Lemah: awan sangat lebar hingga arah hampir samar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan hubungan menggambarkan tingkat keterprediksian nilai Y apabila nilai X diketahui.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati lebar strip vertikal di tengah-tengah grafik; makin sempit strip relatif terhadap rentang vertikal penuh, makin kuat asosiasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grafik konversi suhu °C ke °F, semua titik terletak tepat di satu garis (kekuatan sempurna). Pada tinggi badan vs. panjang lengan, titik membentuk pita sedang-kuat. Pada jam tidur vs. skor kuis mingguan, awan biasanya lemah-sedang. Latihan: urutkan tiga deskripsi pita dari terlemah ke terkuat.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kualitatif deskriptif; definisi R² dan r dijelaskan pada Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Membentuk intuisi korelasi sebelum memasuki regresi di rumpun lanjutan. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kekuatan hubungan hanya dari besarnya kemiringan visual garis tanpa memeriksa lebar sebaran titiknya.</p>

  </details>

  <details>
  <summary><h3>D. Asosiasi bukan kausalitas dan peubah perancu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kemungkinan peubah ketiga (confounding/lurking variable) yang menggerakkan X dan Y secara bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik penjualan es krim dan angka tenggelam (perancu: suhu musim)</li>
    <li>Kausalitas terbalik yang mungkin terjadi</li>
    <li>Mengapa diagram sebar saja tidak pernah membuktikan sebab-akibat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua peubah X dan Y dapat berkorelasi kuat semata karena keduanya dipengaruhi oleh peubah ketiga Z yang tidak digambar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemukan asosiasi kuat pada data observasional, tanyakan: 'Peubah ketiga apa yang bisa menjelaskan kenaikan X dan Y sekaligus?'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grafik kota menunjukkan korelasi positif kuat antara jumlah truk pemadam kebakaran yang datang dan nilai kerugian kebakaran. Peubah perancunya adalah ukuran/keparahan kebakaran, bukan truk pemadam yang menyebabkan kerugian! Latihan: cari peubah perancu antara jumlah buku di rumah dan nilai ujian siswa.</p>

  <h4>Batas Cakupan</h4>
  <p>Penalaran konseptual observasional; desain uji acak dibahas pada Rumpun 01 Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengingat etis utama untuk Bab 12C dan Bab 17. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'X menyebabkan Y' hanya karena diagram sebar keduanya miring kuat ke kanan atas.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis deskripsi lengkap empat atribut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Berlatih mendeskripsikan sebuah diagram sebar dengan tepat menggunakan kerangka Arah, Bentuk, Kekuatan, dan Anomali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist 4 kata kunci baku (ABKA)</li>
    <li>Pencantuman konteks satuan kedua peubah</li>
    <li>Satu kalimat kehati-hatian kausal bila relevan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deskripsi standar empat atribut mencegah laporan kabur seperti 'grafiknya tampak naik sedikit'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi template: 'Hubungan antara [X] dan [Y] berarah [...], berbentuk [...], berkekuatan [...], dengan [ada/tidak ada] titik menyimpang di [...].'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap: 'Hubungan antara usia mobil (tahun) dan harga bekas (juta Rp) berarah negatif, berbentuk sedikit melengkung (turun cepat di 3 tahun pertama lalu melandai), berkekuatan kuat, dengan 1 titik anomali mobil klasik (25 tahun, Rp450 juta).' Latihan: tulis deskripsi 4 atribut untuk grafik jam kerja vs. jumlah produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan naratif terstruktur tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan penulisan hasil eksplorasi Bab 17 dan Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut hanya satu atribut (misal 'positif') dan mengabaikan bentuk lengkung maupun anomali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Deteksi pencilan dengan aturan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan aturan kuantitatif baku untuk menandai kandidat pencilan secara objektif: pagar Tukey (1,5·IQR dan 3·IQR), skor-z (|z| > 2 / |z| > 3), serta batas persentil.</p>

  <details>
  <summary><h3>A. Aturan pagar dalam Tukey (1,5·IQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas pagar bawah dan pagar atas untuk menandai pengamatan yang pantas diperiksa lebih lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Pagar Bawah = Q_1 − 1,5·IQR</li>
    <li>Rumus Pagar Atas = Q_3 + 1,5·IQR</li>
    <li>Mengapa angka 1,5 dipilih pada sebaran Normal (±2,7σ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan disebut kandidat pencilan menurut aturan Tukey bila x < Q_1 − 1,5·IQR atau x > Q_3 + 1,5·IQR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Q_1, Q_3, dan IQR; hitung 1,5×IQR; kurangkan dari Q_1 dan tambahkan ke Q_3; daftar seluruh nilai data yang jatuh di luar selang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data berat kotak (kg) n=9: [9,0; 9,4; 9,6; 9,8; 10,0; 10,1; 10,3; 10,5; 12,8]. Q_1=9,5, Q_3=10,4, IQR=0,9. Pagar bawah = 9,5 − 1,35 = 8,15; pagar atas = 10,4 + 1,35 = 11,75. Titik 12,8 kg (> 11,75) terdeteksi sebagai kandidat pencilan. Latihan: uji apakah nilai 8,5 kg juga melanggar pagar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan uji formal Grubbs atau Dixon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan perhitungan IQR Buku 02 Bab 7B dengan boxplot Bab 3. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus titik di luar pagar 1,5·IQR tanpa proses verifikasi domain (Bab 8).</p>

  </details>

  <details>
  <summary><h3>B. Aturan pagar luar Tukey (3·IQR) untuk pencilan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kandidat pencilan ringan (outer side of 1,5·IQR) dari pencilan ekstrem/jauh (far out, di luar 3·IQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pagar luar bawah = Q_1 − 3·IQR</li>
    <li>Pagar luar atas = Q_3 + 3·IQR</li>
    <li>Prioritas investigasi tinggi untuk titik di luar pagar luar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik di antara 1,5·IQR dan 3·IQR disebut pencilan sedang/ringan; titik di luar 3·IQR disebut pencilan ekstrem (far outlier).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik luar 1,5·IQR dengan lingkaran kecil dan titik luar 3·IQR dengan bintang atau penanda khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan data Bab 7A (Q_1=9,5, Q_3=10,4, IQR=0,9): pagar luar atas = 10,4 + 3(0,9) = 13,10. Nilai 12,8 kg melanggar pagar dalam (11,75) tetapi masih di dalam pagar luar (13,10) → pencilan ringan. Jika ada kotak 15,0 kg, ia berstatus pencilan ekstrem. Latihan: hitung kedua pagar untuk [20, 22, 23, 24, 25, 26, 40].</p>

  <h4>Batas Cakupan</h4>
  <p>Ambang konvensional eksploratif, bukan batas nilai-p.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertajam ketelitian pelaporan Bab 3E dan Bab 8. Sumber: Tukey (1977, Bab 1–2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan semua titik yang sedikit melewati 1,5·IQR pada sebaran miring sebagai kesalahan berat.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi dengan skor-z (|z| > 2 dan |z| > 3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan jarak terstandar terhadap rata-rata sebagai detektor pencilan pada sebaran hampir simetris dan memahami kelemahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria tak biasa |z| > 2 dan ekstrem |z| > 3</li>
    <li>Mengapa skor-z cocok untuk data hampir Normal tanpa pencilan ganda</li>
    <li>Efek masking: pencilan besar membesarkan s sehingga |z|-nya sendiri mengecil!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan skor-z menandai titik ekstrem berdasarkan jarak terstandar |z_i| = |x_i − x̄| / s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung x̄ dan s; konversi setiap nilai ekstrem menjadi z_i; bandingkan |z_i| terhadap ambang 2 atau 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data [10, 10, 10, 10, 10, 10, 10, 10, 10, 100] (n=10), x̄=19,0, s=28,46. Skor-z untuk nilai 100 hanya (100−19)/28,46 = +2,85 (< 3!). Nilai 100 gagal melewati ambang 3 karena ia sendiri meledakkan s! Sebaliknya pagar IQR langsung menangkapnya. Latihan: buktikan mengapa skor-z pada sampel kecil selalu terbatas di bawah (n−1)/√n.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pembanding terhadap aturan IQR; skor-z termodifikasi MAD hanya disebut sebagai pengantar konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan kepekaan s Buku 02 Bab 11 dengan ketahanan IQR. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aturan |z| > 3 tidak pernah gagal mendeteksi satu nilai ekstrem yang sangat besar pada sampel kecil.</p>

  </details>

  <details>
  <summary><h3>D. Menandai pencilan pada data miring dengan kehati-hatian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa data miring kanan alami (misal pendapatan, waktu tunggu) menghasilkan banyak tanda pencilan semu pada pagar Tukey.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara ekor alami panjang dan kesalahan pengukuran</li>
    <li>Opsi memeriksa histogram sesudah transformasi log (Bab 10)</li>
    <li>Pencatatan konteks distribusi sebelum melabeli titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran menceng kuat, banyak nilai sah di ekor kanan melampaui Q_3 + 1,5·IQR semata karena asimetri bentuk, bukan karena kejanggalan data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika > 5–10% data terdeteksi sebagai 'pencilan' hanya di satu sisi, periksa apakah sebarannya memang menceng atau perlu transformasi logaritma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data lama panggilan teknis yang mengikuti sebaran eksponensial secara alami memiliki sekitar 5% pengamatan melewati pagar atas 1,5·IQR. Latihan: jelaskan risiko bila analis menghapus seluruh 5% panggilan terlama sebelum melaporkan kapasitas tim dukungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas boxplot adjusted (Hubert–Vandervieren) untuk data miring.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan Bab 7A langsung ke transformasi data Bab 10. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus ekor atas alami dari data penjualan sehingga potensi pendapatan besar hilang dari laporan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan deteksi pagar Tukey vs. skor-z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaplikasikan kedua aturan secara bersamaan pada dua dataset: satu simetris dan satu bermuatan pencilan ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung batas [Q_1−1,5IQR, Q_3+1,5IQR] dan [x̄−3s, x̄+3s]</li>
    <li>Bandingkan titik mana saja yang tertangkap masing-masing aturan</li>
    <li>Tulis alasan mengapa hasilnya sama atau berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan dua metode deteksi memberi wawasan lebih tajam tentang pengaruh bentuk sebaran dan efek masking.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 2 baris (Aturan Tukey vs. Aturan |z|>3) yang memuat batas bawah, batas atas, dan daftar titik terdeteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [4, 6, 6, 8, 10, 12, 16, 80] (n=8): Tukey (Q_1=6, Q_3=14, IQR=8) memberi pagar atas 26 → titik 80 tertangkap jelas. Skor-z (x̄=17,75, s=25,44) memberi z(80) = +2,45 (< 3) → lolos! Latihan: ulangi perbandingan saat nilai 80 diganti 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik dasar satu dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan contoh terverifikasi Buku 02 Bab 11A untuk memperkuat pemahaman lintas buku. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Tukey (1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya satu aturan skor-z pada sampel kecil tanpa memeriksa boxplot.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah dua titik ekstrem saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kasus efek masking ganda ketika dua nilai ekstrem besar berdekatan muncul bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilustrasi dua nilai besar bersama melebarkan Q_3 maupun s</li>
    <li>Mengapa inspeksi visual plot titik selalu wajib menyertai aturan angka</li>
    <li>Catatan pemeriksaan pada seluruh ujung ekor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan otomatis berbasis batas tunggal dapat melemah bila lebih dari satu pencilan berkumpul pada ujung yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konfirmasi hasil deteksi aturan angka dengan melihat histogram atau diagram sebar secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10 data [1, 2, 2, 3, 3, 4, 4, 5, 50, 52], kedua nilai 50 dan 52 ikut menarik kuartil atas sehingga IQR melebar tajam dibanding tanpa keduanya. Di grafik titik, celah kosong antara 5 dan 50 langsung mencolok mata. Latihan: sebutkan mengapa inspeksi visual melengkapi rumus pagar.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan kualitatif efek masking tanpa algoritma clustering.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum pengambilan keputusan penanganan di Bab 8. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai '0 pencilan' dari skrip otomatis tanpa pernah menatap grafiknya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Memeriksa pencilan yang berarti</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun kerangka keputusan praktis sesudah kandidat pencilan terdeteksi: audit sumber data, pemisahan makna substantif, serta pelaporan analisis sensitivitas ganda.</p>

  <details>
  <summary><h3>A. Audit jejak sumber data sebelum memutuskan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah titik ekstrem berasal dari salah ketik, salah satuan, gangguan alat ukur, atau pengamatan nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek dokumen asli/log pengukuran</li>
    <li>Langkah 2: cek kemungkinan salah geser desimal (×10 atau ÷10)</li>
    <li>Langkah 3: cek kondisi lapangan pada waktu pencatatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada aturan statistik murni yang dapat mengetahui apakah suatu angka ekstrem benar atau salah; keputusan selalu membutuhkan konteks domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat catatan audit 3 status: (a) Terbukti salah → perbaiki dari sumber; (b) Gangguan kondisi → tandai &amp; pisahkan; (c) Sah secara substansi → pertahankan &amp; analisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data tinggi tanaman cm [45, 48, 50, 52, 510], nilai 510 diperiksa ke buku catatan lapangan dan terbukti tercatat 51,0 tanpa tanda koma → diperbaiki menjadi 51,0 cm. Sebaliknya, lonjakan penjualan Rp180 juta tepat pada tanggal promosi besar adalah fakta sah. Latihan: buat pertanyaan audit untuk suhu tubuh tercatat 30,5 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur investigasi deskriptif sebelum pemodelan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas etika data Buku 02 Bab 11B ke alur EDA penuh. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik ekstrem tanpa pernah menghubungi pengumpul data atau mengecek log asalnya.</p>

  </details>

  <details>
  <summary><h3>B. Pencilan sebagai sumber penemuan penting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana nilai ekstrem yang sah justru sering menyimpan wawasan terbesar (anomali penipuan, inovasi, kerusakan dini).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh deteksi transaksi ganjil di perbankan</li>
    <li>Contoh temuan efek samping langka dalam uji klinis</li>
    <li>Contoh varietas tanaman unggul dalam eksperimen pertanian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam banyak disiplin, pengamatan yang menyimpang dari mayoritas merupakan sinyal utama yang paling dicari, bukan gangguan yang harus dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan pertanyaan eksploratif: 'Apa yang membedakan kasus ekstrem ini dari pengamatan biasa?' sebelum menyingkirkannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengamatan hasil panen 30 petak sawah, 1 petak menghasilkan 9,2 ton/ha sementara lainnya 4,5–6,0 ton/ha. Investigasi mengungkap petak itu mendapat jadwal irigasi berbeda yang ternyata efektif menaikkan hasil. Latihan: beri satu contoh di bidang kesehatan atau teknik di mana pencilan bernilai tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi penalaran eksploratif kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung soal cerita hasil panen Bab 15. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang pengamatan paling menjanjikan atau paling berbahaya hanya karena berada di luar pola mayoritas.</p>

  </details>

  <details>
  <summary><h3>C. Protokol pelaporan ganda dan transparansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan dampak keberadaan pencilan terhadap grafik maupun statistik ringkas secara berdampingan dan jujur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel/narasi perbandingan 'Dengan Semua Data' vs. 'Tanpa Pencilan Terverifikasi'</li>
    <li>Menulis alasan eksplisit bila sebuah titik dipisahkan</li>
    <li>Menjaga keutuhan berkas data mentah asli</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan ganda melindungi kredibilitas analisis dengan membuktikan apakah kesimpulan bertahan tanpa satu atau dua titik ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menimpa berkas data mentah; simpan kode/catatan filter secara terpisah dan laporkan jumlah titik yang difilter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan penjualan bulanan melaporkan: 'Dengan bulan promo besar Desember (n=12): rata-rata Rp142 jt, s=Rp38 jt. Di luar bulan Desember (n=11): rata-rata Rp131 jt, s=Rp12 jt; median tetap stabil (Rp130 vs. Rp129 jt).' Latihan: susun kalimat pelaporan ganda serupa untuk waktu penyelesaian proyek.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar dokumentasi EDA dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Buku 02 Bab 11C dan Bab 18B. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil filter bersih secara diam-diam sehingga pembaca mengira itulah keseluruhan data.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat log keputusan penanganan pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan setiap titik ekstrem yang diperiksa ke dalam tabel log keputusan singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom ID/Tanggal, Nilai, Aturan Pendeteksi, Hasil Investigasi, Keputusan</li>
    <li>Memudahkan replikasi dan tinjauan sejawat</li>
    <li>Mencegah pengubahan data sewenang-wenang di masa depan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log keputusan memastikan setiap perubahan atau pengecualian data dapat diaudit kembali kapan saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi satu baris tabel per kandidat pencilan yang melewati pagar 1,5·IQR atau |z| > 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris log: 'ID #14 | 510 cm | Pagar Tukey &amp; |z|>3 | Verifikasi lembar lapangan: salah koma 51,0 | Diperbaiki ke 51,0 cm.' Latihan: tulis dua baris log untuk kasus penjualan promo dan kasus transaksi duplikat.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan kerja sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih ketertelusuran data sebelum menyusun papan ringkas Bab 11. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengingat alasan penghapusan data hanya di kepala tanpa menuliskannya di dokumen kerja.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa apakah pola tetap utuh tanpa pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji secara visual pada diagram sebar atau histogram apakah bentuk utama berubah setelah titik anomali disisihkan sementara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan stabilitas arah dan bentuk hubungan</li>
    <li>Pengecekan kestabilan median dan IQR</li>
    <li>Identifikasi kesimpulan yang rapuh (driven by one point)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika arah hubungan atau kesimpulan berbalik hanya karena satu titik dikeluarkan, klaim utama harus ditandai sangat rapuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plot ulang data dengan satu titik disorot (atau sementara disembunyikan) lalu bandingkan deskripsi ABKA (Bab 6E).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada diagram sebar 15 cabang toko, korelasi tampak positif kuat hanya karena 1 cabang raksasa di sudut kanan atas; tanpa 1 cabang itu, 14 cabang sisanya hampir tak berhubungan. Kesimpulan wajib mencantumkan temuan ini! Latihan: jelaskan makna 'kesimpulan digerakkan oleh satu titik'.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis visual sensitivitas bivariat tanpa koefisien Cook's distance.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 7 ke ketajaman evaluasi Bab 12A. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mengecek ulang grafik tanpa titik ekstrem sehingga ketergantungan pada 1 titik luput terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Diagram batang bertumpuk dan bersebelahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan visualisasi hubungan antara dua peubah kategorik melalui tabel kontingensi, diagram batang bersebelahan (grouped bar chart), dan diagram batang bertumpuk (stacked bar chart).</p>

  <details>
  <summary><h3>A. Dari tabel kontingensi ke diagram batang bersebelahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah tabel frekuensi silang dua peubah kategorik menjadi diagram batang bersebelahan yang mudah dibandingkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris dan kolom tabel kontingensi serta total marginal</li>
    <li>Kekuatan batang bersebelahan untuk membandingkan kategori di satu garis dasar nol</li>
    <li>Pemilihan kategori pengelompokan sesuai pertanyaan utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram batang bersebelahan (grouped/clustered bar chart) menampilkan batang subkategori berdampingan pada sumbu dasar nol yang sama sehingga tinggi masing-masing batang mudah dibandingkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tabel frekuensi silang; tentukan peubah X (grup utama) dan peubah legenda; pastikan sumbu Y dimulai tepat dari 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei pilihan moda transportasi oleh 100 mahasiswa: Asrama (Jalan 30, Motor 15, Bus 5; n=50) dan Luar Asrama (Jalan 5, Motor 35, Bus 10; n=50). Pada batang bersebelahan langsung tampak Jalan paling dominan di Asrama (30 vs. 5) dan Motor paling dominan di Luar Asrama (35 vs. 15). Latihan: hitung persentase baris masing-masing sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji chi-kuadrat independensi (Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas eksplorasi ke pasangan dua peubah kategorik setelah Bab 5–6. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu tegak diagram batang di atas nol sehingga perbandingan panjang batang menjadi palsu.</p>

  </details>

  <details>
  <summary><h3>B. Diagram batang bertumpuk absolut vs. 100% terstandar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara diagram batang bertumpuk frekuensi mentah dan 100% (persen kondisional) saat ukuran kelompok berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bertumpuk absolut: menunjukkan total volume sekaligus komposisi</li>
    <li>Bertumpuk 100%: fokus membandingkan proporsi komposisi saat total beda jauh</li>
    <li>Mengapa segmen tengah pada batang bertumpuk lebih sulit dibandingkan tepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram batang bertumpuk 100% (standardized stacked bar chart) menyamakan seluruh tinggi batang pada 100% sehingga perubahan komposisi proporsi antar-kelompok tampak jernih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan proporsi, bagi setiap frekuensi sel dengan total kolom/baris kelompoknya sebelum ditumpuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fakultas A (200 mahasiswa: 120 lulus tepat waktu = 60%) vs. Fakultas B (50 mahasiswa: 40 lulus tepat waktu = 80%). Pada batang absolut, Fakultas A tampak lebih tinggi (120 > 40); pada batang 100%, jelas proporsi kelulusan tepat waktu Fakultas B jauh lebih tinggi (80% vs. 60%). Latihan: tentukan kapan memakai bertumpuk absolut vs. 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi dua dimensi untuk maksimal 3–5 kategori legenda.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir ukuran kelompok yang sejajar dengan Bab 4D. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah mentah dua segmen dari dua kelompok yang total ukurannya sangat timpang.</p>

  </details>

  <details>
  <summary><h3>C. Membaca asosiasi antar-kategori dari tinggi proporsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah dua peubah kategorik tampak berkaitan dengan membandingkan tinggi segmen persen di sepanjang batang 100%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis batas antar-segmen sejajar → tidak tampak asosiasi</li>
    <li>Garis batas bergeser tajam antar-kelompok → indikasi asosiasi kuat</li>
    <li>Pencantuman angka persen kecil di dalam segmen bila perlu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila proporsi kategori Y hampir sama di semua nilai kategori X, dua peubah cenderung bebas secara deskriptif; bila berbeda tajam, terdapat indikasi keterkaitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan proporsi kondisional P(Y | X_1) dengan P(Y | X_2) secara langsung pada tabel maupun segmen paling bawah batang bertumpuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 9A, peluang mahasiswa berjalan kaki adalah 30/50 = 60% bila tinggal di Asrama, tetapi hanya 5/50 = 10% bila di Luar Asrama (selisih 50 poin persen → asosiasi sangat kuat!). Latihan: tafsirkan asosiasi bila kedua angka masing-masing 42% dan 44%.</p>

  <h4>Batas Cakupan</h4>
  <p>Penilaian visual asosiasi tanpa perhitungan nilai-p chi-kuadrat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembacaan tabel kontingensi dengan penalaran bivariat Bab 6. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca proporsi terbalik — mengacaukan P(Jalan | Asrama) dengan P(Asrama | Jalan).</p>

  </details>

  <details>
  <summary><h3>D. Menjaga keterbacaan label dan pemilihan warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kelebihan kategori ('spaghetti legend') serta memilih palet warna berurutan atau divergen yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori ordinal → palet warna gradasi satu nada</li>
    <li>Kategori nominal → warna kontras terbatas (≤ 5 kategori)</li>
    <li>Gabungkan kategori minor sangat kecil (< 3%) menjadi 'Lainnya' bila perlu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram batang yang jernih menempatkan kategori terpenting di dasar (sumbu nol) agar mudah dibandingkan secara lurus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi legenda maksimal 4–5 kategori; letakkan kategori dengan kontras perbandingan utama tepat di dasar batang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei kepuasan 5 tingkat (Sangat Kurang hingga Sangat Baik) jauh lebih mudah dibaca dengan gradasi merah–abu–biru daripada 5 warna pelangi acak. Latihan: pilih jenis palet untuk (a) 4 merek kendaraan, (b) tingkat pendidikan SD–S2.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip estetika fungsional grafik statistik statis.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perancangan papan ringkas data Bab 11. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan warna pelangi tak terurut untuk skala kepuasan yang memiliki urutan alami.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membangun perbandingan dari tabel kontingensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun perbandingan diagram batang bersebelahan dan 100% dari satu tabel frekuensi silang nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung total baris, total kolom, dan total keseluruhan</li>
    <li>Tentukan proporsi kondisional tiap sel</li>
    <li>Pilih jenis batang terbaik dan tulis kesimpulan 2 kalimat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengubah tabel angka menjadi dua representasi visual menegaskan perbedaan antara informasi jumlah dan proporsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi jumlah seluruh persen di tiap batang 100% tepat sama dengan 100% (toleransi pembulatan ±0,1%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data keluhan pelanggan 2 kanal: Aplikasi (Teknis 40, Tagihan 10, Pengiriman 50; n=100) vs. Telepon (Teknis 10, Tagihan 25, Pengiriman 15; n=50). Secara proporsi, keluhan Tagihan hanya 10% di Aplikasi tetapi mencapai 50% di Telepon! Latihan: sketsakan urutan segmen batang 100% agar proporsi Tagihan mudah dibanding lurus dari sumbu dasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis deskriptif kategorik dua arah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian visualisasi peubah kategorik sebelum transformasi tampilan Bab 10. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan masalah Tagihan lebih kecil di Telepon karena 25 lebih kecil dari 50 (padahal berbeda kanal dan kategori).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Transformasi tampilan data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transformasi sederhana (logaritma, akar kuadrat, skala persen/rasio, serta penataan ulang sumbu) yang digunakan untuk menyingkap pola data yang terhimpit pada skala mentah.</p>

  <details>
  <summary><h3>A. Transformasi logaritma pada data menceng kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan log₁₀(x) atau ln(x) untuk memampatkan ekor kanan panjang dan memperlihatkan struktur pengamatan kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat domain ketat: x > 0 (tidak untuk nol atau negatif)</li>
    <li>Mengubah kelipatan rasio menjadi jarak penjumlahan sama</li>
    <li>Contoh: pendapatan, harga properti, jumlah pengikut, populasi kota</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi logaritma memetakan rasio konstan (×10) ke jarak tetap (+1 pada log₁₀), sehingga data yang membentang beberapa orde besaran mudah diamati sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh x > 0; hitung y = log₁₀(x); plot histogram atau boxplot dari y; selalu tafsirkan kembali ke satuan asli melalui 10^y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data populasi 4 kota: [10.000; 50.000; 250.000; 10.000.000]. Pada skala linear, tiga kota pertama menumpuk rapat di dekat nol. Pada skala log₁₀ menjadi [4,00; 4,70; 5,40; 7,00] sehingga jarak perbandingan tiap kota langsung terbaca jelas. Latihan: ubah data harga [2, 20, 200, 2000] juta ke skala log₁₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi log-linear maupun Box-Cox optimal (Rumpun 05).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan gagasan Tukey tentang 're-expression' data miring Bab 2B &amp; Bab 7D. Sumber: Tukey (1977, Bab 3–4); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan logaritma langsung pada kolom yang berisi angka 0 atau negatif tanpa penanganan khusus.</p>

  </details>

  <details>
  <summary><h3>B. Membaca sumbu skala logaritmik tanpa salah tafsir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembacaan tanda tick (1, 10, 100, 1000) dan kemiringan garis pada grafik bersumbu log.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap loncatan jarak seragam = kelipatan 10 (bukan tambahan +10)</li>
    <li>Perbedaan makna antara grafik linear–log, log–linear, dan log–log</li>
    <li>Wajib mencantumkan label tegas 'skala logaritmik' pada sumbu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sumbu logaritmik, jarak antara 1 dan 10 sama persis dengan jarak antara 100 dan 1.000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa angka pada garis kisi sumbu sebelum membandingkan tinggi dua batang atau jarak dua titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kasus pada sumbu log₁₀ naik dari titik 2 (100) ke titik 3 (1.000) lalu 4 (10.000) dalam jarak horizontal tetap, itu berarti pertumbuhan eksponensial (kali 10 per periode), bukan kenaikan linear! Latihan: tafsirkan titik yang berada tepat di tengah antara tick 10 dan tick 100 (≈ 31,6).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan visual skala log berbasis 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir grafik berita epidemiologi/keuangan. Sumber: Tukey (1977, Bab 3–4); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca titik di tengah antara 10 dan 100 sebagai angka 55 (itu skala linear, bukan log 10^1,5 ≈ 31,6).</p>

  </details>

  <details>
  <summary><h3>C. Transformasi akar kuadrat (√x) untuk data cacahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan transformasi ringan √x untuk meratakan sedikit kemencengan pada data cacahan nonnegatif (x ≥ 0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan √x dibanding log(x): tetap terdefinisi saat x = 0</li>
    <li>Efek lebih lembut dibanding logaritma</li>
    <li>Aplikasi pada jumlah keluhan, cacat produksi, atau kunjungan harian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi akar kuadrat y = √x berlaku untuk seluruh x ≥ 0 dan membantu menstabilkan penyebaran ringan data cacahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung √x untuk tiap pengamatan lalu bandingkan kemencengan histogram sebelum dan sesudah transformasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data cacahan [0, 1, 4, 9, 16, 25, 36] menjadi [0, 1, 2, 3, 4, 5, 6] setelah diakar, sehingga jarak antar-nilai besar menyusut lembut tanpa gagal di angka 0. Latihan: bandingkan efek √x vs. log₁₀(x+1) pada data [0, 2, 8, 50, 200].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan deskriptif; alasan teoritis varians Poisson berada di cabang Probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi opsi alternatif ringan di samping transformasi logaritma Bab 10A. Sumber: Tukey (1977, Bab 3–4); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai transformasi akar kuadrat pada data negatif atau berlebihan pada data yang sudah simetris.</p>

  </details>

  <details>
  <summary><h3>D. Menampilkan angka per kapita dan persentase perubahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menormalisasi data mentah dengan ukuran populasi atau nilai awal agar perbandingan antar-wilayah/waktu adil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa total mentah selalu dimenangkan wilayah berpenduduk besar</li>
    <li>Mengubah volume menjadi laju per 1.000 atau per 100.000 penduduk</li>
    <li>Perbedaan poin persen vs. persen perubahan relatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi skala laju (y = count / populasi × k) menghilangkan bias ukuran populasi sehingga risiko atau kinerja riil dapat dibandingkan secara setara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bagi jumlah kejadian dengan penyebut populasi yang relevan sebelum membuat grafik peringkat wilayah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kota A (500 kasus, 1 juta penduduk → 50 per 100 rb) vs. Kota B (200 kasus, 100 ribu penduduk → 200 per 100 rb). Grafik angka mentah menuding Kota A lebih parah, padahal laju per kapita Kota B empat kali lebih tinggi! Latihan: bedakan kenaikan dari 10% ke 15% (naik 5 poin persen vs. naik 50% relatif).</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi dasar tingkat deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat penalaran proporsi yang dipakai di Bab 9B dan Bab 12. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah total kecelakaan dua provinsi tanpa menyesuaikannya dengan jumlah kendaraan atau penduduk.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan histogram asli vs. hasil logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peningkatan keterbacaan distribusi pendapatan atau waktu sebelum dan sesudah transformasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot data asli: amati penumpukan di kiri dan ekor tipis panjang</li>
    <li>Plot log₁₀(data): amati apakah menjadi lebih simetris dan bimodalitas terlihat</li>
    <li>Kembalikan interpretasi pusat log ke median asli</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Salah satu sifat indah transformasi monoton naik (seperti log) adalah median tetap terjaga: Me(log X) = log(Me(X)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung median pada skala log lalu kembalikan ke skala asli lewat 10^(Me_log) untuk mencocokkannya dengan median mentah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika lima nilai gaji [5, 6, 8, 12, 50] juta diubah ke log₁₀ menjadi [0,699; 0,778; 0,903; 1,079; 1,699], median log adalah 0,903 dan 10^0,903 = 8,00 juta (tepat sama dengan median asli!). Latihan: periksa apakah 10^(x̄_log) sama dengan rata-rata biasa (tidak, itu rata-rata geometrik!).</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi satu peubah deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat transformasi nonlinear ke peringatan Buku 02 Bab 2B. Sumber: Tukey (1977, Bab 3–4); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 10^(x̄_log) menghasilkan rata-rata aritmetika data asli.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah transformasi benar-benar memperjelas pola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji secara kritis kapan transformasi diperlukan dan kapan data asli sudah lebih mudah dipahami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kesederhanaan: jangan transformasi bila data asli sudah simetris dan jelas</li>
    <li>Kebutuhan komunikasi: selalu sediakan satuan asli yang akrab bagi pembaca</li>
    <li>Dokumentasi jelas rumus transformasi di label grafik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi bukan tujuan akhir melainkan alat bantu; bila tidak menambah kejelasan pola, pertahankan skala asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan grafik asli dan tertransformasi berdampingan: adopsi transformasi hanya jika struktur/hubungan menjadi jelas jauh lebih sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data nilai ujian 100 mahasiswa yang sudah simetris di sekitar 75 tidak perlu ditransformasi ke logaritma karena hanya mempersulit interpretasi pembaca. Latihan: putuskan apakah data berat badan dewasa atau data kekayaan miliarder yang lebih butuh skala log.</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangan komunikasi visual praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum integrasi grafik ke papan ringkas Bab 11. Sumber: Tukey (1977, Bab 3–4); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai transformasi rumit secara otomatis hanya demi tampilan 'tampak canggih' padahal menyulitkan pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Menyusun papan ringkas data</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan grafik univariat, komparatif, bivariat, dan tabel angka ringkas ke dalam satu papan ringkas (summary panel/one-pager dashboard statis) yang koheren.</p>

  <details>
  <summary><h3>A. Arsitektur 3–4 panel dalam satu halaman ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tata letak satu halaman statis yang mengalir dari gambaran umum menuju detail hubungan dan anomali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panel 1: Ringkasan angka kunci (n, Me/x̄, IQR/s, ekstrem)</li>
    <li>Panel 2: Sebaran utama (histogram atau boxplot)</li>
    <li>Panel 3: Perbandingan kelompok / tren waktu</li>
    <li>Panel 4: Catatan anomali dan simpulan aksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Papan ringkas efektif menyatukan teks pendek, tabel inti, dan maksimal 3 grafik saling melengkapi dalam satu pandangan mata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari pertanyaan utama audiens, pilih tepat 1 grafik untuk menjawab setiap sub-pertanyaan, lalu susun dari kiri-atas (ringkasan) ke kanan-bawah (detail &amp; tindak lanjut).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan bulanan layanan pelanggan memuat: kartu KPI (n=1.240 tiket, median waktu selesai 4,2 jam), histogram waktu selesai, boxplot perbandingan 3 tim, dan 2 kalimat tindak lanjut untuk tim dengan ekor terpanjang. Latihan: rancang susunan 4 panel untuk laporan hasil belajar satu semester.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan papan ringkas statis; pembuatan dashboard interaktif web berada di bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh alat Bab 2 hingga Bab 10 ke satu produk komunikasi. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjejalkan 10 grafik berbeda warna ke satu halaman hingga tak ada satu pun pesan yang menonjol.</p>

  </details>

  <details>
  <summary><h3>B. Menjaga konsistensi skala, warna, dan pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan disiplin visual lintas panel agar pembaca tidak harus belajar ulang arti warna atau satuan di tiap grafik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu warna selalu mewakili kategori yang sama di seluruh panel</li>
    <li>Aturan pembulatan angka konsisten (misal 1 atau 2 desimal)</li>
    <li>Konsistensi ejaan satuan (Rp juta, menit, kg)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi lintas panel memangkas beban kognitif pembaca dan mencegah salah identifikasi kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat palet warna tetap (kamus warna) di awal penyusunan papan ringkas sebelum membuat panel kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 'Tim A' berwarna biru di histogram tetapi berwarna merah di boxplot berdampingan, pembaca hampir pasti salah membaca kesimpulan. Latihan: audit dua grafik dalam satu laporan untuk memeriksa keseragaman satuan dan pembulatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak statis dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas disiplin Bab 4A dan Bab 9D ke tingkat dokumen multi-panel. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai warna acak berbeda untuk entitas yang sama di dua grafik bersebelahan.</p>

  </details>

  <details>
  <summary><h3>C. Menulis judul berbasis temuan (action title)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti judul deskriptif pasif dengan kalimat ringkas yang menyoroti temuan utama setiap grafik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Judul pasif: 'Histogram Waktu Tunggu'</li>
    <li>Judul berbasis temuan: '75% Pelanggan Dilayani di Bawah 6 Menit, Ekor Hingga 28 Menit'</li>
    <li>Kewajiban menjaga netralitas tanpa melebih-lebihkan data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Judul yang baik membimbing mata pembaca langsung ke fitur terpenting grafik sambil tetap berlandaskan angka terverifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah label jenis grafik menjadi kalimat singkat 1 baris yang menyertakan angka utama dan tetap akurat secara statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ganti 'Boxplot Penjualan 4 Wilayah' menjadi 'Wilayah Barat Memimpin Median Penjualan (Rp42 jt) dengan Keragaman Terkecil'. Latihan: tulis ulang 2 judul grafik pasif menjadi judul berbasis temuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penulisan komunikasi visual teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan semangat komunikasi jelas Buku 02 Bab 10D. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat judul sensasional yang melebihi bukti angka (misal mengklaim 'bukti mutlak' pada sampel kecil).</p>

  </details>

  <details>
  <summary><h3>D. Menyertakan catatan metodologi dan keterbatasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan blok catatan kaki ringkas yang memuat sumber data, ukuran sampel n, tanggal, konvensi kuartil, dan data hilang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi sumber, waktu tarik data, dan cakupan</li>
    <li>Keterangan berapa nilai hilang atau pencilan terpisah</li>
    <li>Peringatan singkat bila data berupa sampel kecil atau observasional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan metodologi kecil di bagian bawah papan ringkas menjadi jaminan transparansi dan integritas ilmiah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan 1–2 baris catatan di tepi bawah halaman dalam format seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sumber: Sistem Tiket Internal (1–30 Nov 2026), n = 1.240 tiket selesai (18 tiket duplikat dihapus); kuartil memakai konvensi Tukey.' Latihan: tulis catatan kaki serupa untuk papan ringkas hasil panen.</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi ringkas satu halaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketertelusuran data dari Bab 1C dan Bab 8D. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan papan ringkas tanpa tanggal periode atau sumber sehingga tak bisa diverifikasi ulang.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa keterbacaan dalam uji 5 detik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah pembaca pertama kali dapat menangkap topik, temuan utama, dan satu anomali dalam 5 detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pandang pertama tanpa penjelasan lisan</li>
    <li>Penghapusan dekorasi tinta tak perlu (chart junk / grid tebal)</li>
    <li>Pengecekan kecukupan ruang kosong (whitespace)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kesederhanaan visual menekankan bahwa setiap piksel tinta tambahan harus membantu pembacaan data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus bingkai tebal, efek 3D, bayangan dekoratif, dan garis kisi pekat; sisakan label sumbu bersih dan garis data utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah diagram batang 3D mengilap menjadi diagram batang 2D datar dengan label angka bersih segera menghilangkan distorsi sudut pandang dan memotong waktu baca. Latihan: identifikasi 3 elemen 'tinta sia-sia' pada contoh grafik populer.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi keterbacaan desain statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi transisi menuju daftar kesalahan umum eksplorasi Bab 12. Sumber: Tukey (1977, Bab 1–2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan efek 3D, bayangan tebal, dan warna latar ramai sehingga angka inti justru tenggelam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum eksplorasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi tiga jebakan paling merusak dalam EDA (menghapus pencilan tanpa alasan, memanipulasi sumbu, dan menyimpulkan kausalitas dari korelasi) beserta prosedur perbaikannya.</p>

  <details>
  <summary><h3>A. Menghapus pencilan tanpa alasan dan jejak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi bias pembersihan data (cherry-picking) ketika nilai ekstrem dibuang semata karena mengganggu pola harapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak penurunan semu varians dan simpangan baku</li>
    <li>Mengapa nilai sah ekstrem wajib dipertahankan atau dilaporkan ganda</li>
    <li>Perbedaan membersihkan salah ketik vs. memalsukan tampilan data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghapusan pengamatan yang sah tanpa justifikasi ilmiah merupakan bentuk bias seleksi yang dapat membalik kesimpulan bisnis atau penelitian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu audit log sumber asli dan jalankan analisis sensitivitas ganda (Bab 8C) alih-alih menghapus permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji daya tahan komponen, membuang 2 sampel yang patah sangat cepat ('karena merusak rata-rata') menyembunyikan risiko cacat produksi yang membahayakan keselamatan. Latihan: tulis perbaikan etis untuk laporan yang diam-diam membuang 3 hari data penjualan terburuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Etika eksplorasi data dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan aturan Bab 7 dan Bab 8. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan pengamatan yang bertentangan dengan dugaan awal peneliti.</p>

  </details>

  <details>
  <summary><h3>B. Memilih sumbu menyesatkan dan memotong nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali empat taktik distorsi visual: memotong sumbu nol diagram batang, sumbu ganda tak proporsional, skala terbalik, dan lebar batang tidak seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib mulai dari 0 pada diagram batang</li>
    <li>Bahaya grafik garis ganda dengan dua sumbu Y bebas</li>
    <li>Distorsi luas pada grafik ikon/piktogram berskala 2D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distorsi visual muncul ketika rasio ukuran geometris pada gambar (panjang, tinggi, luas) tidak lagi sebanding dengan rasio angkanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa faktor pembohongan sederhana: bandingkan rasio (tinggi visual A / tinggi visual B) terhadap (nilai angka A / nilai angka B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pendapatan naik dari Rp100 jt ke Rp105 jt (+5%), tetapi bila diagram batang memotong sumbu Y di Rp95 jt, tinggi visualnya menjadi 10 vs. 5 (terlihat naik 100%, 20× lebih besar dari kenaikan asli!). Latihan: identifikasi faktor distorsi bila ikon mobil diperbesar 2 kali panjang dan 2 kali tinggi (luas menjadi 4 kali!).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit distorsi grafik dua dimensi statis.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pemeriksaan sumbu Bab 1C dan Bab 5B. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan diagram batang dengan sumbu Y terpotong hanya agar perbedaan tipis tampak dramatis.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sebab-akibat dari korelasi visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit klaim kausal berlebihan pada laporan berita atau presentasi yang hanya bersandar pada grafik sebar atau tren sejajar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi semu (spurious correlation) akibat tren waktu bersama</li>
    <li>Kehadiran peubah perancu (confounding)</li>
    <li>Arah kausalitas terbalik yang belum disingkirkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian bentuk dua grafik garis sepanjang waktu atau kemiringan diagram sebar hanya membuktikan asosiasi, bukan sebab-akibat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemukan kata 'menyebabkan', 'memicu', atau 'berdampak langsung' di atas grafik observasional, ganti menjadi 'berasosiasi dengan' atau 'cenderung bergerak sejalan dengan'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grafik tren menunjukkan peningkatan pembelian ponsel pintar berbarengan dengan peningkatan jumlah kafe kopi sepanjang 2010–2020; tidak berarti ponsel pintar menyebabkan orang membuka kafe kopi (keduanya didorong urbanisasi dan daya beli). Latihan: ubah dua klaim kausal berita menjadi pernyataan asosiasi yang akurat.</p>

  <h4>Batas Cakupan</h4>
  <p>Penalaran statistik observasional tingkat S1 awal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kembali prinsip Bab 6D dalam bentuk audit kesalahan. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim hubungan sebab-akibat langsung hanya dari kemiripan dua kurva tren tahunan.</p>

  </details>

  <details>
  <summary><h3>D. Prosedur perbaikan grafik empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rutinitas koreksi cepat sebelum menyetujui publikasi suatu grafik eksploratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: kembalikan sumbu Y batang ke 0 dan seragamkan skala panel</li>
    <li>Langkah 2: periksa apakah ada pencilan terbuang tanpa catatan</li>
    <li>Langkah 3: ganti klaim kausal dengan bahasa asosiasi tepat</li>
    <li>Langkah 4: lengkapi judul, satuan, n, dan sumber</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat langkah koreksi cepat mengubah grafik manipulatif menjadi alat komunikasi ilmiah yang jujur dan akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit tiap grafik baru dengan daftar periksa 4 langkah lalu simpan versi finalnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grafik batang 'Tren Nilai' terpotong di 70 dengan judul 'Program Baru Mendongkrak Nilai': perbaiki sumbu mulai 0, cek n=25, tambahkan kelompok pembanding bila ada, dan ubah judul menjadi 'Nilai Rata-Rata Naik dari 74 ke 78 Setelah Satu Semester'. Latihan: terapkan 4 langkah pada satu grafik media sosial.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu visualisasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kelulusan sebelum memasuki blok latihan Bab 13–15. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercantik warna grafik sambil membiarkan sumbu terpotong dan judul bias tetap utuh.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil audit grafik sebelum dan sesudah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan temuan cacat visual, dampak menyesatkannya, dan perbaikan konkret dalam tabel ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format 3 kolom: Cacat Awal, Dampak Salah Tafsir, Perbaikan</li>
    <li>Contoh dokumentasi audit 2 grafik</li>
    <li>Pentingnya menjaga arsip revisi bagi tim redaksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi sebelum–sesudah mengajarkan standar kualitas grafis secara langsung kepada pembaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat angka rasio distorsi atau jumlah data yang sempat hilang sebagai bukti objektif perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris audit: 'Sumbu Y batang mulai 95 | Kenaikan 5% terlihat 100% | Atur ulang sumbu Y mulai 0 sehingga tinggi batang 100 vs. 105 proporsional.' Latihan: tulis baris audit serupa untuk kasus penghapusan 2 titik ekstrem.</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi audit sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketelitian kritik untuk latihan Bab 13–14 dan Bab 18. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perbaikan diam-diam tanpa mencatat pelajaran apa yang menyebabkan distorsi awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan membaca histogram</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpadu ini mengasah keterampilan membaca bentuk sebaran, lokasi puncak, kemencengan, lebar bin, dan konsistensi frekuensi pada enam paket soal histogram.</p>

  <details>
  <summary><h3>A. Soal histogram simetris unimodal dan sebaran seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca puncak, rentang, perkiraan pusat, dan kesimpulan simetri dari dua histogram simetris berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi berimbang kiri–kanan pada lonceng</li>
    <li>Perbandingan dengan batang mendatar pada sebaran seragam</li>
    <li>Menentukan interval kelas modus dan kelas median</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada histogram simetris unimodal, kelas median dan kelas modus umumnya berimpit di kelas tengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total N = Σf_j, cari N/2 untuk kelas median, lalu periksa keseimbangan batang di kiri dan kanan puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram simetris (N=50): [3, 7, 15, 15, 7, 3] pada kelas lebar 5 dari 50–80. Puncak ganda bersebelahan di 60–65 dan 65–70, median tepat di batas 65,0, dan rata-rata = 65,0. Latihan: bandingkan dengan histogram seragam [10, 10, 10, 10, 10] pada rentang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pembacaan bentuk tanpa perhitungan uji normalitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan langsung Bab 2A dan Bab 2E. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut dua batang puncak bersebelahan sama tinggi sebagai sebaran 'bimodal dua subpopulasi' padahal keduanya membentuk satu dataran tengah.</p>

  </details>

  <details>
  <summary><h3>B. Soal histogram menceng kanan dan menceng kiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan arah kemencengan, posisi relatif x̄ vs. Me, dan pasangan ukuran terbaik dari dua tabel histogram asimetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi ekor panjang kanan vs. kiri</li>
    <li>Prediksi arah selisih x̄ − Me tanpa menghitung rata-rata penuh</li>
    <li>Pemilihan pasangan (Me, IQR) yang tepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Histogram menceng selalu menggeser rata-rata ke arah ekor memanjang melebihi posisi median.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kelas modus (batang tertinggi) → cari kelas median (posisi N/2) → identifikasi ujung ekor terjauh → putuskan arah menceng.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram menceng kiri (N=40): kelas 40–49 (f=1), 50–59 (f=2), 60–69 (f=5), 70–79 (f=12), 80–89 (f=20). Ekor panjang ke kiri, kelas modus di 80–89, kelas median di 70–79 (posisi 20 jatuh di F_kum=20 → tepi atas 79,5), sehingga x̄ < Me < Mo. Latihan: sketsakan padanan menceng kanannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Penalaran arah sebaran tingkat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji integrasi Bab 2B dan Buku 02 Bab 1D. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Terbalik menyebut histogram dengan batang tertinggi di kanan sebagai 'menceng kanan'.</p>

  </details>

  <details>
  <summary><h3>C. Soal histogram campuran bimodal dan berekor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri campuran dua kelompok (bimodal) serta keberadaan kelas terisolasi di ujung kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah nol memisahkan dua kelompok utama</li>
    <li>Kewaspadaan memakai satu rata-rata gabungan</li>
    <li>Rekomendasi pemecahan grafik menurut kategori</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan dua bukit jelas berjarak lebar merupakan sinyal kuat agar data dipisahkan berdasarkan faktor pembeda (misal shift, ukuran produk, atau kelas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat lokasi kedua puncak, panjang celah kosong, dan proporsi pengamatan di masing-masing bukit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram durasi pesanan (N=60) memuncak di 10–15 mnt (f=22) dan 40–45 mnt (f=18) dengan kelas 25–30 mnt kosong (f=0). Rata-rata ≈ 27 mnt justru jatuh di wilayah kosong! Latihan: usulkan hipotesis operasional untuk menjelaskan dua kelompok pesanan itu.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis visual deskriptif tanpa pemodelan campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji materi Bab 2C secara kontekstual. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'nilai rata-rata 27 menit' sebagai waktu khas padahal tidak satu pun pesanan berada di rentang 25–30 menit.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur ketiga paket histogram</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kunci pembacaan (N, bentuk, kelas median, kelas modus, arah x̄ vs. Me, rekomendasi ukuran) dalam satu tabel pembahasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi jumlah Σf_j untuk tiap soal</li>
    <li>Pengecekan posisi kelas median vs. puncak</li>
    <li>Alasan konsisten mengapa (Me, IQR) atau (x̄, s) dipilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pembahasan seragam melatih keakuratan pemeriksaan mandiri langkah demi langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan setiap jawaban Anda dengan 4 indikator: total N benar, arah menceng benar, kelas median tepat, ukuran utama sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan kunci: Soal A (simetris, N=50, pusat=65, pakai x̄ dan s), Soal B (menceng kiri, N=40, Me=79,5, pakai Me dan IQR), Soal C (bimodal, N=60, pisahkan dua kelompok sebelum merangkum). Latihan: tulis satu kalimat simpulan audiens non-teknis untuk masing-masing soal.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan latihan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan disiplin audit jawaban sesuai Bab 2E. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada label 'menceng' saja tanpa menuliskan implikasi pemilihan ukuran pusatnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memilih lebar bin yang optimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akibat penggunaan terlalu sedikit bin (k=2) vs. terlalu banyak bin (k=30) pada dataset n = 60.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung saran awal Sturges 1 + 3,322·log₁₀(60)</li>
    <li>Analisis kehilangan bentuk pada k=2</li>
    <li>Analisis munculnya derau acak palsu pada k=30</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar bin terbaik menampilkan pola makro tanpa menenggelamkan struktur lokal yang bermakna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan panduan k = ⌈1 + 3,322·log₁₀(n)⌉ lalu sesuaikan ke lebar kelas bulat yang nyaman dibaca (kelipatan 2, 5, atau 10).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 60: log₁₀(60) ≈ 1,778 → k ≈ 1 + 5,91 = 6,91 → 7 kelas. Pada rentang data 15–85 (R = 70), lebar kelas ideal adalah p = 10 (7 kelas tepat: 15–25, ..., 75–85). Latihan: tentukan saran k dan lebar kelas p bulat untuk n = 120 dengan rentang R = 48.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik Sturges dasar tanpa algoritma adaptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2D secara langsung pada kasus baru. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih lebar kelas ganjil rumit seperti 7,34 yang membuat sumbu sulit dibaca manusia.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa pola skala frekuensi vs. skala densitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kemampuan membaca tinggi batang secara benar ketika satu kelas digabung menjadi dua kali lebih lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kerapatan (densitas) = frekuensi relatif / lebar kelas</li>
    <li>Verifikasi luas batang = tinggi × lebar = proporsi</li>
    <li>Contoh koreksi visual kelas gabungan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada histogram dengan lebar kelas tak seragam, mata manusia menilai luas batang, sehingga tinggi batang wajib dibagi lebar kelasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d_j = (f_j / N) / p_j untuk tiap kelas lalu verifikasi Σ(d_j · p_j) = 1,00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas 0–10 (f=10, p=10) dan kelas gabungan 10–30 (f=20, p=20) dari N=30 memiliki proporsi 1/3 dan 2/3. Tinggi densitas keduanya sama persis: (1/3)/10 = 0,0333 dan (2/3)/20 = 0,0333 (sebaran sebenarnya datar!). Bila diplot tinggi mentah, kelas kedua tampak dua kali lebih padat secara palsu. Latihan: hitung tinggi densitas bila f=[5, 15, 20] pada p=[5, 10, 20].</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip dasar skala densitas histogram.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan kaidah penting Bab 2A sebelum masuk ke latihan boxplot Bab 14. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca sumbu tegak histogram skala densitas seolah-olah itu adalah angka jumlah orang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan boxplot</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan lima angka penting, deteksi pencilan pagar 1,5·IQR, perbandingan dua kelompok sejajar, dan audit kesesuaian boxplot terhadap data aslinya.</p>

  <details>
  <summary><h3>A. Soal boxplot satu kelompok dan identifikasi pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lima angka penting, menghitung kedua pagar Tukey, dan menentukan ada tidaknya titik pencilan dari satu dataset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan data dan konvensi Tukey</li>
    <li>Panjang kotak IQR dan ujung kumis nyata</li>
    <li>Daftar titik di luar pagar dalam dan luar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap boxplot satu kelompok harus dapat ditelusuri balik ke angka Min, Q_1, Me, Q_3, Maks, dan kedua batas pagarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan → tentukan Q_2, Q_1, Q_3 → hitung IQR → hitung pagar 1,5·IQR dan 3·IQR → tentukan ujung kumis dari pengamatan dalam pagar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data lama pengiriman (jam) n=11: [12, 14, 15, 16, 17, 18, 19, 20, 21, 24, 38]. Q_1=15, Me=18, Q_3=21, IQR=6. Pagar atas = 21 + 9 = 30, pagar luar = 21 + 18 = 39. Kumis atas berhenti di 24, titik 38 adalah pencilan ringan (>30 namun <39). Latihan: hitung ulang jika nilai 38 diganti 42.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Tukey untuk satu peubah numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 3 dan Bab 7A–7B. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik ujung kumis atas hingga 30 walaupun tidak ada data bernilai 30.</p>

  </details>

  <details>
  <summary><h3>B. Soal perbandingan boxplot dua kelompok sejajar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan lokasi, penyebaran, simetri, dan risiko ekstrem dua kelompok yang digambar pada sumbu bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan langsung Me_1 vs. Me_2</li>
    <li>Perbandingan IQR_1 vs. IQR_2 dan tumpang tindih kotak</li>
    <li>Penilaian arah ekor masing-masing kelompok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boxplot dua kelompok menjawab secara cepat mana kelompok lebih tinggi, mana lebih konsisten, dan mana memiliki anomali ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 2 baris berisi (n, Min, Q_1, Me, Q_3, Maks, IQR) lalu tulis simpulan perbandingan tiga kalimat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode Belajar Lama (n=25): Q_1=60, Me=68, Q_3=75, IQR=15. Metode Baru (n=25): Q_1=72, Me=78, Q_3=84, IQR=12. Median Metode Baru +10 poin lebih tinggi, keragamannya lebih sempit (12 vs. 15), dan Q_1 Baru (72) sudah melampaui Me Lama (68)! Latihan: tafsirkan kondisi bila satu siswa Metode Baru mendapat skor 35.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan visual deskriptif tanpa uji-t formal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4A–4B ke skenario nyata. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah kedua boxplot memakai skala sumbu yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran membaca histogram bersama boxplot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencocokkan tiga boxplot dengan tiga histogram pasangannya untuk menguji kepekaan terhadap bentuk, ekor, dan dua puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan arah ekor (menceng kanan vs. kiri)</li>
    <li>Pencocokan lebar kotak terhadap lebar bukit utama</li>
    <li>Mendeteksi kasus boxplot simetris namun histogram bimodal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyilangkan histogram dan boxplot melatih pembaca menangkap baik ringkasan kuartil maupun struktur densitas lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa secara berurutan: posisi median terhadap rentang → arah ekor terjauh → adanya celah bimodal di histogram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika histogram simetris memiliki dua puncak di 20 dan 80 serta celah di 50, boxplot pasangannya akan memiliki kotak sangat lebar dan kumis pendek (tidak memperlihatkan lembah tengah). Latihan: cocokkan satu histogram menceng kanan dengan boxplot yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penalaran visual deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kesadaran keterbatasan boxplot dari Bab 3C. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Tukey (1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencocokkan nilai Min dan Maks tanpa memeriksa posisi kotak [Q_1, Q_3] dan median.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan deteksi gambar keliru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit dua kesalahan gambar boxplot yang sering muncul pada tugas mahasiswa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan 1: garis median tidak berada pada koordinat numerik benar</li>
    <li>Kesalahan 2: data di dalam pagar ditandai sebagai pencilan</li>
    <li>Verifikasi balik seluruh angka Bab 14A–14B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan balik sumbu koordinat memastikan setiap segmen kotak proporsional dengan nilainya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiga cek cepat: cek nilai Min–Maks, cek ujung kumis berasal dari data asli, cek posisi titik pencilan di luar pagar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 14A, titik 24 berada di dalam pagar atas 30 sehingga tidak boleh digambar terpisah sebagai pencilan; hanya titik 38 yang terpisah. Pada Bab 14B, lebar kotak Metode Baru (12) harus tepat 80% lebar kotak Metode Lama (15). Latihan: temukan kesalahan jika Q_3=21 tetapi kumis atas tertulis berhenti di 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan dan audit visual manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat standar ketelitian gambar Bab 3E. Sumber: Tukey (1977, Bab 1–2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai proporsi gambar sketsa tangan tanpa mengecek kesesuaian angka sumbunya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa pola tumpang tindih dan simpulan praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kalimat simpulan yang jujur dari perbandingan boxplot dengan memperhatikan tumpang tindih antar-kuartil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan kata 'cenderung' bukan 'pasti semua' bila masih ada tumpang tindih</li>
    <li>Cantumkan perbedaan median dan rasio IQR</li>
    <li>Beri catatan bila terdapat pencilan yang memengaruhi keputusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klaim perbandingan yang akurat selalu mengakui bahwa individu dari kelompok ber-median lebih rendah masih bisa melampaui individu dari kelompok ber-median lebih tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah nilai Maks kelompok bawah melebihi nilai Min/Q_1 kelompok atas sebelum menulis kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 14B, meskipun Metode Baru unggul 10 poin pada median, bila Q_3 Lama (75) masih > Q_1 Baru (72), maka lebih dari 25% siswa Metode Lama mengungguli lebih dari 25% siswa Metode Baru. Latihan: tulis kalimat simpulan seimbang untuk dua kelompok tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi perbandingan visual tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung sebelum soal cerita hasil panen Bab 15. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'semua anggota kelompok B lebih baik daripada kelompok A' hanya karena median B lebih tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pemeriksaan hasil panen</h2></summary>

<p><strong>Catatan:</strong> Bab studi soal cerita ini memandu proses EDA lengkap pada data hasil panen padi (ton/ha) dari dua teknik pemupukan berbeda untuk menemukan pola, memeriksa pencilan sah, dan memberi saran lapangan.</p>

  <details>
  <summary><h3>A. Membaca dan memeriksa kelengkapan data dua teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ukuran sampel, satuan (ton/ha), rentang biologis wajar, dan catatan lapangan untuk 16 petak sawah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi satuan konsisten ton/ha</li>
    <li>Pemastian tidak ada catatan ganda atau kosong</li>
    <li>Identifikasi pengamatan yang menonjol di masing-masing kelompok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan konteks agronomi awal memastikan tidak ada salah konversi kuintal/ha vs. ton/ha.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun data terurut untuk Kelompok Standar (n=8) dan Kelompok Organik (n=8) secara berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil panen (ton/ha): Standar [4,8; 5,0; 5,1; 5,2; 5,3; 5,5; 5,6; 5,9] (n=8); Organik [4,6; 5,0; 5,4; 5,6; 5,8; 6,0; 6,2; 9,4] (n=8). Angka 9,4 ton/ha menonjol jauh di atas lainnya dan harus ditandai untuk investigasi lapangan. Latihan: cek apakah ada kemungkinan salah ketik 4,9 menjadi 9,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset sintetis realistis skala kecil untuk kejelasan perhitungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin validasi data Bab 1C dan Bab 8A. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan rata-rata kedua teknik tanpa memeriksa apakah semua petak memakai satuan ton/ha yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menggambar boxplot berdampingan dan menghitung pagar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ringkasan lima angka dan pagar 1,5·IQR kedua teknik lalu menggambar boxplot pada satu sumbu bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima angka lengkap Standar dan Organik</li>
    <li>Uji pagar Tukey pada angka 9,4 ton/ha</li>
    <li>Visualisasi sejajar pada rentang sumbu 4–10 ton/ha</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plot sejajar langsung menyingkap keunggulan median Organik sekaligus memisahkan titik ekstrem 9,4 ton/ha dari badan utama kotak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konvensi kuartil Tukey secara konsisten pada kedua kelompok dan cantumkan nilai pagar di catatan gambar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Standar: Min=4,8, Q_1=5,05, Me=5,25, Q_3=5,55, Maks=5,9, IQR=0,50 (tanpa pencilan). Organik: Min=4,6, Q_1=5,20, Me=5,70, Q_3=6,10, Maks=9,4, IQR=0,90; pagar atas = 6,10 + 1,35 = 7,45 → titik 9,4 terdeteksi sebagai pencilan (pagar luar 8,80 → pencilan ekstrem!). Latihan: gambar sketsa boxplot kedua teknik pada satu garis sumbu 4,5–9,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Tukey untuk sampel kecil n = 8 per kelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, Bab 4A, dan Bab 7A–7B. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar ujung kumis atas Organik hingga 9,4 sehingga menyembunyikan status pencilan ekstremnya.</p>

  </details>

  <details>
  <summary><h3>C. Menemukan pola dan menyelidiki petak 9,4 ton/ha</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan analisis ganda (dengan dan tanpa petak 9,4) untuk menilai apakah keunggulan Organik hanya disebabkan satu petak ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Investigasi lapangan petak ekstrem (apakah salah catat atau perlakuan khusus)</li>
    <li>Perbandingan rata-rata &amp; s dengan n=8 vs. n=7</li>
    <li>Kestabilan median dan IQR terhadap keberadaan 9,4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis ganda menjawab pertanyaan petani dengan tegas: apakah teknik baru memang lebih baik secara umum atau hanya beruntung sekali?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung x̄, s, Me pada kedua skenario dan cantumkan temuan investigasi lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Standar (n=8): x̄=5,30, Me=5,25, s=0,35. Organik (n=8): x̄=6,00, Me=5,70, s=1,47. Tanpa 9,4 (n=7): x̄=5,51, Me=5,60, s=0,56. Terlihat jelas bahkan TANPA petak 9,4, teknik Organik masih unggul +0,21 hingga +0,35 ton/ha di pusat sebaran! Latihan: periksa apakah keragaman Organik (s=0,56) tetap sedikit lebih lebar dari Standar (0,35).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi deskriptif eksploratif tanpa uji-t dua sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan protokol Bab 8B–8C secara utuh. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus 9,4 tanpa mengecek bahwa petak itu mungkin mendapat sumber air terbaik.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan rekomendasi uji coba lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan simpulan berimbang dan rencana tindak lanjut praktis bagi kelompok tani.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan keunggulan lokasi Organik (+0,45 ton/ha pada median)</li>
    <li>Catatan keragaman lebih lebar dibanding Standar</li>
    <li>Saran verifikasi khusus pada petak 9,4 ton/ha sebelum replikasi luas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi EDA selalu membedakan bukti awal yang menjanjikan dari kepastian skala besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun 1 kalimat temuan utama, 1 kalimat catatan anomali, dan 1 saran uji coba tahap berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknik Organik menunjukkan median lebih tinggi (5,70 vs. 5,25 ton/ha) namun dengan keragaman sedikit lebih lebar (IQR 0,90 vs. 0,50). Sebelum diadopsi penuh, disarankan memeriksa catatan irigasi dan varietas pada petak 9,4 ton/ha serta mengulang uji pada lahan yang lebih luas musim depan. Latihan: ubah simpulan bila ternyata 9,4 terbukti salah timbang 5,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Saran agronomis kontekstual berbasis EDA.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kemampuan baca grafik dan komunikasi keputusan Bab 11C. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'teknik organik dijamin menghasilkan 9,4 ton/ha' dari satu petak ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil arsip pemeriksaan lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan tabel perbandingan final, status pencilan, dan catatan metodologi dalam format satu lembar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas n, x̄, Me, s, IQR, Status Pencilan</li>
    <li>Log audit petak 9,4 ton/ha</li>
    <li>Kesiapan data diteruskan ke uji beda formal (Rumpun 04)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi rapi memastikan data lapangan dapat langsung digunakan oleh peneliti berikutnya tanpa kehilangan konteks anomali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan tanggal panen, satuan ton/ha, dan catatan hasil verifikasi lapangan tepat di bawah tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris arsip: 'Organik (n=8): x̄=6,00, Me=5,70, s=1,47, IQR=0,90; 1 pencilan ekstrem (9,4 ton/ha, menunggu verifikasi ulang timbangan); Organik tanpa pencilan (n=7): x̄=5,51, Me=5,60, s=0,56.' Latihan: tambahkan baris perbandingan selisih median kedua teknik.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsip analisis eksploratif satu halaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup soal cerita dan membuka pendalaman taksiran bentuk Bab 16. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menuliskan status verifikasi akhir dari nilai ekstrem 9,4 ton/ha.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir bentuk sebaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penalaran cepat untuk menaksir bentuk sebaran hanya dari tabel ringkasan angka (x̄, Me, s, IQR, Min, Maks) ketika grafik aslinya belum tersedia.</p>

  <details>
  <summary><h3>A. Menaksir arah kemencengan dari (x̄ − Me) / s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan indeks kemencengan cepat Pearson untuk memperkirakan arah dan tingkat ketidaksimetrian sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus indeks cepat: Sk ≈ 3(x̄ − Me) / s</li>
    <li>Batas praktis: |Sk| < 0,2 hampir simetris; > 0,5 menceng jelas</li>
    <li>Arah tanda positif (kanan) vs. negatif (kiri)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kemencengan Pearson kedua didefinisikan sebagai Sk_2 = 3(x̄ − Me) / s, yang tak bersatuan dan berada dalam rentang teoretis [−3, +3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih x̄ − Me, kalikan 3, lalu bagi dengan s. Gunakan hasilnya sebagai prediksi awal sebelum melihat histogram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data gaji Buku 02 Bab 18 (x̄=8,58, Me=6,35, s=7,43): Sk_2 = 3(2,23)/7,43 = +0,90 (menceng kanan kuat!). Pada data hasil panen Standar (x̄=5,30, Me=5,25, s=0,35): Sk_2 = 3(0,05)/0,35 = +0,43 (menceng ringan ke kanan). Latihan: hitung Sk_2 untuk x̄=40, Me=48, s=12.</p>

  <h4>Batas Cakupan</h4>
  <p>Indikator heuristik; dapat gagal pada sebaran bimodal atau berbentuk U.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani statistik numerik Buku 02 kembali ke bentuk visual Buku 03. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Sk_2 ≈ 0 mutlak menjamin grafik berbentuk lonceng unimodal (bisa saja dua puncak simetris!).</p>

  </details>

  <details>
  <summary><h3>B. Menaksir ketebalan ekor dari rasio IQR / s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan patokan rasio IQR/s ≈ 1,35 (Normal) untuk menilai apakah data berekor tipis, Normal, atau berekor berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio IQR/s jauh di atas 1,5 → indikasi seragam/ekor tipis</li>
    <li>Rasio IQR/s ≈ 1,35 → mendekati bentuk lonceng Normal</li>
    <li>Rasio IQR/s jauh di bawah 1,0 → ekor berat atau pencilan kuat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran Normal berlaku IQR ≈ 1,349σ; pada sebaran Seragam kontinu berlaku IQR/σ = 0,5 / (1/√12) ≈ 1,732.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio IQR / s lalu cocokkan dengan tiga patokan (1,73 datar; 1,35 lonceng; < 1,0 ekor berat/pencilan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data gaji (n=12): IQR=1,35 dan s=7,43 sehingga IQR/s = 0,18 (≪ 1,0 → ekor kanan sangat berat akibat 1 nilai ekstrem!). Tanpa pimpinan (n=11): IQR/s mendekati 1,35 (hampir simetris). Latihan: evaluasi bentuk sebaran bila IQR=30 dan s=18.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik pembanding cepat; bukan pengganti uji kurtosis formal.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cek rasio dari Buku 02 Bab 16B ke klasifikasi visual. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda bahaya rasio IQR/s < 0,8 saat menyimpulkan sebaran mendekati Normal.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali batasan domain dari jarak Min–Q_1 vs. Q_3–Maks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan lima angka penting untuk mendeteksi efek batas lantai (nol), batas langit-langit (100), dan asimetri ekor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak bawah Q_1 − Min sangat sempit dibanding Maks − Q_3 → efek lantai &amp; ekor kanan</li>
    <li>Jarak atas Maks − Q_3 sangat sempit dibanding Q_1 − Min → efek langit-langit &amp; ekor kiri</li>
    <li>Pemeriksaan kasar apakah data mungkin memuat nilai ekstrem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan rasio (Maks − Q_3) terhadap (Q_1 − Min) melengkapi selisih median (Q_3 − Me) vs. (Me − Q_1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua panjang ekor terlebih dahulu sebelum menyimpulkan simetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada waktu tunggu loket: Min=0, Q_1=2, Me=4, Q_3=7, Maks=35. Ekor bawah hanya 2 menit (terhalang batas nol), sedangkan ekor atas 28 menit (14× lebih panjang!) → menceng kanan tegas. Latihan: tafsirkan (Min=15, Q_1=82, Me=90, Q_3=95, Maks=100).</p>

  <h4>Batas Cakupan</h4>
  <p>Penaksiran deskriptif dari lima angka penting.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan keterampilan membaca boxplot Bab 3B dari angka mentahnya saja. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat selisih Q_3 − Me dan Me − Q_1 sama lalu langsung mengira kedua ekornya juga simetris.</p>

  </details>

  <details>
  <summary><h3>D. Mengetahui batas tebakan: apa yang tidak terlihat dari ringkasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga fitur visual yang bisa tersembunyi walaupun x̄, Me, s, IQR, Min, dan Maks sudah diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bimodalitas atau multi-puncak</li>
    <li>Celah kosong besar di antara dua gugus</li>
    <li>Digit heaping (penumpukan pembulatan angka tertentu)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan angka selalu memampatkan informasi; dua histogram sangat berbeda bisa berbagi statistik ringkas identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selalu pengingat di laporan taksiran angka: 'Taksiran bentuk ini wajib dikonfirmasi melalui histogram atau dotplot bila data mentah tersedia.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh klasik: skor 0–100 yang terbagi rata 50% di 30 dan 50% di 70 memiliki x̄=50, Me=50, s=20 — mirip sebaran lonceng Normal(50, 20), padahal tidak satu pun siswa bernilai 50! Latihan: sebutkan satu cara cepat mendeteksi efek pembulatan angka 0 dan 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Penegasan literasi statistik kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kembali pelajaran Kuartet Anscombe Bab 1A. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Merasa yakin seratus persen terhadap bentuk lonceng hanya karena x̄ = Me dan Sk_2 = 0.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menaksir bentuk dari tiga tabel ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prediksi bentuk sebaran (simetris, menceng kanan, menceng kiri, ekor berat) dari tiga set statistik ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung Sk_2 dan rasio IQR/s untuk tiap set</li>
    <li>Bandingkan ekor bawah (Q_1−Min) vs. ekor atas (Maks−Q_3)</li>
    <li>Berikan rekomendasi apakah perlu transformasi log</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran multi-indikator menghasilkan prediksi bentuk yang jauh lebih andal dibanding hanya satu indikator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan ketiga cek (Sk_2, IQR/s, rasio ekor) secara teratur sebelum menarik kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Set 1: x̄=100, Me=99, s=15, IQR=20, Min=62, Maks=140 → Sk_2=+0,20, IQR/s=1,33, ekor (Me − Min vs. Maks − Me) 37 vs. 41 → hampir simetris lonceng. Set 2: x̄=42, Me=25, s=48, IQR=22, Min=2, Maks=260 → Sk_2=+1,06, IQR/s=0,46, ekor (Me − Min vs. Maks − Me) 23 vs. 235 → menceng kanan berat (rekomendasi cek log₁₀!). Latihan: analisis Set 3 (x̄=72, Me=78, s=14, IQR=18, Min=22, Maks=98).</p>

  <h4>Batas Cakupan</h4>
  <p>Prediksi awal sebelum verifikasi grafik nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 16A–16C menjadi prosedur diagnostik lengkap. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Tukey (1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada perbandingan x̄ dan Me saja tanpa memeriksa rasio IQR/s dan kedua ekornya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran kesimpulan dari data agregat publik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaudit berita atau laporan yang hanya merilis x̄, Me, Min, dan Maks tanpa grafik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai potensi keberadaan pencilan besar dari selisih x̄ − Me</li>
    <li>Mewaspadai angka ekstrem tersembunyi bila hanya Min–Maks yang ditulis</li>
    <li>Menulis catatan keterbatasan pembacaan data sekunder</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat data mentah tidak tersedia, heuristik Bab 16 menjadi satu-satunya perisai kritis terhadap laporan ringkas yang berpotensi bias.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan dua cek cepat: apakah x̄ jauh dari Me, dan apakah salah satu ekor (Maks − Me atau Me − Min) jauh lebih panjang?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berita menyebut 'rata-rata harga rumah Rp1,8 M dengan median Rp950 jt'. Selisih hampir 2 kali lipat langsung menandakan ekor kanan panjang berisi properti mewah. Latihan: nilai laporan 'rata-rata waktu tunggu 12 menit, median 11 menit, maks 180 menit'.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi literasi berita dan laporan sekunder.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum menyusun tabel panduan pola Bab 17. Sumber: Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima angka rata-rata tunggal dari laporan publik seolah-olah seluruh populasi berpusat di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel pola dan maknanya</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh pola visual utama Buku 03 (histogram, boxplot, diagram sebar, diagram batang 100%, dan transformasi) ke dalam matriks diagnostik siap pakai.</p>

  <details>
  <summary><h3>A. Kolom pola visual dan ciri pembeda utamanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun katalog baku nama pola visual beserta deskripsi ringkas ciri grafis masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola univariat: simetris, menceng kanan/kiri, bimodal, ekor berat, seragam</li>
    <li>Pola bivariat: linear positif/negatif, lengkung, tanpa arah, klaster</li>
    <li>Pola kategorik: sejajar (bebas) vs. bergeser tajam (berasosiasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks pola menyatukan kosakata baku agar tim analis dan penulis laporan menggunakan istilah yang seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom: Jenis Grafik, Nama Pola, Ciri Visual Kunci, dan Ukuran Pendamping Terbaik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Histogram | Menceng kanan | Ekor panjang ke kanan, x̄ > Me | (Me, IQR) atau cek log; Diagram sebar | Lengkung U terbalik | Naik lalu turun tajam | Jangan pakai korelasi lurus r. Latihan: lengkapi baris untuk Boxplot dan Batang Bertumpuk 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan pola dua dimensi tingkat S1 dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum kosakata visual Bab 2 hingga Bab 9. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah kabur seperti 'grafik aneh' atau 'tidak rata' tanpa merinci arah dan ciri utamanya.</p>

  </details>

  <details>
  <summary><h3>B. Kolom tafsiran awal dan langkah tindak lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan setiap pola visual ke tafsiran substantif yang tepat serta satu tindakan pemeriksaan berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bimodal → cari variabel pengelompokan yang memisahkan dua bukit</li>
    <li>Pencilan jauh → audit log sumber + analisis ganda</li>
    <li>Tren kuat bivariat → periksa kemungkinan peubah perancu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pola dalam EDA adalah petunjuk investigasi, bukan titik berhenti akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom 'Tafsiran Awal' dan 'Tindakan Lanjutan' pada matriks pola Bab 17A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pola 'Pencilan di luar 3·IQR': Tafsiran awal = mungkin salah input atau kejadian khusus sah; Tindakan lanjutan = cek sumber asli, buat log keputusan, sajikan laporan ganda. Latihan: lengkapi kolom tindakan untuk 'Histogram banyak batang kosong di sumbu tengah'.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan diagnostik kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan prinsip Bab 1D, Bab 6D, dan Bab 8. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penyebab tunggal pasti dari satu pola tanpa menyusun langkah verifikasi.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian matriks pada satu proyek nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan pengisian matriks pola untuk empat temuan EDA berbeda dalam satu proyek evaluasi toko ritel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Temuan 1: distribusi transaksi harian menceng kanan</li>
    <li>Temuan 2: komplain kategori tagihan tinggi di telepon</li>
    <li>Temuan 3: hubungan diskon dan volume melengkung menjenuh</li>
    <li>Temuan 4: satu hari lonjakan ekstrem akhir tahun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengisi satu matriks ringkas di akhir fase EDA memudahkan presentasi temuan kepada pemangku kepentingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi keempat temuan dalam satu tabel rapi tanpa mencampur klaim sebab-akibat sebelum uji lanjutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Temuan 3: Diagram sebar | Lengkung naik lalu melandai | Diskon > 30% tidak lagi menambah volume sebanding | Cek margin laba per tingkat diskon. Latihan: lengkapi pengisian untuk Temuan 1, 2, dan 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh sintetis lintas departemen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat kerja siap pakai untuk kajian kasus Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan daftar grafik berderet tanpa tabel sintesis yang menghubungkan pola dengan tindakan bisnis.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kelengkapan dan bebas bias pada tabel pola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tabel sintesis pola agar seluruh klaim didukung bukti numerik, netral, dan mencantumkan batasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan tiap baris memiliki angka n atau metrik pendukung</li>
    <li>Ganti kata kausal dengan bahasa asosiasi/dugaan kerja</li>
    <li>Periksa konsistensi istilah dengan grafik di atasnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit akhir mencegah ketidaksinkronan antara apa yang tergambar dan apa yang disimpulkan di tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang setiap baris kolom tafsiran: apakah seorang pengulas skeptis akan menilai klaim itu sebanding dengan bukti visualnya?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim 'Diskon menyebabkan penurunan loyalitas' direvisi menjadi 'Diskon tinggi berasosiasi dengan proporsi keluhan lebih tinggi; perlu diperiksa apakah pembeli diskon berbeda profil.' Latihan: audit dua baris tafsiran buatan sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu dokumen rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin audit Bab 12D. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Freedman, Pisani, &amp; Purves (2007, Bab 3 &amp; 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin pernyataan umum yang tidak menyebutkan angka atau konteks dataset spesifiknya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa keterbacaan pola untuk laporan akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan ringkasan prioritas 3 temuan paling penting dari matriks pola untuk membuka Bab 18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan 3 temuan berdampak terbesar (bukan seluruh baris)</li>
    <li>Pengurutan dari pola utama menuju anomali khusus</li>
    <li>Format transisi menuju kajian kasus penjualan bulanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memprioritaskan 3 temuan utama menjaga fokus pembaca pada wawasan paling berharga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiga baris teratas dengan label Prioritas 1, 2, 3 berdasarkan dampak praktis dan kejelasan bukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prioritas 1: pola musiman puncak akhir tahun; Prioritas 2: kenaikan keragaman saat promosi; Prioritas 3: anomali satu bulan gangguan pasokan. Latihan: susun satu paragraf pembuka laporan dari tiga prioritas tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan komunikasi eksekutif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 18. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi bobot sama pada seluruh 10 temuan kecil sehingga pesan utama menjadi kabur.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus eksplorasi data penjualan bulanan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alur kerja EDA Buku 03 pada dataset 12 bulan penjualan ritel (juta Rp) yang memuat pola musiman akhir tahun serta satu bulan gangguan pasokan sebagai pencilan bawah.</p>

  <details>
  <summary><h3>A. Membaca dan memvalidasi data penjualan 12 bulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan 12 bulan berurutan, satuan seragam (juta rupiah), serta menandai kejanggalan awal dari urutan kronologis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi n = 12 bulan (Jan–Des) tanpa bulan hilang</li>
    <li>Pemeriksaan konsistensi definisi penjualan bersih</li>
    <li>Identifikasi awal bulan sangat rendah dan sangat tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data deret waktu bulanan harus selalu dibaca dalam urutan kalender terlebih dahulu sebelum diringkas menjadi histogram atau boxplot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel 12 bulan lengkap, hitung total tahunan dan rata-rata awal, lalu tandai bulan dengan simpangan mencolok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan (juta Rp): Jan 118, Feb 120, Mar 124, Apr 72 (gangguan pasokan), Mei 126, Jun 130, Jul 128, Agu 132, Sep 134, Okt 136, Nov 150, Des 198 (promo akhir tahun). Total = Rp1.568 juta. Langsung tampak dua kejadian berbeda: anjlok tajam di Apr (72) dan lonjakan musiman di Des (198). Latihan: cek apakah tren Mei–Okt konsisten naik.</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset sintetis realistis skala tahunan tanpa dekomposisi ARIMA lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan validasi konteks Bab 1C dan Bab 8A. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuat histogram 12 bulan tanpa pernah melihat grafik urutan waktu Jan–Des.</p>

  </details>

  <details>
  <summary><h3>B. Mengeksplorasi dengan grafik garis, boxplot, dan pagar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan tiga tampilan eksploratif: tren kronologis Jan–Des, boxplot lima angka, dan uji pagar Tukey 1,5·IQR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tampilan 1: tren naik halus + jatuh Apr + lonjakan Nov–Des</li>
    <li>Tampilan 2: lima angka penting data terurut</li>
    <li>Tampilan 3: verifikasi status pencilan Apr (72) dan Des (198)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memadukan grafik waktu dengan boxplot membedakan 'tren musiman' dari 'kejadian tunggal tak terduga'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan 12 data: [72, 118, 120, 124, 126, 128, 130, 132, 134, 136, 150, 198]; hitung Q_1, Me, Q_3, IQR, dan pagar Tukey.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data terurut (n=12): Q_1=122, Me=129, Q_3=135, IQR=13. Pagar bawah = 122 − 19,5 = 102,5; pagar atas = 135 + 19,5 = 154,5. Baik Apr (72 < 102,5) maupun Des (198 > 154,5) terdeteksi sebagai pencilan dengan penyebab sangat berbeda! Latihan: hitung ulang rata-rata dan simpangan baku pada n=12 vs. n=10 (tanpa Apr &amp; Des).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Tukey untuk 12 pengamatan bulanan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3, Bab 7A, dan Bab 8A dalam satu kajian nyata. Sumber: Tukey (1977, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan seluruh bulan Apr–Des sama-sama 'kesalahan data' hanya karena keduanya melewati pagar 1,5·IQR.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan pola musiman vs. anomali operasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan keputusan bisnis antara kejadian operasional (Apr: gangguan pasokan) dan pola kalender berulang (Des: promo akhir tahun).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total tahunan tetap Rp1.568 juta (x̄ = Rp130,67 jt)</li>
    <li>Kinerja normal 10 bulan di luar Apr &amp; Des: x̄ = Rp129,80 jt, Me = Rp129,00 jt</li>
    <li>Estimasi kasar kehilangan omzet Apr ≈ Rp53 juta dibanding tren normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis ganda menjaga akurasi perencanaan operasional harian sekaligus mempertahankan angka aktual untuk pembukuan tahunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bulan anomali terhadap garis tren normal bulan sekitarnya (Mar 124, Mei 126 → harapan Apr ≈ 125).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di luar gangguan Apr dan puncak Des, penjualan 10 bulan sangat stabil di kisaran 118–150 jt dengan s ≈ 9,2 jt dan tren naik ~+2 jt/bulan (Mei–Okt). Jika gangguan Apr tak terjadi, omzet tahunan bisa mendekati Rp1.621 juta. Latihan: jelaskan mengapa Des (198) tetap harus dimasukkan ke anggaran persediaan tahun depan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penalaran deskriptif tanpa peramalan runtun waktu formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan sintesis Bab 8C dan Bab 11C. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung target penjualan bulanan rata-rata menggunakan angka Rp130,67 jt tanpa menyiapkan stok khusus menghadapi lonjakan Rp198 jt di Desember.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun papan ringkas laporan satu halaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai papan ringkas eksekutif berisi 4 panel: kartu angka kunci, grafik waktu Jan–Des, boxplot + pagar, dan matriks tindakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Judul berbasis temuan yang akurat dan netral</li>
    <li>Konsistensi satuan Rp juta dan sumbu jelas di seluruh panel</li>
    <li>Pemisahan jelas catatan gangguan pasokan dan promo akhir tahun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Papan ringkas final menggabungkan disiplin visual Bab 11 dengan kejujuran analisis ganda Bab 8C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji 5 detik dan daftar periksa 4 langkah Bab 12D sebelum menetapkan laporan final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Judul utama: 'Penjualan 2026 Mencapai Rp1.568 Juta (Median Rp129 Jt/Bln); Tren Normal Stabil Meski Tertekan Gangguan April (−Rp53 Jt) dan Terdongkrak Desember (+Rp69 Jt)'. Latihan: tambahkan satu catatan kaki metodologi lengkap sesuai format Bab 11D.</p>

  <h4>Batas Cakupan</h4>
  <p>Format tata letak laporan statis satu halaman.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan standar penuh Bab 11 dan Bab 17. Sumber: Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2); Moore, McCabe, &amp; Craig (2021, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu Y grafik penjualan di angka 100 atau menghapus bulan April secara diam-diam dari grafik.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil arsip dan jembatan menuju Rumpun 02</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan verifikasi akhir angka, log keputusan dua pencilan, dan langkah lanjut menuju teori distribusi serta inferensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi total 12 bulan = Rp1.568 juta dan 10 bulan normal = Rp1.298 juta</li>
    <li>Log keputusan: Apr (gangguan pasokan), Des (musiman sah)</li>
    <li>Transisi dari EDA Buku 03 menuju pemodelan dan inferensi Rumpun 02–05</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsip penutup menjaga konsistensi bila dataset 2027 kelak ditambahkan untuk perbandingan lintas tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan tabel data mentah utuh beserta catatan definisi, log pencilan, dan ringkasan numerik terverifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi: 118+120+124+72+126+130+128+132+134+136+150+198 = 1.568 (cocok!). 1.568 − 72 − 198 = 1.298 (rata-rata 10 bulan = 129,80 jt, cocok!). Status: selesai dan siap diperluas ke buku visualisasi lanjut maupun inferensi. Latihan: simpan prosedur ini sebagai templat evaluasi tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir eksplorasi visual Buku 03 ke topik lanjutan cabang Statistika. Sumber: Moore, McCabe, &amp; Craig (2021, Bab 1–2); Diez, Çetinkaya-Rundel, &amp; Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengarsipkan log penyebab lonjakan Des dan anjloknya Apr sehingga analis tahun berikutnya mengira keduanya salah input.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Diez, D., Çetinkaya-Rundel, M., &amp; Barr, C. D. (2019). <em>OpenIntro Statistics</em> (Edisi ke-4). OpenIntro.</li>
<li>Freedman, D., Pisani, R., &amp; Purves, R. (2007). <em>Statistics</em> (Edisi ke-4). New York: W. W. Norton &amp; Company.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Tukey, J. W. (1977). <em>Exploratory Data Analysis</em>. Reading, MA: Addison-Wesley.</li>
</ul>
