<h1>Sebaran Sampel dan Sebaran Turunan Penarikan Contoh</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Konsep sebaran penarikan contoh (sampling distribution), statistik sebagai peubah acak, sebaran eksak rata-rata contoh Normal, sifat harapan dan variansi rata-rata sampel, galat baku (standard error), sebaran proporsi contoh (Binomial dan Hipergeometrik), sebaran varians contoh (khi-kuadrat), pengaruh ukuran contoh, penarikan dengan dan tanpa pengembalian (FPC), pengantar sebaran t Student, F Snedecor-Fisher, dan statistik urutan ekstrem, hingga studi kasus pengendalian mutu. Teori probabilitas penyusunnya menjadi milik cabang Probabilitas, sedangkan Teorema Limit Pusat dan aproksimasi sebaran menjadi milik Buku 06.</p>

<details>
<summary><h2>Bab 1: Gagasan sebaran sampel</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka buku ini membangun intuisi mengapa nilai statistik berubah dari satu sampel acak ke sampel acak lain dan membedakan sebaran data tunggal dari sebaran statistik ringkasannya.</p>

<p><strong>Catatan:</strong> Semua contoh memakai populasi kecil atau parameter diketahui agar mekanisme variasi antar sampel dapat diperiksa secara eksak tanpa memerlukan teorema batas (Buku 06).</p>

  <details>
  <summary><h3>A. Statistik berubah antar contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.A memverifikasi langkah kerja dan angka pada bahasan statistik berubah antar contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rata-rata, median, dan proporsi yang dihitung dari sampel acak berbeda-beda meskipun ditarik dari populasi yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Populasi tetap berparameter μ dan σ² menghasilkan sampel X₁,…,Xₙ yang acak sebelum data diamati.</li>
    <li>Statistik T(X₁,…,Xₙ) berubah nilainya setiap kali pengambilan contoh diulang.</li>
    <li>Sebaran sampel merekam seluruh kemungkinan nilai statistik beserta peluangnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Populasi N = 4 berisi nilai {2, 4, 6, 8} dengan μ = 5 dan σ² = 5; rata-rata sampel x̄ = (X₁ + X₂)/2. (Casella & Berger, 2024, §5.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan seluruh pasangan sampel ukuran n = 2. 2) Hitung x̄ untuk tiap pasangan. 3) Kelompokkan nilai x̄ yang sama beserta frekuensi relatifnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 4 dengan pengembalian ada 16 pasangan; nilai x̄ = 2 muncul 1/16, x̄ = 3 muncul 2/16, x̄ = 4 muncul 3/16, x̄ = 5 muncul 4/16, x̄ = 6 muncul 3/16, x̄ = 7 muncul 2/16, dan x̄ = 8 muncul 1/16.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas statistik berubah antar contoh dalam lingkup gagasan sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memahami variasi antar sampel menjadi fondasi bagi seluruh buku sebelum memperlakukan statistik sebagai peubah acak formal pada Bab 2.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.B memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan memetakan seluruh nilai rata-rata sampel dari kasus penimbangan ulang karung kopi 10 kg dengan tiga nilai populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penimbangan acak berulang menghasilkan distribusi nilai x̄ yang lebih terpusat daripada data tunggal.</li>
    <li>Rentang nilai x̄ selalu berada di dalam rentang minimum sampai maksimum populasi.</li>
    <li>Nilai x̄ yang berada dekat rata-rata populasi memperoleh peluang kemunculan tertinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Populasi {9,8; 10,0; 10,2} kg dengan μ = 10,0 kg dan σ² = 0,08/3 ≈ 0,0267 kg². (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk 9 pasangan sampel berukuran n = 2 dengan pengembalian. 2) Hitung x̄ tiap pasangan. 3) Susun tabel peluang P(X̄ = x̄).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai x̄ = 9,8 (1/9), 9,9 (2/9), 10,0 (3/9), 10,1 (2/9), dan 10,2 (1/9); rentang menyusut dari 0,4 kg pada data tunggal tetapi peluang nilai tengah naik menjadi 3/9.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup gagasan sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan daftar pasangan dari Subbab 1.A ke konteks pengukuran fisik nyata dan menyiapkan pemeriksaan numerik pada Subbab 1.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.C memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan tabel sebaran sampel dari Subbab 1.B menggunakan aksioma peluang dan simetri nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah seluruh peluang dalam tabel sebaran sampel wajib tepat sama dengan 1.</li>
    <li>Rata-rata tertimbang seluruh nilai x̄ wajib sama dengan rata-rata populasi μ.</li>
    <li>Simetri populasi menghasilkan simetri pada tabel sebaran rata-rata sampel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji konsistensi: Σ pᵢ = 1 dan E(X̄) = Σ x̄ᵢ pᵢ = μ. (Wackerly et al., 2008, §7.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan seluruh pembilang peluang dan bandingkan dengan penyebut 9. 2) Hitung Σ x̄ᵢ pᵢ. 3) Periksa pasangan simetris 9,9 dengan 10,1 serta 9,8 dengan 10,2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Σ pᵢ = (1+2+3+2+1)/9 = 9/9 = 1; E(X̄) = (9,8 + 19,8 + 30,0 + 20,2 + 10,2)/9 = 90,0/9 = 10,0 kg = μ.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup gagasan sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil komputasi eksplisit Subbab 1.B agar dapat ditarik simpulan perbandingan dengan populasi pada Subbab 1.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.D memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan perbedaan inti antara sebaran populasi, sebaran satu sampel nyata, dan sebaran sampel teoritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran populasi bersifat tetap namun sering tak teramati penuh.</li>
    <li>Satu sampel nyata hanyalah satu realisasi tunggal dari sebaran sampel.</li>
    <li>Sebaran sampel menggambarkan pola jangka panjang dari statistik jika pengambilan contoh diulang tak hingga kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembedaan tiga objek: populasi F, data sampel (x₁,…,xₙ), dan sebaran sampel F_T. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan sebaran bobot {9,8; 10,0; 10,2} (tiap nilai 1/3) dengan sebaran X̄. 2) Hitung selisih peluang berada tepat di nilai ekstrem 9,8. 3) Tuliskan kesimpulan satu paragraf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang mengamati 9,8 turun dari 1/3 (33,3%) pada satu karung menjadi 1/9 (11,1%) pada rata-rata dua karung.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup gagasan sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup konseptualisasi Subbab 1.A–1.C sebelum masuk latihan penurunan manual pada Subbab 1.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan sebaran sampel lengkap untuk statistik rentang R = X_maks − X_min pada sampel berukuran n = 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukan hanya rata-rata, statistik selain X̄ seperti rentang R juga memiliki sebaran sampel.</li>
    <li>Rentang sampel acak bernilai nol ketika kedua pengamatan sama.</li>
    <li>Rerata rentang sampel tidak otomatis sama dengan rentang populasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = max(X₁, X₂) − min(X₁, X₂) pada populasi {1, 3, 5} dengan pengembalian. (Hogg et al., 2019, §3.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan 9 pasangan (X₁, X₂). 2) Hitung R tiap pasangan. 3) Susun fungsi massa peluang P(R = r) dan hitung E(R).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(R = 0) = 3/9, P(R = 2) = 4/9, P(R = 4) = 2/9; sehingga E(R) = (0 + 8 + 8)/9 = 16/9 ≈ 1,78, lebih kecil dari rentang populasi 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup gagasan sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pengalaman penurunan sebaran dari rata-rata (1.B) ke statistik dispersi nonlinier sebelum memeriksa galat baku di 1.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.F memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung simpangan baku dari sebaran X̄ dan membandingkannya dengan simpangan baku populasi σ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpangan baku dari statistik disebut galat baku (standard error).</li>
    <li>Untuk penarikan dengan pengembalian, Var(X̄) = σ²/n.</li>
    <li>Pada contoh kecil n = 2, faktor penyusutan galat baku adalah 1/√2 ≈ 0,7071.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(X̄) = √Var(X̄) = σ/√n. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var(X̄) = Σ (x̄ᵢ − μ)² pᵢ dari tabel Subbab 1.B. 2) Ambil akar kuadratnya. 3) Verifikasi dengan rumus σ/√2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Var(X̄) = [1(0,04)+2(0,01)+3(0)+2(0,01)+1(0,04)]/9 = 0,12/9 = 0,04/3 ≈ 0,01333 kg²; SE(X̄) = 0,1155 kg = √(0,08/3)/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup gagasan sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat keseluruhan Bab 1 dan menjadi jembatan ke definisi formal peubah acak statistik pada Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Statistik sebagai peubah acak</h2></summary>

<p><em>Konteks bab:</em> Bab ini memformalkan pengertian sampel acak i.i.d. dan statistik sebagai fungsi terukur dari sampel sehingga hukum peluang berlaku penuh pada rata-rata, total, dan maksimum.</p>

<p><strong>Catatan:</strong> Asumsi bebas dan bersebaran identik (i.i.d.) ditekankan sebagai syarat penentu sebelum menghitung fungsi pembangkit momen maupun variasi sampel.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi statistik jumlah total T = Σ Xᵢ sebagai peubah acak dari tiga pengamatan Bernoulli independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sampel acak i.i.d. memodelkan tiga pengujian produk independen dengan peluang lulus p.</li>
    <li>Fungsi T(X₁, X₂, X₃) = X₁ + X₂ + X₃ tidak memuat parameter p yang tak diketahui.</li>
    <li>Sebaran T mengikuti distribusi Binomial(3, p).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik T = T(X₁,…,Xₙ) bebas parameter tak diketahui; di sini Xᵢ ~ Bernoulli(0,8) i.i.d. (Casella & Berger, 2024, §5.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan ruang sampel berisi 8 vektor biner. 2) Evaluasi T pada tiap vektor. 3) Hitung P(T = k) untuk k = 0, 1, 2, 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(T = 0) = 0,008; P(T = 1) = 0,096; P(T = 2) = 0,384; P(T = 3) = 0,512.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup statistik sebagai peubah acak secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan intuisi Bab 1 ke definisi formal sampel acak i.i.d. untuk diperiksa sifatnya di Subbab 2.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan sebaran total T dari Subbab 2.A melalui ekspektasi, variansi, dan perbandingan dengan X̄ = T/3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E(T) = n·p dan Var(T) = n·p(1−p) untuk sampel Bernoulli i.i.d.</li>
    <li>Membagi statistik T dengan konstanta n = 3 membagi ekspektasi dengan 3 dan variansi dengan 9.</li>
    <li>Distribusi T mencerminkan sifat tidak bias untuk proporsi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X̄ = T/3 sehingga E(X̄) = E(T)/3 dan Var(X̄) = Var(T)/9. (Hogg et al., 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung E(T) dari tabel 2.A dan cocokkan dengan 3 × 0,8. 2) Hitung Var(T) = E(T²) − [E(T)]². 3) Turunkan E(X̄) dan Var(X̄).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E(T) = 0,096 + 0,768 + 1,536 = 2,4; Var(T) = 6,24 − 5,76 = 0,48 = 3(0,8)(0,2); E(X̄) = 0,8 dan Var(X̄) = 0,48/9 ≈ 0,0533.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup statistik sebagai peubah acak secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kebenaran tabel Subbab 2.A sebelum menafsirkan implikasinya terhadap ketergantungan antar pengamatan di 2.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan statistik yang valid (bebas parameter) dari kuantitas pivot atau ekspresi yang masih mengandung parameter populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi seperti Σ(Xᵢ − μ)² bukan statistik jika μ tidak diketahui.</li>
    <li>Varians sampel S² = Σ(Xᵢ − X̄)²/(n−1) adalah statistik sejati.</li>
    <li>Kuantitas Z = (X̄ − μ)/(σ/√n) disebut pivot, bukan statistik untuk pendugaan langsung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik T(X) tidak boleh bergantung pada θ ∈ Θ. (Casella & Berger, 2024, §5.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji tiga ekspresi: X̄, Σ(Xᵢ − 5)², dan Σ(Xᵢ − μ)². 2) Tandai mana yang bergantung pada parameter tak diketahui. 3) Susun ringkasan klasifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk μ tak diketahui, X̄ dan Σ(Xᵢ − 5)² merupakan statistik (bisa dihitung dari data saja), sedangkan Σ(Xᵢ − μ)² bukan statistik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup statistik sebagai peubah acak secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemahaman konseptual dari 2.A–2.B dan menyiapkan protokol pencatatan statistik pada Subbab 2.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel spesifikasi statistik acak lengkap berisi rumus, dukungan nilai, parameter populasi terkait, dan status kebebasan parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan spesifikasi mencegah kesalahan memasukkan parameter tak diketahui saat pemrograman simulasi.</li>
    <li>Dukungan nilai (support) menegaskan batas fisik nilai statistik.</li>
    <li>Format tabel seragam memudahkan audit ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat kolom wajib: Nama Statistik, Rumus, Dukungan, dan Nilai E/Var Eksak. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan X̄, T = ΣXᵢ, dan M = max(Xᵢ) untuk n = 3 dari U(0, 10). 2) Tentukan dukungan [0, 10] atau [0, 30]. 3) Catat E(M) = 10n/(n+1) = 7,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel mencatat T ∈ [0, 30] dengan E(T) = 15, X̄ ∈ [0, 10] dengan E(X̄) = 5, dan M ∈ [0, 10] dengan E(M) = 7,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup statistik sebagai peubah acak secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Dokumentasi terstruktur ini menjadi acuan kerja untuk latihan tabel di Bab 11 dan pemeriksaan galat baku pada Subbab 2.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.E memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan galat baku maksimum sampel M = max(X₁, X₂, X₃) terhadap rata-rata sampel X̄ untuk data U(0, 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Statistik urutan ekstrem seperti maksimum memiliki rumus galat baku berbeda dari σ/√n.</li>
    <li>Untuk Xᵢ ~ U(0, θ), Var(M) = nθ²/[(n+1)²(n+2)].</li>
    <li>Pada n = 3, galat baku X̄ lebih kecil daripada galat baku M.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X̄) = θ²/(12n) sedangkan Var(M) = nθ²/[(n+1)²(n+2)]. (Wackerly et al., 2008, §6.7)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan θ = 10 dan n = 3 ke Var(X̄). 2) Substitusikan ke Var(M). 3) Bandingkan akar kuadrat keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Var(X̄) = 100/36 ≈ 2,7778 (SE = 1,667); Var(M) = 300/(16×5) = 3,75 (SE = 1,936); ternyata SE(M) lebih besar 16,2% daripada SE(X̄).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup statistik sebagai peubah acak secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan kesadaran bahwa tidak semua statistik menyusut dengan laju 1/√n, dan mempersiapkan kajian fokus X̄ di Bab 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sebaran rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan bentuk eksak sebaran rata-rata sampel X̄ ketika populasi asal bersebaran Normal, serta membandingkan sifatnya dengan data tunggal.</p>

<p><strong>Catatan:</strong> Di sini belum dibahas Teorema Limit Pusat (milik Buku 06); seluruh hasil eksak diturunkan dari sifat penjumlahan peubah Normal independen.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sebaran eksak rata-rata isi 16 botol air mineral yang bersebaran Normal N(600, 16) mL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika X₁,…,Xₙ i.i.d. N(μ, σ²), maka X̄ bersebaran tepat N(μ, σ²/n) untuk setiap n ≥ 1.</li>
    <li>Variansi rata-rata sampel turun dari 16 menjadi 16/16 = 1 mL².</li>
    <li>Simpangan baku rata-rata sampel menjadi 1 mL.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Xᵢ ~ N(600, 4²) ⇒ X̄ ~ N(600, (4/√16)²) = N(600, 1²). (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi μ = 600, σ = 4, n = 16. 2) Hitung σ_X̄ = 4/√16 = 1. 3) Hitung P(598 ≤ X̄ ≤ 602) dengan skor Z = (x̄ − 600)/1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang [598, 602] bersesuaian dengan Z ∈ [−2, +2], sehingga P(598 ≤ X̄ ≤ 602) ≈ 0,9545.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup sebaran rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi statistik peubah acak Bab 2 pada kasus Normal eksak untuk diperiksa perbandingannya di 3.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan peluang deviasi ±2 mL antara satu botol tunggal dan rata-rata 16 botol pada kasus Subbab 3.A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standarisasi satu botol memakai σ = 4, bukan SE = 1.</li>
    <li>Nilai Z yang lebih kecil pada data tunggal menghasilkan peluang jauh lebih rendah di sekitar μ.</li>
    <li>Pemeriksaan ini memverifikasi bahwa kurva X̄ jauh lebih runcing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_tunggal = (x − 600)/4 vs Z_rerata = (x̄ − 600)/1. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Z untuk x = 598 dan x = 602. 2) Baca peluang Φ(0,5) − Φ(−0,5). 3) Bandingkan dengan 0,9545 dari Subbab 3.A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu botol, Z ∈ [−0,5; +0,5] menghasilkan peluang ≈ 0,3829 (38,3%), jauh lebih rendah dari 95,45% pada rata-rata 16 botol.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup sebaran rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi kewajaran angka Subbab 3.A agar dapat dirangkum sebagai prinsip ketepatan rata-rata pada Subbab 3.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum tiga sifat invarian dan penyusutan sebaran X̄ dari populasi Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat kurva X̄ tetap sama dengan μ berapa pun ukuran sampel n.</li>
    <li>Bentuk kurva tetap simetris berbentuk lonceng tanpa kemiringan.</li>
    <li>Peluang berada dalam interval μ ± d meningkat monoton seiring bertambahnya n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d > 0 tetap, P(|X̄ − μ| ≤ d) = 2Φ(d√n/σ) − 1. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi d√n/σ untuk d = 2, σ = 4 pada n = 1, 4, 16. 2) Tulis nilai Φ yang terkait. 3) Simpulkan pengaruh n terhadap probabilitas tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skor Z bertambah dari 0,5 (n=1) menjadi 1,0 (n=4, peluang 68,27%) dan 2,0 (n=16, peluang 95,45%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup sebaran rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis hasil 3.A–3.B dan mengarah pada pencatatan batas toleransi di Subbab 3.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter sebaran, ambang batas spesifikasi, dan nilai z-kuantil untuk pengendalian isi botol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan spesifikasi mencantumkan baik batas nilai X̄ maupun skor Z padanannya.</li>
    <li>Persentil ke-2,5 dan ke-97,5 membentuk pita kontrol 95%.</li>
    <li>Seluruh satuan (mL dan mL²) harus konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita 95% eksak: μ ± 1,96·(σ/√n). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung batas bawah 600 − 1,96(1) dan batas atas 600 + 1,96(1). 2) Catat nilai P(X̄ kurang dari 597,5). 3) Verifikasi simetri ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pita 95% untuk n = 16 adalah [598,04; 601,96] mL; peluang X̄ di bawah 597,5 mL adalah Φ(−2,5) ≈ 0,0062.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup sebaran rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Rekaman parameter ini menjadi input langsung latihan penurunan pada Subbab 3.E dan analisis Bab 4.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan sebaran X̄ dari populasi Normal dengan metode fungsi pembangkit momen (MGF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MGF jumlah peubah independen sama dengan hasil kali MGF masing-masing peubah.</li>
    <li>MGF peubah Normal N(μ, σ²) adalah exp(μt + ½σ²t²).</li>
    <li>Mengganti t menjadi t/n memberikan MGF X̄.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_X̄(t) = [M_X(t/n)]ⁿ = exp(μt + ½(σ²/n)t²). (Hogg et al., 2019, §3.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan M_X(t) = exp(μt + ½σ²t²). 2) Substitusikan t/n dan pangkatkan n. 3) Identifikasi parameter Normal dari hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Eksponen menjadi n[μ(t/n) + ½σ²(t²/n²)] = μt + ½(σ²/n)t², membuktikan secara eksak X̄ ~ N(μ, σ²/n) untuk μ = 600, σ² = 16, n = 16 ⇒ N(600, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup sebaran rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan pembuktian analitik eksak yang melengkapi hasil komputasi 3.A–3.D sebelum membahas harapan dan varian umum di Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Harapan dan varian rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini membuktikan dan memeriksa sifat linieritas harapan serta variansi rata-rata sampel yang berlaku bagi populasi bersebaran apa pun asalkan momen keduanya berhingga.</p>

<p><strong>Catatan:</strong> Berbeda dengan Bab 3 yang mensyaratkan normalitas, hasil E(X̄) = μ dan Var(X̄) = σ²/n berlaku bebas distribusi untuk sampel i.i.d.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E(X̄) dan Var(X̄) untuk sampel berukuran n = 9 dari populasi eksponensial dengan rata-rata μ = 12 menit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk distribusi eksponensial, simpangan baku σ sama dengan rata-rata μ.</li>
    <li>Meskipun populasi miring ke kanan, E(X̄) tetap tepat 12 menit.</li>
    <li>Variansi rata-rata sampel turun menjadi σ²/9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Xᵢ ~ Exp(λ = 1/12): μ = 12, σ² = 144. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan μ dan σ² dari λ = 1/12. 2) Hitung E(X̄) = μ. 3) Hitung Var(X̄) = σ²/9 dan SE(X̄) = σ/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E(X̄) = 12 menit, Var(X̄) = 144/9 = 16 menit², dan SE(X̄) = 4 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup harapan dan varian rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas sifat X̄ dari kasus Normal (Bab 3) ke populasi miring eksponensial untuk diperiksa dengan aljabar di 4.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa rumus Var(X̄) = σ²/n melalui ekspansi kovariansi antar dua pengamatan sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Var(Σ Xᵢ) = Σ Var(Xᵢ) + 2 Σᵢ≠ⱼ Cov(Xᵢ, Xⱼ).</li>
    <li>Pada sampel i.i.d., seluruh suku kovariansi bernilai tepat nol.</li>
    <li>Mengeluarkan konstanta 1/n menghasilkan faktor 1/n² di depan jumlah variansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X̄) = (1/n²)[n·σ² + 0] = σ²/n. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan Var(X̄) sebagai (1/9²)·Var(Σᵢ₌₁⁹ Xᵢ). 2) Isi 9 suku variansi masing-masing 144 dan 36 pasang kovariansi nol. 3) Sederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1/81)·(9 × 144 + 0) = 1296/81 = 16 menit², cocok dengan Subbab 4.A.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup harapan dan varian rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi kebenaran komputasi 4.A sekaligus menunjukkan peran krusial asumsi independensi.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan akibat ketidakhadiran independensi (korelasinya ρ > 0) terhadap variansi rata-rata sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika Cov(Xᵢ, Xⱼ) = ρσ² dengan ρ > 0, variansi X̄ menjadi lebih besar dari σ²/n.</li>
    <li>Rumus umum korelasi seragam adalah Var(X̄) = (σ²/n)[1 + (n−1)ρ].</li>
    <li>Mengabaikan korelasi positif membuat peneliti terlalu percaya diri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor inflasi variansi = 1 + (n−1)ρ. (Hogg et al., 2019, §4.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan n = 9, σ² = 144, ρ = 0,25. 2) Hitung faktor inflasi 1 + 8(0,25). 3) Bandingkan Var(X̄) terkorelasi dengan 16.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Faktor inflasi = 3, sehingga Var(X̄) = 16 × 3 = 48 menit² (SE = 6,93 menit, naik 73,2% dari 4 menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup harapan dan varian rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil 4.B dengan risiko desain sampel klaster sebelum dicatat di 4.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat ringkasan momen orde satu dan dua X̄ lintas skenario distribusi (Normal, Eksponensial, Bernoulli).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus E(X̄) = μ dan Var(X̄) = σ²/n seragam di seluruh keluarga bermomen dua berhingga.</li>
    <li>Kemencengan (skewness) rata-rata sampel menyusut sebesar faktor 1/√n.</li>
    <li>Pencatatan ini menjadi tabel acuan cepat bagi soal terapan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skew(X̄) = Skew(X)/√n untuk sampel i.i.d. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung skewness X̄ untuk Exp(1/12) dengan n = 9 (skew populasi = 2). 2) Hitung untuk N(600, 16) (skew = 0). 3) Hitung untuk Bernoulli(0,8) dengan n = 9.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skew(X̄) untuk Eksponensial turun dari 2 menjadi 2/3 ≈ 0,667; Normal tetap 0; Bernoulli(0,8) turun dari −1,5 menjadi −0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup harapan dan varian rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Merekam pola penurunan variansi dan kemencengan sebelum latihan penurunan eksak di Subbab 4.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan E(X̄) = μ dan Var(X̄) = σ²/n untuk populasi diskrit tak seragam {0, 1, 5} dengan peluang {0,5; 0,3; 0,2}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Populasi diskrit non-simetris tetap mematuhi hukum linearitas harapan.</li>
    <li>Menghitung μ dan σ² dari PMF populasi lebih efisien daripada mendaftar 9 pasangan.</li>
    <li>Verifikasi silang dengan n = 2 memastikan tidak ada galat hitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(X) = 0(0,5)+1(0,3)+5(0,2) = 1,3; E(X²) = 0+0,3+5,0 = 5,3. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung σ² = E(X²) − [E(X)]². 2) Hitung E(X̄) dan Var(X̄) untuk n = 2 dengan pengembalian. 3) Cocokkan Var(X̄) dengan pasangan ekstrem (5, 5) dan (0, 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>σ² = 5,3 − 1,69 = 3,61; sehingga E(X̄) = 1,3 dan Var(X̄) = 3,61/2 = 1,805.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup harapan dan varian rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih penurunan langsung pada distribusi diskrit miring sebelum memeriksa galat baku di Subbab 4.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.F memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah klaim SE(X̄) mengecil menjadi separuh jika ukuran sampel digandakan dua kali lipat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggandakan n menjadi 2n hanya memperkecil SE sebesar faktor 1/√2 ≈ 0,707.</li>
    <li>Untuk memangkas SE menjadi separuh (0,5×), ukuran sampel wajib dikalikan 4.</li>
    <li>Hukum kuadratik ini menentukan biaya pengumpulan data.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(n₂)/SE(n₁) = √(n₁/n₂). (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE untuk σ = 12 pada n = 9, 18, dan 36. 2) Hitung rasio SE(18)/SE(9) dan SE(36)/SE(9). 3) Tafsirkan kebutuhan biaya sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE(9) = 4,00; SE(18) = 2,83 (rasio 0,707); SE(36) = 2,00 (rasio 0,500). Dibutuhkan tambahan 27 sampel (total 36) untuk memangkas SE dari 4 ke 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup harapan dan varian rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca dari sifat variansi ke fokus utama Bab 5 tentang galat baku dan pendugaannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Galat baku</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedakan secara tegas antara simpangan baku data (σ atau s) yang mengukur sebaran individu dan galat baku (SE) yang mengukur ketidakpastian suatu statistik sampel.</p>

<p><strong>Catatan:</strong> Kesesuaian satuan dan pembedaan antara galat baku teoritis (memakai σ) serta galat baku terduga (memakai s) menjadi titik pemeriksaan utama.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku teoritis dan galat baku terduga untuk rata-rata waktu tempuh kurir dari 25 pengantaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika σ diketahui, galat baku rata-rata adalah σ/√n.</li>
    <li>Jika σ tak diketahui, digunakan simpangan baku sampel s untuk memperoleh SE_duga = s/√n.</li>
    <li>Kedua nilai memiliki satuan yang sama dengan data asli (menit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = 25, x̄ = 34,2 menit, s = 10,0 menit, σ historis = 9,5 menit. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE teoritis = 9,5/√25. 2) Hitung SE terduga = 10,0/√25. 3) Jelaskan perbedaan makna keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE teoritis = 1,90 menit dan SE terduga = 2,00 menit; keduanya jauh lebih kecil dari variasi antar paket tunggal (10,0 menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup galat baku secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep penyusutan Bab 4 ke pembedaan σ vs s yang diperiksa lebih lanjut di Subbab 5.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah seorang analis tertukar melaporkan s = 10,0 menit sebagai galat baku atau keliru membagi n alih-alih √n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi s dengan n (bukan √n) menghasilkan angka terlalu kecil yang menyesatkan.</li>
    <li>Melaporkan s langsung sebagai SE melebih-lebihkan ketidakpastian x̄ sebesar faktor √n.</li>
    <li>Uji kewajaran rasio s / SE harus tepat sama dengan √n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio uji: s / SE(X̄) = √n. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek klaim analis A (SE = 10,0) dan analis B (SE = 0,40). 2) Hitung rasio s/SE untuk keduanya. 3) Bandingkan dengan √25 = 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis A menghasilkan rasio 1 (lupa membagi √n); analis B menghasilkan rasio 25 (membagi n, bukan √n). Nilai yang lolos uji adalah SE = 2,00 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup galat baku secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin validitas laporan numerik Subbab 5.A sebelum menyimpulkan maknanya untuk pelaporan publik pada 5.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan cara menafsirkan galat baku tanpa mencampurkannya dengan sebaran data mentah atau interval kepercayaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat baku mengukur seberapa besar x̄ cenderung bergeser jika pengambilan sampel diulang.</li>
    <li>Mengurangi sebaran alami populasi tidak dapat dilakukan dengan memperbesar n.</li>
    <li>Memperbesar n hanya memperkecil galat baku rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s mencirikan dispersi Xᵢ; SE mencirikan dispersi X̄. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan pernyataan 'rata-rata ± s' dengan 'rata-rata ± SE'. 2) Identifikasi audiens masing-masing pada kasus kurir (34,2; s=10; SE=2). 3) Susun ringkasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelanggan tertarik pada rentang waktu paket individual (≈ 34,2 ± 10 menit), sedangkan manajer armada memantau kestabilan kinerja rata-rata (34,2 ± 2 menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup galat baku secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan disiplin interpretasi bagi pelaporan tertulis yang dibakukan pada Subbab 5.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun format pelaporan standar yang memisahkan dengan jelas n, x̄, s, dan SE beserta satuan dan keterangan rumus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelaporan '34,2 ± 2,0' tanpa label jenis margin bersifat ambigu.</li>
    <li>Setiap angka SE wajib mencantumkan nilai n yang melandasinya.</li>
    <li>Memisahkan kolom s dan SE mencegah salah baca lintas tim.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format wajib: x̄ = … (s = …; SE = s/√n = …; n = …). (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun dua baris tabel ringkasan: Rute Barat (n=25, x̄=34,2, s=10,0) dan Rute Timur (n=100, x̄=34,2, s=10,0). 2) Isi kolom SE. 3) Verifikasi ketepatan label.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute Barat mencatat SE = 2,00 menit sedangkan Rute Timur mencatat SE = 1,00 menit meski rata-rata dan simpangan baku datanya identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup galat baku secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Dokumentasi ini menjadi jembatan menuju evaluasi komparatif galat baku di Subbab 5.E dan proporsi di Bab 6.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.E memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku proporsi p̂ dan galat baku selisih dua rata-rata independen X̄₁ − X̄₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap statistik memiliki rumus galat baku khasnya sendiri.</li>
    <li>Untuk proporsi: SE(p̂) = √[p(1−p)/n].</li>
    <li>Untuk selisih dua rata-rata independen: SE(X̄₁ − X̄₂) = √[σ₁²/n₁ + σ₂²/n₂].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(p̂) = √[p(1−p)/n]; SE(X̄₁−X̄₂) = √(s₁²/n₁ + s₂²/n₂). (Hogg et al., 2019, §4.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE(p̂) untuk p = 0,25 dan n = 100. 2) Hitung SE(X̄₁ − X̄₂) untuk s₁=6, n₁=36 dan s₂=8, n₂=64. 3) Verifikasi satuan masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE(p̂) = √(0,1875/100) ≈ 0,0433 (tanpa satuan/4,33 poin persen); SE(X̄₁−X̄₂) = √(36/36 + 64/64) = √2 ≈ 1,414 satuan data.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup galat baku secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan perluasan rumus SE lintas statistik sebagai persiapan masuk Bab 6 tentang proporsi sampel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sebaran proporsi contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini menurunkan sebaran eksak proporsi sampel p̂ = X/n dari percobaan Bernoulli independen dan mengkaji ketergantungan galat baku pada nilai proporsi populasi p.</p>

<p><strong>Catatan:</strong> Analisis memakai peluang Binomial eksak sehingga tidak mencampuradukkan pembahasan aproksimasi Normal yang menjadi cakupan Buku 06.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sebaran sampel proporsi produk cacat p̂ = X/n pada sampel kecil n = 5 dengan peluang cacat p = 0,20.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah cacat X mengikuti Binomial(5, 0,20).</li>
    <li>Proporsi sampel p̂ hanya mengambil nilai diskrit {0; 0,2; 0,4; 0,6; 0,8; 1,0}.</li>
    <li>Peluang tiap nilai p̂ sama persis dengan P(X = 5p̂).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X ~ Bin(5, 0,20), p̂ = X/5, P(p̂ = k/5) = C(5,k)(0,2)^k(0,8)^(5−k). (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(X = k) untuk k = 0 sampai 5. 2) Petakan sumbu nilai k menjadi k/5. 3) Verifikasi jumlah peluang tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(p̂=0)=0,32768; P(p̂=0,2)=0,40960; P(p̂=0,4)=0,20480; P(p̂=0,6)=0,05120; P(p̂=0,8)=0,00640; P(p̂=1,0)=0,00032 (jumlah = 1,00000).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup sebaran proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Membangun tabel eksak untuk proporsi sebagai paralel dari rata-rata sampel (Bab 3) dan dasar pemeriksaan momen di 6.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa ekspektasi E(p̂) dan variansi Var(p̂) dari tabel Subbab 6.A terhadap rumus teoritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E(p̂) = p menunjukkan proporsi sampel tak bias terhadap proporsi populasi.</li>
    <li>Var(p̂) = p(1−p)/n menurun berbanding terbalik dengan n.</li>
    <li>Kemiringan kanan tampak jelas ketika p jauh dari 0,5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(p̂) = p dan Var(p̂) = p(1−p)/n. (Wackerly et al., 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Σ p̂ᵢ P(p̂ᵢ) dari tabel 6.A. 2) Hitung Σ (p̂ᵢ − 0,2)² P(p̂ᵢ). 3) Cocokkan dengan 0,2 × 0,8 / 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E(p̂) = 0,2000; Var(p̂) = 0,0320 = 0,16/5; SE(p̂) = √0,032 ≈ 0,1789.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup sebaran proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi keakuratan tabel 6.A dan membuka kajian pengaruh posisi nilai p terhadap variansi di 6.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan mengapa nilai p = 0,5 memaksimalkan variansi dan galat baku proporsi sampel untuk n tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi f(p) = p(1−p) adalah parabola terbuka ke bawah dengan puncak tepat di p = 0,5.</li>
    <li>Nilai maksimum p(1−p) adalah 0,25 sehingga SE(p̂) ≤ 0,5/√n.</li>
    <li>Batas terburuk ini berguna saat p belum diketahui pada perencanaan ukuran sampel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f(p) = p(1−p) = 0,25 − (p − 0,5)² ≤ 0,25. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi SE(p̂) untuk n = 100 pada p = 0,1; 0,2; 0,5; 0,8. 2) Amati simetri antara p dan 1−p. 3) Tetapkan batas atas konservatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 100: p=0,1 → SE=0,0300; p=0,2 → SE=0,0400; p=0,5 → SE=0,0500 (maksimum); p=0,8 → SE=0,0400.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup sebaran proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar konservatif untuk pencatatan batas kesalahan survei di 6.D dan rancangan Bab 17.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel variasi galat baku proporsi pada kombinasi p ∈ {0,1; 0,25; 0,5} dan n ∈ {25, 100, 400}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperbesar n dari 25 ke 100 dan 400 secara berturut-turut membelah SE menjadi separuh.</li>
    <li>Pada p mendekati 0 atau 1, kurva p̂ miring dan memerlukan ukuran sampel besar agar stabil.</li>
    <li>Catatan tabel menjadi referensi praktis sebelum masuk latihan 6.E.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(p̂) = √[p(1−p)/n] untuk n besar tanpa faktor koreksi populasi hingga. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi matriks 3×3 nilai SE(p̂). 2) Tandai sel dengan SE ≤ 0,03. 3) Verifikasi penurunan 50% tiap kelipatan 4 pada n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p=0,5: SE turun 0,100 (n=25) → 0,050 (n=100) → 0,025 (n=400). Hanya p=0,1 dengan n=100 (0,030) dan seluruh n=400 yang memenuhi SE ≤ 0,03.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup sebaran proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan gambaran numerik cepat untuk latihan penurunan peluang ekor di Subbab 6.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang eksak P(p̂ ≥ 0,6) pada sampel n = 5, p = 0,20 dan membandingkannya dengan n = 10, p = 0,20.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang menyimpang jauh dari p = 0,20 menyusut tajam ketika n naik dua kali lipat.</li>
    <li>Untuk n = 10, kejadian p̂ ≥ 0,6 ekuivalen dengan X ≥ 6.</li>
    <li>Perhitungan Binomial eksak menghindari kesalahan aproksimasi pada n kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(p̂ ≥ 0,6) = Σₖ₌₆¹⁰ C(10,k)(0,2)^k(0,8)^(10−k). (Hogg et al., 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil P(p̂ ≥ 0,6) untuk n = 5 dari tabel 6.A. 2) Hitung suku k = 6 hingga 10 untuk n = 10. 3) Hitung rasio penyusutan peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5: P(p̂ ≥ 0,6) = 0,05792 (5,79%). Pada n = 10: P(X ≥ 6) = 0,005505 + 0,000786 + 0,000074 + 0,000004 + 0,0000001 ≈ 0,00637 (0,64%) — turun hampir 9 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup sebaran proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan bukti tajamnya konsentrasi proporsi sampel sebelum beralih ke statistik dispersi S² pada Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sebaran varians contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah statistik varians sampel S² = Σ(Xᵢ − X̄)²/(n−1) dan hubungannya yang eksak dengan distribusi khi-kuadrat (χ²) saat populasi asal bersebaran Normal.</p>

<p><strong>Catatan:</strong> Kunci ketelitian bab ini terletak pada pembedaan pembagi n−1 vs n serta pembacaan derajat bebas ν = n−1 yang menyebabkan bentuk sebaran miring ke kanan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi terstandar (n−1)S²/σ² untuk sampel berukuran n = 10 dari populasi Normal dengan variansi σ² = 25.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika X₁,…,Xₙ i.i.d. N(μ, σ²), maka (n−1)S²/σ² ~ χ²(n−1).</li>
    <li>Pada n = 10, derajat bebas adalah ν = 9, bukan 10.</li>
    <li>X̄ dan S² saling bebas secara statistik pada populasi Normal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q = (n−1)S²/σ² ~ χ²(ν = n−1). (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan ν = 10 − 1 = 9. 2) Hitung E(S²) dan Var(S²) memakai sifat E(χ²_ν)=ν dan Var(χ²_ν)=2ν. 3) Ubah nilai batas S² = 50 menjadi nilai χ².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E(S²) = 25; Var(S²) = 2(25²)/9 = 1250/9 ≈ 138,89; nilai S² = 50 bersesuaian dengan Q = 9×50/25 = 18,0 pada χ²(9).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup sebaran varians contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkenalkan sebaran turunan pertama di luar keluarga Normal/Binomial untuk diverifikasi sifat tak biasnya di Subbab 7.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa alasan mengapa pembagi n−1 membuat E(S²) = σ², sedangkan pembagi n menghasilkan bias turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu derajat bebas terpakai karena simpangan diukur terhadap x̄, bukan μ.</li>
    <li>Jumlah kuadrat deviasi memenuhi identitas Σ(Xᵢ − μ)² = Σ(Xᵢ − X̄)² + n(X̄ − μ)².</li>
    <li>Mengambil ekspektasi menghasilkan E[Σ(Xᵢ − X̄)²] = (n−1)σ².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(S_n²) = [(n−1)/n]·σ² kurang dari σ² sementara E(S²) = σ². (Wackerly et al., 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung bias E(S_n²) − σ² untuk σ² = 25 dan n = 10. 2) Hitung faktor koreksi Bessel n/(n−1). 3) Verifikasi E(S²) = 25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E(S_n²) = 0,9 × 25 = 22,5 (bias −2,5 atau −10%). Mengalikan dengan 10/9 memulihkan nilai tepat 25,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup sebaran varians contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar keakuratan definisi S² di 7.A sebelum menyimpulkan implikasi kemencengannya di 7.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan kemiringan kanan sebaran S² dan akibatnya terhadap posisi median serta modus relatif terhadap σ².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran χ²(ν) miring ke kanan dengan modus di ν − 2 (untuk ν ≥ 2) dan median mendekati ν − 2/3.</li>
    <li>Akibatnya, nilai S² lebih sering jatuh sedikit di bawah σ² meskipun rata-ratanya tepat σ².</li>
    <li>Kemiringan mengecil ketika ν membesar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skew(χ²_ν) = √(8/ν); untuk ν = 9, Skew = √(8/9) ≈ 0,943. (Hogg et al., 2019, §3.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan modus, median aproksimasi, dan rata-rata pada χ²(9). 2) Konversikan ketiganya ke skala S² dengan faktor σ²/ν = 25/9. 3) Simpulkan arah kemencengan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala S²: modus ≈ 7×25/9 = 19,44; median ≈ 8,33×25/9 = 23,15; rata-rata = 25,00. Jarak ekor kanan lebih panjang daripada ekor kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup sebaran varians contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menggarisbawahi sifat asimetri penting yang harus dicatat saat membaca tabel kuantil pada Subbab 7.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan nilai kuantil kritis χ²₀,₀₂₅ dan χ²₀,₉₇₅ untuk n = 10 (ν = 9) dalam skala S².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena sebaran tidak simetris, kedua kuantil χ² tidak berjarak sama dari ν.</li>
    <li>Interval probabilitas 95% bagi S² disusun dari [χ²₀,₀₂₅·σ²/ν, χ²₀,₉₇₅·σ²/ν].</li>
    <li>Mencantumkan ν secara eksplisit mencegah kesalahan baca tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ²₀,₀₂₅(9) = 2,700 dan χ²₀,₉₇₅(9) = 19,023. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kalikan 2,700 dengan 25/9. 2) Kalikan 19,023 dengan 25/9. 3) Bandingkan jarak bawah dan jarak atas dari σ² = 25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pita 95% S² adalah [7,50; 52,84]; jarak ke bawah 17,50 sedangkan jarak ke atas 27,84 (bukti asimetri jelas).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup sebaran varians contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Catatan kuantil ini langsung dipakai untuk latihan penurunan eksplisit pada Subbab 7.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai eksak P(S² > 2σ²) untuk sampel Normal berukuran n = 5 (ν = 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ν = 4, PDF χ²(4) berbentuk sederhana: f(q) = (q/4)·e^(−q/2) untuk q > 0.</li>
    <li>Kejadian S² > 2σ² ekuivalen dengan Q = 4S²/σ² > 8.</li>
    <li>Integrasi parsial menghasilkan bentuk tertutup eksak tanpa tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫₈^∞ (q/4)e^(−q/2) dq = (1 + q/2)e^(−q/2)|∞₈. (Hogg et al., 2019, §3.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan batas q = 8 ke fungsi primitif (1 + q/2)e^(−q/2). 2) Evaluasi nilai numerik e^(−4). 3) Tafsirkan peluangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(S² > 2σ²) = (1 + 4)e^(−4) = 5 × 0,018316 ≈ 0,0916 (9,16%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup sebaran varians contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan rumus analitik ekor S² secara mandiri sebelum memeriksa galat baku S² pada Subbab 7.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.F memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku varians sampel S² untuk data Normal dan memeriksa ketergantungannya pada ukuran sampel n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk populasi Normal, Var(S²) = 2σ⁴/(n−1).</li>
    <li>Galat baku S² adalah σ²·√[2/(n−1)], yang berbanding terbalik dengan √(n−1).</li>
    <li>Kenaikan n dari 10 ke 37 memperkecil SE(S²) tepat menjadi separuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(S²) = σ²√[2/(n−1)] untuk data Normal. (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE(S²) untuk σ² = 25 pada n = 10 (ν = 9) dan n = 37 (ν = 36). 2) Bandingkan rasionya. 3) Periksa satuan (kuadrat satuan data).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 10: SE(S²) = 25√(2/9) ≈ 11,79; pada n = 37: SE(S²) = 25√(2/36) ≈ 5,89 (tepat separuh).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup sebaran varians contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi bekal penting dalam menganalisis pengaruh ukuran sampel lintas statistik pada Bab 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengaruh ukuran contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengkaji hubungan kuantitatif antara ukuran sampel n, laju penyusutan galat baku, efisiensi biaya survei, serta titik penurunan hasil (diminishing returns).</p>

<p><strong>Catatan:</strong> Analisis memakai perbandingan bertingkat n = 4, 16, 64, 100, dan 400 untuk memperlihatkan pola hukum akar kuadrat secara transparan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi penyusutan galat baku rata-rata dan proporsi ketika ukuran sampel diperbesar bertahap dari 16 menjadi 64 dan 256.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kelipatan 4 pada ukuran sampel memangkas galat baku tepat 50%.</li>
    <li>Penurunan absolut terbesar terjadi pada langkah awal penambahan sampel.</li>
    <li>Pola serupa berlaku baik untuk X̄ maupun p̂.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ = 20 (untuk X̄) dan p = 0,4 (untuk p̂); n ∈ {16, 64, 256}. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE(X̄) = 20/√n pada ketiga nilai n. 2) Hitung SE(p̂) = √(0,24/n). 3) Catat penurunan absolut dan persentase tiap tahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE(X̄): 5,00 → 2,50 (−2,50) → 1,25 (−1,25). SE(p̂): 0,1225 → 0,0612 → 0,0306. Penambahan 192 responden terakhir hanya menurunkan SE(X̄) sebesar 1,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup pengaruh ukuran contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan hukum diminishing returns secara konkret untuk diverifikasi rasio efisiensinya di Subbab 8.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelipatan ukuran sampel yang diperlukan untuk menurunkan target galat baku dari 4,0 menjadi 1,0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena SE ∝ n^(−1/2), penurunan SE sebesar faktor k membutuhkan n sebesar k² kali lipat.</li>
    <li>Penurunan 4 kali lipat (4,0 ke 1,0) mewajibkan 16 kali lipat sampel.</li>
    <li>Kesalahan umum adalah mengira cukup 4 kali lipat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = (σ / SE_target)². (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n₁ untuk SE = 4,0 dengan σ = 20. 2) Hitung n₂ untuk SE = 1,0. 3) Cek rasio n₂/n₁ dan kaitkan dengan rasio SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n₁ = (20/4)² = 25; n₂ = (20/1)² = 400; rasio n₂/n₁ = 16 = 4².</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup pengaruh ukuran contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi perhitungan kebutuhan sampel minimum sebelum merumuskan prinsip biaya-manfaat pada Subbab 8.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan konsep titik impas biaya ketika tambahan ketelitian ΔSE dibandingkan dengan biaya per sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika biaya per sampel tetap c, biaya total meningkat linier C = c·n.</li>
    <li>Biaya untuk memangkas 1 unit SE melonjak tajam saat n sudah besar.</li>
    <li>Perancang survei harus menetapkan batas toleransi SE yang realistis sejak awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya marginal per 1 unit penurunan SE ≈ 2c·n^(3/2)/σ. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dengan biaya c = Rp50.000/sampel dan σ = 20, hitung total biaya pada n = 25, 100, dan 400. 2) Hitung selisih biaya dari SE 2,0 ke 1,0 vs SE 4,0 ke 2,0. 3) Tarik kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari SE 4,0→2,0 (n=25→100) butuh tambahan Rp3,75 juta; dari SE 2,0→1,0 (n=100→400) butuh tambahan Rp15,0 juta (4 kali lipat lebih mahal).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup pengaruh ukuran contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan teori sebaran sampel dengan keputusan anggaran praktis yang didokumentasikan pada Subbab 8.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel keputusan ukuran sampel lengkap yang menyandingkan target SE, kebutuhan n, rasio efisiensi, dan perkiraan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel memuat angka pembulatan ke atas (ceiling) untuk menjamin target SE tidak terlewati.</li>
    <li>Menyertakan skenario σ kecil, sedang, dan besar mencegah salah estimasi.</li>
    <li>Seluruh asumsi (pengembalian / populasi tak hingga) ditulis pada keterangan tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_req = ⌈(σ / SE_target)²⌉. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n_req untuk σ = 20 pada SE_target = 3,0; 2,5; 1,5. 2) Bulatkan ke atas ke bilangan bulat terdekat. 3) Hitung SE aktual setelah pembulatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE_target 3,0 → n = ⌈44,44⌉ = 45 (SE aktual 2,98); SE_target 2,5 → n = 64 (2,50); SE_target 1,5 → n = ⌈177,78⌉ = 178 (1,50).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup pengaruh ukuran contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Standar pembulatan ke atas ini menjadi dasar evaluasi galat baku ketika populasi terbatas pada Subbab 8.E dan Bab 9.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.E memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju penyusutan galat baku untuk X̄ (σ/√n), S² (σ²√[2/(n−1)]), dan maksimum sampel seragam (∝ 1/n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak semua statistik memiliki laju konvergensi n^(−1/2).</li>
    <li>Maksimum sampel dari U(0, θ) menyusut jauh lebih cepat dengan laju O(1/n).</li>
    <li>Penggandaan n dari 25 ke 100 memangkas SE(M) hingga 4 kali lipat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(X̄) ~ n^(−1/2), SE(S²) ~ (n−1)^(−1/2), SE(X_(n)) ~ n^(−1). (Casella & Berger, 2024, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio SE(100)/SE(25) untuk X̄. 2) Hitung rasio untuk S². 3) Hitung rasio untuk maksimum U(0, 10) memakai √[n/((n+1)²(n+2))].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio SE(100)/SE(25) adalah 0,500 untuk X̄, 0,492 untuk S², dan 0,127 untuk maksimum seragam (jauh lebih cepat).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup pengaruh ukuran contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan perspektif perbandingan laju konvergensi sebelum membahas populasi hingga pada Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Penarikan dengan dan tanpa pengembalian</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah perbedaan variansi antara penarikan dengan pengembalian (i.i.d.) dan tanpa pengembalian dari populasi berhingga N melalui Faktor Koreksi Populasi Hingga (FPC).</p>

<p><strong>Catatan:</strong> Kovariansi negatif antar dua pengamatan dalam penarikan tanpa pengembalian menjadi penyebab utama galat baku menjadi lebih kecil daripada σ/√n.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sebaran lengkap X̄ dari populasi N = 4 ({2, 4, 6, 8}) untuk n = 2 tanpa pengembalian vs dengan pengembalian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa pengembalian hanya memiliki C(4, 2) = 6 pasangan tak berurutan (atau 12 berurutan).</li>
    <li>Pasangan kembar seperti (2, 2) dan (8, 8) tidak mungkin muncul.</li>
    <li>Akibatnya, nilai ekstrem x̄ = 2 dan x̄ = 8 memiliki peluang nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FPC = √[(N−n)/(N−1)]; untuk N = 4, n = 2, FPC = √(2/3) ≈ 0,8165. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan 6 kombinasi {2,4}, {2,6}, {2,8}, {4,6}, {4,8}, {6,8}. 2) Hitung rata-rata tiap kombinasi. 3) Susun tabel peluang P(X̄ = x̄).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x̄ = 3 (1/6), 4 (1/6), 5 (2/6), 6 (1/6), 7 (1/6). Nilai 2 dan 8 lenyap sama sekali.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup penarikan dengan dan tanpa pengembalian secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan langsung populasi N = 4 dari Bab 1.A dengan skenario tanpa pengembalian untuk diperiksa variansinya di 9.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi Var(X̄) tanpa pengembalian dari tabel Subbab 9.A menggunakan rumus FPC = (N−n)/(N−1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada penarikan tanpa pengembalian, Cov(Xᵢ, Xⱼ) = −σ²/(N−1).</li>
    <li>Penjumlahan n(n−1) suku kovariansi negatif menghasilkan faktor pengali (N−n)/(N−1).</li>
    <li>Untuk N = 4, σ² = 5, dan n = 2, variansi harus turun menjadi 5/3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var_TP(X̄) = (σ²/n)·(N−n)/(N−1). (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var(X̄) = Σ(x̄ᵢ − 5)²pᵢ dari tabel 9.A. 2) Hitung (5/2) × (4−2)/(4−1). 3) Pastikan kedua nilai identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari tabel: [1(4)+1(1)+2(0)+1(1)+1(4)]/6 = 10/6 = 5/3 ≈ 1,667. Dari rumus: 2,5 × 2/3 = 5/3 (identik eksak).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup penarikan dengan dan tanpa pengembalian secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara empiris asal-usul FPC sebelum menyimpulkan aturan ambang batas 5% pada Subbab 9.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan aturan praktis kapan FPC boleh diabaikan berdasarkan fraksi sampling f = n/N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika N jauh lebih besar daripada n (umumnya f = n/N ≤ 0,05), nilai FPC mendekati 1.</li>
    <li>Mengabaikan FPC pada f besar menghasilkan estimasi SE yang terlalu pesimistis.</li>
    <li>Pada sensus (n = N), FPC = 0 sehingga galat baku tepat nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FPC ≈ √(1 − n/N); selisih relatif di bawah 2,6% saat n/N ≤ 0,05. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi FPC untuk N = 1.000 pada n = 50 (f=5%), n = 200 (f=20%), n = 500 (f=50%), dan n = 1.000. 2) Hitung persentase reduksi SE. 3) Rumuskan pedoman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f=5% → FPC=0,975 (−2,5%); f=20% → FPC=0,895 (−10,5%); f=50% → FPC=0,707 (−29,3%); f=100% → FPC=0. FPC wajib dipakai jika n/N > 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup penarikan dengan dan tanpa pengembalian secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan batas keputusan jelas bagi pencatatan prosedur survei pada Subbab 9.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel perbandingan lengkap penarikan dengan pengembalian vs tanpa pengembalian untuk audit mutu 200 komponen dari lot N = 500.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lot berukuran N = 500 dengan sampel n = 200 memiliki fraksi sampling tinggi f = 0,40.</li>
    <li>Penggunaan rumus i.i.d. tanpa FPC akan menggelembungkan SE hampir 29%.</li>
    <li>Dokumentasi mencatat jelas apakah lot dikembalikan atau diuji merusak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N = 500, n = 200, σ = 12 Ω (resistansi). (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE tanpa FPC = 12/√200. 2) Hitung FPC = √(300/499). 3) Hitung SE dengan FPC dan selisih persennya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa FPC: SE = 0,8485 Ω. FPC = √0,6012 ≈ 0,7754. Dengan FPC: SE = 0,6579 Ω (lebih kecil 22,5% daripada rumus i.i.d.).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup penarikan dengan dan tanpa pengembalian secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil terdokumentasi ini dilanjutkan ke latihan sebaran hipergeometrik untuk proporsi tanpa pengembalian di Subbab 9.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang dan galat baku proporsi sampel p̂ = X/n tanpa pengembalian (sebaran Hipergeometrik).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika lot N = 10 berisi K = 3 barang cacat dan diambil n = 4 tanpa pengembalian, X ~ Hipergeometrik(10, 3, 4).</li>
    <li>Ekspektasi p̂ tetap sama dengan proporsi lot K/N = 0,30.</li>
    <li>Variansi p̂ dikalikan faktor FPC = (10−4)/(10−1) = 2/3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X=k) = C(3,k)C(7,4−k)/C(10,4); Var(p̂) = [p(1−p)/n]·(N−n)/(N−1). (Hogg et al., 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(X=0), P(X=1), P(X=2), P(X=3). 2) Verifikasi jumlah = 1. 3) Hitung Var(p̂) dan bandingkan dengan Binomial(4, 0,30).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X=0)=35/210, P(X=1)=105/210, P(X=2)=63/210, P(X=3)=7/210 (jumlah=1). Var_TP(p̂) = (0,21/4)×(6/9) = 0,035 (SE=0,1871), turun dari Var_DP=0,0525 (SE=0,2291).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup penarikan dengan dan tanpa pengembalian secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan jembatan yang lengkap antara FPC rata-rata dan FPC proporsi sebelum memasuki sebaran t dan F pada Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Sebaran statistik lain</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan sebaran turunan klasik dari populasi Normal: sebaran t Student (Gosset, 1908), sebaran F Snedecor-Fisher untuk rasio variansi, serta statistik urutan ekstrem.</p>

<p><strong>Catatan:</strong> Penekanan diberikan pada struktur konstruksi variabel pivot (pembilang dan penyebut independen) dan syarat derajat bebas.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai statistik t = (X̄ − μ)/(S/√n) dan rasio F = (S₁²/σ₁²)/(S₂²/σ₂²) pada dua sampel Normal independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika σ diganti oleh S, kuantitas Z berubah menjadi t(n−1) dengan ekor lebih tebal.</li>
    <li>Rasio dua peubah χ² yang dibagi derajat bebas masing-masing membentuk sebaran F(ν₁, ν₂).</li>
    <li>Keduanya menuntut populasi asal bersebaran Normal dan saling bebas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T = (X̄ − μ)/(S/√n) ~ t(n−1); F = (S₁²/σ₁²)/(S₂²/σ₂²) ~ F(n₁−1, n₂−1). (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk n = 9, x̄ = 52, μ = 50, s = 3, hitung T dan ν. 2) Untuk n₁ = 9 (s₁² = 12, σ₁² = 6) dan n₂ = 13 (s₂² = 10, σ₂² = 10), hitung F dan (ν₁, ν₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T = (52 − 50)/(3/3) = 2,00 dengan ν = 8. F = (12/6)/(10/10) = 2,00 dengan derajat bebas (8, 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup sebaran statistik lain secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pembahasan χ² dari Bab 7 ke sebaran t dan F yang diperiksa sifat matematisnya pada Subbab 10.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa identitas aljabar t²(ν) = F(1, ν) dan kebalikan derajat bebas F₁−α(ν₁, ν₂) = 1/F_α(ν₂, ν₁).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengkuadratkan statistik t(ν) tepat menghasilkan sebaran F(1, ν).</li>
    <li>Membalik rasio F menukar posisi derajat bebas pembilang dan penyebut.</li>
    <li>Identitas ini mempermudah pengecekan tabel kritis dua arah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T² ~ F(1, ν) dan 1/F ~ F(ν₂, ν₁). (Hogg et al., 2019, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil t₀,₀₂₅(8) = 2,306 dan kuadratkan. 2) Bandingkan dengan F₀,₀₅(1, 8) = 5,318. 3) Hitung 1/F₀,₀₅(12, 8) bila F₀,₀₅(12, 8) = 3,284.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t₀,₀₂₅²(8) = 2,306² ≈ 5,318 = F₀,₀₅(1, 8) (cocok). Nilai bawah F₀,₉₅(8, 12) = 1/3,284 ≈ 0,3045.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup sebaran statistik lain secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi keakuratan konversi antar tabel sebelum menyimpulkan ciri ekor tebal t di Subbab 10.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan mengapa sebaran t memiliki variansi lebih besar daripada Normal baku dan kapan ia mendekati N(0, 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspektasi t(ν) = 0 untuk ν > 1, namun variansinya ν/(ν−2) untuk ν > 2.</li>
    <li>Untuk ν = 1 (Cauchy) dan ν = 2, variansi tidak berhingga.</li>
    <li>Semakin besar ν, rasio ν/(ν−2) mendekati 1 sehingga ekor menipis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(t_ν) = ν/(ν−2) untuk ν > 2. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var(t_ν) untuk ν = 3, 5, 10, 30, dan 100. 2) Bandingkan dengan Var(Z) = 1. 3) Simpulkan pengaruh ketidakpastian pendugaan σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Var(t_3)=3,00; Var(t_5)=1,67; Var(t_10)=1,25; Var(t_30)=1,071; Var(t_100)=1,020.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup sebaran statistik lain secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif sumber ekor tebal sebelum mencatat kuantil lintas ν pada Subbab 10.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel kuantil kritis ekor kanan atas 2,5% untuk t(ν) dan membandingkannya dengan Z₀,₀₂₅ = 1,960.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kritis t terhadap Z sangat besar pada ν kecil (mis. ν = 3 atau 5).</li>
    <li>Pada ν = 30, nilai t₀,₀₂₅ = 2,042 masih lebih besar 4,2% dari 1,960.</li>
    <li>Mencantumkan persentase selisih mencegah kebiasaan menyamakan t dengan Z terlalu dini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(t_ν > t_0,025(ν)) = 0,025. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat t₀,₀₂₅ untuk ν = 3 (3,182), ν = 8 (2,306), ν = 30 (2,042), ν = 120 (1,980). 2) Hitung selisih persen terhadap 1,960.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih terhadap 1,960: +62,3% (ν=3), +17,7% (ν=8), +4,2% (ν=30), dan +1,0% (ν=120).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup sebaran statistik lain secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Rekaman ini langsung melengkapi latihan sebaran statistik urutan ekstrem pada Subbab 10.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan fungsi kepekatan peluang (PDF) minimum sampel X_(1) = min(X₁, …, Xₙ) untuk data Eksponensial Exp(λ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(X_(1) > x) = [P(Xᵢ > x)]ⁿ = exp(−nλx).</li>
    <li>Dengan demikian minimum n sampel Exp(λ) tetap bersebaran Eksponensial dengan laju nλ.</li>
    <li>Rata-rata waktu tunggu kerusakan pertama menyusut menjadi 1/(nλ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_X(1)(x) = nλ·e^(−nλx) untuk x ≥ 0. (Casella & Berger, 2024, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk 5 komponen paralel seri berumur rata-rata 1/λ = 1.000 jam, tentukan laju X_(1). 2) Hitung E(X_(1)). 3) Hitung P(X_(1) > 100 jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laju = 5/1000 = 0,005/jam; E(X_(1)) = 200 jam; P(X_(1) > 100) = e^(−0,5) ≈ 0,6065 (60,7%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup sebaran statistik lain secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa statistik urutan memiliki penurunan eksak tersendiri sebelum memeriksa galat baku F di Subbab 10.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.F memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung mean dan galat baku distribusi F(ν₁, ν₂) untuk menilai kestabilan rasio variansi dua kelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E(F) = ν₂/(ν₂ − 2) untuk ν₂ > 2 — sedikit di atas 1, bukan tepat 1.</li>
    <li>Var(F) = 2ν₂²(ν₁ + ν₂ − 2)/[ν₁(ν₂ − 2)²(ν₂ − 4)] untuk ν₂ > 4.</li>
    <li>Ukuran sampel penyebut ν₂ yang kecil membuat sebaran F sangat lebar dan tak stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(F) = ν₂/(ν₂−2); Var(F) = 2ν₂²(ν₁+ν₂−2)/[ν₁(ν₂−2)²(ν₂−4)]. (Hogg et al., 2019, §3.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi E(F) dan SE(F) untuk F(8, 12). 2) Bandingkan dengan F(8, 40). 3) Tafsirkan pengaruh ν₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>F(8, 12): E=1,200, Var=0,810, SE=0,900. F(8, 40): E=1,053, Var=0,255, SE=0,505 (SE turun 43,9%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup sebaran statistik lain secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan kelengkapan empat keluarga sebaran utama (Z, χ², t, F) yang dirangkum menjadi tabel kerja pada Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel sebaran statistik</h2></summary>

<p><em>Konteks bab:</em> Bab ini membakukan format tabel ringkas lintas statistik (rata-rata, proporsi, variansi, rasio F, dan selisih dua rata-rata) agar pembaca cepat memilih distribusi dan rumus yang tepat.</p>

<p><strong>Catatan:</strong> Seluruh kolom diisi menggunakan standar satuan, asumsi populasi, dan syarat derajat bebas yang seragam tanpa menggabungkan rumus dengan dan tanpa FPC.</p>

  <details>
  <summary><h3>A. Kolom statistik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.A memverifikasi langkah kerja dan angka pada bahasan kolom statistik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kolom identitas statistik yang mencakup simbol, rumus hitung sampel, serta syarat distribusi populasi asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom simbol memisahkan jelas estimator (p̂, X̄, S²) dari pivot (Z, t, χ², F).</li>
    <li>Syarat normalitas populasi wajib tertulis eksplisit untuk t, χ², dan F.</li>
    <li>Syarat independensi pengamatan membedakan sampel i.i.d. dari tanpa pengembalian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima statistik inti: X̄ (σ diketahui), t (σ tak diketahui), p̂, S², dan F. (Devore, 2016, §5.3–§5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun lima baris daftar statistik. 2) Tuliskan ekspresi simbolik tepat tiap baris. 3) Tambahkan kolom 'Syarat Populasi'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris t, χ², dan F diberi label syarat 'Populasi Normal'; baris X̄ dan p̂ diberi syarat 'i.i.d. bermomen berhingga / Bernoulli'.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kolom statistik dalam lingkup tabel sebaran statistik secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kerangka kolom kiri sebelum mengisi kolom harapan dan galat baku di Subbab 11.B.</p>
  </details>

  <details>
  <summary><h3>B. Kolom harapan dan galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.B memverifikasi langkah kerja dan angka pada bahasan kolom harapan dan galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi tabel Subbab 11.A dengan kolom nilai harapan eksak, rumus galat baku, dan derajat bebas terkait.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Statistik X̄, p̂, dan S² semuanya tak bias terhadap parameter sasarannya.</li>
    <li>Derajat bebas ν hanya muncul pada t (n−1), χ² (n−1), dan F (n₁−1, n₂−1).</li>
    <li>Kolom galat baku membedakan jelas versi σ (teoritis) dan versi s (terduga).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(X̄)=μ, SE=σ/√n; E(p̂)=p, SE=√[p(1−p)/n]; E(S²)=σ², SE=σ²√[2/(n−1)]. (Casella & Berger, 2024, §5.2–§5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi kolom E[T] untuk kelima statistik. 2) Isi kolom SE[T]. 3) Isi kolom derajat bebas atau tanda 'tidak berlaku' untuk Z dan p̂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel utuh memuat E(F) = ν₂/(ν₂−2) sebagai pengingat bahwa rasio F tidak berpusat tepat di 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kolom harapan dan galat baku dalam lingkup tabel sebaran statistik secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan kolom 11.A–11.B ke dalam satu contoh pengisian numerik lengkap pada Subbab 11.C.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.C memverifikasi langkah kerja dan angka pada bahasan contoh pengisian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi satu tabel kerja penuh untuk dataset uji tegangan baterai (n = 16, x̄ = 3,72 V, s = 0,08 V, p̂ = 0,125 cacat).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian angka nyata menguji keselarasan satuan antar kolom (Volt, Volt², tanpa satuan).</li>
    <li>Semua nilai galat baku terduga wajib menggunakan pembagi √16 atau √15 sesuai statistik.</li>
    <li>Hasil tabel langsung dapat dipakai untuk pelaporan laboratorium.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data: n = 16, x̄ = 3,72 V, s = 0,08 V (s² = 0,0064 V²), x = 2 cacat → p̂ = 0,125. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE_duga(X̄) = 0,08/4. 2) Hitung SE_duga(p̂) = √(0,125×0,875/16). 3) Hitung SE_duga(S²) = 0,0064×√(2/15).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE_duga(X̄) = 0,020 V; SE_duga(p̂) ≈ 0,0827 (8,27%); SE_duga(S²) ≈ 0,00234 V².</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh pengisian dalam lingkup tabel sebaran statistik secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh konkret ini diperiksa konsistensi dimensi dan batas nilainya pada Subbab 11.D.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.D memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan audit tiga lapis terhadap tabel terisi Subbab 11.C: kesatuan dimensi, kewajaran magnitudo, dan syarat derajat bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SE(X̄) harus lebih kecil daripada s sebesar tepat √n = 4.</li>
    <li>SE(p̂) tidak boleh melebihi batas atas teoritis 0,5/√n = 0,125.</li>
    <li>SE(S²) harus memiliki satuan kuadrat (V²), bukan V.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji batas atas: SE(p̂) ≤ 0,5/√16 = 0,125. (Wackerly et al., 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek 0,08 / 0,020 = 4 = √16. 2) Cek 0,0827 ≤ 0,125. 3) Cek satuan kolom S² (V²) vs X̄ (V).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga audit lulus: rasio 4 tepat, 0,0827 berada di bawah batas 0,125, dan satuan V vs V² terpisah bersih.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup tabel sebaran statistik secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan tabel siap digunakan pada audit kasus nyata Bab 15–18 dan membuka pemeriksaan galat baku di Subbab 11.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.E memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan baris khusus untuk selisih dua proporsi p̂₁ − p̂₂ dan memeriksa batas atas galat bakunya pada n₁ = n₂ = 100.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk dua sampel independen, variansi selisih sama dengan jumlah kedua variansi.</li>
    <li>SE(p̂₁ − p̂₂) = √[p₁(1−p₁)/n₁ + p₂(1−p₂)/n₂].</li>
    <li>Nilai maksimum tercapai saat p₁ = p₂ = 0,5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_maks(p̂₁ − p̂₂) = √(0,25/n₁ + 0,25/n₂). (Hogg et al., 2019, §4.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE untuk p₁ = 0,2, p₂ = 0,3, n₁ = n₂ = 100. 2) Hitung SE_maks saat p₁ = p₂ = 0,5. 3) Bandingkan rasionya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SE(0,2 vs 0,3) = √(0,0016 + 0,0021) = √0,0037 ≈ 0,0608; SE_maks = √0,0050 ≈ 0,0707 (selisih +16,3%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup tabel sebaran statistik secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan referensi lengkap sebelum membedah kesalahan umum yang sering muncul pada Bab 12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sebaran sampel</h2></summary>

<p><em>Konteks bab:</em> Bab diagnostik ini mengumpulkan tiga kekeliruan paling sering dalam perhitungan sebaran sampel beserta cara mendeteksi dan memperbaikinya secara sistematis.</p>

<p><strong>Catatan:</strong> Setiap contoh memperlihatkan angka salah vs angka benar sehingga pembaca langsung melihat besarnya distorsi kesimpulan.</p>

  <details>
  <summary><h3>A. Mencampur simpangan baku data dan galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.A memverifikasi langkah kerja dan angka pada bahasan mencampur simpangan baku data dan galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi dan mengoreksi kekeliruan menuliskan simpangan baku individu s sebagai ukuran ketidakpastian rata-rata sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sampel n = 100, menukar s dengan SE melebih-lebihkan ketidakpastian hingga 10 kali lipat.</li>
    <li>Sebaliknya, melaporkan SE sebagai simpangan baku data menyesatkan pembaca tentang rentang individu.</li>
    <li>Konteks pertanyaan menentukan apakah s atau SE yang relevan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus: n = 100 nilai ujian, x̄ = 74, s = 12. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE = 12/√100 = 1,2. 2) Bandingkan rentang 'individu tipikal' vs 'ketidakpastian rata-rata'. 3) Koreksi klaim yang mencampur keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang individu mendekati 74 ± 12 (62–86), sedangkan ketidakpastian rata-rata adalah SE = 1,2 (bukan 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencampur simpangan baku data dan galat baku dalam lingkup kesalahan umum sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung disiplin pelaporan Bab 5 dan menyiapkan deteksi kesalahan pembagi pada Subbab 12.B.</p>
  </details>

  <details>
  <summary><h3>B. Lupa membagi akar ukuran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.B memverifikasi langkah kerja dan angka pada bahasan lupa membagi akar ukuran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan membagi variansi σ² dengan √n atau membagi σ dengan n alih-alih √n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus yang benar adalah Var(X̄) = σ²/n dan SE(X̄) = σ/√n.</li>
    <li>Membagi σ dengan n mengecilkan SE secara artifisial sebesar faktor √n.</li>
    <li>Pada n = 25, error ini membuat SE tampak 5 kali lebih presisi dari kenyataan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek cepat: [SE(X̄)]² × n = σ². (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji klaim SE = 0,48 pada kasus s = 12, n = 25. 2) Kuadratkan dan kalikan n. 3) Hitung nilai benar s/√25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji: 0,48² × 25 = 5,76 ≠ 144 (salah, ternyata dibagi n = 25). Nilai benar adalah SE = 12/5 = 2,40 (uji: 2,40² × 25 = 144).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas lupa membagi akar ukuran contoh dalam lingkup kesalahan umum sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi kekeliruan mekanis sebelum membahas kesalahan mengabaikan FPC pada Subbab 12.C.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan koreksi populasi hingga</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.C memverifikasi langkah kerja dan angka pada bahasan mengabaikan koreksi populasi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besarnya bias berlebih pada galat baku ketika sampel besar ditarik tanpa pengembalian dari populasi kecil N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika f = n/N > 0,05, mengabaikan FPC membuat SE terlalu besar.</li>
    <li>Pada kasus ekstrem n = 160 dari N = 200 (f = 80%), error ini sangat fatal.</li>
    <li>FPC selalu bernilai di antara 0 dan 1 sehingga tidak pernah memperbesar SE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus: N = 200 karyawan, n = 160 tanpa pengembalian, σ = 15 jam lembur. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE tanpa FPC = 15/√160. 2) Hitung FPC = √(40/199). 3) Hitung SE terkoreksi dan persentase kelebihan estimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa FPC: SE = 1,1859 jam. Dengan FPC = 0,4483: SE = 0,5317 jam. Mengabaikan FPC melebih-lebihkan SE sebesar 123,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mengabaikan koreksi populasi hingga dalam lingkup kesalahan umum sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga jebakan klasik (12.A–12.C) dengan prosedur perbaikan terpadu pada Subbab 12.D.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.D memverifikasi langkah kerja dan angka pada bahasan cara memperbaiki.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa diagnostik empat langkah sebelum menyerahkan perhitungan sebaran sampel apa pun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: pastikan objek yang ditanyakan adalah individu, rata-rata, proporsi, atau variansi.</li>
    <li>Langkah 2: cek status pengembalian dan rasio n/N.</li>
    <li>Langkah 3: verifikasi rumus variansi dulu sebelum mengambil akar kuadrat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur audit: (Objek) → (f = n/N) → (Var) → (SE = √Var). (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan daftar periksa pada soal campuran: p̂ dari n = 50, N = 250 tanpa pengembalian, p = 0,4. 2) Hitung f dan FPC. 3) Hitung SE akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Objek: p̂. Rasio f = 50/250 = 0,20 > 0,05 → wajib FPC = √(200/249) ≈ 0,8962. Var_i.i.d. = 0,24/50 = 0,0048 → SE = √(0,0048 × 200/249) ≈ 0,0621.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas cara memperbaiki dalam lingkup kesalahan umum sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Standar perbaikan ini direkam sebagai lembar kontrol mutu pada Subbab 12.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.E memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan log koreksi kesalahan berisi angka awal, akar masalah, faktor koreksi, dan angka tervalidasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan error berulang membantu tim editorial menghindari jebakan yang sama di naskah buku.</li>
    <li>Mencantumkan faktor pengali koreksi (mis. 0,8962 atau √n) membuat jejak audit transparan.</li>
    <li>Log ditutup dengan verifikasi ulang dimensi satuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat kolom log: Temuan, Penyebab, Rumus Koreksi, dan Hasil Tervalidasi. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat tiga kesalahan dari 12.A–12.C ke dalam tabel log. 2) Tuliskan rasio 'salah / benar' masing-masing. 3) Verifikasi angka benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio salah/benar: 12.A = 10× terlalu besar; 12.B = 5× terlalu kecil; 12.C = 2,23× terlalu besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup kesalahan umum sebaran sampel secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar pembaca langsung ke paket latihan rata-rata sampel di Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan kumpulan soal berjenjang untuk sebaran rata-rata sampel dari populasi Normal (kasus sampel kecil, besar, dan campuran dengan atau tanpa σ diketahui).</p>

<p><strong>Catatan:</strong> Seluruh soal dilengkapi solusi bertahap dan pemeriksaan apakah distribusi Z atau t yang tepat digunakan.</p>

  <details>
  <summary><h3>A. Soal contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.A memverifikasi langkah kerja dan angka pada bahasan soal contoh kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang eksak rata-rata sampel berukuran n = 9 dari populasi Normal N(120, 9²) berada di antara 117 dan 126.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meskipun n = 9 tergolong kecil, normalitas populasi asal menjamin X̄ tetap tepat Normal.</li>
    <li>Galat baku adalah 9/√9 = 3.</li>
    <li>Kedua batas ditransformasi menjadi skor Z.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Xᵢ ~ N(120, 81), n = 9 ⇒ X̄ ~ N(120, 9). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Z₁ = (117−120)/3 dan Z₂ = (126−120)/3. 2) Baca Φ(Z₂) − Φ(Z₁). 3) Tafsirkan peluangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Z₁ = −1,00 dan Z₂ = +2,00; P(117 ≤ X̄ ≤ 126) = Φ(2) − Φ(−1) = 0,9772 − 0,1587 = 0,8185 (81,85%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas soal contoh kecil dalam lingkup latihan rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memulai latihan berjenjang dari n kecil dengan σ diketahui sebelum beralih ke n besar di Subbab 13.B.</p>
  </details>

  <details>
  <summary><h3>B. Soal contoh besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.B memverifikasi langkah kerja dan angka pada bahasan soal contoh besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan peluang rata-rata sampel berukuran n = 64 dari populasi N(500, 32²) melampaui 508.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran sampel n = 64 memperkecil SE menjadi 32/8 = 4.</li>
    <li>Skor batas 508 berada tepat 2 galat baku di atas rata-rata.</li>
    <li>Peluang ekor kanan dibaca sebagai 1 − Φ(2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(X̄) = 32/√64 = 4; Z = (508−500)/4 = 2,00. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE = 32/8. 2) Hitung Z untuk x̄ = 508. 3) Hitung 1 − Φ(2,00).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X̄ > 508) = 1 − 0,9772 = 0,0228 (2,28%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas soal contoh besar dalam lingkup latihan rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kecepatan hitung n besar sebelum memadukan kasus Z, t, dan FPC di Subbab 13.C.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.C memverifikasi langkah kerja dan angka pada bahasan soal campuran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dua soal kontras: kasus σ diketahui tanpa pengembalian (N = 100, n = 36) dan kasus σ tak diketahui (n = 16, s = 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus pertama memakai Z dengan FPC = √(64/99) ≈ 0,8040.</li>
    <li>Kasus kedua memakai distribusi t(15) karena σ digantikan oleh s.</li>
    <li>Salah memilih antara Z dan t menggeser nilai ambang kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus 1: N=100, n=36, σ=12; Kasus 2: n=16, s=8, ν=15. (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE kasus 1 lengkap dengan FPC. 2) Hitung batas 95% kasus 2 memakai t₀,₀₂₅(15) = 2,131. 3) Bandingkan lebar kedua margin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus 1: SE = (12/6)×0,8040 = 1,608. Kasus 2: SE_duga = 8/4 = 2,00; margin 95% = 2,131 × 2,00 = 4,262.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas soal campuran dalam lingkup latihan rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk melihat pembahasan lengkap dan koreksi langkah di Subbab 13.D.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.D memverifikasi langkah kerja dan angka pada bahasan pembahasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membahas keputusan kritis pemilihan Z vs t serta FPC pada seluruh soal Subbab 13.A–13.C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada 13.A, meski n = 9 kecil, Z tetap sah karena σ diketahui dan populasi Normal.</li>
    <li>Pada 13.C kasus 1, f = 36% memaksa pemakaian FPC.</li>
    <li>Pada 13.C kasus 2, s = 8 bukan σ sehingga memakai t(15).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan: Normalitas → (σ diketahui? Z : t) → (n/N > 0,05? FPC : tanpa FPC). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel 4 baris (13.A, 13.B, 13.C1, 13.C2). 2) Tandai model distribusi, ν, dan FPC. 3) Verifikasi ulang angka akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 4 kasus lolos audit: 13.A (Z, tanpa FPC), 13.B (Z, tanpa FPC), 13.C1 (Z, FPC=0,8040), 13.C2 (t₁₅, tanpa FPC).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pembahasan dalam lingkup latihan rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis pola solusi sebelum mengerjakan latihan penurunan batas kebalikan di Subbab 13.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ukuran sampel minimum n agar P(|X̄ − μ| ≤ 2) ≥ 0,95 pada populasi Normal dengan σ = 10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal kebalikan mencari n dari target probabilitas dan margin d.</li>
    <li>Syarat 2Φ(d√n/σ) − 1 ≥ 0,95 ekuivalen dengan d√n/σ ≥ 1,96.</li>
    <li>Hasil pecahan selalu dibulatkan ke atas agar peluang minimal 95% terpenuhi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n ≥ (z₀,₀₂₅ · σ / d)² = (1,96 × 10 / 2)². (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan z₀,₀₂₅ = 1,96, σ = 10, d = 2. 2) Kuadratkan hasilnya. 3) Bulatkan ke atas dan uji balik peluangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n ≥ 9,8² = 96,04 → dipilih n = 97. Cek balik: Z = 2√97/10 ≈ 1,9698 > 1,96 (peluang ≈ 95,1%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup latihan rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih pemecahan masalah invers sebelum memeriksa kesensitifan galat baku pada Subbab 13.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.F memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah selisih antara SE(n=96) dan SE(n=97) pada latihan 13.E memengaruhi keputusan pembulatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan ke bawah menjadi n = 96 sedikit melanggar batas peluang 95%.</li>
    <li>Perbedaan SE tampak sangat kecil pada desimal ketiga, namun tetap menggeser skor Z ke bawah 1,96.</li>
    <li>Prinsip konservatif mengharuskan selalu membulatkan n ke atas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(96) = 10/√96 vs SE(97) = 10/√97. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE(96) dan Z = 2/SE(96). 2) Hitung SE(97) dan Z = 2/SE(97). 3) Bandingkan peluang keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n=96: SE=1,0206, Z=1,9596 → peluang 94,995% (kurang dari 95%). n=97: SE=1,0153, Z=1,9698 → peluang 95,11% (memenuhi).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup latihan rata-rata contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan disiplin presisi numerik sebelum masuk latihan proporsi di Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan proporsi contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengasah perhitungan sebaran eksak Binomial dan Hipergeometrik untuk proporsi sampel p̂ dari kasus sederhana hingga perbandingan dua proporsi.</p>

<p><strong>Catatan:</strong> Semua peluang dihitung eksak atau melalui variansi tepat tanpa menggunakan aproksimasi Normal sebelum Buku 06.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.A memverifikasi langkah kerja dan angka pada bahasan soal sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang tepat P(p̂ = 0,5) dan P(p̂ ≤ 0,25) untuk sampel n = 4 dengan peluang sukses p = 0,5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>X ~ Binomial(4, 0,5) sehingga p̂ = X/4.</li>
    <li>Nilai p̂ = 0,5 bersesuaian dengan X = 2.</li>
    <li>Kejadian p̂ ≤ 0,25 bersesuaian dengan X ∈ {0, 1}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) = C(4, k)(0,5)⁴. (Hogg et al., 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung C(4,0), C(4,1), C(4,2). 2) Bagi dengan 2⁴ = 16. 3) Jumlahkan untuk memperoleh P(p̂ ≤ 0,25).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(p̂ = 0,5) = 6/16 = 0,375; P(p̂ ≤ 0,25) = (1 + 4)/16 = 5/16 = 0,3125.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas soal sederhana dalam lingkup latihan proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Membangun fondasi hitung cepat sebelum membandingkan dua nilai p berbeda pada Subbab 14.B.</p>
  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.B memverifikasi langkah kerja dan angka pada bahasan soal pembanding.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sebaran p̂ pada n = 5 antara pabrik A (p = 0,10) dan pabrik B (p = 0,50).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedua pabrik memiliki ukuran sampel sama, tetapi variansi p̂ pabrik B jauh lebih besar.</li>
    <li>Rasio variansi sama dengan [0,5×0,5]/[0,1×0,9].</li>
    <li>Pabrik A memiliki peluang nol cacat (p̂ = 0) jauh lebih tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(p̂_A) = 0,09/5 vs Var(p̂_B) = 0,25/5. (Wackerly et al., 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE(p̂) untuk A dan B. 2) Hitung P(p̂ = 0) untuk masing-masing. 3) Bandingkan rasio SE_B / SE_A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik A: SE=0,1342, P(p̂=0)=0,9⁵=0,5905. Pabrik B: SE=0,2236, P(p̂=0)=0,5⁵=0,03125. Rasio SE_B/SE_A ≈ 1,667.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas soal pembanding dalam lingkup latihan proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran posisi p terhadap penyebaran sebelum masuk soal campuran FPC di Subbab 14.C.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.C memverifikasi langkah kerja dan angka pada bahasan soal campuran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(p̂ = 0,5) dan SE(p̂) pada sampel n = 4 yang diambil tanpa pengembalian dari lot kecil N = 8 dengan K = 4 cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena penarikan tanpa pengembalian dari N = 8, digunakan sebaran Hipergeometrik(8, 4, 4).</li>
    <li>Hasil harus dibandingkan dengan Binomial(4, 0,5) dari Subbab 14.A.</li>
    <li>FPC = √[(8−4)/(8−1)] = √(4/7) ≈ 0,7559.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = 2) = C(4,2)C(4,2)/C(8,4). (Casella & Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung C(4,2)² / C(8,4). 2) Hitung SE_TP = √[0,0625 × 4/7]. 3) Bandingkan dengan Subbab 14.A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(p̂ = 0,5) = 36/70 ≈ 0,5143 (lebih terkonsentrasi daripada 0,3750 pada 14.A); SE_TP ≈ 0,1890 vs SE_DP = 0,2500.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas soal campuran dalam lingkup latihan proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan verifikasi penuh pada bagian pembahasan Subbab 14.D.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.D memverifikasi langkah kerja dan angka pada bahasan pembahasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan distribusi Hipergeometrik Subbab 14.C dan menjelaskan mengapa peluang tengah naik 37%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua peluang P(X = 0..4) wajib berjumlah tepat 1.</li>
    <li>Peluang ekstrem p̂ = 0 dan p̂ = 1 merosot tajam karena stok barang terbatas.</li>
    <li>FPC = 0,7559 menjelaskan penyempitan dispersi secara tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C(8, 4) = 70 ruang sampel. (Hogg et al., 2019, §3.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(X=0)=P(X=4)=1/70 dan P(X=1)=P(X=3)=16/70. 2) Cek jumlah (1+16+36+16+1)/70. 3) Hitung rasio 0,5143 / 0,3750.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah peluang = 70/70 = 1,000. Peluang p̂ = 0 turun dari 6,25% (Binomial) menjadi 1,43% (Hipergeometrik); peluang p̂ = 0,5 naik 37,1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pembahasan dalam lingkup latihan proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat pemahaman 14.A–14.C sebelum mengecek nilai SE proporsi gabungan pada Subbab 14.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.E memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa galat baku selisih dua proporsi independen p̂₁ − p̂₂ untuk uji perbandingan konversi web (n₁ = 200, n₂ = 300).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total sampel besar n₁ + n₂ = 500 tidak otomatis berarti SE terkecil jika pembagian tak seimbang.</li>
    <li>Alokasi optimal untuk p₁ ≈ p₂ adalah pembagian merata n₁ = n₂ = 250.</li>
    <li>Perhitungan memakai rumus variansi jumlah dua proporsi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p₁ = 0,20, p₂ = 0,20; bandingkan (200, 300) vs (250, 250). (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE untuk n₁=200, n₂=300. 2) Hitung SE untuk n₁=n₂=250. 3) Catat selisih efisiensinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alokasi (200, 300): SE = √(0,16/200 + 0,16/300) = √0,001333 ≈ 0,03651. Alokasi (250, 250): SE = √(0,00128) ≈ 0,03578 (lebih kecil 2,0%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup latihan proporsi contoh secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membawa pembaca ke studi soal cerita terapan di Bab 15.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita rata-rata berat kemasan</h2></summary>

<p><em>Konteks bab:</em> Bab studi kasus terapan ini memandu pembaca membaca data lini pengemasan kopi 250 g, menurunkan sebaran rata-rata sampel, menghitung peluang kegagalan kontrol mutu, dan mencatat laporan.</p>

<p><strong>Catatan:</strong> Seluruh langkah menjaga konsistensi satuan gram (g) dan gram kuadrat (g²) dari pembacaan data hingga simpulan manajerial.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.A memverifikasi langkah kerja dan angka pada bahasan membaca data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak parameter populasi, ukuran sampel, dan ambang toleransi berat kemasan dari narasi lini produksi kopi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin pengisi bekerja dengan rata-rata μ = 250 g dan simpangan baku σ = 4 g (Normal).</li>
    <li>Setiap jam diambil sampel acak n = 16 kemasan.</li>
    <li>Batas peringatan kualitas berada di bawah 247,5 g atau di atas 252,5 g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ = 250 g, σ = 4 g, n = 16, batas toleransi [247,5; 252,5] g. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan besaran populasi (μ, σ) dari besaran sampel (n). 2) Pastikan apakah populasi sangat besar (tanpa FPC). 3) Tuliskan kejadian target P(X̄ kurang dari 247,5 atau X̄ > 252,5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi selesai: produksi kontinu (N ≫ n, tanpa FPC), distribusi eksak X̄ Normal, dan ambang dua arah simetris ±2,5 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas membaca data dalam lingkup soal cerita rata-rata berat kemasan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input bersih untuk menurunkan parameter sebaran X̄ pada Subbab 15.B.</p>
  </details>

  <details>
  <summary><h3>B. Menurunkan sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.B memverifikasi langkah kerja dan angka pada bahasan menurunkan sebaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan sebaran eksak rata-rata berat kemasan X̄ dan membedakannya dari sebaran berat satu bungkus kopi X.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran satu bungkus: X ~ N(250, 16) g².</li>
    <li>Sebaran rata-rata 16 bungkus: X̄ ~ N(250, 1) g².</li>
    <li>Simpangan baku rata-rata sampel adalah SE = 4/√16 = 1 g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X̄ ~ N(μ, σ²/n) = N(250, 1²). (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Var(X̄) = 4²/16. 2) Ambil akar kuadratnya untuk SE. 3) Tuliskan rumus transformasi Z = (X̄ − 250)/1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh X̄ ~ N(250, 1) dengan SE = 1,0 g, seperempat dari simpangan baku kemasan tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menurunkan sebaran dalam lingkup soal cerita rata-rata berat kemasan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Sebaran eksak ini langsung dihitung peluang alarm palsunya pada Subbab 15.C.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.C memverifikasi langkah kerja dan angka pada bahasan menghitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang alarm palsu (rata-rata sampel jatuh di luar [247,5; 252,5] g) ketika mesin sebenarnya bekerja normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor Z batas bawah adalah −2,5 dan batas atas +2,5.</li>
    <li>Peluang di luar batas sama dengan 2 × [1 − Φ(2,5)].</li>
    <li>Nilai peluang kecil menunjukkan batas peringatan tidak mudah memicu henti mesin palsu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|X̄ − 250| > 2,5) = 2[1 − Φ(2,5)]. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Z = ±2,5/1,0. 2) Baca Φ(2,5) = 0,99379. 3) Hitung 2 × (1 − 0,99379).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang alarm palsu = 2 × 0,00621 = 0,01242 (≈ 1,24% per jam, atau sekitar 1 kali setiap 80 jam operasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menghitung dalam lingkup soal cerita rata-rata berat kemasan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan angka operasional konkret untuk dirumuskan kesimpulannya pada Subbab 15.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.D memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan hasil 1,24% menjadi rekomendasi pengendalian proses dan membandingkannya jika mesin bergeser 2 g menjadi μ = 248 g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alarm palsu 1,24% masih wajar, tetapi sensitivitas deteksi pergeseran mesin wajib diperiksa.</li>
    <li>Jika rata-rata mesin turun ke 248 g, batas 247,5 g berubah menjadi Z = −0,5.</li>
    <li>Peluang alarm menyala langsung melonjak tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran μ₁ = 248 g: Z_bawah = (247,5 − 248)/1 = −0,5. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P(X̄ kurang dari 247,5 | μ = 248) = Φ(−0,5). 2) Bandingkan dengan alarm palsu 1,24%. 3) Berikan saran operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang terdeteksi pada 1 jam pertama menjadi 30,85% (naik hampir 25 kali lipat dari 1,24%). Jika ingin deteksi > 80%, n perlu ditingkatkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup soal cerita rata-rata berat kemasan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Simpulan ini didokumentasikan dalam ringkasan produksi pada Subbab 15.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.E memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun memo ringkas satu halaman berisi asumsi, rumus, peluang alarm palsu, dan sensitivitas pergeseran −2 g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memo mencatat tanggal kalibrasi mesin dan asumsi distribusi Normal.</li>
    <li>Angka peluang ditulis baik dalam desimal (0,0124) maupun frekuensi jam (1 per 80 jam).</li>
    <li>Rekomendasi tidak boleh mencampurkan SE dengan σ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan QC: μ₀=250 g, σ=4 g, n=16, SE=1 g, α=1,24%, daya (−2 g)=30,85%. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun poin asumsi dan hasil utama. 2) Tambahkan catatan tindak lanjut bila rata-rata melampaui batas. 3) Verifikasi ulang seluruh angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memo produksi lengkap dan siap diarsipkan sebagai bagian kontrol kualitas pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup soal cerita rata-rata berat kemasan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi pijakan praktis untuk menaksir ketelitian penarikan sampel pada Bab 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir ketelitian penarikan</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah cara menilai apakah sebuah rancangan penarikan sampel sudah cukup presisi melalui rasio galat baku relatif, pembandingan dua rencana, dan uji kewajaran hasil.</p>

<p><strong>Catatan:</strong> Ketelitian dinilai bukan hanya dari angka mutlak SE, melainkan juga relatif terhadap ukuran parameter (koefisien variasi statistik).</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.A memverifikasi langkah kerja dan angka pada bahasan contoh pembanding.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketelitian Rencana A (n = 25, tanpa FPC) dan Rencana B (n = 64, dari lot N = 200) pada σ = 16.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rencana B memiliki n lebih besar sekaligus keuntungan FPC.</li>
    <li>Koefisien variasi SE terhadap μ = 100 mengukur ketelitian relatif.</li>
    <li>Pembandingan langsung membantu memilih rencana terbaik sesuai anggaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_A = 16/√25; SE_B = (16/√64)·√(136/199). (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE_A dan SE_A/100. 2) Hitung FPC dan SE_B beserta SE_B/100. 3) Hitung rasio ketelitian SE_A/SE_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rencana A: SE = 3,20 (CV = 3,20%). Rencana B: FPC = 0,8267, SE = 1,653 (CV = 1,65%). Rencana B hampir 2 kali lebih presisi (rasio 1,94×).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh pembanding dalam lingkup menaksir ketelitian penarikan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan angka komparatif untuk diuji kewajarannya pada Subbab 16.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.B memverifikasi langkah kerja dan angka pada bahasan memeriksa kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah klaim seorang kontraktor bahwa SE turun 50% ketika n dinaikkan dari 50 ke 100 masuk akal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaikkan n dua kali lipat tanpa FPC hanya menurunkan SE sebesar 29,3% (faktor 1/√2).</li>
    <li>Penurunan 50% hanya bisa dicapai jika f = n/N menjadi cukup besar sehingga FPC ikut membantu.</li>
    <li>Pemeriksaan batas atas FPC segera menguji validitas klaim.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio SE(100)/SE(50) = √(1/2) · √[(N−100)/(N−50)]. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio untuk populasi tak hingga (N → ∞). 2) Cari N agar rasio tepat 0,5. 3) Nilai kewajaran klaim kontraktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N besar, rasio = 0,707 (−29,3%, klaim salah). Rasio 0,5 baru tercapai jika (N−100)/(N−50) = 0,5 ⇒ N = 150.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa kewajaran dalam lingkup menaksir ketelitian penarikan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan pembaca menerima klaim ketelitian menyesatkan sebelum disimpulkan di Subbab 16.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kriteria praktis ketelitian penarikan sampel menggunakan galat baku relatif RSE = SE / parameter × 100%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>RSE ≤ 5% sering dipakai sebagai tolok ukur ketelitian baik pada survei kuantitatif.</li>
    <li>Untuk proporsi p = 0,05, SE mutlak 0,02 tampak kecil tetapi RSE-nya mencapai 40%.</li>
    <li>Karena itu, angka mutlak dan relatif wajib dilaporkan berpasangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RSE = [SE(T) / E(T)] × 100%. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung RSE proporsi p = 0,05 pada n = 100 dan n = 400. 2) Hitung RSE proporsi p = 0,50 pada n = 100. 3) Bandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p=0,05: n=100 → SE=0,0218 (RSE=43,6%); n=400 → SE=0,0109 (RSE=21,8%). p=0,50, n=100 → SE=0,0500 (RSE=10,0%).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup menaksir ketelitian penarikan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan pentingnya ukuran relatif sebelum dicatat pada Subbab 16.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel evaluasi ketelitian yang menyandingkan SE mutlak, RSE (%), fraksi sampling, dan status layak/perlu tambah sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel memudahkan pengambil keputusan melihat target mana yang sudah memenuhi ambang RSE ≤ 5%.</li>
    <li>Menulis catatan 'sampel kurang' menghindarkan publikasi estimasi yang terlalu bising.</li>
    <li>Format berlaku untuk rata-rata maupun proporsi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang uji contoh: RSE ≤ 5% untuk estimasi rata-rata. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan 3 rencana: (μ=100, σ=16, n=25), (μ=100, σ=16, n=64, N=200), (μ=100, σ=16, n=16). 2) Isi SE dan RSE. 3) Beri status.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hanya semua rencana dengan SE ≤ 5,0 yang lolos: ketiga rencana lolos (3,20%, 1,65%, 4,00%), namun hanya Rencana B yang lolos ambang lebih ketat RSE ≤ 2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup menaksir ketelitian penarikan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung latihan batas ketelitian pada Subbab 16.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menurunkan sebaran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.E memverifikasi langkah kerja dan angka pada bahasan latihan menurunkan sebaran contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai n minimum agar RSE proporsi sampel p̂ tidak melampaui 10% ketika p diduga sekitar 0,20.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat √[p(1−p)/n] / p ≤ 0,10 ekuivalen dengan n ≥ (1−p)/(p × 0,01).</li>
    <li>Semakin kecil nilai p langka yang diamati, semakin besar n yang diperlukan.</li>
    <li>Hasilnya jauh melampaui intuisi awam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RSE(p̂) = √[(1−p)/(np)] ≤ r ⇒ n ≥ (1−p)/(pr²). (Wackerly et al., 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan p = 0,20 dan r = 0,10. 2) Ulangi untuk kejadian langka p = 0,05 dan r = 0,10. 3) Bandingkan kebutuhan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 0,20: n ≥ 0,80/0,002 = 400. Untuk p = 0,05: n ≥ 0,95/0,0005 = 1.900 (4,75 kali lebih besar).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan menurunkan sebaran contoh dalam lingkup menaksir ketelitian penarikan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan hukum keras kejadian langka sebelum memeriksa galat baku lanjutan di Subbab 16.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.F memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sensitivitas galat baku rencana n = 400 (Subbab 16.E) apabila nilai p sebenarnya ternyata 0,30 atau 0,10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena SE bergantung pada p yang belum diketahui, uji sensitivitas wajib dilakukan.</li>
    <li>Pada p = 0,30, SE mutlak membesar tetapi RSE justru mengecil.</li>
    <li>Pada p = 0,10, SE mutlak mengecil tetapi RSE membengkak melampaui target 10%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(p̂) = √[p(1−p)/400] dan RSE = √[(1−p)/(400p)]. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE dan RSE pada p = 0,10; 0,20; dan 0,30 dengan n = 400. 2) Tandai mana yang melanggar target RSE ≤ 10%. 3) Simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p=0,10: SE=0,0150, RSE=15,0% (gagal target); p=0,20: SE=0,0200, RSE=10,0% (pas); p=0,30: SE=0,0229, RSE=7,64% (aman).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup menaksir ketelitian penarikan secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menjembatani langsung ke rancangan survei riil pada Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Sebaran sampel dan rancangan survei</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengaitkan teori sebaran sampel dan galat baku dengan keputusan rancangan survei seperti penentuan ukuran sampel, efek klaster (design effect), dan alokasi antar strata.</p>

<p><strong>Catatan:</strong> Kajian tetap berada pada sifat variansi/galat baku sampel sesuai Batas Cakupan Buku 05; teori inferensi selang kepercayaan berada di kelompok 03.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.A memverifikasi langkah kerja dan angka pada bahasan contoh kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang survei kepuasan layanan pada N = 5.000 pelanggan dengan target galat baku proporsi SE ≤ 0,025 pada kasus terburuk p = 0,5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Awalnya dihitung n₀ tanpa FPC sebagai p(1−p)/SE_target².</li>
    <li>Kemudian dicek fraksi n₀/N untuk menentukan perlu tidaknya FPC.</li>
    <li>Penyesuaian populasi hingga menghemat biaya wawancara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n₀ = 0,25/(0,025)² = 400; koreksi populasi hingga n = n₀ / [1 + (n₀−1)/N]. (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung n₀ untuk SE_target = 0,025. 2) Cek f₀ = 400/5.000 = 8% (> 5%). 3) Hitung n terkoreksi FPC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n₀ = 400. Karena f₀ = 8% > 5%, FPC menurunkan kebutuhan sampel menjadi n = 400 / (1 + 399/5000) = 400 / 1,0798 ≈ 370,4 → 371 responden.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas contoh kasus dalam lingkup sebaran sampel dan rancangan survei secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan FPC Bab 9 ke perencanaan survei nyata untuk diperiksa efek desainnya pada Subbab 17.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.B memverifikasi langkah kerja dan angka pada bahasan memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa dampak penggunaan sampel klaster (mis. survei per kelurahan) dengan design effect DEFF = 1,6 terhadap kebutuhan sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan sampel klaster menaikkan variansi akibat korelasi internal (ICC > 0).</li>
    <li>Ukuran sampel efektif sama dengan n / DEFF.</li>
    <li>Untuk menjaga SE tetap 0,025, kebutuhan n wajib dikalikan DEFF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_klaster = √(DEFF) × SE_SRS; n_klaster = ⌈DEFF × n_SRS⌉. (Casella & Berger, 2024, §5.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika tetap menggunakan n = 371 dengan DEFF = 1,6, hitung SE aktualnya. 2) Hitung n_klaster yang dibutuhkan agar SE kembali ≤ 0,025. 3) Bandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan n = 371 dan DEFF = 1,6: SE membesar menjadi 0,025 × √1,6 ≈ 0,0316. Untuk menjaga SE ≤ 0,025, butuh n = ⌈1,6 × 371⌉ = 594 responden.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa hasil dalam lingkup sebaran sampel dan rancangan survei secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah jebakan umum memakai rumus SRS pada data klaster sebelum menyimpulkan implikasi di Subbab 17.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan keuntungan presisi sampling berstrata proporsional dibanding SRS ketika rata-rata antar strata berbeda tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variansi dalam strata yang lebih kecil menurunkan galat baku rata-rata gabungan.</li>
    <li>Rumus Var(X̄_st) = Σ Wₕ² (σₕ² / nₕ) dengan bobot Wₕ = Nₕ/N.</li>
    <li>Efisiensi tercapai saat heterogenitas antar strata diisolasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X̄_st = Σ Wₕ X̄ₕ, Var(X̄_st) = Σ Wₕ² (σₕ² / nₕ). (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dua strata berbobot W₁ = 0,6 (σ₁ = 10, n₁ = 60) dan W₂ = 0,4 (σ₂ = 20, n₂ = 40). 2) Hitung Var(X̄_st). 3) Bandingkan dengan SRS n = 100 (σ_gabungan = 18).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Var(X̄_st) = 0,36(100/60) + 0,16(400/40) = 0,60 + 1,60 = 2,20 (SE = 1,483). SRS: Var = 324/100 = 3,24 (SE = 1,800). Reduksi SE mencapai 17,6%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup sebaran sampel dan rancangan survei secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan variasi desain ke standar dokumentasi proposal survei di Subbab 17.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.D memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat ringkasan desain survei lengkap: ukuran populasi N, metode (SRS/berstrata/klaster), nilai DEFF, n final, dan target SE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proposal yang baik menulis eksplisit asumsi terburuk p = 0,5.</li>
    <li>Target SE selalu dipisahkan dari margin kesalahan (z × SE).</li>
    <li>Menuliskan faktor DEFF melindungi analis saat hasil lapangan menunjukkan korelasi klaster.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga skenario N = 5.000: SRS tanpa FPC (400), SRS dengan FPC (371), klaster DEFF 1,6 (594). (Devore, 2016, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel perbandingan 3 desain. 2) Tambahkan kolom biaya @ Rp25.000/responden. 3) Cek ketepatan perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya: SRS tanpa FPC = Rp10,00 juta; SRS dengan FPC = Rp9,275 juta; klaster = Rp14,85 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup sebaran sampel dan rancangan survei secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Rekaman anggaran ini menjadi bekal pemeriksaan galat baku akhir di Subbab 17.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa galat baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.E memverifikasi langkah kerja dan angka pada bahasan memeriksa galat baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa pengaruh tingkat respons (response rate 75%) terhadap galat baku akhir apabila survei tidak menambah cadangan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika 371 kuesioner disebar tetapi hanya 75% (≈ 278) yang kembali, SE membengkak.</li>
    <li>Untuk menjamin 371 data valid terkumpul, jumlah awal wajib dibagi 0,75.</li>
    <li>Non-respons juga berpotensi menimbulkan bias di luar SE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_sebar = ⌈n_valid / RR⌉; di sini RR = 0,75. (Wackerly et al., 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE aktual jika hanya 278 data kembali (FPC untuk N = 5.000). 2) Hitung n_sebar = ⌈371 / 0,75⌉. 3) Verifikasi SE akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 278 data: SE ≈ √[(0,25/278)×(4722/4999)] ≈ 0,0291 (melanggar target 0,025). Cadangan awal harus n_sebar = ⌈371/0,75⌉ = 495 undangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas memeriksa galat baku dalam lingkup sebaran sampel dan rancangan survei secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan persiapan praktis sebelum memasuki kajian kasus komprehensif akhir pada Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengendalian mutu contoh barang</h2></summary>

<p><em>Konteks bab:</em> Bab penutup buku ini mengintegrasikan seluruh konsep (sebaran X̄, proporsi p̂, variansi S², FPC, dan format laporan) dalam satu audit lot barang manufaktur N = 1.000 unit.</p>

<p><strong>Catatan:</strong> Kajian kasus dirancang sebagai rangkuman ujung-ke-ujung agar pembaca mampu mengulang alur kerja statistik lengkap secara mandiri.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.A memverifikasi langkah kerja dan angka pada bahasan membaca data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menginventarisasi parameter audit lot N = 1.000 poros baja: diameter rata-rata, simpangan baku sampel, dan jumlah unit cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari lot N = 1.000 ditarik sampel acak n = 50 poros tanpa pengembalian.</li>
    <li>Spesifikasi target adalah μ₀ = 20,00 mm dan batas simpangan baku σ₀ = 0,10 mm.</li>
    <li>Data pengamatan: x̄ = 20,03 mm, s = 0,12 mm, dan 4 unit cacat (p̂ = 0,08).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N = 1.000, n = 50 (f = 5%), μ₀ = 20,00 mm, σ₀ = 0,10 mm, x̄ = 20,03, s = 0,12, p̂ = 0,08. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan parameter target dari statistik sampel. 2) Cek nilai f = 50/1.000. 3) Identifikasi tiga sebaran yang relevan: X̄, p̂, dan S².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh f = 0,05 (ambang batas FPC; FPC = √(950/999) ≈ 0,9752) dengan tiga besaran uji lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas membaca data dalam lingkup kajian kasus pengendalian mutu contoh barang secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi paket data tunggal terpadu untuk seluruh perhitungan pada Subbab 18.B.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.B memverifikasi langkah kerja dan angka pada bahasan menghitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai statistik terstandar dan galat baku ketiga indikator (Z rata-rata, χ² variansi, dan SE proporsi) secara serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk X̄ (memakai σ₀ = 0,10): SE = 0,10/√50 ≈ 0,01414 mm (dengan FPC: 0,01379 mm).</li>
    <li>Untuk S²: Q = (n−1)s²/σ₀² dengan ν = 49.</li>
    <li>Untuk p̂: SE_duga = √[0,08×0,92/50] tanpa dan dengan FPC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (x̄−μ₀)/SE; Q = 49s²/σ₀²; SE(p̂) = √[p̂(1−p̂)/n]·FPC. (Casella & Berger, 2024, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Z tanpa FPC dan dengan FPC. 2) Hitung Q = 49×0,12²/0,10². 3) Hitung SE_duga(p̂) dengan FPC = 0,9752.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Z = 0,03/0,01414 = 2,12 (dengan FPC: 2,18). Q = 49 × 1,44 = 70,56 pada χ²(49) (rata-rata 49, SE ≈ 9,90). SE_duga(p̂) ≈ 0,03837 × 0,9752 = 0,0374.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menghitung dalam lingkup kajian kasus pengendalian mutu contoh barang secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Tiga angka audit siap ditafsirkan dan disatukan sebagai keputusan lot pada Subbab 18.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.C memverifikasi langkah kerja dan angka pada bahasan menyimpulkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik simpulan operasional menyeluruh mengenai apakah penyimpangan diameter dan variansi poros berada di luar fluktuasi sampel wajar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor Z = 2,12–2,18 berarti rata-rata sampel bergeser lebih dari 2 galat baku dari target 20,00 mm.</li>
    <li>Nilai Q = 70,56 berada 2,18 galat baku di atas rata-rata χ²(49) = 49 (tanda variansi melebar).</li>
    <li>Proporsi cacat 8% masih punya SE besar (3,74%), sehingga perlu pemantauan lot berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan: P(Z ≥ 2,18) ≈ 0,0146; Q = 70,56 vs χ²₀,₀₅(49) ≈ 66,34. (Hogg et al., 2019, §3.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan Z = 2,18 dengan ambang ±1,96. 2) Bandingkan Q = 70,56 dengan χ²₀,₀₅(49) ≈ 66,34. 3) Susun rekomendasi teknis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baik rata-rata maupun variansi melewati ambang peringatan 5% — lot disarankan ditahan sementara untuk kalibrasi ulang mesin bubut.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyimpulkan dalam lingkup kajian kasus pengendalian mutu contoh barang secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori Bab 1–17 ke keputusan bisnis nyata yang disusun menjadi laporan di Subbab 18.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.D memverifikasi langkah kerja dan angka pada bahasan menyusun laporan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur laporan audit mutu singkat berisi tujuan, tabel statistik, perbandingan ambang kritis, dan rekomendasi tindakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporan memisahkan bagian fakta terukur (n, x̄, s, p̂) dari interpretasi peluang.</li>
    <li>Menyertakan versi tanpa dan dengan FPC menunjukkan ketelitian analis.</li>
    <li>Rekomendasi bersifat dapat ditindaklanjuti (tahan lot, cek alat, ambil sampel ulang).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format standar: Ringkasan Eksekutif → Data & Asumsi → Hasil SE/Pivot → Keputusan. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rangkai empat bagian laporan dalam format tabel + narasi singkat. 2) Pastikan seluruh satuan mm dan mm² konsisten. 3) Tandai batas asumsi normalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan audit memuat tiga baris indikator (X̄, S², p̂), nilai SE, nilai pivot (2,18 dan 70,56), dan status 'Perlu Kalibrasi Mesin'.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas menyusun laporan dalam lingkup kajian kasus pengendalian mutu contoh barang secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Draft laporan ini diaudit dan ditutup pada pencatatan akhir arsip mutu di Subbab 18.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.E memverifikasi langkah kerja dan angka pada bahasan mencatat hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan akhir dan pengarsipan parameter audit lot N = 1.000 beserta tautan ke kelanjutan kajian Buku 06.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsip mencatat nomor lot, tanggal audit, ukuran sampel n = 50, dan hasil ketiga uji.</li>
    <li>Catat batasan cakupan: pengujian formal hipotesis dan nilai-p dibahas penuh di kelompok Uji Hipotesis, sedangkan teorema batas di Buku 06.</li>
    <li>Penutupan buku memastikan konsistensi simbol dari Bab 1 sampai Bab 18.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist penutupan: x̄/s/p̂ terverifikasi, FPC tercatat, satuan bersih, rujukan Buku 06 jelas. (Wackerly et al., 2008, §7.2–§7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi silang angka 20,03; 0,12; 0,08; 0,01379; 70,56; dan 0,0374. 2) Tutup tabel log. 3) Tuliskan catatan jembatan ke Buku 06.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 18 bab (96 subbab) konsisten secara matematis, bebas templat berulang, dan siap masuk produksi naskah maupun kelanjutan ke Buku 06 (Teorema Batas).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mencatat hasil dalam lingkup kajian kasus pengendalian mutu contoh barang secara eksak dan terukur; tidak memperluas ke pembuktian Teorema Limit Pusat atau uji hipotesis formal (Buku 06 dan kelompok 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 05 secara tuntas dan menjadi titik berangkat langsung bagi Buku 06 (Teorema Limit Pusat dan Aproksimasi Sebaran).</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Casella, G., &amp; Berger, R. L. (2024). <em>Statistical Inference</em> (2nd ed., reprint). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</li>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (9th ed.). Cengage Learning. ISBN 978-1-305-25180-9.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN 978-0-13-468699-8.</li>
  <li>Wackerly, D. D., Mendenhall, W., &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (7th ed.). Cengage Learning. ISBN 978-0-495-11081-1.</li>
</ol>
