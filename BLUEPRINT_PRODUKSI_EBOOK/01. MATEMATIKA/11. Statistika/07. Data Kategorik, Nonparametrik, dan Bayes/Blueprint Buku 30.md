<h1>Metode Nonparametrik</h1>
<h2>Daftar Bab Buku 30</h2>
<p><strong>Batas Cakupan:</strong> metode nonparametrik (uji tanda, Wilcoxon, Mann-Whitney, Kruskal-Wallis, kesesuaian khi-kuadrat peringkat, dan korelasi peringkat) untuk data berperingkat atau berukuran kecil. Asumsi parametrik yang dilonggarkan menjadi milik rumpun 04, teknik pengambilan ulang sampel menjadi milik Buku 31.</p>
<details>
<summary><h2>Bab 1: Gagasan metode nonparametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan konsep bebas distribusi (distribution-free) dan kapan analisis berbasis peringkat menjadi pilihan tepat (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1-1.2).</p>
  <details>
  <summary><h3>A. Tak bergantung bentuk sebaran</h3></summary>
  <p><strong>Catatan:</strong> Membedakan asumsi sebaran uji parametrik vs sifat bebas sebaran uji nonparametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti 'distribution-free' dan mengapa peringkat tahan terhadap pencilan.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan asumsi normalitas, transformasi nilai ke peringkat, sifat invarian terhadap transformasi monoton naik, serta ketahanan terhadap nilai ekstrem (Hollander et al., 2014, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>X_1, ..., X_n sampel acak dari sebaran kontinu F tak diketahui; R_i = peringkat(X_i) in {1, ..., n}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan data dari kecil ke besar, tetapkan peringkat 1 sampai n, dan gunakan peringkat rata-rata (midrank) bila terdapat nilai kembar.</p>
  <h4>Contoh &amp; latihan</h4><p>Data [10, 12, 15, 200] dan [10, 12, 15, 18] sama-sama memiliki peringkat [1, 2, 3, 4], meski rata-ratanya jauh berbeda (59,25 vs 13,75). Latihan: Ubah data [8, 12, 12, 20] menjadi peringkat bertali. Kunci: [1; 2,5; 2,5; 4].</p>
  <h4>Batas Cakupan</h4><p>Bebas distribusi tidak berarti bebas seluruh asumsi; independensi dan kesamaan bentuk sebaran di bawah H_0 tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: uji hipotesis parametrik (rumpun 04). Menjadi dasar Bab 2-7.</p>
  <h4>Kesalahan umum</h4><p>Mengira metode nonparametrik boleh dipakai pada data yang saling bergantung atau autokorelasi.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan situasi nyata yang memicu penggunaan uji nonparametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi alasan pemilihan uji nonparametrik pada data ordinal, miring kanan, atau sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Kasus: skor kepuasan layanan skala Likert 1-5, waktu pulih pasien yang miring kanan ekstrem, serta uji coba pilot n = 8 pasien (Hollander et al., 2014, Ch. 1.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala ordinal: kategori berurutan tanpa jarak numerik pasti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga pemicu: (1) skala ordinal; (2) sebaran sangat miring/ada pencilan pada n kecil; (3) jumlah sampel kurang dari 15-20.</p>
  <h4>Contoh &amp; latihan</h4><p>Data waktu pulih (hari): [2, 3, 3, 4, 5, 28]. Rata-rata = 7,50 hari (tertarik pencilan 28), sedangkan median = 3,50 hari lebih mewakili tipikal pasien. Latihan: Tentukan ukuran pemusatan paling tepat untuk data tersebut. Kunci: median dan IQR.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur transformasi logaritma parametrik (dibahas sebagai pembanding di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1A dan menjadi pengantar kajian kasus Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata dan uji t pada skor Likert 1-5 sampel kecil seolah-olah jarak antar skor pasti sama.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi total peringkat hasil pemeringkatan dengan rumus identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek keakuratan proses pemeringkatan sebelum menghitung statistik uji.</p>
  <h4>Poin bahasan</h4><p>Identitas jumlah peringkat: sum_{i=1}^n R_i = n(n+1)/2 berlaku baik tanpa maupun dengan nilai kembar (midrank) (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>sum R_i = n(n + 1) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memberi peringkat, jumlahkan seluruh peringkat dan cocokkan dengan n(n+1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 8 data dengan midrank: jika 2 nilai sama pada posisi 2 dan 3 masing-masing diberi 2,5, jumlah total tetap 1 + 2,5 + 2,5 + 4 + 5 + 6 + 7 + 8 = 36 = 8*9/2. Latihan: Berapa jumlah peringkat wajib untuk n = 12? Kunci: 12*13/2 = 78.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengecek ketepatan aritmetika pemeringkatan.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh bab uji peringkat (Bab 3-5, 7, 13-14).</p>
  <h4>Kesalahan umum</h4><p>Memberi peringkat kembar secara acak (misal 2 dan 3) atau memberi peringkat yang sama (misal 2 dan 2) sehingga total meleset.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelebihan dan keterbatasan utama pendekatan nonparametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan alasan praktis memilih atau tidak memilih uji nonparametrik.</p>
  <h4>Poin bahasan</h4><p>Kelebihan: tahan pencilan, cocok untuk ordinal dan sampel kecil; Keterbatasan: hilangnya informasi besaran jarak dan sedikit penurunan daya saat data benar-benar normal (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>ARE = Asymptotic Relative Efficiency (efisiensi relatif asimtotik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan antara kekuatan asumsi dan daya uji sebelum menentukan metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat data berdistribusi normal murni, efisiensi asimtotik uji Wilcoxon vs uji t adalah 3/pi ≈ 0,955 (hanya turun 4,5%), namun pada sebaran berekor berat Wilcoxon jauh lebih unggul. Latihan: Berapa ARE uji tanda vs uji t pada data normal? Kunci: 2/pi ≈ 0,637.</p>
  <h4>Batas Cakupan</h4><p>Analisis efisiensi asimtotik dibahas lebih rinci di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan awal Bab 1 dan mengantar Bab 2 (uji tanda).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan uji nonparametrik selalu lebih kuat daripada uji parametrik di semua jenis data.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeringkatan manual termasuk penanganan nilai kembar berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah sekumpulan data mentah berpencilan dan bertali menjadi vektor peringkat akurat.</p>
  <h4>Poin bahasan</h4><p>Prosedur urut menaik, deteksi kelompok nilai kembar, perhitungan rata-rata posisi tali, dan cek jumlah n(n+1)/2 (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>midrank kelompok posisi a sampai b = (a + b) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis indeks posisi 1...n di samping data terurut, hitung rata-rata posisi untuk setiap kelompok kembar, lalu cek totalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Data: [5, 8, 5, 10, 5, 12] → terurut [5, 5, 5, 8, 10, 12] pada posisi 1-6 → peringkat [2, 2, 2, 4, 5, 6]; jumlah = 21 = 6*7/2 (tepat). Latihan: Peringkatkan [14, 10, 14, 20, 10]. Kunci: 10→1,5; 14→3,5; 20→5 (jumlah = 15).</p>
  <h4>Batas Cakupan</h4><p>Tidak melibatkan uji hipotesis.</p>
  <h4>Keterkaitan</h4><p>Keterampilan inti untuk Bab 3, 4, 5, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa melompati indeks posisi berikutnya setelah kelompok kembar (misal menulis 2, 2, 2, 3 bukan 2, 2, 2, 4).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan nilai p eksak diskret dan nilai p pendekatan normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan memakai tabel eksak vs pendekatan normal pada uji berbasis peringkat.</p>
  <h4>Poin bahasan</h4><p>Pada sampel kecil (n ≤ 15-20), sebaran statistik peringkat bersifat diskret sehingga tabel eksak lebih akurat daripada aproksimasi z normal (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>n kecil → sebaran eksak; n besar → Z = (S - mu_S) / sigma_S ~ N(0, 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ukuran sampel n dan keberadaan tali; pakai tabel eksak untuk n kecil tanpa tali, dan aproksimasi normal ber-koreksi untuk n besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji tanda n = 10, nilai p selalu kelipatan 1/1024 (diskret) sehingga nilai p tepat 0,05 sering tidak dapat dicapai persis. Latihan: Mengapa n besar membenarkan pendekatan normal? Kunci: akibat Teorema Limit Pusat pada jumlah peringkat/tanda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan Teorema Limit Pusat statistik peringkat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prosedur uji di Bab 2 sampai Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi normal tanpa koreksi kontinuitas pada n = 6.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Uji tanda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan uji nonparametrik paling sederhana untuk median satu sampel atau pasangan data (Hollander et al., 2014, Ch. 3.4).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji tanda pada perbedaan sebelum-sesudah pelatihan atau pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik uji tanda S^+ dan nilai p binomial eksak.</p>
  <h4>Poin bahasan</h4><p>Hipotesis H_0: median selisih theta = 0; ubah tiap selisih d_i menjadi tanda '+' (d_i lebih dari 0) atau '-' (d_i kurang dari 0); buang d_i = 0; uji S^+ ~ Binomial(n*, 0,5) (Hollander et al., 2014, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>S^+ = jumlah tanda positif; n* = n - (jumlah d_i = 0); H_0: p = 0,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d_i, hitung banyak '+' (S^+) dan '-' (S^-), lalu jumlahkan ekor peluang binomial untuk memperoleh p-value.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 peserta, 8 mengalami peningkatan (+), 2 menurun (-). p-value satu sisi = P(X ≥ 8) = (45+10+1)/1024 = 0,0547; dua sisi = 0,1094 ( lebih dari 0,05, gagal tolak H_0). Latihan: Hitung p-value dua sisi jika S^+ = 9 dari n* = 10. Kunci: 2*(10+1)/1024 = 0,0215 (tolak H_0).</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan tanda (+ atau -), mengabaikan besarnya selisih.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1. Pembanding langsung bagi uji Wilcoxon di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan selisih d_i = 0 ke dalam n* sehingga jumlah percobaan binomial membengkak.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa sensitivitas uji tanda terhadap banyaknya data nol (d_i = 0) dan sifat diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah hasil uji tanda dipengaruhi oleh banyak selisih nol atau pendekatan normal.</p>
  <h4>Poin bahasan</h4><p>Aturan koreksi: bila n* ≥ 20, gunakan Z = (S^+ - 0,5 - 0,5 n*) / sqrt(0,25 n*) (dengan koreksi kontinuitas 0,5) (Hollander, Wolfe, & Chicken, 2014, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_cc = (|S^+ - 0,5 n*| - 0,5) / (0,5 sqrt(n*)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rasio d_i = 0 terhadap total n; laporkan n awal dan n* efektif secara transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n* = 25 dan S^+ = 19: |19 - 12,5| - 0,5 = 6,0; SE = 0,5 * 5 = 2,5; Z_cc = 6,0/2,5 = 2,40 (p dua sisi ≈ 0,0164). Latihan: Hitung Z tanpa koreksi kontinuitas. Kunci: 6,5/2,5 = 2,60 (terlalu optimistis).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji McNemar untuk respon dikotomi murni.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan contoh Subbab 2A ke pengecekan kelayakan normal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa n* = 5 tidak pernah dapat menolak H_0 dua sisi pada alpha = 0,05 (p terkecil = 2/32 = 0,0625).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan keputusan uji tanda sebagai bukti perubahan median selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalimat simpulan uji tanda yang tepat tanpa menyebut rata-rata.</p>
  <h4>Poin bahasan</h4><p>Simpulan hanya mengacu pada median populasi (theta) atau probabilitas P(X lebih dari Y) lebih dari 0,5, bukan perbedaan rata-rata (Hollander, Wolfe, & Chicken, 2014, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>H_0: P(D lebih dari 0) = P(D kurang dari 0) = 0,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan n*, S^+, S^-, nilai p eksak (atau Z_cc), dan keputusan terhadap median.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n* = 10, S^+ = 8, p dua sisi = 0,1094 ( lebih dari 0,05), belum cukup bukti menyimpulkan median skor sesudah berbeda dari sebelum. Latihan: Mengapa uji tanda cocok untuk data dengan satu lonjakan ekstrem +500? Kunci: lonjakan +500 hanya dihitung satu tanda '+' sama seperti +1.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan estimasi besarnya efek median secara otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kesederhanaan sebelum melangkah ke Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'rata-rata naik signifikan' dari hasil uji tanda.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan hasil uji tanda secara ringkas dalam format pelaporan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan seluruh unsur hasil uji tanda agar dapat direproduksi.</p>
  <h4>Poin bahasan</h4><p>Format catatan: n total, jumlah nol dibuang, n* efektif, S^+ dan S^-, jenis ekor (1 atau 2 sisi), metode (eksak/Z_cc), dan p-value (Hollander, Wolfe, & Chicken, 2014, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi p-value: 4 desimal untuk eksak kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi baris tabel catatan sebelum membandingkan dengan uji Wilcoxon.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Uji tanda dua sisi | n=12, nol=2, n*=10 | S^+=8, S^-=2 | eksak p=0,1094 | gagal tolak H_0 (alpha=0,05). Latihan: Mengapa informasi 'nol=2' wajib dicatat? Kunci: agar pembaca tahu n* turun dari 12 menjadi 10.</p>
  <h4>Batas Cakupan</h4><p>Catatan hasil uji tunggal.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan format catatan Bab 3-5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'p = 0,11' tanpa menyebut apakah satu sisi atau dua sisi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi cek jumlah S^+ + S^- = n* dan simetri peluang binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah salah hitung ekor peluang pada distribusi Binomial(n*, 0,5).</p>
  <h4>Poin bahasan</h4><p>Uji simetri: P(S^+ ≥ k) = P(S^+ ≤ n* - k) pada p = 0,5; hati-hati bila k = n*/2 (jangan menggandakan p lebih dari 1) (Hollander, Wolfe, & Chicken, 2014, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>S^+ + S^- = n*; p_dua_sisi = min(1, 2 * p_ekor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan S^+ + S^- = n* dan pastikan nilai p-value selalu berada di [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika n* = 10 dan S^+ = 5, maka p satu sisi = 0,6230; dua kali lipatnya = 1,246 (tidak valid) sehingga wajib dibatasi menjadi p = 1,0000. Latihan: Cek jumlah ekor bila S^+ = 2 dan n* = 10. Kunci: sama dengan P(S^+ ≥ 8) = 0,0547; dua sisi = 0,1094.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi binomial simetris p = 0,5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka Bab 3 (Wilcoxon).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan p-value lebih dari 1 akibat lupa membatasi min(1, 2 * p_ekor).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Uji peringkat bertanda Wilcoxon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan uji peringkat bertanda Wilcoxon yang memanfaatkan tanda sekaligus magnitudo relatif selisih (Hollander et al., 2014, Ch. 3.1).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji Wilcoxon langkah demi langkah pada n = 8 pasangan selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik W^+ dan W^- serta membandingkannya terhadap nilai kritis eksak.</p>
  <h4>Poin bahasan</h4><p>Asumsi simetri sebaran selisih d_i; buang d_i = 0; peringkat |d_i|; jumlahkan peringkat tanda positif (W^+) dan negatif (W^-) (Hollander et al., 2014, Ch. 3.1).</p>
  <h4>Definisi &amp; notasi</h4><p>W^+ = sum_{d_i lebih dari 0} R(|d_i|); W^- = sum_{d_i kurang dari 0} R(|d_i|); W^+ + W^- = n*(n*+1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan |d_i|, beri midrank bila ada tali, pisahkan peringkat '+' dan '-', jumlahkan masing-masing, lalu cek jumlah total.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih d = [2, -1, 4, 5, 3, 6, -2, 7] (n*=8). Peringkat |d|: 1(-)→1; 2(+),2(-)→2,5; 3(+)→4; 4(+)→5; 5(+)→6; 6(+)→7; 7(+)→8. W^+ = 32.5, W^- = 3.5, jumlah = 36 (=8*9/2). Kritis dua sisi alpha=0,05 adalah 3 (W_min = 3,5 lebih dari 3, gagal tolak tipis). Latihan: Jika d = -2 berubah jadi -0,5, berapa W^- baru? Kunci: 1+2 = 3,0 (tepat pada batas kritis).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan asumsi distribusi selisih simetris terhadap median; bila sangat miring gunakan uji tanda.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan Bab 2 dengan memanfaatkan besar selisih.</p>
  <h4>Kesalahan umum</h4><p>Memberi peringkat pada nilai d_i asli (termasuk tanda minus) alih-alih nilai mutlak |d_i|.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pendekatan normal Wilcoxon termasuk koreksi nilai kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan Z_W pada sampel sedang-besar dengan dan tanpa koreksi tali.</p>
  <h4>Poin bahasan</h4><p>mu_W = n*(n*+1)/4; sigma^2_W = [n*(n*+1)(2n*+1) - sum (t_j^3 - t_j)/2] / 24 (Hollander et al., 2014, Ch. 3.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_W = (W^+ - mu_W) / sigma_W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung mu_W dan sigma_W (kurangi suku koreksi tali bila ada grup berukuran t_j ≥ 2), lalu hitung Z_W.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n* = 8 tanpa koreksi tali: mu_W = 18, sigma^2_W = (8*9*17)/24 = 51 → sigma_W = 7,141; Z = (32,5 - 18)/7,141 = 2,03. Dengan 1 tali t=2: pengurang = (8-2)/48 = 0,125 → sigma^2_W = 50,875 (sigma_W = 7,133). Latihan: Hitung Z dengan koreksi tali. Kunci: 14,5/7,133 = 2,033 (berbeda tipis).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan normal kurang akurat jika n* kurang dari 10; utamakan tabel eksak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan contoh Subbab 3A dengan pengecekan tali Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi tali ketika terdapat sangat banyak nilai selisih yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan simpulan uji Wilcoxon dan pendampingan median selisih (Hodges-Lehmann).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan apakah ada pergeseran lokasi median yang bermakna beserta besarnya.</p>
  <h4>Poin bahasan</h4><p>Tafsiran keputusan pada alpha = 0,05, pentingnya memeriksa asumsi simetri histogram/selisih, dan rujukan estimator Hodges-Lehmann (median seluruh rata-rata Walsh) (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata Walsh = (d_i + d_j) / 2 untuk i ≤ j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sandingkan keputusan p-value dengan median selisih sampel agar arah dan besar perubahan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data Subbab A, W^+ = 32,5, W^- = 3,5 (median d = +3,50). Arah positif kuat meski pada uji eksak n=8 tepat di luar batas kritis alpha=0,05. Latihan: Sebutkan kapan uji Wilcoxon lebih kuat daripada uji tanda pada data yang sama. Kunci: ketika selisih positif besar jauh melampaui selisih negatif kecil.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lengkap selang kepercayaan Tukey/Hodges-Lehmann hanya dirujuk ke Hollander et al. (2014, Ch. 3.2-3.3).</p>
  <h4>Keterkaitan</h4><p>Menutup keputusan uji Wilcoxon menuju Bab 4 (dua sampel bebas).</p>
  <h4>Kesalahan umum</h4><p>Memakai uji Wilcoxon berpasangan untuk dua kelompok berbeda yang tidak berpasangan.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format pelaporan hasil Wilcoxon satu sampel/berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan n, n*, W^+, W^-, median selisih, dan p-value secara lengkap.</p>
  <h4>Poin bahasan</h4><p>Unsur wajib: definisi pasangan (sesudah - sebelum), n awal, n* tanpa nol, jumlah tali, W^+, W^-, p-value (eksak/Z), dan median d (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1).</p>
  <h4>Definisi &amp; notasi</h4><p>W_min = min(W^+, W^-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan baik W^+ maupun W^- agar pembaca bisa memverifikasi W^+ + W^- = n*(n*+1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Wilcoxon berpasangan | n=8, nol=0 | W^+=32,5; W^-=3,5 | median d=+3,50 | kritis 2-sisi=3 (gagal tolak alpha=0,05). Latihan: Verifikasi 32,5 + 3,5 = 36. Kunci: 8*9/2 = 36 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu uji perbandingan pasangan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 2D dan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya satu angka W tanpa menjelaskan apakah itu W^+, W^-, atau min(W^+, W^-).</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeringkatan nilai mutlak selisih |d_i| beserta pemulihan tanda aslinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung W^+ dan W^- dari kumpulan pasangan nilai (sebelum, sesudah) mentah.</p>
  <h4>Poin bahasan</h4><p>Langkah: hitung d_i = sesudah - sebelum, buang nol, urutkan |d_i|, beri midrank, tempelkan kembali tanda, lalu jumlahkan (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1).</p>
  <h4>Definisi &amp; notasi</h4><p>d_i = Y_i - X_i; n* = |{i : d_i != 0}|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan kolom berurut: X | Y | d | |d| | Peringkat | Tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan (X,Y): (10,12), (14,14), (20,25), (15,14), (18,22). Selisih d = [+2, 0, +5, -1, +4]. Buang nol → n*=4; |d| = [1(-), 2(+), 4(+), 5(+)]; W^+=2+3+4=9; W^-=1. Latihan: Cek jumlah W^+ + W^-. Kunci: 9 + 1 = 10 = 4*5/2 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Latihan dasar n = 5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuang selisih 0 sebelum memberi peringkat sehingga 0 mendapat peringkat 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Uji Mann-Whitney</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan uji jumlah peringkat Wilcoxon-Mann-Whitney untuk membandingkan dua kelompok saling bebas (Hollander et al., 2014, Ch. 4.1).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji Mann-Whitney U pada dua kelompok bebas masing-masing n_1 = n_2 = 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_1, R_2, U_1, U_2 dan memverifikasi identitas U_1 + U_2 = n_1 n_2.</p>
  <h4>Poin bahasan</h4><p>Gabungkan kedua sampel (N = n_1 + n_2), beri peringkat 1...N, jumlahkan R_1 dan R_2, lalu hitung U_1 = R_1 - n_1(n_1+1)/2 (Hollander et al., 2014, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>U_1 = R_1 - n_1(n_1+1)/2; U_2 = n_1 n_2 - U_1; U = min(U_1, U_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri peringkat pada data gabungan, hitung R_A dan R_B, cek R_A + R_B = N(N+1)/2, lalu konversi ke U_A dan U_B.</p>
  <h4>Contoh &amp; latihan</h4><p>A=[12,15,18,20,22], B=[8,10,14,16,19]. Peringkat A: 3+5+7+9+10 = 34; B: 1+2+4+6+8 = 21 (total 55 = 10*11/2). U_A = 34 - 15 = 19.0; U_B = 21 - 15 = 6.0; U_A+U_B = 25 = 5*5. Kritis 2-sisi alpha=0,05 (n1=n2=5) adalah 2 (U_min = 6 lebih dari 2, gagal tolak H_0). Latihan: Hitung U_A jika seluruh nilai A lebih besar dari B. Kunci: U_A = 25, U_B = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua kelompok independen; untuk tiga kelompok atau lebih gunakan Bab 5 (Kruskal-Wallis).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1. Padanan nonparametrik dari uji t dua sampel independen (rumpun 04).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan uji Wilcoxon berpasangan padahal subjek kedua kelompok berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pendekatan normal Z_U beserta rata-rata dan simpangan baku statistik U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi nilai Z_U untuk sampel lebih besar dan pengaruh tali terhadap variansi.</p>
  <h4>Poin bahasan</h4><p>mu_U = n_1 n_2 / 2; sigma^2_U = n_1 n_2 (n_1 + n_2 + 1) / 12 (tanpa tali); koreksi tali mengurangi (N+1) dengan sum(t^3-t)/[N(N-1)] (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_U = (U - mu_U) / sigma_U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung mu_U dan sigma_U, evaluasi Z_U, dan periksa kesesuaian arah dengan perbandingan median kelompok.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh n_1=n_2=5: mu_U = 12,5; sigma^2_U = 25*11/12 = 22,917 → sigma_U = 4,787; Z = (6 - 12,5)/4,787 = -1,358 (p dua sisi ≈ 0,174). Latihan: Cek nilai mutlak Z jika memakai U_A = 19. Kunci: (19 - 12,5)/4,787 = +1,358 (identik).</p>
  <h4>Batas Cakupan</h4><p>Sangat baik bila n_1, n_2 ≥ 10; untuk sampel lebih kecil pakai tabel eksak.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih rumus sigma_U karena memakai n_1 + n_2 alih-alih n_1 * n_2 pada pembilang.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan statistik U sebagai ukuran dominansi stokastik P(A lebih dari B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan hasil Mann-Whitney secara tepat sebagai peluang superioritas A atas B.</p>
  <h4>Poin bahasan</h4><p>Ukuran efek intuitif: f = U_A / (n_1 n_2) = estimasi empiris P(X_A lebih dari X_B) + 0,5 P(X_A = X_B); hanya dapat ditafsirkan sebagai beda median murni jika bentuk sebaran kedua kelompok serupa (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>CLES (Common Language Effect Size) = U_A / (n_1 n_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan U, p-value, median tiap kelompok, dan estimasi peluang dominansi P(A lebih dari B).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A, U_A / (5*5) = 19/25 = 0,76 (dalam 76% pasangan acak A dan B, nilai A melampaui nilai B), namun belum signifikan secara statistik (p lebih dari 0,05) karena ukuran sampel sangat kecil. Latihan: Apa arti nilai U_A/(n_1 n_2) = 0,50? Kunci: kedua kelompok seimbang tanpa dominansi.</p>
  <h4>Batas Cakupan</h4><p>Uji Fligner-Policello untuk masalah Behrens-Fisher (variansi beda tajam) dirujuk ke Hollander et al. (2014, Ch. 4.4).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan uji ke tafsiran praktis Bab 10 dan kasus obat Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Selalu menyimpulkan beda median padahal kedua kelompok memiliki kemiringan/variansi yang jauh berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan tabel hasil Mann-Whitney yang dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan n_1, n_2, R_1, R_2, U_min, p-value, median, IQR, dan CLES.</p>
  <h4>Poin bahasan</h4><p>Format catatan: Kelompok (n, median, IQR), jumlah peringkat R_1 dan R_2, U_A dan U_B, Z atau eksak, p-value, serta CLES (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek wajib: U_A + U_B = n_1 n_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan nilai tengah dan sebaran (median & IQR) karena data umumnya miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Mann-Whitney A vs B | n_A=5, n_B=5 | R_A=34, R_B=21 | U_A=19, U_B=6 | CLES=0,76 | kritis 2-sisi=2 (gagal tolak alpha=0,05). Latihan: Verifikasi R_A - R_B = U_A - U_B. Kunci: 34 - 21 = 13 dan 19 - 6 = 13 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Satu perbandingan dua kelompok.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 3D dan Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan mean dan SD padahal memakai uji nonparametrik tanpa alasan jelas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeringkatan gabungan dua kelompok yang memiliki beberapa nilai sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel peringkat gabungan bebas galat pada data berukuran kecil.</p>
  <h4>Poin bahasan</h4><p>Gabung data sambil menjaga label asal (A atau B), urutkan, hitung midrank, lalu pisahkan kembali jumlah R_A dan R_B (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>R_A + R_B = (n_1 + n_2)(n_1 + n_2 + 1) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda huruf di samping setiap angka agar label kelompok tidak tertukar saat pengurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>A=[4, 6, 6], B=[3, 6, 8] → urut: 3(B,1), 4(A,2), 6(A,4), 6(A,4), 6(B,4), 8(B,6). R_A = 2+4+4 = 10; R_B = 1+4+6 = 11 (total 21 = 6*7/2). Latihan: Hitung U_A dan U_B. Kunci: U_A = 10 - 6 = 4; U_B = 11 - 6 = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak melibatkan perhitungan p-value.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memeringkat kelompok A dan B secara terpisah lalu membandingkan jumlah peringkatnya.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Melakukan tiga cek identitas aljabar cepat pada hasil Mann-Whitney.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kesalahan hitung pada R, U, dan Z.</p>
  <h4>Poin bahasan</h4><p>Tiga cek: (1) R_1 + R_2 = N(N+1)/2; (2) U_1 + U_2 = n_1 n_2; (3) U_1 ≤ n_1 n_2 dan U_2 ≥ 0 (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ U_1, U_2 ≤ n_1 n_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ketiga cek setiap kali selesai menghitung U secara manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab E: R_A+R_B = 21 = 6*7/2; U_A+U_B = 4+5 = 9 = 3*3; keduanya berada di [0, 9]. Latihan: Jika n_1=4, n_2=6, apakah mungkin mendapat U_1 = 28? Kunci: tidak, maksimum U_1 = 4*6 = 24.</p>
  <h4>Batas Cakupan</h4><p>Validasi aritmetika internal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 menuju Bab 5 (Kruskal-Wallis).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cek U_1 + U_2 = n_1 n_2 saat n_1 berbeda dari n_2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Uji Kruskal-Wallis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perluasan Mann-Whitney untuk membandingkan k ≥ 3 kelompok independen menggunakan statistik H (Hollander et al., 2014, Ch. 6.1).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji Kruskal-Wallis pada skor kepuasan tiga layanan (n_1 = n_2 = n_3 = 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah peringkat tiap kelompok R_i dan statistik uji H.</p>
  <h4>Poin bahasan</h4><p>Gabungkan seluruh N = sum n_i amatan, beri peringkat 1...N, hitung R_i tiap kelompok, lalu evaluasi rumus H yang mendekati chi^2_{k-1} (Hollander et al., 2014, Ch. 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>H = [12 / (N(N+1))] * sum(R_i^2 / n_i) - 3(N+1); df = k - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh data N, tentukan R_i, hitung R_i^2/n_i, substitusikan ke H, dan bandingkan terhadap kritis chi^2_{k-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>A=[78,82,85,90] (R1=42), B=[65,70,72,74] (R2=19), C=[60,68,71,76] (R3=17); N=12. H = (12/156)*(42^2/4 + 19^2/4 + 17^2/4) - 39 = 7,42 ( lebih dari kritis chi^2_2 = 5,991, tolak H_0 pada alpha = 5%). Latihan: Cek jumlah R1+R2+R3. Kunci: 42+19+17 = 78 = 12*13/2 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Uji global hanya menyatakan minimal ada satu pasang kelompok berbeda, bukan pasangan mana yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4 (k=2). Langsung digunakan dalam kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan ANOVA satu arah biasa tanpa memeriksa normalitas dan pencilan pada sampel kecil.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor koreksi tali C untuk statistik Kruskal-Wallis dan memeriksa ukuran sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan nilai H ketika terdapat nilai peringkat kembar (midrank).</p>
  <h4>Poin bahasan</h4><p>Faktor koreksi C = 1 - sum(t_j^3 - t_j) / (N^3 - N); H_adj = H / C. Karena C ≤ 1, koreksi tali selalu sedikit menaikkan H (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>H_adj = H / [1 - sum(t^3 - t)/(N^3 - N)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah anggota t_j untuk tiap kelompok nilai kembar; bila ada tali, bagi H dengan C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 12, N^3 - N = 1716. Jika ada 2 kelompok kembar masing-masing t=2 (sum(t^3-t) = 12), maka C = 1 - 12/1716 = 0,9930 dan H_adj = 7,42/0,9930 = 7,47. Latihan: Kapan H_adj == H? Kunci: saat tidak ada nilai kembar.</p>
  <h4>Batas Cakupan</h4><p>Untuk k=3 dengan n_i ≤ 5, pendekatan chi^2 bersifat sedikit konservatif; tabel eksak tersedia di Hollander et al. (2014).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 5A dan terkait erat dengan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan H dengan C alih-alih membaginya sehingga H_adj malah mengecil.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlunya uji lanjut (post-hoc Dunn) setelah Kruskal-Wallis menolak H_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindak lanjut perbandingan berpasangan setelah H bermakna.</p>
  <h4>Poin bahasan</h4><p>Uji Kruskal-Wallis tidak melokalisasi pasangan spesifik; gunakan uji lanjut Dunn dengan koreksi Bonferroni (alpha' = alpha / m, dengan m = k(k-1)/2) (Hollander et al., 2014, Ch. 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>m = k(k-1)/2 pasangan; alpha_Bonf = 0,05 / m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika H signifikan, hitung perbedaan rata-rata peringkat |R_bar_i - R_bar_j| dan uji terhadap SE Dunn dengan alpha_Bonf.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A, rata-rata peringkat: A = 10.5, B = 4.75, C = 4.25. Jelas A unggul jauh atas B dan C, sedangkan B dan C sangat berdekatan. Dengan k=3, m=3 sehingga alpha_Bonf = 0,0167. Latihan: Berapa nilai m bila k = 5 layanan? Kunci: 5*4/2 = 10 pasangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perbandingan Dwass-Steel-Critchlow-Fligner penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup keputusan global Bab 5 dan menyiapkan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan k(k-1)/2 uji Mann-Whitney tanpa koreksi alfa sehingga galat Tipe I membengkak.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan pelaporan hasil Kruskal-Wallis beserta tabel median tiap kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan H, H_adj, df, p-value, median/IQR per kelompok, dan ukuran efek epsilon^2.</p>
  <h4>Poin bahasan</h4><p>Ukuran efek epsilon^2 = H / (N^2 - 1) * (N + 1) = H / (N - 1) (variasi peringkat terjelaskan) (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>epsilon^2 = H / (N - 1) atau eta^2_H = (H - k + 1) / (N - k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan jumlah sampel n_i, median, IQR, dan rata-rata peringkat setiap kelompok dalam satu tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Kruskal-Wallis 3 layanan (N=12) | H = 7,42 | df = 2 | p ≈ 0,025 | eta^2_H = (7,42-2)/9 = 0,60 (efek besar). Latihan: Sebutkan mengapa df = 2 bukan 11. Kunci: df Kruskal-Wallis adalah k - 1 = 3 - 1 = 2.</p>
  <h4>Batas Cakupan</h4><p>Ukuran efek epsilon^2/eta^2_H berbeda tafsirnya dari R^2 parametrik.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai standar pelaporan Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis df = N - k seperti uji F ANOVA.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa batas maksimum statistik H saat pemisahan kelompok sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa nilai H selalu non-negatif dan berada dalam batas teoritis.</p>
  <h4>Poin bahasan</h4><p>Batas H: 0 ≤ H ≤ [12 / (N(N+1))] * sum(R_i^2 / n_i) - 3(N+1) saat seluruh kelompok terpisah sempurna tanpa tali; untuk tiga kelompok seimbang n_i=4 (N=12), H_max = 9,85 (jika A semua peringkat atas, B tengah, C bawah) (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>H ≥ 0 selalu; H = 0 bila seluruh rata-rata peringkat sama persis (N+1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah H yang diperoleh ≥ 0 dan tidak melampaui H_max; jika H negatif, pasti ada salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh kita H = 7,42 berada dalam [0; 9,85] (wajar). Latihan: Jika seluruh rata-rata peringkat kelompok tepat sama dengan 6,5, berapa nilai H? Kunci: tepat 0,00.</p>
  <h4>Batas Cakupan</h4><p>Batas teoretis dipakai sebagai sanity check.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju Bab 6 (khi-kuadrat pada data peringkat).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada suku pengurang '- 3(N+1)' sehingga memperoleh H yang terlalu besar atau negatif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Uji kesesuaian khi-kuadrat pada data peringkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan uji kesesuaian (goodness-of-fit) khi-kuadrat untuk mengecek apakah distribusi kategori peringkat sesuai hipotesis teoritis (Agresti, 2013, Ch. 3.2).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menguji keseragaman distribusi frekuensi kategori peringkat 1 sampai 4 pada survei n = 80.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik X^2 Pearson dan membandingkannya dengan kritis chi^2_{k-1}.</p>
  <h4>Poin bahasan</h4><p>H_0: proporsi kategori mengikuti vektor peluang p_0; ekspektasi E_i = n * p_{0i}; statistik X^2 = sum (O_i - E_i)^2 / E_i ~ chi^2_{k-1} (Agresti, 2013, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>X^2 = sum_{i=1}^k (O_i - E_i)^2 / E_i; df = k - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_i, selisih (O_i - E_i), kuadratkan, bagi dengan E_i, lalu jumlahkan seluruh kategori.</p>
  <h4>Contoh &amp; latihan</h4><p>Skor 1-4 (n=80, hipotesis seragam E_i = 20): O = [10, 18, 28, 24]. X^2 = (100+4+64+16)/20 = 184/20 = 9,20 ( lebih dari kritis chi^2_3 = 7,815, tolak H_0 pada alpha=5%). Latihan: Hitung X^2 jika O = [16, 20, 22, 22]. Kunci: (16+0+4+4)/20 = 1,20 (gagal tolak H_0).</p>
  <h4>Batas Cakupan</h4><p>Uji kesesuaian satu dimensi tidak memeriksa urutan monoton (untuk urutan gunakan tren linier atau Jonckheere-Terpstra).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep frekuensi harapan Buku 28 ke kategori peringkat.</p>
  <h4>Kesalahan umum</h4><p>Memakai jumlah sampel kecil dengan E_i kurang dari 5 pada banyak kategori peringkat.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa syarat frekuensi harapan minimum E_i ≥ 5 dan residual standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kategori peringkat mana yang paling memicu penolakan H_0.</p>
  <h4>Poin bahasan</h4><p>Aturan E_i ≥ 5 (atau ≥ 80% sel ≥ 5, tidak ada sel 0); residual Pearson terstandar r_i = (O_i - E_i) / sqrt(E_i) (Agresti, 2013, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>r_i = (O_i - E_i) / sqrt(E_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah seluruh E_i ≥ 5; bila tidak, gabungkan kategori ekor yang berdekatan secara substantif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A, r_1 = -10/4,47 = -2,24 dan r_3 = +8/4,47 = +1,79: kategori 1 jauh lebih sedikit dari harapan. Latihan: Jika E_i = 3 pada kategori 1 (n=30), apa tindakan tepat? Kunci: gabungkan kategori 1 dan 2 bila masuk akal secara skala.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji eksak multinomial penuh.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif residual saat menjelaskan kategori mana yang menumpuk.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan pola penyimpangan frekuensi dari distribusi hipotesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah penumpukan responden tanpa salah menafsirkan uji tak berarah.</p>
  <h4>Poin bahasan</h4><p>Karena X^2 hanya menguji 'berbeda dari seragam', arah penyimpangan wajib dijelaskan dengan memeriksa pasangan O_i vs E_i (Agresti, 2013, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Tolak H_0 jika X^2 lebih dari chi^2_{k-1, alpha}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis keputusan uji beserta 1-2 kategori dengan |r_i| terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Distribusi kepuasan tidak seragam (X^2 = 9,20, df = 3, p ≈ 0,027), karena kategori 1 lebih jarang (10 vs 20) dan kategori 3 lebih padat (28 vs 20). Latihan: Apakah X^2 = 9,20 juga terjadi jika urutan O dibalik menjadi [24, 28, 18, 10]? Kunci: ya, identik 9,20 (X^2 tak peka urutan).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyimpulkan kesesuaian distribusi marginal kategori.</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi X^2 sebelum beralih ke korelasi peringkat Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'ada tren naik signifikan' hanya dari statistik X^2 kesesuaian.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pelaporan O_i, E_i, kontribusi X^2, dan residual standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan seluruh langkah hitung uji kesesuaian secara transparan.</p>
  <h4>Poin bahasan</h4><p>Kolom: Kategori | O_i | p_{0i} | E_i | (O_i-E_i)^2/E_i | r_i; baris total O = E = n (Agresti, 2013, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>sum O_i = sum E_i = n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi baris total sebelum melaporkan X^2 dan p-value.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris kategori 1: O=10 | p0=0,25 | E=20 | kontribusi=5,00 | r=-2,24. Latihan: Mengapa kolom p_{0i} wajib dicatat? Kunci: membedakan uji seragam vs distribusi historis tak seragam.</p>
  <h4>Batas Cakupan</h4><p>Format catatan ringkas satu variabel.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 2D-5D.</p>
  <h4>Kesalahan umum</h4><p>Mengubah kategori menjadi persentase sebelum memasukkannya ke rumus X^2 sehingga nilai membesar keliru.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengelompokan data mentah ke dalam kelas peringkat sebelum uji X^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data skor mentah menjadi tabel frekuensi O_i yang bebas tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Penentuan batas kelas eksklusif, pencacahan O_i, dan pemeriksaan sum O_i = n (Agresti, 2013, Ch. 3.2).</p>
  <h4>Definisi &amp; notasi</h4><p>n = sum_{i=1}^k O_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap pengamatan masuk tepat ke satu kelas peringkat saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Skor 1-4 dari 20 responden dihitung masing-masing [2, 5, 8, 5]; total = 20. Ekspektasi seragam = 5 per kategori; X^2 = (9+0+9+0)/5 = 3,60 ( kurang dari 7,815, gagal tolak H_0). Latihan: Mengapa n=20 masih memenuhi syarat E_i ≥ 5? Kunci: 20/4 = 5 tepat pada batas minimum.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk 1 variabel kategori peringkat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 menuju Bab 7 (korelasi peringkat).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai E_i yang tidak berjumlah sama dengan n.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Korelasi peringkat sebagai alat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan korelasi peringkat Spearman (rho) dan menyinggung tau Kendall untuk mengukur asosiasi monoton (Hollander et al., 2014, Ch. 8.1 & 8.5).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung korelasi peringkat Spearman rho pada n = 6 pasangan pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rho_s dari selisih peringkat d_i = R(X_i) - R(Y_i).</p>
  <h4>Poin bahasan</h4><p>Ubah X dan Y menjadi peringkat terpisah, hitung d_i, kuadratkan, lalu masukkan ke rho_s = 1 - 6 sum d_i^2 / [n(n^2-1)] (tanpa tali) (Hollander et al., 2014, Ch. 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_s = 1 - [6 sum d_i^2] / [n(n^2 - 1)] in [-1, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel X, Y, R(X), R(Y), d, dan d^2; cek sum d = 0 sebelum menghitung rho_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan n=6 memberi d = [0, 1, -1, 1, -1, 0], sum d^2 = 4. rho_s = 1 - (6*4)/(6*35) = 1 - 24/210 = 0,8857 (asosiasi monoton positif kuat). Latihan: Hitung rho_s jika X dan Y berurutan tepat terbalik (sum d^2 = 70). Kunci: 1 - 420/210 = -1,0000.</p>
  <h4>Batas Cakupan</h4><p>Rumus pintas hanya tepat bila tidak ada nilai kembar; bila banyak tali gunakan korelasi Pearson pada vektor peringkat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pemeringkatan Bab 1. Padanan nonparametrik dari korelasi Pearson (rumpun 05).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus pintas 6 sum d^2 / [n(n^2-1)] ketika terdapat banyak peringkat kembar.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa identitas sum d_i = 0 dan pengaruh pencilan terhadap Spearman vs Pearson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan stabilitas rho_s terhadap Pearson r pada data melengkung monoton atau berpencilan.</p>
  <h4>Poin bahasan</h4><p>Spearman mengukur kekuatan hubungan monoton (tidak harus garis lurus); pada hubungan y = x^3, rho_s = 1,00 sempurna sementara Pearson r kurang dari 1 (Hollander, Wolfe, & Chicken, 2014, Ch. 8.1 & 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>sum d_i = sum R(X_i) - sum R(Y_i) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek sum d_i = 0; bila muncul satu pencilan jauh, hitung ulang rho_s dan bandingkan dengan r Pearson.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik (1,1),(2,4),(3,9),(4,16),(5,25) memiliki rho_s = 1,0000 (monoton sempurna) meski kurvanya melengkung. Latihan: Jika titik (5,25) diubah jadi (5,250), berapa rho_s barunya? Kunci: tetap 1,0000 (tahan pencilan).</p>
  <h4>Batas Cakupan</h4><p>Tidak mendeteksi pola non-monoton seperti huruf U (y = x^2 simetris di sekitar 0).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 7A dan menyiapkan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada hubungan sama sekali dari rho_s ≈ 0 pada data berbentuk parabola simetris.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan arah, kekuatan, dan batas non-kausalitas korelasi peringkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan makna rho_s dalam bahasa asosiasi monoton yang tepat.</p>
  <h4>Poin bahasan</h4><p>Interpretasi: rho_s lebih dari 0 naik bersama secara monoton, kurang dari 0 berlawanan arah, ≈ 0 tidak ada pola monoton; asosiasi tidak membuktikan kausalitas (Hollander, Wolfe, & Chicken, 2014, Ch. 8.1 & 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan kasar |rho_s|: kurang dari 0,3 lemah; 0,3-0,7 sedang; lebih dari 0,7 kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan nilai n dan p-value uji H_0: rho_s = 0 saat menyimpulkan kekuatan korelasi.</p>
  <h4>Contoh &amp; latihan</h4><p>rho_s = 0,886 (n=6, p dua sisi ≈ 0,019) menunjukkan kenaikan peringkat X cenderung diikuti kenaikan peringkat Y secara konsisten. Latihan: Mengapa rho_s = 0,886 tidak boleh ditulis 'setiap naik 1 unit X maka Y naik 0,886'? Kunci: itu tafsiran kemiringan regresi, bukan korelasi peringkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji permutasi korelasi (dibahas di Buku 31 Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menutup penafsiran korelasi peringkat.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan rho_s^2 sebagai persentase variansi asli Y yang dijelaskan X.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan metode korelasi (Spearman/Kendall), n, rho_s, dan p-value.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat format pelaporan ringkas korelasi peringkat bebas ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Format: Pasangan Variabel | Metode | n | Koefisien | p-value | Catatan Tali (Hollander, Wolfe, & Chicken, 2014, Ch. 8.1 & 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi desimal: koefisien 3 desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri penanda jelas bila memakai rumus Pearson-pada-peringkat akibat nilai kembar.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Jam belajar vs Peringkat ujian | Spearman | n=6 | rho_s = 0,886 | p = 0,019 (eksak) | tanpa tali. Latihan: Sebutkan 1 alternatif saat n sangat kecil dan banyak tali. Kunci: tau Kendall (Hollander et al., 2014, Ch. 8.1).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pasangan dua variabel.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan format catatan bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menulis simbol r tanpa menjelaskan apakah itu Pearson atau Spearman.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemberian peringkat terpisah untuk X dan Y lalu mencari d_i dan d_i^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sum d_i^2 dari tabel dua kolom data mentah.</p>
  <h4>Poin bahasan</h4><p>Pastikan X diperingkatkan hanya terhadap sesama X, dan Y hanya terhadap sesama Y (Hollander, Wolfe, & Chicken, 2014, Ch. 8.1 & 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>d_i = R(X_i) - R(Y_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri dua kolom terpisah R_X dan R_Y, verifikasi masing-masing berjumlah n(n+1)/2, lalu hitung d dan d^2.</p>
  <h4>Contoh &amp; latihan</h4><p>X=[10,30,20,40], Y=[5,15,25,35]. R_X=[1,3,2,4], R_Y=[1,2,3,4]. d=[0,1,-1,0], sum d^2 = 2 → rho_s = 1 - 12/60 = 0,8000. Latihan: Cek jumlah R_X dan R_Y. Kunci: sama-sama 10 = 4*5/2.</p>
  <h4>Batas Cakupan</h4><p>Latihan n = 4 tanpa tali.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 7A.</p>
  <h4>Kesalahan umum</h4><p>Memeringkatkan gabungan X dan Y seperti pada uji Mann-Whitney.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi batas [-1, 1] dan kesesuaian dengan koefisien tau Kendall secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kesalahan tanda atau pembagi pada rho_s.</p>
  <h4>Poin bahasan</h4><p>Batas wajib: -1 ≤ rho_s ≤ 1; jika tidak ada tali, tau = (C - D) / [n(n-1)/2] (C pasang konkordan, D diskordan) (Hollander, Wolfe, & Chicken, 2014, Ch. 8.1 & 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>tau_a = (C - D) / C(n, 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek pasangan X dan Y yang naik bersamaan vs berlawanan sebagai sanity check arah tanda rho_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab E (n=4, 6 pasang), hanya 1 pasang diskordan ((30,15) vs (20,25)), sehingga C=5, D=1, tau = (5-1)/6 = 0,667 (searah dengan rho_s = 0,800). Latihan: Jika C = 0, D = 6, berapa tau? Kunci: -1,000.</p>
  <h4>Batas Cakupan</h4><p>Uji inferensi tau Kendall mendalam dirujuk ke Hollander et al. (2014, Ch. 8.1).</p>
  <h4>Keterkaitan</h4><p>Menutup blok metode inti Bab 1-7 menuju strategi pemilihan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendapat rho_s lebih dari 1 atau kurang dari -1 akibat lupa faktor pengali 6 di pembilang atau n(n^2-1) di penyebut.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Kapan memilih nonparametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan keputusan praktis antara uji parametrik dan nonparametrik berdasarkan tipe data, ukuran sampel, dan bentuk sebaran.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keputusan uji t vs Mann-Whitney pada data berpencilan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara numerik bagaimana satu pencilan memutar kesimpulan uji parametrik.</p>
  <h4>Poin bahasan</h4><p>Perbandingan statistik uji, nilai p, dan ketahanan keputusan pada dataset kembar sebelum dan sesudah ditambah 1 pencilan (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji t sensitif mean/SD; Mann-Whitney bertumpu pada peringkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kedua uji hanya untuk demonstrasi sensitivitas, lalu pilih yang sesuai asumsi pra-analisis (bukan p-hacking).</p>
  <h4>Contoh &amp; latihan</h4><p>Kelompok A=[10,11,12,13,14], B=[15,16,17,18,19] (berbeda nyata). Jika 14 pada A diubah menjadi 100, rata-rata A melonjak ke 29,2 dan uji t gagal menolak H_0, sementara peringkat A tetap tidak berubah drastis. Latihan: Mengapa tidak boleh memilih uji hanya berdasarkan p-value terkecil? Kunci: itu praktik p-hacking yang menggandakan galat Tipe I.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji permutasi (milik Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1-7 dengan Bab 9 (daya uji).</p>
  <h4>Kesalahan umum</h4><p>Memilih uji nonparametrik hanya setelah uji parametrik gagal memberi hasil signifikan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi tiga indikator diagnostik: skala ukur, plot sebaran/pencilan, dan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur periksa pra-analisis sebelum memilih uji.</p>
  <h4>Poin bahasan</h4><p>Skala ordinal langsung mengarah ke nonparametrik; n kurang dari 15 sangat miring mengarah ke nonparametrik; n ≥ 30 tanpa pencilan berat umumnya tahan terhadap uji t (TLC) (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga saringan: (1) skala, (2) ukuran sampel n, (3) kemiringan & pencilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga saringan secara berurutan sebelum melihat hasil uji hipotesis.</p>
  <h4>Contoh &amp; latihan</h4><p>Skala nyeri 0-10 pada n = 9 pasien pasca operasi menunjukkan distribusi miring tajam → pilih Wilcoxon/Mann-Whitney. Latihan: Bagaimana bila n = 200 waktu tunggu miring sedang dan fokus pada rata-rata biaya? Kunci: uji t atau bootstrap (Buku 31) layak dipertimbangkan.</p>
  <h4>Batas Cakupan</h4><p>Uji normalitas Shapiro-Wilk punya daya rendah di n kecil dan terlalu sensitif di n sangat besar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keputusan Subbab 8A.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan p-value Shapiro-Wilk semata secara mekanis untuk memilih uji.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aturan keputusan pragmatis yang jelas antara parametrik dan nonparametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan uji berdasarkan pertanyaan riset (median/peringkat vs rata-rata).</p>
  <h4>Poin bahasan</h4><p>Jika tujuan riset adalah membandingkan rata-rata biaya absolut, median/peringkat tidak menjawab pertanyaan yang sama; jelaskan kecocokan parameter target (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Target rata-rata vs target median/dominansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan alasan pemilihan metode secara eksplisit pada bagian metodologi laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat membandingkan skor kepuasan skala ordinal 1-5 antar tiga layanan (n=12), Kruskal-Wallis tepat sasaran karena tidak memaksakan asumsi jarak interval. Latihan: Apa alasan utama memilih uji t dibanding Mann-Whitney ketika data benar-benar normal? Kunci: daya statistik sedikit lebih tinggi dan tafsir selisih rata-rata langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode robust M-estimator.</p>
  <h4>Keterkaitan</h4><p>Mengantar perbandingan daya kuantitatif di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nonparametrik sebagai 'uji kelas dua' yang hanya dipakai darurat.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan alasan pemilihan metode uji pada catatan pra-analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keputusan uji dapat dipertanggungjawabkan tanpa bias pemilihan p-value.</p>
  <h4>Poin bahasan</h4><p>Format catatan: Jenis data | n per kelompok | Pola sebaran | Parameter target | Metode terpilih & alasan (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar transparansi analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis catatan ini sebelum menghitung nilai p uji akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: Data waktu respon (detik, kontinu miring kanan) | n=8 vs 8 | pencilan 1 ekstrem | median/dominansi | Mann-Whitney dipilih pra-uji. Latihan: Mengapa menuliskan alasan pra-uji penting? Kunci: mencegah tuduhan manipulasi pemilihan uji.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi prosedural.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan disiplin Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan justifikasi statistik saat memakai uji nonparametrik di laporan ilmiah.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kecocokan struktur desain (berpasangan vs bebas, 1 vs 2 vs k kelompok).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tidak ada salah pasang antara desain riset dan uji nonparametrik.</p>
  <h4>Poin bahasan</h4><p>Pemetaan struktur: 1 sampel/berpasangan → Tanda atau Wilcoxon; 2 bebas → Mann-Whitney; k ≥ 3 bebas → Kruskal-Wallis; 2 variabel → Spearman (Hollander, Wolfe, & Chicken, 2014, Ch. 1.1–1.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan 1-ke-1 desain terhadap uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah unit pengamatan pada dua kelompok merupakan subjek yang sama atau berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur tekanan darah pasien yang sama sebelum dan sesudah obat adalah desain berpasangan (Wilcoxon/Tanda), bukan bebas (Mann-Whitney). Latihan: Desain apa yang tepat untuk skor 3 cabang bank berbeda? Kunci: Kruskal-Wallis (k=3 bebas).</p>
  <h4>Batas Cakupan</h4><p>Desain blok acak lengkap (uji Friedman) dirujuk ke Hollander et al. (2014, Ch. 7.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel lengkap Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menukar uji berpasangan dan uji independen karena bentuk tabel data yang sama-sama dua kolom.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Membandingkan daya dengan uji parametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kekuatan/daya statistik (power) antara uji nonparametrik dan parametrik melalui konsep efisiensi relatif asimtotik (ARE) (Hollander et al., 2014, Ch. 3.11).</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan angka ARE uji tanda, Wilcoxon, dan Mann-Whitney terhadap uji t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan makna ARE = 0,955 pada data normal vs ARE lebih dari 1 pada data berekor berat.</p>
  <h4>Poin bahasan</h4><p>Nilai ARE: pada distribusi Normal, Wilcoxon vs t = 3/pi ≈ 0,955 dan Tanda vs t = 2/pi ≈ 0,637; pada distribusi Laplace (ekor berat), Wilcoxon vs t = 1,50 dan Tanda vs t = 2,00 (Hollander et al., 2014, Ch. 3.11).</p>
  <h4>Definisi &amp; notasi</h4><p>ARE = rasio ukuran sampel n_parametrik / n_nonparametrik untuk daya setara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ARE untuk menaksir berapa banyak sampel tambahan yang diperlukan agar daya uji sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika data benar-benar Normal, uji t butuh n = 100 sementara Wilcoxon butuh sekitar 100/0,955 ≈ 105 (hanya tambah 5 subjek). Uji tanda butuh 100/0,637 ≈ 157 subjek. Latihan: Pada data Laplace, siapa yang paling efisien? Kunci: uji tanda (ARE = 2,00).</p>
  <h4>Batas Cakupan</h4><p>ARE bersifat asimtotik (n besar); pada n kecil selisihnya bersifat aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1D dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira ARE = 0,955 berarti daya uji Wilcoxon 95,5% pada semua ukuran sampel.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh efisiensi terhadap keputusan biaya pengumpulan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang pengorbanan 5% sampel Wilcoxon vs risiko galat akibat melanggar normalitas.</p>
  <h4>Poin bahasan</h4><p>Asuransi distribusi: kehilangan ~4,5% efisiensi pada Normal sangat murah dibanding lonjakan efisiensi (+50% sampai +200%) pada sebaran berekor berat (Hollander, Wolfe, & Chicken, 2014, Ch. 3.11).</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off biaya sampel vs ketahanan asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan n efektif yang hilang terhadap risiko salah positif uji t saat pencilan hadir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel kecil (n=15) dengan potensi pencilan, memilih Wilcoxon hampir tidak merugikan daya tetapi melindungi validitas tingkat kesalahan Tipe I. Latihan: Mengapa uji tanda kurang disukai bila data simetris? Kunci: ARE-nya hanya 0,637 pada data Normal (membuang informasi besar selisih).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi daya Monte Carlo (milik komputasi Buku 36).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Memilih uji t secara memaksa pada data miring ekstrem hanya karena takut kehilangan daya Wilcoxon.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peringkat kekuatan relatif uji nonparametrik di berbagai bentuk distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih uji berdaya tertinggi sesuai karakteristik ekor data.</p>
  <h4>Poin bahasan</h4><p>Normal: t lebih dari Wilcoxon lebih dari Tanda; Logistik: Wilcoxon lebih dari t; Laplace/Ekor sangat berat: Tanda & Wilcoxon lebih dari lebih dari t (Hollander, Wolfe, & Chicken, 2014, Ch. 3.11).</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan optimal mengikuti bentuk ekor sebaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan bentuk histogram/boxplot mendukung klaim karakteristik ekor data.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data penghasilan yang sering berekor kanan sangat panjang (mirip distribusi eksponensial/log-normal), uji peringkat umumnya mengalahkan uji t dalam mendeteksi pergeseran lokasi. Latihan: Pada distribusi uniform, berapa ARE Wilcoxon vs t? Kunci: tepat 1,00 (setara).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas perbandingan klasik lokasi satu/dua sampel.</p>
  <h4>Keterkaitan</h4><p>Menutup teori efisiensi Bab 9 menuju tafsiran Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan uji nonparametrik selalu kalah kuat daripada uji parametrik.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel ringkas perbandingan ARE pada tiga bentuk distribusi acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan angka efisiensi teoretis untuk rujukan desain sampel.</p>
  <h4>Poin bahasan</h4><p>Kolom: Uji | Normal | Laplace | Kapan Unggul (Hollander, Wolfe, & Chicken, 2014, Ch. 3.11).</p>
  <h4>Definisi &amp; notasi</h4><p>Normal: Tanda 0,637, Wilcoxon 0,955, t 1,000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan tabel ini sebagai panduan pemilihan ukuran sampel pada riset berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: Uji Wilcoxon mempertahankan 95,5% efisiensi Normal dan mencapai 150% pada Laplace, menjadikannya kompromi paling tangguh. Latihan: Berapa tambahan subjek agar daya uji tanda setara uji t n = 64 pada data normal? Kunci: 64/0,637 ≈ 101 subjek (tambah 37).</p>
  <h4>Batas Cakupan</h4><p>Tabel ringkas tingkat S1.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi (malah mengalikan) n dengan ARE saat menghitung sampel pengganti.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan praktis konversi ukuran sampel menggunakan nilai ARE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung n_pengganti = ceil(n_t / ARE) untuk tiga skenario distribusi.</p>
  <h4>Poin bahasan</h4><p>Gunakan pembulatan ke atas (ceiling) agar daya minimum benar-benar tercapai (Hollander, Wolfe, & Chicken, 2014, Ch. 3.11).</p>
  <h4>Definisi &amp; notasi</h4><p>n_NP = ceil(n_P / ARE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi ukuran sampel uji t dengan ARE yang sesuai lalu bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika uji t membutuhkan n = 30 dan data diperkirakan Normal, Wilcoxon membutuhkan ceil(30 / 0,955) = 32 subjek. Latihan: Hitung kebutuhan uji tanda untuk n_t = 30 pada Normal. Kunci: ceil(30 / 0,637) = 48 subjek.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk estimasi awal ukuran sampel.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Subbab 9A-9D.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah sehingga daya uji sedikit kurang dari target.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Tafsiran hasil nonparametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan tata cara menafsirkan statistik peringkat, nilai p, median, IQR, dan ukuran efek tanpa menyalahgunakan bahasa parametrik.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kalimat tafsiran yang tepat vs keliru pada uji Mann-Whitney dan Kruskal-Wallis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah keluaran statistik peringkat menjadi kalimat substantif akurat.</p>
  <h4>Poin bahasan</h4><p>Fokus pada median, IQR, dominansi stokastik CLES, dan p-value eksak (Hollander, Wolfe, & Chicken, 2014, Ch. 3–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter laporan: median, IQR, R_bar, U/H, p, CLES/eta^2_H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sandingkan hasil uji signifikansi dengan ringkasan deskriptif tahan pencilan (median dan IQR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tepat: 'Skor layanan A (median 83,5; IQR 6,8) secara signifikan lebih tinggi dibanding B (median 71,0; IQR 5,5) dan C (median 69,5; IQR 9,8) (H = 7,42; df = 2; p ≈ 0,025).' Latihan: Perbaiki kalimat 'Rata-rata layanan A berbeda berdasarkan Kruskal-Wallis'. Kunci: ganti 'rata-rata' menjadi 'distribusi peringkat/median'.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan laporan jurnal lengkap.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3C, 4C, dan 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nilai p tanpa menyertakan median dan ukuran efek.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kesesuaian antara arah statistik peringkat dan urutan median sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi anomali arah pada hasil uji nonparametrik.</p>
  <h4>Poin bahasan</h4><p>Secara umum kelompok dengan median lebih tinggi memiliki rata-rata peringkat lebih tinggi, kecuali jika kemiringan ekstrem berlawanan (Hollander, Wolfe, & Chicken, 2014, Ch. 3–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek silang: R_bar_A lebih dari R_bar_B vs median_A lebih dari median_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika median dan rata-rata peringkat bertolak belakang, periksa adanya pencilan atau perbedaan bentuk distribusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 5A, urutan median (83,5 lebih dari 71,0 lebih dari 69,5) selaras persis dengan urutan rata-rata peringkat (A lebih dari B lebih dari C). Latihan: Kapan dua kelompok bermedian sama tetapi uji Mann-Whitney tetap menolak H_0? Kunci: ketika salah satu kelompok memiliki sebaran ekor kanan jauh lebih berat (dominansi stokastik).</p>
  <h4>Batas Cakupan</h4><p>Cek konsistensi deskriptif.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan interpretasi pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan uji Mann-Whitney tidak mungkin signifikan jika median sampel sama persis.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan batas generalisasi dan sifat non-kausalitas hasil uji peringkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat simpulan yang jujur terhadap keterbatasan sampel kecil dan tali.</p>
  <h4>Poin bahasan</h4><p>Sebutkan jika sampel kecil (daya terbatas untuk efek kecil) dan hindari klaim kausal pada data observasional (Hollander, Wolfe, & Chicken, 2014, Ch. 3–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bukti: p lebih dari 0,05 != bukti H_0 benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan frasa 'belum cukup bukti menolak H_0' alih-alih 'terbukti sama persis'.</p>
  <h4>Contoh &amp; latihan</h4><p>Gagal tolak pada n_1 = n_2 = 5 (p = 0,174) tidak membuktikan kedua obat sama efektif; sampel terlalu kecil untuk mendeteksi perbedaan sedang. Latihan: Apa informasi pelengkap terbaik pada kasus tersebut? Kunci: nilai CLES = 0,76 dan saran menambah ukuran sampel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada etika inferensi.</p>
  <h4>Keterkaitan</h4><p>Menutup interpretasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua obat setara hanya karena p = 0,174 ( lebih dari 0,05) pada sampel 5 vs 5.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format standar pelaporan satu baris untuk setiap uji nonparametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan semua informasi kunci terekam seragam.</p>
  <h4>Poin bahasan</h4><p>Format: Nama Uji | Kelompok (n, Median, IQR) | Statistik Uji | p-value | Ukuran Efek | Keputusan (Hollander, Wolfe, & Chicken, 2014, Ch. 3–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jenis p-value (eksak vs asimtotik ber-koreksi) selalu tertulis.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris standar: Mann-Whitney | A(5, 18, 5) vs B(5, 14, 6) | U=6 | p=0,174 (Z) | CLES=0,76 | Gagal tolak. Latihan: Mengapa IQR selalu disarankan mendampingi median? Kunci: menggambarkan sebaran 50% tengah tanpa dipengaruhi pencilan.</p>
  <h4>Batas Cakupan</h4><p>Format ringkas.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan keterangan apakah p-value dihitung eksak atau pendekatan normal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerjemahan cepat satu tabel ringkasan peringkat ke dalam narasi dua kalimat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis narasi interpretasi akurat dari statistik H, df, p, dan R_bar.</p>
  <h4>Poin bahasan</h4><p>Latihan menyusun kalimat temuan utama dan kalimat batas/ukuran efek (Hollander, Wolfe, & Chicken, 2014, Ch. 3–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Format 2 kalimat: hasil + besar efek/deskriptif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hanya angka yang tertera pada tabel tanpa menambahkan spekulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi H = 7,42, df = 2, p ≈ 0,025, eta^2_H = 0,60, median A=83,5; B=71,0; C=69,5. Narasi tepat merangkum perbedaan bermakna serta menyorot layanan A sebagai yang tertinggi. Latihan: Hitung selisih median A terhadap C. Kunci: 14,0 poin.</p>
  <h4>Batas Cakupan</h4><p>Latihan menulis teknis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 18D (menyusun laporan).</p>
  <h4>Kesalahan umum</h4><p>Menulis narasi panjang bertele-tele tanpa menyebut nilai statistik uji.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa koherensi antara p-value, keputusan alpha, dan nilai kritis tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kontradiksi logika saat menulis simpulan.</p>
  <h4>Poin bahasan</h4><p>Aturan: tolak H_0 bila statistik ekstrem (U ≤ U_kritis, W ≤ W_kritis, atau H ≥ chi^2_kritis) atau p kurang dari alpha (Hollander, Wolfe, & Chicken, 2014, Ch. 3–6).</p>
  <h4>Definisi &amp; notasi</h4><p>Hati-hati arah kritis: U/W kecil → tolak; H/X^2 besar → tolak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ulang arah ketidaksamaan untuk masing-masing uji (U/W memakai ≤, H/X^2 memakai ≥).</p>
  <h4>Contoh &amp; latihan</h4><p>U = 6 lebih dari U_kritis = 2 sehingga gagal tolak H_0; sebaliknya H = 7,42 lebih dari chi^2_kritis = 5,991 sehingga tolak H_0. Latihan: Mengapa arah penolakan Mann-Whitney berbeda dari Kruskal-Wallis? Kunci: U memakai peringkat minimum kelompok, sedangkan H adalah jumlah kuadrat penyimpangan.</p>
  <h4>Batas Cakupan</h4><p>Cek konsistensi arah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju tabel referensi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menolak H_0 ketika nilai U lebih besar dari U_kritis tabel (terbalik arah).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel pilihan uji nonparametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh peta pemilihan uji nonparametrik ke dalam satu tabel keputusan praktis.</p>
  <details>
  <summary><h3>A. Kolom keadaan data</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kategori desain, jumlah kelompok, dan jenis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan masalah nyata berdasarkan 3 sumbu keadaan data.</p>
  <h4>Poin bahasan</h4><p>Sumbu: jumlah kelompok (1, 2, k≥3), sifat hubungan sampel (berpasangan vs independen), dan tipe skala (ordinal/kontinu miring/biner) (Hollander, Wolfe, & Chicken, 2014, Ch. 1.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi 3 dimensi desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jumlah kelompok dulu, lalu status pasangan, lalu skala ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kolom nilai sebelum-sesudah pada siswa yang sama = 2 kelompok berpasangan (identik dengan 1 sampel selisih). Latihan: Klasifikasikan survei kepuasan di 4 toko berbeda. Kunci: k=4 kelompok independen, skala ordinal.</p>
  <h4>Batas Cakupan</h4><p>Desain faktorial dua arah hanya disinggung.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kolom Excel otomatis berarti dua kelompok berpasangan.</p>
  </details>
  <details>
  <summary><h3>B. Kolom uji yang dipakai</h3></summary>
  <p><strong>Catatan:</strong> Memetakan setiap kombinasi keadaan data ke uji nonparametrik dan padanan parametriknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih uji yang paling tepat dan efisien dari tabel.</p>
  <h4>Poin bahasan</h4><p>1 sampel/berpasangan (selisih tak simetris): Uji Tanda; (selisih simetris): Wilcoxon; 2 independen: Mann-Whitney; k≥3 independen: Kruskal-Wallis; kesesuaian 1 variabel: X^2; asosiasi monoton: Spearman/Kendall (Hollander, Wolfe, & Chicken, 2014, Ch. 1.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Padanan: Wilcoxon kurang dari →t berpasangan; MW kurang dari →t bebas; KW kurang dari →ANOVA 1 arah; Spearman kurang dari →Pearson.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan baris keadaan data ke kolom uji terpilih tanpa melompati syarat simetri pada Wilcoxon.</p>
  <h4>Contoh &amp; latihan</h4><p>Data berpasangan dengan selisih sangat miring kanan → pilih Uji Tanda (bukan Wilcoxon) untuk menjaga validitas. Latihan: Padanan nonparametrik untuk korelasi Pearson? Kunci: Spearman rho atau Kendall tau.</p>
  <h4>Batas Cakupan</h4><p>Uji Friedman untuk blok acak lengkap dicatat sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan indeks cepat bagi Bab 13-18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Wilcoxon padahal distribusi selisih jelas sangat tidak simetris.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh tabel keputusan lengkap berisi 6 baris skenario nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi dan membaca tabel keputusan untuk 6 kasus lintas bidang.</p>
  <h4>Poin bahasan</h4><p>Skenario: (1) uji median selisih skor; (2) dua obat berbeda pasien; (3) kepuasan 3 layanan; (4) keseragaman rating; (5) korelasi peringkat; (6) selisih miring ekstrem (Hollander, Wolfe, & Chicken, 2014, Ch. 1.4).</p>
  <h4>Definisi &amp; notasi</h4><p>6/6 baris terisi lengkap beserta syarat utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap baris mencantumkan padanan parametrik dan statistik uji utamanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris 3: 3 layanan independen, ordinal → Kruskal-Wallis (H, chi^2_2) | padanan: ANOVA 1 arah. Baris 2: 2 obat independen → Mann-Whitney (U, CLES) | padanan: t-bebas. Latihan: Tambahkan baris ke-7 untuk perbandingan skor sesudah-sebelum 15 atlet. Kunci: Wilcoxon berpasangan (W^+, W^-) bila selisih simetris.</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi ringkas.</p>
  <h4>Keterkaitan</h4><p>Inti Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kolom syarat/asumsi kosong.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek tidak adanya tumpang tindih atau kekosongan kasus di tabel pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap masalah dasar Buku 30 terwakili tepat oleh satu baris utama.</p>
  <h4>Poin bahasan</h4><p>Audit kelengkapan: apakah seluruh Bab 2-7 masuk ke tabel dan tidak ada uji di luar cakupan tanpa keterangan (Hollander, Wolfe, & Chicken, 2014, Ch. 1.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan 100% bab inti 2-7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan setiap baris tabel terhadap nomor bab rujukannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Enam baris Subbab C memetakan Bab 2, 3, 4, 5, 6, dan 7 secara utuh tanpa duplikasi. Latihan: Apa perbedaan utama kapan memilih Bab 2 vs Bab 3? Kunci: simetri distribusi selisih dan kebutuhan menjaga informasi besar selisih.</p>
  <h4>Batas Cakupan</h4><p>Audit struktur tabel.</p>
  <h4>Keterkaitan</h4><p>Mendukung keterlacakan buku.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan uji parametrik di kolom uji nonparametrik.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan pengingat statistik uji dan arah penolakan H_0 di kolom catatan tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah salah baca tabel nilai kritis saat praktik.</p>
  <h4>Poin bahasan</h4><p>Daftar arah: Tanda/Wilcoxon/MW memakai ekor kecil (≤ nilai kritis); KW/X^2 memakai ekor besar (≥ nilai kritis); Spearman memakai |rho| ≥ kritis (Hollander, Wolfe, & Chicken, 2014, Ch. 1.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan arah kritis pada tiap baris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri simbol '≤' atau '≥' tegas pada kolom statistik uji.</p>
  <h4>Contoh &amp; latihan</h4><p>KW: tolak bila H ≥ 5,991 (k=3, alpha=0,05). MW (n1=n2=5): tolak bila U ≤ 2 (alpha=0,05 dua sisi). Latihan: Sebutkan arah tolak H_0 pada uji X^2 kesesuaian. Kunci: tolak bila X^2 ≥ chi^2_{k-1, alpha}.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 menuju Bab 12 (kesalahan umum).</p>
  <h4>Keterkaitan</h4><p>Melindungi pembaca dari salah arah kritis.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan nilai kritis tanpa menyebut apakah untuk uji 1 sisi atau 2 sisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum nonparametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tiga kesalahan paling sering terjadi dalam uji nonparametrik beserta langkah koreksinya.</p>
  <details>
  <summary><h3>A. Memakai uji peringkat untuk data berpasangan salah susun</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akibat tertukarnya pasangan baris sebelum menghitung d_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi salah susun pasangan yang merusak validitas uji Wilcoxon dan uji tanda.</p>
  <h4>Poin bahasan</h4><p>Jika urutan nilai sesudah tidak cocok dengan subjek sebelum, seluruh selisih d_i menjadi acak dan pengujian menjadi tidak sah (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>d_i = Y_i - X_i wajib merujuk ID subjek i yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan kolom ID Subjek saat mengolah data berpasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Subjek A (sebelum 10, sesudah 14) dan B (sebelum 20, sesudah 22) menghasilkan d=[+4, +2]. Jika Y tertukar → d=[+12, -6] (kacau). Latihan: Bagaimana cara terbaik mencegah salah urut saat menyalin di spreadsheet? Kunci: kunci ID subjek saat mengurutkan semua kolom sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kesalahan data terstruktur.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3 dan Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan kolom Sebelum dan kolom Sesudah secara terpisah sehingga pasangan subjek putus.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan peringkat kembar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak tidak menggunakan midrank dan koreksi tali pada variansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan midrank dan koreksi sum(t^3-t) dengan benar.</p>
  <h4>Poin bahasan</h4><p>Peringkat kembar yang diberi nilai berbeda acak menciptakan bias buatan; tanpa koreksi tali, sigma^2 terlalu besar sehingga uji cenderung terlalu konservatif (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>midrank = rata-rata posisi; faktor koreksi mengurangi sigma^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi tiap nilai unik; bila lebih dari 1, pakai midrank dan catat t_j untuk koreksi variansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 50% data skor Likert bernilai sama (misal '4'), koreksi tali sangat penting agar variansi Wilcoxon/KW tidak terlalu besar. Latihan: Jika ada 3 nilai kembar di posisi 4, 5, 6, berapa midrank-nya? Kunci: (4+5+6)/3 = 5,0.</p>
  <h4>Batas Cakupan</h4><p>Rumus koreksi tepat dicantumkan di Bab 3B, 4B, dan 5B.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang disiplin Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Memberi skor kembar peringkat terendah (misal 4, 4, 4) sehingga sum R != n(n+1)/2.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan median dari rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kekeliruan mencampur bahasa mean/rata-rata dengan uji peringkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lokasi median dari rata-rata aritmetika pada data miring.</p>
  <h4>Poin bahasan</h4><p>Pada data miring kanan, mean lebih dari median; uji nonparametrik tidak menguji kesamaan mean populasi (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Mean != Median pada distribusi miring.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan selalu median dan IQR saat memakai uji nonparametrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Data [2, 3, 4, 5, 36]: median = 4,0, mean = 10,0. Jika laporan menulis 'hasil uji Wilcoxon menunjukkan rata-rata 10,0', itu menyesatkan. Latihan: Ukuran pemusatan mana yang akurat mewakili pusat data tersebut? Kunci: median = 4,0.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan ringkas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menulis tabel hasil uji nonparametrik dengan kolom 'Mean +/- SD' saja.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah korektif berurutan untuk tiga kesalahan Subbab A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki analisis nonparametrik bermasalah secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Tiga koreksi: (1) gabungkan ulang dengan ID subjek; (2) hitung ulang midrank dan variansi ber-koreksi tali; (3) ganti narasi/tabel ke median, IQR, dan CLES (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 3 langkah perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit ulang dari data mentah jika ditemukan salah satu dari ketiga kesalahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data kuesioner berskor 1-5 yang penuh tali, penggantian ke midrank + koreksi tali + pelaporan median/IQR mengembalikan keabsahan analisis. Latihan: Sebutkan 1 tambahan jika H Kruskal-Wallis bermakna. Kunci: lanjutkan uji post-hoc Dunn-Bonferroni.</p>
  <h4>Batas Cakupan</h4><p>Prosedur praktis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perbaikan Bab 12 untuk latihan Bab 13-18.</p>
  <h4>Kesalahan umum</h4><p>Sekadar memperbaiki narasi tanpa menghitung ulang statistik uji yang salah peringkat.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan log perbaikan kesalahan nonparametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat catatan sebelum-sesudah yang siap diperiksa.</p>
  <h4>Poin bahasan</h4><p>Kolom: Kesalahan | Dampak Sebelum | Tindakan | Hasil Sesudah (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Log audit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan kedua nilai statistik sebelum dan sesudah koreksi tali/pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Log: Tanpa midrank | total R=34 != 36 | terapkan midrank | total R=36, H_adj=7,47. Latihan: Mengapa selisih sebelum-sesudah perlu dicatat? Kunci: menjaga jejak audit yang transparan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 menuju blok latihan Bab 13-18.</p>
  <h4>Keterkaitan</h4><p>Menjaga standar keterlacakan.</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan kesalahan awal sehingga rekan tak mengetahui koreksi yang dilakukan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan dua kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal terhitung untuk Wilcoxon berpasangan dan Mann-Whitney independen beserta pembahasannya.</p>
  <details>
  <summary><h3>A. Soal Wilcoxon</h3></summary>
  <p><strong>Catatan:</strong> Latihan satu set data berpasangan n = 7 untuk uji Wilcoxon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung d_i, peringkat |d_i|, W^+, W^-, dan keputusan uji.</p>
  <h4>Poin bahasan</h4><p>Pasangan sebelum-sesudah dengan 1 selisih nol yang wajib dibuang (n* = 6) (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>W^+ + W^- = 6*7/2 = 21.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d_i, buang nol, peringkat |d_i|, hitung W^+ dan W^-.</p>
  <h4>Contoh &amp; latihan</h4><p>d = [3, -1, 0, 5, 4, 2, 6] → buang 0 (n*=6). |d|: 1(-)→1, 2(+)→2, 3(+)→3, 4(+)→4, 5(+)→5, 6(+)→6. W^+=20, W^-=1 (jumlah 21). Kritis dua sisi alpha=0,05 (n*=6) adalah 0 → W_min=1 lebih dari 0 (gagal tolak H_0). Latihan: Apakah signifikan pada uji 1 sisi alpha=0,05 (kritis = 2)? Kunci: ya (1 ≤ 2).</p>
  <h4>Batas Cakupan</h4><p>Data sederhana tanpa tali.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka nol ke perhitungan n* sehingga n* salah menjadi 7.</p>
  </details>
  <details>
  <summary><h3>B. Soal Mann-Whitney</h3></summary>
  <p><strong>Catatan:</strong> Latihan dua kelompok bebas n_1 = 4, n_2 = 5 untuk uji Mann-Whitney.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_1, R_2, U_1, U_2, dan CLES.</p>
  <h4>Poin bahasan</h4><p>Pemeringkatan gabungan N = 9 dan konversi ke U pada ukuran sampel tak seimbang (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>U_1 + U_2 = 4*5 = 20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berhati-hatilah saat mengurangi n_i(n_i+1)/2 karena n_1 != n_2.</p>
  <h4>Contoh &amp; latihan</h4><p>A=[22,25,28,30] (n1=4), B=[18,20,24,26,27] (n2=5). Urut: 18(B,1), 20(B,2), 22(A,3), 24(B,4), 25(A,5), 26(B,6), 27(B,7), 28(A,8), 30(A,9). R_A=25, R_B=20 (total 45). U_A = 25 - 10 = 15; U_B = 20 - 15 = 5; CLES = 15/20 = 0,75. Latihan: Cek U_A + U_B. Kunci: 15 + 5 = 20 = 4*5.</p>
  <h4>Batas Cakupan</h4><p>Sampel kecil tanpa tali.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi R_B dengan 4*5/2 = 10 alih-alih 5*6/2 = 15.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan memilih uji yang tepat dari dua deskripsi soal lalu menyelesaikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan desain berpasangan vs independen sebelum menghitung.</p>
  <h4>Poin bahasan</h4><p>Skenario 1: dua kelompok pekerja berbeda; Skenario 2: pekerja sama diukur pagi dan sore (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Berpasangan → Wilcoxon/Tanda; bebas → Mann-Whitney.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan desain terlebih dahulu, baru pilih rumus uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Skenario 2 (pekerja sama pagi vs sore, 6 pasang tanpa nol, semua positif W^+=21, W^-=0): signifikan pada alpha=0,05 dua sisi (0 ≤ 0). Latihan: Jika ada 2 kelompok berbeda di Skenario 1, uji mana dipakai? Kunci: Mann-Whitney.</p>
  <h4>Batas Cakupan</h4><p>Latihan diagnostik desain.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 8E dengan Bab 13A-B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung tanpa membaca apakah subjeknya sama atau berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Membedah cek silang identitas seluruh soal Bab 13A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi setiap langkah aritmetika pemeringkatan dan konversi U/W.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan total R, total U/W, dan batas nilai kritis satu sisi vs dua sisi (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek 3 lapis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jumlah peringkat dan selisih R_A - R_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 13B: R_A=25, R_B=20 (total 45 = 9*10/2), U_A=15, U_B=5 (total 20 = 4*5). Latihan: Mengapa n_1=4, n_2=5 punya total peringkat 45? Kunci: N=9, sehingga 9*10/2 = 45.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan aritmetika.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 13A-C.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek jumlah saat ukuran kelompok tidak sama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Latihan cepat memberi midrank pada dua kelompok kecil bertali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ketelitian pemeringkatan kembar sebelum menghitung U.</p>
  <h4>Poin bahasan</h4><p>Data dengan tiga nilai identik lintas kedua kelompok (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>midrank posisi ke-a sampai ke-b = (a+b)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ulang total peringkat setelah membagi rata posisi tali.</p>
  <h4>Contoh &amp; latihan</h4><p>A=[5, 7, 7], B=[7, 9] → urut: 5(A,1), 7(A,3), 7(A,3), 7(B,3), 9(B,5). R_A=7, R_B=8 (total 15 = 5*6/2). Latihan: Hitung U_A dan U_B. Kunci: U_A = 7 - 6 = 1; U_B = 8 - 3 = 5 (jumlah 6 = 3*2).</p>
  <h4>Batas Cakupan</h4><p>Latihan kecil n=5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1E dan Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung rata-rata posisi 2, 3, dan 4.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat semua hasil Bab 13 terhadap rentang valid dan arah kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada hasil mustahil atau salah arah keputusan.</p>
  <h4>Poin bahasan</h4><p>0 ≤ U ≤ n_1 n_2; 0 ≤ W ≤ n*(n*+1)/2; tolak bila min(U,W) ≤ kritis (Hollander, Wolfe, & Chicken, 2014, Ch. 3.1 & 4.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas rentang valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap angka kunci latihan dengan rumus batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 13A: W^-=1 in [0, 21]; 13B: U_B=5 in [0, 20]; 13E: U_A=1 in [0, 6] (seluruhnya valid). Latihan: Mengapa W^- = 0 lebih ekstrem daripada W^- = 10 pada n*=6? Kunci: seluruh selisih searah positif.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 menuju Bab 14 (banyak kelompok).</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap U besar berarti pasti gagal tolak H_0 tanpa memeriksa U_min.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan banyak kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal terhitung untuk Kruskal-Wallis dan perbandingan pemetaan antar-uji banyak kelompok.</p>
  <details>
  <summary><h3>A. Soal Kruskal-Wallis</h3></summary>
  <p><strong>Catatan:</strong> Latihan satu set data k = 3 kelompok berukuran n_i = 3 (N = 9).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_1, R_2, R_3, statistik H, dan keputusan uji.</p>
  <h4>Poin bahasan</h4><p>Pemeringkatan N=9 dan substitusi ke rumus H Kruskal-Wallis (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>H = [12/(9*10)] * sum(R_i^2/3) - 30.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sum R_i^2/n_i dengan teliti sebelum dikurangi 3(N+1).</p>
  <h4>Contoh &amp; latihan</h4><p>G1=[10,12,14] (R1=6), G2=[15,17,19] (R2=15), G3=[20,22,25] (R3=24). sum R_i^2/3 = (36+225+576)/3 = 279. H = (12/90)*279 - 30 = 37,2 - 30 = 7,20 ( lebih dari kritis chi^2_2 = 5,991, tolak H_0). Latihan: Cek jumlah R1+R2+R3. Kunci: 6+15+24 = 45 = 9*10/2.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan sempurna 3 kelompok.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan R_i sebelum dibagi n_i.</p>
  </details>
  <details>
  <summary><h3>B. Soal pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai H saat jarak peringkat antar kelompok menyempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati kepekaan statistik H terhadap tumpang tindih kelompok.</p>
  <h4>Poin bahasan</h4><p>Tukar dua pengamatan antar G1 dan G3 sehingga overlap muncul (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>H mengecil saat rata-rata peringkat mendekati (N+1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang H setelah pertukaran dan bandingkan dengan 7,20.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika G1=[10,12,20] (R1=10), G2=[15,17,19] (R2=15), G3=[14,22,25] (R3=20): sum R_i^2/3 = (100+225+400)/3 = 241,67 → H = 32,22 - 30 = 2,22 ( kurang dari 5,991, gagal tolak H_0). Latihan: Berapa selisih penurunan H? Kunci: turun 4,98 poin (dari 7,20 ke 2,22).</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi kepekaan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam intuisi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sedikit tumpang tindih tidak memengaruhi p-value pada n kecil.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan menentukan apakah kasus memerlukan Mann-Whitney, Kruskal-Wallis, atau X^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih uji tepat untuk skenario banyak kelompok.</p>
  <h4>Poin bahasan</h4><p>Kumpulan 3 mini-kasus dengan variasi jumlah kelompok dan tipe data (kontinu vs cacah satu variabel) (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>2 bebas → MW; ≥3 bebas → KW; 1 variabel frekuensi → X^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jumlah kelompok independen dan tipe variabel respon.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus membandingkan waktu antre 4 loket (n=6 per loket) → Kruskal-Wallis (df=3). Latihan: Berapa kritis chi^2_3 pada alpha = 0,05? Kunci: 7,815.</p>
  <h4>Batas Cakupan</h4><p>Latihan diagnostik.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 4, 5, 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai Kruskal-Wallis untuk menguji keseragaman frekuensi satu kolom kategori.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan langkah demi langkah Subbab 14A-C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi setiap hitungan sum(R_i^2/n_i) dan nilai df.</p>
  <h4>Poin bahasan</h4><p>Audit rumus H, cek H_adj bila ada tali, dan alasan nilai H=7,20 adalah batas maksimum N=9 seimbang (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>H_max (N=9, k=3, n_i=3) = 7,20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan pembagi N(N+1) = 90 dan pengurang 3(N+1) = 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 14A, pemisahan sempurna memberi tepat H = 7,20; pada n=3 per kelompok, bahkan pemisahan sempurna hanya memberi p eksak ≈ 0,004 (pendekatan chi^2 ≈ 0,027). Latihan: Mengapa pendekatan chi^2 lebih konservatif pada n=3? Kunci: distribusi eksak berdiskret kecil.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 14A-C.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih df = k alih-alih k - 1.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Audit batas rentang dan syarat lanjutan uji post-hoc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hanya H yang menolak H_0 yang dilanjutkan ke uji post-hoc.</p>
  <h4>Poin bahasan</h4><p>Aturan: bila H gagal tolak H_0 (seperti 2,22 pada 14B), jangan menjalankan uji lanjut berpasangan untuk mencari perbedaan semu (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Post-hoc hanya bila H signifikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi nilai H terhadap kritis chi^2_{k-1} terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 14A (H=7,20 lebih dari 5,991) lanjutkan Dunn-Bonferroni; pada 14B (H=2,22 kurang dari 5,991) berhenti dan laporkan tidak ada bukti perbedaan. Latihan: Berapa jumlah pasangan perbandingan pada k=3? Kunci: m = 3 pasangan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 menuju soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mencegah p-hacking.</p>
  <h4>Kesalahan umum</h4><p>Tetap menjalankan 3 uji Mann-Whitney setelah Kruskal-Wallis gagal menolak H_0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita perbandingan dua obat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pemilihan uji, perhitungan, dan simpulan klinis sederhana pada perbandingan dua obat.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Membaca skor penurunan nyeri (skala ordinal 0-10) dua kelompok pasien berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi ukuran sampel, desain independen, dan keberadaan pencilan.</p>
  <h4>Poin bahasan</h4><p>Kelompok Obat A (n_1=5): [4, 6, 7, 8, 9]; Obat B (n_2=5): [2, 3, 5, 6, 7]. Dua kelompok pasien berbeda (independen) (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1–4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala ordinal, n_1 = n_2 = 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat seluruh nilai, median, IQR, dan keberadaan nilai sama (6 dan 7 muncul di kedua kelompok).</p>
  <h4>Contoh &amp; latihan</h4><p>Median Obat A = 7,0 (IQR 2,0); median Obat B = 5,0 (IQR 3,0). Ada nilai kembar di 6 dan 7. Latihan: Mengapa uji t kurang tepat untuk data ini? Kunci: skala ordinal dan sampel sangat kecil (n=5 per kelompok).</p>
  <h4>Batas Cakupan</h4><p>Data ilustrasi latihan.</p>
  <h4>Keterkaitan</h4><p>Memakai alur Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai kembar lintas kelompok.</p>
  </details>
  <details>
  <summary><h3>B. Memilih uji</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan memakai uji Mann-Whitney U dengan midrank.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan alasan pemilihan Mann-Whitney dibanding Wilcoxon atau uji t.</p>
  <h4>Poin bahasan</h4><p>Independen (pasien berbeda), 2 kelompok, skala ordinal, sampel kecil → Mann-Whitney U (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1–4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>U_A = R_A - n_1(n_1+1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis hipotesis H_0 (distribusi skor sama) vs H_1 (berbeda, dua sisi) dan taraf alpha = 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena pasien Obat A berbeda dari Obat B, pilih Mann-Whitney (bukan Wilcoxon berpasangan). Latihan: Sebutkan 1 kondisi yang akan mengubah pilihan ke Wilcoxon. Kunci: jika 5 pasien yang sama mencoba Obat A lalu Obat B (crossover).</p>
  <h4>Batas Cakupan</h4><p>Fokus desain dua kelompok.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih Wilcoxon hanya karena n_1 = n_2 = 5.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pemeringkatan gabungan dengan midrank dan menghitung U_A, U_B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik uji dan ukuran efek CLES tanpa galat tali.</p>
  <h4>Poin bahasan</h4><p>Urut: 2(B,1), 3(B,2), 4(A,3), 5(B,4), 6(A,5.5), 6(B,5.5), 7(A,7.5), 7(B,7.5), 8(A,9), 9(A,10) (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1–4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>R_A = 3 + 5,5 + 7,5 + 9 + 10 = 35; R_B = 1 + 2 + 4 + 5,5 + 7,5 = 20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek total R_A + R_B = 55 (=10*11/2), lalu hitung U_A, U_B, dan CLES.</p>
  <h4>Contoh &amp; latihan</h4><p>U_A = 35 - 15 = 20; U_B = 20 - 15 = 5 (jumlah 25 = 5*5). CLES = 20/25 = 0,80. Kritis eksak dua sisi alpha=0,05 (n1=n2=5) adalah 2 (U_min = 5 lebih dari 2, gagal tolak H_0). Latihan: Hitung Z_U tanpa koreksi tali (mu=12,5, sigma=4,787). Kunci: (5 - 12,5)/4,787 = -1,567 (p ≈ 0,117).</p>
  <h4>Batas Cakupan</h4><p>Ukuran efek besar namun sampel sangat terbatas.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4A-B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggunakan midrank 5,5 dan 7,5 pada nilai 6 dan 7.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun simpulan klinis hati-hati dari hasil U = 5, p ≈ 0,117, CLES = 0,80.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan hasil yang jujur antara arah efek kuat dan ketidakcukupan ukuran sampel.</p>
  <h4>Poin bahasan</h4><p>Sinyal awal positif (Obat A lebih unggul pada 80% perbandingan pasangan), tetapi belum signifikan pada taraf 5% akibat n=5 (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1–4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Gagal tolak H_0 != kedua obat sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasikan studi lanjutan dengan ukuran sampel lebih memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Simpulan: belum cukup bukti statistik menyatakan Obat A berbeda dari Obat B (U = 5; p ≈ 0,12), meski tren deskriptif menguntungkan A (median 7 vs 5; CLES = 0,80). Latihan: Berapa kira-kira sampel jika ingin mengonfirmasi efek sedang? Kunci: jauh lebih besar dari n=5 per kelompok (misal ≥ 20-30 per lengan).</p>
  <h4>Batas Cakupan</h4><p>Bukan rekomendasi klinis medis nyata.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan Obat A 'terbukti tidak lebih baik dari Obat B'.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan ringkasan uji perbandingan dua obat secara lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan catatan angka, midrank, U, CLES, dan rekomendasi sampel ulang.</p>
  <h4>Poin bahasan</h4><p>Catatan terstruktur siap baca (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1–4.2).</p>
  <h4>Definisi &amp; notasi</h4><p>R_A=35, R_B=20, U_A=20, U_B=5, CLES=0,80.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup dengan keterangan bahwa tidak ada koreksi eksak tali besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Arsip kasus: Mann-Whitney dua sisi, n=5 vs 5, dua pasang tali (6 dan 7), U_min=5, p ≈ 0,117 (gagal tolak), CLES=0,80. Latihan: Cek ulang R_A - R_B = U_A - U_B. Kunci: 35 - 20 = 15 dan 20 - 5 = 15.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 menuju Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin pelaporan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan catatan keberadaan tali.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir kekuatan bukti</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan kekuatan bukti gabungan antara nilai p, ukuran efek (CLES / eta^2_H), dan ukuran sampel.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua kasus dengan p-value hampir sama tetapi ukuran efek berbeda tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan signifikansi statistik dari kekuatan bukti praktis.</p>
  <h4>Poin bahasan</h4><p>Kasus 1: n kecil, CLES = 0,85, p = 0,04; Kasus 2: n sangat besar, CLES = 0,53, p = 0,04 (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1 & 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>CLES = U_A / (n_1 n_2); netral = 0,50.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua angka secara berdampingan sebelum menarik simpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 1 menunjukkan dominansi sangat kuat (85% peluang unggul), sedangkan Kasus 2 hampir seperti lempar koin (53%) meski sama-sama p = 0,04. Latihan: Kasus mana yang lebih berarti secara praktis? Kunci: Kasus 1.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi konseptual.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4C dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menilai kekuatan bukti semata dari apakah p kurang dari 0,05.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah ukuran efek CLES sejalan dengan selisih median.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi anomali interpretasi bila CLES dekat 0,50 tapi median berbeda atau sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Cek konsistensi arah: CLES lebih dari 0,50 umumnya sesuai dengan median A ≥ median B (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1 & 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ CLES ≤ 1; CLES = 0,50 berarti netral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian tanda (CLES - 0,50) terhadap (median_A - median_B).</p>
  <h4>Contoh &amp; latihan</h4><p>CLES = 0,80 pada Bab 15C searah dengan median 7 lebih dari 5. Latihan: Apa arti CLES = 0,20? Kunci: kelompok B unggul 80% atas A.</p>
  <h4>Batas Cakupan</h4><p>Cek logis sederhana.</p>
  <h4>Keterkaitan</h4><p>Mendukung Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengira CLES = 0,20 berarti efek sangat lemah (padahal efek kuat ke arah berlawanan).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kesimpulan kekuatan bukti dalam tiga kategori: lemah, sedang, kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengomunikasikan bukti secara proporsional tanpa bahasa berlebih.</p>
  <h4>Poin bahasan</h4><p>Kriteria gabungan: p-value, CLES/eta^2_H, ukuran sampel, dan jumlah tali (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1 & 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori bukti: bukti kuat memerlukan p kecil + efek bermakna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari kata 'terbukti pasti'; gunakan 'bukti kuat', 'bukti terbatas', atau 'belum cukup bukti'.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil Bab 15 (p≈0,12, CLES=0,80, n=5) dikategorikan sebagai 'sinyal awal menarik namun bukti statistik belum cukup'. Latihan: Bagaimana mengkategorikan p=0,001, eta^2_H=0,60, n=45? Kunci: bukti statistik dan praktis kuat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan ambang kaku lintas disiplin.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi bukti Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim 'bukti lemah' untuk p = 0,04 hanya karena tidak mencapai 0,01.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format kartu evaluasi kekuatan bukti 4 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam nilai p, efek, n, dan interpretasi praktis secara sejajar.</p>
  <h4>Poin bahasan</h4><p>Kartu: p-value | Ukuran efek | n | Tingkat bukti (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1 & 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkas & mudah diaudit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi keempat baris sebelum menulis paragraf simpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu Bab 5A: p≈0,025 | eta^2_H=0,60 | N=12 | bukti sedang-kuat (layanan A unggul). Latihan: Lengkapi untuk Bab 15. Kunci: p≈0,117 | CLES=0,80 | n=5 vs 5 | sinyal awal belum konklusif.</p>
  <h4>Batas Cakupan</h4><p>Templat catatan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kolom ukuran sampel n dari ringkasan bukti.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeringkat data</h3></summary>
  <p><strong>Catatan:</strong> Latihan menghitung r = Z / sqrt(N) sebagai ukuran efek cepat uji peringkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah Z_U atau Z_W menjadi koefisien efek r in [-1, 1].</p>
  <h4>Poin bahasan</h4><p>Rumus r = |Z| / sqrt(N) (ambang kasar Cohen: 0,1 kecil; 0,3 sedang; 0,5 besar) (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1 & 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>r = |Z| / sqrt(N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil Z dari pendekatan normal, bagi dengan akar total pengamatan N.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 15C, |Z| = 1,567 dan N = 10 → r = 1,567 / 3,162 = 0,496 (efek sedang-besar). Latihan: Hitung r jika |Z| = 2,40 dan N = 25 (Bab 2B). Kunci: 2,40 / 5 = 0,48 (efek sedang-besar).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi cepat ukuran efek.</p>
  <h4>Keterkaitan</h4><p>Melengkapi CLES.</p>
  <h4>Kesalahan umum</h4><p>Membagi |Z| dengan N alih-alih sqrt(N).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ukuran efek r selalu berada di [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi salah hitung pembagi atau penggunaan nilai Z ekstrem.</p>
  <h4>Poin bahasan</h4><p>Untuk dataset valid, |Z| ≤ sqrt(N) sehingga r ≤ 1 (Hollander, Wolfe, & Chicken, 2014, Ch. 4.1 & 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ r ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek hasil r terhadap batas atas 1,00.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai r = 0,496 valid. Jika pernah memperoleh r = 1,42, pasti keliru memakai akar atau Z salah. Latihan: Mengapa r tidak bergantung sebesar p-value pada N? Kunci: karena efek skala sampel dibagi oleh sqrt(N).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 menuju Bab 17 (data kecil).</p>
  <h4>Keterkaitan</h4><p>Validasi internal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan r ≤ 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Nonparametrik dan data kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti keunggulan, batas resolusi nilai p, dan kehati-hatian ekstra saat menerapkan uji nonparametrik pada n sangat kecil.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung p-value terkecil yang mungkin pada uji tanda dan Mann-Whitney data sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ukuran sampel minimum agar penolakan H_0 pada alpha = 0,05 mungkin terjadi.</p>
  <h4>Poin bahasan</h4><p>Pada uji tanda dua sisi (alpha=0,05), n*=5 memiliki p_min = 2/32 = 0,0625 (tidak mungkin menolak). Minimum adalah n*=6 (p_min = 2/64 = 0,0313). Pada Mann-Whitney dua sisi, n1=n2=3 memberi p_min = 2/20 = 0,10 (tidak mungkin menolak); minimum adalah n1=n2=4 (p_min = 2/70 = 0,0286) (Agresti, 2013, Ch. 16.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji tanda: p_min = 2 / 2^n*; MW: p_min = 2 / C(n1+n2, n1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung C(N, n_1) terlebih dahulu sebelum merencanakan studi pilot.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila peneliti hanya mengumpulkan 3 sampel per kelompok untuk Mann-Whitney dua sisi, bahkan pemisahan sempurna pun tidak akan menghasilkan p kurang dari 0,05. Latihan: Berapa p_min dua sisi untuk Wilcoxon berpasangan n* = 5? Kunci: 2/32 = 0,0625 (belum bisa menolak alpha=0,05).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas desain paling dasar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1F dan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan eksperimen n = 3 vs 3 lalu berharap uji Mann-Whitney dua sisi bisa signifikan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa tabel eksak wajib digunakan alih-alih pendekatan normal saat n kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan p-value eksak terhadap aproksimasi normal pada n_1=n_2=4.</p>
  <h4>Poin bahasan</h4><p>Pendekatan normal cenderung memberi selisih terasa saat sebaran diskret hanya memiliki sedikit nilai mungkin (Agresti, 2013, Ch. 16.5).</p>
  <h4>Definisi &amp; notasi</h4><p>n_1, n_2 kurang dari 10 → wajib eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel eksak untuk menarik keputusan resmi ketika N ≤ 16-20.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n_1=n_2=4 dengan pemisahan sempurna (U=0), p eksak dua sisi = 2/70 = 0,0286, sementara Z tanpa koreksi memberi p ≈ 0,021. Latihan: Mana yang wajib dipercaya? Kunci: p eksak = 0,0286.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma permutasi komputasional (milik Buku 31).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan p-value Z normal tanpa peringatan pada data 4 vs 4.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas kesimpulan ilmiah pada studi percontohan (pilot) berukuran kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan hasil n kecil sebagai bukti eksploratif, bukan konfirmasi akhir.</p>
  <h4>Poin bahasan</h4><p>Fokus pada tren arah, median/IQR, dan perkiraan sampel ulang untuk riset utama (Agresti, 2013, Ch. 16.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot study → eksplorasi & perencanaan sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis secara terbuka bahwa n kecil memiliki daya rendah terhadap efek sedang/kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil p = 0,0286 pada 4 vs 4 sangat menjanjikan namun tetap rapuh terhadap 1 perubahan pengamatan; perlu replikasi pada sampel lebih besar. Latihan: Berapa minimal n per kelompok agar MW dua sisi dapat mencapai p kurang dari 0,01? Kunci: n1=n2=5 memberi 2/252 = 0,0079 (sudah kurang dari 0,01).</p>
  <h4>Batas Cakupan</h4><p>Etika pelaporan sampel kecil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi hasil 4 vs 4 ke seluruh populasi secara mutlak.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel batas p_min untuk uji tanda, Wilcoxon, dan Mann-Whitney.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan panduan cepat sebelum peneliti mengumpulkan data.</p>
  <h4>Poin bahasan</h4><p>Kolom: Uji | n minimum (alpha=0,05, 2 sisi) | p_min (Agresti, 2013, Ch. 16.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda/Wilcoxon: n*=6 (0,0313); MW: 4 vs 4 (0,0286).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ini pada tahap proposal penelitian.</p>
  <h4>Contoh &amp; latihan</h4><p>Tersedia batas minimum jelas: n*=6 untuk uji satu sampel/pasangan dan 4 vs 4 untuk dua kelompok bebas. Latihan: Untuk uji satu sisi alpha=0,05 pada uji tanda, berapa n* minimum? Kunci: n*=5 (1/32 = 0,0313).</p>
  <h4>Batas Cakupan</h4><p>Referensi praktis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Merancang penelitian tanpa memeriksa p_min diskret.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa statistik uji</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi kombinasi C(N, n_1) untuk sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perhitungan p_min eksak tepat.</p>
  <h4>Poin bahasan</h4><p>p_min = 2 / C(n_1+n_2, n_1) untuk dua sisi (bila n_1 = n_2) (Agresti, 2013, Ch. 16.5).</p>
  <h4>Definisi &amp; notasi</h4><p>C(8, 4) = 70; C(10, 5) = 252.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktorial secara akurat untuk mengecek peluang ekor ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>C(6, 3) = 20 → 2/20 = 0,10; C(8, 4) = 70 → 2/70 = 0,0286; C(10, 5) = 252 → 2/252 = 0,0079. Latihan: Hitung p_min dua sisi bila n_1 = 3, n_2 = 5 (C(8,3)=56). Kunci: 2/56 = 0,0357.</p>
  <h4>Batas Cakupan</h4><p>Validasi kombinatorik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 2 saat menghitung p_min dua sisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus uji skor kepuasan tiga layanan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai analisis penuh Kruskal-Wallis pada skor kepuasan tiga layanan dari pembacaan data hingga laporan keputusan.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skor kepuasan (skala ordinal 0-100) dari 3 layanan masing-masing 4 responden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek desain independen, skala, ukuran sampel, dan deskriptif median/IQR.</p>
  <h4>Poin bahasan</h4><p>Layanan A=[78,82,85,90], B=[65,70,72,74], C=[60,68,71,76]. Total N = 12, tanpa nilai kembar (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Median A=83,5; B=71,0; C=69,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa 12 responden berbeda (bukan 4 orang menilai 3 layanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Rentang A (78-90) seluruhnya di atas B (65-74) dan C (60-76); tidak ada data hilang. Latihan: Uji apa yang tepat jika 4 responden yang sama menilai ketiga layanan? Kunci: uji Friedman.</p>
  <h4>Batas Cakupan</h4><p>Data ilustrasi latihan.</p>
  <h4>Keterkaitan</h4><p>Memakai data Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data tanpa cek independensi responden.</p>
  </details>
  <details>
  <summary><h3>B. Menganalisis</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan Kruskal-Wallis H lengkap beserta pengecekan ukuran efek dan posisi rata-rata peringkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung R_i, H, df, p-value, eta^2_H, dan selisih peringkat antar layanan.</p>
  <h4>Poin bahasan</h4><p>R_A=42, R_B=19, R_C=17 (total 78 = 12*13/2). H = 7,42, df = 2, p ≈ 0,025 ( kurang dari 0,05, tolak H_0), eta^2_H = 0,60 (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Kritis chi^2_2 (alpha=0,05) = 5,991.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung H, cek terhadap 5,991, lalu bandingkan rata-rata peringkat tiap pasangan untuk melihat sumber perbedaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rata-rata peringkat: A = 10.5, B = 4.75, C = 4.25. Layanan A unggul paling jauh terhadap C (selisih 6.25) dan B (selisih 5.75); B dan C hampir sama. Latihan: Berapa H_max untuk N=12 seimbang 3 kelompok? Kunci: 9,85 (H=7,42 sudah sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Post-hoc Bonferroni hanya dijelaskan arahnya.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 5, 10, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan df = 11 bukan df = 2.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun simpulan operasional layanan mana yang menjadi tolok ukur (benchmark).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah temuan statistik menjadi rekomendasi peningkatan layanan yang realistis.</p>
  <h4>Poin bahasan</h4><p>Layanan A layak dijadikan acuan praktik terbaik untuk ditransfer ke Layanan B dan C (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Median A - B = +12,5 poin; A - C = +14,0 poin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekankan keterbatasan N=12 (rekomendasi validasi ulang pada lebih banyak pelanggan).</p>
  <h4>Contoh &amp; latihan</h4><p>Terdapat bukti statistik (H = 7,42; p ≈ 0,025) bahwa distribusi skor kepuasan berbeda antar layanan, didorong keunggulan Layanan A. Latihan: Mengapa belum tepat menyimpulkan Layanan B lebih baik daripada C? Kunci: median 71,0 vs 69,5 dan rata-rata peringkat sangat berdekatan.</p>
  <h4>Batas Cakupan</h4><p>Keputusan manajerial awal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim Layanan B pasti mengungguli C tanpa uji lanjut.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan eksekutif satu halaman hasil evaluasi tiga layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan tabel median/IQR/peringkat, statistik H, temuan utama, dan catatan sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Isi laporan: tujuan, data N=12, tabel ringkasan 3 layanan, hasil uji KW, rekomendasi benchmark A, serta saran perluasan survei (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga angka kunci: Median A=83,5; B=71,0; C=69,5; p≈0,025.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahasa mudah dipahami manajemen sambil tetap mencantumkan statistik H dan p-value.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan merangkum bahwa Layanan A memimpin 12-14 poin median di atas dua layanan lain; disarankan survei lanjutan ≥ 20 responden per layanan untuk konfirmasi dan audit praktik B vs C. Latihan: Mengapa median dipakai di ringkasan eksekutif? Kunci: konsisten dengan uji berbasis peringkat yang dipilih.</p>
  <h4>Batas Cakupan</h4><p>Struktur laporan ringkas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18A-C.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk simbol rumus tanpa narasi tindakan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menutup Blueprint Buku 30 dengan metadata arsip dan jembatan ke Buku 31.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan kelengkapan buku, rujukan pustaka, dan sambungan ke resampling.</p>
  <h4>Poin bahasan</h4><p>Arsip: 18 bab, 96 subbab, seluruh perhitungan Wilcoxon, Mann-Whitney, Kruskal-Wallis, X^2, dan Spearman terverifikasi (Hollander, Wolfe, & Chicken, 2014, Ch. 6.1 & 6.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Lanjutan Rumpun 07: Buku 31 (Resampling: Bootstrap dan Permutasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan tabel data dan rujukan Hollander et al. (2014) serta Agresti (2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Buku 30 selesai dirangkum; untuk memperkirakan galat baku dan selang kepercayaan tanpa tabel asimtotik pada data terbatas, pembaca melanjutkan ke Buku 31. Latihan: Apa perbedaan ide dasar nonparametrik peringkat vs resampling? Kunci: nonparametrik mengubah nilai menjadi peringkat, sedangkan resampling menarik ulang sampel dari data asli.</p>
  <h4>Batas Cakupan</h4><p>Penutup buku.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Buku 31 pada Rumpun 07.</p>
  <h4>Kesalahan umum</h4><p>Menutup arsip tanpa mencantumkan rujukan buku teks utama.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Hollander, M., Wolfe, D. A., &amp; Chicken, E. (2014). <em>Nonparametric Statistical Methods</em> (3rd ed., Ch. 1, 3, 4, 6, 8). John Wiley &amp; Sons. ISBN 978-0-470-38737-5.</li>
<li>Agresti, A. (2013). <em>Categorical Data Analysis</em> (3rd ed., Ch. 3 &amp; Ch. 16.5). John Wiley &amp; Sons. ISBN 978-0-470-46363-5.</li>
</ul>
