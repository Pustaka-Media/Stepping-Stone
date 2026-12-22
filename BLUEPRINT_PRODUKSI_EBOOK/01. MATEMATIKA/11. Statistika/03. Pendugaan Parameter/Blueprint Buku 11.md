<h1>Sifat dan Kualitas Penduga</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> sifat penduga — ketidakberpihakan, efisiensi, konsistensi, keberpihakan, galat rata-rata kuadrat (MSE), kecukupan, penduga terbaik tak berbias (UMVUE), serta ketidakkekaran dasar. Metode pendugaan titik (Metode Momen dan MLE) menjadi milik Buku 10, selang kepercayaan menjadi milik Buku 12–13, dan pengujian hipotesis menjadi milik rumpun 04.</p>

<ul>
  <li>Bab 1: Gagasan penduga yang baik (5 subbab)</li>
  <li>Bab 2: Ketidakberpihakan (6 subbab)</li>
  <li>Bab 3: Keberpihakan penduga varians (5 subbab)</li>
  <li>Bab 4: Efisiensi penduga (6 subbab)</li>
  <li>Bab 5: Galat rata-rata kuadrat (6 subbab)</li>
  <li>Bab 6: Konsistensi penduga (5 subbab)</li>
  <li>Bab 7: Kecukupan penduga (6 subbab)</li>
  <li>Bab 8: Penduga terbaik tak berbias (6 subbab)</li>
  <li>Bab 9: Ketidakkekaran penduga (5 subbab)</li>
  <li>Bab 10: Membandingkan beberapa penduga (5 subbab)</li>
  <li>Bab 11: Tabel sifat penduga (5 subbab)</li>
  <li>Bab 12: Kesalahan umum penilaian penduga (5 subbab)</li>
  <li>Bab 13: Latihan ketidakberpihakan (5 subbab)</li>
  <li>Bab 14: Latihan efisiensi dan galat (5 subbab)</li>
  <li>Bab 15: Soal cerita memilih alat ukur (5 subbab)</li>
  <li>Bab 16: Menaksir kerugian penduga (5 subbab)</li>
  <li>Bab 17: Sifat penduga dan rancangan (5 subbab)</li>
  <li>Bab 18: Kajian kasus memilih penduga cacat produk (6 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan penduga yang baik</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan kerangka evaluasi penduga titik yang sudah dikonstruksi pada Buku 10. Fokusnya ialah membedakan penduga (peubah acak) dari taksiran (angka realisasi), memahami mengapa sifat dievaluasi pada sebaran pencuplikan, serta memetakan kriteria utama: ketidakberpihakan, efisiensi, MSE, konsistensi, kecukupan, dan ketahanan.</p>

  <details>
  <summary><h3>A. Penduga versus taksiran dan peran sebaran pencuplikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penduga sebagai fungsi sampel acak dari nilai taksiran numerik serta menjelaskan mengapa mutu penduga dinilai melalui sebaran pencuplikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan formal θ̂ = T(X₁,…,Xₙ) dan realisasi t = T(x₁,…,xₙ)</li>
    <li>Pengertian sebaran pencuplikan (sampling distribution) di bawah parameter benar θ</li>
    <li>Evaluasi berulang pada sampel acak bebas dan identik (i.i.d.)</li>
    <li>Ilustrasi numerik selisih realisasi tunggal dari nilai harapan penduga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ menyatakan parameter populasi yang tidak diketahui di ruang parameter Θ. Sampel acak X = (X₁,…,Xₙ) adalah vektor peubah acak i.i.d. dari f(x; θ). Penduga (estimator) θ̂ = T(X) adalah statistik, sedangkan taksiran (estimate) θ̂₀ = T(x) adalah bilangan nyata hasil substitusi data x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menilai kinerja T(X) pada parameter θ: (1) tetapkan ruang parameter Θ dan model f(x; θ); (2) tentukan sebaran T(X) saat sampel X diulang; (3) hitung ukuran pemusatan E_θ[T(X)] dan penyebaran Var_θ(T(X)) sebagai fungsi θ, bukan dari satu sampel x tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal berat botol berdistribusi N(μ, 4) gram dan n = 4 botol diambil acak. Satu sampel menghasilkan x = (501, 498, 503, 502) sehingga taksiran x̄ = 501,0 g. Mutu X̄ bukan dinilai dari 'selisih 1 g', melainkan dari sebaran X̄ ~ N(μ, 4/4) = N(μ, 1). Latihan: jika n = 16, hitung simpangan baku sebaran X̄ dan peluang |X̄ − μ| ≤ 1,0 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan Metode Momen atau MLE (sudah menjadi milik Buku 10) serta belum menurunkan selang kepercayaan (milik Buku 12–13).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: peubah acak i.i.d., nilai harapan, dan sebaran pencuplikan (rumpun 02). Membuka seluruh kriteria kualitas pada Bab 2–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai mutu metode pendugaan hanya dari satu realisasi sampel (misalnya mengatakan suatu penduga 'akurat' karena kebetulan tepat pada satu data simulasi).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Galat pendugaan dan peta kriteria kualitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan galat pendugaan acak e = θ̂ − θ dan memetakan lima kriteria klasik penilaian penduga pada ruang parameter Θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat acak e = θ̂ − θ dan dekomposisinya menjadi komponen sistematis dan acak</li>
    <li>Hubungan kualitatif antara akurasi (bias rendah) dan presisi (varians rendah)</li>
    <li>Pengenalan istilah ketidakberpihakan, efisiensi, MSE, konsistensi, dan kecukupan</li>
    <li>Kriteria pemilihan penduga bergantung pada ukuran sampel dan tujuan keputusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat pendugaan didefinisikan sebagai θ̂ − θ. Komponen sistematis diukur oleh bias B(θ̂) = E_θ[θ̂] − θ, sedangkan komponen acak diukur oleh simpangan baku galat SE(θ̂) = √Var_θ(θ̂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemetaan awal terhadap dua penduga kandidat θ̂₁ dan θ̂₂: (1) periksa apakah E_θ[θ̂ᵢ] = θ untuk semua θ ∈ Θ; (2) bandingkan Var_θ(θ̂ᵢ) dan MSE_θ(θ̂ᵢ); (3) periksa perilaku asimtotik saat n → ∞; (4) evaluasi apakah ada statistik cukup yang merangkum informasi sampel tanpa kehilangan informasi tentang θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua timbangan digital mengukur massa standar μ = 100,0 g. Timbangan A menghasilkan X̂_A ~ N(100,0; 4,0) (bias = 0, varians = 4,0 g²), sedangkan Timbangan B menghasilkan X̂_B ~ N(100,5; 0,25) (bias = +0,5 g, varians = 0,25 g²). MSE(A) = 4,0 g² dan MSE(B) = 0,25 + 0,25 = 0,50 g². Latihan: tentukan nilai bias Timbangan B agar MSE(B) sama dengan MSE(A).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan masih bersifat pemetaan konseptual; rumus batas bawah Cramér–Rao, bukti konsistensi, dan faktorisasi kecukupan dibahas terpisah pada Bab 4, 6, dan 7.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1A. Menjadi peta jalan untuk Bab 2 (bias), Bab 4 (efisiensi), Bab 5 (MSE), Bab 6 (konsistensi), dan Bab 7 (kecukupan).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan istilah akurasi (dekat ke θ secara rata-rata) dengan presisi (varians kecil antar-sampel).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kasus perbandingan dua penduga rerata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua penduga titik sederhana bagi parameter rerata populasi μ pada sampel kecil melalui perhitungan harapan dan varians eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penduga rerata sampel X̄ melawan penduga ujung rata-rata (midrange) M = (X_(1) + X_(n))/2</li>
    <li>Evaluasi pada sebaran Normal N(μ, σ²) dan Seragam U(θ − 1, θ + 1)</li>
    <li>Pengaruh bentuk ekor sebaran terhadap penyebaran penduga</li>
    <li>Interpretasi numerik mengapa tidak ada satu penduga unggul untuk semua model</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X_(1) = min Xᵢ dan X_(n) = max Xᵢ adalah statistik terurut ekstrem. Midrange didefinisikan M = (X_(1) + X_(n))/2, sedangkan rerata sampel X̄ = (1/n)∑ᵢ₌₁ⁿ Xᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sampel n i.i.d. dari model simetris berpusat di θ: (1) pastikan kedua penduga tak bias karena simetri; (2) hitung Var(X̄) = σ²/n; (3) bandingkan dengan Var(M) yang diketahui (untuk U(θ − c, θ + c), Var(M) = 2c²/[(n+1)(n+2)] sedangkan Var(X̄) = c²/(3n)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil U(θ − 3, θ + 3) sehingga c = 3, σ² = c²/3 = 3, dan n = 10. Diperoleh Var(X̄) = 3/10 = 0,3000 dan Var(M) = 2(9)/(11·12) = 18/132 = 0,1364. Jadi M jauh lebih efisien (rasio varians 0,3000/0,1364 = 2,20). Latihan: hitung ulang rasio tersebut untuk n = 3 dan n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi penduga M-estimator umum atau trimming adaptif (ditangani pada ringkasan ketidakkekaran Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: sifat nilai harapan linier dan varians kombinasi linier. Mendahului definisi formal efisiensi relatif pada Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rerata sampel X̄ selalu merupakan penduga terbaik untuk setiap sebaran simetris, termasuk sebaran seragam berekor terbatas.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kewajaran hasil evaluasi penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pemeriksaan dimensi, kasus batas n = 1, dan simetri untuk memverifikasi rumus harapan, bias, dan varians suatu penduga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan satuan (unit): E[θ̂] dan Bias(θ̂) bersatuan sama dengan θ; Var(θ̂) dan MSE(θ̂) bersatuan θ²</li>
    <li>Uji batas n = 1: penduga harus tereduksi ke nilai yang masuk akal</li>
    <li>Uji invariansi pergeseran: jika Yᵢ = Xᵢ + c, penduga lokasi bergeser sebesar c</li>
    <li>Uji tanda bias pada fungsi cekung dan cembung melalui ketaksamaan Jensen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk penduga lokasi T, sifat ekuivariansi translasi menyatakan T(X₁+c,…,Xₙ+c) = T(X₁,…,Xₙ) + c. Untuk penduga skala S, sifat ekuivariansi skala menyatakan S(aX₁,…,aXₙ) = |a|S(X₁,…,Xₙ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menerima rumus teoretis untuk penduga θ̂: (1) cocokkan satuan kedua ruas; (2) substitusikan n = 1 dan nilai parameter khusus (misalnya p = 0 atau p = 1); (3) periksa apakah E[θ̂] berada di dalam selang parameter Θ yang mungkin; (4) terapkan ketaksamaan Jensen jika θ̂ = g(U) adalah transformasi nonlinear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seseorang menurunkan varians penduga θ̂ pada U(0, θ) sebagai θ²/(3n + 1). Uji dimensi cocok (θ²), tetapi pada n = 1 untuk penduga 2X₁ seharusnya Var(2X₁) = 4(θ²/12) = θ²/3, bukan θ²/4. Rumus tersebut terbukti salah. Latihan: uji kewajaran rumus MSE = nθ²/[(n+1)(n+2)] untuk X_(n) pada U(0, θ) saat n = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian analitis lengkap; uji kewajaran hanya berfungsi sebagai penyaring kesalahan aljabar cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1A–1C. Digunakan berulang pada setiap bab latihan (Bab 13–14) dan studi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan nilai batas p = 0, p = 1, atau n = 1 sehingga rumus bias dengan tanda terbalik lolos begitu saja.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan mutu penduga secara menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun keputusan perbandingan penduga dengan mempertimbangkan kompromi bias–varians, ukuran sampel, asumsi model, dan biaya pengukuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada satu skor tunggal tanpa menyebutkan fungsi kerugian</li>
    <li>Hierarki pemeriksaan: kesesuaian model → bias/MSE → konsistensi → kecukupan → ketahanan</li>
    <li>Perbedaan kesimpulan pada sampel kecil (n &lt; 30) dibandingkan sampel besar (n ≥ 100)</li>
    <li>Dokumentasi keputusan pemilihan penduga dalam laporan analisis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan pemilihan penduga memuat lima elemen ringkas: parameter sasaran θ, ruang asumsi model f(x; θ), penduga kandidat θ̂₁,…,θ̂ₖ, metrik pembanding (Bias, Var, MSE, ARE, atau konsistensi), dan kondisi batas keberlakuan pilihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti alur keputusan lima langkah: (1) pastikan apakah ketakberpihakan wajib secara regulasi atau kontrak; (2) jika tidak, bandingkan MSE pada rentang θ yang relevan secara praktis; (3) periksa sensitivitas terhadap penyimpangan asumsi (pencilan/ekor tebal); (4) verifikasi sifat asimtotik saat n membesar; (5) nyatakan alasan pemilihan dalam satu paragraf terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam estimasi peluang cacat kecil p ∈ [0,005; 0,03] dengan n = 40, penduga MLE p̂ = X/n tak bias dengan MSE(0,01) = 0,01(0,99)/40 = 0,0002475. Penduga ber-bias Bayes seragam p̃ = (X+1)/(n+2) memiliki bias pada p = 0,01 sebesar (0,4+1)/42 − 0,01 = +0,0233 dan MSE ≈ 0,000772, lebih buruk daripada p̂ pada p = 0,01. Latihan: tentukan nilai p saat MSE(p̃) &lt; MSE(p̂).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi formal penduga Bayes dengan distribusi prior dibahas pada rumpun 07; di sini hanya dibandingkan sifat Bias–MSE-nya.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1A–1D. Menutup pengantar Bab 1 dan mengantarkan definisi eksak ketidakberpihakan di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penduga A 'selalu lebih baik' dari penduga B hanya karena menang pada satu titik θ₀, tanpa memeriksa keseluruhan ruang parameter Θ.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Ketidakberpihakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara formal sifat penduga tak berbias (unbiased estimator), definisi fungsi bias, contoh penduga tak berbias klasik (rerata, proporsi, parameter laju/skala tertentu), serta cara mengoreksi bias perkalian dan menguji bias melalui ketaksamaan Jensen.</p>

  <details>
  <summary><h3>A. Definisi formal penduga tak berbias dan fungsi bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ketidakberpihakan dan fungsi bias B_θ(θ̂) secara eksak pada seluruh ruang parameter Θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat E_θ[θ̂] = θ untuk setiap θ ∈ Θ (bukan hanya satu nilai θ₀)</li>
    <li>Definisi fungsi bias B_θ(θ̂) = E_θ[θ̂] − θ beserta tanda bias (positif/negatif)</li>
    <li>Perbedaan tak berbias (exact) dan tak berbias secara asimtotik (lim E_θ[θ̂ₙ] = θ)</li>
    <li>Makna geometris: pusat sebaran pencuplikan tepat berimpit dengan parameter sasaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga θ̂ disebut tak berbias (unbiased) bagi θ apabila E_θ[θ̂] = θ untuk semua θ ∈ Θ. Jika E_θ[θ̂] ≠ θ pada sekurang-kurangnya satu θ ∈ Θ, maka θ̂ berbias dengan bias B_θ(θ̂) = E_θ[θ̂] − θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa ketidakberpihakan: (1) tuliskan definisi θ̂ sebagai fungsi X₁,…,Xₙ; (2) ambil ekspektasi E_θ[θ̂] menggunakan sebaran f(x; θ); (3) sederhanakan hingga tidak memuat sampel; (4) bandingkan hasil dengan θ untuk seluruh θ ∈ Θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sampel i.i.d. Poisson(λ), periksa λ̂₁ = X̄ dan λ̂₂ = X₁. Keduanya memenuhi E[X̄] = (1/n)(nλ) = λ dan E[X₁] = λ untuk semua λ &gt; 0, sehingga keduanya tak berbias. Sebaliknya λ̂₃ = (∑Xᵢ + 1)/(n + 1) memiliki bias B(λ) = (1 − λ)/(n + 1), hanya bernilai 0 di λ = 1. Latihan: buktikan bahwa λ̂₄ = 0,3X₁ + 0,7X₂ juga tak berbias.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengoreksian bias jackknife atau bootstrap (rumpun 08).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1. Menjadi fondasi bagi koreksi bias varians (Bab 3) dan kelas UMVUE (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penduga tak bias ketika E_θ[θ̂] = θ hanya kebetulan terpenuhi pada satu titik parameter khusus seperti λ = 1.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Ketidakberpihakan rerata dan proporsi sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketidakberpihakan X̄ dan p̂ = X/n serta menganalisis efek pencuplikan tanpa pengembalian dari populasi berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti E[X̄] = μ hanya memerlukan keberadaan momen pertama μ</li>
    <li>Ketidakberpihakan proporsi sampel p̂ pada model Binomial dan Hipergeometrik</li>
    <li>Kombinasi linier berbobot wᵢXᵢ tak bias jika dan hanya jika ∑wᵢ = 1</li>
    <li>Kapan bobot tak seragam tetap menghasilkan penduga tak bias namun varians lebih besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel X₁,…,Xₙ dengan E[Xᵢ] = μ, penduga linier θ̂_w = ∑ᵢ₌₁ⁿ wᵢXᵢ. Pada populasi berhingga berukuran N dengan M sukses, X ~ Hipergeometrik(N, M, n) memiliki E[X/n] = M/N = p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan E[θ̂_w] = ∑wᵢ E[Xᵢ] = μ∑wᵢ. Syarat perlu dan cukup agar tak bias untuk semua μ ∈ ℝ adalah ∑wᵢ = 1. Untuk Hipergeometrik, gunakan variabel indikator Iᵢ ~ Bernoulli(M/N) dan sifat kelinearan ekspektasi (tidak menuntut kebebasan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat pengukuran suhu berdistribusi identik dengan rerata μ menghasilkan x = (24,1; 24,5; 24,2; 24,8) °C. Penduga berbobot μ̂_w = 0,1X₁ + 0,2X₂ + 0,3X₃ + 0,4X₄ memiliki ∑wᵢ = 1,0 sehingga tak berbias dengan taksiran 24,49 °C, namun variansnya (0,01+0,04+0,09+0,16)σ² = 0,30σ² lebih besar daripada Var(X̄) = 0,25σ². Latihan: hitung varians μ̂_w jika bobotnya (0,4; 0,4; 0,1; 0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi minimum untuk bobot Gauss–Markov ditinjau ringkas pada Bab 4 dan diperdalam pada analisis regresi (rumpun 05).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: kelinearan ekspektasi (rumpun 02). Terhubung ke efisiensi relatif Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pencuplikan tanpa pengembalian membuat p̂ = X/n menjadi berbias (padahal yang berubah hanya variansnya melalui faktor koreksi populasi hingga).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>C. Bias akibat transformasi nonlinear dan ketaksamaan Jensen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa g(θ̂) umumnya berbias untuk g(θ) meskipun θ̂ tak bias untuk θ, dengan mengaitkan kelengkungan fungsi g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ketaksamaan Jensen: E[g(θ̂)] ≥ g(E[θ̂]) jika g cembung, dan ≤ jika g cekung</li>
    <li>Arah bias S = √S² sebagai penduga σ (selalu under-estimate secara rata-rata)</li>
    <li>Arah bias 1/X̄ sebagai penduga 1/μ untuk Xᵢ &gt; 0</li>
    <li>Bias e^(−X̄) sebagai penduga P(X = 0) = e^(−λ) pada Poisson</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi g dua kali terdiferensial bersifat cembung (convex) jika g''(u) ≥ 0 dan cekung (concave) jika g''(u) ≤ 0. Jika θ̂ tak berbias dan tidak konstan serta g cembung ketat, maka E[g(θ̂)] &gt; g(θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan arah bias g(θ̂): (1) pastikan E[θ̂] = θ; (2) hitung turunan kedua g''(u) pada domain θ̂; (3) jika g'' &gt; 0 maka bias positif (over-estimate); jika g'' &lt; 0 maka bias negatif (under-estimate); (4) untuk pendekatan orde dua gunakan deret Taylor E[g(θ̂)] ≈ g(θ) + ½ g''(θ) Var(θ̂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sampel normal X₁,…,X₅, S² tak bias bagi σ² (E[S²] = σ²). Karena g(u) = √u cekung ketat (g''(u) = −¼ u^(−3/2) &lt; 0), maka E[S] &lt; σ. Untuk n = 5 dan σ = 10, faktor koreksi c₄(5) = √(2/4)·Γ(5/2)/Γ(2) = 0,9400, sehingga E[S] ≈ 9,40 &lt; 10 (bias −0,60). Latihan: gunakan aproksimasi Taylor untuk memperkirakan bias 1/X̄ saat X̄ ~ N(10, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian eksak faktor koreksi c₄ dibahas lebih rinci pada Bab 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: turunan kedua dan ketaksamaan Jensen. Menjadi kunci memahami keberpihakan penduga simpangan baku di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketidakberpihakan bersifat invarian terhadap transformasi nonlinear (yaitu mengira E[θ̂] = θ otomatis menjamin E[g(θ̂)] = g(θ)).</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi bias perkalian pada parameter batas dan laju</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor pengali c agar penduga berbias perkalian c⁻¹θ̂ menjadi tepat tak berbias untuk distribusi seragam dan eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bias perkalian: E_θ[θ̂] = k(n)·θ dengan k(n) tidak bergantung pada θ</li>
    <li>Koreksi X_(n) pada U(0, θ): penduga tak berbias θ̂_U = ((n+1)/n) X_(n)</li>
    <li>Koreksi 1/X̄ pada Eksponensial(λ): E[1/X̄] = nλ/(n−1) untuk n ≥ 2</li>
    <li>Kapan koreksi bias malah menaikkan MSE dibanding penduga aslinya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E_θ[θ̂] = k(n)θ dengan k(n) &gt; 0 bebas dari θ, maka penduga terkoreksi θ̂* = θ̂ / k(n) memenuhi E_θ[θ̂*] = θ. Pada Eksponensial dengan f(x; λ) = λe^(−λx), ∑Xᵢ ~ Gamma(n, λ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengoreksi bias perkalian: (1) turunkan sebaran eksak θ̂ (misalnya CDF statistik terurut X_(n) adalah (x/θ)ⁿ); (2) hitung E_θ[θ̂] dan faktorkan θ; (3) bagi θ̂ dengan konstanta pengali k(n); (4) verifikasi syarat domain n (misalnya n ≥ 2 pada 1/X̄ karena E[1/X₁] = ∞).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk U(0, θ) dengan n = 5 dan X_(5) = 10,0: MLE θ̂_MLE = X_(5) = 10,0 memiliki E[X_(5)] = (5/6)θ (bias −θ/6). Penduga tak berbias θ̂_U = (6/5)X_(5) = 12,0. Untuk Eksponensial(λ) dengan n = 6 dan x̄ = 4,0: λ̂_MLE = 0,25, sedangkan λ̂_U = (5/6)/4,0 = 0,2083. Latihan: hitung MSE dari θ̂_MLE dan θ̂_U pada U(0, θ) untuk n = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi bias asimtotik orde O(1/n) dengan metode bootstrap atau ekspansi Edgeworth.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: sebaran statistik terurut dan Gamma (rumpun 02). Terhubung ke efisiensi MSE pada Bab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan koreksi (n−1)/n pada λ̂_MLE = 1/X̄ saat n = 1, yang menghasilkan 0 dan gagal memanfaatkan fakta bahwa ekspektasi invers Eksponensial tidak berhingga pada n = 1.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>E. Keberadaan dan ketidakunikan penduga tak berbias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa beberapa parameter memiliki tak berhingga banyak penduga tak berbias, sementara sebagian fungsi parameter sama sekali tidak memiliki penduga tak berbias.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyaknya penduga tak berbias dari satu parameter (contoh X̄ vs median pada Normal)</li>
    <li>Contoh fungsi parameter tanpa penduga tak berbias: 1/p pada Binomial(n, p)</li>
    <li>Alasan mengapa tak berbias tidak cukup sendirian tanpa kriteria varians minimum</li>
    <li>Pengantar ketidakberpihakan lokal versus global pada Θ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga tak berbias θ̂ untuk g(θ) tidak ada bila tidak terdapat statistik T(X) yang memenuhi ∑_x T(x) P_θ(X=x) = g(θ) untuk semua θ ∈ Θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan ketidakadaan penduga tak berbias bagi g(p) = 1/p pada X ~ Binomial(n, p): (1) tulis E_p[T(X)] sebagai polinomial berderajat paling tinggi n dalam p; (2) perhatikan bahwa 1/p tidak terbatas saat p → 0⁺; (3) karena polinomial selalu terbatas pada [0, 1], tidak mungkin E_p[T(X)] = 1/p untuk semua p ∈ (0, 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal X ~ Binomial(10, p). Fungsi polinomial berderajat 10 selalu kontinu dan terbatas di p = 0, sedangkan g(p) = 1/p → +∞ saat p → 0⁺. Maka tidak ada T(X) yang tak berbias bagi 1/p. Namun, untuk g(p) = p(1−p), penduga tak berbiasnya ada, yaitu T(X) = X(n−X)/[n(n−1)] untuk n ≥ 2. Latihan: verifikasi E[T(X)] = p(1−p) untuk n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian ketakadaan penduga tak berbias untuk model nonparametrik umum.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2A. Memotivasi mengapa Bab 4 (Efisiensi) dan Bab 8 (UMVUE) diperlukan untuk memilih di antara banyak penduga tak berbias.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menduga peluang kebalikan 1/p dengan 1/p̂ tanpa menyadari nilai tersebut menjadi tak terdefinisi saat X = 0.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>F. Bias asimtotik dan peran dalam sampel besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ketidakberpihakan eksak dari ketidakberpihakan asimtotik serta menghitung laju hilangnya bias orde O(1/n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tak berbias asimtotik: lim_{n→∞} B_n(θ) = 0 untuk semua θ ∈ Θ</li>
    <li>Contoh klasik: varians MLE σ̂²_MLE = ((n−1)/n)S² memiliki bias −σ²/n → 0</li>
    <li>Keunggulan praktis penduga berbias kecil namun varians rendah pada n besar</li>
    <li>Perbandingan laju bias O(1/n) terhadap simpangan baku galat O(1/√n)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga θ̂ₙ disebut tak berbias asimtotik (asymptotically unbiased) bagi θ jika lim_{n→∞} E_θ[θ̂ₙ] = θ untuk setiap θ ∈ Θ. Laju konvergensi O(1/n) berarti |B_n(θ)| ≤ C(θ)/n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sifat sampel besar: (1) hitung E_θ[θ̂ₙ] sebagai fungsi eksplisit n; (2) ambil limit saat n → ∞; (3) bandingkan rasio |B_n(θ)| / SE(θ̂ₙ) untuk melihat apakah bias mendominasi galat acak saat n membesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ̂²_MLE dengan n = 100 dan σ² = 25, bias = −25/100 = −0,25, sedangkan simpangan baku S² sekitar σ²√(2/(n−1)) ≈ 25·0,1421 = 3,55. Rasio |bias|/SE ≈ 0,07 sangat kecil. Pada n = 5, bias = −5,0 dan SE ≈ 17,68 sehingga rasio meningkat menjadi 0,28. Latihan: hitung nilai n minimal agar |Bias(σ̂²_MLE)| ≤ 0,02 σ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teori asimtotik umum MLE (normalitas asimtotik dibahas ringkas pada Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2A dan 2D. Menghubungkan bias pada Bab 2 ke varians sampel di Bab 3 dan konsistensi di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan tak berbias asimtotik dengan konsistensi; penduga bisa tak berbias asimtotik tetapi tidak konsisten jika variansnya tidak menuju 0 (misal X₁).</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keberpihakan penduga varians</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara khusus mengapa pembagi n menghasilkan bias negatif sistematis pada penduga varians, membuktikan koreksi Bessel (n − 1), menganalisis bias simpangan baku sampel S, dan mengevaluasi kasus varians populasi diketahui versus tidak diketahui.</p>

  <details>
  <summary><h3>A. Penurunan aljabar bias pembagi n pada varians sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung bahwa S²_n = (1/n)∑(Xᵢ − X̄)² memiliki nilai harapan ((n−1)/n)σ² untuk setiap distribusi dengan varians hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas jumlah kuadrat: ∑(Xᵢ − μ)² = ∑(Xᵢ − X̄)² + n(X̄ − μ)²</li>
    <li>Ekspektasi E[∑(Xᵢ − μ)²] = nσ² dan E[n(X̄ − μ)²] = σ²</li>
    <li>Bukti E[S²_n] = ((n−1)/n)σ² tanpa asumsi kenormalan</li>
    <li>Interpretasi fisis: penggunaan X̄ menarik data mendekat ke pusat sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S²_n = (1/n)∑ᵢ₌₁ⁿ (Xᵢ − X̄)² adalah varians sampel ber-pembagi n (juga MLE untuk Normal), sedangkan σ² = Var(Xᵢ) adalah varians populasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pembuktian empat baris: (1) tambahkan dan kurangi X̄ di dalam kuadrat (Xᵢ − μ); (2) kembangkan kuadrat dan tunjukkan suku silang bernilai 0 karena ∑(Xᵢ − X̄) = 0; (3) ambil ekspektasi kedua ruas; (4) selesaikan E[∑(Xᵢ − X̄)²] = (n−1)σ², lalu bagi dengan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal populasi berisi {2, 4, 6} (μ = 4, σ² = 8/3 ≈ 2,6667) dan diambil n = 2 dengan pengembalian (9 pasangan sampel). Daftar S²_n menghasilkan rerata tepat 1,3333 = (1/2)σ². Sementara S² dengan pembagi n − 1 = 1 menghasilkan rerata 2,6667 = σ². Latihan: lakukan verifikasi serupa untuk n = 3 dari populasi {0, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator varians berbobot survei kompleks atau varians sisa regresi (n − p).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2A–2B. Menjelaskan dasar koreksi Bessel pada Subbab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pembuktian E[S²] = σ² hanya berlaku apabila populasi berdistribusi Normal (padahal hanya butuh i.i.d. dan σ² &lt; ∞).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Bessel dan derajat bebas n − 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan koreksi Bessel dengan pembagi n − 1 serta kaitan antara satu kendala linier ∑(Xᵢ − X̄) = 0 dan hilangnya satu derajat bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi S² = (1/(n−1))∑(Xᵢ − X̄)² sebagai penduga tak berbias bagi σ²</li>
    <li>Makna intuitif satu kendala linier ∑(Xᵢ − X̄) = 0</li>
    <li>Kasus khusus n = 1: pembagi n − 1 = 0 menyebabkan S² tidak terdefinisi</li>
    <li>Perluasan ke varians gabungan (pooled variance) dengan derajat bebas n₁ + n₂ − 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S² = [1/(n−1)]∑ᵢ₌₁ⁿ (Xᵢ − X̄)² berlaku untuk n ≥ 2. Derajat bebas (df) = n − 1 menyatakan jumlah deviasi bebas sebelum deviasi terakhir terkunci oleh syarat jumlah nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung varians tak berbias: (1) hitung X̄; (2) hitung setiap deviasi dᵢ = Xᵢ − X̄ dan periksa ∑dᵢ = 0; (3) kuadratkan dan jumlahkan seluruh dᵢ²; (4) bagi dengan n − 1 (bukan n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima hasil pengukuran diameter baut (mm): 10,0; 10,2; 9,8; 10,4; 9,6 (x̄ = 10,0 mm). Jumlah kuadrat deviasi ∑dᵢ² = 0 + 0,04 + 0,04 + 0,16 + 0,16 = 0,40 mm². Maka S²_n = 0,40/5 = 0,08 mm² dan S² = 0,40/4 = 0,10 mm² (25% lebih besar). Latihan: hitung varians tak berbias gabungan jika sampel kedua (n₂ = 4) memiliki ∑d₂² = 0,60 mm².</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan S² dalam uji t dan selang kepercayaan dibahas pada Buku 12–13 dan rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3A. Menjadi standar perhitungan di seluruh bab efisiensi dan latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi ∑(Xᵢ − X̄)² dengan n − 1 ketika μ sebenarnya diketahui (seharusnya dibagi n menggunakan ∑(Xᵢ − μ)²).</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>C. Kasus rerata populasi μ diketahui versus tidak diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi penduga varians S²_μ = (1/n)∑(Xᵢ − μ)² saat μ diketahui terhadap S² saat μ tidak diketahui pada populasi Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>S²_μ tak berbias bagi σ² dengan distribusi nS²_μ/σ² ~ χ²(n)</li>
    <li>Varians masing-masing: Var(S²_μ) = 2σ⁴/n dibanding Var(S²) = 2σ⁴/(n−1)</li>
    <li>Efisiensi relatif Var(S²_μ)/Var(S²) = (n−1)/n</li>
    <li>Kapan penghematan satu derajat bebas penting pada sampel sangat kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat μ diketahui, penduga varians adalah S²_μ = (1/n)∑ᵢ₌₁ⁿ (Xᵢ − μ)². Pada populasi Normal, (n−1)S²/σ² ~ χ²(n−1) dan nS²_μ/σ² ~ χ²(n), dengan Var(χ²(ν)) = 2ν.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua penduga pada N(μ, σ²): (1) pastikan keduanya tak bias bagi σ²; (2) gunakan Var(c·χ²(ν)) = 2c²ν untuk mendapatkan Var(S²_μ) = 2σ⁴/n dan Var(S²) = 2σ⁴/(n−1); (3) hitung rasio efisiensi relatif (n−1)/n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kalibrasi timbangan dengan μ = 0 diketahui dan n = 5 pembacaan: Var(S²_μ) = 2σ⁴/5 = 0,40σ⁴, sedangkan Var(S²) = 2σ⁴/4 = 0,50σ⁴. Mengetahui μ mengurangi varians penduga varians sebesar 20%. Pada n = 50, penghematannya hanya 1/50 = 2%. Latihan: hitung rasio varians kedua penduga pada n = 2 dan n = 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi varians Normal diperlukan untuk rumus eksak 2σ⁴/n; untuk sebaran nonnormal muncul faktor kurtosis.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: sifat distribusi khi-kuadrat (rumpun 02). Mendahului batas bawah Cramér–Rao pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan pembagi n − 1 dengan pusat μ (membagi dengan n − 1 ketika μ diketahui justru menghasilkan bias positif sebesar σ²/(n−1)).</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Keberpihakan simpangan baku sampel S dan faktor koreksi c₄</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bias negatif eksak simpangan baku sampel S = √S² pada sampel Normal serta menerapkan faktor koreksi c₄(n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti E[S] &lt; σ melalui ketaksamaan Jensen</li>
    <li>Rumus eksak faktor koreksi c₄(n) = √(2/(n−1)) · Γ(n/2) / Γ((n−1)/2)</li>
    <li>Penduga simpangan baku tak berbias σ̂_U = S / c₄(n) khusus populasi Normal</li>
    <li>Aproksimasi praktis c₄(n) ≈ 1 − 1/(4n − 3) untuk n sedang hingga besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sampel Normal, S/σ = √(χ²(n−1)/(n−1)) mengikuti sebaran khi ter-skala. Faktor c₄(n) = E[S]/σ bergantung hanya pada ukuran sampel n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengoreksi bias simpangan baku pada Normal: (1) hitung S = √S²; (2) tentukan c₄(n) dari tabel fungsi Gamma atau aproksimasi; (3) hitung σ̂_U = S / c₄(n); (4) perhatikan bahwa pada n kecil, pembagian oleh c₄(n) sedikit menaikkan varians sehingga MSE perlu dicek ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4, c₄(4) = √(2/3)·Γ(2)/Γ(1,5) = √(2/3)·1/(0,5√π) ≈ 0,9213. Bila diperoleh s = 9,21 mm, maka taksiran tak berbiasnya σ̂_U = 9,21/0,9213 = 10,00 mm (bias semula −7,87%). Pada n = 25, c₄(25) ≈ 0,9896 (bias tinggal sekitar −1,04%). Latihan: hitung aproksimasi c₄(10) memakai rumus 1 − 1/(4n − 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan c₄ pada peta kendali mutu industri dibahas pada rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2C (Jensen) dan Subbab 3B. Terkait langsung ke studi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap S tak berbias bagi σ hanya karena S² tak berbias bagi σ².</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>E. Bias dan MSE penduga varians S²_n vs S² vs S²_MSE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketiga pembagi varians (n−1, n, dan n+1) pada distribusi Normal berdasarkan kriteria bias, varians, dan MSE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>S² (pembagi n−1): tak berbias, Var = 2σ⁴/(n−1)</li>
    <li>S²_n (pembagi n, MLE): bias = −σ²/n, MSE = (2n−1)σ⁴/n²</li>
    <li>S²_MSE (pembagi n+1): meminimalkan MSE di kelas c·∑(Xᵢ − X̄)² pada Normal</li>
    <li>Bukti nilai optimum c* = 1/(n+1) dengan MSE minimum = 2σ⁴/(n+1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertimbangkan kelas penduga V_c = c·∑ᵢ₌₁ⁿ (Xᵢ − X̄)². Dengan Q = ∑(Xᵢ − X̄)²/σ² ~ χ²(n−1), berlaku E[Q] = n − 1 dan Var(Q) = 2(n−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari c* peminimum MSE: (1) tulis MSE(c) = σ⁴[Var(cQ) + (E[cQ] − 1)²] = σ⁴[2(n−1)c² + (c(n−1) − 1)²]; (2) turunkan terhadap c dan samakan dengan nol; (3) peroleh 4(n−1)c + 2(n−1)(c(n−1) − 1) = 0 ⇒ c* = 1/(n+1); (4) bandingkan MSE di n−1, n, dan n+1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil sampel Normal n = 5 dan σ² = 1 (σ⁴ = 1). Diperoleh: pembagi n−1 = 4 memberi Bias = 0, MSE = 2/4 = 0,5000; pembagi n = 5 memberi Bias = −0,20, MSE = 9/25 = 0,3600; pembagi n+1 = 6 memberi Bias = −1/3 ≈ −0,3333, MSE = 2/6 = 0,3333 (paling kecil!). Latihan: verifikasi perbandingan ketiga MSE tersebut pada n = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil c* = 1/(n+1) khusus untuk Normal (kurtosis 3); untuk sebaran nonnormal, pembagi optimum bergantung pada kurtosis κ.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3A–3C. Menjadi jembatan utama ke Bab 5 (Galat rata-rata kuadrat).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak penggunaan pembagi n atau n+1 secara mutlak dalam semua konteks tanpa memeriksa apakah kriteria optimasi yang dipakai adalah ketidakberpihakan atau MSE minimum.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Efisiensi penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perbandingan varians antar-penduga tak berbias melalui efisiensi relatif, informasi Fisher, ketaksamaan batas bawah Cramér–Rao (CRLB), dan kapan suatu penduga mencapai batas bawah efisiensi penuh.</p>

  <details>
  <summary><h3>A. Konsep efisiensi relatif antara dua penduga tak berbias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan efisiensi relatif eff(θ̂₁, θ̂₂) dan menggunakannya untuk memilih penduga dengan penyebaran terkecil di antara penduga tak berbias.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio efisiensi relatif RE(θ̂₁, θ̂₂) = Var_θ(θ̂₂) / Var_θ(θ̂₁)</li>
    <li>Interpretasi praktis: RE &gt; 1 berarti θ̂₁ lebih efisien daripada θ̂₂</li>
    <li>Kaitan RE dengan penghematan ukuran sampel efektif</li>
    <li>Kasus ketika RE bergantung pada nilai θ (bukan konstan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika θ̂₁ dan θ̂₂ keduanya tak berbias bagi θ, efisiensi relatif θ̂₁ terhadap θ̂₂ didefinisikan RE(θ̂₁, θ̂₂) = Var_θ(θ̂₂) / Var_θ(θ̂₁). Penduga θ̂₁ dikatakan lebih efisien bila RE ≥ 1 untuk semua θ ∈ Θ dan &gt; 1 untuk minimal satu θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembandingan: (1) pastikan keduanya tak berbias bagi θ; (2) turunkan rumus Var_θ(θ̂₁) dan Var_θ(θ̂₂) secara eksak; (3) bentuk rasio Var(θ̂₂)/Var(θ̂₁); (4) interpretasikan nilai rasio terhadap kebutuhan sampel n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N(μ, σ²), bandingkan rerata sampel X̄ (Var = σ²/n) dengan median sampel X̃ pada sampel besar (Var ≈ πσ²/(2n)). Efisiensi relatif X̃ terhadap X̄ adalah RE(X̃, X̄) = (σ²/n)/[πσ²/(2n)] = 2/π ≈ 0,6366. Artinya, 100 sampel dengan X̄ memberi presisi setara ≈ 157 sampel dengan X̃. Latihan: hitung RE(X̄, X̃) pada sebaran Laplace dengan Var(X) = 2b² dan Var(X̃) ≈ b²/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan untuk penduga berbias harus menggunakan MSE (dibahas di Bab 5), bukan varians saja.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2. Membuka pembahasan efisiensi mutlak melalui batas bawah Cramér–Rao.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan varians dua penduga padahal salah satu berbias (contoh klasik: membandingkan Var(X_(n)) dengan Var(2X̄) tanpa mengoreksi bias X_(n)).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Informasi Fisher untuk satu pengamatan dan sampel n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung informasi Fisher I(θ) menggunakan dua bentuk ekivalen (kuadrat skor dan negatif turunan kedua log-likelihood) serta memanfaatkan sifat aditivitasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi skor U(θ) = ∂/∂θ ln f(X; θ) dan sifat E_θ[U(θ)] = 0</li>
    <li>Dua rumus informasi Fisher: E[(∂/∂θ ln f)²] dan −E[∂²/∂θ² ln f]</li>
    <li>Sifat aditivitas sampel i.i.d.: I_n(θ) = n · I₁(θ)</li>
    <li>Makna intuitif: kelengkungan puncak log-likelihood tinggi berarti informasi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah syarat keteraturan (regularity conditions), informasi Fisher satu pengamatan adalah I₁(θ) = E_θ[(∂ ln f(X;θ)/∂θ)²] = −E_θ[∂² ln f(X;θ)/∂θ²]. Untuk sampel i.i.d. berukuran n, I_n(θ) = n I₁(θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara hitung sistematis: (1) tulis ln f(x; θ); (2) turunkan sekali terhadap θ untuk memperoleh skor; (3) turunkan sekali lagi terhadap θ; (4) kalikan dengan −1 lalu ambil ekspektasi terhadap f(x; θ); (5) kalikan n untuk sampel i.i.d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bernoulli(p): ln f(x; p) = x ln p + (1−x) ln(1−p). Turunan pertama x/p − (1−x)/(1−p), turunan kedua −x/p² − (1−x)/(1−p)². Dengan E[X] = p, didapat I₁(p) = p/p² + (1−p)/(1−p)² = 1/[p(1−p)]. Untuk sampel n, I_n(p) = n/[p(1−p)]. Latihan: hitung I_n(λ) untuk Poisson(λ) dan I_n(μ) untuk N(μ, σ²) dengan σ² diketahui.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks informasi Fisher multivariat secara mendalam (hanya disebut sebagai perluasan S2).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: turunan log-likelihood (Buku 10). Langsung dipakai dalam batas bawah Cramér–Rao pada Subbab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus informasi Fisher pada sebaran berdukungan bergantung parameter seperti Uniform(0, θ) tanpa memeriksa syarat keteraturan.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan batas bawah Cramér–Rao (CRLB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan dan menggunakan CRLB untuk menetapkan batas bawah varians bagi seluruh penduga tak berbias pada keluarga reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keteraturan Cramér–Rao (dukungan bebas dari θ, pertukaran integral dan turunan)</li>
    <li>Pernyataan CRLB: Var_θ(θ̂) ≥ 1 / I_n(θ) = 1 / [n I₁(θ)]</li>
    <li>Perluasan untuk fungsi parameter τ(θ): Var_θ(T) ≥ [τ'(θ)]² / I_n(θ)</li>
    <li>Cara membuktikan seorang penduga adalah yang terbaik bila variansnya menyentuh CRLB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika θ̂ adalah penduga tak berbias bagi τ(θ) pada model reguler, maka Var_θ(θ̂) ≥ [τ'(θ)]² / [n I₁(θ)]. Batas ini diturunkan dari ketaksamaan Cauchy–Schwarz antara θ̂ dan skor U_n(θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan CRLB untuk menguji efisiensi: (1) pastikan dukungan f(x; θ) tidak bergantung pada θ; (2) hitung I_n(θ) dan τ'(θ); (3) hitung batas CRLB = [τ'(θ)]²/I_n(θ); (4) hitung Var_θ(θ̂) dan bandingkan apakah sama dengan CRLB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sampel Poisson(λ), I_n(λ) = n/λ sehingga CRLB bagi λ adalah λ/n. Penduga X̄ tak bias dan memiliki Var(X̄) = λ/n = CRLB, sehingga X̄ mencapai batas bawah varians minimum. Untuk τ(λ) = e^(−λ) (peluang nol kejadian), τ'(λ) = −e^(−λ) sehingga CRLB = λe^(−2λ)/n. Latihan: hitung CRLB bagi σ² pada N(μ, σ²) saat μ diketahui.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus nonreguler seperti Uniform(0, θ) tidak memakai CRLB melainkan pendekatan statistik cukup lengkap (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4B. Menjadi standar tolok ukur efisiensi absolut pada Subbab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada penduga tak berbias bervarians minimum hanya karena tidak ada penduga yang mencapai CRLB (contoh: varians S² pada Normal tidak mencapai CRLB untuk τ(σ) namun tetap UMVUE).</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>D. Efisiensi absolut dan syarat pencapaian CRLB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur efisiensi absolut e(θ̂) = CRLB / Var_θ(θ̂) serta mengenali bentuk skor keluarga eksponensial yang menjamin pencapaian CRLB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efisiensi absolut e(θ̂) = [τ'(θ)]² / [I_n(θ) Var_θ(θ̂)] ∈ (0, 1]</li>
    <li>Syarat perlu dan cukup pencapaian CRLB: skor berbentuk a(θ)[T(X) − τ(θ)]</li>
    <li>Identifikasi keluarga eksponensial satu parameter</li>
    <li>Contoh penduga efisien penuh: X̄ pada Normal, Poisson, Bernoulli, dan Eksponensial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga tak berbias T disebut efisien (mencapai CRLB) jika e_θ(T) = 1 untuk seluruh θ ∈ Θ. Hal ini terjadi tepat saat ∂/∂θ ln L(θ; X) = a(θ)[T(X) − τ(θ)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pencapaian CRLB tanpa menghitung integral varians: (1) turunkan ln L(θ; X) terhadap θ; (2) coba faktorkan menjadi fungsi θ saja dikalikan [T(X) − τ(θ)]; (3) jika berhasil, maka T(X) tak berbias bagi τ(θ) dan pasti mencapai CRLB = |τ'(θ)| / |a(θ)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Eksponensial f(x; θ) = (1/θ)e^(−x/θ), ln L = −n ln θ − (∑Xᵢ)/θ. Skornya adalah ∂ ln L/∂θ = (n/θ²)[X̄ − θ]. Di sini a(θ) = n/θ² dan τ(θ) = θ, sehingga X̄ mencapai CRLB = θ²/n. Latihan: cek apakah p̂ = X/n pada Binomial(n, p) memiliki bentuk skor tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencapaian batas bawah untuk parameter vektor menggunakan matriks kovarians dibahas di statistika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4C. Terhubung erat ke statistik cukup dan UMVUE di Bab 7–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis a(θ) sebagai fungsi yang masih memuat data Xᵢ, yang membatalkan syarat pencapaian CRLB.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>E. Efisiensi asimtotik dan sifat optimal MLE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep efisiensi asimtotik (efisiensi relatif saat n → ∞) dan menunjukkan mengapa MLE umumnya optimal pada sampel besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi efisiensi asimtotik: lim_{n→∞} [n Var(θ̂ₙ)] = 1 / I₁(θ)</li>
    <li>Contoh pembanding: rerata sampel vs median sampel pada sampel besar Normal dan Laplace</li>
    <li>Kondisi keteraturan yang membuat √n(θ̂_MLE − θ) → N(0, 1/I₁(θ))</li>
    <li>Peran efisiensi asimtotik untuk membandingkan penduga non-CRLB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan penduga tak berbias asimtotik θ̂ₙ disebut efisien asimtotik jika lim_{n→∞} n Var_θ(θ̂ₙ) = 1/I₁(θ). Efisiensi relatif asimtotik ARE(θ̂₁, θ̂₂) = lim_{n→∞} [Var(θ̂₂)/Var(θ̂₁)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua penduga asimtotik: (1) turunkan varians asimtotik vᵢ(θ) dari √n(θ̂ᵢ − θ); (2) hitung batas CRLB satu pengamatan 1/I₁(θ); (3) hitung e_∞(θ̂ᵢ) = 1/[I₁(θ)vᵢ(θ)]; (4) tentukan ARE = v₂(θ)/v₁(θ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebaran Laplace f(x; θ) = ½ e^(−|x−θ|), informasi Fisher I₁(θ) = 1. Rerata sampel memiliki v(X̄) = Var(X) = 2 sehingga efisiensi asimtotiknya 1/(1·2) = 50%. Median sampel X̃ memiliki v(X̃) = 1/[4 f(θ)²] = 1/[4·(½)²] = 1, sehingga efisiensi asimtotiknya 100%. Latihan: hitung ARE(X̄, X̃) pada sebaran t dengan ν = 5 derajat bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian rigor konvergensi dalam distribusi tidak diulang di sini (mengacu ke teorema limit pusat di rumpun 02).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4A dan 4D. Memperkaya pemahaman perbandingan penduga pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penduga yang efisien asimtotik pasti paling kecil variansnya pada sampel sangat kecil (misal n = 5).</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>F. Batas efisiensi pada keluarga nonreguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa model berdukungan bergantung parameter seperti Uniform(0, θ) melanggar CRLB dan dapat melampaui laju O(1/n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelanggaran syarat pertukaran turunan dan integral saat batas bergantung pada θ</li>
    <li>Laju penurunan varians O(1/n²) pada X_(n) untuk U(0, θ)</li>
    <li>Perbandingan θ̂_U = ((n+1)/n)X_(n) melawan penduga metode momen 2X̄</li>
    <li>Pengajaran penting: CRLB bukan batas mutlak universal untuk semua distribusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada X₁,…,Xₙ ~ U(0, θ), dukungan [0, θ] bergantung pada θ. Penduga metode momen θ̂_MM = 2X̄ memiliki Var(θ̂_MM) = θ²/(3n), sedangkan θ̂_U = ((n+1)/n)X_(n) memiliki Var(θ̂_U) = θ²/[n(n+2)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan kedua penduga pada U(0, θ): (1) hitung Var(2X̄) = 4·(θ²/12)/n = θ²/(3n); (2) gunakan densitas Beta untuk X_(n)/θ sehingga Var(X_(n)) = nθ²/[(n+1)²(n+2)]; (3) kalikan dengan ((n+1)/n)²; (4) bentuk rasio Var(θ̂_MM)/Var(θ̂_U) = (n+2)/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 10 dan θ = 12 (θ² = 144): Var(2X̄) = 144/30 = 4,800; Var(θ̂_U) = 144/(10·12) = 1,200. Jadi θ̂_U 4,0 kali lebih efisien daripada metode momen! Untuk n = 100, rasio melonjak menjadi 102/3 = 34 kali. Latihan: hitung rasio efisiensi pada n = 1 dan n = 4 (mengapa pada n = 1 keduanya sama?).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas bawah Chapman–Robbins maupun Kiefer secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2D dan 4C. Menjelaskan perlunya teori kecukupan di Bab 7 dan Lehmann–Scheffé di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung I₁(θ) = −E[∂² ln(1/θ)/∂θ²] = −1/θ² pada U(0, θ), yang menghasilkan informasi Fisher negatif (tidak sah!).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Galat rata-rata kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan ketidakberpihakan dan efisiensi ke dalam metrik tunggal MSE (Mean Squared Error). Pembaca mempelajari dekomposisi Bias² + Var, kompromi bias–varians (bias–variance tradeoff), contoh penduga berbias yang mengalahkan penduga tak berbias, serta pembandingan kurva MSE lintas nilai θ.</p>

  <details>
  <summary><h3>A. Definisi MSE dan dekomposisi Bias² + Varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas fundamental MSE_θ(θ̂) = Var_θ(θ̂) + [B_θ(θ̂)]² dan menafsirkan kedua komponennya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MSE_θ(θ̂) = E_θ[(θ̂ − θ)²] sebagai harapan kerugian kuadratik</li>
    <li>Penurunan aljabar dengan menambahkan dan mengurangkan E_θ[θ̂]</li>
    <li>Kasus khusus: untuk penduga tak berbias, MSE sama persis dengan varians</li>
    <li>Akar MSE (RMSE) sebagai ukuran galat tipikal bersatuan sama dengan θ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MSE_θ(θ̂) = E_θ[(θ̂ − θ)²] = Var_θ(θ̂) + [Bias_θ(θ̂)]². Akar galat rata-rata kuadrat didefinisikan RMSE_θ(θ̂) = √MSE_θ(θ̂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan dekomposisi MSE: (1) hitung μ_T = E_θ[θ̂]; (2) hitung Bias = μ_T − θ lalu kuadratkan; (3) hitung Var_θ(θ̂) = E[(θ̂ − μ_T)²]; (4) jumlahkan Var + Bias²; (5) hitung RMSE = √MSE agar mudah dibandingkan dengan nilai parameter θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penduga proporsi p̃ = (X + 2)/(n + 4) pada Binomial(n, p) dengan n = 16 dan p = 0,5 memiliki E[p̃] = (8+2)/20 = 0,5 (bias = 0) dan Var(p̃) = 16·0,25/400 = 0,0100, sehingga MSE = 0,0100 (RMSE = 0,100). Pada p = 0,2, bias = (3,2+2)/20 − 0,2 = +0,06, Var = 16·0,16/400 = 0,0064, sehingga MSE = 0,0064 + 0,0036 = 0,0100. Latihan: hitung MSE p̃ pada p = 0,1 dan bandingkan dengan MSE p̂ = X/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Metrik kerugian selain kuadratik (seperti galat mutlak MAE) disinggung pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2 dan Bab 4. Menjadi tolok ukur utama seluruh Bab 5 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan Varians + Bias (tanpa mengkuadratkan Bias), sehingga satuan menjadi campur dan hasilnya bisa negatif.</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Kompromi bias–varians (bias–variance tradeoff)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana penduga penyusutan (shrinkage) sengaja menerima bias kecil guna memperoleh penurunan varians yang jauh lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas penduga penyusutan θ̂_c = c·θ̂ dengan 0 &lt; c &lt; 1</li>
    <li>Pengaruh c terhadap penurunan varians (faktor c²) dan munculnya bias ((c−1)θ)</li>
    <li>Kondisi matematis agar MSE(θ̂_c) &lt; MSE(θ̂)</li>
    <li>Interpretasi geometris titik minimum parabola MSE terhadap c</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk penduga tak berbias θ̂ dengan varians v(θ) = Var_θ(θ̂), penduga terskala θ̂_c = c·θ̂ mempunyai MSE(c) = c² v(θ) + (c−1)² θ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan faktor penyusutan optimum di suatu θ₀: (1) turunkan MSE(c) terhadap c: 2c·v(θ₀) + 2(c−1)θ₀² = 0; (2) peroleh c* = θ₀² / [θ₀² + v(θ₀)] &lt; 1; (3) perhatikan karena c* bergantung pada θ₀ yang tak diketahui, tidak ada satu c* seragam untuk semua θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal X̄ ~ N(μ, σ²/n) dengan σ²/n = 4. Jika nilai sebenarnya μ = 2, maka c* = 4/(4+4) = 0,5. Penduga 0,5X̄ memberi MSE(2) = 0,25(4) + (−1)² = 2,0, separuh dari MSE(X̄) = 4,0. Namun bila ternyata μ = 10, MSE(0,5X̄) = 1,0 + 25 = 26,0, jauh lebih buruk daripada MSE(X̄) = 4,0. Latihan: cari rentang μ yang membuat MSE(0,8X̄) &lt; MSE(X̄) saat σ²/n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ridge regression atau lasso multivariat (dibahas di rumpun 05).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A. Terhubung erat dengan perbandingan penduga di Bab 5C–5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim faktor penyusutan c* = 0,5 selalu menurunkan MSE di semua nilai μ tanpa memeriksa nilai θ yang jauh dari nol.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>C. Contoh klasik penduga berbias mengalahkan tak berbias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan MSE penduga berbias dan tak berbias pada distribusi Seragam U(0, θ) dan Binomial(n, p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>U(0, θ): membandingkan X_(n) (MLE, berbias), ((n+1)/n)X_(n) (tak berbias), dan ((n+2)/(n+1))X_(n) (MSE optimum)</li>
    <li>Binomial(n, p): membandingkan MLE p̂ = X/n dengan penduga minimax p̃ = (X + √n/2)/(n + √n)</li>
    <li>Bukti mengapa MSE(p̃) konstan di seluruh p ∈ [0, 1]</li>
    <li>Kapan p̂ tetap lebih baik (ekstrem p dekat 0 atau 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Binomial(n, p), penduga minimax berkerugian kuadratik adalah p̃ = (X + √n/2) / (n + √n) yang mempunyai MSE konstan sebesar 1 / [4(√n + 1)²] untuk setiap p ∈ [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan dua penduga pada p ∈ [0, 1]: (1) hitung kurva MSE₁(p) = p(1−p)/n; (2) hitung nilai konstan MSE₂ = 1/[4(√n+1)²]; (3) samakan kedua persamaan untuk memperoleh titik perpotongan p*; (4) nyatakan interval p di mana masing-masing menang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 16 (√n = 4): p̃ = (X + 2)/20 memiliki MSE konstan 1/[4·25] = 0,0100. Sementara p̂ = X/16 memiliki MSE(p) = p(1−p)/16 yang memuncak di 0,25/16 = 0,015625 (saat p = 0,5). Persamaan p(1−p) = 0,16 memberi p ≈ 0,20 dan p ≈ 0,80. Jadi p̃ unggul di tengah [0,20; 0,80], sedangkan p̂ unggul di tepi. Latihan: hitung MSE untuk X_(n) pada U(0, θ) dengan n = 4 dan bandingkan dengan ((n+1)/n)X_(n) serta ((n+2)/(n+1))X_(n).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan formal sifat minimax Bayes tidak dibahas di sini (rumpun 07).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A–5B dan 2D. Mengilustrasikan mengapa ketidakberpihakan bukan segalanya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p̃ = (X + √n/2)/(n + √n) pasti mengalahkan p̂ pada estimasi cacat langka (p = 0,01), padahal di tepi p̂ justru jauh lebih rendah MSE-nya.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>D. Kurva MSE dan analisis dominasi antar-penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar dan membaca kurva MSE_θ(θ̂) sebagai fungsi parameter θ untuk menentukan dominasi mutlak, titik silang, dan ketiadaan pemenang tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dominasi MSE: θ̂₁ mendominasi θ̂₂ bila MSE(θ̂₁) ≤ MSE(θ̂₂) untuk semua θ dan ketat pada satu θ</li>
    <li>Konsep penduga tak terterima (inadmissible estimator) dan contoh praktisnya</li>
    <li>Membaca titik potong (crossover) dua kurva MSE</li>
    <li>Hubungan efisiensi MSE terhadap nilai batas risiko terburuk (sup MSE)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga θ̂₂ dikatakan tidak terterima (inadmissible) berdasarkan MSE apabila terdapat penduga θ̂₁ sedemikian sehingga MSE_θ(θ̂₁) ≤ MSE_θ(θ̂₂) untuk semua θ ∈ Θ dengan ketaksamaan ketat pada setidaknya satu θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi grafis/tabel kurva MSE: (1) pilih 5–7 titik representatif di Θ (termasuk batas ekstrem); (2) hitung MSE masing-masing penduga pada setiap titik; (3) periksa apakah satu kolom selalu ≤ kolom lainnya; (4) catat nilai maksimum sup_θ MSE_θ sebagai ukuran risiko terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N(μ, 9) dengan n = 9 (Var(X̄) = 1), bandingkan X̄ dengan penduga terpangkas θ̂_+ = max(X̄, 0) apabila diketahui secara fisik μ ≥ 0 (misal berat atau waktu). Untuk setiap μ ≥ 0, memotong nilai negatif selalu memperdekat hasil ke μ, sehingga MSE(θ̂_+) &lt; MSE(X̄) di seluruh μ ≥ 0! Maka X̄ menjadi inadmissible di bawah kendala μ ≥ 0. Latihan: buat tabel MSE untuk p̂ = X/n dan p̃ = (X+1)/(n+2) pada n = 10 di p ∈ {0,0; 0,1; 0,3; 0,5}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema admissibility Stein–James untuk dimensi p ≥ 3.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A–5C. Digunakan kembali dalam Bab 10 (Membandingkan beberapa penduga) dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutuskan pemenang mutlak hanya dengan menghitung satu nilai rata-rata MSE tanpa memeriksa apakah salah satu penduga meledak pada sebagian rentang θ.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>E. MSE relatif dan interpretasi sampel besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi MSE relatif dan memeriksa kondisi agar kontribusi bias² cepat menyusut dibandingkan varians saat n bertambah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio MSE relatif: MSE(θ̂₂) / MSE(θ̂₁)</li>
    <li>Perilaku asimtotik: jika Bias = O(1/n) dan Var = O(1/n), maka Bias² = O(1/n²) ≪ Var</li>
    <li>Kapan bias justru tetap mendominasi pada sampel besar (bias konstan O(1))</li>
    <li>Contoh kesalahan pengukuran sistematis alat ukur yang tidak hilang meski n → ∞</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Bias_n(θ) = c₁/n dan Var_n(θ) = c₂/n, maka porsi bias² dalam MSE adalah (c₁²/n²)/(c₂/n + c₁²/n²) = c₁²/(nc₂ + c₁²) → 0 saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi skalabilitas sampel: (1) tuliskan laju n untuk Bias dan Var secara terpisah; (2) hitung persentase kontribusi Bias² terhadap MSE pada n = 10, 50, dan 500; (3) jika Bias = O(1) konstan (misalnya galat kalibrasi alat), nyatakan bahwa menambah sampel tidak akan membuat RMSE → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua sumber galat untuk σ̂²_MLE (bias −σ²/n) dengan n = 10, 50, 200. Rasio Bias²/MSE adalah (1/n²)/[(2n−1)/n²] = 1/(2n−1): pada n = 10 sebesar 5,26%, pada n = 50 turun ke 1,01%, dan pada n = 200 tinggal 0,25%. Bandingkan dengan timbangan yang selalu meleset +0,5 g (Bias² = 0,25 tetap meski n = 10.000). Latihan: tentukan n sehingga porsi Bias² pada p̃ = (X+1)/(n+2) di p = 0,2 kurang dari 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah bias nonsampling dan ralat desain kuesioner dibahas pada rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2F dan 5A. Menghubungkan MSE dengan konsistensi kuadrat rata-rata pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah ukuran sampel n otomatis memperbaiki hasil pengukuran alat yang tidak terkalibrasi (padahal bias konstan tidak pernah mengecil).</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>F. Hubungan MSE dengan konsistensi dalam rata-rata kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa lim_{n→∞} MSE_θ(θ̂ₙ) = 0 adalah syarat cukup bagi konsistensi lemah sekaligus ekuivalen dengan Bias → 0 dan Varians → 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti implikasi: MSE_n → 0 ⇔ Bias_n → 0 dan Var_n → 0</li>
    <li>Bukti melalui ketaksamaan Markov: P(|θ̂ₙ − θ| ≥ ε) ≤ MSE_n(θ) / ε²</li>
    <li>Mengapa syarat MSE → 0 bersifat cukup tetapi tidak perlu untuk konsistensi lemah</li>
    <li>Ringkasan strategi praktis membuktikan konsistensi di soal ujian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan θ̂ₙ disebut konsisten dalam rata-rata kuadrat (mean-square consistent) jika lim_{n→∞} E_θ[(θ̂ₙ − θ)²] = 0. Berdasarkan ketaksamaan Markov, kondisi ini mengimplikasikan θ̂ₙ →^P θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji cepat: (1) hitung E_θ[θ̂ₙ] dan periksa limitnya sama dengan θ; (2) hitung Var_θ(θ̂ₙ) dan periksa limitnya sama dengan 0; (3) simpulkan MSE_n → 0 dan otomatis θ̂ₙ konsisten lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk penduga varians S²_n = (1/n)∑(Xᵢ − X̄)² pada Normal: Bias_n = −σ²/n → 0 dan Var_n = 2(n−1)σ⁴/n² → 0. Karena kedua syarat terpenuhi, MSE_n → 0 sehingga S²_n konsisten dalam rata-rata kuadrat (dan konsisten lemah). Latihan: gunakan ketaksamaan Markov untuk membatasi P(|X̄ − μ| ≥ 0,5) saat σ = 2 dan n = 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian konsistensi kuat (hampir pasti) hanya diperkenalkan singkat di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5A. Menjadi jembatan langsung ke Bab 6 (Konsistensi penduga).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suatu penduga yang konsisten lemah pasti memiliki MSE → 0 (contoh tandingan: penduga bernilai n dengan peluang 1/n dan θ dengan peluang 1−1/n).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Konsistensi penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku jangka panjang penduga saat ukuran sampel n bertambah menuju tak hingga. Topik mencakup definisi konsistensi lemah (konvergensi dalam peluang), syarat cukup Bias/Varians, hukum bilangan besar, sifat pemetaan kontinu (Slutsky/CMT), dan contoh penduga tak konsisten.</p>

  <details>
  <summary><h3>A. Definisi formal konsistensi lemah dan makna peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan konsistensi lemah θ̂ₙ →^P θ menggunakan batas toleransi ε dan menafsirkannya untuk data berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi formal: untuk setiap ε &gt; 0, lim_{n→∞} P_θ(|θ̂ₙ − θ| ≥ ε) = 0</li>
    <li>Perbedaan jelas antara konsistensi (sifat n → ∞) dan ketidakberpihakan (sifat n tetap)</li>
    <li>Pengenalan singkat konsistensi kuat (almost sure convergence) tanpa bukti teori ukur</li>
    <li>Ilustrasi numerik penyusutan peluang galat di luar pita ±ε</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan penduga θ̂ₙ disebut konsisten (lemah) bagi θ apabila untuk setiap ε &gt; 0 dan setiap θ ∈ Θ berlaku lim_{n→∞} P_θ(|θ̂ₙ − θ| &lt; ε) = 1. Ditulis θ̂ₙ →^P θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa konsistensi langsung dari definisi: (1) tetapkan toleransi sembarang ε &gt; 0; (2) nyatakan kejadian {|θ̂ₙ − θ| ≥ ε} secara eksplisit; (3) hitung peluang eksak atau batas atasnya (misalnya dengan Chebyshev); (4) buktikan limitnya 0 saat n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk U(0, θ) dan θ̂ₙ = X_(n): untuk sembarang 0 &lt; ε &lt; θ, P(|X_(n) − θ| ≥ ε) = P(X_(n) ≤ θ − ε) = (1 − ε/θ)ⁿ → 0 saat n → ∞. Jadi X_(n) konsisten meski berbias! Jika θ = 10 dan ε = 0,5, peluang meleset turun dari 0,95¹⁰ = 0,5987 (n = 10) menjadi 0,95¹⁰⁰ = 0,0059 (n = 100). Latihan: tentukan n minimal agar P(|X_(n) − 10| ≥ 0,5) ≤ 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian konsistensi kuat melalui lema Borel–Cantelli merupakan materi teori probabilitas lanjut S2.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: konvergensi dalam peluang (rumpun 02) dan Subbab 5F. Menjadi dasar Subbab 6B–6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penduga berbias tidak mungkin konsisten (kontra-contoh: X_(n) pada Uniform dan S²_n pada Normal sama-sama konsisten).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Syarat cukup Chebyshev dan peran hukum bilangan besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan Chebyshev dan Hukum Bilangan Besar Lemah (WLLN) untuk membuktikan konsistensi penduga rerata dan momen sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan Chebyshev: P(|θ̂ₙ − θ| ≥ ε) ≤ E[(θ̂ₙ − θ)²] / ε²</li>
    <li>WLLN Khinchin: X̄ₙ →^P μ hanya mensyaratkan E[|X|] &lt; ∞</li>
    <li>Konsistensi momen sampel ke-k: M_k = (1/n)∑Xᵢᵏ →^P E[Xᵏ]</li>
    <li>Perbandingan ketajaman batas Chebyshev terhadap batas Normal eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E_θ[θ̂ₙ] → θ dan Var_θ(θ̂ₙ) → 0, maka θ̂ₙ konsisten bagi θ. Menurut WLLN, jika X₁,…,Xₙ i.i.d. dengan E[X₁] = μ hingga, maka X̄ₙ →^P μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pembuktian standar: (1) jika θ̂ₙ berbentuk rata-rata sampel (1/n)∑g(Xᵢ), periksa E[|g(Xᵢ)|] &lt; ∞ lalu terapkan WLLN; (2) jika tidak, hitung Bias dan Varians lalu tunjukkan keduanya → 0 saat n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebaran Bernoulli(p), Var(p̂ₙ) = p(1−p)/n ≤ 1/(4n). Menurut Chebyshev, P(|p̂ₙ − p| ≥ 0,05) ≤ 1/[4n(0,0025)] = 100/n. Agar batas ≤ 0,05, diperlukan n ≥ 2.000 (sementara dengan pendekatan Normal z₀,₀₂₅ = 1,96 hanya butuh n ≈ 385). Latihan: buktikan konsistensi momen sampel kedua M₂ = (1/n)∑Xᵢ² bagi E[X²] jika E[X⁴] &lt; ∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum bilangan besar kuat (SLLN) hanya disinggung sebagai pembanding definisi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6A. Mempercepat pembuktian pada Bab 6C dan latihan terkait.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas Chebyshev sebagai perkiraan peluang eksak, padahal Chebyshev bersifat sangat konservatif (longgar).</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>C. Teorema pemetaan kontinu dan aljabar konsistensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan konsistensi fungsi penduga (seperti S, 1/X̄, atau rasio dua momen) memakai Teorema Pemetaan Kontinu (CMT) dan sifat aljabar konvergensi peluang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat aljabar: jika Aₙ →^P a dan Bₙ →^P b, maka Aₙ+Bₙ →^P a+b dan AₙBₙ →^P ab</li>
    <li>Sifat rasio: Aₙ/Bₙ →^P a/b dengan syarat b ≠ 0</li>
    <li>Pemetaan kontinu: jika g kontinu di θ, maka g(θ̂ₙ) →^P g(θ)</li>
    <li>Aplikasi: konsistensi koefisien variasi S/X̄ dan penduga MLE berbentuk fungsi momen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Pemetaan Kontinu (CMT): bila θ̂ₙ →^P θ dan fungsi g: ℝ → ℝ kontinu di titik θ, maka g(θ̂ₙ) →^P g(θ). Hal ini berlaku meski E[g(θ̂ₙ)] mungkin tidak ada atau berbias.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan konsistensi g(θ̂₁,…,θ̂ₖ): (1) buktikan konsistensi tiap komponen θ̂ⱼ →^P θⱼ; (2) periksa titik kontinu fungsi g pada vektor parameter (θ₁,…,θₖ) (misalnya penyebut ≠ 0); (3) terapkan CMT dan tarik kesimpulan konsistensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel Poisson(λ) dengan λ &gt; 0, X̄ₙ →^P λ. Karena g(u) = e^(−u) kontinu di seluruh ℝ, maka e^(−X̄ₙ) →^P e^(−λ) (penduga konsisten untuk P(X=0)). Begitu pula karena S²ₙ →^P σ² dan √u kontinu di σ² &gt; 0, maka Sₙ →^P σ meskipun Sₙ berbias. Latihan: buktikan konsistensi koefisien variasi sampel Sₙ/X̄ₙ saat μ ≠ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan versi matriks multivariat penuh dari teorema Slutsky.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6B. Sangat berguna untuk memvalidasi penduga metode momen dan rasio di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan pemetaan kontinu pada rasio Aₙ/Bₙ ketika nilai batas penyebut b = 0.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Contoh penduga tak konsisten dan penyebab kegagalannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi contoh nyata penduga yang gagal konsisten (varians tidak nol, bias tetap, atau ekor sebaran terlalu berat).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penduga tetap tak berbias namun tak konsisten: θ̂ₙ = X₁</li>
    <li>Penduga yang variansnya tak mengecil: rerata dari 10 sampel pertama saja</li>
    <li>Kegagalan WLLN pada sebaran Cauchy: X̄ₙ berdistribusi sama persis dengan X₁</li>
    <li>Bias konstan yang bertahan saat n → ∞: (X̄ + 2) sebagai penduga μ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi gagal jika ada ε₀ &gt; 0 sedemikian sehingga P_θ(|θ̂ₙ − θ| ≥ ε₀) tidak konvergen ke 0 saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnosa penyebab ketakkonsistenan: (1) cek apakah penduga mengabaikan sebagian besar data saat n membesar; (2) cek apakah ada pergeseran konstan (bias O(1)); (3) cek apakah distribusi populasi memiliki rata-rata tak terdefinisi (seperti Cauchy).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X₁,…,Xₙ i.i.d. Cauchy(θ, 1), maka fungsi karakteristik φ_{X̄ₙ}(t) = [φ_X(t/n)]ⁿ = [e^(iθt/n − |t|/n)]ⁿ = e^(iθt − |t|). Artinya X̄ₙ ~ Cauchy(θ, 1) tidak pernah menyempit berapapun besarnya n! Untuk ε = 1, P(|X̄ₙ − θ| ≥ 1) = 0,50 selalu tetap untuk n = 10 maupun n = 1.000.000. Latihan: periksa apakah median sampel X̃ₙ konsisten bagi θ pada Cauchy(θ, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori ekor berat (heavy-tailed) dan stable distributions berada di luar cakupan pengantar S1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6A–6B. Menegaskan pentingnya memeriksa kondisi momen sebelum memakai rerata sampel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan X̄ₙ selalu berkumpul ke pusat simetri distribusi Cauchy hanya dengan menambah ukuran sampel dari 100 ke 10.000.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>E. Laju konsistensi dan perbandingan O_P(1/√n) vs O_P(1/n)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan seberapa cepat beberapa penduga konsisten berkumpul menuju θ (laju standar n^(−1/2) vs super-konsisten n^(−1)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna laju galat: galat tipikal X̄ₙ − μ berukuran O_P(n^(−1/2))</li>
    <li>Konsekuensi praktis: untuk memotong galat separuh, sampel perlu dikalikan 4</li>
    <li>Laju super-konsisten O_P(n^(−1)) pada X_(n) untuk distribusi U(0, θ)</li>
    <li>Implikasi biaya pencuplikan pada perencanaan studi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga dikatakan ber-laju n^(−α) bila n^α(θ̂ₙ − θ) konvergen ke sebaran non-degenerat. Nilai umum α = 1/2 (model reguler), sedangkan α = 1 pada beberapa batas dukungan (super-konsisten).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor pengali sampel untuk memangkas galat oleh faktor k: (1) jika α = 1/2, ukuran sampel baru n' = k² · n; (2) jika α = 1, ukuran sampel baru n' = k · n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N(μ, 100), n = 100 memberi SE(X̄) = 1,0. Untuk memangkas SE menjadi 0,25 (k = 4), dibutuhkan n' = 16·100 = 1.600 sampel. Sebaliknya pada U(0, 10), RMSE(θ̂_U) ≈ 10/n: pada n = 100 galat ≈ 0,10, dan untuk memangkas galat menjadi 0,025 (k = 4) hanya dibutuhkan n' = 400 sampel. Latihan: berapa kali lipat sampel diperlukan agar margin galat proporsi berkurang 60%?</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep super-konsistensi dalam kointegrasi deret waktu dibahas di rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6A–6D. Menghubungkan konsistensi dengan keekonomian desain sampel di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan ukuran sampel n akan selalu memotong galat pendugaan menjadi tepat separuhnya (pada model reguler hanya memotong faktor 1/√2 ≈ 0,707).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kecukupan penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konsep reduksi data melalui statistik cukup (sufficient statistic). Fokus utamanya ialah definisi sebaran bersyarat bebas parameter, Teorema Faktorisasi Fisher–Neyman, statistik cukup minimal, kelengkapan (completeness), dan keluarga eksponensial.</p>

  <details>
  <summary><h3>A. Definisi intuitif dan formal statistik cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan makna reduksi data tanpa kehilangan informasi serta membuktikan kecukupan dari definisi sebaran bersyarat P_θ(X = x | T(X) = t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna intuitif: setelah mengetahui T(X), data mentah X tidak memuat informasi tambahan tentang θ</li>
    <li>Definisi formal: f(x | T(X) = t; θ) tidak bergantung pada θ</li>
    <li>Contoh langsung pada Bernoulli(p): T(X) = ∑Xᵢ cukup bagi p</li>
    <li>Perbedaan statistik cukup (konsep sebaran) dan penduga (fungsi penaksir)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik T(X) disebut cukup (sufficient) bagi parameter θ apabila distribusi bersyarat sampel X yang diberikan T(X) = t tidak bergantung pada nilai θ untuk setiap nilai t yang mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti langsung dari definisi (kasus diskrit): (1) tulis pembilang P_θ(X = x, T(X) = t); (2) tulis penyebut P_θ(T(X) = t); (3) bagi keduanya; (4) verifikasi bahwa seluruh suku θ saling meniadakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sampel i.i.d. X₁,…,Xₙ ~ Bernoulli(p) dengan T = ∑Xᵢ: P(X=x | T=t) = [p^t (1−p)^(n−t)] / [C(n,t) p^t (1−p)^(n−t)] = 1/C(n,t). Tidak ada huruf p tersisa, sehingga urutan 0 dan 1 tidak memberi informasi ekstra selain jumlah sukses t. Latihan: gunakan definisi langsung untuk membuktikan T = X₁ + X₂ cukup bagi λ pada dua sampel i.i.d. Poisson(λ).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk kasus kontinu bersyarat yang melibatkan diferensial Jacobian, lebih praktis menggunakan Teorema Faktorisasi (Subbab 7B).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: peluang bersyarat (rumpun 02). Membuka jalan bagi faktorisasi Fisher–Neyman dan Teorema Rao–Blackwell.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya satu statistik yang boleh cukup; setiap transformasi satu-ke-satu dari T (misal 2T + 5 atau X̄ = T/n) juga tetap cukup.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Faktorisasi Fisher–Neyman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi statistik cukup secara cepat pada sebaran diskrit maupun kontinu dengan memfaktorkan fungsi likelihood bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema: f(x; θ) = g(T(x); θ) · h(x)</li>
    <li>Pentingnya memasukkan fungsi indikator dukungan I(x; θ) ke dalam faktor g</li>
    <li>Penerapan pada Normal (μ tak diketahui, σ diketahui), Eksponensial, dan Poisson</li>
    <li>Penerapan pada keluarga nonreguler U(0, θ): T(X) = X_(n)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Faktorisasi Fisher–Neyman: T(X) cukup bagi θ jika dan hanya jika terdapat fungsi nonnegatif g(t; θ) dan h(x) (h bebas dari θ) sehingga fungsi densitas/peluang bersama dapat ditulis f(x; θ) = g(T(x); θ) · h(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemfaktoran: (1) tulis likelihood bersama L(θ; x) = ∏ᵢ₌₁ⁿ f(xᵢ; θ) beserta indikator domainnya; (2) kumpulkan semua suku yang memuat interaksi antara x dan θ ke dalam g(T(x); θ); (3) kumpulkan sisa suku yang murni memuat x ke dalam h(x); (4) baca T(x) dari g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X₁,…,Xₙ ~ U(0, θ): f(x; θ) = θ^(−n) ∏ I(0 &lt; xᵢ &lt; θ) = [θ^(−n) I(x_(n) &lt; θ)] · [I(x_(1) &gt; 0)]. Di sini h(x) = I(x_(1) &gt; 0) dan g(x_(n); θ) = θ^(−n) I(x_(n) &lt; θ), maka T(X) = X_(n) cukup bagi θ. Latihan: faktorkan likelihood Normal N(μ, σ²) saat kedua parameter (μ, σ²) tidak diketahui untuk menemukan statistik cukup bersama (∑Xᵢ, ∑Xᵢ²).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap teorema untuk ukuran kontinu umum (dominasi Radon–Nikodym) berada di tingkat S2.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7A. Metode utama mengidentifikasi statistik cukup pada seluruh sisa buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan indikator batas x_(n) &lt; θ saat memfaktorkan U(0, θ), sehingga salah menyimpulkan h(x) mengambil seluruh indikator dan tidak ada statistik cukup.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>C. Statistik cukup bersama untuk parameter ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan vektor statistik cukup bersama T(X) = (T₁, T₂) bagi model berparameter ganda seperti Normal dan Gamma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cukup bersama (jointly sufficient) bagi vektor θ = (θ₁,…,θₖ)</li>
    <li>Contoh klasik N(μ, σ²): (∑Xᵢ, ∑Xᵢ²) ekivalen satu-ke-satu dengan (X̄, S²)</li>
    <li>Contoh U(θ₁, θ₂): pasangan ekstrem (X_(1), X_(n))</li>
    <li>Transformasi satu-ke-satu tidak mengubah kecukupan bersama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor T(X) = (T₁(X),…,Tₘ(X)) cukup bersama bagi vektor parameter θ jika f(x; θ) = g(T₁(x),…,Tₘ(x); θ) · h(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan faktorisasi pada θ = (θ₁, θ₂): (1) tulis log-likelihood atau likelihood bersama; (2) identifikasi seluruh ringkasan data yang berpasangan dengan θ₁, θ₂, atau fungsinya; (3) bentuk vektor T(X); (4) ubah ke bentuk yang paling mudah dipakai (misal (X̄, S²)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N(μ, σ²) dengan kedua parameter tidak diketahui, ∑(xᵢ − μ)² = (n−1)s² + n(x̄ − μ)². Oleh sebab itu likelihood bersama hanya bergantung pada data melalui (x̄, s²), sehingga (X̄, S²) cukup bersama bagi (μ, σ²). Untuk n = 50 data mentah, cukup menyimpan dua angka (x̄, s²) tanpa perlu menyimpan seluruh 50 pengamatan. Latihan: temukan statistik cukup bersama bagi (α, β) pada sebaran Gamma(α, β).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik cukup terpisahkan untuk inferensi parameter pengganggu (profile/conditional likelihood).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7B. Menghubungkan parameter ganda ke tabel sifat penduga Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap S² sendirian cukup bagi σ² ketika μ tidak diketahui (faktanya (X̄, S²) harus bersama-sama).</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Statistik cukup minimal dan rasio likelihood</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria rasio likelihood Lehmann–Scheffé untuk mencari reduksi data paling ringkas yang masih cukup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi statistik cukup minimal: fungsi dari setiap statistik cukup lainnya</li>
    <li>Kriteria Lehmann–Scheffé: f(x; θ)/f(y; θ) bebas dari θ ⇔ T(x) = T(y)</li>
    <li>Statistik terurut X_(•) sebagai statistik cukup minimal pada Cauchy(θ, 1)</li>
    <li>Kapan statistik cukup minimal memiliki dimensi lebih besar dari dimensi parameter θ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T(X) cukup minimal bila: (1) T(X) cukup; dan (2) untuk setiap statistik cukup S(X) lainnya, terdapat fungsi ψ sehingga T(X) = ψ(S(X)). Kriteria praktis: f(x; θ)/f(y; θ) bebas θ ⇔ T(x) = T(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) pilih dua vektor sampel sembarang x dan y; (2) hitung rasio likelihood f(x; θ)/f(y; θ); (3) cari syarat perlu dan cukup pada x dan y agar rasio tidak memuat θ; (4) ekspresikan syarat itu dalam kesamaan T(x) = T(y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N(μ, σ₀²), rasio f(x; μ)/f(y; μ) sebanding dengan exp[μ∑(xᵢ − yᵢ)/σ₀²]. Rasio bebas dari μ jika dan hanya jika ∑xᵢ = ∑yᵢ (atau x̄ = ȳ). Jadi X̄ cukup minimal. Sebaliknya pada Cauchy(θ, 1), rasio ∏[1+(yᵢ−θ)²]/∏[1+(xᵢ−θ)²] bebas θ hanya bila himpunan nilai {xᵢ} sama dengan {yᵢ}, sehingga statistik terurut (X_(1),…,X_(n)) adalah cukup minimal. Latihan: gunakan kriteria rasio untuk menunjukkan (X_(1), X_(n)) cukup minimal bagi U(θ, θ + 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep statistik pendukung (ancillary) hanya disinggung pada Subbab 7E–7F.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7B–7C. Digunakan untuk memahami mengapa tidak ada satu angka ringkasan tunggal untuk Cauchy.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi statistik cukup minimal selalu sama dengan jumlah parameter (kontra-contoh: Cauchy 1 parameter butuh n statistik terurut, dan U(θ, θ+1) 1 parameter butuh 2 statistik ekstrem).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>E. Keluarga eksponensial dan kelengkapan (completeness)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk keluarga eksponensial ber-rank penuh dan memahami konsep kelengkapan statistik cukup sebagai syarat teorema Lehmann–Scheffé.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kanonik keluarga eksponensial: f(x; θ) = h(x) c(θ) exp(∑ wⱼ(θ) tⱼ(x))</li>
    <li>Definisi kelengkapan: E_θ[g(T)] = 0 untuk semua θ ∈ Θ ⇒ P_θ(g(T) = 0) = 1</li>
    <li>Aturan praktis: statistik cukup alami keluarga eksponensial ber-rank penuh bersifat lengkap</li>
    <li>Contoh statistik cukup tetapi tidak lengkap: (X_(1), X_(n)) pada U(θ, θ + 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik T disebut lengkap (complete) bagi keluarga {P_θ: θ ∈ Θ} apabila untuk setiap fungsi g terukur berlaku: [E_θ[g(T)] = 0 ∀θ ∈ Θ] ⇒ [P_θ(g(T) = 0) = 1 ∀θ ∈ Θ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelengkapan cepat: (1) tulis ulang densitas ke bentuk keluarga eksponensial; (2) periksa apakah himpunan parameter alami (w₁(θ),…,wₖ(θ)) memuat himpunan terbuka k-dimensi; (3) jika ya, maka T = (∑t₁(Xᵢ),…,∑tₖ(Xᵢ)) cukup lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N(μ, 1), ∑Xᵢ lengkap karena ruang parameter μ ∈ ℝ berisi selang terbuka. Sebaliknya pada U(θ, θ + 1), pasangan T = (X_(1), X_(n)) cukup minimal tetapi tidak lengkap karena fungsi tak nol g(T) = X_(n) − X_(1) − (n−1)/(n+1) memiliki E_θ[g(T)] = 0 untuk setiap θ ∈ ℝ. Latihan: tuliskan sebaran Gamma(α, β) dalam bentuk keluarga eksponensial dan baca statistik cukup lengkapnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti keunikan transformasi Laplace untuk kelengkapan keluarga eksponensial tidak dibahas di tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7B–7D. Menjadi prasyarat langsung Teorema Lehmann–Scheffé di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap statistik cukup minimal otomatis bersifat lengkap (padahal (X_(1), X_(n)) pada U(θ, θ+1) adalah kontra-contohnya).</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>F. Nilai praktis reduksi data dalam penyimpanan dan komputasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan penghematan memori dan stabilitas numerik yang diperoleh dari penyimpanan statistik cukup pada pemrosesan data besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringkasan n = 1.000.000 data Bernoulli ke 1 bilangan sukses ∑Xᵢ</li>
    <li>Pembaruan daring (online update) statistik cukup saat data baru datang</li>
    <li>Keterbatasan statistik cukup bila asumsi model keliru (kehilangan bukti penyimpangan)</li>
    <li>Pentingnya menyimpan data mentah untuk diagnostik model dan uji asumsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembaruan inkremental: bila T⁽¹⁾ = ∑ᵢ₌₁ᵐ Xᵢ dan T⁽²⁾ = ∑ᵢ₌ₘ₊₁ⁿ Xᵢ, maka statistik cukup gabungan adalah T = T⁽¹⁾ + T⁽²⁾.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam alur kerja praktis: (1) gunakan statistik cukup untuk mempercepat perhitungan penduga dan pembaruan bertahap; (2) tetap simpan atau audit sampel mentah jika pemeriksaan normalitas, pencilan, atau autokorelasi masih dibutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem sensor suhu dengan 10.000 titik data per jam yang dimodelkan Normal, statistik cukup bersama hanya memerlukan 3 angka (n, ∑Xᵢ, ∑Xᵢ²). Namun apabila sensor mendadak mengalami lompatan offset di menit ke-45, ketiga angka tersebut gagal membedakan distribusi multimodal dari sebaran lebar biasa. Latihan: rumuskan rumus pembaruan daring untuk (n, X̄, S²) saat 1 pengamatan baru Xₙ₊₁ masuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek arsitektur basis data streaming berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7B–7C. Melengkapi sisi terapan kecukupan sebelum menuju teori optimalitas Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang data mentah hanya karena statistik cukup sudah dihitung, lalu tidak lagi bisa memvalidasi apakah asumsi model (i.i.d. atau Normal) masih terpenuhi.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penduga terbaik tak berbias</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan puncak teori pendugaan titik klasik pada sampel berhingga: penduga tak berbias bervarians minimum seragam (UMVUE), Teorema Rao–Blackwell sebagai mesin perbaikan penduga, Teorema Lehmann–Scheffé sebagai penjamin keunikan dan optimalitas, serta contoh penerapan lintas distribusi klasik.</p>

  <details>
  <summary><h3>A. Konsep UMVUE (penduga tak berbias bervarians minimum seragam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan UMVUE dan membedakan optimalitas seragam di seluruh ruang parameter Θ dari keunggulan lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi UMVUE: E_θ[T*] = τ(θ) dan Var_θ(T*) ≤ Var_θ(T) untuk semua θ ∈ Θ dan semua T tak berbias</li>
    <li>Keunikan UMVUE: jika dua UMVUE ada, keduanya sama dengan peluang 1</li>
    <li>Hubungan UMVUE terhadap CRLB: setiap pencapai CRLB pasti UMVUE, tetapi kebalikannya tidak selalu benar</li>
    <li>Peran praktis UMVUE sebagai tolok ukur kinerja penduga tak berbias</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga tak berbias T* bagi τ(θ) adalah UMVUE (Uniformly Minimum Variance Unbiased Estimator) jika untuk setiap penduga tak berbias T lainnya berlaku Var_θ(T*) ≤ Var_θ(T) bagi semua θ ∈ Θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi klaim UMVUE melalui tiga jalur sah: (1) tunjukkan Var(T*) = CRLB (Subbab 4C); (2) tunjukkan T* fungsi dari statistik cukup lengkap (Lehmann–Scheffé, Subbab 8C); (3) gunakan sifat kovarians nol terhadap seluruh penduga tak berbias bagi nol (Subbab 8E).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel Normal N(μ, σ²) dengan kedua parameter tak diketahui, X̄ adalah UMVUE bagi μ (mencapai CRLB = σ²/n) dan S² adalah UMVUE bagi σ² meski Var(S²) = 2σ⁴/(n−1) lebih besar dari batas CRLB 2σ⁴/n. Latihan: buktikan secara singkat menggunakan sifat korelasi mengapa jika T₁ dan T₂ keduanya UMVUE maka Var(T₁ − T₂) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian teori ruang Hilbert L² penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4 dan Bab 7. Menjadi fondasi bagi Subbab 8B–8F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak S² sebagai UMVUE bagi σ² hanya karena variansnya tidak menyentuh CRLB 2σ⁴/n.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Rao–Blackwell dan perbaikan melalui ekspektasi bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan proses Rao–Blackwellization E[T | S] untuk menurunkan varians setiap penduga tak berbias kasar T menggunakan statistik cukup S.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Teorema Rao–Blackwell: T* = E[T | S] tak berbias dan Var(T*) ≤ Var(T)</li>
    <li>Bukti ringkas berbasis hukum ekspektasi berulang dan hukum varians total</li>
    <li>Alasan mengapa E[T | S] sah sebagai statistik (tidak memuat θ karena S cukup)</li>
    <li>Contoh nyata perbaikan indikator kasar I(X₁ = 0) pada Poisson(λ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika T tak berbias bagi τ(θ) dan S statistik cukup bagi θ, maka penduga ter-Rao–Blackwellisasi adalah T* = φ(S) = E[T | S]. Menurut hukum varians total, Var(T) = Var(E[T|S]) + E[Var(T|S)] ≥ Var(T*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Rao–Blackwell: (1) mulai dari penduga tak berbias sederhana T (boleh hanya bergantung pada X₁); (2) temukan statistik cukup S; (3) hitung ekspektasi bersyarat E[T | S = s]; (4) pastikan ekspresi hasil hanya bergantung pada s dan n, lalu periksa penurunan varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Poisson(λ), kita ingin menduga τ(λ) = P(X = 0) = e^(−λ). Mulai dari penduga kasar T = I(X₁ = 0) (tak berbias, Var = e^(−λ)(1−e^(−λ))) dan S = ∑Xᵢ (cukup). Karena X₁ | S = s ~ Binomial(s, 1/n), maka T* = E[I(X₁=0) | S=s] = P(X₁=0 | S=s) = (1 − 1/n)^S. Untuk n = 5 dan S = 2, taksirannya (0,8)² = 0,64. Latihan: lakukan Rao–Blackwellisasi pada T = I(X₁ = 1) untuk Bernoulli(p) terhadap S = ∑Xᵢ.</p>

  <h4>Batas Cakupan</h4>
  <p>Rao–Blackwell tidak menjamin T* sudah UMVUE kecuali S juga bersifat lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: hukum varians total (rumpun 02) dan Bab 7B. Menghasilkan jembatan langsung ke Lehmann–Scheffé di Subbab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E[T | S] tanpa memastikan S adalah statistik cukup, sehingga hasil perhitungan masih memuat parameter θ yang tidak diketahui.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Lehmann–Scheffé</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan kecukupan dan kelengkapan untuk memperoleh UMVUE secara langsung serta menjamin keunikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Teorema Lehmann–Scheffé: jika S cukup lengkap dan T* = φ(S) tak berbias bagi τ(θ), maka T* adalah UMVUE unik</li>
    <li>Dua jalur konstruksi: menebak fungsi φ(S) langsung atau Rao–Blackwellisasi E[T | S]</li>
    <li>Kekuatan utama: tetap berlaku pada model nonreguler seperti U(0, θ)</li>
    <li>Daftar singkat UMVUE klasik: Normal, Poisson, Binomial, Eksponensial, dan Uniform</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Lehmann–Scheffé: misal S statistik cukup lengkap bagi θ. Bila φ(S) adalah fungsi dari S yang tak berbias bagi τ(θ), maka φ(S) adalah satu-satunya UMVUE bagi τ(θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pembuktian UMVUE empat langkah: (1) identifikasi statistik cukup S melalui faktorisasi; (2) pastikan S lengkap (umumnya keluarga eksponensial ber-rank penuh); (3) temukan atau bentuk φ(S) yang tak berbias bagi τ(θ); (4) simpulkan φ(S) adalah UMVUE unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X₁,…,Xₙ ~ U(0, θ), X_(n) cukup lengkap (meski nonreguler). Karena E[((n+1)/n)X_(n)] = θ, menurut Lehmann–Scheffé penduga θ̂_U = ((n+1)/n)X_(n) adalah UMVUE unik bagi θ dengan varians θ²/[n(n+2)]. Pada Poisson(λ), S = ∑Xᵢ cukup lengkap sehingga T* = (1−1/n)^S adalah UMVUE unik bagi e^(−λ). Latihan: temukan UMVUE bagi τ(p) = p² pada Binomial(n, p) (n ≥ 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan UMVUE untuk fungsi parameter yang tidak memiliki penduga tak berbias (seperti 1/p pada Binomial).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7E dan Subbab 8B. Inti utama Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim hasil Rao–Blackwell selalu UMVUE padahal statistik cukup yang digunakan (seperti (X_(1), X_(n)) pada U(θ, θ+1)) belum tentu lengkap.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi UMVUE pada fungsi parameter khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan UMVUE bagi parameter nonlinear yang sering muncul dalam praktik (peluang ekor, reliabilitas sistem, dan varians Poisson/Bernoulli).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>UMVUE bagi peluang P(X &gt; c) pada N(μ, σ²₀) memakai 1 − Φ((c−X̄)/(σ₀√(1−1/n))) = Φ((X̄−c)/(σ₀√(1−1/n)))</li>
    <li>UMVUE bagi reliabilitas Eksponensial R(t) = e^(−λt)</li>
    <li>UMVUE bagi p(1−p) pada Bernoulli(p): n/(n−1) · p̂(1−p̂)</li>
    <li>Perbandingan hasil UMVUE dengan penduga plug-in MLE</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel Eksponensial dengan rata-rata 1/λ dan S = ∑Xᵢ, UMVUE bagi reliabilitas R(t) = e^(−λt) adalah (1 − t/S)^(n−1) untuk S &gt; t, dan 0 untuk S ≤ t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi melalui Rao–Blackwell: (1) definisikan indikator T = I(X₁ &gt; t) sehingga E[T] = R(t); (2) gunakan S = ∑Xᵢ yang cukup lengkap; (3) turunkan P(X₁ &gt; t | S = s) dari sebaran Beta/rasio Gamma; (4) bandingkan secara numerik dengan MLE plug-in e^(−nt/s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 5 komponen mesin Eksponensial dengan total waktu hidup S = ∑Xᵢ = 500 jam dan target operasi t = 50 jam: MLE plug-in memberi R̂_MLE = e^(−5·50/500) = e^(−0,5) = 0,6065. UMVUE memberi R̂_U = (1 − 50/500)⁴ = 0,9⁴ = 0,6561. Latihan: hitung UMVUE bagi p(1−p) untuk n = 10 dan ∑Xᵢ = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi UMVUE untuk kuantil nonparametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8B–8C. Terkait langsung ke soal cerita Bab 15 dan kajian cacat produk Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penduga UMVUE selalu menghasilkan nilai di dalam rentang parameter yang logis (contoh: untuk Poisson λ̂ = (1−1/n)^S selalu valid, tetapi pada UMVUE fungsi tertentu bisa terjadi nilai batas 0 saat t ≥ S).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>E. Karakterisasi UMVUE melalui penduga tak berbias nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami karakterisasi Lehmann–Scheffé berbasis kovarians nol Cov_θ(T*, U) = 0 untuk setiap penduga tak berbias nol U.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi penduga tak berbias bagi nol (unbiased estimator of zero): E_θ[U] = 0 ∀θ</li>
    <li>Teorema: T* adalah UMVUE ⇔ Cov_θ(T*, U) = 0 untuk setiap U bervarians hingga dengan E_θ[U] = 0</li>
    <li>Uji penyangkalan: cukup temukan satu U sehingga Cov(T, U) ≠ 0 untuk membuktikan T bukan UMVUE</li>
    <li>Kaitan intuitif dengan proyeksi ortogonal pada ruang peubah acak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misal T* tak berbias dengan Var_θ(T*) &lt; ∞. T* adalah UMVUE jika dan hanya jika E_θ[T* · U] = 0 untuk setiap statistik U dengan E_θ[U] = 0 dan Var_θ(U) &lt; ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan T bukan UMVUE: (1) bangun statistik U dengan E[U] = 0 (misal U = X₁ − X₂); (2) bentuk T_c = T + cU; (3) periksa Cov(T, U): jika tidak nol, selalu ada c yang menghasilkan Var(T_c) &lt; Var(T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal pada N(μ, 1) seseorang mengusulkan T = 0,8X₁ + 0,2X₂ sebagai penduga tak berbias μ. Ambil U = X₁ − X₂ (jelas E[U] = 0). Diperoleh Cov(T, U) = 0,8(1) − 0,2(1) = +0,6 ≠ 0. Memilih c = −Cov(T,U)/Var(U) = −0,6/2 = −0,3 menurunkan varians dari 0,68 ke 0,68 − 0,36/2 = 0,50 (yaitu X̄!). Latihan: verifikasi bahwa Cov(X̄, X₁ − X₂) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan teori ortogonalitas ruang Hilbert formal tidak dituntut pada tingkat pengantar S1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8A dan 8C. Memperkuat pemahaman mengapa tidak ada perbaikan linier lagi terhadap UMVUE.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jika Cov(T, U) = 0 untuk satu U tertentu saja, maka T otomatis UMVUE (syaratnya harus nol untuk SEMUA U yang tak berbias nol).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>F. Keterbatasan praktis UMVUE dibanding penduga berbias atau tahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan contoh ketika UMVUE memiliki kelemahan serius (MSE lebih tinggi, nilai tak masuk akal, atau rapuh terhadap pencilan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh UMVUE dengan nilai di luar domain parameter: (−1)^X pada Poisson untuk e^(−2λ)</li>
    <li>Contoh MSE lebih besar: S² (UMVUE) vs S²_MSE (pembagi n+1) pada Normal</li>
    <li>Kerapuhan X̄ (UMVUE Normal) terhadap satu pencilan ekstrem</li>
    <li>Prinsip bijak: UMVUE sangat bernilai sebagai acuan, namun bukan selalu pilihan akhir terbaik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Poisson(λ), UMVUE bagi τ(λ) = e^(−2λ) adalah T* = (−1)^S dengan S = ∑Xᵢ (jika diambil dari n=1, yaitu (−1)^X₁), yang bernilai −1 saat S ganjil meski peluang e^(−2λ) selalu positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kewajaran UMVUE: (1) periksa apakah rentang nilai T* berada di dalam ruang parameter τ(Θ); (2) bandingkan MSE(T*) dengan penduga berbias sederhana; (3) periksa sensitivitas T* terhadap satu titik data ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal X ~ Poisson(λ) dengan n = 1 dan teramati x = 3. UMVUE bagi e^(−2λ) adalah (−1)³ = −1, sebuah taksiran peluang negatif yang mustahil! Bahkan bila S = ∑Xᵢ = 3 dari n = 5, UMVUE bagi e^(−2λ) = (1 − 2/n)^S = (0,6)³ = 0,216 masih masuk akal, namun untuk n = 1 hasil tetap −1. Latihan: hitung nilai UMVUE (1 − 2/n)^S jika n = 2 dan S = 3; mengapa hasilnya tidak valid?</p>

  <h4>Batas Cakupan</h4>
  <p>Penduga berbatas Bayes atau minimax alternatif berada di rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8C–8E dan Bab 5. Menjadi jembatan ideal menuju Bab 9 (Ketidakkekaran penduga).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus UMVUE secara membabi buta dalam perangkat lunak produksi tanpa memverifikasi kemungkinan hasil negatif pada sampel kecil.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ketidakkekaran penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sensitivitas penduga terhadap pencilan (outlier) dan penyimpangan asumsi distribusi. Topik mencakup titik hancur (breakdown point), fungsi pengaruh kualitatif, perbandingan rerata terhadap median dan rerata terpangkas (trimmed mean), serta penduga skala tahan (MAD dan IQR).</p>

  <details>
  <summary><h3>A. Kerapuhan rerata sampel dan konsep titik hancur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa satu pencilan ekstrem dapat merusak rerata sampel dan mendefinisikan titik hancur (breakdown point) sampel berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian titik hancur (breakdown point) ε* sebagai proporsi data rusak terkecil yang membuat penduga tak terbatas</li>
    <li>Perhitungan ε*(X̄) = 1/n → 0 saat n → ∞</li>
    <li>Perhitungan ε*(X̃) = ⌊(n+1)/2⌋/n ≈ 50%</li>
    <li>Mengapa varians dan simpangan baku S juga memiliki titik hancur 1/n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik hancur sampel berhingga ε*_n(T) adalah fraksi minimum pengamatan m/n yang bila diubah ke nilai ekstrem sembarang dapat membuat |T(x') − T(x)| menjadi tak terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dampak satu pencilan x_max: (1) geser satu data xₙ sebesar +Δ; (2) perhatikan perubahan X̄ sebesar +Δ/n (tidak terbatas saat Δ → ∞); (3) perhatikan perubahan median yang terbatas selama Δ tidak menggeser lebih dari separuh data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal 5 waktu tunggu layanan (menit): 4, 5, 6, 7, 8 (X̄ = 6,0; X̃ = 6,0). Satu kesalahan pencatatan mengubah 8 menjadi 80: X̄ melompat ke 20,4 (+240%), sedangkan median tetap 6,0 (0%). Untuk n = 5, titik hancur X̄ adalah 1/5 = 20%, sedangkan median 3/5 = 60% (mengubah 2 data terbesar tetap tak menghancurkan median). Latihan: hitung perubahan X̄ dan X̃ jika 2 data terbesar dari {4,5,6,7,8} diubah menjadi 100 dan 200.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep titik hancur asimtotik pada regresi tahan (LTS/MM-estimator) dibahas di rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1 dan Bab 8F. Menjadi pembuka sifat ketahanan di Bab 9B–9E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran sampel besar (n = 1.000) membuat rerata sampel kebal terhadap satu kesalahan entri yang besarnya ekstrem (misal salah ketik nol tambahan).</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>B. Median sampel dan kompromi efisiensi–ketahanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi median sampel terhadap rerata pada distribusi Normal, t berekor tebal, dan Laplace.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians asimtotik median: 1 / [4 n f(m)²]</li>
    <li>Kinerja pada Normal: efisiensi 2/π ≈ 63,7% (rugi efisiensi 36,3%)</li>
    <li>Kinerja pada Laplace: efisiensi 200% (median 2× lebih efisien dari rerata)</li>
    <li>Pengenalan sebaran terkontaminasi Normal (1−ε)N(μ, σ²) + εN(μ, k²σ²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel n i.i.d. dari densitas kontinu f dengan median m dan f(m) &gt; 0, varians asimtotik median sampel adalah Var(X̃) ≈ 1 / [4 n f(m)²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan X̄ dan X̃ pada model terkontaminasi: (1) hitung Var(X) = σ²[(1−ε) + εk²]; (2) bandingkan dengan Var(X̃) yang hampir tidak naik untuk ε kecil; (3) tentukan titik balik saat X̃ mengalahkan X̄.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada campuran 95% N(0, 1) dan 5% N(0, 100) (ε = 0,05, k = 10): Var(X) = 0,95(1) + 0,05(100) = 5,95 sehingga n Var(X̄) = 5,95. Nilai densitas di pusat f(0) = 0,95(0,3989) + 0,05(0,0399) = 0,3810, sehingga n Var(X̃) ≈ 1/[4(0,3810)²] = 1,722. Median 3,45× lebih efisien meski hanya 5% data yang terkontaminasi! Latihan: hitung ulang rasio efisiensi saat kontaminasi hanya 1% (ε = 0,01, k = 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus densitas eksak statistik terurut tengah untuk n kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4E dan 9A. Memotivasi jalan tengah berupa rerata terpangkas pada Subbab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghindari median pada data lapangan yang mengandung pencilan hanya karena 'pada distribusi Normal efisiensinya 63,7%'.</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>C. Rerata terpangkas (trimmed mean) sebagai jalan tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung α-trimmed mean dan menunjukkan keseimbangan optimalnya antara efisiensi tinggi pada data Normal dan ketahanan terhadap pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi α-trimmed mean: buang k = ⌊αn⌋ data terkecil dan k terbesar, lalu rata-ratakan sisanya</li>
    <li>Titik hancur ε* = α (misalnya α = 10% memiliki titik hancur 10%)</li>
    <li>Efisiensi asimtotik pada Normal: 10%-trimmed mean mempertahankan ≈ 94% efisiensi X̄</li>
    <li>Perbedaan trimmed mean (dibuang) vs Winsorized mean (diganti ke ambang persentil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rerata terpangkas α (0 &lt; α &lt; 0,5) adalah X̄_α = [1/(n−2k)] ∑ᵢ₌ₖ₊₁ⁿ⁻ᵏ X_(i), dengan k = ⌊αn⌋. Bila α = 0 pulih menjadi X̄, dan bila α → 0,5 mendekati median X̃.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung manual: (1) urutkan seluruh data X_(1) ≤ … ≤ X_(n); (2) hitung k = ⌊αn⌋; (3) buang k nilai paling kiri dan k nilai paling kanan; (4) hitung rata-rata dari n − 2k nilai tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 10 data waktu respons (ms): 12, 14, 15, 15, 16, 17, 18, 19, 20, 154. Dengan α = 10% (k = 1), buang 12 dan 154 sehingga tersisa 8 nilai dengan jumlah 134 dan X̄_0,10 = 134/8 = 16,75 ms. Bandingkan dengan X̄ = 30,0 ms (rusak oleh 154) dan median X̃ = 16,5 ms. Latihan: hitung 10%-Winsorized mean dari data yang sama (ganti 12→14 dan 154→20).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan galat baku Winsorized untuk uji t Yuen dibahas di rumpun 04 dan 07.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9A–9B. Memberikan pilihan praktis utama pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas data secara asimetris (hanya membuang ekor atas) lalu menganggap hasilnya masih tak berbias bagi parameter pusat sebaran simetris.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>D. Penduga skala tahan: MAD dan IQR ternormalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Median Absolute Deviation (MAD) dan Interquartile Range (IQR) yang diskalakan agar konsisten bagi simpangan baku σ pada distribusi Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MAD = median(|Xᵢ − X̃|) dan faktor skala Normal 1,4826</li>
    <li>Definisi IQR = Q₃ − Q₁ dan faktor skala Normal 1/1,349 ≈ 0,7413</li>
    <li>Perbandingan titik hancur: S (1/n), IQR (25%), dan MAD (50%)</li>
    <li>Mengapa pencocokan skala dibutuhkan agar konsisten di bawah N(μ, σ²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada N(μ, σ²), Q₃ − Q₁ = 2·Φ⁻¹(0,75)σ ≈ 1,3490σ sehingga σ̂_IQR = IQR / 1,3490. Untuk MAD, E/median(|Z|) = Φ⁻¹(0,75) ≈ 0,6745 sehingga σ̂_MAD = 1,4826 · MAD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung σ̂_MAD: (1) hitung median sampel X̃; (2) hitung semua deviasi mutlak dᵢ = |Xᵢ − X̃|; (3) cari median dari daftar dᵢ sebagai MAD; (4) kalikan 1,4826 untuk mendapatkan taksiran konsisten bagi σ bila data Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data {12, 14, 15, 15, 16, 17, 18, 19, 20, 154}: simpangan baku biasa S = 43,63 ms (rusak oleh pencilan). Median X̃ = 16,5 ms. Deviasi mutlak terurut: {0,5; 0,5; 1,5; 1,5; 1,5; 2,5; 2,5; 3,5; 4,5; 137,5}, sehingga MAD = (1,5 + 2,5)/2 = 2,0 ms dan σ̂_MAD = 1,4826 × 2,0 = 2,97 ms. Latihan: hitung σ̂_IQR dari data yang sama jika Q₁ = 15 dan Q₃ = 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penduga skala Qₙ dan Sₙ dari Rousseeuw &amp; Croux.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9A dan Bab 3. Menjadi pasangan lokasi–skala tahan pada analisis data.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai MAD mentah tanpa dikali 1,4826 lalu langsung membandingkannya dengan simpangan baku S.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>E. Kapan memilih penduga tahan vs penduga klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan panduan diagnostik untuk memilih antara (X̄, S) dan (X̄_α/X̃, MAD) berdasarkan ukuran sampel, tujuan analisis, dan sifat ekor data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penduga klasik tepat saat: data bersih/terverifikasi Normal dan tujuan inferensi menghendaki efisiensi maksimum</li>
    <li>Penduga tahan tepat saat: terdapat risiko kontaminasi, salah entri, atau ekor berat (t/Cauchy)</li>
    <li>Selalu bandingkan keduanya sebagai uji sensitivitas (robustness check)</li>
    <li>Peringatan: pencilan nyata (misal transaksi penipuan) tidak selalu boleh diabaikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria selisih diagnostik praktis: jika |X̄ − X̃| / σ̂_MAD terlalu besar (misal &gt; 0,5 pada sampel moderat), periksa potensi kemencengan atau pencilan sebelum memakai X̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan protokol tiga langkah: (1) hitung pasangan klasik (X̄, S) dan pasangan tahan (X̃ atau X̄_0,10, σ̂_MAD); (2) periksa plot kotak atau histogram untuk memastikan sumber penyimpangan; (3) jika keduanya sangat dekat, laporkan klasik; jika jauh, laporkan penyebab dan tampilkan keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei gaji karyawan (n = 25), 24 karyawan bergaji Rp5–10 juta dan 1 direktur bergaji Rp120 juta. X̄ ≈ Rp11,8 juta menyesatkan untuk menggambarkan gaji tipikal, sedangkan X̃ ≈ Rp7,5 juta lebih representatif. Namun bila departemen keuangan ingin menghitung total anggaran gaji tahunan, total harus memakai 25 × X̄, bukan 25 × X̃. Latihan: jelaskan kapan total penjualan harian harus memakai X̄ dibanding X̃.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol imputasi atau penghapusan pencilan otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9A–9D. Menutup bagian teoretis Bab 1–9 dan mengantarkan sintesis perbandingan di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus atau memangkas setiap pencilan secara otomatis pada kasus bisnis (seperti klaim asuransi besar) padahal justru nilai ekstrem itulah penggerak risiko finansial utama.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan beberapa penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh kriteria kualitas (bias, varians, MSE, konsistensi, kecukupan, dan ketahanan) untuk membandingkan tiga atau lebih penduga kandidat sekaligus pada model distribusi yang sama, termasuk evaluasi simulasi Monte Carlo dasar.</p>

  <details>
  <summary><h3>A. Matriks pembanding multi-kriteria antar-penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks keputusan terstruktur untuk mengevaluasi beberapa penduga sekaligus pada satu parameter sasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib matriks: rumus θ̂, Bias, Var, MSE, konsistensi, kecukupan, dan titik hancur</li>
    <li>Memisahkan sifat sampel berhingga (n tetap) dari sifat asimtotik (n → ∞)</li>
    <li>Pengelompokan penduga tak berbias versus berbias</li>
    <li>Menghindari pemilihan berdasar satu kolom favorit saja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks evaluasi membandingkan kandidat {θ̂₁,…,θ̂ₖ} pada model F yang sama dengan parameter θ ∈ Θ menggunakan baris metrik (B_n(θ), Var_n(θ), MSE_n(θ), laju konsistensi, ε*_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) tetapkan satu model dan satu parameter sasaran secara eksplisit; (2) isi rumus eksak (atau asimtotik dengan label jelas) untuk tiap kandidat; (3) tandai penduga yang terdominasi ketat (inadmissible); (4) pilih pemenang sesuai konteks risiko dan ukuran sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk parameter θ pada U(0, θ) dengan n = 8, bandingkan 2X̄ (Bias 0, Var θ²/24, MSE 0,0417θ²), X_(8) (Bias −θ/9, Var 8θ²/810 = 0,0099θ², MSE 0,0222θ²), (9/8)X_(8) (Bias 0, Var θ²/80 = 0,0125θ², MSE 0,0125θ²), dan (10/9)X_(8) (Bias −θ/81, Var 0,01219θ², MSE = θ²/81 ≈ 0,01235θ²). Pemenang MSE ialah (10/9)X_(8), sedangkan pemenang tak berbias ialah (9/8)X_(8). Latihan: lengkapi baris matriks untuk median sampel 2X̃ pada n = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik agregasi skor berbobot subyektif tanpa dasar fungsi kerugian.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1–9. Menjadi acuan penyusunan tabel ringkas pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai eksak untuk satu penduga dan aproksimasi asimtotik untuk penduga lain pada n = 5 tanpa memberi tanda perbandingan yang jelas.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan tiga penduga lokasi: X̄, median, dan midrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kinerja X̄, X̃, dan M = (X_(1)+X_(n))/2 lintas empat bentuk ekor distribusi: Seragam, Normal, Laplace, dan Cauchy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekor terbatas (Seragam): midrange M paling efisien (laju O(1/n²))</li>
    <li>Ekor Gaussian (Normal): X̄ paling efisien (UMVUE dan CRLB)</li>
    <li>Ekor sedang-tebal (Laplace): median X̃ paling efisien (ARE = 2 terhadap X̄)</li>
    <li>Ekor sangat tebal (Cauchy): hanya median yang konsisten dan bermakna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi lokasi sangat ditentukan oleh perilaku ekor densitas f(x): kurtotik ringan (ekor terpotong) menguntungkan ekstrem, sedangkan ekor berat menguntungkan statistik tengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur uji pemilihan penduga lokasi: (1) periksa apakah dukungan terbatas [a, b]; (2) jika tak terbatas, periksa kurtosis/ekor melalui plot Q-Q atau uji normalitas; (3) pilih M untuk Seragam, X̄ untuk Normal bersih, X̃/X̄_α untuk ekor tebal atau data terkontaminasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 20: pada U(θ−1, θ+1), Var(M) = 2/(21·22) = 0,00433, Var(X̄) = 1/60 = 0,01667, Var(X̃) ≈ 1/20 = 0,0500 (M 3,85× lebih efisien dari X̄). Pada N(θ, 1), Var(X̄) = 0,0500, Var(X̃) ≈ 0,0785, Var(M) ≈ π²/(24 ln 20) ≈ 0,137 (pendekatan ekstrem). Latihan: hitung rasio efisiensi X̃ terhadap X̄ pada Laplace(θ, 1) untuk n = 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis adaptif pemilih penduga otomatis dari data (adaptive L-estimators) berada di luar cakupan S1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4A, 4E, dan 9B. Contoh klasik yang paling sering diuji dalam pendugaan parameter.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rerata sampel selalu menang pada setiap distribusi simetris tanpa memeriksa ketebalan ekor.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan penduga parameter λ pada Poisson dan Eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan X̄, S², dan −ln(p̂₀) pada Poisson(λ) serta X̄, 1/X̄, dan −X̃/ln 2 pada Eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poisson(λ): E[X] = Var(X) = λ sehingga X̄ maupun S² sama-sama tak berbias bagi λ</li>
    <li>Keunggulan mutlak X̄ atas S² pada Poisson (X̄ mencapai CRLB = λ/n)</li>
    <li>Penduga nol-kejadian λ̂₀ = −ln(N₀/n) hanya berguna pada λ kecil–sedang</li>
    <li>Eksponensial(μ): X̄ (UMVUE) vs median/ln 2 (tahan terhadap sensor/pencilan kanan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Poisson(λ), N₀ adalah banyak pengamatan bernilai 0 dengan E[N₀/n] = e^(−λ). Pada Eksponensial dengan rerata μ = 1/λ, median populasi adalah m = μ ln 2 sehingga μ̂_med = X̃ / ln 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan kandidat pada Poisson: (1) hitung Var(X̄) = λ/n; (2) bandingkan dengan Var(S²) ≈ λ/n + 2λ²/(n−1); (3) hitung efisiensi relatif Var(X̄)/Var(S²) = 1 / [1 + 2λn/(n−1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel Poisson dengan λ = 2 dan n = 20: Var(X̄) = 2/20 = 0,100. Sementara Var(S²) ≈ 2/20 + 8/19 = 0,100 + 0,421 = 0,521. Jadi X̄ sekitar 5,21× lebih efisien daripada S²! Pada Eksponensial μ = 10, efisiensi asimtotik μ̂_med = X̃/ln 2 terhadap X̄ adalah (ln 2)² ≈ 0,4805 (48%). Latihan: hitung efisiensi relatif X̄ terhadap S² pada Poisson saat λ = 0,5 dan n = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi dengan data tersensor kanan (survival analysis) dibahas lebih lanjut pada statistika terapan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4C dan 8C. Memperlihatkan bagaimana identitas E[X]=Var(X) pada Poisson sering menggoda pemula memilih penduga yang salah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan S² untuk menduga λ pada Poisson ketika X̄ tersedia (padahal membuang efisiensi secara drastis terutama saat λ besar).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan penduga proporsi p pada sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan MLE p̂ = X/n, penduga Bayes seragam p̃₁ = (X+1)/(n+2), penduga Jeffreys p̃₂ = (X+0,5)/(n+1), dan minimax p̃₃ = (X+√n/2)/(n+√n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksak Bias dan MSE bagi keluarga penduga linier (X + a)/(n + 2a)</li>
    <li>Perbandingan nilai a = 0 (MLE), a = 0,5 (Jeffreys), a = 1 (Laplace), dan a = √n/2 (minimax)</li>
    <li>Keunggulan p̃₁ dan p̃₂ di sekitar p ∈ [0,2; 0,8] dan bahaya bias di p sangat kecil (0,01)</li>
    <li>Efek perataan (shrinkage ke 0,5) terhadap stabilitas estimasi pada n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga keluarga simetris p_a = (X + a)/(n + 2a) memiliki Bias(p) = a(1 − 2p)/(n + 2a) dan Var(p) = np(1−p)/(n + 2a)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan empat pilihan a pada suatu n: (1) substitusi a = 0, 0,5, 1, dan √n/2; (2) evaluasi MSE(p) pada p = 0,05, 0,20, dan 0,50; (3) pilih a sesuai rentang p yang masuk akal secara substantif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 20: untuk p = 0,50, MSE(p̂) = 0,25/20 = 0,0125; MSE(p̃₁) = 20(0,25)/22² = 0,0103; MSE(p̃₃) = 1/[4(√20+1)²] = 0,00834. Namun pada p = 0,05, MSE(p̂) = 0,0475/20 = 0,002375, sedangkan MSE(p̃₁) = 0,95/484 + (0,9/22)² = 0,00196 + 0,00167 = 0,003636 (lebih buruk 53%!). Latihan: hitung MSE keempat penduga pada n = 10 dan p = 0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi prior Beta konjugat lengkap dibahas pada rumpun 07 (Statistika Bayes).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A–5C. Menghubungkan langsung ke kasus proporsi cacat produk di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan penambah pseudo-count '+1/+2' pada kasus kejadian langka (p &lt; 0,02) dengan n kecil tanpa menyadari bias positif yang besar.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi komparatif dengan simulasi Monte Carlo dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang simulasi numerik sederhana untuk mengestimasi Bias, Varians, dan MSE empiris ketika rumus analitis terlalu rumit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur simulasi B ulangan: bangkitkan sampel i.i.d. → hitung θ̂⁽ᵇ⁾ → agregasi metrik</li>
    <li>Rumus Bias empiris, Varians empiris, dan MSE empiris beserta galat baku Monte Carlo</li>
    <li>Pemilihan jumlah ulangan B (misal B = 1.000 vs B = 10.000)</li>
    <li>Validasi kode simulasi memakai satu kasus yang rumus eksaknya sudah diketahui</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan B realisasi independen θ̂⁽¹⁾,…,θ̂⁽ᴮ⁾ pada parameter benar θ₀: Biaŝ = θ̄_B − θ₀, Var̂ = [1/(B−1)]∑(θ̂⁽ᵇ⁾ − θ̄_B)², dan MSÊ = (1/B)∑(θ̂⁽ᵇ⁾ − θ₀)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah protokol simulasi: (1) tetapkan benih acak (seed) agar hasil reprodusibel; (2) jalankan B ≥ 2.000 ulangan untuk setiap skenario (n, θ₀); (3) hitung MCSE(Biaŝ) = √(Var̂/B) untuk memastikan ketelitian angka; (4) verifikasi simulasi terlebih dulu pada X̄ Normal sebelum menguji penduga baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam simulasi B = 10.000 ulangan untuk mengevaluasi penduga α-trimmed mean pada N(0, 1) dengan n = 15: diperoleh Biaŝ = −0,0004 dan Var̂ = 0,0712 (MSÊ = 0,0712). Galat baku Monte Carlo untuk taksiran rata-rata adalah √(0,0712/10.000) = 0,0027. Bandingkan dengan Var eksak X̄ = 1/15 = 0,0667 (efisiensi empiris ≈ 93,7%). Latihan: hitung ulang MCSE jika B hanya 400 ulangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Topik komputasi bootstrap dan MCMC tingkat lanjut berada di rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10A–10D. Memperkaya kemampuan verifikasi mandiri tanpa bergantung penuh pada kalkulus analitis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya B = 50 ulangan simulasi lalu menyimpulkan selisih MSE 0,005 sebagai keunggulan nyata, padahal jauh lebih kecil daripada derau Monte Carlo.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel sifat penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun referensi ringkas sifat penduga paling sering dipakai untuk lima keluarga distribusi inti: Bernoulli/Binomial, Poisson, Normal, Eksponensial/Gamma, dan Seragam, lengkap dengan cara membaca dan memverifikasi setiap entri tabel.</p>

  <details>
  <summary><h3>A. Tabel sifat penduga Bernoulli dan Binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum dan memverifikasi sifat tak bias, varians, CRLB, kecukupan, dan konsistensi bagi penduga p, p(1−p), dan odds.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter p: p̂ = X/n (tak berbias, CRLB = p(1−p)/n, UMVUE, konsisten)</li>
    <li>Parameter varians p(1−p): p̂(1−p̂) berbias −p(1−p)/n vs UMVUE [n/(n−1)]p̂(1−p̂)</li>
    <li>Penduga minimax (X + √n/2)/(n + √n) ber-MSE konstan</li>
    <li>Parameter odds p/(1−p) dan log-odds: tidak ada penduga tak berbias eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada X ~ Binomial(n, p) dengan p ∈ (0, 1): I_n(p) = n/[p(1−p)], statistik cukup lengkap T = X, dan p̂ = X/n mencapai CRLB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengisi atau mengaudit satu baris tabel: (1) pastikan domain p dan syarat minimal n (misal n ≥ 2 untuk UMVUE p(1−p)); (2) hitung Bias dan Var dari momen Binomial; (3) periksa konsistensi via CMT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 25 dan x = 10: p̂ = 0,40; taksiran plug-in varians Bernoulli p̂(1−p̂) = 0,2400; UMVUE varians Bernoulli (25/24)(0,2400) = 0,2500 (lebih tinggi 4,17%). Latihan: hitung Bias p̂(1−p̂) secara eksak pada n = 20 dan p = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Selang kepercayaan Wilson/Clopper–Pearson untuk Binomial dibahas pada Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2, 4, 7, dan 8. Menjadi rujukan cepat bagi Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis varians penduga proporsi p̂ sebagai p(1−p) tanpa membagi n.</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Tabel sifat penduga Poisson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel sifat penduga untuk parameter laju λ, peluang kejadian nol e^(−λ), dan peluang satu kejadian λe^(−λ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter λ: X̄ (tak berbias, CRLB = λ/n, UMVUE, konsisten) vs S² (tak berbias tetapi tidak efisien)</li>
    <li>Parameter e^(−λ): plug-in e^(−X̄) (berbias positif oleh Jensen) vs UMVUE (1−1/n)^S</li>
    <li>Parameter λ²: X̄² (berbias +λ/n) vs UMVUE S(S−1)/n²</li>
    <li>Statistik cukup lengkap: S = ∑ᵢ₌₁ⁿ Xᵢ ~ Poisson(nλ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X₁,…,Xₙ i.i.d. Poisson(λ): S = ∑Xᵢ ~ Poisson(nλ) adalah statistik cukup lengkap, dan I_n(λ) = n/λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan momen faktorial atau ekspektasi bersyarat X₁ | S = s ~ Binomial(s, 1/n) untuk memeriksa ketidakberpihakan entri tabel (misal E[S(S−1)] = n²λ²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 10 dan S = ∑Xᵢ = 15 (x̄ = 1,5): taksiran plug-in e^(−λ) = e^(−1,5) = 0,2231; UMVUE (1 − 1/10)¹⁵ = 0,9¹⁵ = 0,2059. Untuk λ², X̄² = 2,25 sedangkan UMVUE = 15·14/100 = 2,10. Latihan: buktikan bahwa E[e^(−X̄)] = exp[−nλ(1−e^(−1/n))] &gt; e^(−λ).</p>

  <h4>Batas Cakupan</h4>
  <p>Regresi Poisson untuk data ber-kovariat berada di rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4B–4C dan 8B–8C. Terhubung ke perbandingan Poisson di Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis UMVUE bagi λ² sebagai X̄² atau S²/n² tanpa mengurangkan S pada pembilang (S(S−1)/n²).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>C. Tabel sifat penduga Normal (μ, σ², σ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh sifat klasik penduga pada model N(μ, σ²) baik saat σ² diketahui maupun tidak diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>μ: X̄ (tak berbias, Var = σ²/n, mencapai CRLB, UMVUE, konsisten)</li>
    <li>σ² (μ diketahui): S²_μ (tak berbias, Var = 2σ⁴/n, mencapai CRLB, UMVUE)</li>
    <li>σ² (μ tak diketahui): S² (UMVUE, Var = 2σ⁴/(n−1)), S²_n (MLE, Bias −σ²/n), S²_MSE (pembagi n+1)</li>
    <li>σ (μ tak diketahui): S (berbias negatif), S/c₄(n) (UMVUE bagi σ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada N(μ, σ²) kedua parameter tak diketahui, (X̄, S²) cukup lengkap bersama, saling bebas menurut teorema Basu/Fisher, dan memenuhi E[S²] = σ², Var(S²) = 2σ⁴/(n−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kolom 'Mencapai CRLB?': (1) μ dengan X̄ → Ya; (2) σ² saat μ diketahui dengan S²_μ → Ya; (3) σ² saat μ tak diketahui dengan S² → Tidak (tetapi tetap UMVUE!); (4) σ dengan S/c₄ → Tidak (tetapi tetap UMVUE!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 11 dan ∑(xᵢ − x̄)² = 100: S² = 100/10 = 10,00 (UMVUE), S²_n = 100/11 = 9,09 (MLE), S²_MSE = 100/12 = 8,33 (MSE minimum). Untuk σ, S = √10 = 3,162 dan dengan c₄(11) ≈ 0,9754, UMVUE σ̂_U = 3,162/0,9754 = 3,242. Latihan: cek rasio Var(S²_μ)/Var(S²) pada n = 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat penduga koefisien korelasi ρ pada Normal bivariat dibahas di rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3 dan Bab 8. Salah satu tabel paling fundamental dalam statistika S1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap S² adalah pencapai CRLB pada kasus μ tidak diketahui, padahal 2σ⁴/(n−1) &gt; 2σ⁴/n.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Tabel sifat penduga Eksponensial dan Seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara berdampingan satu keluarga eksponensial reguler (Eksponensial) dan satu keluarga nonreguler (Uniform).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksponensial rerata μ: X̄ (tak berbias, CRLB = μ²/n, UMVUE) vs X̃/ln 2</li>
    <li>Eksponensial laju λ = 1/μ: MLE 1/X̄ (berbias positif) vs UMVUE (n−1)/∑Xᵢ (n ≥ 2)</li>
    <li>Uniform(0, θ): X_(n) (MLE, berbias), ((n+1)/n)X_(n) (UMVUE, Var θ²/[n(n+2)]), 2X̄ (MoM)</li>
    <li>Uniform(θ₁, θ₂): X_(1), X_(n) cukup lengkap bersama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Eksponensial f(x; λ) = λe^(−λx), S = ∑Xᵢ ~ Gamma(n, λ) sehingga E[1/S] = λ/(n−1) untuk n ≥ 2 dan Var(1/S) = λ²/[(n−1)²(n−2)] untuk n ≥ 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu syarat n minimal pada tabel: pada Eksponensial λ̂_U butuh n ≥ 2 agar harapan hingga dan n ≥ 3 agar varians hingga; pada Uniform, UMVUE berlaku untuk semua n ≥ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 5 waktu antar-kedatangan Eksponensial dengan total S = 20 menit (x̄ = 4): μ̂ = 4,0 menit, λ̂_MLE = 5/20 = 0,25/menit, λ̂_U = 4/20 = 0,20/menit. Pada Uniform(0, θ) dengan n = 5 dan X_(5) = 8,0: θ̂_MLE = 8,0, θ̂_U = (6/5)·8,0 = 9,6, dan MSE optimum (7/6)·8,0 = 9,333. Latihan: hitung varians λ̂_U = (n−1)/S pada n = 5 dan λ = 0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan ke distribusi Weibull dan Pareto dibahas di rumpun 02 dan 06.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2D, 4F, dan 8C. Melengkapi inventaris lima keluarga distribusi utama.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis E[1/X̄] = 1/E[X̄] = λ pada Eksponensial, mengabaikan ketaksamaan Jensen dan bias positif n/(n−1).</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>E. Checklist audit pembacaan tabel sifat penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan prosedur cepat untuk memeriksa kebenaran dan batas keberlakuan setiap rumus dalam tabel sifat penduga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek parametrisasi: Eksponensial memakai laju λ atau rerata μ = 1/λ?</li>
    <li>Cek syarat ukuran sampel n minimal untuk eksistensi momen (E dan Var)</li>
    <li>Cek asumsi i.i.d. dan kebebasan parameter (μ diketahui vs tidak)</li>
    <li>Cek konsistensi satuan antara θ̂, Bias, √Var, dan √MSE</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua konvensi Eksponensial yang sering tertukar: f(x; λ) = λe^(−λx) (E[X]=1/λ) versus f(x; β) = (1/β)e^(−x/β) (E[X]=β).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan empat verifikasi sebelum menyalin rumus dari tabel: (1) pastikan parametrisasi cocok dengan soal; (2) uji nilai batas n = 1 atau n = 2; (3) periksa apakah rumus varians berlaku untuk semua distribusi atau khusus Normal; (4) verifikasi satuan hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang mahasiswa menyalin CRLB Eksponensial sebagai 'λ²/n' padahal soal memakai f(x; λ) = λe^(−λx). Seharusnya untuk laju λ adalah λ²/n (benar! karena I₁(λ) = 1/λ², jadi 1/(nI₁) = λ²/n), tetapi ia malah menyamakan dengan Var(X̄) = 1/(nλ²) sehingga bingung! Uji dimensi segera menangkap kekeliruan: satuan λ adalah 1/waktu, satuan X̄ adalah waktu. Latihan: cek dimensi Var(λ̂_U) dan Var(μ̂_U).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan tabel sifat penduga perangkat lunak secara otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11A–11D. Menjadi panduan audit sebelum masuk ke kesalahan umum di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus CRLB dari buku yang memakai parametrisasi skala β = 1/λ langsung ke soal yang memakai parametrisasi laju λ.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum penilaian penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi lima miskonsepsi terbesar dalam menilai mutu penduga dan memberikan contoh tandingan (counterexample) konkret agar pembaca langsung mengenali jebakan tersebut.</p>

  <details>
  <summary><h3>A. Miskonsepsi: 'tak berbias selalu berarti terbaik'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantah anggapan bahwa ketidakberpihakan adalah syarat mutlak keunggulan penduga dengan memaparkan contoh penduga berbias ber-MSE rendah dan penduga tak berbias konyol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh konyol penduga tak berbias: X₁ (mengabaikan n−1 pengamatan lain)</li>
    <li>Contoh UMVUE bernilai negatif untuk peluang positif: (−1)^X₁ pada Poisson</li>
    <li>Contoh MSE lebih kecil: S²_n dan S²_MSE mengalahkan S² pada Normal</li>
    <li>Kapan ketidakberpihakan tetap diperlukan (misal akuntansi dan audit regulasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga tak berbias dengan varians sangat besar menghasilkan MSE jauh melampaui penduga berbias kecil dengan varians sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji tandingan cepat: bila ada klaim 'θ̂₁ lebih baik dari θ̂₂ karena θ̂₁ tak bias', tanyakan (1) berapa Var(θ̂₁)? (2) berapa MSE(θ̂₂)? (3) apakah selisih bias bernilai signifikan secara praktis?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menduga σ² pada N(μ, σ²) dengan n = 4, S² (tak bias) memiliki MSE = (2/3)σ⁴ = 0,667σ⁴, sedangkan S²_MSE (pembagi 5, berbias −0,4σ²) memiliki MSE = (2/5)σ⁴ = 0,400σ⁴ — turun 40%! Latihan: buat contoh penduga tak berbias yang sangat buruk untuk proporsi Bernoulli(p) ketika n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kapan bias sosial/algoritmik menjadi masalah etika berada di luar cakupan statistika matematis buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2, 3E, dan 5C. Mengoreksi bias konseptual paling sering di kalangan pemula.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak penduga MLE σ̂²_n semata-mata karena ada kata 'berbias' tanpa menghitung seberapa kecil bias tersebut dibanding pengurangan MSE-nya.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi: menyamakan konsisten dengan tak berbias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan dengan tegas sifat sampel tetap (tak berbias) dari sifat limit n → ∞ (konsisten) menggunakan tabel empat kuadran lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tak berbias &amp; konsisten: X̄ pada Normal(μ, σ²)</li>
    <li>Berbias &amp; konsisten: S²_n pada Normal, X_(n) pada Uniform(0, θ)</li>
    <li>Tak berbias &amp; tidak konsisten: X₁ pada Normal(μ, σ²)</li>
    <li>Berbias &amp; tidak konsisten: X̄ + 5 sebagai penduga μ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat kombinasi sifat (Tak Berbias vs Berbias) × (Konsisten vs Tidak Konsisten) semuanya dapat terjadi secara independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memisahkan keduanya pada soal ujian: (1) uji tak berbias dengan n tetap (apakah E[θ̂ₙ] = θ?); (2) uji konsistensi dengan limit n → ∞ (apakah P(|θ̂ₙ − θ| ≥ ε) → 0?).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel i.i.d. dengan μ dan σ² hingga, pertimbangkan θ̂ₙ = (X₁ + … + Xₙ)/(n + 1). Penduga ini berbias (−μ/(n+1) ≠ 0) sehingga gagal tak berbias, namun E[θ̂ₙ] → μ dan Var(θ̂ₙ) = nσ²/(n+1)² → 0 sehingga tetap konsisten! Latihan: klasifikasikan penduga θ̂ₙ = (X₁ + X₂)/2 ke dalam salah satu dari empat kuadran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus konsistensi non-seragam pada batas ruang parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2 dan Bab 6. Menegaskan perbedaan definisi n tetap dan n → ∞.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bukti 'karena θ̂ₙ tak bias maka θ̂ₙ pasti konsisten' (salah total; wajib ada bukti Var → 0!).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>C. Miskonsepsi: 'tidak mencapai CRLB berarti bukan UMVUE'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa kegagalan mencapai CRLB tidak menggugurkan status UMVUE dan membedakan batas CRLB dari batas varians minimum aktual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran CRLB sebagai batas bawah (lower bound), bukan nilai yang selalu tercapai</li>
    <li>Contoh klasik: S² pada N(μ, σ²) memiliki Var = 2σ⁴/(n−1) &gt; 2σ⁴/n tetapi tetap UMVUE</li>
    <li>Contoh pada τ(λ) = e^(−λ) di Poisson: UMVUE (1−1/n)^S &gt; CRLB λe^(−2λ)/n</li>
    <li>Jalur benar membuktikan UMVUE saat CRLB tak tercapai: Teorema Lehmann–Scheffé</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap penduga tak berbias T berlaku Var(T) ≥ UMVUE_Var ≥ CRLB. Ketaksamaan kanan dapat ketat tanpa membatalkan status UMVUE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika Var(T*) &gt; CRLB: (1) jangan langsung menolak T*; (2) cek apakah statistik cukup lengkap S ada; (3) jika T* = φ(S) dan tak bias, nyatakan T* tetap UMVUE unik berdasarkan Lehmann–Scheffé.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Poisson(λ) dengan n = 10 dan λ = 1, CRLB bagi e^(−λ) adalah 1·e^(−2)/10 = 0,01353. Varians eksak UMVUE T* = 0,9^S adalah e^(−10(1−0,81)) − e^(−2) = e^(−1,9) − e^(−2) = 0,14957 − 0,13534 = 0,01423. Meski 0,01423 &gt; 0,01353, tidak ada penduga tak berbias lain yang bisa lebih kecil! Latihan: bandingkan Var(S²) dengan CRLB pada N(μ, σ²) untuk n = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah Bhattacharyya yang lebih ketat daripada CRLB berada di luar cakupan pengantar S1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4C dan Bab 8C. Menghilangkan salah satu kebingungan terbesar di kelas statistika matematika.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari-cari penduga baru tanpa henti demi menyentuh CRLB 2σ⁴/n pada kasus μ tak diketahui (padahal mustahil tercapai).</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>D. Miskonsepsi: mengabaikan dukungan dan syarat keteraturan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya penerapan buta rumus CRLB, informasi Fisher, atau faktorisasi tanpa memeriksa apakah domain bergantung pada θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelanggaran keteraturan pada U(0, θ), U(θ, θ+1), dan Eksponensial tergeser Exp(θ, 1)</li>
    <li>Kesalahan klasik: lupa menyertakan indikator I(x_(n) ≤ θ) saat menurunkan likelihood</li>
    <li>Gejala peringatan: memperoleh informasi Fisher bernilai nol atau negatif</li>
    <li>Solusi sah: gunakan sebaran eksak statistik terurut dan kelengkapan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat keteraturan utama CRLB menuntut himpunan dukungan S = {x : f(x; θ) &gt; 0} tidak bergantung pada θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist sebelum menghitung I(θ): (1) tulis dukungan f(x; θ) secara eksplisit; (2) periksa apakah batas bawah atau atas memuat θ; (3) jika memuat θ, batalkan penggunaan CRLB dan beralih ke statistik terurut/faktorisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Eksponensial tergeser f(x; θ) = e^(−(x−θ)) untuk x ≥ θ, dukungan [θ, ∞) bergantung θ. MLE adalah X_(1) dengan bias +1/n dan varians 1/n². Jika seseorang nekat menghitung ∂² ln L/∂θ² = 0 lalu menyimpulkan I_n(θ) = 0 dan CRLB = ∞, hasilnya menyesatkan! Latihan: tunjukkan bahwa pada model ini θ̂_U = X_(1) − 1/n adalah tak berbias dengan varians 1/n².</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis asimtotik nonreguler (sebaran Weibull 3 parameter) dibahas di statistika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4F dan Bab 7B. Menghindarkan kesalahan fatal pada soal Uniform dan Eksponensial tergeser.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus standar I_n(θ) = −E[∂² ln L/∂θ²] pada distribusi yang batas dukungannya mengandung parameter θ.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>E. Miskonsepsi: menyalahartikan evaluasi dari satu sampel tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa sifat bias, efisiensi, konsistensi, dan MSE adalah sifat distribusi (ensemble), bukan angka pada satu set data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan mengatakan 'taksiran 5,2 ini tak bias' (yang tak bias adalah penduganya, bukan angkanya)</li>
    <li>Kekeliruan membandingkan dua metode dari selisih satu dataset simulasi</li>
    <li>Kekeliruan menilai kecukupan hanya dari kecocokan nilai numerik</li>
    <li>Cara pelaporan yang benar dalam tulisan ilmiah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat tepat: 'penduga X̄ bersifat tak berbias bagi μ' (sifat statistik acak), bukan 'nilai 50,2 g bersifat tak berbias'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit bahasa laporan: (1) periksa setiap kata sifat (tak berbias, efisien, konsisten); (2) pastikan subjeknya adalah penduga/metode θ̂, bukan angka taksiran tunggal; (3) bila membandingkan kinerja pada data nyata, gunakan validasi silang atau simulasi berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seseorang mensimulasikan 1 sampel dari N(10, 4) dengan n = 5, lalu mendapat X̄ = 11,4 dan X̃ = 10,3, lalu menyimpulkan 'median lebih akurat dari rerata pada Normal'. Ini adalah kekeliruan variasi sampel tunggal. Pada 10.000 pengulangan, MSE(X̄) ≈ 0,80 &lt; MSE(X̃) ≈ 1,20. Latihan: perbaiki tiga kalimat laporan yang mencampur istilah 'taksiran' dan 'penduga'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi selang kepercayaan (sudah menjadi milik Buku 12).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A dan seluruh Bab 2–11. Menutup bagian teoretis dan menyiapkan pembaca menghadapi paket latihan Bab 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu penduga 'tidak efisien' hanya karena pada satu sampel acak kebetulan hasilnya lebih jauh dari nilai sebenarnya dibanding metode lain.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan ketidakberpihakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat serangkaian latihan terstruktur dari tingkat dasar hingga lanjut untuk melatih pembuktian ketidakberpihakan, perhitungan bias eksak, koreksi faktor pengali, serta pembuktian ketidakadaan penduga tak berbias.</p>

  <details>
  <summary><h3>A. Latihan membuktikan ketidakberpihakan kombinasi linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuktian ketidakberpihakan dan perhitungan varians berbagai penduga linier pada sampel i.i.d. dan tak i.i.d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji syarat ∑wᵢ = 1 untuk berbagai vektor bobot</li>
    <li>Membandingkan bobot seragam vs bobot proporsional invers varians (WLS)</li>
    <li>Kasus heteroskedastik: dua alat ukur dengan varians berbeda σ₁² dan σ₂²</li>
    <li>Latihan menentukan bobot tak berbias bervarians minimum untuk 2 pengamatan bebas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X₁ ~ (μ, σ₁²) dan X₂ ~ (μ, σ₂²) bebas, penduga tak berbias bervarians minimum berbentuk μ̂* = w₁X₁ + w₂X₂ dengan w₁ = σ₂²/(σ₁² + σ₂²) dan w₂ = σ₁²/(σ₁² + σ₂²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian: (1) tulis syarat E[w₁X₁ + w₂X₂] = μ ⇒ w₂ = 1 − w₁; (2) tulis Var(w₁) = w₁²σ₁² + (1−w₁)²σ₂²; (3) turunkan terhadap w₁ dan samakan dengan 0; (4) bandingkan varians minimum dengan rata-rata biasa (X₁+X₂)/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua sensor mengukur suhu μ dengan σ₁² = 1 dan σ₂² = 9. Rata-rata biasa (X₁+X₂)/2 memiliki Var = (1+9)/4 = 2,50. Bobot optimal memberi w₁ = 9/10 = 0,9 dan w₂ = 1/10 = 0,1 dengan Var = 0,81(1) + 0,01(9) = 0,90 — penghematan varians 64%! Latihan: selesaikan bobot optimal untuk 3 sensor bebas dengan varians (1, 2, 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi regresi kuadrat terkecil berbobot (WLS) berada di rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2B. Melatih intuisi awal tentang efisiensi linier.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi bobot sebanding langsung dengan varians (memberi bobot lebih besar kepada alat yang paling berderau) alih-alih sebanding dengan presisi 1/σ².</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Latihan menghitung bias pada model diskrit klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bias eksak dan koreksi bias untuk berbagai fungsi parameter pada Binomial, Poisson, dan Geometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bias dari p̂² sebagai penduga p² pada Binomial(n, p)</li>
    <li>Koreksi tak berbias bagi p²: X(X−1)/[n(n−1)]</li>
    <li>Bias dari 1/X̄ pada sampel Geometrik (gagal saat X = 0)</li>
    <li>Perbandingan bias pada n = 5, 20, dan 100</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada X ~ Binomial(n, p), E[X] = np dan E[X²] = np(1−p) + n²p², sehingga E[p̂²] = p² + p(1−p)/n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) ekspresikan penduga sebagai fungsi X; (2) manfaatkan momen faktorial E[X(X−1)] = n(n−1)p²; (3) kurangkan parameter target untuk memperoleh Bias(p); (4) bagi atau kurangi suku bias agar tepat tak berbias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Binomial dengan n = 10 dan p = 0,4, penduga plug-in p̂² memiliki E[p̂²] = 0,16 + (0,4)(0,6)/10 = 0,184, jadi Bias = +0,024 (+15% dari 0,16). Sebaliknya penduga X(X−1)/[n(n−1)] memiliki E = 0,16 tepat (Bias = 0). Latihan: hitung Bias p̂³ dan bentuk penduga tak berbias bagi p³ pada Binomial(n, p) dengan n ≥ 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator spline atau regresi logistik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2A dan 2C. Memperkuat kemahiran aljabar momen diskrit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[X²] = (E[X])² sehingga salah menyimpulkan p̂² tak berbias bagi p².</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>C. Latihan koreksi bias pada model kontinu (Uniform, Gamma, Pareto)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan konstanta koreksi bias perkalian untuk batas atas Uniform, parameter laju Gamma, dan parameter bentuk Pareto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uniform(a, b): taksiran tak berbias bagi a dan b memakai (X_(1), X_(n))</li>
    <li>Gamma(α diketahui, β skala): koreksi tak berbias bagi 1/β</li>
    <li>Pareto(α, x_m diketahui): MLE α̂ = n / ∑ln(Xᵢ/x_m) dan koreksi (n−1)/n</li>
    <li>Uji konsistensi syarat domain n (misal n ≥ 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel U(a, b) berukuran n ≥ 2, rentang R = X_(n) − X_(1) memiliki E[R] = [(n−1)/(n+1)](b − a). Penduga tak berbias bagi panjang rentang (b − a) adalah [(n+1)/(n−1)]R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: (1) tuliskan densitas atau transformasi ke Gamma/Beta; (2) hitung nilai harapan eksak penduga MLE; (3) temukan faktor k(n) dan bentuk θ̂_U = θ̂_MLE / k(n); (4) verifikasi pada kasus batas n = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 5 data U(a, b) diperoleh x_(1) = 2,0 dan x_(5) = 10,0 (R = 8,0). Panjang rentang tak berbias = (6/4)(8,0) = 12,0. Batas tak berbiasnya adalah â = 2,0 − (1/4)(8,0) = 0,0 dan b̂ = 10,0 + (1/4)(8,0) = 12,0 (b̂ − â = 12,0). Latihan: untuk Pareto dengan n = 8 dan ∑ln(Xᵢ/x_m) = 4,0, hitung α̂_MLE dan α̂_U.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus Pareto kedua parameter tak diketahui memerlukan metode iteratif numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2D dan 11D. Melatih transformasi ke distribusi Beta dan Gamma.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai x_(1) dan x_(n) langsung sebagai batas tak berbias pada U(a, b), padahal keduanya secara sistematis terlalu sempit.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>D. Latihan penduga varians dan simpangan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan variasi perhitungan bias dan koreksi pada penduga varians sampel, varians gabungan, dan simpangan baku c₄.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bias pembagi n pada n = 2, 5, 10, 30</li>
    <li>Penggabungan dua varians sampel tak sama besar n₁ ≠ n₂</li>
    <li>Uji bias S²_μ saat μ meleset sebesar δ dari pusat sebenarnya</li>
    <li>Koreksi c₄(n) pada sampel Normal kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seseorang salah memakai konstanta μ₀ ≠ μ di dalam S²_μ₀ = (1/n)∑(Xᵢ − μ₀)², maka E[S²_μ₀] = σ² + (μ − μ₀)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan S² terhadap S²_μ₀ yang salah pusat: (1) hitung bias S²_μ₀ yaitu δ² = (μ − μ₀)²; (2) bandingkan dengan variansnya; (3) perhatikan bahwa bias ini bersifat O(1) dan tidak hilang meski n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang analis memakai μ₀ = 100 saat rerata sebenarnya μ = 102 (δ = 2) dengan σ² = 16. Maka E[S²_μ₀] = 16 + 4 = 20 (bias +25%) berapa pun besarnya n! Bandingkan dengan S² yang selalu tepat 16 secara rata-rata. Latihan: hitung varians gabungan tak berbias untuk sampel 1 (n₁ = 6, s₁² = 4,0) dan sampel 2 (n₂ = 10, s₂² = 6,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator varians heteroskedastik White/HC.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3A–3D. Memperkuat pemahaman praktis derajat bebas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penggunaan target nominal μ₀ sebagai pusat selalu lebih efisien tanpa memperhitungkan risiko pergeseran proses δ = μ − μ₀.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mendeteksi ketiadaan penduga tak berbias dan evaluasi diri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuktian bahwa beberapa fungsi parameter tidak memiliki penduga tak berbias serta menguji hasil kerja secara mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1/λ pada Poisson(λ) (fungsi tak terbatas saat λ → 0⁺)</li>
    <li>Uji p/(1−p) (odds) pada Binomial(n, p) (tak terbatas saat p → 1⁻)</li>
    <li>Uji solusi: mengapa membatasi ruang parameter ke [ε, 1−ε] belum tentu menolong</li>
    <li>Kunci refleksi dan checklist 4 poin verifikasi aljabar bias</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi g(p) = p/(1−p) pada X ~ Binomial(n, p) menuju +∞ saat p → 1⁻, sedangkan setiap ekspektasi E_p[T(X)] adalah polinomial berderajat ≤ n yang selalu berhingga di p = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pembuktian standar kontradiksi: (1) andaikan ada T(X) sehingga E_θ[T(X)] = g(θ); (2) nyatakan bentuk analitis E_θ[T(X)] (polinomial/deret berpangkat); (3) periksa perilaku di batas domain (θ → 0⁺ atau 1⁻); (4) tunjukkan kontradiksi keterbatasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Poisson(λ), E_λ[T(X)] = e^(−λ) ∑_{k=0}^∞ [T(k)/k!] λ^k. Andaikan T(X) tak berbias bagi g(λ) = 1/λ. Kalikan kedua ruas dengan λe^λ, maka ∑[T(k)/k!] λ^{k+1} = e^λ. Saat λ → 0, ruas kiri → 0 sedangkan ruas kanan → 1 (kontradiksi 0 = 1!). Latihan: buktikan ketidakadaan penduga tak berbias bagi √p pada Binomial(n, p).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pendekatan bias asimtotik untuk odds ratio.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2E. Menutup paket latihan ketidakberpihakan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung 1/X̄ pada Poisson lalu menyatakan 'tak bias karena X̄ tak bias bagi λ'.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan efisiensi dan galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan latihan operasional pada perhitungan informasi Fisher, batas bawah Cramér–Rao, efisiensi relatif, kompromi Bias² + Varians pada MSE, serta pembuktian konsistensi dan Rao–Blackwell.</p>

  <details>
  <summary><h3>A. Latihan menghitung informasi Fisher dan CRLB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penurunan I_n(θ) dan CRLB untuk berbagai model satu parameter termasuk transformasi τ(θ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometrik(p): I₁(p) = 1 / [p²(1−p)] dan CRLB untuk p</li>
    <li>Weibull (k diketahui, θ skala): I_n(θ) = nk²/θ²</li>
    <li>Rayleigh(σ): f(x; σ) = (x/σ²)e^(−x²/(2σ²)), I₁(σ) = 4/σ²</li>
    <li>Transformasi parameter τ(θ) = θ² dan τ(θ) = ln θ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk τ(θ), rumus CRLB adalah [τ'(θ)]² / [n I₁(θ)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan: (1) pastikan dukungan bebas θ; (2) tulis ln f(x; θ) dengan hati-hati; (3) turunkan dua kali terhadap θ; (4) ambil negatif ekspektasi dan kalikan n; (5) jika target τ(θ), kalikan kuadrat turunannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebaran Rayleigh f(x; σ) = (x/σ²)e^(−x²/(2σ²)) untuk x &gt; 0: ln f = ln x − 2 ln σ − x²/(2σ²). Turunan pertama −2/σ + x²/σ³, turunan kedua 2/σ² − 3x²/σ⁴. Karena E[X²] = 2σ², didapat I₁(σ) = −(2/σ² − 6/σ²) = 4/σ², sehingga CRLB bagi σ adalah σ²/(4n). Latihan: hitung CRLB bagi σ² pada Rayleigh memakai τ(σ) = σ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CRLB multivariat memakai invers matriks informasi Fisher.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4B–4C. Memperdalam penguasaan manipulasi log-likelihood.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan τ'(θ) pada pembilang CRLB untuk fungsi parameter.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Latihan efisiensi relatif antar-penduga tak berbias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi relatif dua penduga tak berbias untuk model Poisson, Normal, dan Eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poisson: membandingkan X̄ terhadap penduga setengah sampel pertama</li>
    <li>Normal: membandingkan X̄ terhadap kombinasi linier (X₁ + 2X₂ + X₃)/4</li>
    <li>Eksponensial: membandingkan X̄ terhadap n·X_(1)</li>
    <li>Interpretasi rasio ke kebutuhan penghematan sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Eksponensial rerata μ, minimum sampel X_(1) ~ Exp(rerata μ/n), sehingga T₂ = n·X_(1) tak berbias bagi μ dengan Var(T₂) = μ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Var kedua penduga secara eksak lalu bentuk RE(T₁, T₂) = Var(T₂)/Var(T₁). Interpretasikan bila RE = 5 artinya T₂ memerlukan 5× lebih banyak sampel dibanding T₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Eksponensial rerata μ: X̄ memiliki Var = μ²/n, sedangkan T₂ = n·X_(1) (tak bias karena E[nX_(1)] = n(μ/n) = μ) memiliki Var = n²(μ²/n²) = μ² (tidak mengecil saat n naik!). Efisiensi relatifnya RE(X̄, T₂) = μ²/(μ²/n) = n. Pada n = 10, X̄ 10× lebih efisien dan T₂ bahkan tidak konsisten! Latihan: hitung RE(X̄, T₂) pada n = 1 dan n = 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan efisiensi nonparametrik Pitman.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4A dan Bab 6. Menegaskan mengapa statistik ekstrem tidak cocok pada Eksponensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira n·X_(1) konsisten bagi rerata Eksponensial karena sifatnya tak berbias.</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>C. Latihan optimasi MSE dan pencarian faktor skala c*</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari konstanta c* peminimum MSE untuk kelas penduga terskala c·T pada distribusi Normal, Eksponensial, dan Uniform.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimasi c·X̄ untuk μ pada N(μ, σ²)</li>
    <li>Optimasi c·X_(n) untuk θ pada U(0, θ): pembuktian c* = (n+2)/(n+1)</li>
    <li>Optimasi c·X̄ untuk μ pada Eksponensial(μ): c* = n/(n+1)</li>
    <li>Membandingkan pengurangan MSE relatif terhadap versi tak berbias</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada distribusi dengan E[T] = aθ dan Var(T) = bθ², MSE(cT) = θ²[c²b + (ca − 1)²], yang mencapai minimum di c* = a / (a² + b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus c* = a/(a² + b): (1) identifikasi a dan b dari E[T] dan Var(T); (2) substitusikan ke c*; (3) hitung MSE(c*T) = bθ²/(a² + b) dan bandingkan dengan MSE versi tak berbias (b/a²)θ².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Eksponensial rerata μ dengan T = X̄: E[X̄] = μ (a = 1) dan Var(X̄) = μ²/n (b = 1/n). Maka c* = 1/(1 + 1/n) = n/(n+1)! MSE(c*X̄) = μ²/(n+1), lebih kecil dari MSE(X̄) = μ²/n (hemat 1/(n+1) secara relatif). Untuk n = 4, MSE turun 20%. Latihan: terapkan rumus a/(a²+b) pada T = X_(n) dari U(0, θ) untuk memperoleh c* = (n+2)/(n+1).</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor c* di atas berlaku bebas θ hanya bila Var(T) sebanding dengan θ².</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A–5B dan 3E. Salah satu teknik optimasi terpenting dalam teori pendugaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap c* selalu &lt; 1 (padahal pada U(0, θ), c* = (n+2)/(n+1) &gt; 1 karena X_(n) secara alami selalu kurang dari θ).</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pembuktian konsistensi dan penerapan CMT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuktian konsistensi barisan penduga, laju konvergensi, dan konsistensi fungsi rasio.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti konsistensi X̄ₙ² bagi μ² menggunakan Bias/Var atau CMT</li>
    <li>Bukti konsistensi Sₙ bagi σ dengan σ &gt; 0</li>
    <li>Bukti konsistensi rasio X̄ₙ / Ȳₙ bagi μ_X / μ_Y (μ_Y ≠ 0)</li>
    <li>Uji konsistensi pada penduga dengan varians konstan (gagal konsisten)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan θ̂ₙ konsisten bagi θ jika untuk setiap ε &gt; 0 berlaku lim_{n→∞} P(|θ̂ₙ − θ| ≥ ε) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rute terpendek yang sah: (1) jika sudah berbentuk rata-rata sampel, pakai WLLN; (2) jika fungsi kontinu dari statistik konsisten, pakai CMT; (3) jika berbentuk statistik terurut, gunakan CDF langsung; (4) jika lain-lain, pakai Chebyshev.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan penduga metode momen p̂ = X̄ₙ/m dari Binomial(m, p) konsisten bagi p: WLLN memberi X̄ₙ →^P mp; karena g(u) = u/m kontinu, CMT memberi p̂ →^P p. Selanjutnya, karena h(u) = u(1−u) kontinu, p̂(1−p̂) →^P p(1−p). Latihan: buktikan konsistensi penduga varians sampel Eksponensial S²ₙ bagi 1/λ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian konsistensi kuat Borel–Cantelli.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6A–6C. Melatih kelancaran argumen asimtotik dasar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatakan lim E[θ̂ₙ] = θ sudah cukup membuktikan konsistensi tanpa menyertakan bukti Var(θ̂ₙ) → 0.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Rao–Blackwell dan Lehmann–Scheffé</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perbaikan penduga kasar melalui ekspektasi bersyarat dan pembuktian UMVUE unik pada beberapa distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rao–Blackwell pada T = X₁ untuk Poisson(λ) menghasilkan X̄</li>
    <li>Rao–Blackwell pada T = I(X₁ = 1) untuk Bernoulli(p) menghasilkan X̄</li>
    <li>UMVUE bagi P(X ≤ 1) pada Poisson(λ)</li>
    <li>Verifikasi penurunan varians sebelum dan sesudah Rao–Blackwell</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Poisson(λ), P(X₁ = k | S = s) = C(s, k) (1/n)^k (1 − 1/n)^(s−k) untuk k = 0, 1, …, s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terstruktur: (1) pilih T indikator sederhana yang jelas tak berbias; (2) pastikan S statistik cukup lengkap; (3) hitung E[T | S = s]; (4) periksa nilai batas s = 0, 1 dan verifikasi varians mengecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menduga P(X = 1) = λe^(−λ) pada Poisson(λ): mulai dari T = I(X₁ = 1). Dengan S = ∑Xᵢ cukup lengkap, T* = P(X₁ = 1 | S) = (S/n)(1 − 1/n)^(S−1) untuk S ≥ 1 dan 0 untuk S = 0. Pada n = 5 dan S = 2, taksirannya (2/5)(0,8)¹ = 0,32. Latihan: turunkan UMVUE bagi P(X ≤ 1) = (1 + λ)e^(−λ) dengan menjumlahkan UMVUE P(X=0) dan P(X=1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kelengkapan untuk kasus non-eksponensial khusus tidak dituntut di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8B–8C. Menutup paket latihan efisiensi Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil E[T | S] saat S hanya mencakup sebagian data sehingga informasi hilang dan hasilnya bukan UMVUE.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita memilih alat ukur</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori sifat penduga ke keputusan nyata memilih sensor, timbangan, metode laboratorium, dan prosedur pengukuran yang berbeda dalam bias kalibrasi dan varians acak.</p>

  <details>
  <summary><h3>A. Memilih antara alat presisi tinggi tapi berbias vs alat tak berbias tapi bising</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pilihan alat ukur menggunakan metrik RMSE berdasarkan besarnya bias kalibrasi dan varians acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi langsung: alat ukur = penduga, bias kalibrasi = Bias, derau acak = SE</li>
    <li>Evaluasi MSE satu kali ukur vs rata-rata n kali ukur ulang</li>
    <li>Efek kritis: merata-ratakan n pengukuran memangkas varians menjadi σ²/n tetapi tidak memangkas bias!</li>
    <li>Titik balik n* ketika alat tak berbias berderau tinggi mengalahkan alat berbias rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pengukuran diulang n kali dan dirata-ratakan: MSE_A(n) = b_A² + σ_A²/n. Dua alat bertemu pada n* = (σ_B² − σ_A²) / (b_A² − b_B²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) catat bias kalibrasi bᵢ dan simpangan baku ulangan σᵢ tiap alat; (2) jika hanya boleh 1 kali ukur, pilih min(bᵢ² + σᵢ²); (3) jika boleh n ulangan, hitung bᵢ² + σᵢ²/n; (4) selesaikan n* untuk melihat kapan alat tak berbias berbalik unggul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alat A memiliki bias +0,5 mg dan σ = 0,4 mg (MSE₁ = 0,25 + 0,16 = 0,41 mg²). Alat B tak berbias (b = 0) tapi σ = 1,2 mg (MSE₁ = 1,44 mg²). Untuk 1 pengukuran, A menang telak. Namun bila boleh dirata-ratakan n kali: n* = (1,44 − 0,16)/(0,25 − 0) = 1,28/0,25 = 5,12. Mulai n ≥ 6 pengukuran ulang, Alat B mengalahkan Alat A! Latihan: hitung RMSE kedua alat pada n = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek biaya kalibrasi ulang dan perawatan alat dibahas pada Bab 16 dan Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A dan 5E. Contoh klasik penerapan langsung dekomposisi MSE.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli alat berbias +0,5 mg lalu berencana mengulang pengukuran 100 kali agar hasil 'mendekati nilai sebenarnya' (padahal bias +0,5 mg tetap abadi).</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Mengevaluasi konsistensi pembacaan dua laboratorium berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur selisih bias sistematis dan rasio presisi antar-laboratorium untuk menentukan prosedur pencocokan hasil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan simpangan baku repeatability (dalam lab) vs bias antar-lab</li>
    <li>Risiko memadukan data lab A (bias +1,0) dan lab B (bias −1,0) tanpa koreksi</li>
    <li>Kapan presisi ulangan lab tunggal memberi ilusi kepastian palsu</li>
    <li>Penggunaan standar acuan bersertifikat untuk mengunci bias</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat total satu pembacaan lab adalah e = b_lab + ε_acak, sehingga MSE_lab = b_lab² + σ_lab².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dua lab: (1) uji pada sampel referensi μ₀ yang diketahui; (2) pisahkan komponen bias sistematis b̂_lab = x̄_lab − μ₀ dari keragaman acak s_lab; (3) bandingkan RMSE masing-masing terhadap batas toleransi mutu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel standar mengandung 50,0 ppm zat aktif. Lab X menghasilkan rerata 50,2 ppm (s = 2,0 ppm, MSE ≈ 4,04 ppm²). Lab Y menghasilkan rerata 53,0 ppm (s = 0,5 ppm, MSE ≈ 9,25 ppm²). Meskipun Lab Y tampak 'sangat stabil', bias +3,0 ppm membuatnya jauh lebih tidak akurat daripada Lab X. Latihan: berapa kali pengukuran ulang di Lab X agar RMSE(X̄) ≤ 0,5 ppm?</p>

  <h4>Batas Cakupan</h4>
  <p>Standar ISO 5725 penuh tentang repeatability dan reproducibility tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15A. Mengaitkan teori pendugaan ke kontrol kualitas laboratorium.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai laboratorium terbaik semata-mata dari simpangan baku kecil (presisi) tanpa menguji bias terhadap bahan standar.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>C. Menilai dampak kesalahan pembulatan dan resolusi sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan galat kuantisasi alat digital ber-resolusi Δ sebagai sebaran Seragam U(−Δ/2, Δ/2) dan menghitung varians tambahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model galat pembulatan digital: Q ~ U(−Δ/2, Δ/2) dengan E[Q] = 0 dan Var(Q) = Δ²/12</li>
    <li>Dampak terhadap varians total: Var(X_ukur) = Var(X_asli) + Δ²/12</li>
    <li>Kapan pembulatan dianggap dapat diabaikan (aturan praktis Δ ≤ σ/2)</li>
    <li>Perbandingan pembulatan ke terdekat (tak berbias) vs pemotongan/truncation (berbias −Δ/2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat pembulatan ke kelipatan Δ terdekat dimodelkan Q ~ U(−Δ/2, Δ/2) sehingga Var(Q) = Δ²/12. Pemotongan ke bawah (floor) menghasilkan bias −Δ/2 dengan MSE = Δ²/3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menilai kelayakan resolusi sensor Δ: (1) hitung simpangan baku pembulatan σ_Q = Δ/√12 ≈ 0,289Δ; (2) bandingkan dengan simpangan baku sinyal σ; (3) pastikan σ_Q² menyumbang &lt; 10% dari total varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor suhu membulatkan pembacaan ke 1 °C terdekat (Δ = 1), sehingga Var(Q) = 1/12 = 0,0833 °C² (σ_Q = 0,289 °C). Jika proses asli memiliki σ = 0,5 °C (σ² = 0,25), pembulatan menambah varians sebesar 33,3%! Jika sensor memakai pemotongan bawah (floor), muncul bias −0,5 °C sehingga MSE membengkak menjadi 0,25 + 0,0833 + 0,25 = 0,5833 °C². Latihan: tentukan resolusi maksimal Δ agar Var(Q) ≤ 5% dari σ² = 0,25 °C².</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kuantisasi sinyal digital lanjutan (dithering) berada di bidang Teknik Elektro.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: sifat varians Seragam dan Bab 5A. Menghubungkan model U(a, b) ke instrumen dunia nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi pemotongan desimal (truncate) saat merekam data lalu menganggap tidak terjadi bias pada rerata.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>D. Memilih metode pendugaan waktu respons di lingkungan bising</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rerata, median, dan 10%-trimmed mean dalam mengukur waktu respons server atau sensor yang sering mengalami lonjakan sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ekor kanan tebal pada data waktu tunggu / latensi sistem</li>
    <li>Mengapa rerata sampel sering melonjak akibat 1–2% gangguan jaringan sementara</li>
    <li>Kapan median atau kuantil ke-95 lebih informatif daripada rerata</li>
    <li>Kombinasi indikator: laporkan X̄_0,10 untuk pusat stabil dan p₉₅ untuk risiko ekor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data latensi ber-ekor kanan, selalu berlaku urutan tipikal Median &lt; Trimmed Mean &lt; Mean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi data bising: (1) hitung X̄, X̄_0,10, dan X̃; (2) hitung rasio X̄/X̃; (3) bila rasio &gt; 1,3, periksa penyebab lonjakan ekor (apakah artefak sensor atau keterlambatan nyata pengguna).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepuluh pengukuran waktu muat halaman (detik): 1,1; 1,2; 1,2; 1,3; 1,3; 1,4; 1,5; 1,6; 1,8; 12,4. Diperoleh X̄ = 2,48 dtk, X̄_0,10 = 1,41 dtk (tanpa 1,1 dan 12,4), dan X̃ = 1,35 dtk. Untuk menilai kecepatan tipikal pengguna, 1,35–1,41 dtk jauh lebih akurat daripada 2,48 dtk. Latihan: hitung ulang X̄, X̄_0,10, dan X̃ jika angka 12,4 dikoreksi menjadi 2,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan antrean dan teori beban server dibahas di rumpun 08 dan cabang Probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9B–9C. Aplikasi langsung ketahanan penduga.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan 12,4 dtk sebagai 'sampah' sebelum memastikan apakah ia disebabkan oleh bug server yang memengaruhi pengguna nyata.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>E. Merumuskan rekomendasi pemilihan alat ukur secara tertulis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun memo teknis singkat yang memilih satu alat/metode ukur terbaik berbasis bukti bias, varians, MSE, dan batasan operasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur memo: sasaran pengukuran → kandidat → tabel Bias/Var/RMSE → batas asumsi → keputusan</li>
    <li>Menghubungkan metrik statistik ke spesifikasi toleransi teknik</li>
    <li>Menyertakan rencana verifikasi ulang berkala (uji kalibrasi)</li>
    <li>Transparansi trade-off yang diterima saat memilih alat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas penerimaan praktis: syarat RMSE_alat ≤ T_tol / k (misal seperempat dari toleransi teknik T_tol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti templat 4 langkah: (1) nyatakan parameter sasaran dan batas toleransi; (2) bandingkan metrik Bias, SE, dan RMSE pada jumlah ulangan n yang diizinkan; (3) cantumkan analisis titik balik n*; (4) nyatakan syarat kalibrasi atau deteksi pencilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menguji tebal lapisan cat dengan toleransi ±2,0 µm, ditetapkan syarat RMSE ≤ 0,5 µm. Alat A (b = 0,2, σ = 0,3) memberi RMSE = √(0,04+0,09) = 0,36 µm (lulus 1× ukur). Alat B (b = 0, σ = 0,8) butuh n ≥ (0,8/0,5)² = 2,56 → 3× ukur ulang agar RMSE ≤ 0,46 µm. Bila biaya tiap ukur mahal, Alat A direkomendasikan dengan jadwal kalibrasi mingguan. Latihan: susun rekomendasi 1 paragraf bila bias Alat A meningkat ke 0,6 µm.</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol MSA/Gage R&amp;R industri penuh dibahas di rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15A–15D. Melatih kemampuan komunikasi keputusan berbasis statistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis rekomendasi kualitatif seperti 'Alat A lebih baik' tanpa mencantumkan angka RMSE, jumlah ulangan n, maupun syarat kalibrasi.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir kerugian penduga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas sudut pandang MSE ke teori keputusan statistik dasar: fungsi kerugian L(θ, θ̂), risiko kuadratik versus kerugian mutlak dan asimetris, serta cara memilih penduga terbaik saat dampak under-estimate dan over-estimate tidak sama.</p>

  <details>
  <summary><h3>A. Fungsi kerugian kuadratik dan risiko R(θ, θ̂) = MSE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan MSE ke bahasa teori keputusan statistik melalui fungsi kerugian kuadratik L(θ, a) = k(θ − a)² dan fungsi risiko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi kerugian L(θ, a) sebagai biaya akibat mengambil taksiran a saat nilai benar θ</li>
    <li>Fungsi risiko R(θ, θ̂) = E_θ[L(θ, θ̂)]</li>
    <li>Bukti bahwa untuk kerugian kuadratik k(θ − a)², risiko tepat sama dengan k · MSE_θ(θ̂)</li>
    <li>Contoh translasi MSE ke satuan moneter (rupiah/dolar)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan biaya satuan k &gt; 0 per kuadrat galat, L(θ, a) = k(θ − a)² dan fungsi risiko adalah R(θ, θ̂) = k · E_θ[(θ̂ − θ)²] = k · MSE_θ(θ̂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi biaya: (1) tetapkan satuan biaya k dari konsekuensi fisik/finansial galat; (2) hitung MSE_θ(θ̂₁) dan MSE_θ(θ̂₂); (3) kalikan dengan k untuk memperoleh ekspektasi kerugian per keputusan; (4) bandingkan selisih biaya terhadap biaya tambahan pencuplikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam pengisian bahan bakar tangki, tiap galat 1 liter kuadrat menelan biaya penalti rata-rata Rp50.000 (k = 50.000). Jika metode A memiliki MSE = 4,0 L² dan metode B memiliki MSE = 2,5 L², maka ekspektasi kerugian A = Rp200.000 dan B = Rp125.000 — penghematan Rp75.000 per tangki. Latihan: hitung selisih ekspektasi kerugian antara S² dan S²_MSE untuk n = 5 dan σ² = 10 jika k = Rp10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori keputusan Bayes menyeluruh (posterior expected loss) dibahas di rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A. Memberikan makna finansial langsung pada angka MSE.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua nilai MSE kecil tanpa mengalikan dengan frekuensi keputusan atau biaya satuan k sehingga penghematan tampak sepele padahal besar.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>B. Kerugian mutlak L₁ (MAE) dan kaitannya dengan median</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan fungsi kerugian linier L₁(θ, a) = |θ − a| terhadap kerugian kuadratik L₂(θ, a) = (θ − a)².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MAE (Mean Absolute Error) = E_θ[|θ̂ − θ|]</li>
    <li>Sifat kunci: nilai konstanta a yang meminimalkan E[|X − a|] adalah median populasi</li>
    <li>Nilai yang meminimalkan E[(X − a)²] adalah rerata populasi</li>
    <li>Perbandingan sensitivitas L₁ vs L₂ terhadap galat besar (ekor tebal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian mutlak didefinisikan L₁(θ, a) = |θ − a| dengan risiko R₁(θ, θ̂) = E_θ[|θ̂ − θ|]. Untuk peubah acak kontinu N(0, σ²), berlaku E[|Z|] = √(2/π) ≈ 0,7979 sehingga MAE = 0,7979 · RMSE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih fungsi kerugian sesuai masalah: (1) pakai L₂ (MSE) jika galat besar jauh lebih mahal daripada beberapa galat kecil; (2) pakai L₁ (MAE) jika biaya galat tumbuh sebanding lurus dengan besarnya selisih; (3) bandingkan penduga memakai metrik yang selaras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu penduga X̄ menghasilkan galat ±1 pada 9 sampel dan ±10 pada 1 sampel. MAE = (9·1 + 10)/10 = 1,90, sedangkan MSE = (9·1 + 100)/10 = 10,90 (RMSE = 3,30). Bandingkan dengan penduga lain yang menghasilkan galat tetap ±2,2 pada 10 sampel: MAE = 2,20 (lebih buruk!), tetapi MSE = 4,84 (RMSE = 2,20, jauh lebih baik!). Latihan: verifikasi bahwa E[|X − a|] minimum di a = median untuk diskrit {1, 2, 10}.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan L₁ terhadap regresi kuantil berada di rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16A dan Bab 9B. Menunjukkan bahwa pemenang bergantung pada bentuk fungsi kerugian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan MSE untuk mengevaluasi kinerja sebuah penduga yang sebenarnya dioptimalkan terhadap fungsi biaya linier MAE.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>C. Kerugian asimetris: biaya under-estimate vs over-estimate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis fungsi kerugian linier asimetris (pinball/newsvendor loss) ketika meleset ke bawah lebih mahal daripada meleset ke atas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kerugian asimetris: c_u(θ − a) jika a &lt; θ, dan c_o(a − θ) jika a &gt; θ</li>
    <li>Rasio kritis optimal: F(a*) = c_u / (c_u + c_o)</li>
    <li>Contoh nyata: estimasi kapasitas jembatan, dosis aman, dan persediaan barang</li>
    <li>Alasan rasional mengapa penduga sengaja berbias (konservatif) bisa optimal!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kerugian asimetris: L(θ, a) = c_u(θ − a)₊ + c_o(a − θ)₊ dengan c_u, c_o &gt; 0. Nilai risiko minimum tercapai pada kuantil ke-q dengan q = c_u / (c_u + c_o).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan penduga optimal asimetris: (1) identifikasi biaya kurang-taksir c_u dan biaya lebih-taksir c_o; (2) hitung rasio kritis q = c_u/(c_u + c_o); (3) bila sebaran penduga θ̂ ~ N(θ, SE²), gunakan geseran bias yang tepat menuju sisi lebih aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim proyek menaksir kebutuhan stok komponen. Kekurangan 1 unit merugikan c_u = Rp900.000 (henti produksi), sedangkan kelebihan 1 unit hanya merugikan c_o = Rp100.000 (biaya simpan). Rasio kritis optimal adalah q = 900.000 / 1.000.000 = 0,90 (persentil ke-90!). Jika permintaan berdistribusi N(100, 10²), taksiran optimalnya bukan 100, melainkan 100 + 1,282(10) = 112,8 ≈ 113 unit. Latihan: hitung taksiran optimal jika c_u = Rp300.000 dan c_o = Rp100.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh pada masalah pengendalian persediaan multipriode berada di Riset Operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16A–16B. Memberikan pembenaran matematis paling kuat atas pemilihan penduga berbias konservatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan penduga tak berbias (target persentil ke-50) pada situasi di mana risiko kekurangan 10× lebih berbahaya daripada risiko kelebihan.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria risiko terburuk (minimax) dan perbandingan kurva risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan risiko maksimum sup_θ R(θ, θ̂) untuk memilih penduga paling aman saat tidak ada informasi prior tentang nilai θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi prinsip minimax: pilih penduga yang meminimalkan sup_{θ∈Θ} R(θ, θ̂)</li>
    <li>Contoh Binomial(n, p): p̃ = (X + √n/2)/(n + √n) memiliki risiko konstan (equalizer rule)</li>
    <li>Kapan kriteria minimax terlalu pesimis (misalnya saat p diketahui sangat kecil)</li>
    <li>Perbandingan visual antara penduga risiko rata-rata rendah vs minimax</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penduga θ̂_M disebut minimax di bawah kerugian L bila sup_{θ∈Θ} R(θ, θ̂_M) ≤ sup_{θ∈Θ} R(θ, θ̂) untuk semua penduga θ̂ lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembandingan risiko terburuk: (1) hitung kurva risiko R(θ, θ̂ᵢ) sebagai fungsi θ; (2) cari titik puncak maksimum Mᵢ = max_{θ∈Θ} R(θ, θ̂ᵢ); (3) pilih penduga dengan nilai Mᵢ terkecil bila tidak ada informasi awal tentang lokasi θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Binomial(n, p) dengan n = 36 (√n = 6) dan L₂: MLE p̂ memiliki puncak risiko M₁ = 0,25/36 = 0,00694 (di p = 0,5). Penduga minimax p̃ = (X + 3)/42 memiliki risiko konstan M₂ = 1/[4(6+1)²] = 1/196 = 0,00510 — memangkas risiko terburuk sebesar 26,5%! Latihan: bandingkan risiko maksimum p̂ dan p̃ pada n = 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teorema minimax Bayes menggunakan prior paling tidak menguntungkan (least favorable prior).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5C–5D dan Subbab 16A. Menghubungkan MSE ke keputusan konservatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira risiko terburuk minimax berarti penduga tersebut menang di setiap nilai parameter θ (faktanya di dekat p = 0 atau 1, p̂ selalu lebih baik).</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>E. Menilai pengembalian biaya dari penambahan ukuran sampel n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan biaya pencuplikan c·n dengan risiko pendugaan R(θ, θ̂ₙ) untuk menentukan ukuran sampel ekonomis optimal n*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi biaya total: TC(n) = c·n + k·MSE(n)</li>
    <li>Kasus reguler MSE = σ²/n: solusi optimal n* = σ·√(k/c)</li>
    <li>Dampak penurunan marginal: tambahan sampel berikutnya memberi manfaat semakin kecil</li>
    <li>Perbandingan n* ekonomis terhadap n minimal syarat presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika biaya per sampel adalah c dan fungsi risiko adalah k·σ²/n, maka total biaya TC(n) = cn + kσ²/n diminimalkan pada n* = σ√(k/c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n* ekonomis: (1) tetapkan biaya variabel c per unit sampel; (2) tetapkan nilai biaya galat k per satuan kuadrat deviasi; (3) hitung n* = σ√(k/c) dan bulatkan ke bilangan bulat terdekat yang valid; (4) periksa total biaya TC(n*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya uji destruktif 1 sampel produk adalah c = Rp25.000, sedangkan biaya risiko kuadratik galat taksiran k = Rp10.000.000 per mm² dengan σ = 0,5 mm. Maka n* = 0,5 × √(10.000.000 / 25.000) = 0,5 × √400 = 10 sampel. Total biaya minimum TC(10) = Rp250.000 + Rp250.000 = Rp500.000 (seimbang antara biaya sampling dan biaya risiko!). Latihan: bagaimana perubahan n* jika biaya sampel c naik menjadi Rp100.000?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimalitas desain berurutan (sequential sampling) berada di luar cakupan pengantar S1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16A dan Bab 6E. Menghubungkan langsung ke rancangan sampling di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah sampel karena 'makin besar makin akurat' tanpa menyadari biaya pencuplikan telah melampaui nilai pengurangan risiko.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sifat penduga dan rancangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan hubungan timbal balik antara rancangan pengambilan sampel (ukuran sampel, pencuplikan berstrata, pengelompokan, dan pengacakan) terhadap bias, varians, dan efisiensi penduga yang dihasilkan.</p>

  <details>
  <summary><h3>A. Bias seleksi dan kegagalan rancangan pencuplikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rancangan sampel yang cacat (bias seleksi atau nonrespons) menciptakan bias O(1) yang tidak dapat diperbaiki oleh rumus penduga maupun ukuran sampel besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan bias penduga (sifat rumus) dari bias seleksi (sifat cara mengambil data)</li>
    <li>Contoh nyata bias nonrespons dan bias penyintas (survivorship bias)</li>
    <li>Alasan mengapa n = 100.000 sampel berbias tetap memberi hasil meleset</li>
    <li>Peran pengacakan (randomization) sebagai penjamin model i.i.d.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sampel hanya diambil dari subpopulasi A (proporsi w_A, rerata μ_A) sementara subpopulasi B (proporsi 1−w_A, rerata μ_B) terlewat, maka bias asimtotik adalah B = μ_A − μ = (1 − w_A)(μ_A − μ_B) ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit bias rancangan: (1) periksa kesesuaian kerangka sampel terhadap populasi sasaran; (2) ukur tingkat respons dan bandingkan karakteristik responden awal vs akhir; (3) ingat bahwa mengoreksi n−1 tidak akan pernah menghapus bias seleksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei kepuasan dilakukan melalui formulir opsional. Kelompok puas (80% populasi) hanya 10% yang mengisi (rata-rata skor 8,5), sedangkan kelompok kecewa (20% populasi) 50% yang mengisi (skor 3,0). Maka rata-rata responden adalah [0,08(8,5) + 0,10(3,0)] / 0,18 = 5,44, padahal rata-rata populasi asli adalah 0,8(8,5) + 0,2(3,0) = 7,40 (bias −1,96 poin meski n sangat besar!). Latihan: hitung ulang bias jika tingkat respons kelompok puas naik menjadi 40%.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pembobotan pascastratifikasi dan survei kompleks dibahas lebih dalam di rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2 dan Bab 5E. Menghindari ilusi bahwa teori matematika bisa menyelamatkan data buruk.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah ukuran sampel dari survei sukarela otomatis mengurangi bias hasilnya.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan ukuran sampel n berdasarkan target SE dan RMSE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran sampel minimum n yang diperlukan untuk mencapai target galat baku (SE) atau efisiensi tertentu pada rerata dan proporsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target SE(X̄) ≤ E ⇒ n ≥ (σ/E)²</li>
    <li>Target SE(p̂) ≤ E terburuk ⇒ n ≥ 1/(4E²)</li>
    <li>Pengaruh faktor koreksi populasi hingga (FPC) = (N − n)/(N − 1) saat n/N &gt; 0,05</li>
    <li>Aturan pengali 4× setiap kali target galat E diperkecil separuhnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pencuplikan acak sederhana tanpa pengembalian dari populasi berhingga N: Var(X̄) = [(N−n)/(N−1)] · (σ²/n). Nilai maksimum p(1−p) adalah 0,25 (tercapai di p = 0,5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung n minimal: (1) tetapkan target SE maksimum E; (2) masukkan nilai awal σ (atau p = 0,5 bila tak diketahui); (3) hitung n₀ = σ²/E² (atau 0,25/E²); (4) jika N berhingga dan n₀/N &gt; 0,05, terapkan penyesuaian n = n₀ / [1 + (n₀−1)/N] dan bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ingin menaksir proporsi cacat dengan target SE(p̂) ≤ 0,02. Untuk populasi sangat besar, n₀ = 0,25 / (0,02)² = 625 unit. Apabila ukuran lot produksi hanya N = 1.000 unit, penyesuaian FPC memberi n = 625 / [1 + 624/1000] = 625 / 1,624 = 384,9 → 385 unit! Latihan: hitung n minimal untuk target SE(X̄) ≤ 0,5 jika σ = 4 dan N = 200.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran sampel berbasis lebar selang kepercayaan z_α/2 dibahas lengkap pada Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4A dan Bab 6E. Menghubungkan sifat varians langsung ke perencanaan proyek.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah hasil perhitungan ukuran sampel (misal 384,9 dibulatkan menjadi 384), yang sedikit melanggar syarat SE ≤ target.</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi pencuplikan berstrata dibandingkan acak sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa stratifikasi (memecah populasi ke kelompok homogen) selalu menurunkan atau mempertahankan varians penduga rerata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penduga rerata berstrata: X̄_st = ∑ W_h X̄_h (tak berbias untuk rerata populasi μ)</li>
    <li>Rumus varians berstrata alokasi proporsional vs alokasi Neyman (n_h ∝ N_h σ_h)</li>
    <li>Bukti kualitatif: varians antar-strata dihapuskan dari galat pencuplikan</li>
    <li>Kapan alokasi Neyman jauh lebih efisien (saat σ_h sangat berbeda antar-strata)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan bobot strata W_h = N_h/N, X̄_st = ∑ W_h X̄_h memiliki Var(X̄_st) = ∑ W_h² (σ_h²/n_h) (mengabaikan FPC). Alokasi Neyman meminimalkan varians dengan n_h = n · (W_h σ_h) / ∑(W_j σ_j).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan efisiensi: (1) hitung varians acak sederhana SRS = σ²/n; (2) hitung varians alokasi proporsional Var_prop = (∑W_h σ_h²)/n; (3) hitung alokasi Neyman Var_Ney = (∑W_h σ_h)²/n; (4) bentuk rasio RE = Var_SRS / Var_st.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Populasi terbagi menjadi 2 strata sama besar (W₁ = W₂ = 0,5): strata 1 memiliki μ₁ = 10, σ₁ = 2; strata 2 memiliki μ₂ = 20, σ₂ = 6. Total varians populasi σ² = 0,5(4+36) + 0,25(10−20)² = 20 + 25 = 45. Untuk n = 100: Var(SRS) = 45/100 = 0,450; Var(proporsional) = 20/100 = 0,200 (RE = 2,25×); Var(Neyman, n₁=25, n₂=75) = (0,5·2+0,5·6)²/100 = 16/100 = 0,160 (RE = 2,81×)! Latihan: hitung ulang alokasi Neyman jika W₁ = 0,7 dan W₂ = 0,3.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lengkap pencuplikan survei bertahap banyak (multistage) dibahas pada rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2B dan Bab 4A. Contoh desain elegan yang langsung meningkatkan efisiensi tanpa menambah n.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata polos seluruh data hasil alokasi Neyman (tanpa pembobotan W_h), yang menghasilkan bias besar karena strata bervarians tinggi diambil lebih banyak.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>D. Dampak ketergantungan (korelasi positif) terhadap varians penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembengkakan varians X̄ ketika pengamatan berkorelasi positif (seperti sampel klaster atau deret waktu) dan mendefinisikan ukuran sampel efektif n_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus varians jumlah dengan kovarians: Var(∑Xᵢ) = nσ² + 2∑_{i&lt;j} Cov(Xᵢ, Xⱼ)</li>
    <li>Model korelasi intraklaster konstan ρ: Var(X̄) = (σ²/n)[1 + (n−1)ρ]</li>
    <li>Konsep ukuran sampel efektif n_eff = n / [1 + (n−1)ρ]</li>
    <li>Bahaya ilusi presisi tinggi saat memperlakukan data berkorelasi sebagai i.i.d.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap pasang data dalam satu kelompok memiliki korelasi ρ ≥ 0, maka faktor inflasi varians (Design Effect) adalah DEFF = 1 + (n−1)ρ, sehingga Var(X̄) = DEFF · (σ²/n) dan n_eff = n / DEFF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dampak korelasi: (1) identifikasi apakah data berasal dari pengamatan berulang atau klaster yang sama; (2) estimasi korelasi intraklaster ρ; (3) hitung DEFF dan n_eff; (4) laporkan SE menggunakan σ/√n_eff.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim menguji 20 pengukuran suhu dari satu ruangan setiap 1 detik sehingga korelasi antar-pengukuran sangat tinggi ρ = 0,5. Meskipun n = 20, DEFF = 1 + 19(0,5) = 10,5, sehingga ukuran sampel efektifnya hanya n_eff = 20/10,5 = 1,90 pengamatan independen! Varians X̄ membengkak 10,5× lipat dari rumus i.i.d. Latihan: hitung DEFF dan n_eff untuk kelompok berukuran n = 10 dengan ρ = 0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan korelasi deret waktu ARIMA dibahas pada rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: sifat kovarians (rumpun 02). Mengingatkan pentingnya asumsi kebebasan di Bab 1–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan rumus SE = s/√n pada data berulang berurutan, menghasilkan klaim presisi yang terlalu optimistis.</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi sifat penduga akibat pengacakan dan desain blok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara singkat bagaimana desain berpasangan (blocking) mengurangi varians penduga selisih dua perlakuan dibandingkan desain acak lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan Var(X̄ − Ȳ) pada sampel bebas vs Var(D̄) pada sampel berpasangan</li>
    <li>Identitas Var(X − Y) = σ_X² + σ_Y² − 2 Cov(X, Y)</li>
    <li>Syarat keberhasilan pairing: korelasi positif ρ_XY &gt; 0</li>
    <li>Menjaga keseimbangan ukuran sampel (penghematan n dan biaya)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain berpasangan dengan Dᵢ = Xᵢ − Yᵢ, berlaku Var(D̄) = (σ_X² + σ_Y² − 2ρσ_Xσ_Y)/n. Efisiensi relatif terhadap sampel bebas (σ_X = σ_Y = σ) adalah 1/(1 − ρ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Putuskan penggunaan pairing: (1) pastikan setiap pasangan memang berkorelasi positif kuat (misal objek yang sama sebelum dan sesudah); (2) hitung rasio efisiensi 1/(1−ρ); (3) perhatikan hilangnya derajat bebas untuk uji t bila korelasi sangat rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua metode pengereman diuji pada n = 10 mobil yang sama (korelasi jarak berhenti antar-mobil ρ = 0,80). Var(D̄) = 2σ²(1 − 0,80)/10 = 0,04σ², sedangkan jika diuji pada 20 mobil berbeda (10 per metode) Var = 2σ²/10 = 0,20σ². Desain berpasangan menghasilkan efisiensi 5× lebih tinggi! Latihan: hitung rasio efisiensi jika ρ = 0,50 dan jika ρ = −0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis ANOVA rancangan blok acak lengkap (RCBD) dibahas pada rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17D. Menutup kaitan sifat penduga dan desain sebelum kajian kasus akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasangkan dua subjek secara acak tanpa dasar kesamaan (ρ ≈ 0), sehingga gagal menurunkan varians sekaligus menyia-nyiakan fleksibilitas desain.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus memilih penduga cacat produk</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memandu satu kajian kasus industri terpadu: menaksir tingkat cacat produk (defect rate p) dan cacat jarang per unit (λ) di lini produksi manufaktur dengan membandingkan beberapa penduga kandidat melalui Bias, Varians, MSE, konsistensi, kecukupan, dan fungsi kerugian asimetris.</p>

  <details>
  <summary><h3>A. Perumusan masalah produksi dan parameter sasaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan populasi lot produksi, parameter proporsi cacat p, asumsi model Binomial vs Poisson, serta batasan toleransi mutu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deskripsi kasus: audit lini perakitan komponen elektronik (lot N = 10.000, sampel n = 50)</li>
    <li>Parameter sasaran: proporsi cacat p ∈ (0, 0,10] dan pendekatan cacat langka λ = np</li>
    <li>Verifikasi asumsi independensi dan kestabilan proses (bebas drift/klaster)</li>
    <li>Kapan model Hipergeometrik perlu dipakai menggantikan Binomial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak X menyatakan jumlah unit cacat dalam sampel berukuran n = 50. Karena rasio sampling n/N = 50/10.000 = 0,005 &lt; 0,05, model X ~ Binomial(50, p) memberikan hampiran sangat akurat bagi Hipergeometrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist awal kajian kasus: (1) tetapkan definisi operasional unit cacat (lulus/gagal); (2) pastikan sampel diambil secara acak merata sepanjang shift (menghindari bias seleksi); (3) periksa apakah n/N &lt; 0,05 sebelum menyederhanakan ke Binomial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada shift pagi diambil acak n = 50 unit dari lot N = 10.000 unit dan ditemukan x = 1 unit cacat. Taksiran awal proporsi cacat adalah p̂ = 1/50 = 0,02 (2%). Sebelum melompat ke kesimpulan, perlu dibandingkan bagaimana beberapa penduga bekerja pada nilai cacat langka (p = 0,005; 0,02; 0,05). Latihan: hitung nilai faktor koreksi populasi hingga FPC untuk n = 50 dan N = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol penerimaan sampel lot AQL/LTPD dibahas lengkap pada rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: seluruh Bab 1–17. Mengawali alur keputusan terpadu Bab 18B–18F.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil seluruh 50 unit sampel dari 1 kotak kemasan di awal shift, melanggar asumsi pencuplikan acak dan menimbulkan korelasi intraklaster.</p>

  <p><strong>Sumber:</strong> Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</p>

  </details>

  <details>
  <summary><h3>B. Kandidat penduga dan verifikasi statistik cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan empat penduga kandidat proporsi cacat (MLE, Bayes seragam, Jeffreys, minimax) serta memastikan seluruhnya hanya bergantung pada statistik cukup X.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat 1 (MLE/UMVUE): p̂ = X/n = X/50</li>
    <li>Kandidat 2 (Laplace/Bayes seragam): p̃₁ = (X + 1)/(n + 2) = (X + 1)/52</li>
    <li>Kandidat 3 (Jeffreys): p̃₂ = (X + 0,5)/(n + 1) = (X + 0,5)/51</li>
    <li>Kandidat 4 (Minimax kuadratik): p̃₃ = (X + √n/2)/(n + √n) ≈ (X + 3,5355)/57,071</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Binomial(50, p), X = ∑ᵢ₌₁⁵⁰ Iᵢ adalah statistik cukup lengkap bagi p. Keempat kandidat berbentuk linier (X + a)/(n + 2a) dengan a ∈ {0; 0,5; 1; 3,5355}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sifat awal: (1) pastikan semua kandidat merupakan fungsi X saja (memenuhi prinsip kecukupan); (2) pastikan semua konsisten karena Bias = a(1−2p)/(n+2a) → 0 dan Var → 0 saat n → ∞; (3) catat hasil taksiran numerik untuk data x = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data aktual x = 1 dari n = 50: MLE p̂ = 0,0200 (2,00%); Jeffreys p̃₂ = 1,5/51 = 0,0294 (2,94%); Laplace p̃₁ = 2/52 = 0,0385 (3,85%); Minimax p̃₃ = 4,5355/57,071 = 0,0795 (7,95% — hampir 4× lipat dari MLE!). Latihan: hitung taksiran keempat penduga jika ditemukan x = 0 unit cacat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap mengapa Jeffreys optimal pada model entropi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7B dan Bab 10D. Memperlihatkan selisih praktis yang mengejutkan pada kasus x = 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai penduga minimax secara membabi buta pada lini produksi berkualitas tinggi (p kecil), sehingga melebih-lebihkan taksiran cacat hampir 4× lipat.</p>

  <p><strong>Sumber:</strong> DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi Bias, Varians, dan kurva MSE pada rentang cacat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara eksak Bias, Varians, MSE, dan RMSE keempat kandidat pada tiga skenario nyata produksi: p = 0,005, p = 0,020, dan p = 0,050.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksak Bias = a(1 − 2p)/(50 + 2a) dan Var = 50p(1−p)/(50 + 2a)²</li>
    <li>Evaluasi skenario p = 0,005 (mutu sangat tinggi)</li>
    <li>Evaluasi skenario p = 0,020 (mutu standar)</li>
    <li>Evaluasi skenario p = 0,050 (proses bermasalah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MSE(p_a; p) = [50p(1−p) + a²(1−2p)²] / (50 + 2a)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun perhitungan sistematis per titik p: (1) hitung pembilang 50p(1−p) dan a²(1−2p)²; (2) bagi dengan (50+2a)²; (3) bandingkan RMSE = √MSE keempat kandidat dalam satuan persen (%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 0,020 (50p(1−p) = 0,9800; 1−2p = 0,96): MLE p̂ memberi Bias = 0, MSE = 0,9800/2500 = 0,000392 (RMSE = 1,98%). Jeffreys p̃₂ memberi Bias = +0,0094, MSE = (0,98+0,2304)/2601 = 0,000465 (RMSE = 2,16%). Laplace p̃₁ memberi Bias = +0,0185, MSE = (0,98+0,9216)/2704 = 0,000703 (RMSE = 2,65%). Minimax p̃₃ memberi MSE konstan 1/[4(√50+1)²] = 0,003835 (RMSE = 6,19%). Pada p = 0,020, MLE menang mutlak! Latihan: hitung MSE keempat kandidat pada p = 0,050.</p>

  <h4>Batas Cakupan</h4>
  <p>Interval kepercayaan untuk proporsi sangat kecil (Clopper–Pearson / Rule of Three) dibahas pada Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A dan Bab 10D. Menyediakan bukti numerik tegas dalam pemilihan penduga.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penduga ber-bias Bayes selalu menurunkan MSE di semua nilai p tanpa memeriksa besarnya suku kuadrat bias a²(1−2p)² saat p dekat 0.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

  <details>
  <summary><h3>D. Analisis kerugian asimetris akibat cacat lolos ke pelanggan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan pertimbangan risiko finansial asimetris ketika meleset menaksir cacat lebih rendah (under-estimate) lebih mahal daripada meleset lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario kerugian: meloloskan 1% cacat tersembunyi merugikan c_u = Rp10 juta per lot</li>
    <li>Skenario kerugian: menaksir terlalu tinggi (inspeksi ekstra) hanya merugikan c_o = Rp2 juta per 1%</li>
    <li>Rasio kritis q = 10/(10+2) = 0,833</li>
    <li>Mengapa pada situasi asimetris ini Jeffreys atau batas atas konservatif bisa masuk akal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan risiko asimetris L(p, p̂) = c_u(p − p̂)₊ + c_o(p̂ − p)₊, bias positif ringan dari penduga seperti Jeffreys (+0,94% pada p = 2%) dapat berfungsi sebagai bantalan keamanan terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi risiko: (1) hitung ekspektasi kerugian tiap kandidat menggunakan simulasi atau hampiran Normal; (2) perhatikan bahwa meskipun MLE menang di L₂ (MSE), ia memiliki peluang ~50% menghasilkan under-estimate (bahkan saat x = 0 memberi p̂ = 0%); (3) bandingkan apakah p̃₂ atau aturan keputusan terkalibrasi memberi total biaya diharapkan lebih rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat cacat benar p = 0,020 dan n = 50, peluang teramati X = 0 adalah (0,98)⁵⁰ = 0,3642 (36,4%!). Jika manajemen menggunakan MLE polos, lebih dari sepertiga waktu mereka akan melaporkan 'tingkat cacat 0,00%' dan membatalkan inspeksi ekstra. Sebaliknya Jeffreys p̃₂ melaporkan 0,5/51 = 0,98% saat X = 0, mencegah rasa aman palsu. Latihan: hitung peluang P(X = 0) pada n = 50 saat p = 0,005 dan p = 0,050.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pengendalian kualitas bayesian penuh (optimal acceptance sampling) berada di rumpun 06 dan 07.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16C dan Subbab 18C. Memperlihatkan bagaimana metrik teknis dan bisnis saling melengkapi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil x = 0 dari n = 50 sampel sebagai bukti bahwa lot produksi 100% bebas cacat (padahal P(X=0 | p=2%) mencapai 36,4%!).</p>

  <p><strong>Sumber:</strong> Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</p>

  </details>

  <details>
  <summary><h3>E. Rancangan peningkatan ukuran sampel untuk target presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan berapa besar sampel n yang harus dinaikkan apabila manajemen menginginkan RMSE(p̂) ≤ 0,5% pada tingkat cacat p ≈ 0,02.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target RMSE(p̂) ≤ 0,005 di p ≈ 0,02</li>
    <li>Perhitungan n = p(1−p) / RMSE² = 0,0196 / 0,000025 = 784 unit</li>
    <li>Penerapan faktor koreksi populasi hingga FPC untuk lot N = 10.000</li>
    <li>Evaluasi pengembalian biaya vs uji sampel tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Binomial dengan target presisi RMSE = √[p(1−p)/n] ≤ E, ukuran sampel awal adalah n₀ = p(1−p)/E². Penyesuaian populasi hingga: n = n₀ / [1 + (n₀−1)/N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kebutuhan sampel: (1) masukkan perkiraan awal p = 0,02 dan target E = 0,005; (2) hitung n₀ = 0,0196/0,000025 = 784; (3) terapkan FPC untuk N = 10.000 sehingga n = 784 / 1,0783 = 727,0 → 728 unit; (4) bandingkan penghematan biaya terhadap risiko cacat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya inspeksi 1 unit adalah Rp5.000, menaikkan sampel dari n = 50 (Rp250.000) ke n = 728 (Rp3.640.000) menelan biaya tambahan Rp3,39 juta per lot. Bila biaya galat 1% cacat jauh di atas angka tersebut, peningkatan sampel layak; bila tidak, pertahankan sampel moderat dengan inspeksi berkala. Latihan: hitung n minimal jika target dilonggarkan ke RMSE ≤ 1,0% pada p = 0,02 dan N = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan inspeksi berurutan (sequential sampling).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16E dan Bab 17B. Menghubungkan langsung kualitas penduga ke keputusan operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus terburuk p = 0,5 untuk menghitung n saat data historis yakin p ≤ 0,05, sehingga ukuran sampel membengkak tidak perlu hingga 4×–10× lipat.</p>

  <p><strong>Sumber:</strong> Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis keputusan akhir dan laporan audit kualitas penduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun laporan akhir pemilihan penduga cacat produk yang memadukan seluruh kriteria teknis Buku 11 serta memetakan langkah lanjutan ke Buku 12–13 dan rumpun 04.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan utama: gunakan MLE p̂ = X/n untuk pelaporan akurat tak berbias dan evaluasi MSE pada p ∈ (0, 0,10]</li>
    <li>Pendamping wajib: laporkan pula p̃₂ (Jeffreys) atau batas atas risiko bila X = 0 agar terhindar dari ilusi nol cacat</li>
    <li>Larangan eksplisit: hindari minimax p̃₃ untuk estimasi proporsi cacat rendah</li>
    <li>Jembatan estafet ke buku berikutnya: membangun selang kepercayaan untuk p (Buku 12–13) dan uji hipotesis penerimaan lot (rumpun 04)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format sintesis akhir mencakup: (1) definisi θ dan model; (2) kandidat penduga; (3) tabel ringkasan Bias, Var, MSE, RMSE; (4) pemeriksaan asumsi dan risiko asimetris; (5) keputusan dan tindak lanjut inferensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup kajian kasus dengan verifikasi 4 langkah: (1) pastikan semua angka (p̂, p̃₁, p̃₂, p̃₃, MSE, RMSE) konsisten; (2) nyatakan keterbatasan bila n = 50; (3) tuliskan rekomendasi aksi untuk dua kasus (x = 0 dan x ≥ 1); (4) rujuk pembaca ke Buku 12–13 untuk kuantifikasi selang kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesimpulan laporan untuk lot N = 10.000, n = 50, x = 1: laporkan taksiran titik utama p̂ = 2,00% (tak berbias, RMSE = 1,98% pada p = 2%), disertai catatan kehati-hatian bahwa saat p = 2% peluang x = 0 adalah 36,4% sehingga taksiran pembanding Jeffreys p̃₂ = 2,94% digunakan sebagai alarm konservatif internal. Latihan mandiri: susun sintesis akhir 1 paragraf serupa untuk lini produksi dengan n = 100 dan x = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus selang kepercayaan Wilson/Clopper–Pearson maupun uji proporsi satu arah (dibahas pada Buku 12–13 dan rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18A–18E. Menutup seluruh rangkaian 18 bab Blueprint Buku 11 secara utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakhiri analisis hanya dengan satu angka '2%' tanpa menyatakan ukuran sampel n, potensi galat RMSE, maupun peringatan ketidakpastian saat cacat langka.</p>

  <p><strong>Sumber:</strong> Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Casella, G., &amp; Berger, R. L. (2024). Statistical Inference (ed. ke-2, cetak ulang). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</li>
  <li>Wackerly, D. D., Mendenhall, W., III, &amp; Scheaffer, R. L. (2008). Mathematical Statistics with Applications (ed. ke-7). Cengage Learning. ISBN 978-0-495-11081-1.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). Introduction to Mathematical Statistics (ed. ke-8). Pearson. ISBN 978-0-13-468699-8.</li>
  <li>DeGroot, M. H., &amp; Schervish, M. J. (2012). Probability and Statistics (ed. ke-4). Pearson. ISBN 978-0-321-50046-5.</li>
  <li>Rice, J. A. (2007). Mathematical Statistics and Data Analysis (ed. ke-3). Thomson/Brooks/Cole. ISBN 978-0-534-39942-9.</li>
</ul>
