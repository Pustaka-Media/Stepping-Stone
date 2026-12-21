<h1>ANOVA Faktorial dan Interaksi</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> ANOVA dua faktor seimbang, efek utama, efek interaksi, grafik profil, tabel ANOVA lengkap, uji F, dan tindak lanjut efek sederhana beserta analisis biaya. ANOVA satu arah menjadi milik Buku 25, prinsip perancangan dasar menjadi milik Buku 24, dan rancangan tingkat lanjut (faktorial pecahan, permukaan respons, model acak/campuran) tidak dibahas di sini.</p>

<details>
<summary><h2>Bab 1: Gagasan ANOVA dua faktor</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan rancangan faktorial dua faktor, struktur sel berulangan, model linear efek tetap, serta tiga hipotesis nol yang diuji serentak (Montgomery, 2020, Bab 5).</p>

  <details>
  <summary><h3>A. Keunggulan rancangan faktorial dibanding uji satu-per-satu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa mengubah dua faktor secara bersamaan jauh lebih efisien daripada eksperimen OFAT (one-factor-at-a-time).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mengapa mengubah dua faktor secara bersamaan jauh lebih efisien daripada eksperimen OFAT (one-factor-at-a-time). Setiap pengamatan turut mengestimasi efek utama dan interaksi (Montgomery, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Menguraikan mengapa mengubah dua faktor secara bersamaan jauh lebih efisien daripada eksperimen OFAT (one-factor-at-a-time). Setiap pengamatan turut mengestimasi efek utama dan interaksi (Montgomery, 2020, Bab 5). Bagian ini memadukan faktor a dan b diuji silang pada seluruh kombinasi taraf (a×b) dalam satu percobaan terpadu dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor A dan B diuji silang pada seluruh kombinasi taraf (a×b) dalam satu percobaan terpadu. Metode OFAT gagal mendeteksi interaksi karena hanya satu faktor yang diubah tiap tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji a×b kombinasi taraf secara acak; gunakan seluruh N = a·b·n pengamatan untuk mengestimasi efek A, efek B, dan interaksi AB secara ortogonal pada rancangan seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Percobaan 2×2 (Suhu × Waktu, n = 3, N = 12) langsung menguji kedua faktor dan sinerginya sekaligus; percobaan OFAT terpisah membutuhkan lebih banyak unit untuk presisi serupa. Latihan: Sebutkan berapa kombinasi sel unik pada percobaan 3×2 dan mengapa OFAT tidak dapat menguji interaksi kedua faktor tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas rancangan faktorial lengkap seimbang dua faktor; rancangan faktorial pecahan dibahas pada literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka Buku 26 yang dilanjutkan oleh struktur notasi sel pada Subbab B serta pembahasan efek utama di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melaksanakan eksperimen satu-per-satu lalu menyimpulkan kondisi optimum tanpa pernah menguji kombinasi puncak kedua faktor.</p>
  </details>

  <details>
  <summary><h3>B. Struktur data sel Y_ijk pada rancangan seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan cara membaca indeks baris i (taraf faktor A), indeks kolom j (taraf faktor B), dan indeks ulangan k di tiap sel (Kutner et al.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cara membaca indeks baris i (taraf faktor A), indeks kolom j (taraf faktor B), dan indeks ulangan k di tiap sel (Kutner et al., 2005, Bab 19).</p>
  <h4>Poin bahasan</h4><p>Menetapkan cara membaca indeks baris i (taraf faktor A), indeks kolom j (taraf faktor B), dan indeks ulangan k di tiap sel (Kutner et al., 2005, Bab 19). Bagian ini memadukan y_ijk adalah nilai respons pada taraf ke-i faktor a (i = 1,…,a), taraf ke-j faktor b (j = 1,…,b), dan ulangan ke-k (k = 1,…,n) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Y_ijk adalah nilai respons pada taraf ke-i faktor A (i = 1,…,a), taraf ke-j faktor B (j = 1,…,b), dan ulangan ke-k (k = 1,…,n). Total pengamatan ialah N = a·b·n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks tabel a×b dengan tiap sel berisi n pengamatan; hitung rata-rata sel ȳ_ij = (1/n) Σ_k Y_ijk, rata-rata baris ȳ_i·, rata-rata kolom ȳ_·j, dan grand mean ȳ_··.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Katalis × Tekanan (a = 2, b = 2, n = 2), total pengamatan N = 2×2×2 = 8 dengan sel (1,1) berisi [40, 44] sehingga ȳ₁₁ = 42,0. Latihan: Sebuah percobaan 2×3 memiliki 4 ulangan per sel; tentukan nilai a, b, n, dan total pengamatan N.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada rancangan lengkap seimbang dengan setiap sel terisi n ulangan identik; sel kosong tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berlandaskan keunggulan faktorial di Subbab A dan langsung dipakai pada perumusan model linear di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menukar simbol ukuran ulangan per sel n dengan total seluruh pengamatan N saat menghitung rata-rata marjinal.</p>
  </details>

  <details>
  <summary><h3>C. Model linear efek tetap dua faktor</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan model dekomposisi efek tetap Y_ijk = μ + α_i + β_j + (αβ)_ij + ε_ijk beserta asumsi galat normal homogen bebas (Montgomery, 2020, Bab 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan model dekomposisi efek tetap Y_ijk = μ + α_i + β_j + (αβ)_ij + ε_ijk beserta asumsi galat normal homogen bebas (Montgomery, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Merumuskan model dekomposisi efek tetap Y_ijk = μ + α_i + β_j + (αβ)_ij + ε_ijk beserta asumsi galat normal homogen bebas (Montgomery, 2020, Bab 5). Bagian ini memadukan μ = rata-rata umum, α_i = efek utama taraf ke-i faktor a, β_j = efek utama taraf ke-j faktor b, (αβ)_ij = efek interaksi sel (i,j), dan ε_ijk ~ n(0, σ²) independen dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>μ = rata-rata umum, α_i = efek utama taraf ke-i faktor A, β_j = efek utama taraf ke-j faktor B, (αβ)_ij = efek interaksi sel (i,j), dan ε_ijk ~ N(0, σ²) independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan batasan identifiabilitas jumlah nol (sum-to-zero): Σ_i α_i = 0, Σ_j β_j = 0, Σ_i (αβ)_ij = 0, dan Σ_j (αβ)_ij = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika μ = 81, α₂ = +5, β₂ = +7, dan (αβ)₂₂ = +3, maka nilai harapan sel (2,2) ialah E[Y₂₂] = 81 + 5 + 7 + 3 = 96. Latihan: Dengan μ = 50, α₁ = −4, β₂ = +6, dan (αβ)₁₂ = −2, hitung nilai harapan sel E[Y₁₂].</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada Model I (efek tetap) dengan taraf faktor dipilih sengaja; model acak dan campuran berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan struktur tabel sel di Subbab B ke dalam bentuk persamaan aljabar untuk tiga hipotesis pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku interaksi (αβ)_ij dari model awal sebelum membuktikan secara statistik bahwa interaksi bernilai nol.</p>
  </details>

  <details>
  <summary><h3>D. Tiga hipotesis nol yang diuji bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hipotesis nol bagi efek utama A, efek utama B, dan interaksi AB pada uji ANOVA dua faktor (Kutner et al.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hipotesis nol bagi efek utama A, efek utama B, dan interaksi AB pada uji ANOVA dua faktor (Kutner et al., 2005, Bab 19).</p>
  <h4>Poin bahasan</h4><p>Membedakan hipotesis nol bagi efek utama A, efek utama B, dan interaksi AB pada uji ANOVA dua faktor (Kutner et al., 2005, Bab 19). Bagian ini memadukan h₀a: semua α_i = 0; h₀b: semua β_j = 0; h₀ab: semua (αβ)_ij = 0 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>H₀A: semua α_i = 0; H₀B: semua β_j = 0; H₀AB: semua (αβ)_ij = 0. Masing-masing diuji terhadap alternatif setidaknya satu parameter taknol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan taraf nyata α (umumnya 0,05) sebelum melihat data, lalu rencanakan uji F_AB lebih dulu sebelum menguji F_A dan F_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Dosis Obat × Usia (2×2), H₀AB menyatakan perubahan respons akibat dosis tidak berbeda antara kelompok muda dan dewasa. Latihan: Tuliskan pasangan H₀ dan H₁ secara verbal maupun simbolik untuk faktor Jenis Katalis (a = 3) pada eksperimen 3×2.</p>
  <h4>Batas Cakupan</h4><p>Mencakup pengujian hipotesis global ANOVA; perbandingan berpasangan pasca-uji dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter model Subbab C dengan prosedur pengambilan keputusan uji F pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan efek utama tidak ada hanya berdasarkan nilai p interaksi, atau melupakan pemisahan ketiga hipotesis nol.</p>
  </details>

  <details>
  <summary><h3>E. Peran replikasi sel untuk memisahkan galat murni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara matematis mengapa minimal dua ulangan per sel (n ≥ 2) wajib agar varians galat σ² dapat diestimasi terpisah dari interaksi (Montgomery, 2020, Bab 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara matematis mengapa minimal dua ulangan per sel (n ≥ 2) wajib agar varians galat σ² dapat diestimasi terpisah dari interaksi (Montgomery, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan secara matematis mengapa minimal dua ulangan per sel (n ≥ 2) wajib agar varians galat σ² dapat diestimasi terpisah dari interaksi (Montgomery, 2020, Bab 5). Bagian ini memadukan galat murni (pure error) mengukur variasi acak antara pengamatan berulang dalam kondisi perlakuan (i,j) identik dengan derajat kebebasan df_e = ab(n − 1) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat murni (pure error) mengukur variasi acak antara pengamatan berulang dalam kondisi perlakuan (i,j) identik dengan derajat kebebasan df_E = ab(n − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah kuadrat dalam tiap sel SS_ij = Σ_k (Y_ijk − ȳ_ij)² lalu jumlahkan menjadi SSE; bila n = 1, setiap simpangan nol sehingga SSE = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada Katalis × Tekanan (n = 2, 4 sel), tiap pasangan selisih 4 satuan memberi SS_ij = 8 sehingga SSE = 32 dengan df_E = 4. Latihan: Hitung df_E untuk rancangan 2×3 bila peneliti memakai n = 1, n = 2, dan n = 5 ulangan per sel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pendekatan Tukey satu-df untuk eksperimen tanpa replikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat hipotesis Subbab D dan mendasari perhitungan derajat kebebasan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan faktorial 2×2 hanya 4 percobaan tunggal lalu mengklaim interaksi dapat diuji dengan uji F standar.</p>
  </details>

  <details>
  <summary><h3>F. Alur pembacaan keluaran ANOVA dua faktor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan kerja praktis dalam membaca tabel keluaran perangkat lunak maupun hitung tangan agar tidak terjebak salah tafsir (Moore et al.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan kerja praktis dalam membaca tabel keluaran perangkat lunak maupun hitung tangan agar tidak terjebak salah tafsir (Moore et al., 2021, Bab 12).</p>
  <h4>Poin bahasan</h4><p>Menyusun urutan kerja praktis dalam membaca tabel keluaran perangkat lunak maupun hitung tangan agar tidak terjebak salah tafsir (Moore et al., 2021, Bab 12). Bagian ini memadukan hierarki baca: (1) uji asumsi sisaan, (2) uji interaksi ab, (3) uji efek utama a dan b (hanya bila interaksi tidak signifikan), (4) grafik profil dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki baca: (1) uji asumsi sisaan, (2) uji interaksi AB, (3) uji efek utama A dan B (hanya bila interaksi tidak signifikan), (4) grafik profil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kolom F dan p-value baris AB; jika p_AB kurang dari α, segera beralih ke analisis efek sederhana per taraf faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada studi Belajar × Durasi, p_AB = 0,0004 (signifikan) sehingga analisis wajib membandingkan Metode A vs B terpisah pada durasi singkat dan lama. Latihan: Urutkan prioritas pemeriksaan baris keluaran ANOVA yang memuat A (p = 0,02), B (p = 0,40), dan AB (p = 0,001).</p>
  <h4>Batas Cakupan</h4><p>Merupakan peta panduan kualitatif; rincian komputasi SS dan uji F diberikan bertahap di Bab 5–8.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar Bab 1 dan mengantarkan pembaca ke perhitungan efek utama pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Langsung menuliskan kesimpulan bahwa faktor A unggul berdasarkan p_A kecil tanpa memeriksa apakah baris interaksi AB signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Efek utama</h2></summary>
<p><strong>Catatan:</strong> Membahas definisi, perhitungan, sifat jumlah nol, dan batas tafsiran rata-rata marjinal bagi masing-masing faktor (Kutner et al., 2005, Bab 19).</p>

  <details>
  <summary><h3>A. Rata-rata marjinal dan efek utama faktor A</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata baris ȳ_i· dengan merata-rata hasil lintas seluruh taraf faktor B dan seluruh ulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata baris ȳ_i· dengan merata-rata hasil lintas seluruh taraf faktor B dan seluruh ulangan.</p>
  <h4>Poin bahasan</h4><p>Menghitung rata-rata baris ȳ_i· dengan merata-rata hasil lintas seluruh taraf faktor B dan seluruh ulangan. Bagian ini memadukan untuk faktor a bertaraf 2, efek utama penuh didefinisikan sebagai efek_a = ȳ₂· − ȳ₁·, sedangkan parameter efek model ialah α₂ = −α₁ = ½ efek_a dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk faktor A bertaraf 2, efek utama penuh didefinisikan sebagai Efek_A = ȳ₂· − ȳ₁·, sedangkan parameter efek model ialah α₂ = −α₁ = ½ Efek_A (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ȳ_i· = (1/(bn)) Σ_j Σ_k Y_ijk, lalu evaluasi selisih antar rata-rata marjinal taraf A.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Suhu × Waktu (ds1), ȳ₁· = 76.0 dan ȳ₂· = 86.0 sehingga Efek_A = +10.0 (α₁ = −5, α₂ = +5). Latihan: Pada uji Katalis × Tekanan dengan rata-rata baris ȳ₁· = 46 dan ȳ₂· = 61, hitung Efek_A dan nilai α₁, α₂.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada perbandingan dua taraf atau selisih marjinal seimbang tanpa bobot taksama.</p>
  <h4>Keterkaitan</h4><p>Menggunakan struktur indeks Bab 1.B dan sejajar dengan definisi faktor B pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Membagi jumlah seluruh pengamatan baris dengan n saja, bukan dengan b·n.</p>
  </details>

  <details>
  <summary><h3>B. Rata-rata marjinal dan efek utama faktor B</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata kolom ȳ_·j lintas seluruh taraf faktor A beserta interpretasinya pada rancangan seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata kolom ȳ_·j lintas seluruh taraf faktor A beserta interpretasinya pada rancangan seimbang.</p>
  <h4>Poin bahasan</h4><p>Menghitung rata-rata kolom ȳ_·j lintas seluruh taraf faktor A beserta interpretasinya pada rancangan seimbang. Bagian ini memadukan efek_b = ȳ_·₂ − ȳ_·₁ pada rancangan dua taraf; parameter β_j = ȳ_·j − ȳ_·· memenuhi syarat β₁ + β₂ = 0 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek_B = ȳ_·₂ − ȳ_·₁ pada rancangan dua taraf; parameter β_j = ȳ_·j − ȳ_·· memenuhi syarat β₁ + β₂ = 0 (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh a·n pengamatan pada kolom ke-j lalu bagi dengan a·n untuk memperoleh ȳ_·j.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Katalis × Tekanan (ds2, a = 2, n = 2), ȳ_·₁ = 47.0 dan ȳ_·₂ = 61.0 sehingga Efek_B = +14.0. Latihan: Jika ȳ_·₁ = 68 dan ȳ_·₂ = 76 pada studi Belajar × Durasi, tentukan Efek_B serta grand mean ȳ_··.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan perbandingan berganda bila faktor B memiliki lebih dari dua taraf.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan faktor A (Subbab A) guna menguji sifat aditif pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menukar rata-rata kolom dengan rata-rata satu sel tunggal saat menghitung efek utama B.</p>
  </details>

  <details>
  <summary><h3>C. Tafsir efek utama saat model aditif murni</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika interaksi nol, efek utama A bernilai persis sama di setiap taraf faktor B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ketika interaksi nol, efek utama A bernilai persis sama di setiap taraf faktor B.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa ketika interaksi nol, efek utama A bernilai persis sama di setiap taraf faktor B. Bagian ini memadukan jika seluruh (αβ)_ij = 0, maka ȳ_₂j − ȳ_₁j = ȳ₂· − ȳ₁· = konstan untuk setiap j = 1,…,b dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh (αβ)_ij = 0, maka ȳ_₂j − ȳ_₁j = ȳ₂· − ȳ₁· = konstan untuk setiap j = 1,…,b (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesamaan selisih sederhana di tiap kolom B; bila semua selisih identik, satu angka efek utama cukup merangkum dampak faktor A.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Bila rata-rata sel (1,1)=40, (1,2)=50, (2,1)=52, (2,2)=62, kenaikan akibat A selalu +12 di kedua taraf B (efek murni aditif). Latihan: Tentukan apakah sel [20, 30, 25, 35] bersifat aditif murni dan hitung Efek_A serta Efek_B.</p>
  <h4>Batas Cakupan</h4><p>Kondisi aditif eksak jarang muncul persis pada data sampel akibat galat acak; pengujian formal dilakukan lewat uji F pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur ideal sebelum membahas kondisi interaksi kuat di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan sampel 0,5 unit pasti berarti gagal aditif tanpa uji statistik.</p>
  </details>

  <details>
  <summary><h3>D. Kapan efek utama menyesatkan untuk dilaporkan sendiri</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lewat contoh silang (crossover) bahwa rata-rata marjinal dapat bernilai nol padahal faktor sebenarnya berdampak kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan lewat contoh silang (crossover) bahwa rata-rata marjinal dapat bernilai nol padahal faktor sebenarnya berdampak kuat.</p>
  <h4>Poin bahasan</h4><p>Membuktikan lewat contoh silang (crossover) bahwa rata-rata marjinal dapat bernilai nol padahal faktor sebenarnya berdampak kuat. Bagian ini memadukan efek utama marjinal rata-rata bisa saling meniadakan ketika dampak positif pada taraf b₁ berbalik menjadi negatif pada taraf b₂ dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek utama marjinal rata-rata bisa saling meniadakan ketika dampak positif pada taraf B₁ berbalik menjadi negatif pada taraf B₂ (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sandingkan nilai Efek_A dengan selisih sederhana (ȳ₂₁ − ȳ₁₁) dan (ȳ₂₂ − ȳ₁₂) sebelum meringkas hanya dengan efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Belajar × Durasi (ds3), rata-rata marjinal A₁ = 69.0 dan A₂ = 76.0 (Efek_A = +7), namun di durasi lama Metode 2 justru turun −2 poin (72 vs 74). Latihan: Berikan satu matriks 2×2 yang menghasilkan Efek_A = 0 tetapi memiliki selisih sederhana +10 dan −10.</p>
  <h4>Batas Cakupan</h4><p>Ditekankan pada kesadaran interpretatif sebelum masuk ke teori interaksi formal di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan efek utama dengan kebutuhan analisis interaksi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan bahwa suatu obat tidak efektif hanya karena efek utama rata-ratanya nol tanpa memeriksa perbedaan antar kelompok usia.</p>
  </details>

  <details>
  <summary><h3>E. Kendala jumlah nol (sum-to-zero) parameter efek</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi identitas aljabar Σ α_i = 0 dan Σ β_j = 0 sebagai dasar penentuan derajat kebebasan (Kutner et al.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi identitas aljabar Σ α_i = 0 dan Σ β_j = 0 sebagai dasar penentuan derajat kebebasan (Kutner et al., 2005, Bab 19).</p>
  <h4>Poin bahasan</h4><p>Memverifikasi identitas aljabar Σ α_i = 0 dan Σ β_j = 0 sebagai dasar penentuan derajat kebebasan (Kutner et al., 2005, Bab 19). Bagian ini memadukan karena α_a = −(α₁ + … + α_{a−1}), hanya terdapat a − 1 parameter α_i bebas yang independen dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena α_a = −(α₁ + … + α_{a−1}), hanya terdapat a − 1 parameter α_i bebas yang independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi α̂_i = ȳ_i· − ȳ_·· untuk tiap baris, lalu pastikan jumlah seluruh α̂_i tepat sama dengan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada rancangan 3 taraf dengan ȳ₁· = 12, ȳ₂· = 15, dan ȳ₃· = 18 (ȳ_·· = 15), diperoleh α̂ = [−3, 0, +3] yang berjumlah 0. Latihan: Tentukan α̂₃ bila diketahui α̂₁ = +2,5 dan α̂₂ = −4,0 pada rancangan seimbang.</p>
  <h4>Batas Cakupan</h4><p>Kendala jumlah nol sederhana hanya berlaku persis pada rancangan seimbang; data takseimbang memakai pembobotan n_i.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan langsung dipakai sebagai landasan rumus interaksi sel pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira terdapat a parameter bebas untuk efek utama A sehingga derajat kebebasan salah dihitung menjadi a.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Efek interaksi</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan efek interaksi sebagai ketidaksamaan selisih satu faktor di sepanjang taraf faktor lain, lengkap dengan rumus sel (αβ)_ij (Montgomery, 2020, Bab 5).</p>

  <details>
  <summary><h3>A. Makna fisis interaksi sinergis positif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi saat gabungan dua perlakuan menghasilkan lonjakan respons melebihi jumlah efek masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi saat gabungan dua perlakuan menghasilkan lonjakan respons melebihi jumlah efek masing-masing.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan kondisi saat gabungan dua perlakuan menghasilkan lonjakan respons melebihi jumlah efek masing-masing. Bagian ini memadukan interaksi sinergis terjadi bila (ȳ₂₂ − ȳ₁₂) lebih besar daripada (ȳ₂₁ − ȳ₁₁) sehingga dua faktor saling memperkuat dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi sinergis terjadi bila (ȳ₂₂ − ȳ₁₂) lebih besar daripada (ȳ₂₁ − ȳ₁₁) sehingga dua faktor saling memperkuat (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih sederhana di kedua taraf B, lalu evaluasi Efek_AB = ½[(ȳ₂₂ − ȳ₂₁) − (ȳ₁₂ − ȳ₁₁)].</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Katalis × Tekanan (ds2), tekanan tinggi menaikkan hasil +8 pada katalis 1 (50−42) tetapi +20 pada katalis 2 (72−52); Efek_AB = +6.0. Latihan: Hitung Efek_AB untuk sel [10, 14, 15, 29] dan tafsirkan arah sinerginya.</p>
  <h4>Batas Cakupan</h4><p>Berbatas pada interaksi dua faktor; interaksi tiga faktor (ABC) tidak tercakup.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peringatan Bab 2.D dan menyiapkan perbandingan dengan kasus antagonis di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan Efek_A + Efek_B tanpa memasukkan suku Efek_AB saat memprediksi respons sel sinergis.</p>
  </details>

  <details>
  <summary><h3>B. Interaksi antagonis dan pembalikan peringkat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kasus di mana efek faktor satu berbalik arah atau saling melemahkan pada taraf faktor lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kasus di mana efek faktor satu berbalik arah atau saling melemahkan pada taraf faktor lainnya.</p>
  <h4>Poin bahasan</h4><p>Menguraikan kasus di mana efek faktor satu berbalik arah atau saling melemahkan pada taraf faktor lainnya. Bagian ini memadukan interaksi antagonis muncul saat nilai efek_ab negatif, yang pada kasus ekstrem membalik urutan kombinasi terbaik dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi antagonis muncul saat nilai Efek_AB negatif, yang pada kasus ekstrem membalik urutan kombinasi terbaik (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda selisih sederhana (ȳ₂₁ − ȳ₁₁) dan (ȳ₂₂ − ȳ₁₂); tanda berlawanan menandakan pembalikan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Belajar × Durasi (ds3), Metode 2 unggul +16 di durasi singkat (80−64) namun kalah −2 di durasi lama (72−74); Efek_AB = -9.0. Latihan: Tentukan jenis interaksi dari matriks sel [30, 50, 45, 40] beserta pemenang di tiap kolom.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas penyebab biokimia/psikologis spesifik di balik antagonisme domain terapan.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab A dan dilanjutkan oleh perhitungan eksak komponen interaksi di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan interaksi selalu berarti dua faktor saling menguatkan dan melupakan kasus saling melemahkan.</p>
  </details>

  <details>
  <summary><h3>C. Rumus komponen interaksi sel (αβ)_ij</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan estimator takbias parameter interaksi pada sel (i,j) dari rata-rata sel, baris, kolom, dan grand mean (Kutner et al.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan estimator takbias parameter interaksi pada sel (i,j) dari rata-rata sel, baris, kolom, dan grand mean (Kutner et al., 2005, Bab 19).</p>
  <h4>Poin bahasan</h4><p>Menurunkan estimator takbias parameter interaksi pada sel (i,j) dari rata-rata sel, baris, kolom, dan grand mean (Kutner et al., 2005, Bab 19). Bagian ini memadukan rumus baku: (αβ)^_ij = ȳ_ij − ȳ_i· − ȳ_·j + ȳ_·· dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus baku: (αβ)^_ij = ȳ_ij − ȳ_i· − ȳ_·j + ȳ_··. Untuk 2×2 seimbang, besar keempat komponen sama dengan tanda bergantian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan keempat rata-rata terkait pada indeks sel (i,j) yang tepat lalu periksa bahwa jumlah tiap baris dan kolom bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada uji Suhu × Waktu (ds1) sel (2,2) (suhu tinggi, waktu lama): ȳ₂₂ − ȳ₂· − ȳ_·₂ + ȳ_·· = 96 − 86 − 88 + 81 = +3,0. Latihan: Hitung komponen interaksi (αβ)^₁₂ untuk sel (1,2) pada dataset yang sama (ȳ₁₂ = 80, ȳ₁· = 76, ȳ_·₂ = 88, ȳ_·· = 81).</p>
  <h4>Batas Cakupan</h4><p>Rumus selisih langsung hanya berlaku bagi rancangan faktorial seimbang tanpa sel kosong.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan pola Subbab A–B ke komponen aljabar yang dipakai menghitung SSAB di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks ȳ₁₁ ketika sebenarnya yang dihitung adalah nilai sel suhu tinggi, waktu lama (2,2).</p>
  </details>

  <details>
  <summary><h3>D. Membedakan model aditif dan non-aditif</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara konseptual perbedaan prediksi sel antara model tanpa interaksi dan model penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji secara konseptual perbedaan prediksi sel antara model tanpa interaksi dan model penuh.</p>
  <h4>Poin bahasan</h4><p>Menguji secara konseptual perbedaan prediksi sel antara model tanpa interaksi dan model penuh. Bagian ini memadukan model aditif memprediksi ŷ_ij = ȳ_i· + ȳ_·j − ȳ_··; selisih y_ijk atau ȳ_ij terhadap prediksi aditif adalah komponen interaksi dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Model aditif memprediksi ŷ_ij = ȳ_i· + ȳ_·j − ȳ_··; selisih Y_ijk atau ȳ_ij terhadap prediksi aditif adalah komponen interaksi (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tabel prediksi aditif untuk setiap sel, lalu kurangkan terhadap rata-rata sel aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds2 (grand mean 54, ȳ₂· = 62, ȳ_·₂ = 62), prediksi aditif sel (2,2) = 62 + 62 − 54 = 70, sedangkan aktual 72 (sisa +2). Latihan: Hitung selisih non-aditif sel (1,1) pada ds2 bila ȳ₁· = 46, ȳ_·₁ = 47, dan aktual ȳ₁₁ = 42.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan titik sel bersifat deskriptif; signifikansi tetap diuji lewat statistik F di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyediakan intuisi residual sel yang menjadi inti perhitungan SSAB di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan selisih aktual 2 poin pasti signifikan tanpa membandingkan terhadap galat ulangan MSE.</p>
  </details>

  <details>
  <summary><h3>E. Kecukupan replikasi untuk memisahkan interaksi</h3></summary>
  <p><strong>Catatan:</strong> Menekankan hubungan antara besarnya varians galat σ² dan daya uji (power) dalam mendeteksi interaksi AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan hubungan antara besarnya varians galat σ² dan daya uji (power) dalam mendeteksi interaksi AB.</p>
  <h4>Poin bahasan</h4><p>Menekankan hubungan antara besarnya varians galat σ² dan daya uji (power) dalam mendeteksi interaksi AB. Bagian ini memadukan pada rancangan 2×2 seimbang, rasio sinyal terhadap derau interaksi dikendalikan oleh perbandingan msab = n·ς(αβ)^² terhadap mse dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rancangan 2×2 seimbang, rasio sinyal terhadap derau interaksi dikendalikan oleh perbandingan MSAB = n·Σ(αβ)^² terhadap MSE (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Makin besar ulangan n per sel, makin kecil galat baku efek sehingga interaksi moderat dapat terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Dengan n = 2 pada ds2 (MSE = 8, MSAB = 36), F_AB = 9,00 (SSAB=72, MSE=8) signifikan tipis di atas F_kritis(0,05; 1, 4) = 7,71; menaikkan n makin memperkuat bukti interaksi. Latihan: Jika MSE tetap 8 dan SSAB berlipat dua saat n naik dari 2 ke 4, berapa nilai F_AB baru?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan daya uji penuh menggunakan distribusi F tak-sentral berada di luar lingkup pengantar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan mengantarkan pembaca ke visualisasi grafik interaksi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada interaksi di lapangan hanya karena eksperimen berulangan sangat kecil gagal menolak H₀AB.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Membaca interaksi pada grafik</h2></summary>
<p><strong>Catatan:</strong> Menggunakan diagram profil rata-rata sel untuk mengenali pola paralel, divergen, maupun bersilang secara cepat (Moore et al., 2021, Bab 12).</p>

  <details>
  <summary><h3>A. Menyusun sumbu grafik profil rata-rata sel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penempatan taraf faktor, sumbu respons, legenda garis, serta skala vertikal proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penempatan taraf faktor, sumbu respons, legenda garis, serta skala vertikal proporsional.</p>
  <h4>Poin bahasan</h4><p>Menentukan penempatan taraf faktor, sumbu respons, legenda garis, serta skala vertikal proporsional. Bagian ini memadukan sumbu mendatar memuat taraf satu faktor (biasanya faktor berurutan seperti waktu/dosis), sumbu tegak memuat rata-rata sel ȳ_ij dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu mendatar memuat taraf satu faktor (biasanya faktor berurutan seperti waktu/dosis), sumbu tegak memuat rata-rata sel ȳ_ij (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik (taraf B, ȳ_ij) untuk tiap taraf A lalu hubungkan dengan segmen garis lurus terpisah per taraf A.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, hubungkan titik (Singkat, 72) ke (Lama, 80) untuk Suhu Rendah dan (Singkat, 76) ke (Lama, 96) untuk Suhu Tinggi. Latihan: Tentukan pasangan koordinat kedua garis untuk dataset ds2 (Katalis × Tekanan).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada grafik dua faktor; plot permukaan tiga dimensi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan tabel angka Bab 3 ke representasi visual yang dipakai di seluruh Subbab B–F.</p>
  <h4>Kesalahan umum</h4><p>Memotong skala sumbu tegak secara ekstrem sehingga perbedaan kecil tampak seperti lonjakan dramatis.</p>
  </details>

  <details>
  <summary><h3>B. Mengenali pola garis sejajar tanpa interaksi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kemiringan segmen yang identik sebagai ciri ketiadaan interaksi dalam sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kemiringan segmen yang identik sebagai ciri ketiadaan interaksi dalam sampel.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi kemiringan segmen yang identik sebagai ciri ketiadaan interaksi dalam sampel. Bagian ini memadukan dua garis sejajar berarti (ȳ₂₁ − ȳ₁₁) = (ȳ₂₂ − ȳ₁₂) sehingga jarak vertikal konstan dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua garis sejajar berarti (ȳ₂₁ − ȳ₁₁) = (ȳ₂₂ − ȳ₁₂) sehingga jarak vertikal konstan (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gradien/selisih kedua garis dari kiri ke kanan; bila sama, kedua garis sejajar dan model bersifat aditif.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Garis 1 menghubungkan (10, 40)→(20, 50) (naik +10) dan Garis 2 menghubungkan (10, 55)→(20, 65) (naik +10); keduanya sejajar sempurna. Latihan: Tentukan apakah pasangan titik Garis A [20, 28] dan Garis B [35, 43] menunjukkan interaksi.</p>
  <h4>Batas Cakupan</h4><p>Menyaring secara visual; keputusan akhir tetap bergantung pada uji F interaksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding dasar bagi pola divergen (Subbab C) dan bersilang (Subbab D).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan garis tidak sejajar hanya karena efek utama membuat kedua garis miring ke atas.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali pola divergen sinergis</h3></summary>
  <p><strong>Catatan:</strong> Membaca jarak vertikal dua garis yang melebar ketika taraf faktor mendatar meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca jarak vertikal dua garis yang melebar ketika taraf faktor mendatar meningkat.</p>
  <h4>Poin bahasan</h4><p>Membaca jarak vertikal dua garis yang melebar ketika taraf faktor mendatar meningkat. Bagian ini memadukan pola divergen (fan-shaped) adalah bentuk interaksi ordinal: satu taraf tetap unggul namun keunggulannya makin besar dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola divergen (fan-shaped) adalah bentuk interaksi ordinal: satu taraf tetap unggul namun keunggulannya makin besar (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang celah vertikal di kiri dan kanan grafik untuk mengukur perbesaran sinergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, celah vertikal Suhu Tinggi − Suhu Rendah melebar dari 4 satuan (76−72) pada waktu singkat menjadi 16 satuan (96−80) pada waktu lama. Latihan: Hitung celah vertikal kiri dan kanan pada ds2 (sel 42, 50, 52, 72).</p>
  <h4>Batas Cakupan</h4><p>Hanya menafsirkan bentuk rata-rata; ketidakpastian pita galat dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperkaya klasifikasi pola setelah Subbab B sebelum membahas persilangan garis di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira pola divergen berarti peringkat faktor terbaik berubah padahal satu faktor tetap unggul di kedua ujung.</p>
  </details>

  <details>
  <summary><h3>D. Mengenali pola bersilang (crossover interaction)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis titik perpotongan dua garis profil yang menandakan pembalikan faktor pemenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis titik perpotongan dua garis profil yang menandakan pembalikan faktor pemenang.</p>
  <h4>Poin bahasan</h4><p>Menganalisis titik perpotongan dua garis profil yang menandakan pembalikan faktor pemenang. Bagian ini memadukan interaksi disordinal (crossover) terjadi ketika tanda selisih vertikal berubah dari positif ke negatif lintas taraf b dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi disordinal (crossover) terjadi ketika tanda selisih vertikal berubah dari positif ke negatif lintas taraf B (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah tanda (ȳ₂j − ȳ₁j) berubah; jika ya, rekomendasikan kombinasi spesifik untuk masing-masing taraf B.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds3 (Belajar × Durasi), garis Metode 2 berada +16 di atas Metode 1 pada durasi singkat (80 vs 64) lalu menyilang ke −2 di bawah pada durasi lama (72 vs 74). Latihan: Sebutkan metode mana yang harus dipilih pada durasi singkat dan pada durasi lama dari grafik ds3.</p>
  <h4>Batas Cakupan</h4><p>Tidak menginterpolasi titik potong numerik presisi bila taraf B berupa kategori diskret.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manifestasi grafis dari interaksi antagonis pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menentukan rata-rata marjinal tertinggi sebagai rekomendasi tunggal ketika dua garis jelas bersilang.</p>
  </details>

  <details>
  <summary><h3>E. Membedakan fluktuasi acak vs interaksi nyata</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penafsiran berlebihan pada kemiringan sedikit berbeda akibat ukuran sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penafsiran berlebihan pada kemiringan sedikit berbeda akibat ukuran sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Menghindari penafsiran berlebihan pada kemiringan sedikit berbeda akibat ukuran sampel kecil. Bagian ini memadukan batang galat (error bar) tiap sel ±se membantu memvisualisasikan apakah penyimpangan melebihi derau acak dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batang galat (error bar) tiap sel ±SE membantu memvisualisasikan apakah penyimpangan melebihi derau acak (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan besarnya perubahan celah vertikal terhadap lebar batang galat antar sel sebelum menyimpulkan interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds2 (MSE = 8, n = 2), galat baku rata-rata sel ialah √(8/2) = 2,0; celah kiri 8 dan kanan 20 berbeda 12 unit (6×SE_sel) sehingga cukup kuat meski df_E kecil. Latihan: Bila selisih celah hanya 0,5 unit sementara galat baku sel 2,0, apakah grafik cukup bukti adanya interaksi?</p>
  <h4>Batas Cakupan</h4><p>Visualisasi error bar bersifat diagnostik, bukan pengganti nilai p uji F.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembacaan grafik dengan konsep signifikansi statistik pada Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan adanya interaksi penting hanya dari sedikit ketidaksejajaran visual tanpa melihat skala galat.</p>
  </details>

  <details>
  <summary><h3>F. Menguji konsistensi dengan menukar sumbu grafik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kedua kemungkinan tampilan (A pada sumbu x vs B pada sumbu x) menyampaikan pesan interaksi serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kedua kemungkinan tampilan (A pada sumbu x vs B pada sumbu x) menyampaikan pesan interaksi serupa.</p>
  <h4>Poin bahasan</h4><p>Memastikan kedua kemungkinan tampilan (A pada sumbu x vs B pada sumbu x) menyampaikan pesan interaksi serupa. Bagian ini memadukan simetri interaksi: jika garis a tidak sejajar sepanjang b, maka garis b juga tidak sejajar sepanjang a dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri interaksi: jika garis A tidak sejajar sepanjang B, maka garis B juga tidak sejajar sepanjang A (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sketsa ulang dengan memindah faktor A ke sumbu mendatar dan periksa kesamaan pola ordinal/disordinal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Menukar sumbu ds1 menghasilkan Waktu Lama unggul +8 (80−72) pada Suhu Rendah dan +20 (96−76) pada Suhu Tinggi — tetap divergen. Latihan: Verifikasi apakah pola bersilang pada ds3 tetap terlihat saat Faktor Metode diletakkan di sumbu mendatar.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan sumbu akhir didasarkan pada kemudahan komunikasi kepada pembaca laporan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi jembatan praktis menuju dekomposisi jumlah kuadrat di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat sejajar grafik akan hilang atau muncul hanya dengan memutar orientasi faktor pada sumbu x.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung jumlah kuadrat dua faktor</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menghitung dekomposisi SST = SSA + SSB + SSAB + SSE secara manual dan terverifikasi (Montgomery, 2020, Bab 5).</p>

  <details>
  <summary><h3>A. Identitas dekomposisi jumlah kuadrat total</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan pemecahan total variasi pengamatan ke dalam empat sumber variasi yang saling ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan pemecahan total variasi pengamatan ke dalam empat sumber variasi yang saling ortogonal.</p>
  <h4>Poin bahasan</h4><p>Menyatakan pemecahan total variasi pengamatan ke dalam empat sumber variasi yang saling ortogonal. Bagian ini memadukan identitas: sst = ssa + ssb + ssab + sse, dengan sst = σ_i σ_j σ_k (y_ijk − ȳ_··)² dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas: SST = SSA + SSB + SSAB + SSE, dengan SST = Σ_i Σ_j Σ_k (Y_ijk − ȳ_··)² (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing suku secara terpisah lalu jumlahkan guna memastikan tepat sama dengan SST dari data mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (Suhu × Waktu), SSA=300, SSB=588, SSAB=108, SSE=32, total=1028. Latihan: Verifikasi identitas dekomposisi untuk ds2 (SSA=512, SSB=392, SSAB=72, SSE=32, SST=1.008).</p>
  <h4>Batas Cakupan</h4><p>Identitas penjumlahan eksak berlaku hanya bagi rancangan seimbang tanpa data hilang.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rata-rata marjinal Bab 2 dan komponen interaksi Bab 3 untuk memecah variabilitas.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus jumlah kuadrat Tipe I secara sembarang pada rancangan tidak seimbang.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung SSA dan SSB dari rata-rata marjinal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus jumlah kuadrat faktor utama dengan bobot jumlah pengamatan tiap taraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus jumlah kuadrat faktor utama dengan bobot jumlah pengamatan tiap taraf.</p>
  <h4>Poin bahasan</h4><p>Menerapkan rumus jumlah kuadrat faktor utama dengan bobot jumlah pengamatan tiap taraf. Bagian ini memadukan rumus: ssa = b·n·ς_i (ȳ_i· − ȳ_··)² dan ssb = a·n·ς_j (ȳ_·j − ȳ_··)² dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: SSA = b·n·Σ_i (ȳ_i· − ȳ_··)² dan SSB = a·n·Σ_j (ȳ_·j − ȳ_··)² (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan grand mean dari tiap rata-rata baris, kuadratkan, jumlahkan, lalu kalikan b·n (bukan n saja).</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds2 (a=2, b=2, n=2), SSA = 4[(46−54)²+(62−54)²] = 512 dan SSB = 4[(47−54)²+(61−54)²] = 392. Latihan: Hitung SSA untuk rancangan 2×3 (n=4) bila ȳ₁· = 20, ȳ₂· = 26, dan ȳ_·· = 23.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bobot sama b·n dan a·n untuk semua taraf.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti identitas Subbab A dan dilanjutkan perhitungan SSAB pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor replikasi b·n sehingga nilai SSA jauh terlalu kecil dibanding SSE.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung SSAB dari sisa sel non-aditif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah kuadrat interaksi dari komponen (αβ)^_ij yang dikuadratkan dan dikalikan replikasi sel n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah kuadrat interaksi dari komponen (αβ)^_ij yang dikuadratkan dan dikalikan replikasi sel n.</p>
  <h4>Poin bahasan</h4><p>Menghitung jumlah kuadrat interaksi dari komponen (αβ)^_ij yang dikuadratkan dan dikalikan replikasi sel n. Bagian ini memadukan rumus: ssab = n·ς_i σ_j (ȳ_ij − ȳ_i· − ȳ_·j + ȳ_··)² = ss_perlakuan − ssa − ssb dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: SSAB = n·Σ_i Σ_j (ȳ_ij − ȳ_i· − ȳ_·j + ȳ_··)² = SS_Perlakuan − SSA − SSB (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan komponen sel (αβ)^_ij, kuadratkan tiap sel, jumlahkan, lalu kalikan n; atau kurangkan SSA+SSB dari SS_Sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (n=3), keempat sel memiliki (αβ)^_ij = ±3,0 sehingga SSAB = 3 × (9+9+9+9) = 108. Latihan: Hitung SSAB pada ds3 jika SS_Sel = 393, SSA = 147, dan SSB = 3.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan paling sedikit dua taraf pada masing-masing faktor (a ≥ 2, b ≥ 2).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan komponen interaksi Bab 3.C untuk kuantifikasi variansi.</p>
  <h4>Kesalahan umum</h4><p>Membagi kuadrat interaksi dengan n alih-alih mengalikannya dengan n.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung SSE dari simpangan dalam sel</h3></summary>
  <p><strong>Catatan:</strong> Mengukur variasi murni antar ulangan yang menerima kombinasi perlakuan identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur variasi murni antar ulangan yang menerima kombinasi perlakuan identik.</p>
  <h4>Poin bahasan</h4><p>Mengukur variasi murni antar ulangan yang menerima kombinasi perlakuan identik. Bagian ini memadukan rumus: sse = σ_i σ_j σ_k (y_ijk − ȳ_ij)² = σ_i σ_j (n − 1) s²_ij dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: SSE = Σ_i Σ_j Σ_k (Y_ijk − ȳ_ij)² = Σ_i Σ_j (n − 1) s²_ij (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah kuadrat simpangan terhadap rata-rata sel masing-masing lalu jumlahkan seluruh a·b sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds2 (n=2), sel [40,44] menyumbang (40−42)²+(44−42)² = 8; empat sel seragam menghasilkan SSE = 32. Latihan: Bila tiga sel masing-masing memiliki s²_ij = 6 dan satu sel memiliki s²_ij = 10 dengan n = 4, hitung SSE.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila seluruh ulangan benar-benar independen satu sama lain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen pembagi uji F pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung simpangan terhadap grand mean saat mencari SSE sehingga variasi perlakuan ikut masuk ke galat.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi silang SST dari data mentah</h3></summary>
  <p><strong>Catatan:</strong> Memakai perhitungan langsung SST sebagai jaring pengaman terhadap salah hitung aljabar di SSA–SSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai perhitungan langsung SST sebagai jaring pengaman terhadap salah hitung aljabar di SSA–SSE.</p>
  <h4>Poin bahasan</h4><p>Memakai perhitungan langsung SST sebagai jaring pengaman terhadap salah hitung aljabar di SSA–SSE. Bagian ini memadukan sst = σ_i σ_j σ_k (y_ijk − ȳ_··)² atau σ y²_ijk − (σ y_ijk)² / n dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>SST = Σ_i Σ_j Σ_k (Y_ijk − ȳ_··)² atau Σ Y²_ijk − (Σ Y_ijk)² / N (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor koreksi CF = G²/N (G = total seluruh data) lalu periksa kesamaan SST dengan jumlah empat komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds2 (N=8, G=432, CF=23.328), Σ Y² = 24.336 sehingga SST = 24.336 − 23.328 = 1008 tepat sama dengan 512+392+72+32. Latihan: Hitung CF dan SST bila N = 10, Σ Y = 200, dan Σ Y² = 4.350.</p>
  <h4>Batas Cakupan</h4><p>Hindari pembulatan terlalu dini pada CF agar selisih pembulatan tetap nol.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan angka pembilang untuk derajat kebebasan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tabel sudah benar tanpa mengecek apakah SST benar-benar sama dengan SSA+SSB+SSAB+SSE.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Derajat kebebasan faktorial</h2></summary>
<p><strong>Catatan:</strong> Menghitung derajat kebebasan (df) untuk seluruh baris tabel ANOVA a×b dengan n ulangan (Kutner et al., 2005, Bab 19).</p>

  <details>
  <summary><h3>A. Derajat kebebasan faktor utama A dan B</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah parameter bebas bagi masing-masing faktor dari banyaknya taraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah parameter bebas bagi masing-masing faktor dari banyaknya taraf.</p>
  <h4>Poin bahasan</h4><p>Menentukan jumlah parameter bebas bagi masing-masing faktor dari banyaknya taraf. Bagian ini memadukan df_a = a − 1 dan df_b = b − 1 (akibat kendala jumlah efek nol pada tiap faktor) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>df_A = a − 1 dan df_B = b − 1 (akibat kendala jumlah efek nol pada tiap faktor) (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan 1 dari jumlah taraf tiap faktor sebelum menyusun kuadrat tengah MSA dan MSB.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada rancangan 2×3 diperoleh df_A = 1 dan df_B = 2; pada 4×3 diperoleh df_A = 3 dan df_B = 2. Latihan: Tentukan df_A dan df_B untuk rancangan 3×5.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rancangan faktor tetap lengkap seimbang.</p>
  <h4>Keterkaitan</h4><p>Langsung melanjutkan kendala sum-to-zero Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan df_A = a sehingga MSA menjadi terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>B. Derajat kebebasan interaksi AB</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa df_AB merupakan hasil kali dari df_A dan df_B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa df_AB merupakan hasil kali dari df_A dan df_B.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa df_AB merupakan hasil kali dari df_A dan df_B. Bagian ini memadukan rumus: df_ab = (a − 1)(b − 1) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: df_AB = (a − 1)(b − 1). Total df perlakuan adalah ab − 1 = df_A + df_B + df_AB (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan (a − 1) dengan (b − 1) lalu cek bahwa df_A + df_B + df_AB sama dengan jumlah sel dikurangi 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Untuk 2×2 diperoleh df_AB = 1; untuk 2×3 diperoleh df_AB = 2; untuk 3×3 diperoleh df_AB = 4. Latihan: Berapa df_AB pada percobaan 4×3 dan berapa total df perlakuan?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk interaksi dua faktor lengkap tanpa sel kosong.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab A dan dilanjutkan perhitungan df galat pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira df_AB = ab − 1 sehingga efek utama terhitung dua kali.</p>
  </details>

  <details>
  <summary><h3>C. Derajat kebebasan galat murni dalam sel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak informasi bebas yang tersedia untuk mengestimasi varians galat σ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak informasi bebas yang tersedia untuk mengestimasi varians galat σ².</p>
  <h4>Poin bahasan</h4><p>Menghitung banyak informasi bebas yang tersedia untuk mengestimasi varians galat σ². Bagian ini memadukan rumus: df_e = a·b·(n − 1) = n − a·b dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: df_E = a·b·(n − 1) = N − a·b (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan jumlah total sel (a·b) dari total pengamatan N.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (2×2, n=3, N=12), df_E = 12 − 4 = 8; pada ds2 (2×2, n=2, N=8), df_E = 8 − 4 = 4. Latihan: Hitung df_E untuk rancangan 3×4 dengan n = 3 ulangan per sel.</p>
  <h4>Batas Cakupan</h4><p>Asumsi semua sel memiliki n pengamatan independen.</p>
  <h4>Keterkaitan</h4><p>Menentukan pembagi MSE dan parameter df₂ distribusi F pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan N − 1 sebagai df_E padahal sudah dikurangi parameter perlakuan.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan identitas jumlah df total</h3></summary>
  <p><strong>Catatan:</strong> Memastikan jumlah seluruh df sumber variasi tepat sama dengan df_T = N − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jumlah seluruh df sumber variasi tepat sama dengan df_T = N − 1.</p>
  <h4>Poin bahasan</h4><p>Memastikan jumlah seluruh df sumber variasi tepat sama dengan df_T = N − 1. Bagian ini memadukan identitas: (a − 1) + (b − 1) + (a − 1)(b − 1) + ab(n − 1) = abn − 1 = n − 1 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas: (a − 1) + (b − 1) + (a − 1)(b − 1) + ab(n − 1) = abn − 1 = N − 1 (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh kolom df dari atas ke bawah sebelum membagi SS dengan df untuk memperoleh MS.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Rancangan 2×3 (n=4, N=24) memiliki df [1, 2, 2, 18] yang berjumlah tepat 23 = 24 − 1. Latihan: Periksa apakah baris df [2, 3, 6, 24] valid untuk percobaan 3×4 dengan N = 36.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini wajib untuk mendeteksi kesalahan pengkodean rancangan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan verifikasi identitas SS pada Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi df total saat menyalin keluaran tabel ANOVA.</p>
  </details>

  <details>
  <summary><h3>E. Konsekuensi df_E = 0 pada rancangan tanpa replikasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hilangnya kemampuan uji F ketika n = 1 karena pembagian MSE = SSE / 0 tak terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hilangnya kemampuan uji F ketika n = 1 karena pembagian MSE = SSE / 0 tak terdefinisi.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan hilangnya kemampuan uji F ketika n = 1 karena pembagian MSE = SSE / 0 tak terdefinisi. Bagian ini memadukan pada n = 1 berlaku df_t = ab − 1 = df_a + df_b + df_ab sehingga tidak tersisa df untuk galat dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada n = 1 berlaku df_T = ab − 1 = df_A + df_B + df_AB sehingga tidak tersisa df untuk galat (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu rencanakan minimal n = 2 sebelum percobaan dijalankan agar df_E ≥ ab.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada 2×2 tanpa replikasi (N = 4), seluruh 3 df terserap oleh A (1), B (1), dan AB (1) sehingga df_E = 0. Latihan: Berapa tambahan minimum pengamatan agar rancangan 2×3 memiliki df_E = 6?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan plot setengah-normal untuk 2^k tanpa replikasi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar ke konstruksi kuadrat tengah MS dan uji F pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan uji F tetap valid meskipun hanya terdapat 1 pengamatan di setiap sel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Uji F untuk tiap sumber</h2></summary>
<p><strong>Catatan:</strong> Menghitung MS = SS/df serta rasio F untuk menguji signifikansi efek interaksi AB, efek A, dan efek B (Montgomery, 2020, Bab 5).</p>

  <details>
  <summary><h3>A. Menghitung kuadrat tengah (MS)</h3></summary>
  <p><strong>Catatan:</strong> Menormalisasi setiap jumlah kuadrat terhadap derajat kebebasannya agar dapat dibandingkan adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menormalisasi setiap jumlah kuadrat terhadap derajat kebebasannya agar dapat dibandingkan adil.</p>
  <h4>Poin bahasan</h4><p>Menormalisasi setiap jumlah kuadrat terhadap derajat kebebasannya agar dapat dibandingkan adil. Bagian ini memadukan rumus: msa = ssa/df_a, msb = ssb/df_b, msab = ssab/df_ab, dan mse = sse/df_e dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: MSA = SSA/df_A, MSB = SSB/df_B, MSAB = SSAB/df_AB, dan MSE = SSE/df_E (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi tiap SS dengan df pada baris sama; MSE adalah estimator takbias bagi σ².</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds2 (df = [1,1,1,4]), MSA=512, MSB=392, MSAB=72, MSE=8. Latihan: Hitung MSA, MSB, dan MSE bila SSA=90 (df=2), SSB=60 (df=1), SSE=40 (df=8).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk model efek tetap dengan galat homogen.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hasil SS (Bab 5) dan df (Bab 6) menjadi rasio F pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Langsung membandingkan SSA terhadap SSE tanpa membaginya dengan derajat kebebasan masing-masing.</p>
  </details>

  <details>
  <summary><h3>B. Uji F untuk interaksi AB terlebih dahulu</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bukti statistik mengenai apakah dampak satu faktor bergantung pada taraf faktor lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bukti statistik mengenai apakah dampak satu faktor bergantung pada taraf faktor lain.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi bukti statistik mengenai apakah dampak satu faktor bergantung pada taraf faktor lain. Bagian ini memadukan statistik uji: f_ab = msab / mse ~ f(df_ab, df_e) di bawah h₀ab benar dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik uji: F_AB = MSAB / MSE ~ F(df_AB, df_E) di bawah H₀AB benar (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan F_AB terhadap F_kritis(α; df_AB, df_E); tolak H₀AB bila F_AB melampaui F_kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, F_AB = 108/4 = 27.00 lebih dari F_kritis(0,05; 1, 8) = 5,32 sehingga tolak H₀AB. Latihan: Pada ds2, F_AB = 9.00; bandingkan dengan F_kritis(0,05; 1, 4) = 7,71 dan simpulkan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan uji satu arah sisi kanan pada distribusi F.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah gerbang sebelum membaca uji efek utama di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menarik simpulan dari efek utama A terlebih dahulu sebelum menguji interaksi AB.</p>
  </details>

  <details>
  <summary><h3>C. Uji F untuk efek utama A dan B</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio F bagi kedua efek utama memakai pembagi bersama MSE pada model efek tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio F bagi kedua efek utama memakai pembagi bersama MSE pada model efek tetap.</p>
  <h4>Poin bahasan</h4><p>Menghitung rasio F bagi kedua efek utama memakai pembagi bersama MSE pada model efek tetap. Bagian ini memadukan f_a = msa / mse dan f_b = msb / mse, dibandingkan terhadap f_kritis(α; df_a, df_e) dan f_kritis(α; df_b, df_e) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_A = MSA / MSE dan F_B = MSB / MSE, dibandingkan terhadap F_kritis(α; df_A, df_E) dan F_kritis(α; df_B, df_E) (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan F_A dan F_B secara langsung bila H₀AB tidak ditolak; jika H₀AB ditolak, tafsirkan hati-hati bersama efek sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, F_A = 75.00 dan F_B = 147.00 pada df = (1, 8). Latihan: Pada ds2 (MSE = 8, df_E = 4), hitung F_A = 512/8 dan F_B = 392/8 lalu uji pada F_kritis = 7,71.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila salah satu faktor acak (model campuran memiliki penyebut MSAB).</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji interaksi Subbab B menuju tabel distribusi F di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan MSAB sebagai penyebut F_A pada model efek tetap padahal yang tepat adalah MSE.</p>
  </details>

  <details>
  <summary><h3>D. Membaca nilai F kritis dari tabel distribusi F</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang penolakan H₀ sesuai pasangan derajat kebebasan (df₁, df₂) dan taraf nyata α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang penolakan H₀ sesuai pasangan derajat kebebasan (df₁, df₂) dan taraf nyata α.</p>
  <h4>Poin bahasan</h4><p>Menetapkan ambang penolakan H₀ sesuai pasangan derajat kebebasan (df₁, df₂) dan taraf nyata α. Bagian ini memadukan f_kritis = f_{α; df₁, df₂}; urutan df₁ (pembilang) dan df₂ (penyebut) tidak boleh tertukar dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_kritis = F_{α; df₁, df₂}; urutan df₁ (pembilang) dan df₂ (penyebut) tidak boleh tertukar (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan kolom df₁ di atas tabel dan baris df₂ di sisi kiri tabel untuk α = 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: F(0,05; 1, 8) = 5,32, sedangkan F(0,05; 8, 1) ≈ 238,9 — sangat berbeda bila terbalik. Latihan: Tentukan pasangan (df₁, df₂) yang dicari di tabel untuk menguji faktor B pada rancangan 2×3 dengan n = 4 ulangan.</p>
  <h4>Batas Cakupan</h4><p>Untuk nilai p presisi di luar tabel cetak, gunakan fungsi perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan batas keputusan bagi statistik F pada Subbab B–C.</p>
  <h4>Kesalahan umum</h4><p>Menukar kolom df₁ (perlakuan) dengan baris df₂ (galat) saat membaca tabel F.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi normalitas dan homogenitas ragam</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi syarat agar distribusi statistik F yang dipakai benar-benar tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi syarat agar distribusi statistik F yang dipakai benar-benar tepat.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi syarat agar distribusi statistik F yang dipakai benar-benar tepat. Bagian ini memadukan sisaan e_ijk = y_ijk − ȳ_ij diasumsikan independen, normal, serta memiliki varians σ² sama antar sel dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisaan e_ijk = Y_ijk − ȳ_ij diasumsikan independen, normal, serta memiliki varians σ² sama antar sel (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot sisaan terhadap nilai prediksi sel (cek pola corong) dan plot kuantil normal sisaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, sisaan tiap sel persis [−2, 0, +2] dengan varians sel konstan s² = 4,0 sehingga asumsi homogenitas terpenuhi. Latihan: Sebutkan bahaya utama bila satu sel memiliki simpangan baku 10 kali lebih besar dari tiga sel lainnya.</p>
  <h4>Batas Cakupan</h4><p>Uji formal Levene atau Shapiro–Wilk hanya dijelaskan ringkas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjaga keabsahan seluruh nilai F sebelum masuk ke tabel lengkap Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerima nilai p kecil tanpa pernah memeriksa sebaran sisaan terhadap kemungkinan ragam takhomogen.</p>
  </details>

  <details>
  <summary><h3>F. Mengapa MSE menjadi penyebut bersama model tetap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas nilai harapan kuadrat tengah (EMS) pada model efek tetap (Kutner et al.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara ringkas nilai harapan kuadrat tengah (EMS) pada model efek tetap (Kutner et al., 2005, Bab 19).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan secara ringkas nilai harapan kuadrat tengah (EMS) pada model efek tetap (Kutner et al., 2005, Bab 19). Bagian ini memadukan di bawah h₀, e[msa] = e[msb] = e[msab] = e[mse] = σ² sehingga rasio f mengikuti distribusi f sentral dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Di bawah H₀, E[MSA] = E[MSB] = E[MSAB] = E[MSE] = σ² sehingga rasio F mengikuti distribusi F sentral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah seluruh taraf A dan B dipilih tetap; bila ya, gunakan MSE sebagai penyebut ketiga uji F.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Saat α₂ = +5 ada di ds1, E[MSA] = σ² + bn Σ α_i² / df_A = 4 + 300 = 304 jauh melampaui E[MSE] = 4. Latihan: Apa yang berubah pada penyebut uji F bila faktor A adalah sampel acak blok lokasi?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan EMS penuh bagi model acak/campuran tidak termasuk dalam Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mempersiapkan penyusunan tabel ANOVA baku di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus pembagi model tetap pada percobaan efek campuran yang sebenarnya membutuhkan penyebut MSAB.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Tabel ANOVA dua faktor</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh sumber variasi, SS, df, MS, F, dan p-value dalam satu tabel standar siap publikasi (Walpole et al., 2012, Bab 14).</p>

  <details>
  <summary><h3>A. Urutan baku baris dan kolom tabel ANOVA</h3></summary>
  <p><strong>Catatan:</strong> Menata kolom Sumber Variasi, SS, df, MS, F, dan p-value secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menata kolom Sumber Variasi, SS, df, MS, F, dan p-value secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Menata kolom Sumber Variasi, SS, df, MS, F, dan p-value secara konsisten. Bagian ini memadukan urutan baris: faktor a, faktor b, interaksi ab, galat (error), dan total dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan baris: Faktor A, Faktor B, Interaksi AB, Galat (Error), dan Total (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat lima baris utama dan pastikan sel MS, F, p-value dikosongkan pada baris Total (F dan p juga kosong di Galat).</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Tabel ANOVA 2×2 menampilkan 3 baris sumber uji (A, B, AB), 1 baris galat pembanding, dan 1 baris total penyeimbang. Latihan: Rancang kerangka kosong tabel ANOVA 2×3 dengan kolom lengkap tanpa angka.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format ANOVA seimbang dua faktor.</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan seluruh keluaran Bab 5–7 menjadi satu artefak ringkas.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom F dan p-value pada baris Total atau mencampur urutan Galat di atas Interaksi.</p>
  </details>

  <details>
  <summary><h3>B. Mengisi tabel lengkap kasus Suhu × Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu tabel ANOVA terhitung utuh dari data mentah sampai rasio F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan satu tabel ANOVA terhitung utuh dari data mentah sampai rasio F.</p>
  <h4>Poin bahasan</h4><p>Menyajikan satu tabel ANOVA terhitung utuh dari data mentah sampai rasio F. Bagian ini memadukan seluruh nilai berasal dari verifikasi python terhadap data ds1 (n = 12, n = 3) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh nilai berasal dari verifikasi Python terhadap data ds1 (N = 12, n = 3) (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi SS tiap sumber dengan df-nya lalu bagi MS sumber dengan MSE = 4,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: A (SS=300, df=1, MS=300, F=75.00); B (SS=588, df=1, MS=588, F=147.00); AB (SS=108, df=1, MS=108, F=27.00); Galat (SS=32, df=8, MS=4); Total (SS=1028, df=11). Latihan: Lengkapi baris yang sama untuk kasus ds2 (Katalis × Tekanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan baris tambahan koefisien R² atau uji normalitas dalam tabel inti.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan utama untuk latihan Bab 13 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan MS terlalu kasar sebelum membaginya dengan MSE sehingga nilai F meleset.</p>
  </details>

  <details>
  <summary><h3>C. Audit keseimbangan baris SS dan df</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan cek integritas aritmetika dua kolom kunci pada tabel ANOVA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan cek integritas aritmetika dua kolom kunci pada tabel ANOVA.</p>
  <h4>Poin bahasan</h4><p>Menerapkan cek integritas aritmetika dua kolom kunci pada tabel ANOVA. Bagian ini memadukan cek wajib: σ ss = sst dan σ df = n − 1 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek wajib: Σ SS = SST dan Σ df = N − 1 (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan kolom SS dan df terpisah; selisih nol menandakan bebas kesalahan salin.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, SS: 300+588+108+32 = 1.028; df: 1+1+1+8 = 11 (N−1). Latihan: Temukan angka yang salah ketik dalam tabel: SS = [120, 80, 40, 60; Total 290] dan df = [1, 1, 1, 12; Total 15].</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan aritmetika tidak mendeteksi salah pemilihan model atau asumsi.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan salin sebelum membaca keputusan p-value pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Langsung menafsirkan nilai F tanpa mengecek apakah penjumlahan baris SS tepat sama dengan Total.</p>
  </details>

  <details>
  <summary><h3>D. Membaca kolom p-value dan keputusan α = 0,05</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan besaran F hitung terhadap peluang ekstrem p-value dan aturan tolak H₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan besaran F hitung terhadap peluang ekstrem p-value dan aturan tolak H₀.</p>
  <h4>Poin bahasan</h4><p>Mengaitkan besaran F hitung terhadap peluang ekstrem p-value dan aturan tolak H₀. Bagian ini memadukan tolak h₀ apabila p-value kurang dari taraf nyata α = 0,05 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tolak H₀ apabila p-value kurang dari taraf nyata α = 0,05 (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai F_A, F_B, dan F_AB secara akurat terhadap F_kritis(0,05; 1, 8) = 5,32.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, nilai F_A = 75,00, F_B = 147,00, dan F_AB = 27,00 seluruhnya melampaui F_kritis = 5,32 sehingga p-value masing-masing kurang dari 0,001 (ketiganya signifikan). Latihan: Jika uji lain memberi F_AB = 4,10 dengan F_kritis = 5,32, bagaimana keputusan terhadap H₀AB pada α = 0,05?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim p-value sebagai peluang bahwa H₀ benar.</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil numerik Subbab B–C ke tafsir substantif Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa semua nilai F ≥ 75 padahal F_AB sebenarnya bernilai 27,00.</p>
  </details>

  <details>
  <summary><h3>E. Gaya pelaporan tabel dalam naskah ilmiah</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil uji ANOVA ringkas dalam paragraf teks mengikuti konvensi statistik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil uji ANOVA ringkas dalam paragraf teks mengikuti konvensi statistik modern.</p>
  <h4>Poin bahasan</h4><p>Menyajikan hasil uji ANOVA ringkas dalam paragraf teks mengikuti konvensi statistik modern. Bagian ini memadukan format baku: f(df₁, df₂) = nilai, p kurang dari batas; sertakan rata-rata sel pendukung dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Format baku: F(df₁, df₂) = nilai, p kurang dari batas; sertakan rata-rata sel pendukung (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan uji interaksi terlebih dahulu sebelum merinci efek sederhana atau efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: &quot;Terdapat interaksi signifikan antara suhu dan waktu, F(1, 8) = 27,00, p kurang dari 0,001; waktu lama menaikkan rendemen jauh lebih besar pada suhu tinggi.&quot; Latihan: Tulis satu kalimat pelaporan baku bagi hasil uji interaksi ds2 (F_AB = 9,00, df = 1, 4, p = 0,040).</p>
  <h4>Batas Cakupan</h4><p>Format tabel dapat disesuaikan sedikit menurut gaya selingkung jurnal tujuan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantarkan pembahasan tafsiran interaksi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hanya nilai p tanpa menuliskan rasio F maupun derajat kebebasan (df₁, df₂).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tafsiran interaksi yang berarti</h2></summary>
<p><strong>Catatan:</strong> Memaknai signifikansi interaksi secara statistik sekaligus praktis dalam konteks pengambilan keputusan (Kutner et al., 2005, Bab 19).</p>

  <details>
  <summary><h3>A. Prioritas interaksi di atas efek utama</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa interaksi signifikan membatalkan tafsir tunggal efek utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa interaksi signifikan membatalkan tafsir tunggal efek utama.</p>
  <h4>Poin bahasan</h4><p>Menegaskan bahwa interaksi signifikan membatalkan tafsir tunggal efek utama. Bagian ini memadukan efek faktor a menjadi fungsi dari taraf faktor b: δ_a(j) = ȳ₂j − ȳ₁j dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek faktor A menjadi fungsi dari taraf faktor B: Δ_A(j) = ȳ₂j − ȳ₁j (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan tabel efek sederhana per kolom B alih-alih satu rata-rata gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, jangan hanya menulis &quot;suhu tinggi +10&quot;; laporkan &quot;+4 pada waktu singkat dan +16 pada waktu lama&quot;. Latihan: Mengapa klaim &quot;Metode 2 lebih baik +7 poin&quot; menyesatkan pada ds3 (sel 64, 74, 80, 72)?</p>
  <h4>Batas Cakupan</h4><p>Prinsip ini berlaku untuk model tetap maupun laporan eksperimen terapan.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan keputusan Bab 8.D menjadi aturan penafsiran utama.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan pembahasan interaksi dari ringkasan eksekutif meski F_AB signifikan.</p>
  </details>

  <details>
  <summary><h3>B. Signifikansi statistik vs makna praktis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bukti penolakan H₀ dari besarnya manfaat nyata di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bukti penolakan H₀ dari besarnya manfaat nyata di lapangan.</p>
  <h4>Poin bahasan</h4><p>Membedakan bukti penolakan H₀ dari besarnya manfaat nyata di lapangan. Bagian ini memadukan pada sampel sangat besar, interaksi mungil 0,2 unit dapat menghasilkan p sangat kecil meski tak berarti ekonomis dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sampel sangat besar, interaksi mungil 0,2 unit dapat menghasilkan p sangat kecil meski tak berarti ekonomis (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih interaksi terhadap ambang manfaat minimum praktis di bidang terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Bila tambahan panen akibat interaksi hanya 0,05 ton/ha sementara biaya kombinasi naik dua kali lipat, interaksi tak layak dieksploitasi. Latihan: Jika efek interaksi 6,0 poin pada rendemen (nilai jual Rp10.000/poin) dan biaya naik Rp200.000, apakah menguntungkan secara praktis?</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan pertimbangan biaya dan konteks domain di luar angka p-value.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab A sebelum membedakan pola ordinal dan disordinal di Subbab C–D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap p kurang dari 0,05 otomatis wajib mengubah prosedur operasional.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan interaksi ordinal (tanpa silang)</h3></summary>
  <p><strong>Catatan:</strong> Memaknai kasus di mana arah keunggulan tetap sama tetapi besarannya berubah tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaknai kasus di mana arah keunggulan tetap sama tetapi besarannya berubah tajam.</p>
  <h4>Poin bahasan</h4><p>Memaknai kasus di mana arah keunggulan tetap sama tetapi besarannya berubah tajam. Bagian ini memadukan kedua selisih sederhana bertanda sama (+ dan + atau − dan −) namun besarnya jauh berbeda dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua selisih sederhana bertanda sama (+ dan + atau − dan −) namun besarnya jauh berbeda (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpulkan pemenang umum tetap berlaku, tetapi soroti titik kombinasi yang memberi lonjakan terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, Suhu Tinggi selalu unggul di kedua waktu, namun selisihnya melebar empat kali lipat di Waktu Lama (16 vs 4). Latihan: Klasifikasikan sel [40, 48, 44, 64] sebagai ordinal atau disordinal dan jelaskan artinya.</p>
  <h4>Batas Cakupan</h4><p>Terhubung langsung dengan pola divergen pada grafik profil Bab 4.C.</p>
  <h4>Keterkaitan</h4><p>Mempertajam interpretasi sebelum membahas pembalikan peringkat pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tidak ada interaksi hanya karena faktor yang sama menang di kedua kolom.</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan interaksi disordinal (bersilang)</h3></summary>
  <p><strong>Catatan:</strong> Memaknai kondisi saat pilihan terbaik berganti total bergantung pada taraf faktor pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaknai kondisi saat pilihan terbaik berganti total bergantung pada taraf faktor pasangan.</p>
  <h4>Poin bahasan</h4><p>Memaknai kondisi saat pilihan terbaik berganti total bergantung pada taraf faktor pasangan. Bagian ini memadukan tanda selisih sederhana berubah antar taraf b sehingga tak ada satu taraf a yang selalu unggul dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda selisih sederhana berubah antar taraf B sehingga tak ada satu taraf A yang selalu unggul (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat panduan rekomendasi bersyarat: gunakan taraf A₁ saat kondisi B₂ dan A₂ saat kondisi B₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds3, gunakan Metode 2 bila durasi belajar singkat (80 vs 64), tetapi Metode 1 jika durasi lama (74 vs 72). Latihan: Susun rekomendasi bersyarat bagi matriks sel [12, 22, 20, 14].</p>
  <h4>Batas Cakupan</h4><p>Relevan untuk keputusan segmentasi lahan, pasien, atau pengguna.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan implikasi keputusan dari pola silang pada Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Memilih pemenang berdasarkan rata-rata keseluruhan padahal menimbulkan kerugian pada satu subkelompok.</p>
  </details>

  <details>
  <summary><h3>E. Komunikasi visual interaksi ke pengambil keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan hasil faktorial tanpa jargon teknis melalui grafik dan tabel sel sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan hasil faktorial tanpa jargon teknis melalui grafik dan tabel sel sederhana.</p>
  <h4>Poin bahasan</h4><p>Menyampaikan hasil faktorial tanpa jargon teknis melalui grafik dan tabel sel sederhana. Bagian ini memadukan tampilkan tiga elemen: rata-rata sel, selisih sederhana, dan grafik garis profil dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tampilkan tiga elemen: rata-rata sel, selisih sederhana, dan grafik garis profil (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari istilah &quot;kuadrat tengah&quot; atau &quot;df&quot; di ringkasan manajerial; fokuskan pada selisih hasil terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Kalimat manajerial ds1: &quot;Kombinasi suhu tinggi dan waktu lama memberi rendemen 96%, unggul 16 poin dari suhu rendah berdurasi sama.&quot; Latihan: Ringkas temuan ds3 menjadi satu kalimat mudah dipahami bagi kepala sekolah.</p>
  <h4>Batas Cakupan</h4><p>Tabel ANOVA lengkap tetap dilampirkan di bagian teknis atau lampiran laporan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantarkan teknik uji lanjutan pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan keluaran statistik mentah tanpa grafik profil maupun narasi selisih satuan asli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tindak lanjut pada interaksi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan analisis efek sederhana, uji Tukey, dan keputusan penyederhanaan model pasca-ANOVA (Montgomery, 2020, Bab 5).</p>

  <details>
  <summary><h3>A. Uji efek sederhana (simple effects)</h3></summary>
  <p><strong>Catatan:</strong> Menguji perbedaan taraf faktor A secara terpisah di dalam setiap taraf faktor B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji perbedaan taraf faktor A secara terpisah di dalam setiap taraf faktor B.</p>
  <h4>Poin bahasan</h4><p>Menguji perbedaan taraf faktor A secara terpisah di dalam setiap taraf faktor B. Bagian ini memadukan ss_{a pada b=j} = (n/2)(ȳ₂j − ȳ₁j)² pada dua taraf a dengan df = 1, dibandingkan terhadap mse dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>SS_{A pada B=j} = (n/2)(ȳ₂j − ȳ₁j)² pada dua taraf A dengan df = 1, dibandingkan terhadap MSE (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F_sederhana = SS_{A pada B=j} / MSE untuk tiap j.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (n=3, MSE=4), di Waktu Singkat: SS = 1,5(76−72)² = 24 (F = 6,0); di Waktu Lama: SS = 1,5(96−80)² = 384 (F = 96,0). Latihan: Hitung SS efek sederhana Waktu di Suhu Rendah (72 vs 80) dan di Suhu Tinggi (76 vs 96).</p>
  <h4>Batas Cakupan</h4><p>Memakai MSE gabungan dari model penuh sebagai pembanding ragam.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah utama tindak lanjut saat interaksi Bab 9 dinyatakan signifikan.</p>
  <h4>Kesalahan umum</h4><p>Membagi data menjadi subkelompok terpisah yang mengurangi df_E dan daya uji statistik.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan sel terbaik terhadap sel lainnya</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keunggulan kombinasi optimum terhadap alternatif kedua tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur keunggulan kombinasi optimum terhadap alternatif kedua tertinggi.</p>
  <h4>Poin bahasan</h4><p>Mengukur keunggulan kombinasi optimum terhadap alternatif kedua tertinggi. Bagian ini memadukan selisih titik ȳ_maks − ȳ_kedua dinilai terhadap batas beda nyata minimum dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih titik ȳ_maks − ȳ_kedua dinilai terhadap batas beda nyata minimum (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh rata-rata sel dari tertinggi ke terendah dan hitung selisih berpasangan penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, urutan sel ialah 96, 80, 76, 72; sel terbaik unggul +16 poin dari posisi kedua (80). Latihan: Pada ds3, urutkan keempat sel dan hitung selisih dua sel teratas.</p>
  <h4>Batas Cakupan</h4><p>Selisih sampel terbaik perlu diuji agar tidak sekadar fluktuasi acak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efek sederhana Subbab A sebelum mengontrol galat keluarga di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih rata-rata sel tertinggi tanpa mengecek apakah selisihnya melampaui margin galat.</p>
  </details>

  <details>
  <summary><h3>C. Kontrol galat keluarga dengan Tukey HSD</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembengkakan peluang salah tolak (Type I error) saat menguji seluruh pasangan sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pembengkakan peluang salah tolak (Type I error) saat menguji seluruh pasangan sel.</p>
  <h4>Poin bahasan</h4><p>Mencegah pembengkakan peluang salah tolak (Type I error) saat menguji seluruh pasangan sel. Bagian ini memadukan beda nyata tukey: hsd = q_{α; ab, df_e} · √(mse / n) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda nyata Tukey: HSD = q_{α; ab, df_E} · √(MSE / n) (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak kesamaan sepasang sel jika |ȳ_ij − ȳ_kl| melampaui nilai HSD.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Untuk ds1 (ab=4, df_E=8, MSE=4, n=3, q₀.₀₅ ≈ 4,53), HSD = 4,53 × √(4/3) ≈ 5,23; selisih 96−80 = 16 lebih dari 5,23 (berbeda nyata). Latihan: Apakah selisih 76−72 = 4 pada ds1 signifikan menurut HSD = 5,23?</p>
  <h4>Batas Cakupan</h4><p>Asumsi ukuran ulangan tiap sel sama besar (rancangan seimbang).</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan perbandingan banyak pasangan setelah Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan enam uji-t terpisah pada α = 0,05 tanpa koreksi galat keluarga.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur bila interaksi tidak signifikan</h3></summary>
  <p><strong>Catatan:</strong> Mengalihkan fokus ke uji efek utama A dan B ketika H₀AB gagal ditolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalihkan fokus ke uji efek utama A dan B ketika H₀AB gagal ditolak.</p>
  <h4>Poin bahasan</h4><p>Mengalihkan fokus ke uji efek utama A dan B ketika H₀AB gagal ditolak. Bagian ini memadukan jika interaksi nol, perbedaan antar taraf a dapat diuji memakai rata-rata marjinal ȳ_i· dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika interaksi nol, perbedaan antar taraf A dapat diuji memakai rata-rata marjinal ȳ_i· (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa p_A dan p_B langsung; bila faktor memiliki ≥ 3 taraf, lanjutkan uji Tukey pada taraf marjinal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika suatu percobaan menghasilkan F_AB = 1,80 (p = 0,25), interaksi tidak signifikan pada α = 0,05 sehingga efek utama A dan B dapat ditafsirkan langsung. Latihan: Jelaskan perbedaan langkah tindak lanjut bila p_AB = 0,42 vs p_AB = 0,002.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangkan daya uji sebelum mengabaikan interaksi pada n sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Menjaga alur keputusan lengkap dibanding kasus signifikan Subbab A–C.</p>
  <h4>Kesalahan umum</h4><p>Tetap membatasi kesimpulan pada efek sederhana saja meski tidak ada bukti interaksi maupun perbedaan efek.</p>
  </details>

  <details>
  <summary><h3>E. Pertimbangan menggabungkan SSAB ke SSE (pooling)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas aturan hati-hati sebelum menyederhanakan model penuh ke model aditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas aturan hati-hati sebelum menyederhanakan model penuh ke model aditif.</p>
  <h4>Poin bahasan</h4><p>Mengulas aturan hati-hati sebelum menyederhanakan model penuh ke model aditif. Bagian ini memadukan pooling hanya disarankan jika p_ab sangat besar (mis dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pooling hanya disarankan jika p_AB sangat besar (mis. lebih dari 0,25) dan alasan fisis mendukung ketiadaan interaksi (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan SSAB + SSE dan df_AB + df_E untuk memperoleh MSE gabungan ber-df lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Bila eksperimen kecil menghasilkan SSAB = 2 (df = 1) dan SSE = 40 (df = 8), p_AB ≈ 0,54 memungkinkan pooling menjadi SSE_baru = 42 (df = 9, MSE = 4,67). Latihan: Mengapa pooling berbahaya jika p_AB = 0,08?</p>
  <h4>Batas Cakupan</h4><p>Banyak praktisi memilih tetap mempertahankan model penuh demi kehati-hatian statistik.</p>
  <h4>Keterkaitan</h4><p>Mewakili opsi penyederhanaan sesudah Subbab D sebelum menetapkan setelan akhir.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan SSAB signifikan ke galat sehingga MSE menggelembung dan menyamarkan efek utama nyata.</p>
  </details>

  <details>
  <summary><h3>F. Penetapan rekomendasi kombinasi optimal</h3></summary>
  <p><strong>Catatan:</strong> Memadukan signifikansi statistik, ukuran selisih, dan kendala sumber daya untuk keputusan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan signifikansi statistik, ukuran selisih, dan kendala sumber daya untuk keputusan akhir.</p>
  <h4>Poin bahasan</h4><p>Memadukan signifikansi statistik, ukuran selisih, dan kendala sumber daya untuk keputusan akhir. Bagian ini memadukan setelan optimum adalah sel yang memaksimalkan nilai bersih (manfaat hasil dikurangi biaya) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelan optimum adalah sel yang memaksimalkan nilai bersih (manfaat hasil dikurangi biaya) (Montgomery, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau seluruh sel yang tidak berbeda nyata dari sel tertinggi menurut Tukey HSD, lalu pilih yang paling hemat biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, sel (Tinggi, Lama) jelas unggul 96 vs 80 (beda lebih dari HSD 5,23); pilih setelan ini bila biaya tambahan energi masih di bawah nilai 16 poin rendemen. Latihan: Jika sel (1,2) = 80 dan sel (2,2) = 82 tidak berbeda nyata (HSD = 5,23), mana yang dipilih bila (2,2) jauh lebih mahal?</p>
  <h4>Batas Cakupan</h4><p>Keputusan bisnis penuh mengintegrasikan analisis biaya pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar ke metode kontras tabel tanda di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih kombinasi paling mahal hanya karena rata-rata sampelnya unggul tipis di bawah batas HSD.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel efek dan interaksi</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan matriks kontras tanda (+/−) untuk menghitung efek penuh dan SS secara ringkas pada rancangan 2² (Montgomery, 2020, Bab 6).</p>

  <details>
  <summary><h3>A. Menyusun matriks tanda (+1/−1) rancangan 2²</h3></summary>
  <p><strong>Catatan:</strong> Membentuk tabel kombinasi perlakuan standar Yates untuk faktor A, B, dan interaksi AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk tabel kombinasi perlakuan standar Yates untuk faktor A, B, dan interaksi AB.</p>
  <h4>Poin bahasan</h4><p>Membentuk tabel kombinasi perlakuan standar Yates untuk faktor A, B, dan interaksi AB. Bagian ini memadukan empat baris: (1) = (−,−,+), a = (+,−,−), b = (−,+,−), ab = (+,+,+); kolom ab = a × b dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat baris: (1) = (−,−,+), a = (+,−,−), b = (−,+,−), ab = (+,+,+); kolom AB = A × B (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kolom A dan B bergantian, lalu kalikan tanda tiap baris untuk membentuk kolom interaksi AB.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Baris sel (2,1) memiliki A = +1 dan B = −1 sehingga AB = (+1)(−1) = −1. Latihan: Tuliskan baris lengkap tabel tanda untuk sel suhu tinggi dan waktu lama (2,2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku spesifik bagi rancangan dua taraf (2² atau 2^k).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penulisan rumus kontras efek dari Bab 2–3.</p>
  <h4>Kesalahan umum</h4><p>Salah mengalikan tanda (−1)(−1) = −1 pada baris dasar (1) sehingga kolom AB tidak ortogonal.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung efek dari jumlah sel dan tanda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kontras total sel untuk memperoleh Efek_A, Efek_B, dan Efek_AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kontras total sel untuk memperoleh Efek_A, Efek_B, dan Efek_AB.</p>
  <h4>Poin bahasan</h4><p>Menerapkan kontras total sel untuk memperoleh Efek_A, Efek_B, dan Efek_AB. Bagian ini memadukan rumus: efek = kontras / (2n), dengan kontras = σ (tanda_ij × total_ij) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: Efek = Kontras / (2n), dengan Kontras = Σ (tanda_ij × Total_ij) (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan tiap rata-rata sel dengan tanda kolom, jumlahkan, lalu bagi 2 (atau bagi 2n bila memakai total sel).</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 [72, 76, 80, 96]: Efek_A = (−72+76−80+96)/2 = 10.0; Efek_B = (−72−76+80+96)/2 = 14.0; Efek_AB = (+72−76−80+96)/2 = 6.0. Latihan: Hitung Efek_AB memakai tabel tanda untuk rata-rata sel ds2 [42, 52, 50, 72].</p>
  <h4>Batas Cakupan</h4><p>Hanya tepat untuk rancangan seimbang bertaraf dua.</p>
  <h4>Keterkaitan</h4><p>Mengubah matriks Subbab A menjadi estimasi angka yang langsung siap dibandingkan.</p>
  <h4>Kesalahan umum</h4><p>Membagi jumlah kontras dengan 4 alih-alih 2 saat menghitung efek penuh dari rata-rata sel.</p>
  </details>

  <details>
  <summary><h3>C. Beda efek penuh dan parameter koefisien model</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan notasi teknik industri (efek penuh Montgomery) dan notasi statistika (koefisien regresi β).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan notasi teknik industri (efek penuh Montgomery) dan notasi statistika (koefisien regresi β).</p>
  <h4>Poin bahasan</h4><p>Menyelaraskan notasi teknik industri (efek penuh Montgomery) dan notasi statistika (koefisien regresi β). Bagian ini memadukan koefisien model regresi berkode x₁, x₂ ∈ {−1, +1} bernilai tepat setengah dari efek penuh: β_i = ½ efek_i dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien model regresi berkode x₁, x₂ ∈ {−1, +1} bernilai tepat setengah dari efek penuh: β_i = ½ Efek_i (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menulis persamaan prediksi ŷ = β₀ + β₁ x₁ + β₂ x₂ + β₁₂ x₁x₂, bagi setiap efek penuh dengan 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, ŷ = 81 + 5x₁ + 7x₂ + 3x₁x₂; uji sel (2,2) dengan x₁=+1, x₂=+1 memberi 81+5+7+3 = 96. Latihan: Tulis persamaan prediksi berkode untuk ds2 (grand mean 54, Efek_A=16, Efek_B=14, Efek_AB=6).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke model polinomial kuadratik (butuh taraf ketiga).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konvensi Bab 1.C dengan tabel kontras Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan efek penuh langsung ke persamaan berkode sehingga prediksi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan langsung kuadrat efek dengan SS</h3></summary>
  <p><strong>Catatan:</strong> Menghitung SSA, SSB, dan SSAB seketika dari nilai efek penuh rancangan 2².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung SSA, SSB, dan SSAB seketika dari nilai efek penuh rancangan 2².</p>
  <h4>Poin bahasan</h4><p>Menghitung SSA, SSB, dan SSAB seketika dari nilai efek penuh rancangan 2². Bagian ini memadukan rumus: ss = n · (efek)² = (kontras)² / (4n) = (kontras)² / n dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: SS = n · (Efek)² = (Kontras)² / (4n) = (Kontras)² / N (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan masing-masing nilai efek lalu kalikan dengan banyaknya ulangan per sel n.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (n=3), SSA = 3(10)² = 300, SSB = 3(14)² = 588, dan SSAB = 3(6)² = 108. Latihan: Verifikasi SSA, SSB, dan SSAB untuk ds2 (n=2, Efek_A=16, Efek_B=14, Efek_AB=6).</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk rancangan 2² seimbang dengan 1 df per kontras.</p>
  <h4>Keterkaitan</h4><p>Mempercepat perhitungan jumlah kuadrat dibandingkan cara manual Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan kuadrat efek dengan total pengamatan N = 4n bukan dengan ulangan sel n.</p>
  </details>

  <details>
  <summary><h3>E. Audit sifat ortogonal kolom tabel tanda</h3></summary>
  <p><strong>Catatan:</strong> Memastikan estimasi tiap efek bebas satu sama lain lewat hasil kali dalam nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan estimasi tiap efek bebas satu sama lain lewat hasil kali dalam nol.</p>
  <h4>Poin bahasan</h4><p>Memastikan estimasi tiap efek bebas satu sama lain lewat hasil kali dalam nol. Bagian ini memadukan dua kolom ortogonal memenuhi σ c_{1i} c_{2i} = 0 dan tiap kolom berjumlah nol dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua kolom ortogonal memenuhi Σ c_{1i} c_{2i} = 0 dan tiap kolom berjumlah nol (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jumlah setiap kolom (harus 0) serta jumlah hasil kali pasangan (A·B, A·AB, B·AB).</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Perkalian kolom A=[−1,+1,−1,+1] dan AB=[+1,−1,−1,+1] menghasilkan [−1,−1,+1,+1] berjumlah 0. Latihan: Buktikan kolom B dan kolom AB juga ortogonal.</p>
  <h4>Batas Cakupan</h4><p>Ortogonalitas akan rusak jika terdapat sel yang jumlah ulangannya berkurang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mendasari tinjauan kesalahan umum pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda kolom tetap ortogonal meskipun salah satu pengamatan hilang dari tabel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum faktorial</h2></summary>
<p><strong>Catatan:</strong> Merangkum lima jebakan konseptual dan komputasi tersering pada ANOVA dua faktor beserta koreksinya (Kutner et al., 2005, Bab 19).</p>

  <details>
  <summary><h3>A. Menafsirkan efek utama saat interaksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya merangkum efek rata-rata ketika perbedaan sederhana berubah tajam antar taraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahaya merangkum efek rata-rata ketika perbedaan sederhana berubah tajam antar taraf.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahaya merangkum efek rata-rata ketika perbedaan sederhana berubah tajam antar taraf. Bagian ini memadukan klaim efek utama tanpa syarat hanya valid jika h₀ab tidak ditolak dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim efek utama tanpa syarat hanya valid jika H₀AB tidak ditolak (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa baris AB lebih dulu; bila p_AB kurang dari 0,05, ganti laporan menjadi tabel efek sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds3, menyebut &quot;Metode 2 unggul +6&quot; menyesatkan karena pada durasi lama ia justru kalah −2. Latihan: Koreksi kesimpulan &quot;Pupuk P2 selalu meningkatkan panen +1 ton/ha&quot; jika di V1 naik +0,2 dan di V2 naik +1,8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validitas kesimpulan riset terapan.</p>
  <h4>Keterkaitan</h4><p>Merangkum peringatan yang muncul sejak Bab 2.D dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyalin angka efek utama dari perangkat lunak dan melewatkan grafik interaksi.</p>
  </details>

  <details>
  <summary><h3>B. Merancang faktorial 2×2 tanpa replikasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsekuensi hilangnya derajat kebebasan galat pada n = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis konsekuensi hilangnya derajat kebebasan galat pada n = 1.</p>
  <h4>Poin bahasan</h4><p>Menganalisis konsekuensi hilangnya derajat kebebasan galat pada n = 1. Bagian ini memadukan df_e = ab(n − 1) = 0 sehingga mse tak terdefinisi dan uji f tidak dapat dijalankan dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>df_E = ab(n − 1) = 0 sehingga MSE tak terdefinisi dan uji F tidak dapat dijalankan (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan paling sedikit n = 2 ulangan independen per sel sebelum pengumpulan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada 2×2 dengan 4 nilai tunggal, tak ada cara memisahkan sinyal interaksi dari derau acak. Latihan: Berapa biaya minimum pengamatan tambahan bila 1 ulangan berbiaya Rp50.000 untuk mengubah 2×2 dari n=1 ke n=2?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas rancangan pecahan atau center points lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori df Bab 6.E dengan perencanaan percobaan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengulangan pengukuran alat yang sama pada satu sampel identik sebagai replikasi sejati.</p>
  </details>

  <details>
  <summary><h3>C. Memakai rumus seimbang pada data takseimbang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rusaknya sifat ortogonal dekomposisi jumlah kuadrat bila n_ij berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rusaknya sifat ortogonal dekomposisi jumlah kuadrat bila n_ij berbeda.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan rusaknya sifat ortogonal dekomposisi jumlah kuadrat bila n_ij berbeda. Bagian ini memadukan saat n_ij tidak sama, ssa + ssb + ssab + sse ≠ sst bila memakai rumus seimbang dasar dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat n_ij tidak sama, SSA + SSB + SSAB + SSE ≠ SST bila memakai rumus seimbang dasar (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan model linear regresi dengan SS Tipe III pada perangkat lunak saat data takseimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika satu pengamatan hilang di sel (2,2), jumlah ulangan menjadi [3, 3, 3, 2] sehingga rata-rata marjinal menjadi bias. Latihan: Mengapa membuang acak ulangan sel lain demi memaksa seimbang juga mengurangi daya uji?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan matriks penuh SS Tipe III dibahas di buku pemodelan linear lanjut.</p>
  <h4>Keterkaitan</h4><p>Menandai batas keabsahan rumus manual Bab 5 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menjumlahkan rata-rata sel tanpa bobot n_ij saat menghitung grand mean data takseimbang.</p>
  </details>

  <details>
  <summary><h3>D. Mengabaikan pemeriksaan ragam homogen antar sel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan risiko rasio F yang menyesatkan bila varians satu sel jauh melampaui sel lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan risiko rasio F yang menyesatkan bila varians satu sel jauh melampaui sel lainnya.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan risiko rasio F yang menyesatkan bila varians satu sel jauh melampaui sel lainnya. Bagian ini memadukan asumsi homoskedastisitas menuntut σ²₁₁ = σ²₁₂ = … = σ²_ab dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi homoskedastisitas menuntut σ²₁₁ = σ²₁₂ = … = σ²_ab (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan simpangan baku terbesar terhadap terkecil antar sel; bila rasio lebih dari 2, periksa transformasi data.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Bila empat sel memiliki s = [1, 2, 2, 9], rasio 9/1 = 9 mengisyaratkan heteroskedastisitas kuat. Latihan: Transformasi matematis apa (mis. logaritma atau akar) yang lazim dicoba jika simpangan baku tumbuh sebanding rata-rata sel?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada deteksi praktis sebelum melangkah ke perbaikan transformasi Box–Cox.</p>
  <h4>Keterkaitan</h4><p>Mempertegas syarat asumsi uji F pada Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menerima keputusan tolak H₀ pada α = 0,05 tanpa mengecek plot sisaan.</p>
  </details>

  <details>
  <summary><h3>E. Menyamakan gagal tolak H₀ dengan bukti nihil</h3></summary>
  <p><strong>Catatan:</strong> Menghindari klaim &quot;pasti tidak ada interaksi&quot; saat daya uji eksperimen rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari klaim &quot;pasti tidak ada interaksi&quot; saat daya uji eksperimen rendah.</p>
  <h4>Poin bahasan</h4><p>Menghindari klaim &quot;pasti tidak ada interaksi&quot; saat daya uji eksperimen rendah. Bagian ini memadukan gagal menolak h₀ab hanya berarti bukti sampel belum cukup kuat menolak model aditif dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gagal menolak H₀AB hanya berarti bukti sampel belum cukup kuat menolak model aditif (Kutner et al., 2005, Bab 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa lebar selang kepercayaan efek AB untuk melihat apakah interaksi penting masih berada di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika selang 95% efek AB adalah [−1,0; +12,0], data tidak membuktikan interaksi nol melainkan masih terlalu bising. Latihan: Apa dua cara utama untuk mempersempit selang kepercayaan interaksi?</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar inferensi yang berpasangan dengan selang kepercayaan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke dua bab latihan terhitung (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua faktor bekerja bebas mutlak hanya karena p_AB = 0,12 pada percobaan n = 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan dua kali dua</h2></summary>
<p><strong>Catatan:</strong> Paket latihan terpadu untuk menghitung penuh rancangan faktorial 2² dengan tiga ulangan per sel.</p>

  <details>
  <summary><h3>A. Latihan rata-rata sel dan marjinal 2×2</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan rata-rata sel, baris, kolom, dan grand mean secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan rata-rata sel, baris, kolom, dan grand mean secara akurat.</p>
  <h4>Poin bahasan</h4><p>Melatih perhitungan rata-rata sel, baris, kolom, dan grand mean secara akurat. Bagian ini memadukan gunakan rumus ȳ_ij, ȳ_i·, ȳ_·j, dan ȳ_·· pada dataset rancangan seimbang dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan rumus ȳ_ij, ȳ_i·, ȳ_·j, dan ȳ_·· pada dataset rancangan seimbang (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun data ke dalam grid 2×2 lalu jumlahkan tiap baris dan kolom secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada data uji kekuatan rekat (lem A1/A2 × curing B1/B2, n=2): sel [20,24], [26,30], [22,26], [36,40] memiliki ȳ = [22, 28, 24, 38] dan grand mean 28,0. Latihan: Hitung ȳ₁·, ȳ₂·, ȳ_·₁, dan ȳ_·₂ dari empat rata-rata sel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Memakai dataset kekuatan rekat baru agar berbeda dari kasus Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memulai rangkaian latihan terstruktur Bab 13 dari langkah paling mendasar.</p>
  <h4>Kesalahan umum</h4><p>Merata-rata nilai tengah tanpa memeriksa apakah tiap sel terisi n ulangan sama.</p>
  </details>

  <details>
  <summary><h3>B. Latihan menghitung efek utama dan interaksi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tabel tanda (+/−) pada dataset kekuatan rekat untuk menemukan Efek_A, Efek_B, dan Efek_AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tabel tanda (+/−) pada dataset kekuatan rekat untuk menemukan Efek_A, Efek_B, dan Efek_AB.</p>
  <h4>Poin bahasan</h4><p>Menerapkan tabel tanda (+/−) pada dataset kekuatan rekat untuk menemukan Efek_A, Efek_B, dan Efek_AB. Bagian ini memadukan efek = kontras rata-rata sel dibagi 2 untuk rancangan bertaraf dua dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek = Kontras rata-rata sel dibagi 2 untuk rancangan bertaraf dua (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kolom A, B, dan AB, lalu jumlahkan hasil kali tanda terhadap [22, 28, 24, 38].</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Efek_A = (−22−28+24+38)/2 = +6; Efek_B = (−22+28−24+38)/2 = +10; Efek_AB = (+22−28−24+38)/2 = +4. Latihan: Hitung ketiga efek bila sel (2,2) meningkat dari 38 menjadi 42.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan definisi efek penuh sesuai Montgomery (2020, Bab 6).</p>
  <h4>Keterkaitan</h4><p>Langsung melanjutkan rata-rata sel Subbab A ke estimasi efek.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti tanda pada sel (2,1) ketika menghitung kolom interaksi AB.</p>
  </details>

  <details>
  <summary><h3>C. Latihan melengkapi SS, df, dan MS</h3></summary>
  <p><strong>Catatan:</strong> Menyusun seluruh jumlah kuadrat dan derajat kebebasan kekuatan rekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun seluruh jumlah kuadrat dan derajat kebebasan kekuatan rekat.</p>
  <h4>Poin bahasan</h4><p>Menyusun seluruh jumlah kuadrat dan derajat kebebasan kekuatan rekat. Bagian ini memadukan ss = n·efek²; sse = σ(n−1)s²_ij; ms = ss/df dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>SS = n·Efek²; SSE = Σ(n−1)s²_ij; MS = SS/df (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung SSA, SSB, SSAB, SSE, lalu cek jumlahnya terhadap SST.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Dengan n=2 dan selisih dalam sel ±2 (SSE=32): SSA = 2(36) = 72, SSB = 2(100) = 200, SSAB = 2(16) = 32, SST = 336; df = [1,1,1,4], MSE = 8. Latihan: Hitung MSA, MSB, dan MSAB.</p>
  <h4>Batas Cakupan</h4><p>Dikhususkan bagi rancangan 2² seimbang tanpa data hilang.</p>
  <h4>Keterkaitan</h4><p>Mengubah angka efek Subbab B menjadi komponen tabel ANOVA.</p>
  <h4>Kesalahan umum</h4><p>Mengisi df_E = 7 (lupa mengurangi 4 sel) alih-alih 4.</p>
  </details>

  <details>
  <summary><h3>D. Latihan uji F dan putusan α = 0,05</h3></summary>
  <p><strong>Catatan:</strong> Menguji signifikansi efek kekuatan rekat terhadap F_kritis(0,05; 1, 4) = 7,71.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji signifikansi efek kekuatan rekat terhadap F_kritis(0,05; 1, 4) = 7,71.</p>
  <h4>Poin bahasan</h4><p>Menguji signifikansi efek kekuatan rekat terhadap F_kritis(0,05; 1, 4) = 7,71. Bagian ini memadukan f = ms_sumber / mse pada derajat kebebasan (1, 4) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>F = MS_sumber / MSE pada derajat kebebasan (1, 4) (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan F_A, F_B, dan F_AB terhadap 7,71 dan nyatakan tolak atau gagal tolak H₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: F_A = 72/8 = 9,00 (signifikan), F_B = 200/8 = 25,00 (signifikan), F_AB = 32/8 = 4,00 (gagal tolak H₀AB). Latihan: Sebutkan mengapa kita kini boleh langsung melaporkan efek utama A dan B.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan α = 0,05 sebagai ambang baku latihan.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan hierarki keputusan Bab 7 dan Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menolak H₀AB padahal F_AB = 4,00 masih berada di bawah F_kritis = 7,71.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membaca grafik interaksi 2×2</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan hasil numerik kekuatan rekat menjadi sketsa grafik dua garis profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan hasil numerik kekuatan rekat menjadi sketsa grafik dua garis profil.</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan hasil numerik kekuatan rekat menjadi sketsa grafik dua garis profil. Bagian ini memadukan jarak vertikal antara garis lem a2 dan a1 pada b1 = 2, pada b2 = 10 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak vertikal antara garis lem A2 dan A1 pada B1 = 2, pada B2 = 10 (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot keempat titik pada bidang (B, rata-rata) dan hubungkan garis per lem.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Garis lem A2 sedikit memisah dari A1 di curing B2, namun uji F_AB = 4,00 belum cukup kuat menolak sejajar. Latihan: Tentukan apakah pola tersebut tergolong ordinal atau disordinal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterkaitan visual dan putusan uji statistik.</p>
  <h4>Keterkaitan</h4><p>Memadukan hasil kuantitatif Subbab D dengan intuisi grafis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan interaksi nyata hanya dari kemiringan visual padahal p_AB lebih dari 0,05.</p>
  </details>

  <details>
  <summary><h3>F. Rubrik evaluasi mandiri latihan 2×2</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa ketelitian perhitungan dan mutu interpretasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa ketelitian perhitungan dan mutu interpretasi.</p>
  <h4>Poin bahasan</h4><p>Menyediakan daftar periksa ketelitian perhitungan dan mutu interpretasi. Bagian ini memadukan kriteria: identitas ss/df seimbang, tanda efek tepat, f_kritis benar, dan simpulan konsisten dengan p_ab dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: identitas SS/df seimbang, tanda efek tepat, F_kritis benar, dan simpulan konsisten dengan p_AB (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ulang keempat butir sebelum berpindah ke latihan rancangan 2×3.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada latihan kekuatan rekat, jumlah 72+200+32+32 = 336 dan 1+1+1+4 = 7 tepat sesuai N − 1 = 7. Latihan: Periksa pekerjaan Anda pada soal Latihan D dengan keempat kriteria rubrik ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penilaian skrip komputasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka latihan bertaraf tiga pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah verifikasi jumlah total sehingga salah hitung awal merambat hingga F.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan dua kali tiga</h2></summary>
<p><strong>Catatan:</strong> Melatih perluasan rumus df, pembagi rata-rata marjinal, dan tafsiran interaksi 2 df pada rancangan 2×3.</p>

  <details>
  <summary><h3>A. Menentukan df pada rancangan 2×3 (n = 4)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derajat kebebasan lengkap ketika salah satu faktor memiliki tiga taraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derajat kebebasan lengkap ketika salah satu faktor memiliki tiga taraf.</p>
  <h4>Poin bahasan</h4><p>Menghitung derajat kebebasan lengkap ketika salah satu faktor memiliki tiga taraf. Bagian ini memadukan a=2, b=3, n=4 memberi n=24; df_a=1, df_b=2, df_ab=2, df_e=18, df_t=23 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>a=2, b=3, n=4 memberi N=24; df_A=1, df_B=2, df_AB=2, df_E=18, df_T=23 (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa 1 + 2 + 2 + 18 = 23 tepat sama dengan 24 − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pengaruh faktor B berderajat 2 menguji apakah rata-rata tiga taraf B identik secara bersamaan. Latihan: Hitung seluruh baris df untuk rancangan 2×3 dengan n = 5 ulangan per sel.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rancangan seimbang dua taraf kali tiga taraf.</p>
  <h4>Keterkaitan</h4><p>Memperluas kemampuan Bab 13 dari 2×2 ke dimensi lebih besar.</p>
  <h4>Kesalahan umum</h4><p>Mengira df_AB tetap bernilai 1 seperti pada rancangan 2×2.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung rata-rata marjinal dengan pembagi tepat</h3></summary>
  <p><strong>Catatan:</strong> Menekankan perbedaan pembagi bagi baris (b·n) dan kolom (a·n) pada rancangan asimetris a ≠ b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan perbedaan pembagi bagi baris (b·n) dan kolom (a·n) pada rancangan asimetris a ≠ b.</p>
  <h4>Poin bahasan</h4><p>Menekankan perbedaan pembagi bagi baris (b·n) dan kolom (a·n) pada rancangan asimetris a ≠ b. Bagian ini memadukan ȳ_i· dibagi b·n = 12 pengamatan, sedangkan ȳ_·j dibagi a·n = 8 pengamatan dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>ȳ_i· dibagi b·n = 12 pengamatan, sedangkan ȳ_·j dibagi a·n = 8 pengamatan (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu kalikan jumlah ulangan n dengan banyaknya taraf faktor pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika total baris 1 ialah 600 pada 2×3 (n=4), maka ȳ₁· = 600/12 = 50; jika total kolom 1 ialah 360, maka ȳ_·₁ = 360/8 = 45. Latihan: Hitung SSA bila ȳ₁· = 50, ȳ₂· = 54, dan ȳ_·· = 52 (N = 24).</p>
  <h4>Batas Cakupan</h4><p>Pada rancangan seimbang seluruh sel tetap bernilai n.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan bobot yang sering muncul saat b ≠ a.</p>
  <h4>Kesalahan umum</h4><p>Membagi baik jumlah baris maupun kolom dengan angka sama sehingga SSA dan SSB bias.</p>
  </details>

  <details>
  <summary><h3>C. Menguji efek sederhana pada tiga taraf B</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pembandingan dua taraf A secara terpisah di tiap titik B₁, B₂, dan B₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembandingan dua taraf A secara terpisah di tiap titik B₁, B₂, dan B₃.</p>
  <h4>Poin bahasan</h4><p>Menerapkan pembandingan dua taraf A secara terpisah di tiap titik B₁, B₂, dan B₃. Bagian ini memadukan ss_{a di b=j} = (n/2)(ȳ₂j − ȳ₁j)² dengan df = 1 di masing-masing kolom j = 1, 2, 3 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>SS_{A di B=j} = (n/2)(ȳ₂j − ȳ₁j)² dengan df = 1 di masing-masing kolom j = 1, 2, 3 (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiga nilai F sederhana memakai MSE gabungan ber-df 18.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Bila n=4, MSE=9, dan selisih A pada tiga taraf B ialah [+2, +6, +12], maka F_B1 = 0,89, F_B2 = 8,00, dan F_B3 = 32,00. Latihan: Tentukan taraf B mana saja yang menunjukkan perbedaan signifikan terhadap F_kritis(0,05; 1, 18) = 4,41.</p>
  <h4>Batas Cakupan</h4><p>Jika menguji banyak kontras simultan, pertimbangkan penyesuaian taraf nyata.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan Subbab A–B saat F_AB dinyatakan signifikan.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan B₁ dan B₂ secara paksa tanpa bukti bahwa rata-rata keduanya setara.</p>
  </details>

  <details>
  <summary><h3>D. Membaca grafik profil tiga titik taraf B</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola interaksi campuran (sejajar pada sebagian rentang lalu menyilang di titik ujung).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola interaksi campuran (sejajar pada sebagian rentang lalu menyilang di titik ujung).</p>
  <h4>Poin bahasan</h4><p>Mengenali pola interaksi campuran (sejajar pada sebagian rentang lalu menyilang di titik ujung). Bagian ini memadukan dengan 2 df interaksi, dua garis bisa paralel di b₁–b₂ namun berpotongan di antara b₂–b₃ dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan 2 df interaksi, dua garis bisa paralel di B₁–B₂ namun berpotongan di antara B₂–B₃ (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa perubahan celah vertikal antar segmen berurutan (B₁→B₂ dan B₂→B₃).</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika garis A₁ melalui [30, 40, 55] dan A₂ melalui [35, 45, 42], maka keduanya paralel di segmen pertama (jarak +5) tetapi menyilang di segmen kedua (turun ke −13). Latihan: Gambarkan rekomendasi pilihan A di masing-masing taraf B₁, B₂, dan B₃.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan hubungan garis lurus antar taraf kategori.</p>
  <h4>Keterkaitan</h4><p>Memperluas keterampilan visual Bab 4 pada rancangan tiga titik.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan ujung B₁ dan B₃ sehingga persilangan di titik tengah B₂ terlewat.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik pemeriksaan rancangan 2×3</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan cek cepat kesahihan perhitungan dan tafsiran bagi rancangan asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan cek cepat kesahihan perhitungan dan tafsiran bagi rancangan asimetris.</p>
  <h4>Poin bahasan</h4><p>Menyediakan cek cepat kesahihan perhitungan dan tafsiran bagi rancangan asimetris. Bagian ini memadukan validasi: pembagi baris=b·n, pembagi kolom=a·n, df_ab=2, dan f_kritis sesuai df₁/df₂ dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi: pembagi baris=b·n, pembagi kolom=a·n, df_AB=2, dan F_kritis sesuai df₁/df₂ (Walpole et al., 2012, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jumlah SS seluruh sumber + SSE terhadap SST mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada rancangan 2×3 (n=4), cek bahwa faktor B (df=2) memakai F_kritis(0,05; 2, 18) = 3,55 sedangkan faktor A (df=1) memakai 4,41. Latihan: Mengapa memakai satu nilai F_kritis 4,41 untuk menguji A dan B sekaligus keliru?</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian latihan teknis sebelum beralih ke soal cerita terapan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari latihan matematis ke studi kasus nyata Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai F_kritis df₁=1 untuk menguji efek utama B yang memiliki df₁=2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita dua jenis pupuk dan dua varietas</h2></summary>
<p><strong>Catatan:</strong> Menerapkan ANOVA faktorial 2×2 pada bidang agronomi guna mengoptimalkan kombinasi pupuk dan varietas.</p>

  <details>
  <summary><h3>A. Memetakan data panen (ton/ha) ke grid 2×2</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi taraf Pupuk (P₁, P₂), Varietas (V₁, V₂), dan rata-rata hasil panen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi taraf Pupuk (P₁, P₂), Varietas (V₁, V₂), dan rata-rata hasil panen.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi taraf Pupuk (P₁, P₂), Varietas (V₁, V₂), dan rata-rata hasil panen. Bagian ini memadukan rata-rata sel: (p₁,v₁)=4,0; (p₁,v₂)=5,0; (p₂,v₁)=4,2; (p₂,v₂)=6,8 ton/ha dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata sel: (P₁,V₁)=4,0; (P₁,V₂)=5,0; (P₂,V₁)=4,2; (P₂,V₂)=6,8 ton/ha (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan Pupuk sebagai Faktor A (baris) dan Varietas sebagai Faktor B (kolom) lalu hitung grand mean 5,0 ton/ha.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Rata-rata marjinal Pupuk ialah P₁ = 4,5 dan P₂ = 5,5; marjinal Varietas ialah V₁ = 4,1 dan V₂ = 5,9 ton/ha. Latihan: Hitung selisih kenaikan hasil akibat V₂ dibandingkan V₁ secara rata-rata.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi agronomi ini memakai angka buatan penulis untuk latihan terhitung.</p>
  <h4>Keterkaitan</h4><p>Membawa konsep Bab 1–4 ke konteks nyata pertanian.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kombinasi terbaik (6,8) hanya terhadap terburuk (4,0) tanpa melihat efek tiap faktor.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung efek utama pupuk dan varietas</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi selisih rata-rata marjinal masing-masing perlakuan budidaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi selisih rata-rata marjinal masing-masing perlakuan budidaya.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi selisih rata-rata marjinal masing-masing perlakuan budidaya. Bagian ini memadukan efek_p = 5,5 − 4,5 = +1,0 ton/ha; efek_v = 5,9 − 4,1 = +1,8 ton/ha dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek_P = 5,5 − 4,5 = +1,0 ton/ha; Efek_V = 5,9 − 4,1 = +1,8 ton/ha (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus kontras tabel tanda Bab 11.B pada empat rata-rata sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Secara marjinal, penggantian varietas (+1,8) tampak memberi dampak lebih besar dari penggantian pupuk (+1,0). Latihan: Verifikasi nilai Efek_P dan Efek_V memakai kolom tanda (+/−).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan variasi tanah antar petak ulangan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan perbandingan awal sebelum memeriksa interaksi di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan keputusan pemupukan hanya dari Efek_P = +1,0 tanpa memeriksa perbedaan antar varietas.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung efek interaksi Pupuk × Varietas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besarnya sinergi respons tiap varietas terhadap pupuk P₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur besarnya sinergi respons tiap varietas terhadap pupuk P₂.</p>
  <h4>Poin bahasan</h4><p>Mengukur besarnya sinergi respons tiap varietas terhadap pupuk P₂. Bagian ini memadukan efek_pv = [(6,8 − 4,2) − (5,0 − 4,0)] / 2 = (2,6 − 1,0) / 2 = +0,8 ton/ha dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek_PV = [(6,8 − 4,2) − (5,0 − 4,0)] / 2 = (2,6 − 1,0) / 2 = +0,8 ton/ha (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan keempat sel ke rumus komponen interaksi untuk memeriksa apakah non-aditif.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Komponen sel (P₂,V₂) ialah 6,8 − 5,5 − 5,9 + 5,0 = +0,4 ton/ha sehingga panen melampaui prediksi aditif 6,4. Latihan: Hitung prediksi aditif dan komponen interaksi untuk sel (P₁,V₂).</p>
  <h4>Batas Cakupan</h4><p>Uji signifikansi formal memerlukan nilai SSE dari replikasi petak.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa analisis sinergi menentukan arah rekomendasi pada Subbab D–E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan +0,4 ton/ha di sel (2,2) dengan meratakan dampak ke seluruh lahan.</p>
  </details>

  <details>
  <summary><h3>D. Analisis efek sederhana per varietas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan hasil pupuk P₂ secara terpisah bagi lahan V₁ dan lahan V₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan hasil pupuk P₂ secara terpisah bagi lahan V₁ dan lahan V₂.</p>
  <h4>Poin bahasan</h4><p>Menghitung tambahan hasil pupuk P₂ secara terpisah bagi lahan V₁ dan lahan V₂. Bagian ini memadukan δ_p(v₁) = 4,2 − 4,0 = +0,2 ton/ha; δ_p(v₂) = 6,8 − 5,0 = +1,8 ton/ha dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ_P(V₁) = 4,2 − 4,0 = +0,2 ton/ha; Δ_P(V₂) = 6,8 − 5,0 = +1,8 ton/ha (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan masing-masing tambahan tonase terhadap selisih biaya pupuk per hektare.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pupuk P₂ memberi lonjakan sembilan kali lebih tinggi pada V₂ (+1,8) dibanding pada V₁ (+0,2). Latihan: Jika harga gabah Rp5 juta/ton, hitung tambahan pendapatan kotor penggunaan P₂ pada masing-masing varietas.</p>
  <h4>Batas Cakupan</h4><p>Pendapatan bersih masih perlu dikurangi biaya tenaga kerja dan irigasi.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan interaksi Subbab C menjadi angka manfaat yang jelas.</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan pemakaian pupuk mahal P₂ pada varietas V₁ yang hanya merespons +0,2 ton/ha.</p>
  </details>

  <details>
  <summary><h3>E. Rekomendasi tanam berbasis sinergi dan biaya</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan panduan praktis pemilihan pasangan pupuk-varietas bagi petani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan panduan praktis pemilihan pasangan pupuk-varietas bagi petani.</p>
  <h4>Poin bahasan</h4><p>Merumuskan panduan praktis pemilihan pasangan pupuk-varietas bagi petani. Bagian ini memadukan gunakan aturan keputusan bersyarat: pasangkan p₂ khusus untuk v₂ dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan aturan keputusan bersyarat: pasangkan P₂ khusus untuk V₂ (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai tambah hasil terhadap selisih biaya pupuk di tiap varietas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika selisih biaya P₂ ialah Rp2,5 juta/ha, P₂ merugikan di V₁ (hasil +Rp1 juta) tetapi sangat menguntungkan di V₂ (hasil +Rp9 juta). Latihan: Pada harga gabah Rp5 juta/ton, berapa batas maksimum biaya tambahan P₂ agar tetap untung di V₂?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan risiko iklim musiman berada di luar cakupan model 2×2 sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup studi pertanian dan membuka teknik taksiran galat efek pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memberikan satu resep seragam bagi semua varietas tanpa meninjau nilai ekonomis per sel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir efek interaksi</h2></summary>
<p><strong>Catatan:</strong> Menghitung galat baku, selang kepercayaan efek interaksi, serta kebutuhan ulangan eksperimen (Montgomery, 2020, Bab 6).</p>

  <details>
  <summary><h3>A. Galat baku efek interaksi rancangan 2²</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus presisi estimasi efek dari varians galat MSE dan total pengamatan N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus presisi estimasi efek dari varians galat MSE dan total pengamatan N.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus presisi estimasi efek dari varians galat MSE dan total pengamatan N. Bagian ini memadukan rumus: se(efek) = √(4 · mse / n) = √(mse / n) pada rancangan 2² seimbang dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: SE(Efek) = √(4 · MSE / N) = √(MSE / n) pada rancangan 2² seimbang (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil akar kuadrat dari rasio MSE terhadap banyaknya ulangan per sel n.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (MSE = 4, N = 12, n = 3), SE = √(16/12) = √(4/3) ≈ 1,155. Latihan: Hitung SE(Efek) untuk ds2 (MSE = 8, N = 8, n = 2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku sama bagi SE(Efek_A), SE(Efek_B), dan SE(Efek_AB) pada rancangan 2².</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil nilai efek Bab 11 menuju interval kepercayaan di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung faktor pengali konstanta sehingga SE(Efek) tertukar dengan SE beda dua rata-rata sel √(2·MSE/n).</p>
  </details>

  <details>
  <summary><h3>B. Selang kepercayaan 95% bagi efek AB</h3></summary>
  <p><strong>Catatan:</strong> Membangun rentang estimasi parameter interaksi menggunakan distribusi t berderajat kebebasan df_E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun rentang estimasi parameter interaksi menggunakan distribusi t berderajat kebebasan df_E.</p>
  <h4>Poin bahasan</h4><p>Membangun rentang estimasi parameter interaksi menggunakan distribusi t berderajat kebebasan df_E. Bagian ini memadukan rumus: efek_ab ± t_{α/2; df_e} · se(efek) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: Efek_AB ± t_{α/2; df_E} · SE(Efek) (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari t kritis dua arah pada α = 0,05 dengan df = df_E, kalikan SE, lalu kurangkan dan tambahkan ke estimasi titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1 (Efek_AB = 6,0; SE ≈ 1,155; t_{0,025; 8} = 2,306), margin = 2,66 sehingga SK 95% ialah [3,34; 8,66]. Latihan: Hitung SK 95% Efek_AB pada ds2 (Efek_AB = 6,0; SE = 2,0; t_{0,025; 4} = 2,776).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kenormalan sisaan di tiap sel tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Langsung memanfaatkan nilai SE dari Subbab A untuk inferensi interval.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai z = 1,96 alih-alih nilai t pada ukuran sampel kecil (df_E = 4 atau 8).</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan selang yang memuat atau bebas nol</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan uji F interaksi dengan letak angka nol di dalam selang kepercayaan 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan keputusan uji F interaksi dengan letak angka nol di dalam selang kepercayaan 95%.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan keputusan uji F interaksi dengan letak angka nol di dalam selang kepercayaan 95%. Bagian ini memadukan jika sk 95% tidak memuat nol, maka f_ab signifikan pada α = 0,05 dua arah dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika SK 95% tidak memuat nol, maka F_AB signifikan pada α = 0,05 dua arah (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda batas bawah dan atas; bila keduanya positif, sinergi positif terkonfirmasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Selang [3,34; 8,66] pada ds1 seluruhnya positif (selaras F_AB = 27,0 lebih dari 5,32), serta SK 95% ds2 = 6,0 ± (2,776 × 2,0) = [0,45; 11,55] yang konsisten dengan F_AB = 72/8 = 9,00 lebih dari F_kritis = 7,71.</p>
  <h4>Batas Cakupan</h4><p>Selang kepercayaan memberi informasi besaran efek sekaligus signifikansi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan interval Subbab B langsung dengan uji F Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan efek pasti sebesar titik tengah SK sambil mengabaikan lebar ketidakpastiannya.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir kebutuhan ulangan minimum (n)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah ulangan per sel yang diperlukan guna mencapai margin galat target E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah ulangan per sel yang diperlukan guna mencapai margin galat target E.</p>
  <h4>Poin bahasan</h4><p>Menghitung jumlah ulangan per sel yang diperlukan guna mencapai margin galat target E. Bagian ini memadukan rumus aproksimasi: n ≈ (t · σ̂ / e)² dengan σ̂ = √mse dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus aproksimasi: n ≈ (t · σ̂ / E)² dengan σ̂ = √MSE (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan margin galat maksimum yang masih dapat diterima, lalu bulatkan n ke bilangan bulat atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Memotong SE menjadi setengah (dari 1,155 ke 0,577) menuntut penambahan ulangan 4 kali lipat, yaitu dari n = 3 menjadi n = 12 per sel. Latihan: Bila σ̂ = 2 dan peneliti ingin margin 1,0 dengan z ≈ 2, berapa taksiran ulangan n per sel?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan presisi tepat memakai iterasi nilai t yang bergantung pada df_E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus SE Subbab A pada tahap perencanaan eksperimen ulang.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan jumlah ulangan n akan memotong setengah margin galat (seharusnya butuh 4× n).</p>
  </details>

  <details>
  <summary><h3>E. Uji kewajaran ukuran efek terhadap simpangan galat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan besarnya Efek_AB terhadap simpangan baku galat dalam sel σ̂ = √MSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan besarnya Efek_AB terhadap simpangan baku galat dalam sel σ̂ = √MSE.</p>
  <h4>Poin bahasan</h4><p>Membandingkan besarnya Efek_AB terhadap simpangan baku galat dalam sel σ̂ = √MSE. Bagian ini memadukan rasio standar d = |efek_ab| / σ̂ membantu menilai apakah efek tergolong kecil, sedang, atau sangat besar dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio standar d = |Efek_AB| / σ̂ membantu menilai apakah efek tergolong kecil, sedang, atau sangat besar (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi estimasi efek dengan √MSE untuk mendapatkan ukuran efek takberdimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds1, rasio efek interaksi terhadap σ̂ ialah 6,0 / 2,0 = 3,0 (tiga simpangan baku galat — sangat besar). Latihan: Hitung rasio efek interaksi terhadap σ̂ untuk kekuatan rekat Bab 13 (Efek_AB = 4,0; MSE = 8).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pertimbangan nilai ekonomis pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menambah konteks praktis bagi interpretasi selang di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur besar efek hanya dari angka absolut tanpa membandingkannya dengan variasi alami proses.</p>
  </details>

  <details>
  <summary><h3>F. Format ringkas pelaporan taksiran efek</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pelaporan estimasi efek lengkap dalam satu kalimat standar siap dikutip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pelaporan estimasi efek lengkap dalam satu kalimat standar siap dikutip.</p>
  <h4>Poin bahasan</h4><p>Menyusun pelaporan estimasi efek lengkap dalam satu kalimat standar siap dikutip. Bagian ini memadukan sertakan nama efek, nilai titik, satuan asli, tingkat kepercayaan, serta batas bawah-atas dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sertakan nama efek, nilai titik, satuan asli, tingkat kepercayaan, serta batas bawah-atas (Montgomery, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan juga df_E dan nilai MSE pendukung di catatan tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: &quot;Interaksi Suhu × Waktu sebesar +6,0 poin rendemen (SK 95% [3,34; 8,66], df_E = 8, MSE = 4,0).&quot; Latihan: Susun kalimat pelaporan baku serupa bagi efek interaksi ds2 (Efek_AB = +6,0, df_E = 4, MSE = 8,0).</p>
  <h4>Batas Cakupan</h4><p>Format siap disesuaikan dengan panduan penulisan laporan internal atau jurnal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka bahasan keputusan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya angka +6,0 tanpa satuan maupun batas bawah-atas selang kepercayaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Faktorial dan keputusan budidaya</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan bukti ANOVA faktorial dengan analisis biaya, risiko, dan keputusan operasional lapangan.</p>

  <details>
  <summary><h3>A. Analisis manfaat ekstra dibanding tambahan biaya</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kombinasi perlakuan terbaik secara statistik juga layak secara finansial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kombinasi perlakuan terbaik secara statistik juga layak secara finansial.</p>
  <h4>Poin bahasan</h4><p>Memastikan kombinasi perlakuan terbaik secara statistik juga layak secara finansial. Bagian ini memadukan selisih bersih = (nilai tambah hasil sel − biaya tambahan perlakuan sel) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih bersih = (Nilai tambah hasil sel − Biaya tambahan perlakuan sel) (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung keuntungan bersih untuk keempat sel, lalu pilih sel dengan nilai bersih tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Kenaikan +1,8 ton/ha dari P₂ pada V₂ (nilai Rp9 juta) melampaui tambahan biaya pupuk Rp2,5 juta sehingga untung bersih Rp6,5 juta/ha. Latihan: Tentukan pilihan optimal bila biaya tambahan suhu tinggi &amp; waktu lama melebihi nilai 16 poin rendemen.</p>
  <h4>Batas Cakupan</h4><p>Model finansial sederhana mengasumsikan harga jual dan biaya stabil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil kuantitatif Bab 15–16 ke pengambilan keputusan nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih kombinasi ber-rata-rata tertinggi secara otomatis sambil mengabaikan lonjakan biaya produksi.</p>
  </details>

  <details>
  <summary><h3>B. Menghindari kombinasi dengan sinergi negatif</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tabel rata-rata sel untuk mencegah pemakaian pasangan faktor yang saling merugikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel rata-rata sel untuk mencegah pemakaian pasangan faktor yang saling merugikan.</p>
  <h4>Poin bahasan</h4><p>Menggunakan tabel rata-rata sel untuk mencegah pemakaian pasangan faktor yang saling merugikan. Bagian ini memadukan pasangan antagonis menghasilkan kinerja lebih buruk daripada prediksi penjumlahan efek masing-masing dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan antagonis menghasilkan kinerja lebih buruk daripada prediksi penjumlahan efek masing-masing (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai seluruh sel yang berada jauh di bawah ekspektasi aditif sebagai kombinasi terlarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Pada ds3, memasangkan Metode 2 dengan durasi panjang menurunkan skor di bawah Metode 1 meski Metode 2 unggul di durasi singkat. Latihan: Sebutkan kombinasi mana yang sebaiknya dihindari dari matriks sel [18, 26, 28, 20].</p>
  <h4>Batas Cakupan</h4><p>Tetap periksa apakah penurunan tersebut signifikan melampaui batas galat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis biaya Subbab A dengan manajemen risiko kombinasi buruk.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggabungan dua teknologi terbaik secara terpisah pasti menghasilkan hasil gabungan terbaik.</p>
  </details>

  <details>
  <summary><h3>C. Merancang panduan operasional terpisah per kondisi</h3></summary>
  <p><strong>Catatan:</strong> Menulis aturan rekomendasi bersyarat yang mudah diterapkan pekerja lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis aturan rekomendasi bersyarat yang mudah diterapkan pekerja lapangan.</p>
  <h4>Poin bahasan</h4><p>Menulis aturan rekomendasi bersyarat yang mudah diterapkan pekerja lapangan. Bagian ini memadukan gunakan format matriks keputusan if–then berdasarkan taraf faktor lingkungan dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan format matriks keputusan IF–THEN berdasarkan taraf faktor lingkungan (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap kondisi tetap (mis. jenis tanah atau waktu tersedia), tetapkan satu perlakuan terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: &quot;Gunakan P₂ hanya bila menanam V₂; pertahankan P₁ bila menanam V₁.&quot; Latihan: Susun dua kalimat aturan IF–THEN untuk rekomendasi Belajar × Durasi pada ds3.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada dua faktor terkendali tanpa interaksi musiman eksternal.</p>
  <h4>Keterkaitan</h4><p>Memudahkan transfer temuan teknis Bab 9–10 ke eksekusi harian.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan satu standar prosedur seragam saat data membuktikan interaksi bersilang kuat.</p>
  </details>

  <details>
  <summary><h3>D. Mengevaluasi kestabilan variasi antar ulangan</h3></summary>
  <p><strong>Catatan:</strong> Menimbang simpangan baku tiap sel sebagai indikator konsistensi mutu hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang simpangan baku tiap sel sebagai indikator konsistensi mutu hasil.</p>
  <h4>Poin bahasan</h4><p>Menimbang simpangan baku tiap sel sebagai indikator konsistensi mutu hasil. Bagian ini memadukan dua sel ber-rata-rata sama tidak setara bila salah satunya berfluktuasi jauh lebih lebar dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua sel ber-rata-rata sama tidak setara bila salah satunya berfluktuasi jauh lebih lebar (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sandingkan rata-rata ȳ_ij dengan simpangan baku s_ij tiap sel pada keputusan mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jika sel (2,1) memberi rata-rata 76 (s = 2) sedangkan sel lain memberi 78 (s = 12), sel 76 lebih disukai untuk produk berstandar ketat. Latihan: Pilih antara rata-rata 90 (s = 10) dan rata-rata 88 (s = 1,5) untuk komponen presisi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan varians sebagai respons khusus (Taguchi) dibahas di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menambah dimensi risiko pada keputusan budidaya maupun manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan simpangan baku antar sel selama rata-ratanya tampak lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan langkah eksperimen lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan pengembangan di luar rancangan 2² bila ditemukan efek sinergi sangat kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan pengembangan di luar rancangan 2² bila ditemukan efek sinergi sangat kuat.</p>
  <h4>Poin bahasan</h4><p>Merencanakan pengembangan di luar rancangan 2² bila ditemukan efek sinergi sangat kuat. Bagian ini memadukan rancangan 2² hanya menilai kelengkungan linier; titik puncak butuh taraf tambahan di tengah dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rancangan 2² hanya menilai kelengkungan linier; titik puncak butuh taraf tambahan di tengah (Moore et al., 2021, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan titik pusat (center points) untuk menguji kelengkungan sebelum beralih ke permukaan respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Setelah mengetahui Suhu Tinggi &amp; Waktu Lama unggul 96 pada ds1, lakukan uji lanjutan di suhu 85°C dan 95°C guna memastikan puncak rendemen. Latihan: Mengapa rancangan 2² murni tidak dapat mendeteksi lengkungan kuadratik maksimum di antara dua taraf?</p>
  <h4>Batas Cakupan</h4><p>Metodologi permukaan respons penuh berada di luar cakupan Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan praktis menuju eksperimen lanjutan dan studi penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada batas atas taraf 2² tanpa menguji apakah kombinasi lebih tinggi justru menurunkan hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus dua suhu dan dua lama proses</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus terpadu ANOVA 2×2 lengkap mulai dari data mentah hingga rekomendasi setelan produksi.</p>

  <details>
  <summary><h3>A. Deskripsi eksperimen dan data mentah rendemen</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rancangan suhu × waktu (n = 3 ulangan/sel, N = 12) dalam urutan pengamatan teracak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan rancangan suhu × waktu (n = 3 ulangan/sel, N = 12) dalam urutan pengamatan teracak.</p>
  <h4>Poin bahasan</h4><p>Menyajikan rancangan suhu × waktu (n = 3 ulangan/sel, N = 12) dalam urutan pengamatan teracak. Bagian ini memadukan suhu rendah: waktu singkat [70, 72, 74], waktu lama [78, 80, 82] dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu Rendah: Waktu Singkat [70, 72, 74], Waktu Lama [78, 80, 82]. Suhu Tinggi: Waktu Singkat [74, 76, 78], Waktu Lama [94, 96, 98] (Box et al., 2005, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung keempat rata-rata sel [72, 80, 76, 96], rata-rata baris [76, 86], rata-rata kolom [74, 88], dan grand mean 81.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Total seluruh pengamatan G = 972 sehingga ȳ_·· = 972/12 = 81,0% rendemen. Latihan: Hitung jumlah total masing-masing baris Suhu dan masing-masing kolom Waktu.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi numerik buku ini dirancang agar seluruh perhitungan mudah diaudit tangan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh alat Bab 1–17 pada satu kasus manufaktur lengkap.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi apakah urutan jalannya 12 percobaan telah diacak dengan benar.</p>
  </details>

  <details>
  <summary><h3>B. Penyusunan tabel ANOVA 2×2 terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan dekomposisi SS, df, MS, dan uji F lengkap dari data Subbab A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan dekomposisi SS, df, MS, dan uji F lengkap dari data Subbab A.</p>
  <h4>Poin bahasan</h4><p>Menampilkan dekomposisi SS, df, MS, dan uji F lengkap dari data Subbab A. Bagian ini memadukan ssa=300, ssb=588, ssab=108, sse=32, sst=1 dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>SSA=300, SSB=588, SSAB=108, SSE=32, SST=1.028; df=[1,1,1,8,11]; MSE=4,0 (Box et al., 2005, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi SS dengan df lalu bagi MS dengan MSE = 4,0 untuk memperoleh F_A, F_B, dan F_AB.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: F_A = 75,00, F_B = 147,00, dan F_AB = 27,00 seluruhnya melampaui F_kritis(0,05; 1, 8) = 5,32 (p kurang dari 0,001). Latihan: Verifikasi nilai SK 95% Efek_AB = 6,0 ± 2,66 = [3,34; 8,66].</p>
  <h4>Batas Cakupan</h4><p>Pengujian memakai taraf nyata baku α = 0,05.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi data Subbab A dengan tabel lengkap standar Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya menampilkan nilai p interaksi tanpa menyertakan nilai MSE dan df galat.</p>
  </details>

  <details>
  <summary><h3>C. Audit sisaan dan pola grafik profil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan asumsi normalitas homogen serta bentuk sinergi pada diagram interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan asumsi normalitas homogen serta bentuk sinergi pada diagram interaksi.</p>
  <h4>Poin bahasan</h4><p>Memeriksa kelayakan asumsi normalitas homogen serta bentuk sinergi pada diagram interaksi. Bagian ini memadukan sisaan dalam keempat sel seragam [−2, 0, +2] dengan s²_ij = 4,0 identik dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisaan dalam keempat sel seragam [−2, 0, +2] dengan s²_ij = 4,0 identik (Box et al., 2005, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot garis profil dan pastikan tidak ada pola corong maupun pencilan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Jarak vertikal garis Suhu Tinggi di atas Suhu Rendah melebar dari 4 poin (76−72) ke 16 poin (96−80), selaras dengan F_AB = 27,00. Latihan: Mengapa keseragaman ragam antar keempat sel memperkuat keandalan nilai p uji F?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik grafis disajikan secara analitik ringkas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan bukti statistik Subbab B sebelum menguraikan efek sederhana di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan sisaan hanya karena nilai F tampak sangat besar.</p>
  </details>

  <details>
  <summary><h3>D. Analisis efek sederhana dan perbandingan Tukey</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besarnya dampak waktu di masing-masing suhu serta menguji selisih antar sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur besarnya dampak waktu di masing-masing suhu serta menguji selisih antar sel.</p>
  <h4>Poin bahasan</h4><p>Mengukur besarnya dampak waktu di masing-masing suhu serta menguji selisih antar sel. Bagian ini memadukan di suhu rendah: +8 poin (80−72); di suhu tinggi: +20 poin (96−76); hsd = 5,23 poin dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Di Suhu Rendah: +8 poin (80−72); di Suhu Tinggi: +20 poin (96−76); HSD = 5,23 poin (Box et al., 2005, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan seluruh selisih berpasangan terhadap batas Tukey HSD = 5,23.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Sel (Tinggi, Lama) = 96 unggul signifikan atas (Rendah, Lama) = 80 (beda 16 lebih dari 5,23) dan atas (Tinggi, Singkat) = 76 (beda 20 lebih dari 5,23). Latihan: Apakah perbedaan antara (Rendah, Lama) = 80 dan (Tinggi, Singkat) = 76 signifikan menurut HSD = 5,23?</p>
  <h4>Batas Cakupan</h4><p>Menggunakan nilai kritis Studentized range q_{0,05; 4, 8} ≈ 4,53.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tindak lanjut Bab 10 secara lengkap pada studi kasus akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sel 80 dan sel 76 pasti berbeda nyata padahal selisihnya 4 masih di bawah HSD 5,23.</p>
  </details>

  <details>
  <summary><h3>E. Keputusan operasional dan jembatan ke studi lanjut</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rekomendasi setelan proses terbaik sekaligus membuka wawasan ke rancangan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum rekomendasi setelan proses terbaik sekaligus membuka wawasan ke rancangan lanjutan.</p>
  <h4>Poin bahasan</h4><p>Merangkum rekomendasi setelan proses terbaik sekaligus membuka wawasan ke rancangan lanjutan. Bagian ini memadukan setelan optimum sementara ialah suhu tinggi dan waktu lama dengan rendemen rata-rata 96% (sk 95% efek interaksi [3,34; 8,66]) dengan langkah praktik agar siap diujikan pada soal latihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelan optimum sementara ialah Suhu Tinggi dan Waktu Lama dengan rendemen rata-rata 96% (SK 95% efek interaksi [3,34; 8,66]) (Box et al., 2005, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kelayakan biaya energi ekstra dan rencanakan uji lanjutan ber-titik pusat untuk memetakan puncak sesungguhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi: Karena F_AB = 27,00 signifikan dan efek sederhana melonjak +20 di suhu tinggi, pabrik direkomendasikan menjalankan suhu tinggi–waktu lama sepanjang nilai tambah 16 poin melebihi biaya energi tambahan. Latihan: Sebutkan dua pertanyaan baru yang layak diuji pada percobaan lanjutan tiga faktor (suhu × waktu × tekanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas rancangan faktorial 3 faktor maupun permukaan respons secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 26 dari analisis efek sederhana Subbab D menuju studi rancangan faktorial tiga faktor atau permukaan respons pada buku lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rekomendasi laboratorium langsung ke skala pabrik penuh tanpa uji konfirmasi biaya dan mutu.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Box, G. E. P., Hunter, J. S., &amp; Hunter, W. G. (2005). <em>Statistics for Experimenters: Design, Innovation, and Discovery</em> (Edisi ke-2). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Kutner, M. H., Nachtsheim, C. J., Neter, J., &amp; Li, W. (2005). <em>Applied Linear Statistical Models</em> (Edisi ke-5). Boston, MA: McGraw-Hill Irwin.</li>
<li>Montgomery, D. C. (2020). <em>Design and Analysis of Experiments</em> (Edisi ke-10). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2012). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Boston, MA: Pearson.</li>
</ul>
