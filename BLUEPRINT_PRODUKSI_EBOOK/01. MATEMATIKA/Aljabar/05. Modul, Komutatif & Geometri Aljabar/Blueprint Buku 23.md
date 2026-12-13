<h1>Modul atas Gelanggang: Generator, Relasi, dan Modul Bebas</h1>
<h2>Daftar Bab Buku 23</h2>
<details>
<summary><h2>Bab 1: Aksi skalar dan aksioma modul</h2></summary>
<p><strong>Catatan:</strong> Batas: penetapan struktur R-modul kiri unital atas gelanggang komutatif bersatuan 1, pemisahan tipe skalar dan unsur modul, serta penurunan sifat dasar dari aksioma. Contoh baku atas gelanggang tetap dibahas di Bab 2.</p>
<details>
<summary><h3>A. Tipe skalar dan unsur modul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: aksi skalar menggabungkan dua himpunan berbeda, yakni gelanggang skalar R dan grup abelian M, tanpa mewajibkan perkalian antarunsur M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tipe skalar r ∈ R dari unsur modul m ∈ M sebelum menghitung hasil kali skalar rm ∈ M.</p>
<h4>Poin bahasan</h4>
<p>• Pasangan himpunan (R, M) sebagai input aksi skalar; • Domain fungsi aksi R × M → M; • Ketiadaan operasi perkalian internal M × M → M pada modul umum</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan gelanggang komutatif bersatuan R dan grup abelian aditif (M, +). Aksi skalar adalah pemetaan μ : R × M → M yang menuliskan μ(r, m) = rm (atau r · m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi gelanggang skalar R beserta operasi (+, ·) dan elemen satuannya 1_R. 2) Identifikasi grup abelian (M, +) beserta elemen nolnya 0_M. 3) Untuk pasangan (r, m), pastikan r ∈ R di kiri dan m ∈ M di kanan; tolak ekspresi m₁ · m₂ kecuali M memiliki struktur aljabar tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ dan M = ℤ², ambil r = 3 ∈ ℤ dan m = (2, -5) ∈ ℤ². Hasil aksinya adalah 3 · (2, -5) = (6, -15) ∈ ℤ², sedangkan perkalian (2, -5) · (1, 4) tidak didefinisikan oleh aksi modul. Latihan: Tentukan apakah ekspresi (2 + 3i) · (1, -2) sah pada ℝ-modul ℝ² dan beri alasannya (tidak sah karena 2 + 3i ∉ ℝ).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk gelanggang komutatif bersatuan R; bimodul dan gelanggang tak-komutatif berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: grup abelian (Buku 12) dan gelanggang (Buku 17). Menyiapkan Bab 1B–1E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap modul harus memiliki perkalian antarvektor m₁m₂ sebagaimana gelanggang; padahal M hanya dituntut menjadi grup abelian aditif.</p>
</details>
<details>
<summary><h3>B. Distribusi skalar atas penjumlahan unsur</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: satu skalar tetap r ∈ R mendistribusikan diri ke dua unsur modul m, n ∈ M melalui penjumlahan pada M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa hukum distribusi kiri r(m + n) = rm + rn untuk sebarang r ∈ R dan m, n ∈ M.</p>
<h4>Poin bahasan</h4>
<p>• Penjumlahan m + n dilakukan di grup M sebelum atau sesudah dikali skalar r; • Pemeriksaan kesamaan dua ruas pada koordinat atau kelas kongruensi; • Contoh kegagalan distribusi pada aksi tak-linear</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksioma distribusi pertama mensyaratkan ∀r ∈ R, ∀m, n ∈ M berlaku r(m + n) = rm + rn, di mana + pada kedua ruas adalah operasi penjumlahan di M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jumlah m + n di M lalu terapkan aksi skalar r(m + n). 2) Hitung rm dan rn secara terpisah lalu jumlahkan di M. 3) Bandingkan kedua hasil untuk sebarang pasangan (m, n) ∈ M × M, bukan hanya contoh numerik tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ/6ℤ sebagai ℤ-modul, ambil r = 4, m = [2], n = [5]. Ruas kiri: 4([2] + [5]) = 4[1] = [4]. Ruas kanan: 4[2] + 4[5] = [8] + [20] = [2] + [2] = [4] (cocok). Sebaliknya, aksi r ⋆ (x, y) = (rx, y + r) pada ℝ² gagal karena 2 ⋆ ((1, 0) + (0, 1)) = (2, 3) ≠ (2, 2) + (0, 3) = (2, 5). Latihan: Uji distribusi kiri untuk aksi r ⋆ m = r²m pada ℤ-modul ℤ (distribusi kiri ini tetap lolos karena r²(m + n) = r²m + r²n, misalnya untuk r = 2, m = 1, n = 2 diperoleh 2²(1 + 2) = 12 = 4(1) + 4(2); tetapi aksi ini gagal pada distribusi penjumlahan skalar di Bab 1C).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk aksioma pertama R-modul; tiga aksioma lainnya diperiksa terpisah di Bab 1C–1E.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 1A; digunakan bersama Bab 1C pada definisi peta linear (Bab 5A). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menguji hukum distribusi hanya pada pasangan nol atau skalar r = 1 sehingga cacat aksi tak-linear tersembunyi.</p>
</details>
<details>
<summary><h3>C. Distribusi penjumlahan skalar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: penjumlahan dua skalar r + s terjadi di dalam gelanggang R, sedangkan penjumlahan rm + sm terjadi di dalam modul M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan (r + s)m = rm + sm dari r(m + n) = rm + rn melalui jenis operasi penjumlahan di tiap ruas.</p>
<h4>Poin bahasan</h4>
<p>• Penjumlahan r + s pada gelanggang R; • Penjumlahan rm + sm pada grup abelian M; • Contoh aksi yang lolos distribusi Bab 1B tetapi gagal pada Bab 1C</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksioma distribusi kedua mensyaratkan ∀r, s ∈ R, ∀m ∈ M berlaku (r +_R s) · m = r · m +_M s · m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jumlahkan r + s dalam R, lalu kalikan hasilnya pada m ∈ M. 2) Hitung rm dan sm dalam M lalu jumlahkan keduanya dalam M. 3) Verifikasi kesamaan secara simbolik untuk r, s, m sembarang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau R = ℤ dan M = ℝ dengan aksi r ⋆ m = r²m. Untuk r = 1, s = 1, m = 3: ruas kiri (1 + 1)² · 3 = 12, sedangkan ruas kanan 1² · 3 + 1² · 3 = 6 ≠ 12, sehingga gagal menjadi modul. Untuk aksi baku rm pada ℤ × ℤ/5ℤ → ℤ/5ℤ dengan r = 2, s = 4, m = [3]: (2 + 4)[3] = 6[3] = [3] dan 2[3] + 4[3] = [1] + [2] = [3]. Latihan: Uji apakah r ⋆ (x, y) = (rx, 0) pada ℝ² atas ℝ memenuhi (r + s) ⋆ (x, y) = r ⋆ (x, y) + s ⋆ (x, y) (ya, memenuhi distribusi ini, tetapi gagal di aksi satuan Bab 1E).</p>
<h4>Batas Cakupan</h4>
<p>Hanya memeriksa kompatibilitas penjumlahan skalar terhadap satu unsur modul tetap.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 1B; bersama Bab 1D–1E membentuk daftar lengkap aksioma modul. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Artin, Algebra Ed. 2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan penjumlahan +_R di gelanggang dengan +_M di modul ketika elemen R dan M kebetulan berasal dari himpunan yang sama tetapi dengan modulus berbeda.</p>
</details>
<details>
<summary><h3>D. Asosiatif campuran perkalian skalar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: hukum (rs)m = r(sm) menyambungkan perkalian di R dengan komposisi aksi skalar pada M tanpa memerlukan perkalian antarvektor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan hukum asosiatif campuran (rs)m = r(sm) pada aksi modul dan menafsirkan setiap r ∈ R sebagai endomorfisme aditif pada M.</p>
<h4>Poin bahasan</h4>
<p>• Perkalian rs di dalam R versus komposisi aksi r(sm) di M; • Interpretasi aksi skalar sebagai homomorfisme gelanggang R → End_ℤ(M); • Contoh kegagalan aksi konjugasi atau pembagian</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksioma asosiatif campuran mensyaratkan ∀r, s ∈ R, ∀m ∈ M berlaku (rs) · m = r · (s · m), di mana rs adalah hasil kali di R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung hasil kali skalar t = rs di dalam R, lalu terapkan tm. 2) Terapkan s pada m guna mendapat n = sm ∈ M, lalu terapkan r pada n. 3) Buktikan kedua ekspresi identik untuk sebarang r, s ∈ R dan m ∈ M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℂ dan M = ℂ dengan aksi r ⋆ m = r̄ · m (konjugat skalar dikali m), aksi ini selalu memenuhi asosiatif campuran karena (rs)̄ = r̄s̄, misalnya untuk r = i, s = 1 + i, m = 1 diperoleh (i(1 + i)) ⋆ 1 = (-1 + i)̄ · 1 = -1 - i = ī · ((1 + i)̄ · 1) = (-i)(1 - i). Sebaliknya, jika aksi didefinisikan r ⋆ m = r · m̄ (konjugat pada m), maka (i · i) ⋆ 1 = (-1) · 1 = -1, sedangkan i ⋆ (i ⋆ 1) = i ⋆ i = i · (-i) = +1 ≠ -1 (gagal). Latihan: Buktikan bahwa pada R = M₂(ℝ) (jika diperluas ke tak-komutatif) atau R = ℝ[x] dengan f(x) ⋆ v = f(T)(v), asosiatif campuran berlaku karena (fg)(T) = f(T) ∘ g(T).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kompatibilitas multiplikatif; komposisi operator polinomial dibahas lengkap di Bab 18A.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 1C; interpretasi R → End_ℤ(M) menopang Bab 5E dan Bab 18A. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap (rs)m otomatis benar tanpa mengecek arah urutan operasi atau efek transformasi non-homomorfik pada m.</p>
</details>
<details>
<summary><h3>E. Aksi satuan unital dan sifat turunan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: aksioma 1_R · m = m menyingkirkan aksi degeneratif nol pada modul tak-nol dan menurunkan sifat 0_R · m = 0_M serta (-1_R) · m = -m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa syarat unital 1_R · m = m dan menurunkan tiga identitas dasar modul dari keempat aksioma.</p>
<h4>Poin bahasan</h4>
<p>• Syarat modul unital 1_R · m = m; • Penolakan aksi nol r ⋆ m = 0_M pada M ≠ {0}; • Penurunan 0_R · m = 0_M, r · 0_M = 0_M, dan (-r) · m = -(rm) = r · (-m)</p>
<h4>Definisi &amp; notasi</h4>
<p>Suatu R-modul unital memenuhi 1_R · m = m untuk setiap m ∈ M. Identitas turunan meliputi: 0_R · m = 0_M, r · 0_M = 0_M, dan (-r)m = -(rm) = r(-m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk membuktikan 0_R · m = 0_M: tulis 0_R · m = (0_R + 0_R)m = 0_R · m + 0_R · m lalu batalkan di grup (M, +). 2) Untuk (-1_R)m = -m: hitung m + (-1_R)m = (1_R - 1_R)m = 0_R · m = 0_M. 3) Untuk menguji aksi nol pada M ≠ {0}: pilih m ≠ 0_M dan periksa 1_R · m = 0_M ≠ m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ/3ℤ dan R = ℤ, definisikan aksi r ⋆ m = [0] untuk semua r, m. Keempat aksioma distribusi dan asosiatif terpenuhi (0 = 0 + 0), tetapi 1 ⋆ [1] = [0] ≠ [1], sehingga gagal menjadi ℤ-modul unital. Sebaliknya, pada modul nol M = {0}, aksi 1_R · 0 = 0 terpenuhi sehingga {0} adalah R-modul sah. Latihan: Buktikan bahwa jika rm = 0_M dan r ∈ R^× (unit), maka m = 0_M (petunjuk: kalikan dari kiri dengan r⁻¹).</p>
<h4>Batas Cakupan</h4>
<p>Seluruh modul di buku ini wajib unital; modul tak-unital tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1; seluruh identitas turunan dipakai langsung pada contoh Bab 2 dan submodul Bab 3. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Artin, Algebra Ed. 2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pemeriksaan 1_R · m = m saat memverifikasi struktur modul, atau mengira rm = 0 selalu memaksa r = 0 atau m = 0 bila R bukan medan.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Contoh baku modul atas gelanggang tetap</h2></summary>
<p><strong>Catatan:</strong> Batas: membangun intuisi melalui lima keluarga contoh standar dengan gelanggang skalar tetap. Uji penutupan submodul dibahas di Bab 3.</p>
<details>
<summary><h3>A. Grup abelian sebagai ℤ-modul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap grup abelian (A, +) memiliki tepat satu struktur ℤ-modul unital yang diturunkan dari penjumlahan berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun aksi skalar bilangan bulat n · a pada sebarang grup abelian (A, +) dan membuktikan ketunggalannya.</p>
<h4>Poin bahasan</h4>
<p>• Aksi n · a untuk n &gt; 0, n = 0, dan n &lt; 0; • Verifikasi keempat aksioma ℤ-modul; • Ketunggalan struktur ℤ-modul pada grup abelian A</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk grup abelian (A, +), aksi ℤ × A → A didefinisikan oleh: 0 · a = 0_A, n · a = a + … + a (n suku) untuk n &gt; 0, dan (-n) · a = -(n · a) untuk n &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan n · a secara rekursif per kasus tanda n. 2) Buktikan (m + n)a = ma + na dengan induksi dan pembagian kasus tanda. 3) Untuk ketunggalan, tunjukkan setiap struktur ℤ-modul wajib memenuhi 1 · a = a dan n · a = (1 + … + 1)a = a + … + a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada A = ℤ/10ℤ, hitung (-3) · [4] = -(3 · [4]) = -[12] = -[2] = [8]. Pada grup abelian non-siklik A = ℤ/2ℤ × ℤ/4ℤ, hitung 3 · ([1], [3]) = ([3 mod 2], [9 mod 4]) = ([1], [1]). Latihan: Hitung (-5) · [7] pada ℤ/12ℤ dan buktikan bahwa 6 · x = 0 untuk setiap x ∈ ℤ/2ℤ × ℤ/3ℤ (jawaban: [1]; 6·(a,b) = (0,0)).</p>
<h4>Batas Cakupan</h4>
<p>Khusus untuk gelanggang skalar R = ℤ; tidak mencakup aksi gelanggang polinomial.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 1E; menjadi sumber contoh utama untuk modul siklik (Bab 9) dan torsi (Bab 10). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira A harus berupa grup siklik atau berhingga agar bisa dipandang sebagai ℤ-modul, atau lupa menangani kasus n &lt; 0.</p>
</details>
<details>
<summary><h3>B. Gelanggang dan ideal sebagai modul atas dirinya sendiri</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap gelanggang R adalah R-modul atas dirinya sendiri melalui perkalian gelanggang, dan setiap ideal I ⊆ R otomatis menjadi R-modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa bahwa R dan idealnya I ⊆ R membentuk R-modul, serta mengidentifikasi submodul dari R tepat sama dengan ideal dari R.</p>
<h4>Poin bahasan</h4>
<p>• Aksi skalar sebagai perkalian gelanggang R × R → R; • Ketertutupan ideal I terhadap perkalian sebarang r ∈ R; • Gelanggang perluasan S ⊇ R sebagai R-modul melalui restriksi perkalian</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk gelanggang komutatif R, pemetaan (r, x) ↦ rx menjadikan R sebagai R-modul. Jika I ⊆ R ideal, pembatasan (r, x) ↦ rx pada R × I → I menjadikan I sebuah R-modul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan distributivitas dan asosiatif perkalian gelanggang R untuk memverifikasi aksioma R-modul. 2) Untuk ideal I, cek x + y ∈ I dan rx ∈ I bagi semua r ∈ R, x, y ∈ I. 3) Jika φ : R → S homomorfisme gelanggang bersatuan, definisikan r · s = φ(r)s untuk menjadikan S sebagai R-modul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ideal I = (x, y) ⊆ ℚ[x, y] adalah ℚ[x, y]-modul; ambil r = x + 1 dan m = 2x - y, maka r · m = 2x² + 2x - xy - y ∈ I. Melalui inklusi ℤ ↪ ℚ, ℚ menjadi ℤ-modul. Melalui proyeksi π : ℤ → ℤ/5ℤ, ℤ/5ℤ menjadi ℤ-modul dengan 7 · [2] = [14] = [4]. Latihan: Buktikan bahwa himpunan bagian dari R yang menjadi R-submodul dari R tepat merupakan ideal-ideal dari R.</p>
<h4>Batas Cakupan</h4>
<p>Karena R komutatif, ideal kiri, kanan, dan dua sisi berimpit.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori ideal (Buku 17–18) dengan modul; dipakai pada Bab 9C (R/Ann(m)) dan Bab 14C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ideal sejati I ⊊ R tidak bisa menjadi R-modul karena 1_R ∉ I; padahal 1_R bertindak sebagai skalar pada elemen I (1_R · x = x ∈ I), bukan sebagai anggota I.</p>
</details>
<details>
<summary><h3>C. Ruang vektor sebagai modul atas medan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: ruang vektor atas medan F adalah kasus khusus R-modul ketika setiap skalar tak-nol memiliki invers perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa aksioma ruang vektor identik dengan aksioma F-modul ketika R = F adalah medan.</p>
<h4>Poin bahasan</h4>
<p>• Kesamaan delapan/empat aksioma ruang vektor dengan aksioma F-modul; • Peran invers skalar r⁻¹ ∈ F dalam menghilangkan pembagi nol dan torsi; • Perbandingan ruang vektor ℝⁿ dengan ℤⁿ</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika F adalah medan, maka setiap F-modul V disebut ruang vektor atas F. Sebaliknya, setiap ruang vektor atas F adalah F-modul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cocokkan daftar aksioma grup abelian (V, +) dan empat hukum skalar F × V → V. 2) Bandingkan konsekuensi keberadaan r⁻¹: jika rv = 0 dengan r ≠ 0, kalikan r⁻¹ guna mendapat v = 0 (sifat ini gagal pada ℤ-modul umum).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada F = ℚ dan V = ℚ², persamaan 3(x, y) = (6, -9) memiliki solusi tunggal (x, y) = 3⁻¹(6, -9) = (2, -3). Sebaliknya, pada ℤ-modul M = ℤ/6ℤ, persamaan 3 · m = [0] memiliki tiga solusi ([0], [2], [4]) karena 3 tidak memiliki invers di ℤ. Latihan: Berikan contoh persamaan rv = w di ℤ/8ℤ yang memiliki lebih dari satu solusi v ∈ ℤ/8ℤ dan bandingkan dengan 𝔽₂-modul 𝔽₂³ (misal 2v = [4] di ℤ/8ℤ punya solusi [2] dan [6]).</p>
<h4>Batas Cakupan</h4>
<p>Teori dimensi dan eliminasi Gauss ruang vektor mengacu ke Buku 09; di sini hanya sebagai pembanding skalar.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan Buku 09 (Ruang Vektor) ke Bab 2B; menjadi landasan kontras pada Bab 14 dan Bab 15A. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §5; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan pembagian skalar (1/r) secara otomatis pada modul atas gelanggang bukan medan.</p>
</details>
<details>
<summary><h3>D. Hasil kali langsung berhingga dan modul fungsi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: hasil kali Kartesius M₁ × … × M_k dan himpunan fungsi Fun(X, M) mewarisi struktur R-modul melalui operasi komponen demi komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa M × N dan Fun(X, M) adalah R-modul atas gelanggang skalar R yang sama melalui operasi titik demi titik.</p>
<h4>Poin bahasan</h4>
<p>• Operasi penjumlahan dan skalar komponen demi komponen pada M × N; • Syarat gelanggang skalar R harus sama pada semua faktor; • Modul fungsi Fun(X, M) dengan operasi titik demi titik</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan dua R-modul M dan N, pada M × N didefinisikan (m₁, n₁) + (m₂, n₂) = (m₁ + m₂, n₁ + n₂) dan r(m, n) = (rm, rn). Untuk sebarang himpunan X, Fun(X, M) bermuatan (f + g)(x) = f(x) + g(x) dan (rf)(x) = r · f(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa bahwa (M × N, +) adalah grup abelian dengan nol (0_M, 0_N). 2) Verifikasi keempat aksioma skalar pada tiap koordinat secara terpisah. 3) Untuk Fun(X, M), evaluasi kedua ruas aksioma pada titik sembarang x ∈ X.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ, tinjau M = ℤ/4ℤ × ℤ/6ℤ. Hitung 3 · ([2], [5]) + ([1], [4]) = ([6], [15]) + ([1], [4]) = ([7], [19]) = ([3], [1]). Untuk Fun({a, b}, ℤ/3ℤ), jika f(a)=[1], f(b)=[2], maka (2f)(a)=[2], (2f)(b)=[1]. Latihan: Buktikan bahwa Rⁿ = R × … × R (n faktor) adalah R-modul untuk sebarang n ≥ 1.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas hasil kali berhingga dan ruang fungsi penuh; jumlah langsung berindeks tak-berhingga dibahas di Bab 12A dan Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 2A–2C; dipakai pada jumlah langsung eksternal Bab 4D dan modul bebas Rⁿ di Bab 11B. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membentuk hasil kali M × N sebagai modul tunggal ketika M adalah ℝ-modul dan N adalah ℤ-modul tanpa menyamakan gelanggang skalarnya terlebih dahulu.</p>
</details>
<details>
<summary><h3>E. Modul dibangun berhingga versus kardinalitas berhingga</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: istilah 'dibangun berhingga' membatasi banyaknya generator, bukan banyaknya elemen dalam modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan modul berhingga (kardinalitas |M| &lt; ∞) dari modul dibangun berhingga menggunakan ℤ dan ℤ[x].</p>
<h4>Poin bahasan</h4>
<p>• Kardinalitas |M| versus banyaknya elemen pembangkit; • Contoh |M| = ∞ tetapi dibangun berhingga: ℤ atas ℤ; • Contoh |M| = ∞ dan tidak dibangun berhingga: ℤ[x] atas ℤ</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M disebut berhingga (kardinalitas) jika |M| &lt; ∞, sedangkan M disebut dibangun berhingga atas R jika terdapat himpunan berhingga {m₁, …, m_n} ⊆ M sehingga setiap m ∈ M berbentuk ∑ r_i m_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah 1 elemen sudah membangkitkan seluruh M atas R (misal ℤ = ℤ · 1). 2) Bandingkan dengan kardinalitas |M|. 3) Untuk menyangkal keterbangkitan berhingga, gunakan argumen batas derajat atau penyebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = ℤ atas R = ℤ memiliki kardinalitas tak-berhingga (|ℤ| = ℵ₀), namun dibangun oleh satu unsur {1} karena setiap n ∈ ℤ berbentuk n · 1. Sebaliknya, M = ℤ/2ℤ × ℤ/3ℤ berhingga (|M| = 6) dan dibangun oleh ([1], [1]). Sementara itu, ℤ[x] sebagai ℤ-modul tidak dibangun berhingga karena kombinasi ℤ-linear dari berhingga banyak polinomial berderajat ≤ D tidak pernah mencapai x^(D+1). Latihan: Berikan contoh ℚ-modul yang berdimensi 1 (dibangun berhingga) namun berkardinalitas tak-berhingga (jawaban: ℚ itu sendiri).</p>
<h4>Batas Cakupan</h4>
<p>Konsep lengkap rentang dan himpunan pembangkit dibahas sistematis di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dengan mematahkan kerancuan istilah; menyiapkan Bab 8A–8F. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan 'modul berhingga' (finite module dalam arti finitely generated) dengan 'himpunan berhingga' (|M| &lt; ∞).</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Submodul dan uji ketertutupan</h2></summary>
<p><strong>Catatan:</strong> Batas: syarat perlu dan cukup agar subhimpunan N ⊆ M menjadi R-submodul, teknik penolakan, serta himpunan solusi homogen versus afin. Operasi antar-submodul dibahas di Bab 4.</p>
<details>
<summary><h3>A. Kriteria submodul dua langkah dan satu langkah</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: N ⊆ M adalah R-submodul jika dan hanya jika N tak-kosong, tertutup terhadap selisih (atau penjumlahan), dan tertutup terhadap perkalian semua skalar r ∈ R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dan menerapkan kriteria submodul pada sebarang subhimpunan N ⊆ M.</p>
<h4>Poin bahasan</h4>
<p>• Syarat tak-kosong (umumnya 0_M ∈ N); • Kriteria dua langkah: m + n ∈ N dan rm ∈ N; • Kriteria satu langkah: rm + n ∈ N untuk semua r ∈ R dan m, n ∈ N (atau m + rn ∈ N)</p>
<h4>Definisi &amp; notasi</h4>
<p>Subhimpunan N ⊆ M disebut R-submodul dari M (ditulis N ≤ M) jika N adalah subgrup dari (M, +) dan tertutup terhadap aksi skalar R, yaitu r · n ∈ N untuk semua r ∈ R, n ∈ N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek 0_M ∈ N (menjamin N ≠ ∅). 2) Ambil m, n ∈ N sembarang lalu buktikan m - n ∈ N (atau buktikan m + n ∈ N dan r · m ∈ N karena (-1)m = -m). 3) Atau gunakan uji satu langkah: buktikan r · m + n ∈ N untuk semua r ∈ R, m, n ∈ N (dengan r = -1 memberi m - n, dan n = 0 memberi rm).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ³, misalkan N = {(x, y, z) ∈ ℤ³ : x - 2y + 3z = 0}. Cek 0: (0,0,0) memenuhi 0 = 0. Ambil u = (x₁,y₁,z₁) dan v = (x₂,y₂,z₂) di N serta r ∈ ℤ. Maka untuk ru + v = (rx₁+x₂, ry₁+y₂, rz₁+z₂), didapat (rx₁+x₂) - 2(ry₁+y₂) + 3(rz₁+z₂) = r(x₁-2y₁+3z₁) + (x₂-2y₂+3z₂) = r(0) + 0 = 0, jadi N ≤ ℤ³. Latihan: Uji apakah N = {(x, y) ∈ ℤ² : x ≡ y (mod 4)} merupakan ℤ-submodul dari ℤ² (ya, karena r(x₁-y₁) + (x₂-y₂) tetap habis dibagi 4).</p>
<h4>Batas Cakupan</h4>
<p>Hanya menguji subhimpunan dari modul M yang sudah diketahui sah.</p>
<h4>Keterkaitan</h4>
<p>Memakai identitas (-1)m = -m dari Bab 1E; menjadi alat utama pada Bab 4 dan Bab 6A–6B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa ketertutupan terhadap penjumlahan m + n dan melupakan ketertutupan aksi skalar rm, atau hanya menguji skalar r = 1.</p>
</details>
<details>
<summary><h3>B. Subgrup aditif yang gagal menjadi submodul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: ketertutupan aditif saja tidak menjamin ketertutupan skalar; subgrup aditif dapat gagal menjadi submodul jika gelanggang skalarnya terlalu besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menolak suatu subgrup aditif H ⊆ M sebagai R-submodul dengan menunjukkan saksi skalar r ∈ R dan h ∈ H sehingga rh ∉ H.</p>
<h4>Poin bahasan</h4>
<p>• Pemisahan struktur subgrup (ℤ-submodul) dari R-submodul; • Contoh klasik ℤ ⊊ ℚ sebagai ℚ-submodul yang gagal; • Saksi eksplisit kegagalan ketertutupan skalar</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan H ⊆ M adalah subgrup aditif (yakni ℤ-submodul) yang bukan R-submodul jika H tertutup terhadap selisih tetapi ∃r ∈ R, ∃h ∈ H sehingga rh ∉ H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan H memenuhi syarat subgrup aditif (0 ∈ H dan h₁ - h₂ ∈ H). 2) Cari elemen r ∈ R dan h ∈ H sedemikian rupa sehingga hasil kali rh keluar dari H. 3) Verifikasi secara aritmetika bahwa rh ∉ H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau M = ℚ sebagai ℚ-modul dan H = ℤ ⊆ ℚ. H adalah subgrup aditif karena 0 ∈ ℤ dan a - b ∈ ℤ untuk semua a, b ∈ ℤ. Namun untuk r = 1/2 ∈ ℚ dan h = 1 ∈ ℤ, diperoleh r · h = 1/2 ∉ ℤ, sehingga ℤ bukan ℚ-submodul dari ℚ. Contoh lain: pada ℝ² sebagai ℂ-modul (dengan i(x, y) = (-y, x)), garis nyata H = ℝ × {0} adalah ℝ-submodul namun bukan ℂ-submodul karena i · (1, 0) = (0, 1) ∉ H. Latihan: Tunjukkan bahwa ℝ[x²] adalah ℝ-submodul dari ℝ[x], tetapi bukan ℝ[x]-submodul (saksi: x · 1 = x ∉ ℝ[x²]).</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan ketergantungan konsep submodul pada pilihan gelanggang skalar R.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 2A (ℤ-modul) dan Bab 2C (medan) dengan Bab 3A; relevan untuk Bab 14E dan Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Artin, Algebra Ed. 2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap subgrup aditif dari ruang vektor atau modul otomatis menjadi submodul hanya karena ia tertutup terhadap penjumlahan.</p>
</details>
<details>
<summary><h3>C. Submodul nol dan seluruh modul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap modul M memiliki submodul trivial {0_M} dan dirinya sendiri M, yang saling berimpit tepat ketika M adalah modul nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kedua submodul ekstrem {0_M} dan M serta membedakan kasus M = {0_M} dari M ≠ {0_M}.</p>
<h4>Poin bahasan</h4>
<p>• Verifikasi {0_M} ≤ M menggunakan 0 + 0 = 0 dan r · 0 = 0; • Verifikasi M ≤ M secara langsung; • Modul sederhana (tanpa submodul sejati tak-nol) seperti ℤ/pℤ</p>
<h4>Definisi &amp; notasi</h4>
<p>Submodul nol adalah {0_M} ⊆ M, dan submodul penuh adalah M ⊆ M. Submodul N disebut submodul sejati jika N ⊊ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk {0_M}: cek tak-kosong (memuat 0_M), 0_M - 0_M = 0_M, dan r · 0_M = 0_M (Bab 1E). 2) Untuk M: ketertutupan langsung dari definisi operasi R-modul. 3) Cek apakah {0_M} = M dengan menguji apakah M memiliki elemen tak-nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ/5ℤ sebagai ℤ-modul, karena 5 prima dan setiap elemen tak-nol membangkitkan ℤ/5ℤ, satu-satunya ℤ-submodul dari ℤ/5ℤ adalah {[0]} dan ℤ/5ℤ sendiri. Pada modul nol M = {0}, hanya ada satu submodul, yaitu {0}. Latihan: Daftar semua ℤ-submodul dari ℤ/6ℤ dan tentukan mana yang merupakan submodul sejati tak-nol (jawaban: {[0], [3]} berorde 2 dan {[0], [2], [4]} berorde 3).</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi lengkap modul sederhana tidak dibahas di sini; hanya identifikasi submodul ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Memakai hasil r · 0_M = 0_M dari Bab 1E; menjadi kasus batas pada Bab 7E (hasil bagi ekstrem) dan Bab 11E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Menulis 'modul selalu punya tepat dua submodul trivial' tanpa mengecualikan kasus M = {0_M} di mana kedua submodul itu sama.</p>
</details>
<details>
<summary><h3>D. Himpunan solusi sistem persamaan linear homogen</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan solusi persamaan linear homogen ax + by = 0 atas gelanggang R selalu membentuk R-submodul dari R², berbeda dengan sistem nonhomogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa himpunan solusi sistem persamaan linear homogen membentuk submodul dari Rⁿ dan menghitung pembangkitnya pada kasus sederhana.</p>
<h4>Poin bahasan</h4>
<p>• Homogenitas ruas kanan = 0 menjamin keanggotaan vektor nol; • Kelinearan kombinasi ru + v pada persamaan homogen; • Menghitung solusi pada ℤ² untuk persamaan Diophantine linear homogen</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan matriks A ∈ M_{k×n}(R), himpunan solusi homogen Sol_0(A) = {v ∈ Rⁿ : Av = 0} adalah subhimpunan dari Rⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek A(0) = 0 sehingga 0 ∈ Sol_0(A). 2) Ambil u, v ∈ Sol_0(A) dan r ∈ R; hitung A(ru + v) = r(Au) + Av = r(0) + 0 = 0. 3) Untuk mencari bentuk eksplisit atas ℤ, selesaikan dengan FPB (gcd).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ, tinjau N = {(x, y) ∈ ℤ² : 4x + 6y = 0}. Pertama, (0, 0) ∈ N. Kedua, jika 4x₁ + 6y₁ = 0 dan 4x₂ + 6y₂ = 0, maka 4(rx₁+x₂) + 6(ry₁+y₂) = r(0) + 0 = 0. Menyelesaikan 2x + 3y = 0 di ℤ memberi x = 3k, y = -2k untuk k ∈ ℤ, sehingga N = ℤ · (3, -2) ≤ ℤ². Latihan: Buktikan bahwa N = {(x, y, z) ∈ (ℤ/6ℤ)³ : 2x + 3y + z = [0]} adalah ℤ/6ℤ-submodul dari (ℤ/6ℤ)³ dan cari tiga elemen tak-nolnya (contoh tiga elemen tak-nol: ([1], [0], [4]), ([0], [2], [0]), ([3], [0], [0])).</p>
<h4>Batas Cakupan</h4>
<p>Teori umum matriks dan kernel atas gelanggang dibahas mendalam di Bab 13C.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 3A; menjadi contoh konkret pertama untuk kernel peta linear (Bab 6A) dan relasi (Bab 16A). Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membagi koefisien persamaan homogen dengan bilangan bulat yang bukan unit di R (misal membagi 2x + 4y = 0 di ℤ/8ℤ dengan 2 tanpa memperhitungkan pembagi nol).</p>
</details>
<details>
<summary><h3>E. Koset afin dan kegagalan ketertutupan terhadap nol</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan solusi persamaan nonhomogen ax + by = c (dengan c ≠ 0) adalah koset afin v₀ + Sol_0 yang gagal menjadi submodul karena tidak memuat nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan koset afin dari submodul melalui uji keanggotaan nol dan ketertutupan penjumlahan.</p>
<h4>Poin bahasan</h4>
<p>• Kegagalan keanggotaan 0_M saat c ≠ 0; • Kegagalan penjumlahan (u + v memberi ruas kanan 2c); • Struktur m₀ + N sebagai koset dalam modul hasil bagi</p>
<h4>Definisi &amp; notasi</h4>
<p>Koset afin dari submodul N ≤ M adalah himpunan berbentuk m₀ + N = {m₀ + n : n ∈ N}. Himpunan solusi sistem Ax = b dengan b ≠ 0 berbentuk v₀ + Sol_0(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah 0_M memenuhi syarat keanggotaan himpunan (jika tidak, langsung tolak sebagai submodul). 2) Atau uji ketertutupan terhadap selisih: jika u, v ∈ m₀ + N, maka u - v ∈ N, bukan m₀ + N (ketika m₀ ∉ N). 3) Jika 2c ≠ c di R, u + v memberi ruas kanan 2c ≠ c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau H = {(x, y) ∈ ℤ² : 4x + 6y = 2}. Karena 4(0) + 6(0) = 0 ≠ 2, maka (0, 0) ∉ H sehingga H bukan ℤ-submodul. Juga untuk (-1, 1) ∈ H dan (2, -1) ∈ H, jumlahnya (1, 0) memberi 4(1) + 6(0) = 4 ≠ 2. Secara tepat, H = (-1, 1) + ℤ · (3, -2). Latihan: Untuk H = {f ∈ ℝ[x] : f(1) = 3}, buktikan H bukan ℝ[x]-submodul maupun ℝ-submodul, lalu nyatakan H sebagai koset dari suatu submodul (jawaban: 3 + (x - 1)ℝ[x]).</p>
<h4>Batas Cakupan</h4>
<p>Koset sebagai elemen modul hasil bagi dibahas formal di Bab 7A.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 3D; mempersiapkan konsep serat peta linear (Bab 6D) dan kelas ekuivalensi hasil bagi (Bab 7A). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira himpunan solusi persamaan linear nonhomogen membentuk submodul karena grafiknya berupa garis atau bidang datar.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Irisan, jumlah, dan jumlah langsung modul</h2></summary>
<p><strong>Catatan:</strong> Batas: konstruksi submodul baru dari submodul lama melalui irisan, jumlah, dan jumlah langsung berhingga (internal dan eksternal). Jumlah langsung tak-berhingga dibahas di Bab 12A dan Bab 19.</p>
<details>
<summary><h3>A. Irisan keluarga submodul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: irisan sebarang keluarga tak-kosong submodul N_i ≤ M selalu menghasilkan R-submodul dari M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa ⋂_{i ∈ I} N_i adalah R-submodul terbesar yang termuat dalam setiap N_i untuk sebarang himpunan indeks tak-kosong I.</p>
<h4>Poin bahasan</h4>
<p>• Syarat I ≠ ∅ agar irisan berada di dalam M; • Keanggotaan 0_M di setiap N_i menjamin irisan tak-kosong; • Ketertutupan selisih dan aksi skalar per indeks i ∈ I</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika {N_i}_{i ∈ I} adalah keluarga tak-kosong R-submodul dari M, maka irisannya adalah ⋂_{i ∈ I} N_i = {m ∈ M : ∀i ∈ I, m ∈ N_i}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena setiap N_i ≤ M, maka 0_M ∈ N_i untuk semua i ∈ I, sehingga 0_M ∈ ⋂ N_i. 2) Ambil m, n ∈ ⋂ N_i dan r ∈ R; untuk setiap i ∈ I, m, n ∈ N_i berakibat rm + n ∈ N_i. 3) Simpulkan rm + n ∈ ⋂ N_i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ, ambil N₁ = 4ℤ dan N₂ = 6ℤ. Irisannya adalah 4ℤ ∩ 6ℤ = kpk(4, 6)ℤ = 12ℤ, yang kembali merupakan ℤ-submodul. Untuk keluarga tak-berhingga di M = ℝ[x], ambil N_k = x^k ℝ[x] untuk k ≥ 1; irisannya ⋂_{k ≥ 1} x^k ℝ[x] = {0} karena setiap polinomial tak-nol berderajat berhingga. Latihan: Tentukan irisan N₁ = {(x, y) ∈ ℤ² : 2 | x} dan N₂ = {(x, y) ∈ ℤ² : x ≡ y (mod 3)} serta verifikasi hasilnya submodul (jawaban: {(x, y) ∈ ℤ² : x genap dan x ≡ y (mod 3)}, dibangkitkan oleh (2, 2) dan (0, 3), sebab setiap anggota berbentuk (2a, 2a + 3b) = a(2, 2) + b(0, 3)).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk keluarga indeks berhingga maupun tak-berhingga selama I ≠ ∅.</p>
<h4>Keterkaitan</h4>
<p>Memakai kriteria Bab 3A; menjadi dasar definisi rentang sebagai irisan submodul pada Bab 8A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap irisan tak-berhingga dari submodul tak-nol pasti tetap tak-nol (terbantahkan oleh ⋂ 2^k ℤ = {0}).</p>
</details>
<details>
<summary><h3>B. Jumlah dua submodul sebagai submodul terkecil</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: jumlah N + P = {n + p : n ∈ N, p ∈ P} adalah R-submodul terkecil dari M yang memuat baik N maupun P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan N + P adalah submodul dari M dan memenuhi sifat universal sebagai batas atas terkecil dalam kisi submodul.</p>
<h4>Poin bahasan</h4>
<p>• Definisi jumlah dua submodul N + P; • Pembuktian ketertutupan N + P terhadap selisih dan skalar; • Sifat minimal: jika N ⊆ Q dan P ⊆ Q dengan Q ≤ M, maka N + P ⊆ Q</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk N, P ≤ M, jumlahnya didefinisikan oleh N + P = {n + p : n ∈ N, p ∈ P}. Untuk keluarga berhingga atau tak-berhingga, ∑_{i ∈ I} N_i berisi semua jumlah berhingga unsur dari N_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis 0_M = 0_M + 0_M ∈ N + P. 2) Untuk (n₁ + p₁), (n₂ + p₂) ∈ N + P dan r ∈ R, susun ulang r(n₁ + p₁) + (n₂ + p₂) = (rn₁ + n₂) + (rp₁ + p₂) ∈ N + P karena komutativitas +. 3) Jika N, P ⊆ Q ≤ M, maka tiap n + p ∈ Q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ, ambil N = 6ℤ dan P = 10ℤ. Jumlahnya adalah 6ℤ + 10ℤ = {6a + 10b : a, b ∈ ℤ} = fpb(6, 10)ℤ = 2ℤ, sebab 6(2) + 10(-1) = 2. Di M = ℤ², jika N = ℤ(1, 0) dan P = ℤ(1, 2), maka N + P = {(a + b, 2b) : a, b ∈ ℤ} = {(x, y) ∈ ℤ² : y genap}. Latihan: Hitung N + P di ℝ³ untuk N = ℝ(1, 1, 0) dan P = ℝ(0, 1, 1), lalu cek apakah (2, 5, 3) ∈ N + P (ya: 2(1, 1, 0) + 3(0, 1, 1) = (2, 5, 3)).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengasumsikan representasi n + p bersifat tunggal; ketunggalan dibahas di Bab 4E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3A; mengantar langsung ke Bab 4C dan Bab 4E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira N + P hanyalah gabungan N ∪ P atau hanya berisi elemen yang dapat ditulis dengan koefisien tunggal tanpa penjumlahan.</p>
</details>
<details>
<summary><h3>C. Gabungan dua submodul dan syarat keterbandingan rantai</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: gabungan N ∪ P dari dua submodul umumnya bukan submodul, kecuali salah satu termuat di dalam yang lain (N ⊆ P atau P ⊆ N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan teorema karakterisasi gabungan dua submodul dan memberikan saksi kegagalan ketika N dan P tidak saling memuat.</p>
<h4>Poin bahasan</h4>
<p>• Saksi kegagalan gabungan N ∪ P saat N ⊈ P dan P ⊈ N; • Bukti kontraposisi: jika N ∪ P ≤ M, maka N ⊆ P atau P ⊆ N; • Pengecualian rantai bersarang N₁ ⊆ N₂ ⊆ … (gabungan berarah tetap submodul)</p>
<h4>Definisi &amp; notasi</h4>
<p>Gabungan himpunan N ∪ P = {m ∈ M : m ∈ N atau m ∈ P} bukan merupakan operasi submodul secara umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika N ⊈ P dan P ⊈ N, pilih n ∈ N \ P dan p ∈ P \ N. 2) Misalkan n + p ∈ N ∪ P; jika n + p ∈ N, maka p = (n + p) - n ∈ N (kontradiksi); jika n + p ∈ P, maka n = (n + p) - p ∈ P (kontradiksi). 3) Jadi N ∪ P gagal tertutup terhadap penjumlahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ, ambil N = 2ℤ dan P = 3ℤ. Perhatikan 2 ∈ N ∪ P dan 3 ∈ N ∪ P, namun 2 + 3 = 5 ∉ 2ℤ ∪ 3ℤ karena 5 tidak habis dibagi 2 maupun 3. Sebaliknya, pada rantai submodul 2ℤ ⊇ 4ℤ ⊇ 8ℤ ⊇ …, gabungannya adalah 2ℤ yang tetap submodul. Latihan: Buktikan bahwa gabungan tiga submodul berbeda dari ℝ² tidak mungkin sama dengan ℝ², tetapi pada 𝔽₂² gabungan tiga submodul sejati tak-nol tepat sama dengan 𝔽₂² (tunjukkan ketiganya: {(0,0),(1,0)}, {(0,0),(0,1)}, {(0,0),(1,1)}).</p>
<h4>Batas Cakupan</h4>
<p>Gabungan rantai tak-berhingga dibahas lebih lanjut pada konteks kondisi rantai Noetherian di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 4A dan Bab 4B; mencegah kesalahan mengganti + dengan ∪. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap gabungan dua submodul selalu membentuk submodul sebagaimana irisan.</p>
</details>
<details>
<summary><h3>D. Jumlah langsung eksternal berhingga</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: jumlah langsung eksternal M₁ ⊕ … ⊕ M_k identik sebagai himpunan dengan hasil kali langsung berhingga, dilengkapi inklusi kanonik ι_j dan proyeksi kanonik π_j.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi jumlah langsung eksternal M ⊕ N beserta pemetaan inklusi dan proyeksi kanoniknya tanpa memakai bahasa urutan eksak.</p>
<h4>Poin bahasan</h4>
<p>• Definisi M ⊕ N = {(m, n) : m ∈ M, n ∈ N}; • Inklusi ι₁(m) = (m, 0), ι₂(n) = (0, n) dan proyeksi π₁(m, n) = m, π₂(m, n) = n; • Identitas proyeksi-inklusi: π_i ∘ ι_i = id dan ι₁ ∘ π₁ + ι₂ ∘ π₂ = id_{M ⊕ N}</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah langsung eksternal dari R-modul M₁, …, M_k adalah himpunan M₁ × … × M_k dengan operasi komponen demi komponen, ditulis M₁ ⊕ … ⊕ M_k. Inklusi ke-j adalah ι_j(m_j) = (0, …, m_j, …, 0) dan proyeksi ke-j adalah π_j(m₁, …, m_k) = m_j.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi ι_j dan π_j masing-masing melestarikan penjumlahan dan aksi skalar R. 2) Buktikan π_j ∘ ι_j = id_{M_j} dan π_i ∘ ι_j = 0 untuk i ≠ j. 3) Buktikan setiap (m₁, …, m_k) = ∑_{j=1}^k ι_j(π_j(m₁, …, m_k)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ/2ℤ ⊕ ℤ/3ℤ sebagai ℤ-modul, elemen x = ([1], [2]) terurai sebagai ι₁([1]) + ι₂([2]) = ([1], [0]) + ([0], [2]). Hitung 5 · x = 5 · ([1], [2]) = ([1], [1]). Perhatikan bahwa ι₁([1]) berorde 2 dan ι₂([2]) berorde 3, sedangkan ([1], [2]) berorde 6. Latihan: Tunjukkan bahwa citra ι₁ adalah submodul dari M ⊕ N yang isomorfik dengan M dan memenuhi im(ι₁) ∩ im(ι₂) = {(0, 0)}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan khusus jumlah langsung berhingga; bahasa urutan eksak terbelah diserahkan ke Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan hasil kali koordinat Bab 2D; menjadi dasar jumlah langsung internal (Bab 4E) dan modul bebas R^n (Bab 11B). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jumlah langsung eksternal dan hasil kali langsung berbeda untuk jumlah suku yang berhingga.</p>
</details>
<details>
<summary><h3>E. Jumlah langsung internal dan ketunggalan dekomposisi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: M adalah jumlah langsung internal N ⊕ P jika dan hanya jika N + P = M dan N ∩ P = {0_M}, yang menjamin setiap m ∈ M terurai secara tunggal sebagai n + p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ekuivalensi antara syarat N + P = M, N ∩ P = {0_M} dengan ketunggalan dekomposisi m = n + p serta isomorfismenya terhadap jumlah langsung eksternal.</p>
<h4>Poin bahasan</h4>
<p>• Syarat rentang N + P = M dan syarat pemisahan N ∩ P = {0_M}; • Bukti ketunggalan m = n + p dari N ∩ P = {0_M}; • Isomorfisme φ : N ⊕ P → M melalui (n, p) ↦ n + p</p>
<h4>Definisi &amp; notasi</h4>
<p>Submodul N, P ≤ M membentuk jumlah langsung internal M = N ⊕ P jika setiap m ∈ M dapat ditulis secara tunggal sebagai m = n + p dengan n ∈ N dan p ∈ P.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) (⇒) Jika tunggal, ambil m = n₁ + p₁ = n₂ + p₂; untuk z ∈ N ∩ P, tulis z = z + 0 = 0 + z, memaksa z = 0. 2) (⇐) Jika N + P = M dan N ∩ P = {0}, dari n₁ + p₁ = n₂ + p₂ didapat n₁ - n₂ = p₂ - p₁ ∈ N ∩ P = {0}, sehingga n₁ = n₂ dan p₁ = p₂. 3) Peta (n, p) ↦ n + p bijektif dan R-linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ/6ℤ sebagai ℤ-modul, ambil N = {[0], [3]} ≅ ℤ/2ℤ dan P = {[0], [2], [4]} ≅ ℤ/3ℤ. Cek N ∩ P = {[0]} dan N + P = ℤ/6ℤ (karena [1] = [3] + [4]). Setiap kelas terurai tunggal, misalnya [5] = [3] + [2]. Di ℝ², ambil N = ℝ(1, 1) dan P = ℝ(1, -1); setiap (x, y) terurai tunggal menjadi ((x+y)/2)(1, 1) + ((x-y)/2)(1, -1). Latihan: Untuk k &gt; 2 submodul N₁, …, N_k ≤ M, mengapa syarat N_i ∩ N_j = {0} (i ≠ j) belum cukup tanpa N_i ∩ (∑_{j ≠ i} N_j) = {0}? Beri contoh dengan tiga garis melalui titik asal di ℝ²!</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dua atau berhingga banyak submodul; kasus indeks tak-berhingga ada di Bab 12A.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 4A, 4B, dan 4D; menjadi alat pembuktian isomorfisme pada Bab 9E dan Bab 15C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Untuk tiga submodul atau lebih, hanya memeriksa irisan berpasangan N_i ∩ N_j = {0} padahal diperlukan N_i ∩ ∑_{j≠i} N_j = {0}.</p>
</details>
<details>
<summary><h3>F. Penjumlahan nonlangsung pada bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kondisi N + P = M belum menjamin M = N ⊕ P apabila irisan N ∩ P masih memuat unsur tak-nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menolak dekomposisi jumlah langsung M = N ⊕ P pada kasus N + P = M menggunakan saksi tak-nol di N ∩ P.</p>
<h4>Poin bahasan</h4>
<p>• Contoh 2ℤ + 3ℤ = ℤ dengan 2ℤ ∩ 3ℤ = 6ℤ ≠ {0}; • Ketaktunggalan dekomposisi 1 = 3 + (-2) = 9 + (-8); • Kondisi agar jumlah langsung internal terjadi pada submodul dari ℤ</p>
<h4>Definisi &amp; notasi</h4>
<p>Penjumlahan N + P disebut nonlangsung apabila N ∩ P ≠ {0_M}, sehingga peta penjumlahan N ⊕ P → N + P memiliki kernel tak-trivial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi N + P = M. 2) Cari elemen tak-nol z ∈ N ∩ P. 3) Gunakan z untuk menghasilkan dua dekomposisi berbeda bagi satu unsur m ∈ M: m = n + p = (n + z) + (p - z).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ, ambil N = 2ℤ dan P = 3ℤ. Karena fpb(2, 3) = 1, diperoleh 2ℤ + 3ℤ = ℤ. Namun 2ℤ ∩ 3ℤ = 6ℤ ≠ {0}. Akibatnya 1 = (-2) + 3 = 4 + (-3) memiliki tak-hingga banyaknya dekomposisi sebagai unsur N + P, sehingga ℤ ≠ 2ℤ ⊕ 3ℤ (bahkan 2ℤ ⊕ 3ℤ ≅ ℤ² bukan ℤ!). Latihan: Pada M = ℤ/12ℤ, uji apakah N = 2ℤ/12ℤ dan P = 3ℤ/12ℤ membentuk jumlah langsung internal (tidak, karena 6 ∈ N ∩ P; sedangkan N = 4ℤ/12ℤ dan P = 3ℤ/12ℤ ya membentuk jumlah langsung).</p>
<h4>Batas Cakupan</h4>
<p>Memisahkan arti penjumlahan himpunan dari jumlah langsung.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan langsung Bab 4E dengan Bab 4B; memperkuat pemahaman kernel peta penjumlahan pada Bab 6A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira N + P = M saja sudah cukup untuk menyimpulkan M ≅ N ⊕ P tanpa mengecek irisan N ∩ P = {0}.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Homomorfisme modul dan ruang Hom_R(M, N)</h2></summary>
<p><strong>Catatan:</strong> Batas: peta yang melestarikan penjumlahan dan aksi skalar R yang sama, komposisi, isomorfisme, serta struktur R-modul pada Hom_R(M, N). Kernel dan citra dibahas di Bab 6.</p>
<details>
<summary><h3>A. Pelestarian penjumlahan dan aksi skalar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: homomorfisme R-modul menuntut dua aksioma terpisah: aditivitas f(m + n) = f(m) + f(n) dan homogenitas skalar f(rm) = rf(m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah suatu fungsi f : M → N antara dua R-modul homomorfisme R-modul (peta R-linear).</p>
<h4>Poin bahasan</h4>
<p>• Syarat aditif f(m + n) = f(m) + f(n); • Syarat homogen skalar f(rm) = rf(m); • Uji satu langkah f(rm + n) = rf(m) + f(n)</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan dua R-modul M dan N atas gelanggang R yang sama. Fungsi f : M → N disebut homomorfisme R-modul (atau peta R-linear) jika f(m + n) = f(m) + f(n) dan f(rm) = rf(m) untuk semua m, n ∈ M dan r ∈ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan M dan N memiliki gelanggang skalar R yang sama. 2) Ambil m, n ∈ M dan r ∈ R sembarang. 3) Hitung f(rm + n) dan buktikan sama dengan rf(m) + f(n) (atau uji aditivitas dan homogenitas secara terpisah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau f : ℤ² → ℤ/6ℤ dengan f(x, y) = [2x + 3y]. Untuk (x₁, y₁), (x₂, y₂) ∈ ℤ² dan r ∈ ℤ: f(r(x₁, y₁) + (x₂, y₂)) = [2(rx₁ + x₂) + 3(ry₁ + y₂)] = r[2x₁ + 3y₁] + [2x₂ + 3y₂] = rf(x₁, y₁) + f(x₂, y₂), sehingga f adalah peta ℤ-linear. Sebaliknya, g : ℤ → ℤ dengan g(x) = x + 1 gagal karena g(1 + 1) = 3 ≠ g(1) + g(1) = 4. Latihan: Uji apakah f : ℝ[x] → ℝ[x] dengan f(p) = x · p'(x) adalah peta ℝ-linear dan apakah ia peta ℝ[x]-linear (jawaban: ya ℝ-linear, tidak ℝ[x]-linear karena f(x · 1) = x ≠ x · f(1) = 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas peta semilinear (ketika gelanggang skalar berubah melalui automorfisme).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan aksioma Bab 1; menjadi syarat dasar Bab 6 dan Bab 13A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Lang, Algebra Ed. 3 (2002), Bab III §2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap fungsi linear atas ℝ cukup diperiksa aditivitasnya saja (atau hanya f(x) = mx tanpa menguji aksi semua skalar di R).</p>
</details>
<details>
<summary><h3>B. Pelestarian nol, lawan aditif, dan kombinasi linear</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: dari aditivitas saja sudah turun f(0_M) = 0_N dan f(-m) = -f(m), sedangkan kombinasi linear berhingga menuntut kedua aksioma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan f(0_M) = 0_N, f(m - n) = f(m) - f(n), dan f(∑ r_i m_i) = ∑ r_i f(m_i) bagi setiap peta R-linear.</p>
<h4>Poin bahasan</h4>
<p>• Penurunan f(0_M) = 0_N dari f(0 + 0) = f(0) + f(0); • Pelestarian selisih f(m - n) = f(m) - f(n); • Induksi untuk kombinasi linear berhingga f(∑ r_i m_i) = ∑ r_i f(m_i)</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f : M → N adalah homomorfisme R-modul, maka f(0_M) = 0_N, f(-m) = -f(m), dan untuk setiap n ≥ 1, r_i ∈ R, m_i ∈ M berlaku f(∑_{i=1}^n r_i m_i) = ∑_{i=1}^n r_i f(m_i).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis f(0_M) = f(0_M + 0_M) = f(0_M) + f(0_M), lalu kurangi f(0_M) di kedua ruas guna mendapat f(0_M) = 0_N. 2) Dari 0_N = f(m + (-m)) = f(m) + f(-m), simpulkan f(-m) = -f(m). 3) Gunakan induksi atas k pada jumlah k suku bersama f(rm) = rf(m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika f : ℤ³ → ℤ² adalah peta ℤ-linear dengan f(1,0,0) = (2,1), f(0,1,0) = (-1,3), f(0,0,1) = (0,4), maka tanpa mengetahui rumus lain kita langsung dapat menghitung f(3, -2, 5) = 3f(1,0,0) - 2f(0,1,0) + 5f(0,0,1) = (6,3) + (2,-6) + (0,20) = (8,17). Latihan: Buktikan bahwa jika f(0_M) ≠ 0_N, maka f tidak mungkin homomorfisme grup aditif maupun homomorfisme modul.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk penjumlahan berhingga; penjumlahan tak-berhingga tidak terdefinisi secara aljabar murni.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 5A; menjadi mekanisme utama penentuan peta dari generator pada Bab 12C dan Bab 16D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan f(∑ r_i m_i) = ∑ r_i f(m_i) tanpa memeriksa bahwa himpunan indeks penjumlahan berhingga.</p>
</details>
<details>
<summary><h3>C. Komposisi dua homomorfisme R-linear</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: komposisi g ∘ f dari dua homomorfisme R-modul tetap homomorfisme R-modul yang memenuhi sifat asosiatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa komposisi g ∘ f : M → P dari dua peta R-linear f : M → N dan g : N → P juga R-linear.</p>
<h4>Poin bahasan</h4>
<p>• Kecocokan kodomain f dengan domain g serta kesamaan gelanggang R; • Verifikasi (g ∘ f)(rm + n) = r(g ∘ f)(m) + (g ∘ f)(n); • Kaidah asosiatif h ∘ (g ∘ f) = (h ∘ g) ∘ f dan peta identitas id_M</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f : M → N dan g : N → P adalah peta R-linear, komposisinya (g ∘ f) : M → P didefinisikan oleh (g ∘ f)(m) = g(f(m)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan f(M) ⊆ N dan ketiganya adalah R-modul atas R yang sama. 2) Ambil m₁, m₂ ∈ M dan r ∈ R; hitung g(f(rm₁ + m₂)) = g(rf(m₁) + f(m₂)) = rg(f(m₁)) + g(f(m₂)). 3) Verifikasi distributivitas komposisi terhadap penjumlahan peta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil f : ℤ² → ℤ³ dengan f(x, y) = (x + y, 2x, -y) dan g : ℤ³ → ℤ/5ℤ dengan g(a, b, c) = [a + 2b + 3c]. Komposisinya (g ∘ f)(x, y) = [(x + y) + 2(2x) + 3(-y)] = [5x - 2y] = [3y] (mod 5). Uji di (1, 2): f(1, 2) = (3, 2, -2), g(3, 2, -2) = [3 + 4 - 6] = [1], dan [3(2)] = [6] = [1]. Latihan: Jika f : M → N dan g : N → P keduanya R-linear serta g ∘ f = id_M, buktikan bahwa f injektif dan g surjektif.</p>
<h4>Batas Cakupan</h4>
<p>Komposisi dianalisis sebagai operasi aljabar peta; representasi matriksnya ada di Bab 13B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5A; menopang Bab 5D, Bab 5E (End_R(M)), dan Bab 13B. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengomposisikan g ∘ f dalam urutan terbalik f ∘ g atau mencampur peta yang berbeda gelanggang skalarnya.</p>
</details>
<details>
<summary><h3>D. Isomorfisme modul dan kelinearan peta invers</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: isomorfisme R-modul adalah homomorfisme R-modul yang bijektif; peta inversnya otomatis R-linear tanpa perlu aksioma tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa jika f : M → N homomorfisme R-modul bijektif, maka f⁻¹ : N → M juga homomorfisme R-modul.</p>
<h4>Poin bahasan</h4>
<p>• Definisi isomorfisme M ≅ N sebagai bijeksi R-linear; • Bukti f⁻¹(rn₁ + n₂) = rf⁻¹(n₁) + f⁻¹(n₂); • Sifat ekuivalensi relasi isomorfisme (refleksif, simetris, transitif)</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme R-modul f : M → N disebut isomorfisme jika terdapat homomorfisme R-modul g : N → M sehingga g ∘ f = id_M dan f ∘ g = id_N (ekuivalen dengan f bijektif). Ditulis M ≅ N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena f bijektif, setiap n₁, n₂ ∈ N punya prapeta tunggal m₁ = f⁻¹(n₁), m₂ = f⁻¹(n₂). 2) Hitung f(rm₁ + m₂) = rf(m₁) + f(m₂) = rn₁ + n₂. 3) Terapkan f⁻¹ ke kedua ruas guna mendapat rm₁ + m₂ = f⁻¹(rn₁ + n₂), yakni rf⁻¹(n₁) + f⁻¹(n₂) = f⁻¹(rn₁ + n₂).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peta f : ℤ → 3ℤ dengan f(k) = 3k adalah ℤ-linear, surjektif, dan berkernel {0} (injektif). Inversnya f⁻¹(3k) = k juga ℤ-linear karena f⁻¹(r(3k₁) + 3k₂) = f⁻¹(3(rk₁ + k₂)) = rk₁ + k₂ = rf⁻¹(3k₁) + f⁻¹(3k₂), sehingga ℤ ≅ 3ℤ sebagai ℤ-modul (dan umumnya untuk sebarang ideal utama Ra atas daerah integral, Bab 11D). Latihan: Buktikan bahwa f : ℤ/6ℤ → ℤ/2ℤ ⊕ ℤ/3ℤ, [x]_6 ↦ ([x]_2, [x]_3) adalah isomorfisme ℤ-modul dengan menuliskan rumus eksplisit f⁻¹([a]_2, [b]_3) (petunjuk: [3a + 4b]_6).</p>
<h4>Batas Cakupan</h4>
<p>Menangani isomorfisme umum; kriteria isomorfisme melalui faktor hasil bagi ada di Bab 7E.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5C; menjadi fondasi pemindahan basis pada Bab 11C dan Bab 15A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Lang, Algebra Ed. 3 (2002), Bab III §2.</p>
<h4>Kesalahan umum</h4>
<p>Hanya membuktikan bahwa f adalah peta R-linear dan bijeksi himpunan tetapi ragu apakah f⁻¹ masih menghormati aksi skalar R, atau sebaliknya mengira bijeksi himpunan |M| = |N| sudah menjamin M ≅ N.</p>
</details>
<details>
<summary><h3>E. Struktur modul pada himpunan Hom_R(M, N)</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: karena R komutatif, himpunan semua peta R-linear Hom_R(M, N) membentuk R-modul di bawah operasi titik demi titik, sedangkan End_R(M) membentuk R-aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa Hom_R(M, N) adalah R-modul untuk gelanggang komutatif R dan menentukan kapan rf tetap R-linear.</p>
<h4>Poin bahasan</h4>
<p>• Operasi (f + g)(m) = f(m) + g(m) dan (rf)(m) = r · f(m); • Peran krusial komutativitas R dalam membuktikan (rf)(sm) = s((rf)(m)); • Struktur gelanggang dan R-modul pada End_R(M) = Hom_R(M, M)</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan dua R-modul M, N atas gelanggang komutatif R, himpunan semua homomorfisme R-modul ditulis Hom_R(M, N). Operasi titik demi titik didefinisikan oleh (f + g)(m) = f(m) + g(m) dan (rf)(m) = r · f(m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buktikan f + g memenuhi pelestarian tambah dan skalar. 2) Untuk rf, cek (rf)(sm) = r(f(sm)) = r(sf(m)) = (rs)f(m) = (sr)f(m) = s(rf(m)); langkah rs = sr memakai komutativitas R! 3) Verifikasi keempat aksioma modul pada Hom_R(M, N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hitung Hom_ℤ(ℤ/4ℤ, ℤ/6ℤ). Setiap f ditentukan oleh f([1]_4) = [k]_6 yang wajib memenuhi 4[k]_6 = [0]_6, sehingga k ∈ {0, 3}. Jadi Hom_ℤ(ℤ/4ℤ, ℤ/6ℤ) = {0, φ} ≅ ℤ/2ℤ dengan φ([x]_4) = [3x]_6. Perhatikan (2φ)([1]_4) = 2[3]_6 = [0]_6, yakni 2φ = 0. Latihan: Tentukan struktur ℤ-modul Hom_ℤ(ℤ/6ℤ, ℤ/10ℤ) beserta contoh peta tak-nolnya (jawaban: ≅ ℤ/2ℤ, dibangkitkan oleh [x]_6 ↦ [5x]_10).</p>
<h4>Batas Cakupan</h4>
<p>Komutativitas R esensial agar rf ∈ Hom_R(M, N); untuk gelanggang tak-komutatif Hom_R(M, N) umumnya hanya grup abelian.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Fun(X, N) dari Bab 2D dan komposisi Bab 5C; mengantar ke Hom_R(R^n, M) ≅ M^n pada Bab 12C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Lang, Algebra Ed. 3 (2002), Bab III §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memakai komutativitas R saat membuktikan (rf)(sm) = s(rf(m)), atau mengira setiap fungsi aditif di Hom_ℤ(M, N) otomatis berada di Hom_R(M, N).</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Kernel, citra, dan serat peta linear</h2></summary>
<p><strong>Catatan:</strong> Batas: submodul kanonik yang diasosiasikan dengan homomorfisme R-modul f : M → N, uji keinjektifan, dan deskripsi serat solusi. Konstruksi modul hasil bagi M/N dibahas terpisah di Bab 7.</p>
<details>
<summary><h3>A. Kernel sebagai submodul domain</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kernel ker(f) = {m ∈ M : f(m) = 0_N} adalah R-submodul dari domain M yang mengukur kegagalan keinjektifan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ker(f) ≤ M untuk setiap homomorfisme R-modul f : M → N dan menghitungnya pada contoh konkret.</p>
<h4>Poin bahasan</h4>
<p>• Definisi ker(f) = f⁻¹({0_N}); • Uji kriteria submodul memakai f(0_M) = 0_N dan f(rm + n) = rf(m) + f(n); • Interpretasi ker(f) sebagai ruang solusi homogen</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk peta R-linear f : M → N, kernelnya adalah ker(f) = {m ∈ M : f(m) = 0_N} ⊆ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena f(0_M) = 0_N, maka 0_M ∈ ker(f). 2) Ambil m₁, m₂ ∈ ker(f) dan r ∈ R. 3) Hitung f(rm₁ + m₂) = rf(m₁) + f(m₂) = r · 0_N + 0_N = 0_N, sehingga rm₁ + m₂ ∈ ker(f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau f : ℤ³ → ℤ/4ℤ dengan f(x, y, z) = [2x + y + 3z]_4. Maka ker(f) = {(x, y, z) ∈ ℤ³ : 2x + y + 3z ≡ 0 (mod 4)}. Substitusi y ≡ -2x - 3z ≡ 2x + z (mod 4), yakni y = 2x + z + 4k, memberi ker(f) = ℤ(1, 2, 0) + ℤ(0, 1, 1) + ℤ(0, 4, 0). Latihan: Hitung kernel dari peta ℤ-linear f : ℤ/12ℤ → ℤ/8ℤ, [x]_12 ↦ [2x]_8 (jawaban: {[0], [4], [8]} ≅ ℤ/3ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Kernel hanya bergantung pada f; tidak membahas kokernel hingga Bab 17A.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 3A dan Bab 5A–5B; dipakai di Bab 6C–6D, Bab 7E, dan Bab 16A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kernel adalah submodul kodomain N alih-alih domain M.</p>
</details>
<details>
<summary><h3>B. Citra sebagai submodul kodomain</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: citra im(f) = {f(m) : m ∈ M} adalah R-submodul dari kodomain N yang dibangkitkan oleh citra himpunan pembangkit M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan im(f) ≤ N dengan memilih prapeta anggota citra dan menentukan sifat surjektivitas dari im(f) = N.</p>
<h4>Poin bahasan</h4>
<p>• Definisi im(f) = f(M) ⊆ N; • Pembuktian im(f) ≤ N menggunakan prapeta y₁ = f(m₁), y₂ = f(m₂); • Karakterisasi f surjektif ⇔ im(f) = N</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk peta R-linear f : M → N, citranya adalah im(f) = {n ∈ N : ∃m ∈ M, f(m) = n} ⊆ N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena f(0_M) = 0_N, maka 0_N ∈ im(f). 2) Ambil n₁, n₂ ∈ im(f) dan r ∈ R; pilih m₁, m₂ ∈ M dengan f(m₁) = n₁ dan f(m₂) = n₂. 3) Hitung rn₁ + n₂ = rf(m₁) + f(m₂) = f(rm₁ + m₂) ∈ im(f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk f : ℤ/12ℤ → ℤ/8ℤ, [x]_12 ↦ [2x]_8 (cek kelayakan: jika x ≡ x' mod 12, maka 2x - 2x' = 24k ≡ 0 mod 8, sah!), citranya adalah {[0], [2], [4], [6]} = 2ℤ/8ℤ ≅ ℤ/4ℤ, sedangkan f tidak surjektif karena [1]_8 ∉ im(f). Latihan: Tentukan citra peta ℝ[x]-linear f : ℝ[x]² → ℝ[x] dengan f(p, q) = (x² - 1)p + (x - 1)q (jawaban: ideal (x - 1)ℝ[x]).</p>
<h4>Batas Cakupan</h4>
<p>Citra selalu submodul di N, sedangkan prapeta sebarang submodul Q ≤ N juga submodul di M.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 6A; bersama Bab 6A mendefinisikan objek dalam Teorema Isomorfisme Pertama (Bab 7E). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Lang, Algebra Ed. 3 (2002), Bab III §2.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan himpunan im(f) yang kecil ukurannya dengan kodomain N tanpa memeriksa unsur di luar citra.</p>
</details>
<details>
<summary><h3>C. Uji keinjektifan melalui kernel trivial</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: peta R-linear f : M → N bersifat injektif jika dan hanya jika ker(f) = {0_M}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ekuivalensi f injektif ⇔ ker(f) = {0_M} dan memanfaatkannya untuk menolak atau memverifikasi keinjektifan.</p>
<h4>Poin bahasan</h4>
<p>• Arah (⇒): f(m) = 0_N = f(0_M) memaksa m = 0_M; • Arah (⇐): f(m₁) = f(m₂) ⇒ f(m₁ - m₂) = 0_N ⇒ m₁ - m₂ ∈ ker(f); • Menguji keinjektifan dengan satu elemen tak-nol di ker(f)</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme R-modul f : M → N disebut monomorfisme (injektif) jika f(m₁) = f(m₂) ⇒ m₁ = m₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk membuktikan f injektif, hitung ker(f) dan buktikan bahwa f(m) = 0_N memaksa m = 0_M. 2) Untuk menyangkal keinjektifan, cukup tampilkan satu elemen m ≠ 0_M yang memenuhi f(m) = 0_N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau f : ℤ² → ℤ², f(x, y) = (2x + y, x - y). Misalkan f(x, y) = (0, 0): maka y = x dan 2x + x = 3x = 0, memaksa x = 0 dan y = 0. Jadi ker(f) = {(0, 0)} dan f injektif (meski tidak surjektif karena (1, 0) ∉ im(f), sebab x - y = 0 ⇒ 2x + y = 3x ≠ 1!). Sebaliknya, g : ℤ/6ℤ → ℤ/6ℤ, g([x]) = [2x] tidak injektif karena [3] ≠ [0] tetapi g([3]) = [6] = [0]. Latihan: Uji keinjektifan peta R-linear f : R → R, r ↦ ar untuk unsur tetap a ∈ R (injektif jika dan hanya jika a bukan pembagi nol di R).</p>
<h4>Batas Cakupan</h4>
<p>Sangat kontras dengan fungsi tak-linear (di mana f(x)=0 hanya di 0 tidak menjamin injektif).</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 6A; menjadi jembatan ke pembuktian kebebasan linear pada Bab 11A dan Bab 13C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap peta ℤ-linear yang injektif pada modul bebas berperingkat sama ℤ² → ℤ² otomatis surjektif seperti pada ruang vektor berdimensi berhingga.</p>
</details>
<details>
<summary><h3>D. Serat peta linear sebagai koset solusi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk setiap n ∈ im(f), himpunan semua solusi persamaan f(m) = n berbentuk tepat satu koset m₀ + ker(f).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan himpunan solusi lengkap f(m) = n melalui satu solusi partikular m₀ dan kernel ker(f).</p>
<h4>Poin bahasan</h4>
<p>• Definisi serat f⁻¹({n}) = {m ∈ M : f(m) = n}; • Pembuktian f⁻¹({n}) = m₀ + ker(f) bila f(m₀) = n; • Kasus serat kosong saat n ∉ im(f)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk n ∈ N, serat (prapeta titik) f di n adalah f⁻¹({n}) = {m ∈ M : f(m) = n}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah n ∈ im(f); jika tidak, f⁻¹({n}) = ∅. 2) Jika ada solusi partikular m₀ dengan f(m₀) = n, ambil sebarang solusi m lain: f(m - m₀) = f(m) - f(m₀) = n - n = 0_N, jadi m - m₀ ∈ ker(f), yakni m ∈ m₀ + ker(f). 3) Sebaliknya, untuk setiap k ∈ ker(f), f(m₀ + k) = n + 0 = n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada f : ℤ² → ℤ, f(x, y) = 4x + 6y, kita cari f⁻¹({2}). Solusi partikular: m₀ = (-1, 1) karena 4(-1) + 6(1) = 2. Kernelnya ker(f) = {(x, y) : 4x + 6y = 0} = ℤ · (3, -2). Jadi seluruh solusi 4x + 6y = 2 adalah (-1, 1) + ℤ · (3, -2) = {(-1 + 3t, 1 - 2t) : t ∈ ℤ}. Sementara itu f⁻¹({3}) = ∅ karena 4x + 6y selalu genap. Latihan: Tentukan semua solusi di ℤ/12ℤ bagi peta f([x]_12) = [3x]_12 untuk target [6]_12 (jawaban: [2] + {[0], [4], [8]} = {[2], [6], [10]}).</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan struktur aljabar dari koset solusi yang diperkenalkan secara geometris di Bab 3E.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 3E dan Bab 6A–6C; mengantar langsung ke konsep modul hasil bagi di Bab 7A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Artin, Algebra Ed. 2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan himpunan solusi f(m) = n hanya sebagai satu elemen m₀ tanpa menambahkan ker(f), atau lupa mengecek apakah n benar-benar berada di im(f).</p>
</details>
<details>
<summary><h3>E. Peta yang aditif tetapi gagal menghormati skalar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: keberadaan peta aditif f(m + n) = f(m) + f(n) belum menjamin f(rm) = rf(m) apabila gelanggang R lebih besar dari ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan homomorfisme grup abelian (ℤ-linear) dari homomorfisme R-modul melalui contoh eksplisit peta aditif yang bukan R-linear.</p>
<h4>Poin bahasan</h4>
<p>• Identifikasi bahwa setiap peta aditif otomatis ℤ-linear; • Kegagalan homogenitas skalar atas ℚ[x], ℝ, atau ℂ; • Contoh konjugasi kompleks f(z) = z̄ yang ℝ-linear tetapi bukan ℂ-linear</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan Hom_R(M, N) selalu merupakan subhimpunan dari Hom_ℤ(M, N), namun inklusi ini bisa sejati (Hom_R(M, N) ⊊ Hom_ℤ(M, N)) bila R ≠ ℤ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah f memenuhi f(m + n) = f(m) + f(n). 2) Pilih skalar r ∈ R \ ℤ dan unsur m ∈ M yang memperlihatkan f(rm) ≠ rf(m). 3) Simpulkan f ∈ Hom_ℤ(M, N) tetapi f ∉ Hom_R(M, N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau M = N = ℂ dan f(z) = z̄ (konjugat kompleks). Jelas f(z₁ + z₂) = z̄₁ + z̄₂ dan untuk c ∈ ℝ, f(cz) = cz̄ = cf(z), sehingga f ∈ Hom_ℝ(ℂ, ℂ) (dan f ∈ Hom_ℤ(ℂ, ℂ)). Namun untuk r = i ∈ ℂ dan z = 1, f(i · 1) = -i ≠ i · f(1) = i, sehingga f ∉ Hom_ℂ(ℂ, ℂ). Contoh lain: diferensiasi D : ℝ[x] → ℝ[x], D(p) = p' adalah ℝ-linear, tetapi bukan ℝ[x]-linear karena D(x · 1) = 1 ≠ x · D(1) = 0. Latihan: Tunjukkan bahwa f : ℤ[√2] → ℤ[√2] dengan f(a + b√2) = a - b√2 adalah ℤ-linear tetapi bukan ℤ[√2]-linear (uji dengan r = √2, m = 1).</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan perlunya selalu menyebut gelanggang skalar R ketika berbicara tentang kelinearan.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan Bab 2A, Bab 5A, dan Bab 5E; penting untuk Bab 18 (peta k-linear vs k[x]-linear). Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap peta yang melestarikan penjumlahan dan skalar rasional/nyata otomatis linear atas gelanggang perluasan seperti ℂ atau k[x].</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Modul hasil bagi dan teorema isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Batas: konstruksi terdefinisi baik (well-definedness) dari M/N, aksi skalar bebas wakil, proyeksi kanonik, sifat universal, dan ketiga teorema isomorfisme modul.</p>
<details>
<summary><h3>A. Relasi kekongruenan dan kelas ekivalensi M/N</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk submodul N ≤ M, relasi m ≡ m' (mod N) ⇔ m - m' ∈ N mempartisi M ke dalam koset-koset m + N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa kekongruenan modulo submodul N ≤ M adalah relasi ekivalensi dan menentukan kapan [m] = [n] di M/N.</p>
<h4>Poin bahasan</h4>
<p>• Definisi m ~ n ⇔ m - n ∈ N; • Verifikasi sifat refleksif, simetris, dan transitif; • Kriteria kesamaan kelas: m + N = n + N ⇔ m - n ∈ N</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan submodul N ≤ M, himpunan hasil bagi M/N adalah himpunan semua koset {m + N : m ∈ M}, di mana m + N = [m] = {m + x : x ∈ N}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Refleksif: m - m = 0_M ∈ N. 2) Simetris: m - n ∈ N ⇒ n - m = -(m - n) ∈ N. 3) Transitif: m - n ∈ N dan n - p ∈ N ⇒ m - p = (m - n) + (n - p) ∈ N. 4) Kesamaan koset: [m] = [n] ⇔ m - n ∈ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ² dan N = ℤ(2, 0) + ℤ(0, 3), dua vektor (5, 4) dan (1, -2) berada di kelas yang sama dalam M/N karena (5, 4) - (1, -2) = (4, 6) = 2(2, 0) + 2(0, 3) ∈ N. Sebaliknya, (5, 4) dan (2, 4) berbeda kelas karena (3, 0) ∉ N. Setiap koset memiliki wakil tunggal di {0, 1} × {0, 1, 2}, sehingga |ℤ²/N| = 6. Latihan: Pada M = ℝ[x] dan N = (x² + 1)ℝ[x], tentukan apakah [x³ + 2x] = [x] di M/N (ya, karena x³ + x = x(x² + 1) ∈ N).</p>
<h4>Batas Cakupan</h4>
<p>Baru membangun himpunan koset; operasi aljabar pada M/N dibuktikan sah di Bab 7B–7C.</p>
<h4>Keterkaitan</h4>
<p>Memperluas konsep koset dari Bab 3E dan Bab 6D; menjadi pondasi Bab 7B–7E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menguji kesamaan dua kelas [m] = [n] dengan membandingkan m = n secara langsung, bukan mengecek m - n ∈ N.</p>
</details>
<details>
<summary><h3>B. Aksi skalar bebas wakil pada M/N</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: penjumlahan [m] + [n] = [m + n] dan aksi skalar r[m] = [rm] terdefinisi baik tepat karena N tertutup terhadap penjumlahan dan perkalian semua skalar r ∈ R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketakbergantungan wakil pada operasi penjumlahan dan aksi skalar modul hasil bagi M/N.</p>
<h4>Poin bahasan</h4>
<p>• Definisi (m + N) + (n + N) = (m + n) + N; • Definisi r(m + N) = rm + N; • Peran ketertutupan skalar N (rN ⊆ N) untuk menjamin rm - rm' ∈ N</p>
<h4>Definisi &amp; notasi</h4>
<p>Operasi pada M/N didefinisikan melalui wakil: [m₁] + [m₂] = [m₁ + m₂] dan r · [m] = [rm] untuk r ∈ R dan m, m₁, m₂ ∈ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Misalkan [m₁] = [m₁'] dan [m₂] = [m₂'], sehingga m₁ - m₁' ∈ N dan m₂ - m₂' ∈ N. 2) Untuk penjumlahan: (m₁ + m₂) - (m₁' + m₂') = (m₁ - m₁') + (m₂ - m₂') ∈ N karena N subgrup aditif. 3) Untuk aksi skalar: rm - rm' = r(m - m') ∈ N karena N tertutup terhadap perkalian r ∈ R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℚ sebagai ℤ-modul dan N = ℤ ≤ ℚ, ambil wakil [1/3] dan [7/3] (karena 7/3 - 1/3 = 2 ∈ ℤ). Untuk skalar r = 4 ∈ ℤ, 4 · (1/3) = 4/3 dan 4 · (7/3) = 28/3, selisihnya 24/3 = 8 ∈ ℤ, sehingga [4/3] = [28/3] di ℚ/ℤ. Sebaliknya, bila N hanya subgrup ℤ di dalam ℚ-modul ℚ, aksi skalar r = 1/2 gagal bebas wakil: ambil dua wakil [1] dan [2] dalam ℚ/ℤ (karena 2 - 1 = 1 ∈ ℤ), lalu terapkan r = 1/2 sehingga 1/2 · 1 = 1/2 dan 1/2 · 2 = 1 yang berselisih 1/2 ∉ ℤ. Latihan: Buktikan mengapa N = ℤ × {0} pada ℝ² membuat aksi skalar ℝ pada koset gagal terdefinisi baik (ambil wakil (0,0) dan (1,0) serta r = 1/2).</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan secara tepat mengapa pembagi harus submodul, bukan sekadar subgrup aditif.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3A–3B dan Bab 7A; menjadi syarat sahnya struktur modul di Bab 7C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pembuktian well-definedness (ketakbergantungan wakil) saat mendefinisikan operasi atau pemetaan pada hasil bagi M/N.</p>
</details>
<details>
<summary><h3>C. Hukum modul hasil bagi dan proyeksi kanonik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setelah operasi bebas wakil terbukti, keempat aksioma modul di M/N turun langsung dari M, dan peta proyeksi π : M → M/N adalah epimorfisme berkernel N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan M/N adalah R-modul dan proyeksi kanonik π(m) = [m] adalah homomorfisme R-modul surjektif dengan ker(π) = N.</p>
<h4>Poin bahasan</h4>
<p>• Penurunan identitas nol [0_M] dan lawan [-m] serta empat aksioma modul; • Definisi proyeksi kanonik π : M → M/N, m ↦ m + N; • Verifikasi π R-linear, surjektif, dan ker(π) = N</p>
<h4>Definisi &amp; notasi</h4>
<p>Proyeksi kanonik π : M → M/N didefinisikan oleh π(m) = [m] = m + N. Peta ini memenuhi ker(π) = N dan im(π) = M/N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan kebebasan wakil (Bab 7B) untuk menurunkan aksioma modul: misalnya r([m] + [n]) = r[m + n] = [r(m + n)] = [rm + rn] = r[m] + r[n]. 2) Cek π(rm + n) = [rm + n] = r[m] + [n] = rπ(m) + π(n). 3) Tunjukkan m ∈ ker(π) ⇔ [m] = [0] ⇔ m ∈ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau proyeksi π : ℤ² → ℤ²/N dengan N = ℤ(2, 0) + ℤ(0, 3). Di sini π(3, 5) = [(3, 5)] = [(1, 2)] karena (3, 5) - (1, 2) = (2, 3) ∈ N. Cek aksioma: 2 · [(1, 2)] = [(2, 4)] = [(0, 1)] dan [(1, 2)] + [(1, 2)] = [(2, 4)] = [(0, 1)]. Kernel π tepat N. Latihan: Tunjukkan bahwa untuk M/N, berlaku 0_R · [m] = [0_M] dan jika N = M maka M/M ≅ {0}.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian aksioma di sini tidak mengulang bukti grup aditif melainkan mengangkatnya dengan aksi skalar R.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 7B; menjadi komponen utama sifat universal di Bab 7D dan Bab 9C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap [m] sebagai elemen M atau mengira proyeksi π dapat memiliki kernel lebih besar dari N.</p>
</details>
<details>
<summary><h3>D. Sifat universal modul hasil bagi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: homomorfisme R-modul g : M → P memfaktorkan diri secara tunggal melalui M/N (yaitu g = ḡ ∘ π) jika dan hanya jika N ⊆ ker(g).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sifat universal modul hasil bagi dan menggunakannya untuk menguji kelayakan pemetaan yang didefinisikan pada koset.</p>
<h4>Poin bahasan</h4>
<p>• Syarat perlu dan cukup N ⊆ ker(g) untuk faktorisasi ḡ([m]) = g(m); • Ketakbergantungan wakil pada ḡ dan ketunggalan ḡ; • Penolakan pemetaan dari hasil bagi ketika N ⊈ ker(g)</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan submodul N ≤ M dan peta R-linear g : M → P, terdapat peta R-linear tunggal ḡ : M/N → P dengan ḡ ∘ π = g jika dan hanya jika N ⊆ ker(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) (⇒) Jika ḡ ada, untuk setiap n ∈ N berlaku g(n) = ḡ(π(n)) = ḡ([0]) = 0_P, jadi N ⊆ ker(g). 2) (⇐) Jika N ⊆ ker(g), definisikan ḡ([m]) = g(m). Jika [m] = [m'], maka m - m' ∈ N ⊆ ker(g), sehingga g(m) - g(m') = g(m - m') = 0, jadi ḡ terdefinisi baik. 3) Cek ḡ R-linear dan tunggal karena π surjektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Uji apakah ḡ : ℤ/12ℤ → ℤ/8ℤ dengan ḡ([x]_12) = [3x]_8 terdefinisi baik. Di sini M = ℤ, N = 12ℤ, dan g(x) = [3x]_8. Syarat N ⊆ ker(g) menuntut g(12) = [36]_8 = [4]_8 = [0]_8, yang SALAH! Saksi: [0]_12 = [12]_12 tetapi g(0) = [0]_8 ≠ g(12) = [4]_8. Sebaliknya, h̄([x]_12) = [2x]_8 sah karena h(12) = [24]_8 = [0]_8. Latihan: Tentukan semua c ∈ {0, …, 9} agar pemetaan ℤ/15ℤ → ℤ/10ℤ, [x]_15 ↦ [cx]_10 terdefinisi baik (jawaban: c harus kelipatan 2, karena 15c ≡ 0 mod 10 ⇔ 2 | c).</p>
<h4>Batas Cakupan</h4>
<p>Sifat universal ini adalah bentuk abstrak dari pengecekan relasi pada Bab 16D.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7C; langsung membuktikan Teorema Isomorfisme Pertama (Bab 7E) dan melandasi Bab 9C serta Bab 16D. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mendefinisikan peta f̄([m]) = … pada hasil bagi M/N tanpa mengecek apakah semua anggota N dipetakan ke 0.</p>
</details>
<details>
<summary><h3>E. Teorema isomorfisme pertama, kedua, ketiga, dan korespondensi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap homomorfisme f : M → N menginduksi M/ker(f) ≅ im(f), bersama teorema berlian, hasil bagi bertingkat, dan bijeksi submodul korespondensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keempat teorema isomorfisme untuk R-modul serta menguji dua kasus hasil bagi ekstrem M/{0} ≅ M dan M/M ≅ {0}.</p>
<h4>Poin bahasan</h4>
<p>• Teorema I: M/ker(f) ≅ im(f) melalui sifat universal; • Teorema II (Berlian): (A + B)/B ≅ A/(A ∩ B); • Teorema III &amp; IV (Korespondensi): (M/N)/(K/N) ≅ M/K dan bijeksi submodul pemuat N</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Isomorfisme I: f̄ : M/ker(f) → im(f), [m] ↦ f(m) adalah isomorfisme R-modul. Teorema II: untuk A, B ≤ M, (A + B)/B ≅ A/(A ∩ B). Teorema III: untuk N ≤ K ≤ M, (M/N)/(K/N) ≅ M/K. Teorema IV: Q ↦ Q/N adalah bijeksi terurut antara submodul M yang memuat N dan semua submodul M/N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk Teorema I: terapkan Bab 7D dengan N = ker(f) dan P = im(f); f̄ otomatis surjektif dan f̄([m]) = 0 ⇒ f(m) = 0 ⇒ m ∈ ker(f) ⇒ [m] = [0], jadi injektif. 2) Untuk Teorema II: terapkan Teorema I pada A ↪ A + B ↠ (A + B)/B. 3) Untuk Teorema III: terapkan Teorema I pada π_K : M/N → M/K, m + N ↦ m + K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan Teorema I pada f : ℝ[x] → ℂ dengan f(p(x)) = p(i). Citra f adalah ℂ (surjektif) dan ker(f) = (x² + 1)ℝ[x]. Maka ℝ[x]/(x² + 1)ℝ[x] ≅ ℂ sebagai ℝ[x]-modul (dan ℝ-modul). Uji ekstrem: untuk f = id_M, ker(id_M) = {0} memberi M/{0} ≅ M; untuk peta nol z : M → {0}, ker(z) = M memberi M/M ≅ {0}. Latihan: Gunakan Teorema II pada A = 4ℤ dan B = 6ℤ di dalam M = ℤ untuk memverifikasi (4ℤ + 6ℤ)/6ℤ ≅ 4ℤ/(4ℤ ∩ 6ℤ) (kedua ruas ≅ ℤ/3ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Keempat teorema di atas berlaku untuk sebarang R-modul tanpa asumsi keterbangkitan berhingga.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7; Teorema I menjadi mesin utama Bab 9C (klasifikasi modul siklik) dan Bab 16B (presentasi generator-relasi). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira M/N ≅ P hanya karena |M/N| = |P|, atau lupa memverifikasi bahwa submodul K pada (M/N)/(K/N) wajib memuat N.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Generator, rentang, dan keterbangkitan berhingga</h2></summary>
<p><strong>Catatan:</strong> Batas: pembentukan submodul dari himpunan pembangkit S ⊆ M, karakterisasi keterbangkitan berhingga sebagai epimorfisme dari R^n, dan perilaku generator terhadap submodul serta hasil bagi.</p>
<details>
<summary><h3>A. Rentang subhimpunan sebagai submodul terkecil</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: submodul yang dibangkitkan oleh S ⊆ M sama dengan irisan semua submodul pemuat S sekaligus himpunan semua kombinasi R-linear berhingga dari S.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kesamaan antara pendekatan atas-bawah (irisan submodul) dan pendekatan bawah-atas (kombinasi linear berhingga) untuk rentang ⟨S⟩.</p>
<h4>Poin bahasan</h4>
<p>• Definisi RS = ∑_{s ∈ S} Rs sebagai kombinasi R-linear berhingga; • Kesamaan RS = ⋂ {N ≤ M : S ⊆ N}; • Kasus khusus himpunan kosong: rentang(∅) = {0_M}</p>
<h4>Definisi &amp; notasi</h4>
<p>Rentang (span) dari subhimpunan S ⊆ M atas R, ditulis RS atau ⟨S⟩_R, adalah himpunan {∑_{i=1}^k r_i s_i : k ≥ 0, r_i ∈ R, s_i ∈ S} (dengan jumlah kosong = 0_M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tunjukkan himpunan kombinasi berhingga K = {∑ r_i s_i} adalah submodul (tertutup selisih dan skalar) dan memuat S (via 1_R · s). 2) Jadi ⋂_{S ⊆ N} N ⊆ K. 3) Sebaliknya, setiap submodul N yang memuat S wajib memuat semua kombinasi berhingga ∑ r_i s_i, jadi K ⊆ ⋂ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ², ambil S = {(2, 1), (4, 3)}. Rentangnya ℤS = {a(2, 1) + b(4, 3) : a, b ∈ ℤ} = {(2a + 4b, a + 3b)}. Apakah (0, 2) ∈ ℤS? Selesaikan 2a + 4b = 0 ⇒ a = -2b, substitusi ke -2b + 3b = b = 2 ⇒ a = -4, b = 2. Verifikasi: -4(2, 1) + 2(4, 3) = (0, 2), ya! Apakah (1, 0) ∈ ℤS? Tidak, karena koordinat pertama 2a + 4b selalu genap. Latihan: Tentukan apakah x² + 1 berada dalam rentang S = {x² + x, x - 1} atas ℝ di dalam ℝ[x] (ya: 1(x² + x) + (-1)(x - 1) = x² + 1).</p>
<h4>Batas Cakupan</h4>
<p>Semua kombinasi linear wajib berhingga meskipun S himpunan tak-berhingga.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A dan Bab 4B; menjadi definisi operasional untuk Bab 8B–8F dan Bab 11A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Menulis jumlah tak-berhingga ∑_{i=1}^∞ r_i s_i dalam rentang aljabar, atau lupa bahwa rentang(∅) = {0_M} bukan ∅.</p>
</details>
<details>
<summary><h3>B. Himpunan pembangkit berhingga sebagai peta surjektif dari R^n</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: unsur m₁, …, m_n membangkitkan M atas R jika dan hanya jika peta evaluasi φ : R^n → M, (r₁, …, r_n) ↦ ∑ r_i m_i bersifat surjektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan sifat keterbangkitan berhingga menjadi keberadaan epimorfisme R-modul R^n → M.</p>
<h4>Poin bahasan</h4>
<p>• Konstruksi peta evaluasi φ : R^n → M pada vektor satuan standar; • Ekuivalensi M = Rm₁ + … + Rm_n ⇔ im(φ) = M; • Definisi modul dibangun berhingga (finitely generated)</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M disebut dibangun berhingga (finitely generated) atas R jika terdapat m₁, …, m_n ∈ M sehingga M = Rm₁ + … + Rm_n, atau setara dengan adanya peta R-linear surjektif φ : R^n → M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Diberikan m₁, …, m_n ∈ M, definisikan φ(r₁, …, r_n) = ∑_{i=1}^n r_i m_i. 2) Cek φ R-linear (Bab 5A). 3) Buktikan im(φ) = Rm₁ + … + Rm_n, sehingga φ surjektif ⇔ m₁, …, m_n membangkitkan M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = ℤ/4ℤ ⊕ ℤ/6ℤ dibangun oleh m₁ = ([1], [0]) dan m₂ = ([0], [1]) karena φ : ℤ² → M, (a, b) ↦ ([a]_4, [b]_6) adalah epimorfisme ℤ-linear (sebab setiap ([u], [v]) = φ(u, v)). Perhatikan bahwa n = 2 cukup, dan bahkan apakah 1 generator cukup? Tidak, karena M tidak siklik (fpb(4, 6) = 2 &gt; 1). Latihan: Tuliskan peta surjektif eksplisit φ : ℝ[x]² → I untuk ideal I = (x, 2) ⊆ ℝ[x] (catatan: di ℝ[x], (x, 2) = ℝ[x] karena 1 = (1/2)·2, jadi n = 1 saja cukup; bandingkan dengan ideal (x, y) di ℝ[x, y] yang butuh n = 2).</p>
<h4>Batas Cakupan</h4>
<p>Peta φ : R^n → M belum tentu injektif; kernelnya adalah modul relasi yang dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 8A dan Bab 4D; menjadi pintu masuk Bab 12E dan Bab 16A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira peta φ : R^n → M dari generator harus bijektif; padahal kebanyakan modul memiliki relasi tak-trivial sehingga ker(φ) ≠ {0}.</p>
</details>
<details>
<summary><h3>C. Menambah atau menghapus generator yang bergantung</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: menambah unsur baru yang sudah berada di dalam rentang S tidak mengubah ⟨S⟩, dan menghapus unsur yang merupakan kombinasi linear unsur lain mempertahankan ⟨S⟩.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyederhanakan himpunan pembangkit dengan membuang generator yang bergantung secara linear atas R.</p>
<h4>Poin bahasan</h4>
<p>• Invariansi rentang ⟨S ∪ {w}⟩ = ⟨S⟩ bila w ∈ ⟨S⟩; • Penghapusan s_k bila s_k ∈ ⟨S \ {s_k}⟩; • Perbedaan penting dengan basis: ketergantungan tidak berarti setiap unsur bisa dibuang</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur w ∈ M disebut bergantung (redundant) terhadap himpunan S jika w ∈ ⟨S⟩_R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika w = ∑ c_i s_i dengan s_i ∈ S, setiap kombinasi r_0 w + ∑ r_i s_i dapat ditulis ulang sebagai ∑ (r_0 c_i + r_i) s_i ∈ ⟨S⟩. 2) Oleh karena itu ⟨S ∪ {w}⟩ = ⟨S⟩. 3) Ulangi penghapusan satu per satu hingga tidak ada lagi unsur yang berada dalam rentang sisanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ², ambil S = {(1, 1), (2, 3), (5, 7)}. Perhatikan bahwa (5, 7) = 1·(1, 1) + 2·(2, 3), sehingga (5, 7) berada dalam rentang {(1, 1), (2, 3)} dan dapat dihapus tanpa mengubah rentang. Selanjutnya, karena det([1, 2; 1, 3]) = 1, setiap (x, y) ∈ ℤ² = (3x - 2y)(1, 1) + (-x + y)(2, 3), sehingga {(1, 1), (2, 3)} membangkitkan seluruh ℤ². Latihan: Sederhanakan himpunan pembangkit {(2, 0), (0, 3), (4, 6)} pada ℤ² dan periksa apakah rentangnya sama dengan ℤ² (tidak, rentangnya 2ℤ ⊕ 3ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Proses pemangkasan ini menghasilkan himpunan pembangkit minimal terhadap inklusi, bukan selalu himpunan pembangkit berkapasitas minimum.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 8A; menjadi penghubung langsung ke fenomena Bab 8D. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira di atas gelanggang R, jika a₁ s₁ + … + a_k s_k = 0 dengan a₁ ≠ 0, maka s₁ selalu bisa dihapus dari himpunan pembangkit (salah jika a₁ bukan unit di R!).</p>
</details>
<details>
<summary><h3>D. Himpunan pembangkit minimal bukan berarti berorde terkecil</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: berbeda dari ruang vektor, himpunan pembangkit minimal terhadap inklusi dapat memiliki jumlah anggota lebih banyak daripada jumlah generator minimum modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa himpunan {2, 3} adalah himpunan pembangkit minimal terhadap inklusi bagi ℤ-modul ℤ meskipun ℤ dapat dibangkitkan oleh satu unsur {1}.</p>
<h4>Poin bahasan</h4>
<p>• Definisi himpunan pembangkit minimal (tak ada subhimpunan sejati yang membangkitkan); • Verifikasi ℤ = ⟨2, 3⟩_ℤ dan 2ℤ ≠ ℤ, 3ℤ ≠ ℤ; • Perbandingan dengan Teorema Pertukaran Steinitz yang hanya berlaku atas medan</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan pembangkit S dari M disebut minimal (terhadap inklusi) jika untuk setiap s ∈ S, ⟨S \ {s}⟩ ≠ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buktikan ⟨S⟩ = M dengan menyatakan setiap generator baku sebagai kombinasi S (misal 1 = (-1)·2 + 1·3). 2) Untuk setiap s ∈ S, buktikan ⟨S \ {s}⟩ ⊊ M dengan menunjukkan ada unsur M yang hilang. 3) Bandingkan |S| dengan ukuran himpunan pembangkit lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ sebagai ℤ-modul, S₁ = {1} membangkitkan ℤ dengan |S₁| = 1. Sekarang tinjau S₂ = {2, 3}. Karena (-1)·2 + 1·3 = 1, maka setiap n ∈ ℤ = (-n)·2 + n·3 ∈ ⟨2, 3⟩. Namun jika 3 dihapus, ⟨2⟩ = 2ℤ ≠ ℤ (1 ∉ 2ℤ); jika 2 dihapus, ⟨3⟩ = 3ℤ ≠ ℤ (1 ∉ 3ℤ). Jadi {2, 3} minimal terhadap inklusi namun berukuran 2! Bahkan himpunan {6, 10, 15} juga himpunan pembangkit minimal berukuran 3 karena fpb(6,10,15)=1 sedangkan fpb tiap pasangan &gt; 1! Latihan: Buktikan bahwa {6, 10, 15} adalah himpunan pembangkit minimal bagi ℤ berukuran 3 (cek fpb(6,10)=2, fpb(6,15)=3, fpb(10,15)=5, dan 6(-1)+10(-1)+15(1)=-1).</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan mengapa tidak ada teorema kardinalitas basis seperti pada ruang vektor untuk himpunan pembangkit sembarang.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 8C dengan ruang vektor (Bab 2C); menyiapkan Bab 11A dan Bab 15D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan anggapan ruang vektor bahwa setiap himpunan pembangkit minimal selalu mempunyai jumlah unsur yang sama dengan dimensi/peringkat.</p>
</details>
<details>
<summary><h3>E. Keterbangkitan berhingga pada hasil bagi versus submodul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: citra homomorfik (dan hasil bagi) dari modul dibangun berhingga selalu dibangun berhingga, sedangkan submodulnya belum tentu demikian bila R bukan Noetherian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan pewarisan keterbangkitan berhingga ke M/N serta menyajikan contoh submodul tak-dibangun-berhingga di dalam modul dibangun berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Bukti bahwa jika m₁, …, m_n membangkitkan M, maka [m₁], …, [m_n] membangkitkan M/N; • Pewarisan oleh citra peta surjektif f : M ↠ P; • Contoh penyangkalan submodul: ideal (x₁, x₂, x₃, …) di dalam gelanggang polinomial k[x₁, x₂, …]</p>
<h4>Definisi &amp; notasi</h4>
<p>Sifat dibangun berhingga tertutup terhadap hasil bagi dan citra homomorfik, tetapi tidak selalu tertutup terhadap pengambilan submodul atas gelanggang umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk hasil bagi M/N: jika M = ∑_{i=1}^n R m_i, ambil sebarang [m] ∈ M/N; tulis m = ∑ r_i m_i, maka [m] = π(m) = ∑ r_i [m_i]. 2) Untuk submodul tak-dibangun-berhingga: ambil R = k[x₁, x₂, …] sebagai R-modul atas dirinya sendiri (dibangun oleh {1}), lalu ambil submodul I = (x₁, x₂, …) yang tak dapat dibangkitkan oleh berhingga banyak polinomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gelanggang R = ℚ[x₁, x₂, x₃, …] adalah R-modul dibangun berhingga (cukup 1 generator, yaitu 1_R). Namun submodul (ideal) I = (x₁, x₂, x₃, …) ⊆ R tidak dibangun berhingga karena sebarang n elemen f₁, …, f_n ∈ I hanya memuat berhingga banyak variabel x₁, …, x_N, sehingga x_{N+1} ∉ (f₁, …, f_n). Sementara itu, untuk M = ℤ² dan sebarang submodul N ≤ ℤ², hasil baginya ℤ²/N pasti dibangun oleh maksimal 2 kelas [(1,0)], [(0,1)]. Latihan: Jika φ : M → P peta R-linear surjektif dan M dibangun oleh 3 unsur, berapa batas atas jumlah generator yang dibutuhkan P? (maksimal 3 unsur).</p>
<h4>Batas Cakupan</h4>
<p>Syarat cukup agar semua submodul mewarisi sifat dibangun berhingga (kondisi Noetherian) dibahas tuntas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7C dan Bab 8B; memberi batas tegas menuju Buku 24 (Gelanggang Noetherian). Rujukan: Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap submodul dari modul dibangun berhingga pasti dibangun berhingga pula seperti halnya subruang pada ruang vektor berdimensi berhingga.</p>
</details>
<details>
<summary><h3>F. Gelanggang polinomial k[x] tidak dibangun berhingga sebagai k-modul</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: k[x] dibangun oleh satu unsur {1} sebagai k[x]-modul, namun tidak dibangun berhingga sebagai k-modul karena derajat polinomial tidak terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan k[x] tidak dibangun berhingga atas medan k memakai argumen derajat maksimum himpunan berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Perbedaan k[x] sebagai k[x]-modul (siklik) versus k-modul; • Argumen batas derajat D = max deg(p_i) untuk sembarang himpunan berhingga {p₁, …, p_n}; • Konstruksi saksi x^(D+1) di luar rentang k</p>
<h4>Definisi &amp; notasi</h4>
<p>Gelanggang polinomial k[x] atas medan k memiliki derajat deg(∑ c_j x^j) ≤ max{j : c_j ≠ 0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Andaikan k[x] dibangun oleh berhingga banyak polinomial p₁, …, p_n atas k. 2) Tetapkan D = max(0, deg(p₁), …, deg(p_n)). 3) Setiap kombinasi k-linear ∑ c_i p_i berderajat paling tinggi D, sehingga x^(D+1) ∈ k[x] tidak pernah tercapai (kontradiksi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil himpunan berhingga S = {1 + x, 2 - x², x³} di ℝ[x]. Derajat maksimumnya D = 3. Setiap kombinasi ℝ-linear c₁(1 + x) + c₂(2 - x²) + c₃x³ berderajat ≤ 3, sehingga x⁴ tidak berada dalam rentang ℝ dari S. Namun sebagai ℝ[x]-modul, ℝ[x] dibangkitkan oleh {1} karena x⁴ = x⁴ · 1. Latihan: Gunakan argumen serupa untuk membuktikan bahwa ℤ[1/2] = {a/2^k : a ∈ ℤ, k ≥ 0} tidak dibangun berhingga sebagai ℤ-modul (petunjuk: lihat penyebut pangkat 2 maksimum dari berhingga banyak generator).</p>
<h4>Batas Cakupan</h4>
<p>Khusus membedakan keterbangkitan berhingga ketika gelanggang skalar diperkecil (dari k[x] ke k).</p>
<h4>Keterkaitan</h4>
<p>Memperdalam Bab 2E dan Bab 8B; menjadi pendahuluan bagi Bab 10D (ℚ atas ℤ) dan Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Menjawab 'k[x] dibangun oleh {1}' tanpa menyebutkan apakah sebagai k[x]-modul atau sebagai k-modul.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Modul siklik dan klasifikasi melalui ideal</h2></summary>
<p><strong>Catatan:</strong> Batas: modul yang dibangkitkan oleh satu unsur m, ideal pemusnah (annihilator) Ann_R(m), teorema klasifikasi Rm ≅ R/Ann_R(m), dan pembedaan modul berorde sama.</p>
<details>
<summary><h3>A. Definisi modul siklik dan peta dari R</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: modul M bersifat siklik jika M = Rm untuk suatu m ∈ M, yang ekuivalen dengan adanya epimorfisme R-modul φ_m : R → M melalui r ↦ rm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun peta surjektif R → Rm untuk modul siklik M dan menguji sifat siklik suatu modul.</p>
<h4>Poin bahasan</h4>
<p>• Definisi M = Rm = {rm : r ∈ R}; • Konstruksi peta evaluasi φ_m : R → M, r ↦ rm; • Verifikasi φ_m R-linear dan surjektif saat M = Rm</p>
<h4>Definisi &amp; notasi</h4>
<p>R-modul M disebut siklik jika terdapat unsur pembangkit tunggal m ∈ M sehingga M = Rm = {rm : r ∈ R}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih kandidat generator m ∈ M. 2) Definisikan φ_m : R → M dengan φ_m(r) = rm. 3) Cek φ_m(ar + b) = (ar + b)m = a(rm) + bm = aφ_m(r) + φ_m(b). 4) Tunjukkan setiap x ∈ M dapat ditulis x = rm untuk suatu r ∈ R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul ℤ/6ℤ adalah ℤ-modul siklik dengan generator [1] (atau [5]) karena φ_[5] : ℤ → ℤ/6ℤ, k ↦ [5k] adalah epimorfisme (misal φ_[5](5) = [25] = [1]). Demikian pula ℤ/2ℤ ⊕ ℤ/3ℤ adalah ℤ-modul siklik dengan generator m = ([1], [1]) karena 5m = ([1], [2]), 2m = ([0], [2]), dst. menghasilkan semua 6 pasangan. Sebaliknya, ℤ/2ℤ ⊕ ℤ/2ℤ tidak siklik karena 2 · x = (0, 0) untuk setiap x sehingga satu generator maksimal menghasilkan 2 unsur. Latihan: Tentukan apakah ℝ² sebagai ℝ[x]-modul (dengan x(a, b) = (0, a)) bersifat siklik (ya, dibangkitkan oleh (1, 0) karena (a, b) = (a + bx) · (1, 0)).</p>
<h4>Batas Cakupan</h4>
<p>Satu modul siklik dapat memiliki banyak generator berbeda (misal [1] dan [5] di ℤ/6ℤ).</p>
<h4>Keterkaitan</h4>
<p>Mengkhususkan n = 1 pada Bab 8B; menjadi bahan langsung bagi Bab 9B–9C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul siklik hanya berupa grup siklik berhingga, padahal R sendiri (misal ℤ atau k[x]) selalu merupakan R-modul siklik.</p>
</details>
<details>
<summary><h3>B. Pemusnah satu unsur sebagai ideal gelanggang</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan skalar yang membunuh m ∈ M, yakni Ann_R(m) = {r ∈ R : rm = 0_M}, selalu membentuk ideal dari gelanggang R dan berimpit dengan ker(φ_m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Ann_R(m) adalah ideal dari R dan menghitungnya untuk unsur pada modul hasil bagi serta modul torsi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi Ann_R(m) = {r ∈ R : rm = 0_M}; • Identifikasi Ann_R(m) = ker(φ_m : R → Rm); • Verifikasi Ann_R(m) tertutup penjumlahan dan serapan perkalian sr ∈ Ann_R(m)</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemusnah (annihilator) dari unsur m ∈ M di dalam R adalah Ann_R(m) = {r ∈ R : rm = 0_M} ⊆ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek 0_R · m = 0_M ⇒ 0_R ∈ Ann_R(m). 2) Jika r, s ∈ Ann_R(m), maka (r - s)m = rm - sm = 0_M - 0_M = 0_M, jadi r - s ∈ Ann_R(m). 3) Jika a ∈ R dan r ∈ Ann_R(m), maka (ar)m = a(rm) = a · 0_M = 0_M, jadi ar ∈ Ann_R(m). 4) Karena R komutatif, Ann_R(m) adalah ideal dua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ-modul M = ℤ/12ℤ, hitung Ann_ℤ([4]). Kita cari k ∈ ℤ dengan k[4]_12 = [0]_12, yaitu 12 | 4k ⇔ 3 | k, sehingga Ann_ℤ([4]) = 3ℤ. Pada R = ℝ[x] dan M = ℝ² dengan aksi x(a, b) = (0, a), untuk m = (1, 0): c₀(1, 0) + c₁x(1, 0) + c₂x²(1, 0) + … = (c₀, c₁) = (0, 0) ⇔ c₀ = c₁ = 0, jadi Ann_{ℝ[x]}((1, 0)) = (x²). Latihan: Hitung Ann_ℤ(([2]_6, [3]_9)) pada ℤ/6ℤ ⊕ ℤ/9ℤ (jawaban: k[2]_6 = [0] ⇔ 3 | k dan k[3]_9 = [0] ⇔ 3 | k, jadi 3ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Khusus pemusnah satu unsur; pemusnah seluruh modul Ann_R(M) dibahas di Bab 10A.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6A dan Bab 9A; langsung menjadi penyebut pada klasifikasi Bab 9C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menulis Ann_R(m) sebagai submodul dari M alih-alih ideal dari R, atau lupa memeriksa serapan skalar (ar)m = a(rm) = 0.</p>
</details>
<details>
<summary><h3>C. Teorema klasifikasi modul siklik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap R-modul siklik M = Rm isomorfik sebagai R-modul dengan gelanggang hasil bagi R/Ann_R(m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Rm ≅ R/Ann_R(m) menggunakan Teorema Isomorfisme Pertama dan menentukan korespondensi antara modul siklik dan ideal dari R.</p>
<h4>Poin bahasan</h4>
<p>• Penerapan Teorema Isomorfisme I pada φ_m : R → Rm; • Klasifikasi penuh: M siklik ⇔ M ≅ R/I untuk suatu ideal tunggal I = Ann_R(M); • Ketunggalan ideal I (R/I ≅ R/J sebagai R-modul ⇔ I = J)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap R-modul siklik M = Rm, pemetaan R/Ann_R(m) → Rm yang mengirim [r] ↦ rm adalah isomorfisme R-modul. Lebih jauh, R/I ≅ R/J sebagai R-modul jika dan hanya jika I = J.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan φ_m : R → Rm dengan φ_m(r) = rm. 2) Cek φ_m R-linear dan surjektif (Bab 9A), dengan ker(φ_m) = Ann_R(m) (Bab 9B). 3) Terapkan Teorema Isomorfisme I (Bab 7E) guna mendapat R/Ann_R(m) ≅ Rm. 4) Untuk ketunggalan ideal, perhatikan Ann_R(R/I) = I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ[x], ideal tak-utama M = (2, x) tidak siklik, sedangkan M = ℤ[x]/(x² + 1, 5) siklik sebagai ℤ[x]-modul dengan I = (x² + 1, 5). Pada M = ℤ · m dengan m = ([1]_2, [1]_3) ∈ ℤ/2ℤ ⊕ ℤ/3ℤ, kita peroleh Ann_ℤ(m) = 2ℤ ∩ 3ℤ = 6ℤ, sehingga M ≅ ℤ/6ℤ. Latihan: Tunjukkan bahwa R/I ≅ R/J sebagai R-modul memaksa I = J (petunjuk: ambil pemusnah dari seluruh modul R/I yaitu I dan R/J yaitu J, yang harus sama di bawah isomorfisme).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk gelanggang komutatif R; untuk gelanggang tak-komutatif hanya memberi R/Ann_kiri(m) dengan ideal kiri.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 7E dan Bab 9A–9B; kontras tajam dengan Bab 9E dan mengantar ke Bab 10A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira R/I ≅ R/J sebagai gelanggang sama dengan R/I ≅ R/J sebagai R-modul (sebagai R-modul, pemusnahnya harus identik sehingga I = J secara mutlak).</p>
</details>
<details>
<summary><h3>D. Modul siklik dengan pemusnah tak-nol</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: keberadaan unsur tak-nol di Ann_R(m) membedakan modul siklik bertorsi (seperti ℤ/6ℤ) dari modul bebas berperingkat satu (seperti ℤ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan peta surjektif ℤ → ℤ/6ℤ berkernel 6ℤ dengan isomorfisme ℤ → ℤ berkernel {0} untuk menunjukkan peran Ann_R(m).</p>
<h4>Poin bahasan</h4>
<p>• Kondisi Ann_R(m) = {0} menjadikan Rm ≅ R (bebas berperingkat 1); • Kondisi Ann_R(m) ≠ {0} membuat unsur m bertorsi; • Peta proyeksi kanonik vs monomorfisme pada modul siklik</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul siklik Rm disebut bebas (berperingkat 1) jika Ann_R(m) = {0}, dan disebut bertorsi jika Ann_R(m) mengandung unsur bukan pembagi nol (atau ≠ {0} atas daerah integral).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung ker(φ_m) = Ann_R(m). 2) Jika Ann_R(m) = {0}, φ_m adalah isomorfisme R ≅ Rm. 3) Jika terdapat a ≠ 0 dalam Ann_R(m), maka φ_m tidak injektif karena a ↦ 0_M dan Rm ≅ R/Ann_R(m) tidak bebas atas daerah integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan dua ℤ-modul siklik: M₁ = ℤ dengan m₁ = 1 dan M₂ = ℤ/6ℤ dengan m₂ = [1]_6. Untuk M₁, φ₁ : ℤ → ℤ (k ↦ k) berkernel {0} = Ann_ℤ(1), jadi ℤ ≅ ℤ/0ℤ bebas. Untuk M₂, φ₂ : ℤ → ℤ/6ℤ (k ↦ [k]_6) surjektif dengan kernel Ann_ℤ([1]_6) = 6ℤ ≠ {0}; karena 6 · [1]_6 = [0]_6, M₂ tidak mungkin isomorfik ke ℤ maupun modul bebas tak-nol mana pun. Latihan: Untuk p prima, buktikan bahwa ℤ/pℤ tidak memiliki submodul sejati tak-nol karena tidak ada ideal di antara pℤ dan ℤ.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan umum torsi untuk modul tak-siklik dilakukan di Bab 10C.</p>
<h4>Keterkaitan</h4>
<p>Mengkhususkan Bab 9C; menyiapkan konsep pembagi nol/torsi pada Bab 10C dan Bab 11D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap modul siklik Rm pasti isomorfik dengan R tanpa mengecek apakah Ann_R(m) = {0}.</p>
</details>
<details>
<summary><h3>E. Membedakan modul berorde sama yang tak-isomorfik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kardinalitas sama |M| = |N| tidak menjamin isomorfisme M ≅ N; struktur aksi skalar seperti 2 · M memisahkan ℤ/4ℤ dari ℤ/2ℤ ⊕ ℤ/2ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketidakisomorfikan modul berorde sama melalui perhitungan pemusnah atau sifat siklik (seperti aksi 2·x).</p>
<h4>Poin bahasan</h4>
<p>• Perhitungan |ℤ/4ℤ| = |ℤ/2ℤ ⊕ ℤ/2ℤ| = 4; • Invariansi siklik dan pemusnah Ann_R(M) di bawah isomorfisme; • Saksi pembeda: 2 · (ℤ/2ℤ ⊕ ℤ/2ℤ) = {0} sedangkan 2 · [1]_4 = [2]_4 ≠ [0]_4</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua R-modul M dan N yang isomorfik wajib memiliki pemusnah yang sama (Ann_R(M) = Ann_R(N)) serta citra submodul rM ≅ rN yang sama untuk setiap r ∈ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rM = {rm : m ∈ M} dan rN = {rn : n ∈ N} untuk suatu skalar pembeda r ∈ R (atau hitung Ann_R(M) vs Ann_R(N)). 2) Buktikan bahwa setiap isomorfisme f : M → N membatasi diri menjadi bijeksi rM → rN. 3) Karena |rM| ≠ |rN| (atau satu nol dan satu tidak), simpulkan M ≇ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau M = ℤ/4ℤ dan N = ℤ/2ℤ ⊕ ℤ/2ℤ sebagai ℤ-modul. Keduanya berorde 4. Namun Ann_ℤ(M) = 4ℤ (karena 2 · [1]_4 = [2]_4 ≠ [0]_4), sedangkan untuk setiap (a, b) ∈ N berlaku 2 · (a, b) = (2a, 2b) = ([0], [0]), sehingga Ann_ℤ(N) = 2ℤ. Karena 4ℤ ≠ 2ℤ, maka ℤ/4ℤ ≇ ℤ/2ℤ ⊕ ℤ/2ℤ. Alternatifnya, M punya unsur berorde 4 sedangkan setiap unsur N berorde ≤ 2. Latihan: Bedakan tiga ℤ-modul berorde 8, yakni ℤ/8ℤ, ℤ/4ℤ ⊕ ℤ/2ℤ, dan (ℤ/2ℤ)³ dengan menghitung Ann_ℤ dan banyaknya elemen berorde 2 masing-masing (jawaban: Ann_ℤ berturut-turut 8ℤ, 4ℤ, 2ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Sifat invariansi Ann_R(M) berlaku bagi sebarang R-modul, tidak terbatas pada ℤ-modul.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5D dan Bab 9C; mengantar langsung ke konsep pemusnah modul penuh di Bab 10A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan M ≅ N hanya karena keduanya memiliki kardinalitas himpunan yang sama atau dibangkitkan oleh skalar berkarakteristik sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Pemusnah modul, torsi, dan modul setia</h2></summary>
<p><strong>Catatan:</strong> Batas: pemusnah global Ann_R(M), reduksi skalar ke R/I, submodul torsi atas daerah integral, contoh ℚ atas ℤ, dan modul setia. Tidak membahas lokalisasi pemusnah (Buku 25) atau prima terkait (Buku 24).</p>
<details>
<summary><h3>A. Pemusnah seluruh modul sebagai irisan pemusnah generator</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: pemusnah seluruh modul Ann_R(M) = ⋂_{m ∈ M} Ann_R(m) cukup dihitung sebagai irisan pemusnah himpunan pembangkitnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Ann_R(M) adalah ideal di R dan mereduksi perhitungannya menjadi ⋂_{i=1}^n Ann_R(m_i) saat M = ∑ R m_i.</p>
<h4>Poin bahasan</h4>
<p>• Definisi Ann_R(M) = {r ∈ R : ∀m ∈ M, rm = 0_M}; • Bukti Ann_R(M) = ⋂_{m ∈ M} Ann_R(m) ideal di R; • Reduksi pada generator: jika M = ⟨S⟩_R, maka Ann_R(M) = ⋂_{s ∈ S} Ann_R(s)</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemusnah modul M atas R adalah ideal Ann_R(M) = {r ∈ R : rM = {0_M}} = ⋂_{m ∈ M} Ann_R(m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Bab 4A versi ideal (irisan ideal adalah ideal) untuk menyimpulkan Ann_R(M) ideal di R. 2) Jika M = ∑_{s ∈ S} Rs, jelas Ann_R(M) ⊆ ⋂_{s ∈ S} Ann_R(s). 3) Sebaliknya, jika r ∈ ⋂_{s ∈ S} Ann_R(s), untuk sebarang m = ∑ c_i s_i ∈ M didapat rm = ∑ c_i (r s_i) = 0_M, sehingga r ∈ Ann_R(M).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/4ℤ ⊕ ℤ/6ℤ ⊕ ℤ/10ℤ atas ℤ dengan generator e₁, e₂, e₃, kita hitung Ann_ℤ(e₁) = 4ℤ, Ann_ℤ(e₂) = 6ℤ, Ann_ℤ(e₃) = 10ℤ. Maka Ann_ℤ(M) = 4ℤ ∩ 6ℤ ∩ 10ℤ = kpk(4, 6, 10)ℤ = 60ℤ. Cek: 60([1], [1], [1]) = ([0], [0], [0]), dan tak ada bilangan bulat positif &lt; 60 yang membunuh ketiganya sekaligus. Latihan: Hitung Ann_{ℝ[x]}(ℝ[x]/(x-1) ⊕ ℝ[x]/(x²-1)) (jawaban: kpk((x-1), (x²-1)) = (x²-1)ℝ[x]).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengaitkan Ann_R(M) dengan prima minimal/terkait (yang menjadi pokok bahasan Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 9B dari satu unsur ke seluruh modul; menjadi dasar penurunan skalar pada Bab 10B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan Ann_R(M) dengan ⋃_{m ∈ M} Ann_R(m) (padahal irisan, bukan gabungan!) atau mengira cukup mengecek satu unsur tak-nol saja.</p>
</details>
<details>
<summary><h3>B. Penurunan aksi ke gelanggang hasil bagi R/I</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: aksi R pada M turun secara terdefinisi baik menjadi aksi R/I pada M jika dan hanya jika I ⊆ Ann_R(M).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ekuivalensi antara kondisi I ⊆ Ann_R(M) dan keabsahan struktur (R/I)-modul pada M melalui [r] · m = rm.</p>
<h4>Poin bahasan</h4>
<p>• Definisi aksi [r]_I · m = rm; • Uji kebebasan wakil: [r] = [r'] ⇒ r - r' ∈ I ⊆ Ann_R(M) ⇒ rm = r'm; • Kesamaan submodul dan peta linear atas R dengan atas R/I</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika I ⊆ Ann_R(M) adalah ideal di R, maka M menjadi (R/I)-modul dengan operasi (r + I) · m = rm.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) (⇒) Jika M menjadi (R/I)-modul via (r + I)m = rm, maka untuk setiap a ∈ I, [a]_I = [0]_I memberi am = 0_M untuk semua m ∈ M, jadi I ⊆ Ann_R(M). 2) (⇐) Jika I ⊆ Ann_R(M) dan r - r' ∈ I, maka (r - r')m = 0_M ⇒ rm = r'm, sehingga operasi bebas wakil dan mewarisi keempat aksioma dari R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ-modul M = ℤ/6ℤ ⊕ ℤ/12ℤ, kita tahu Ann_ℤ(M) = 12ℤ. Karena I = 12ℤ ⊆ Ann_ℤ(M), maka M adalah (ℤ/12ℤ)-modul yang sah dengan [r]_12 · ([a]_6, [b]_12) = ([ra]_6, [rb]_12). Sebaliknya, jika kita coba menurunkan M ke (ℤ/6ℤ)-modul (I = 6ℤ), gagal karena 6 ∈ 6ℤ tetapi 6 · ([0]_6, [1]_12) = ([0]_6, [6]_12) ≠ ([0]_6, [0]_12). Khususnya, setiap R-modul dengan Ann_R(M) = 𝔪 (ideal maksimal) otomatis merupakan ruang vektor atas medan R/𝔪! Latihan: Tentukan semua bilangan bulat n ≥ 1 sehingga M = ℤ/4ℤ ⊕ ℤ/10ℤ menjadi (ℤ/nℤ)-modul melalui reduksi kanonik (jawaban: semua kelipatan positif dari 20).</p>
<h4>Batas Cakupan</h4>
<p>Khusus membahas perubahan skalar ke hasil bagi R/I; perbandingan gelanggang umum dibahas di Bab 18E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10A dan ide kebebasan wakil (Bab 7B); kunci pembuktian invariansi peringkat pada Bab 15A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Memperlakukan M sebagai (R/I)-modul tanpa memverifikasi bahwa setiap elemen I membunuh seluruh M.</p>
</details>
<details>
<summary><h3>C. Submodul torsi atas daerah integral</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: atas daerah integral R, himpunan semua unsur bertorsi Tor(M) = {m ∈ M : ∃r ∈ R \ {0}, rm = 0_M} selalu membentuk submodul, tetapi dapat gagal bila R memiliki pembagi nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Tor(M) ≤ M ketika R adalah daerah integral dan memberi contoh penyangkalan ketika R bukan daerah integral.</p>
<h4>Poin bahasan</h4>
<p>• Definisi unsur torsi dan submodul torsi Tor(M); • Peran sifat tanpa pembagi nol (r ≠ 0, s ≠ 0 ⇒ rs ≠ 0) untuk penjumlahan rm₁ + sm₂; • Contoh penyangkalan atas gelanggang dengan pembagi nol (seperti M = R = ℤ/6ℤ)</p>
<h4>Definisi &amp; notasi</h4>
<p>Atas gelanggang R, unsur m ∈ M disebut unsur torsi jika terdapat r ≠ 0 di R (atau lebih umum r bukan pembagi nol di R) sehingga rm = 0_M. Himpunannya ditulis Tor(M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Misalkan R daerah integral. Jelas 0_M ∈ Tor(M) (pilih r = 1_R ≠ 0). 2) Jika m₁, m₂ ∈ Tor(M) dengan r₁ m₁ = 0 dan r₂ m₂ = 0 (r₁, r₂ ≠ 0), ambil r = r₁ r₂ ≠ 0 (karena R daerah integral!). 3) Hitung (r₁ r₂)(a m₁ + m₂) = a r₂ (r₁ m₁) + r₁ (r₂ m₂) = 0_M, jadi Tor(M) ≤ M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ-modul M = ℤ ⊕ ℤ/4ℤ, unsur (0, [1]) bertorsi (4 · (0, [1]) = (0, [0])), sedangkan (1, [1]) tidak bertorsi karena k(1, [1]) = (k, [k]) ≠ (0, [0]) untuk semua k ≠ 0. Jadi Tor(M) = {0} × ℤ/4ℤ. Sebaliknya, atas gelanggang R = ℤ/6ℤ (bukan daerah integral) dengan M = ℤ/6ℤ, perhatikan 2 · [3] = [0] dan 3 · [2] = [0] sehingga [3] dan [2] dibunuh oleh skalar tak-nol; namun jumlahnya [3] + [2] = [5] adalah unit sehingga r[5] = [0] ⇒ r = [0]! Jadi himpunan unsur yang dibunuh skalar tak-nol gagal tertutup terhadap penjumlahan bila pembagi nol ikut diizinkan. Latihan: Hitung Tor(ℚ/ℤ) sebagai ℤ-modul (jawaban: seluruh ℚ/ℤ karena (q)(p/q + ℤ) = p + ℤ = 0 + ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Atas daerah integral, M/Tor(M) selalu bebas torsi (torsion-free); kasus modul bertorsi atau bebas torsi dibahas lebih jauh di Bab 14B–14D.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 9D; mencegah penerapan teorema torsi pada gelanggang berpembagi nol, dan menyiapkan Bab 10D serta Bab 14B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Mendefinisikan Tor(M) memakai '∃r ≠ 0' tanpa syarat daerah integral (atau tanpa membatasi r ke elemen regular bukan pembagi nol) lalu menganggapnya tetap submodul.</p>
</details>
<details>
<summary><h3>D. Modul bebas torsi yang tidak dibangun berhingga</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: ℚ sebagai ℤ-modul adalah bebas torsi (Tor(ℚ) = {0}) dan memiliki Ann_ℤ(ℚ) = {0}, tetapi bukan dibangun berhingga dan bukan modul bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa ℚ sebagai ℤ-modul bersifat bebas torsi namun tidak dapat dibangkitkan oleh berhingga banyak unsur.</p>
<h4>Poin bahasan</h4>
<p>• Verifikasi Tor(ℚ) = {0} atas ℤ; • Bukti kontradiksi tak-dibangun-berhingga dengan penyebut persekutuan D; • Pemisahan tiga konsep: bebas torsi, dibangun berhingga, dan bebas</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M atas daerah integral R disebut bebas torsi (torsion-free) jika Tor(M) = {0_M}, yaitu rm = 0_M ⇒ r = 0 atau m = 0_M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk q ∈ ℚ dan k ∈ ℤ: kq = 0 ⇒ k = 0 atau q = 0 (karena ℤ ⊂ ℚ medan), jadi Tor(ℚ) = {0}. 2) Andaikan ℚ = ℤ(a₁/b₁) + … + ℤ(a_n/b_n) dengan b_i &gt; 0. 3) Tetapkan B = b₁ b₂ … b_n; setiap kombinasi ℤ-linear berbentuk N/B dengan penyebut membagi B, sehingga 1/(2B) (atau 1/p untuk prima p ∤ B) tidak terjangkau!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan seseorang menduga S = {1/2, 1/3, 1/5} membangkitkan ℚ atas ℤ. Setiap kombinasi c₁(1/2) + c₂(1/3) + c₃(1/5) = (15c₁ + 10c₂ + 6c₃)/30 memiliki penyebut membagi 30. Karena 1/7 memiliki penyebut prima 7 yang tidak membagi 30 (sebab 7N = 30k tidak mungkin untuk N/30 = 1/7), maka 1/7 ∉ ⟨S⟩_ℤ. Latihan: Buktikan bahwa submodul ℤ[1/6] = {a / (2^i 3^j) : a ∈ ℤ, i, j ≥ 0} di dalam ℚ juga bebas torsi namun tidak dibangun berhingga sebagai ℤ-modul (saksi: 1/2^(M+1) untuk M pangkat maksimum 2 di generator).</p>
<h4>Batas Cakupan</h4>
<p>Ketidakbebasan ℚ atas ℤ diperiksa lebih rinci dari sudut pandang basis pada Bab 14D.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 8F dan Bab 10C; contoh penyangkalan utama untuk Bab 14D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap modul bebas torsi atas daerah integral pasti dibangun berhingga atau bebas (sifat bebas torsi ⇒ bebas hanya dijamin bila modul dibangun berhingga atas PID!).</p>
</details>
<details>
<summary><h3>E. Modul setia dan perbedaan dengan syarat bebas torsi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: modul M disebut setia (faithful) jika Ann_R(M) = {0_R}, syarat yang jauh lebih lemah daripada setiap unsur tak-nol berpemusnah nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Ann_R(M) = {0_R} (modul setia) dari kondisi ∀m ≠ 0_M, Ann_R(m) = {0_R} melalui contoh modul bertorsi yang tetap setia.</p>
<h4>Poin bahasan</h4>
<p>• Definisi modul setia: Ann_R(M) = {0_R} (peta R → End_ℤ(M) injektif); • Contoh modul setia namun seluruh unsurnya bertorsi: ℚ/ℤ atau ⊕_{p prima} ℤ/pℤ atas ℤ; • Perbandingan dengan modul tak-setia (misal ℤ/6ℤ atas ℤ)</p>
<h4>Definisi &amp; notasi</h4>
<p>R-modul M disebut modul setia (faithful) jika Ann_R(M) = {0_R}, artinya jika r ∈ R memenuhi rm = 0_M untuk semua m ∈ M, maka r = 0_R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah ada skalar r ≠ 0 yang membunuh seluruh M secara serentak. 2) Untuk membuktikan M setia meski penuh torsi, tunjukkan untuk setiap r ≠ 0 selalu ada satu elemen m_r ∈ M dengan r · m_r ≠ 0_M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau ℤ-modul M = ℚ/ℤ. Setiap unsur [p/q] ∈ ℚ/ℤ bertorsi karena q · [p/q] = [p] = [0]. Namun M adalah ℤ-modul SETIA! Sebab untuk sebarang bilangan bulat r ≠ 0, pilih m_r = [1/(2|r|)] ∈ ℚ/ℤ; maka r · m_r = [±1/2] ≠ [0], sehingga r ∉ Ann_ℤ(ℚ/ℤ). Akibatnya Ann_ℤ(ℚ/ℤ) = {0}, walau Tor(ℚ/ℤ) = ℚ/ℤ! Demikian pula M = ℤ ⊕ ℤ/2ℤ setia karena Ann_ℤ(M) = {0} ∩ 2ℤ = {0}, meski (0, [1]) bertorsi. Latihan: Buktikan bahwa M = ⨁_{n=1}^∞ ℤ/nℤ adalah ℤ-modul setia yang seluruh unsurnya bertorsi (petunjuk: untuk r ≠ 0, pilih n = |r| + 1, maka r · [1]_n ≠ [0]_n).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konstruksi spektrum atau dukungan (support) modul atas lokalisasi (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10; memisahkan Ann_R(M) = 0 dari Tor(M) = 0, yang memperjelas syarat basis di Bab 11A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul setia harus bebas torsi, atau mengira modul yang setiap unsurnya bertorsi pasti memiliki pemusnah global tak-nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Kebebasan linear dan definisi basis modul</h2></summary>
<p><strong>Catatan:</strong> Batas: kebebasan linear atas gelanggang R, definisi basis berhingga melalui ekspansi tunggal, perubahan basis oleh matriks unimodular, ideal utama bebas, dan kasus degeneratif modul nol.</p>
<details>
<summary><h3>A. Basis melalui ekspansi linear berhingga yang tunggal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan B ⊆ M adalah basis dari M atas R jika dan hanya jika setiap unsur m ∈ M dapat ditulis secara tunggal sebagai kombinasi R-linear berhingga dari unsur-unsur B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan syarat rentang (eksistensi ekspansi) dan syarat kebebasan linear (ketunggalan koefisien) dalam definisi basis modul bebas.</p>
<h4>Poin bahasan</h4>
<p>• Dua syarat basis: membangkitkan M dan bebas linear atas R; • Ekuivalensi dengan ketunggalan ekspansi m = ∑ r_i b_i (dukungan berhingga); • Definisi modul bebas (free module)</p>
<h4>Definisi &amp; notasi</h4>
<p>Subhimpunan B ⊆ M adalah R-basis dari M jika: (1) B membangkitkan M, dan (2) B bebas linear atas R (yakni ∑_{i=1}^k r_i b_i = 0_M dengan b_i berbeda ⇒ r_1 = … = r_k = 0_R). Modul yang memiliki basis disebut modul bebas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji syarat membangkitkan: nyatakan unsur sembarang m ∈ M sebagai kombinasi R-linear berhingga dari B. 2) Uji kebebasan linear: asumsikan ∑ r_i b_i = 0_M lalu buktikan semua koefisien r_i = 0_R (tanpa membagi dengan koefisien non-unit!). 3) Tunjukkan ketunggalan koefisien ekuivalen dengan bebas linear melalui pengurangan dua ekspansi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ², tinjau B = {(1, 0), (1, 2)}. Uji bebas linear: a(1, 0) + b(1, 2) = (0, 0) ⇒ 2b = 0 ⇒ b = 0 (karena ℤ tanpa pembagi nol), lalu a = 0. Namun uji membangkitkan: kombinasi a(1, 0) + b(1, 2) = (a + b, 2b) selalu berkoordinat kedua genap, sehingga (0, 1) ∉ ⟨B⟩_ℤ! Jadi B bebas linear atas ℤ tetapi BUKAN basis ℤ² (meski B adalah basis ℚ² atas ℚ!). Latihan: Buktikan bahwa {(2, 3), (1, 1)} adalah ℤ-basis dari ℤ² dengan menyatakan (x, y) ∈ ℤ² secara tunggal dalam basis tersebut (jawaban: (x, y) = (-x + y)(2, 3) + (3x - 2y)(1, 1)).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada definisi basis dan kasus berhingga; konstruksi basis tak-berhingga dibahas di Bab 12A–12B.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 8A dengan syarat bebas linear; kontras langsung dengan Bab 8D dan Bab 14A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap himpunan bebas linear berjumlah n di R^n otomatis menjadi basis R^n (hanya benar atas medan, gagal atas ℤ seperti {(1,0), (1,2)}!).</p>
</details>
<details>
<summary><h3>B. Basis standar berhingga pada modul R^n</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan vektor satuan standar e₁, …, e_n membentuk basis dari R^n atas R (untuk R ≠ {0}) dengan membaca langsung koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan e₁, …, e_n adalah R-basis dari R^n dan membedakan panjang vektor dari keberadaan basis pada modul hasil bagi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi e_i = (0, …, 1_R, …, 0); • Ekspansi tunggal (r₁, …, r_n) = ∑ r_i e_i; • Kasus degeneratif jika R = {0} (gelanggang nol)</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada modul koordinat R^n (n ≥ 1), vektor basis standar ke-i adalah e_i dengan entri ke-i bernilai 1_R dan entri lainnya 0_R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk sebarang v = (r₁, …, r_n) ∈ R^n, verifikasi v = ∑_{i=1}^n r_i e_i (syarat membangkitkan). 2) Jika ∑_{i=1}^n r_i e_i = (0_R, …, 0_R), pembacaan langsung tiap koordinat ke-i memberi r_i = 0_R (syarat bebas linear). 3) Catat bahwa jika R = {0}, maka R^n = {0} dan e_i = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ/6ℤ dan M = (ℤ/6ℤ)³, basis standarnya adalah e₁ = ([1], [0], [0]), e₂ = ([0], [1], [0]), e₃ = ([0], [0], [1]). Vektor ([2], [5], [4]) diekspansi secara tunggal sebagai [2]e₁ + [5]e₂ + [4]e₃. Perhatikan bahwa meskipun R = ℤ/6ℤ memiliki pembagi nol (2 · 3 = 0), R³ tetap modul bebas atas R = ℤ/6ℤ! Namun R³ bukan modul bebas atas ℤ karena 6 · v = 0. Latihan: Nyatakan polinomial 3x³ - 2x + 5 sebagai kombinasi ℤ-linear basis standar {1, x, x², x³} dari modul bebas polinomial berderajat ≤ 3 atas ℤ (jawaban: 5 · 1 + (-2) · x + 0 · x² + 3 · x³, dengan tupel koordinat (5, -2, 0, 3)).</p>
<h4>Batas Cakupan</h4>
<p>Memeriksa kasus basis standar berhingga; ruang berindeks tak-berhingga dibahas di Bab 12B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2D dan Bab 11A; menjadi domain baku pada Bab 8B dan Bab 13A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul atas gelanggang yang memiliki pembagi nol (seperti ℤ/6ℤ) tidak bisa menjadi modul bebas atas gelanggang itu sendiri.</p>
</details>
<details>
<summary><h3>C. Perubahan basis oleh matriks dapat dibalik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: dua himpunan berhingga {e₁, e₂} dan {b₁, b₂} di R² sama-sama menjadi basis jika dan hanya jika matriks transisinya dapat dibalik atas R (determinan berupa unit di R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan b₁ = e₁, b₂ = e₁ + e₂ adalah basis ℤ² melalui rumus koordinat invers, dan menghubungkannya dengan matriks unimodular.</p>
<h4>Poin bahasan</h4>
<p>• Matriks perubahan basis P atas gelanggang R; • Syarat perlu dan cukup P ∈ GL_n(R): det(P) ∈ R^× (unit di R); • Rumus koordinat invers melalui P⁻¹</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan kolom b₁, …, b_n ∈ R^n membentuk basis R^n jika dan hanya jika matriks P = [b₁ | … | b_n] ∈ M_n(R) dapat dibalik atas R, yakni det(P) ∈ R^×.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis vektor kandidat b_j sebagai kombinasi basis standar e_i, membentuk matriks P. 2) Jika P⁻¹ ∈ M_n(R) ada (yakni det(P) unit di R via adjoin, Bab 13D), maka e_i = ∑ (P⁻¹)_{ji} b_j sehingga {b_j} membangkitkan R^n, dan P v = 0 ⇒ v = P⁻¹(0) = 0 sehingga {b_j} bebas linear. 3) Sebaliknya, jika {b_j} basis, ekspansi e_i dalam {b_j} memberi matriks invers Q dengan PQ = I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Uji b₁ = (1, 0) dan b₂ = (1, 1) pada ℤ². Matriks P = [[1, 1], [0, 1]] memiliki det(P) = 1 ∈ ℤ^×, sehingga P⁻¹ = [[1, -1], [0, 1]] ∈ M₂(ℤ). Untuk sebarang (x, y) ∈ ℤ², koordinat dalam {b₁, b₂} diberikan oleh P⁻¹(x, y)^T = (x - y, y), yakni (x, y) = (x - y)b₁ + yb₂ (tunggal!). Sebaliknya, {(2, 1), (1, 1)} memiliki det([[2,1],[1,1]]) = 1 juga basis, sedangkan {(2, 0), (0, 1)} memiliki det = 2 ∉ ℤ^× = {±1}, gagal membangkitkan (1, 0). Latihan: Tentukan semua k ∈ ℤ agar {(1, 2), (k, 5)} menjadi basis ℤ² (jawaban: det = 5 - 2k = ±1 ⇒ k = 2 atau k = 3).</p>
<h4>Batas Cakupan</h4>
<p>Teori umum matriks adjoin dan kriteria determinan dijelaskan tuntas pada Bab 13D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 11A–11B; diterapkan langsung pada transformasi basis Bab 13D dan operasi unimodular Bab 17E. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap det(P) ≠ 0 sudah cukup untuk menjamin kolom-kolom P menjadi basis atas ℤ (syaratnya det(P) harus ±1, yaitu unit di ℤ!).</p>
</details>
<details>
<summary><h3>D. Ideal utama sebagai modul bebas berperingkat satu</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: ideal utama Ra ≤ R adalah R-modul bebas dengan basis {a} jika dan hanya jika a bukan pembagi nol di R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Ra ≅ R jika a elemen regular (bukan pembagi nol) dan menunjukkan kegagalan kebebasan jika a adalah pembagi nol.</p>
<h4>Poin bahasan</h4>
<p>• Peta R-linear f : R → Ra, r ↦ ra; • Pembuktian f injektif ⇔ Ann_R(a) = {0} ⇔ a bukan pembagi nol; • Contoh kegagalan pada Ra di ℤ/6ℤ dengan a = [2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Elemen a ∈ R disebut elemen regular (bukan pembagi nol) jika ar = 0_R ⇒ r = 0_R. Ideal utama yang dibangkitkan oleh a adalah Ra = {ra : r ∈ R}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tinjau peta R-linear surjektif φ_a : R → Ra, r ↦ ra. 2) Kernelnya adalah ker(φ_a) = {r ∈ R : ra = 0} = Ann_R(a). 3) Jika a bukan pembagi nol, ker(φ_a) = {0}, sehingga φ_a isomorfisme dan {a} adalah basis dari Ra. 4) Jika a pembagi nol tak-nol (ab = 0 dengan b ≠ 0), maka b · a = 0 menunjukkan {a} bergantung linear, dan |Ra| &lt; |R| bila R berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ, ideal 5ℤ memiliki pembangkit a = 5 bukan pembagi nol. Maka φ : ℤ → 5ℤ, k ↦ 5k adalah isomorfisme ℤ-modul dan {5} adalah basis 5ℤ. Sebaliknya, pada R = ℤ/6ℤ, ideal I = 2R = {[0], [2], [4]} dibangkitkan oleh a = [2]. Karena [3] · [2] = [0] dengan [3] ≠ [0], {a} tidak bebas linear atas ℤ/6ℤ! Bahkan I berorde 3, sedangkan setiap modul bebas (ℤ/6ℤ)^n berorde 6^n (1, 6, 36, …), sehingga I tidak mungkin bebas atas ℤ/6ℤ untuk basis apa pun. Latihan: Pada gelanggang ℤ/12ℤ, tentukan semua a ∈ ℤ/12ℤ sehingga ideal Ra menjadi (ℤ/12ℤ)-modul bebas (jawaban: untuk peringkat 1 dengan basis {a}, hanya unit a ∈ {1, 5, 7, 11} yang bukan pembagi nol dan menghasilkan Ra = R; sedangkan untuk a = 0, ideal Ra = {0} tetap modul bebas berperingkat 0 dengan basis ∅, bukan basis {0}, sementara pembagi nol tak-nol lainnya menghasilkan ideal tak-bebas).</p>
<h4>Batas Cakupan</h4>
<p>Ideal tak-utama pada daerah integral (seperti (2, 1 + √-5) di ℤ[√-5]) dapat bersifat bebas torsi namun tidak bebas (dibahas di Bab 14C).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2B, Bab 9D, dan Bab 11A; menjadi kontras utama pada Bab 14C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap ideal utama tak-nol Ra otomatis bebas berperingkat 1 tanpa memeriksa apakah a adalah pembagi nol.</p>
</details>
<details>
<summary><h3>E. Modul nol dan basis kosong atas gelanggang nol versus nonnol</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: modul nol {0} selalu bebas dengan basis himpunan kosong ∅, sedangkan pada gelanggang nol R = {0} setiap modul hanyalah {0} dan dapat 'dibangkitkan' oleh {0} yang bebas secara vakum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ∅ adalah basis modul nol {0} dan membedakan perlakuan gelanggang nol R = {0} dari gelanggang tak-nol R ≠ {0}.</p>
<h4>Poin bahasan</h4>
<p>• Konvensi jumlah kosong ∑_{b ∈ ∅} r_b b = 0_M; • Ketunggalan koefisien pada ∅ secara vakum (tak ada b ∈ ∅); • Anomali gelanggang nol R = {0} di mana 1_R = 0_R</p>
<h4>Definisi &amp; notasi</h4>
<p>Basis kosong B = ∅ memiliki rentang ⟨∅⟩ = {0_M}. Modul nol M = {0} adalah modul bebas dengan peringkat 0 (ketika R ≠ {0}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Berdasarkan konvensi jumlah kosong, ⟨∅⟩ = {0_M}, sehingga ∅ membangkitkan M = {0}. 2) Syarat kebebasan linear (∀k ≥ 1 elemen berbeda b₁, …, b_k ∈ ∅, …) terpenuhi secara vakum karena tidak ada himpunan bagian berhingga tak-kosong di ∅. 3) Sebaliknya, pada R ≠ {0}, {0_M} tidak bebas linear karena 1_R · 0_M = 0_M dengan 1_R ≠ 0_R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ (1 ≠ 0), modul nol M = {0} memiliki satu-satunya basis B = ∅, sebab jika kita masukkan 0 ∈ M ke dalam basis, relasi 1 · 0 = 0 dengan koefisien 1 ≠ 0 langsung melanggar kebebasan linear. Sebaliknya, jika R = {0} adalah gelanggang nol (1_R = 0_R), maka R¹ = {0} = R⁰, sehingga m = 0 dan m = 1 memberi modul isomorfik; inilah alasan gelanggang nol dikecualikan dari teorema invariansi peringkat (Bab 15A)! Latihan: Buktikan bahwa untuk R ≠ {0}, himpunan B yang memuat 0_M tidak pernah bisa menjadi himpunan bebas linear.</p>
<h4>Batas Cakupan</h4>
<p>Gelanggang nol R = {0} dikecualikan di Bab 15 demi ketunggalan peringkat.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11; memberi syarat batas penting bagi Teorema Invariansi Peringkat di Bab 15A. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §4; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap {0_M} adalah basis dari modul nol {0} (padahal basisnya adalah ∅, kecuali pada gelanggang degeneratif R = {0}).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Konstruksi modul bebas dan sifat universal</h2></summary>
<p><strong>Catatan:</strong> Batas: konstruksi umum modul bebas R^(S) pada sebarang himpunan indeks S, basis delta, sifat universal perluasan fungsi, dan pengangkatan melalui epimorfisme.</p>
<details>
<summary><h3>A. Jumlah langsung berindeks tak-berhingga R^(S)</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk sebarang himpunan indeks S, modul bebas R^(S) dibangun sebagai himpunan fungsi f : S → R yang bernilai tak-nol hanya pada berhingga banyak anggota S.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi R^(S) sebagai submodul dari ruang fungsi R^S yang berpenopang berhingga (finite support).</p>
<h4>Poin bahasan</h4>
<p>• Definisi penopang supp(f) = {s ∈ S : f(s) ≠ 0_R}; • Syarat |supp(f)| &lt; ∞ dan ketertutupan di bawah f + g serta rf; • Identifikasi ⨁_{s ∈ S} R dengan R^(S)</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan himpunan S, modul bebas atas S adalah R^(S) = {f : S → R : supp(f) berhingga}, di mana supp(f) = {s ∈ S : f(s) ≠ 0_R}, dengan operasi penjumlahan dan skalar titik demi titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Fungsi nol 0_S memiliki supp(0_S) = ∅ (berhingga), jadi 0_S ∈ R^(S). 2) Gunakan inklusi supp(f + g) ⊆ supp(f) ∪ supp(g) dan supp(rf) ⊆ supp(f). 3) Karena gabungan berhingga dua himpunan berhingga tetap berhingga, R^(S) adalah R-submodul dari Fun(S, R).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil S = ℕ dan R = ℤ. Fungsi f(n) = n untuk n ≤ 3 dan f(n) = 0 untuk n &gt; 3 memiliki supp(f) = {1, 2, 3} (berhingga), jadi f ∈ ℤ^(ℕ) (dapat ditulis (0, 1, 2, 3, 0, 0, …)). Sebaliknya, barisan konstan g(n) = 1 memiliki supp(g) = ℕ (tak-berhingga), sehingga g ∉ ℤ^(ℕ). Latihan: Untuk S = {1, 2, …, n}, tunjukkan bahwa syarat penopang berhingga otomatis terpenuhi sehingga R^({1,…,n}) = R^n.</p>
<h4>Batas Cakupan</h4>
<p>Mengonstruksi R^(S) tanpa mengasumsikan S berhingga.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 2D dan Bab 4D ke himpunan indeks sembarang S; langsung dipakai di Bab 12B–12E dan Bab 19A–19B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira R^(S) mengizinkan vektor dengan tak-hingga banyaknya entri tak-nol ketika S tak-berhingga.</p>
</details>
<details>
<summary><h3>B. Keluarga fungsi delta sebagai basis R^(S)</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan fungsi delta {e_s}_{s ∈ S}, dengan e_s(t) = 1_R jika t = s dan 0_R jika t ≠ s, membentuk R-basis sejati bagi R^(S).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keluarga delta {e_s : s ∈ S} membangkitkan R^(S) dan bebas linear melalui evaluasi titik demi titik fungsi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi fungsi indikator/delta Kronecker e_s : S → R; • Ekspansi tunggal f = ∑_{s ∈ supp(f)} f(s) e_s; • Uji bebas linear dengan mengevaluasi pada t = s_j</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap s ∈ S, fungsi delta e_s ∈ R^(S) didefinisikan oleh e_s(s) = 1_R dan e_s(t) = 0_R untuk t ≠ s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena setiap f ∈ R^(S) berpenopang berhingga F = supp(f), jumlah berhingga g = ∑_{s ∈ F} f(s) e_s terdefinisi baik; evaluasi di sembarang t ∈ S memberi g(t) = f(t), jadi {e_s} membangkitkan R^(S). 2) Jika ∑_{j=1}^k r_j e_{s_j} = 0 untuk s_j berbeda, evaluasi di t = s_i memberi r_i · 1_R = 0_R, yakni r_i = 0_R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ^(ℕ), polinomial dalam ℤ[x] dapat dipandang lewat identifikasi x^n ↔ e_n. Maka 5 - 3x² + 7x⁴ berkorespondensi dengan 5e₀ - 3e₂ + 7e₄ ∈ ℤ^(ℕ), yang hanya memiliki 3 koordinat tak-nol. Cek nilai pada n = 2: (5e₀ - 3e₂ + 7e₄)(2) = -3. Latihan: Buktikan bahwa himpunan {1, x, x², …} adalah R-basis dari gelanggang polinomial R[x] untuk sebarang gelanggang R ≠ {0}, sehingga R[x] ≅ R^(ℕ) sebagai R-modul.</p>
<h4>Batas Cakupan</h4>
<p>Pada gelanggang nol R = {0}, e_s = 0 sehingga kesetiaan basis tetap mengikuti konvensi R ≠ {0}.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 12A; menjadi tumpuan utama pembuktian sifat universal pada Bab 12C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan jumlah ∑_{s ∈ S} f(s) e_s tanpa membatasi indeks penjumlahan ke himpunan berhingga supp(f).</p>
</details>
<details>
<summary><h3>C. Sifat universal modul bebas: perluasan fungsi dari basis</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap fungsi himpunan φ : S → M ke dalam sebarang R-modul M meluas secara tunggal menjadi homomorfisme R-modul φ̃ : R^(S) → M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sifat universal modul bebas F = R^(S) dan memanfaatkannya untuk membangun peta R-linear hanya dari citra basisnya.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan inklusi ι : S → R^(S), s ↦ e_s; • Rumus perluasan tunggal φ̃(∑ r_s e_s) = ∑ r_s φ(s); • Bijeksi kanonik Hom_R(R^(S), M) ≅ Fun(S, M) (khususnya Hom_R(R^n, M) ≅ M^n)</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan himpunan S dan sebarang R-modul M, untuk setiap fungsi himpunan φ : S → M terdapat tepat satu homomorfisme R-modul φ̃ : R^(S) → M sehingga φ̃(e_s) = φ(s) untuk semua s ∈ S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Eksistensi: definisikan φ̃(f) = ∑_{s ∈ supp(f)} f(s) φ(s) (jumlah berhingga!). 2) Verifikasi φ̃ R-linear menggunakan penjumlahan koordinat dan asosiatif penjumlahan berhingga di M. 3) Ketunggalan: jika ψ : R^(S) → M juga memenuhi ψ(e_s) = φ(s), maka kelinearan memaksa ψ(∑ f(s)e_s) = ∑ f(s)ψ(e_s) = φ̃(f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk membangun peta ℤ-linear φ̃ : ℤ³ → ℤ/5ℤ yang mengirim e₁ ↦ [2], e₂ ↦ [4], e₃ ↦ [1], kita tidak perlu mengecek relasi apa pun karena {e₁, e₂, e₃} basis ℤ³! Sifat universal langsung menjamin φ̃(x, y, z) = [2x + 4y + z]_5 adalah homomorfisme ℤ-modul yang sah dan tunggal. Bandingkan dengan modul tak-bebas ℤ/6ℤ di mana memilih [1] ↦ [2] di ℤ/5ℤ gagal! Latihan: Buktikan isomorfisme ℤ-modul Hom_ℤ(ℤ^n, M) ≅ M^n melalui evaluasi f ↦ (f(e₁), …, f(e_n)).</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan bahwa syarat bebas berarti tidak ada relasi yang mengikat citra basis; kontras dengan modul berelasi di Bab 16D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 12B; menjadi alat pembuktian Bab 12D, Bab 12E, Bab 13A, dan Bab 16A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memakai sifat universal perluasan bebas pada himpunan pembangkit yang belum tentu bebas linear (misalnya {2, 3} pada ℤ).</p>
</details>
<details>
<summary><h3>D. Mengangkat peta linear melalui epimorfisme dari modul bebas</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap peta R-linear f : F → M dari modul bebas F dapat diangkat melewati sebarang epimorfisme p : N ↠ M menjadi f̃ : F → N dengan p ∘ f̃ = f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sifat pengangkatan (sifat projektif) bagi setiap modul bebas F = R^(S) dengan memilih prapeta unsur basis.</p>
<h4>Poin bahasan</h4>
<p>• Diagram pengangkatan f : F → M dan p : N ↠ M; • Pemilihan prapeta n_s ∈ p⁻¹({f(e_s)}) untuk setiap s ∈ S; • Verifikasi komposisi p ∘ f̃ = f melalui ketunggalan sifat universal</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika F modul bebas dengan basis {e_s}_{s ∈ S} dan p : N → M adalah homomorfisme R-modul surjektif, maka untuk setiap peta R-linear f : F → M terdapat peta R-linear f̃ : F → N sehingga p ∘ f̃ = f.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena p surjektif, untuk setiap s ∈ S himpunan p⁻¹({f(e_s)}) tak-kosong; pilih satu wakil n_s ∈ N sehingga p(n_s) = f(e_s). 2) Gunakan sifat universal (Bab 12C) untuk memperluas s ↦ n_s menjadi peta R-linear tunggal f̃ : F → N. 3) Pada setiap unsur basis, (p ∘ f̃)(e_s) = p(n_s) = f(e_s); karena kedua peta R-linear berimpit pada basis, p ∘ f̃ = f.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil F = ℤ², M = ℤ/6ℤ, N = ℤ/12ℤ dengan proyeksi kanonik p([x]_12) = [x]_6 (surjektif), dan f : ℤ² → ℤ/6ℤ dengan f(a, b) = [2a + 5b]_6. Pilih prapeta bagi f(e₁) = [2]_6, misal n₁ = [2]_12 (atau [8]_12), dan bagi f(e₂) = [5]_6, misal n₂ = [5]_12. Maka f̃(a, b) = [2a + 5b]_12 memenuhi p(f̃(a, b)) = [2a + 5b]_6 = f(a, b). Latihan: Tunjukkan bahwa pengangkatan f̃ umumnya TIDAK tunggal (tunjukkan pengangkatan lain dari contoh di atas memakai n₁ = [8]_12), dan berikan contoh kegagalan pengangkatan bila F diganti dengan ℤ/2ℤ (tidak bebas) dan p : ℤ/4ℤ ↠ ℤ/2ℤ dengan f = id_{ℤ/2ℤ}.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membuktikan sifat pengangkatan untuk modul bebas; definisi umum modul projektif sebagai suku langsung modul bebas diserahkan ke Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Penerapan langsung Bab 12C; memberikan pratinjau tanpa istilah kategori ke Buku 26. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §4; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengangkatan f̃ : F → N bersifat tunggal, atau mengira setiap modul M memiliki sifat pengangkatan seperti modul bebas.</p>
</details>
<details>
<summary><h3>E. Setiap modul adalah citra homomorfik modul bebas</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk sebarang R-modul M, memilih himpunan pembangkit S (paling tidak S = M) menghasilkan epimorfisme kanonik R^(S) ↠ M, sehingga M ≅ R^(S)/ker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan teorema representasi universal bahwa setiap R-modul adalah hasil bagi dari suatu modul bebas.</p>
<h4>Poin bahasan</h4>
<p>• Pemilihan himpunan pembangkit S ⊆ M (termasuk pilihan kanonik S = M); • Konstruksi epimorfisme kanonik π : R^(S) ↠ M melalui sifat universal; • Aplikasi Teorema Isomorfisme I: M ≅ R^(S)/ker(π)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap R-modul M dengan himpunan pembangkit S ⊆ M, perluasan R-linear dari peta inklusi S ↪ M menghasilkan epimorfisme π : R^(S) → M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil inklusi ι : S → M, s ↦ s. 2) Oleh Bab 12C, terdapat peta R-linear tunggal π : R^(S) → M dengan π(e_s) = s. 3) Karena S membangkitkan M, setiap m ∈ M berbentuk ∑ r_i s_i = π(∑ r_i e_{s_i}), jadi π surjektif. 4) Teorema Isomorfisme I (Bab 7E) memberi M ≅ R^(S)/ker(π).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/2ℤ ⊕ ℤ/3ℤ, pilih himpunan pembangkit S = {e₁, e₂} dengan e₁ = ([1], [0]) dan e₂ = ([0], [1]). Diperoleh epimorfisme π : ℤ² → M, (a, b) ↦ ([a]_2, [b]_3) dengan kernel 2ℤ ⊕ 3ℤ, sehingga M ≅ ℤ²/(2ℤ ⊕ 3ℤ). Bila dipilih pembangkit lebih hemat S' = {([1], [1])}, diperoleh π' : ℤ¹ → M dengan kernel 6ℤ, sehingga M ≅ ℤ/6ℤ. Latihan: Tuliskan epimorfisme kanonik dari modul bebas berperingkat 2 menuju ideal I = (x, y) ⊆ ℚ[x, y] dan identifikasi satu elemen tak-nol di kernelnya (jawaban: (-y, x) ∈ ker(π)).</p>
<h4>Batas Cakupan</h4>
<p>Mempersiapkan kerangka generator-dan-relasi di Bab 16–17 tanpa memerlukan himpunan pembangkit minimal.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8B, Bab 7E, dan Bab 12C; langsung menjadi titik tolak Bab 16A–16B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap S harus berupa himpunan pembangkit berhingga (padahal untuk modul tak-dibangun-berhingga seperti ℚ atas ℤ, cukup ambil S tak-berhingga, misalnya S = ℚ).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Matriks atas gelanggang dan peta antar modul bebas</h2></summary>
<p><strong>Catatan:</strong> Batas: representasi matriks f : R^n → R^m atas gelanggang komutatif R dengan konvensi vektor kolom, komposisi, kernel/citra tanpa pembagian medan, serta kriteria invers melalui determinan dan adjoin.</p>
<details>
<summary><h3>A. Kolom matriks sebagai citra vektor basis standar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap homomorfisme f : R^n → R^m berkorespodensi satu-satu dengan matriks A ∈ M_{m×n}(R) yang kolom ke-j-nya adalah vektor f(e_j).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi peta R-linear f : R^n → R^m menjadi matriks m × n atas R dan merekonstruksi rumus f(x) = Ax.</p>
<h4>Poin bahasan</h4>
<p>• Konvensi vektor kolom di R^n dan R^m; • Kolom ke-j matriks A sebagai f(e_j) = ∑_{i=1}^m a_{ij} e'_i; • Isomorfisme R-modul Hom_R(R^n, R^m) ≅ M_{m×n}(R)</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks representasi dari f : R^n → R^m terhadap basis standar adalah A = (a_{ij}) ∈ M_{m×n}(R) yang kolom ke-j-nya memenuhi f(e_j) = (a_{1j}, …, a_{mj})^T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung f(e₁), …, f(e_n) ∈ R^m. 2) Susun hasil tersebut secara vertikal sebagai kolom ke-1 hingga kolom ke-n matriks A berukuran m × n. 3) Untuk x = ∑ x_j e_j, gunakan kelinearan: f(x) = ∑ x_j f(e_j) = Ax.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau f : ℤ³ → ℤ² dengan f(x, y, z) = (2x - y + 4z, 3x + 5z). Hitung citra basis: f(1,0,0) = (2, 3)^T, f(0,1,0) = (-1, 0)^T, f(0,0,1) = (4, 5)^T. Matriksnya A = [[2, -1, 4], [3, 0, 5]] ∈ M_{2×3}(ℤ). Uji pada v = (1, 2, -1)^T: Av = [[2, -1, 4], [3, 0, 5]](1, 2, -1)^T = (2 - 2 - 4, 3 + 0 - 5)^T = (-4, -2)^T, sama dengan rumus langsung f(1, 2, -1). Latihan: Tuliskan matriks A ∈ M_{3×2}(ℤ/6ℤ) bagi peta f(x, y) = ([2x + y], [3x], [x - y]) dan hitung f([4], [5]) (kolom: ([2],[3],[1])^T dan ([1],[0],[5])^T; hasil: ([1],[0],[5])).</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan basis standar; perubahan basis umum mengikuti aturan matriks unimodular (Bab 11C &amp; 17E).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 11B dan Bab 12C; mendasari Bab 13B–13E dan Bab 17A. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis citra basis f(e_j) sebagai baris matriks alih-alih kolom (transpos yang keliru), sehingga perkalian Ax salah dimensi atau salah hasil.</p>
</details>
<details>
<summary><h3>B. Komposisi peta linear sebagai perkalian matriks atas R</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: jika f : R^n → R^m diwakili matriks A dan g : R^m → R^p diwakili matriks B, maka komposisi g ∘ f : R^n → R^p diwakili hasil kali matriks BA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kesesuaian matriks komposisi g ∘ f dengan perkalian matriks BA melalui evaluasi pada setiap vektor basis e_j.</p>
<h4>Poin bahasan</h4>
<p>• Evaluasi (g ∘ f)(e_j) = g(f(e_j)) = g(∑_i a_{ij} e'_i); • Ekspansi linear ke rumus (BA)_{kj} = ∑_i b_{ki} a_{ij}; • Urutan faktor BA saat f diterapkan lebih dahulu dari g</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f : R^n → R^m (matriks A ∈ M_{m×n}(R)) dan g : R^m → R^p (matriks B ∈ M_{p×m}(R)), matriks dari komposisi g ∘ f adalah BA ∈ M_{p×n}(R).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung f(e_j) = ∑_{i=1}^m a_{ij} e'_i. 2) Terapkan kelinearan g: (g ∘ f)(e_j) = ∑_{i=1}^m a_{ij} g(e'_i) = ∑_{i=1}^m a_{ij} (∑_{k=1}^p b_{ki} e''_k). 3) Tukar urutan penjumlahan berhingga menjadi ∑_{k=1}^p (∑_{i=1}^m b_{ki} a_{ij}) e''_k, sehingga entri (k, j) tepat (BA)_{kj}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil f : ℤ² → ℤ³ dengan A = [[1, 2], [0, -1], [3, 1]] dan g : ℤ³ → ℤ² dengan B = [[2, 1, 0], [-1, 4, 1]]. Perkalian BA = [[2(1)+1(0)+0(3), 2(2)+1(-1)+0(1)], [-1(1)+4(0)+1(3), -1(2)+4(-1)+1(1)]] = [[2, 3], [2, -5]]. Uji pada v = (1, 1)^T: f(v) = (3, -1, 4)^T, g(3, -1, 4) = (6 - 1, -3 - 4 + 4)^T = (5, -3)^T, dan (BA)v = (2 + 3, 2 - 5)^T = (5, -3)^T. Latihan: Tentukan matriks g ∘ f jika f(x) = (2x, 3x) dan g(u, v) = u + 4v atas ℤ/7ℤ (jawaban: [14]_7 = [0]_7, matriks [0] berukuran 1 × 1!).</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku bila basis kodomain f sama dengan basis domain g.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 5C dan Bab 13A; dipakai pada kriteria invers Bab 13D dan ekuivalensi presentasi Bab 17E. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab III §2.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan matriks dalam urutan AB alih-alih BA untuk komposisi g ∘ f.</p>
</details>
<details>
<summary><h3>C. Kernel dan citra matriks atas gelanggang tanpa pembagian</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: atas gelanggang umum R, menyelesaikan Av = 0 dan mendeskripsikan im(A) hanya boleh memakai operasi penjumlahan, pengurangan, serta perkalian ring (tanpa membagi dengan entri non-unit).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan ker(A) dan im(A) untuk matriks A ∈ M_{m×n}(R) dengan menghindari eliminasi pembagian medan yang tidak sah.</p>
<h4>Poin bahasan</h4>
<p>• Identifikasi im(A) sebagai rentang kolom-kolom matriks A; • Penyelesaian Av = 0 di atas R (memperhatikan pembagi nol dan faktor persekutuan); • Kegagalan reduksi eselon baris baku bila pivot bukan unit di R</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ M_{m×n}(R) dipandang sebagai peta R^n → R^m, im(A) adalah submodul R^m yang dibangkitkan oleh n kolom A, sedangkan ker(A) = {v ∈ R^n : Av = 0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca im(A) langsung sebagai ⟨kolom₁(A), …, kolom_n(A)⟩_R. 2) Untuk mencari ker(A), tuliskan sistem persamaan linear atas R. 3) Gunakan hanya operasi baris/kolom unimodular (pertukaran, pengalian dengan unit u ∈ R^×, dan penambahan kelipatan r · baris_i ke baris_j); jangan membagi persamaan dengan r ∉ R^×.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atas R = ℤ, tinjau A = [[2, 4], [3, 6]]. Citra im(A) = ℤ(2, 3)^T + ℤ(4, 6)^T = ℤ(2, 3)^T. Untuk ker(A): 2x + 4y = 0 dan 3x + 6y = 0. Dari 2(x + 2y) = 0 di daerah integral ℤ, kita boleh mencoret faktor 2 karena ℤ tanpa pembagi nol, memberi x = -2y, jadi ker(A) = ℤ(-2, 1)^T. Bandingkan dengan R = ℤ/6ℤ untuk matriks yang sama: 2x + 4y ≡ 0 (mod 6) dan 3x + 6y ≡ 3x ≡ 0 (mod 6) memberi x ∈ {0, 2, 4} sedangkan y bisa [0] atau [3] (misal (0, 3) ∈ ker(A) walaupun 2(0)+4(3)=12≡0 dan 3(0)+6(3)=18≡0!), jauh lebih besar dari kelipatan (-2, 1)! Latihan: Hitung ker(A) atas ℤ untuk A = [[4, 6]] (jawaban: ℤ(3, -2)^T).</p>
<h4>Batas Cakupan</h4>
<p>Reduksi diagonal penuh (bentuk normal Smith) hanya dijamin atas PID, bukan gelanggang komutatif umum.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3D, Bab 6A–6B, dan Bab 13A; menjadi dasar Bab 17A–17B. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.4.</p>
<h4>Kesalahan umum</h4>
<p>Membagi baris matriks atas ℤ dengan 2 atau atas ℤ/6ℤ dengan 2 saat mencari solusi Av = 0, yang menghilangkan atau mengubah solusi secara ilegal.</p>
</details>
<details>
<summary><h3>D. Kriteria keinvertibelan matriks melalui determinan dan adjoin</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: matriks bujur sangkar A ∈ M_n(R) dapat dibalik atas R jika dan hanya jika det(A) adalah unit di R (det(A) ∈ R^×), dengan rumus invers A⁻¹ = (det A)⁻¹ adj(A).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan A ∈ GL_n(R) ⇔ det(A) ∈ R^× menggunakan identitas matriks adjoin klasik A · adj(A) = (det A) I_n.</p>
<h4>Poin bahasan</h4>
<p>• Identitas universal A · adj(A) = adj(A) · A = (det A) I_n atas sebarang gelanggang komutatif R; • Multiplikativitas determinan det(AB) = det(A) det(B); • Konstruksi eksplisit A⁻¹ saat det(A) ∈ R^×</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A ∈ M_n(R) disebut dapat dibalik atas R (unimodular) jika terdapat B ∈ M_n(R) sehingga AB = BA = I_n. Himpunan semua matriks tersebut ditulis GL_n(R).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) (⇒) Jika AB = I_n, ambil determinan: det(A) det(B) = det(I_n) = 1_R, sehingga det(A) ∈ R^×. 2) (⇐) Jika u = det(A) ∈ R^×, kalikan identitas A · adj(A) = u I_n dengan u⁻¹ ∈ R guna mendapat B = u⁻¹ adj(A) ∈ M_n(R) yang memenuhi AB = BA = I_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atas R = ℤ, matriks A = [[3, 5], [1, 2]] memiliki det(A) = 3(2) - 5(1) = 1 ∈ ℤ^× = {±1}. Adjoinnya adj(A) = [[2, -5], [-1, 3]], sehingga A⁻¹ = [[2, -5], [-1, 3]] ∈ M₂(ℤ). Sebaliknya, C = [[2, 1], [0, 3]] memiliki det(C) = 6 ∉ ℤ^×, sehingga C tidak dapat dibalik atas ℤ (inversnya di M₂(ℚ) memuat pecahan 1/2, 1/3, 1/6). Namun atas R = ℤ/5ℤ, det(C) = [6]_5 = [1]_5 ∈ (ℤ/5ℤ)^×, sehingga C dapat dibalik atas ℤ/5ℤ dengan C⁻¹ = [[3, 4], [0, 2]]! Latihan: Tentukan syarat agar [[a, b], [c, d]] ∈ GL₂(ℤ[x]) (jawaban: di ℤ[x] unitnya hanya ±1, jadi ad - bc = ±1).</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk matriks bujur sangkar atas gelanggang komutatif bersatuan R.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 11C dan Bab 13B; dipakai untuk operasi baris-kolom pada Bab 17E. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis 'matriks A dapat dibalik jika det(A) ≠ 0' tanpa memperhatikan bahwa syaratnya adalah det(A) ∈ R^× (unit), bukan sekadar tak-nol.</p>
</details>
<details>
<summary><h3>E. Matriks injektif berkolom bebas linear yang gagal surjektif</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: berbeda dari peta linear antar ruang vektor berdimensi sama, peta f : R^n → R^n dapat bersifat injektif (kolom bebas linear) namun gagal surjektif jika det(A) bukan unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan pada diag(2, 1) : ℤ² → ℤ² bahwa kolom-kolom bebas linear dan pemetaan injektif, tetapi citranya adalah submodul sejati dari ℤ².</p>
<h4>Poin bahasan</h4>
<p>• Analisis matriks A = diag(2, 1) atas ℤ; • Pembuktian ker(A) = {(0, 0)} (injektif); • Pembuktian im(A) = 2ℤ ⊕ ℤ ⊊ ℤ² sehingga gagal surjektif dan gagal membentuk basis</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A ∈ M_n(R) mendefinisikan peta injektif R^n → R^n jika dan hanya jika ker(A) = {0}, tetapi menjadi isomorfisme (surjektif dan injektif) hanya bila det(A) ∈ R^×.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji ker(A): untuk diag(2, 1)(x, y)^T = (2x, y)^T = (0, 0)^T, atas daerah integral ℤ didapat x = 0, y = 0, jadi f injektif. 2) Cek citra: im(f) = {(2x, y) : x, y ∈ ℤ} = 2ℤ ⊕ ℤ. 3) Tunjukkan (1, 0) ∉ im(f), sehingga f tidak surjektif dan {(2, 0), (0, 1)} bukan basis ℤ².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peta f : ℤ² → ℤ² dengan matriks A = [[2, 0], [0, 1]] memenuhi det(A) = 2 ≠ 0, sehingga ker(f) = {0} (injektif) dan kolom-kolom (2, 0)^T, (0, 1)^T bebas linear atas ℤ. Namun f tidak surjektif karena (1, 0)^T tidak memiliki prapeta bulat (2x = 1 tak punya solusi di ℤ). Akibatnya ℤ²/im(f) ≅ ℤ/2ℤ ≠ {0}. Latihan: Berikan contoh matriks 2 × 2 atas ℝ[x] yang injektif sebagai peta ℝ[x]² → ℝ[x]² namun bukan isomorfisme, lalu hitung hasil bagi ℝ[x]²/im(A) (misal diag(x, 1), hasil bagi ≅ ℝ[x]/(x) ≅ ℝ).</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan kegagalan prinsip 'injektif pada dimensi sama ⇒ bijektif' untuk gelanggang non-medan (meski peta surjektif R^n ↠ R^n atas gelanggang komutatif tetap otomatis injektif menurut Teorema Vasconcelos).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13; mengontraskan Bab 6C dan Bab 13D serta menyiapkan Bab 14A. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan teorema kesetaraan injektif, surjektif, dan bijektif untuk peta linear R^n → R^n ketika R bukan medan.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Kegagalan intuisi ruang vektor atas gelanggang umum</h2></summary>
<p><strong>Catatan:</strong> Batas: lima jebakan utama saat memindahkan intuisi aljabar linear ruang vektor ke modul atas gelanggang: pembatalan koefisien non-unit, torsi vs basis, submodul dari modul bebas, bebas torsi vs bebas, dan pergantian skalar.</p>
<details>
<summary><h3>A. Relasi nontrivial dan larangan pembatalan koefisien</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kebebasan linear menuntut tidak adanya relasi berhingga tak-trivial ∑ r_i m_i = 0_M, dan ketika r_k ≠ 0 bukan unit, kita tidak bisa menyatakan m_k sebagai kombinasi elemen lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kebebasan linear atas R tanpa membagi koefisien non-unit dan menunjukkan mengapa himpunan bergantung linear belum tentu memiliki satu elemen yang berada dalam rentang sisanya.</p>
<h4>Poin bahasan</h4>
<p>• Uji kebebasan linear ∑ r_i m_i = 0 ⇒ ∀i, r_i = 0; • Contoh {2, 3} di ℤ: relasi 3(2) + (-2)(3) = 0 tetapi 2 ∉ 3ℤ dan 3 ∉ 2ℤ; • Kegagalan hukum pembatalan bila skalar pembagi nol atau bukan unit</p>
<h4>Definisi &amp; notasi</h4>
<p>Keluarga unsur {m_i}_{i ∈ I} di dalam M disebut bergantung linear atas R jika terdapat himpunan bagian berhingga {m_1, …, m_k} dan skalar r_1, …, r_k ∈ R yang tidak semuanya nol sehingga ∑_{j=1}^k r_j m_j = 0_M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari koefisien r_j ∈ R tak-semuanya-nol sehingga ∑ r_j m_j = 0_M. 2) Jangan menyimpulkan 'oleh karena itu m_1 ∈ ⟨m_2, …, m_k⟩' kecuali r_1 ∈ R^× (unit di R). 3) Sebaliknya, pada modul bertorsi bahkan himpunan satu unsur {m} bisa bergantung linear jika Ann_R(m) ≠ {0}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ-modul ℤ, himpunan {2, 3} bergantung linear karena 3 · 2 + (-2) · 3 = 0 dengan (3, -2) ≠ (0, 0). Namun 2 tidak dapat ditulis sebagai k · 3 untuk k ∈ ℤ, dan 3 tidak dapat ditulis sebagai k · 2 untuk k ∈ ℤ! Mengapa? Karena koefisien 3 dan -2 bukan unit di ℤ (±1), sehingga kita tidak boleh membagi persamaan 3 · 2 - 2 · 3 = 0 oleh 3 maupun 2. Latihan: Buktikan bahwa pada ℤ/6ℤ sebagai ℤ/6ℤ-modul, himpunan {[2]} bergantung linear meskipun hanya terdiri atas satu unsur tak-nol (saksi: [3] · [2] = [0] dengan [3] ≠ [0]).</p>
<h4>Batas Cakupan</h4>
<p>Membatasi kesetaraan bergantung linear dengan 'ada anggota yang menjadi kombinasi yang lain' hanya untuk medan.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 8D dan Bab 11A dengan ruang vektor (Bab 2C). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis 'm₁, m₂ bergantung linear jika dan hanya jika salah satunya kelipatan skalar yang lain' di atas gelanggang R bukan medan.</p>
</details>
<details>
<summary><h3>B. Torsi menghalangi kebebasan modul atas daerah integral</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap modul bebas atas daerah integral R harus bebas torsi; akibatnya modul bertorsi tak-nol mana pun (seperti ℤ/nℤ atau ℚ/ℤ) mustahil menjadi modul bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap modul bebas atas daerah integral bersifat bebas torsi dengan membandingkan koordinat basis.</p>
<h4>Poin bahasan</h4>
<p>• Ekspansi m = ∑ c_i b_i dalam basis B; • Bukti rm = 0 ⇒ ∑ (r c_i) b_i = 0 ⇒ ∀i, r c_i = 0; • Penolakan kebebasan modul yang mengandung unsur torsi tak-nol</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika R adalah daerah integral dan F adalah R-modul bebas dengan basis B, maka Tor(F) = {0_F}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil m ∈ F \ {0_F} dan r ∈ R \ {0_R}. 2) Tulis m = ∑_{i=1}^k c_i b_i dengan b_i ∈ B berbeda dan sekurangnya satu c_j ≠ 0_R. 3) Maka rm = ∑_{i=1}^k (r c_i) b_i; karena B bebas linear dan r c_j ≠ 0_R (R daerah integral!), didapat rm ≠ 0_F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = ℤ ⊕ ℤ/5ℤ atas ℤ bukan modul bebas karena mengandung unsur tak-nol m = (0, [1]_5) yang memenuhi 5 · m = (0, [0]_5) = 0_M dengan 5 ≠ 0. Andaikan M bebas atas ℤ, menurut teorema di atas seharusnya Tor(M) = {0}. Contoh lain: R/I untuk ideal tak-nol sejati 0 ≠ I ⊊ R atas daerah integral R tidak pernah menjadi R-modul bebas karena setiap a ∈ I \ {0} membunuh seluruh R/I. Latihan: Buktikan bahwa jika R = ℤ/6ℤ (bukan daerah integral), modul bebas F = (ℤ/6ℤ)¹ tetap memiliki unsur m = [2] yang memenuhi [3]m = [0] (mengapa tidak melanggar teorema? Karena R bukan daerah integral).</p>
<h4>Batas Cakupan</h4>
<p>Syarat R daerah integral wajib ada; atas gelanggang berpembagi nol, modul bebas sendiri memiliki unsur yang dibunuh pembagi nol.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10C dan Bab 11A; mempersempit kelas kandidat modul bebas pada Bab 14C–14D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap modul seperti ℤ ⊕ ℤ/2ℤ memiliki basis karena memiliki bagian bebas ℤ.</p>
</details>
<details>
<summary><h3>C. Submodul dari modul bebas belum tentu bebas</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: meskipun submodul dari modul bebas atas daerah integral selalu bebas torsi, submodul tersebut tidak selalu bebas apabila gelanggangnya bukan PID.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap submodul dari modul bebas atas daerah integral tetap bebas torsi, serta memberi contoh ideal tak-utama di ℝ[x, y] yang merupakan submodul tak-bebas dari modul bebas berperingkat 1.</p>
<h4>Poin bahasan</h4>
<p>• Pewarisan sifat bebas torsi ke semua submodul N ≤ M; • Ideal I = (x, y) ≤ ℝ[x, y] sebagai submodul dari modul bebas ℝ[x, y]; • Bukti I tidak bebas atas ℝ[x, y] menggunakan relasi x · y - y · x = 0</p>
<h4>Definisi &amp; notasi</h4>
<p>Atas daerah integral R, jika M bebas torsi dan N ≤ M, maka N bebas torsi. Namun N belum tentu modul bebas bila R bukan PID.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk bebas torsi: jika n ∈ N dan r ∈ R memenuhi rn = 0_N = 0_M, maka sebagai anggota M berlaku r = 0 atau n = 0. 2) Untuk menolak kebebasan I = (x, y) di ℝ[x, y]: andai I bebas; setiap dua unsur a, b ∈ I memenuhi relasi nontrivial b·a + (-a)·b = 0 sehingga peringkat I paling banyak 1. 3) Bila I bebas berperingkat 1 dengan basis {g}, maka I = (g), tetapi fpb(x, y) = 1 memaksa g ∈ ℝ^× dan 1 ∈ (x, y), kontradiksi!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℝ[x, y], R sendiri adalah R-modul bebas berperingkat 1 (basis {1}). Ideal I = (x, y) = {xp + yq : p, q ∈ ℝ[x, y]} adalah R-submodul dari R. Jelas I bebas torsi (karena R daerah integral). Namun I tidak bebas: jika berperingkat ≥ 2, dua elemen basis f, g ∈ I melanggar kebebasan karena g · f + (-f) · g = 0 dengan g, -f ≠ 0; jika berperingkat 1, I = (d) memaksa d | x dan d | y ⇒ d konstan tak-nol ⇒ 1 ∈ I, padahal semua polinomial di (x, y) berkonstanta 0. Latihan: Lakukan argumen yang persis sama untuk menunjukkan ideal I = (2, x) ⊆ ℤ[x] bukan ℤ[x]-modul bebas (petunjuk: 2 dan x tidak memiliki pembagi persekutuan tak-unit di ℤ[x]).</p>
<h4>Batas Cakupan</h4>
<p>Sifat bahwa setiap submodul dari modul bebas atas PID adalah bebas (Teorema Struktur PID) berada di luar cakupan modul atas gelanggang komutatif umum.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 14B dan Bab 11D; kontras tajam dengan ruang vektor (di mana setiap subruang punya basis). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap submodul dari modul bebas selalu bebas seperti halnya subgrup dari grup abelian bebas (yang berlaku khusus karena ℤ adalah PID).</p>
</details>
<details>
<summary><h3>D. Bebas torsi tidak berarti modul bebas</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: sifat bebas torsi (Tor(M) = {0}) adalah syarat perlu untuk kebebasan atas daerah integral, namun bukan syarat cukup—seperti ditunjukkan oleh ℚ sebagai ℤ-modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa ℚ bukan ℤ-modul bebas meskipun Tor(ℚ) = {0}, dengan menunjukkan setiap dua unsur rasional tak-nol bergantung linear atas ℤ.</p>
<h4>Poin bahasan</h4>
<p>• Kegagalan kebebasan linear bagi sembarang dua rasional a/b dan c/d; • Kegagalan satu unsur membangkitkan ℚ (Bab 10D); • Kesimpulan: ℚ tidak memiliki ℤ-basis sama sekali</p>
<h4>Definisi &amp; notasi</h4>
<p>Atas daerah integral R, implikasi 'M bebas ⇒ M bebas torsi' berlaku mutlak, tetapi kebalikannya 'M bebas torsi ⇒ M bebas' gagal secara umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Andaikan ℚ memiliki ℤ-basis B. 2) Untuk sembarang dua elemen tak-nol p₁/q₁, p₂/q₂ ∈ ℚ, perhatikan (q₁ p₂)(p₁/q₁) + (-p₁ q₂)(p₂/q₂) = 0 dengan koefisien bulat tak-nol, sehingga |B| ≤ 1. 3) Karena ℚ ≠ {0}, maka |B| = 1, yakni ℚ = ℤ · (a/b) siklik; ini mustahil karena (a/b)/2 ∉ ℤ · (a/b) (atau memakai Bab 10D).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil dua elemen rasional 2/3 dan 5/7 di ℚ. Atas ℤ, keduanya bergantung linear karena 15(2/3) - 14(5/7) = 10 - 10 = 0 dengan (15, -14) ≠ (0, 0). Jadi himpunan bebas linear di ℚ atas ℤ paling banyak memuat 1 elemen. Namun satu elemen m = a/b hanya membangkitkan {ka/b : k ∈ ℤ}, yang melewatkan a/(2b) ∈ ℚ! Jadi ℚ tidak memiliki ℤ-basis mana pun walau Tor(ℚ) = {0}. Latihan: Buktikan bahwa R-modul ℚ[x] atau submodul ℤ[1/p] ⊆ ℚ (untuk p prima) juga bebas torsi tetapi tidak bebas atas ℤ.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi syarat cukup kebebasan tanpa memakai struktur PID penuh.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 10D dan Bab 14B; dibandingkan langsung dengan rank_ℚ(ℚ) = 1 pada Bab 15E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan modul bebas torsi pasti bebas tanpa memeriksa apakah modul itu dibangun berhingga dan apakah R adalah PID.</p>
</details>
<details>
<summary><h3>E. Perubahan kebebasan linear saat gelanggang skalar diganti</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kebebasan linear dan keberadaan basis bergantung mutlak pada gelanggang skalar R; himpunan {1, i} adalah basis ℂ atas ℝ tetapi bergantung linear atas ℂ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana memperbesar gelanggang skalar dapat menghancurkan kebebasan linear sedangkan memperkecil gelanggang dapat menghancurkan sifat membangkitkan.</p>
<h4>Poin bahasan</h4>
<p>• {1, i} bebas linear dan basis ℂ atas ℝ; • Relasi i · 1 + (-1) · i = 0 menunjukkan {1, i} bergantung linear atas ℂ; • Efek perubahan skalar pada dimensi/peringkat</p>
<h4>Definisi &amp; notasi</h4>
<p>Kebebasan linear himpunan S ⊆ M selalu relatif terhadap gelanggang skalar R (disebut R-bebas linear).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji kombinasi ∑ c_k s_k = 0 dengan koefisien dibatasi c_k ∈ R₁ (misal ℝ). 2) Ulangi uji dengan koefisien diperluas ke R₂ ⊇ R₁ (misal ℂ). 3) Tunjukkan bahwa jika S R₂-bebas linear maka ia otomatis R₁-bebas linear, namun kebalikannya gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau M = ℂ dan S = {1, i}. Sebagai ℝ-modul: jika a·1 + b·i = 0 dengan a, b ∈ ℝ, maka bagian nyata dan imajiner memaksa a = 0 dan b = 0; ditambah setiap x + iy ∈ ℂ jelas kombinasi ℝ-linear dari {1, i}, maka {1, i} adalah ℝ-basis bagi ℂ. Namun sebagai ℂ-modul, S = {1, i} BUKAN basis karena i·(1) + (-1)·(i) = 0 dengan koefisien (i, -1) ≠ (0, 0) di ℂ²! Atas ℂ, basisnya cukup {1}. Latihan: Untuk himpunan {1, √2} ⊆ ℝ, tentukan apakah ia bebas linear atas ℚ, dan apakah ia bebas linear atas ℝ (jawaban: ya atas ℚ karena √2 irasional; tidak atas ℝ karena √2 · 1 - 1 · √2 = 0).</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan umum dua gelanggang skalar (khususnya k dan k[x]) diperdalam pada Bab 15E dan Bab 18E.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14; melengkapi Bab 3B dan Bab 6E tentang sensitivitas terhadap R, serta menyiapkan Bab 15E. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut himpunan 'bebas linear' atau 'basis' tanpa menyebutkan gelanggang skalarnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Invariansi basis dan peringkat modul bebas berhingga</h2></summary>
<p><strong>Catatan:</strong> Batas: pembuktian sifat Invariant Basis Number (IBN) untuk gelanggang komutatif R ≠ {0} yang memiliki ideal maksimal 𝔪, definisi peringkat (rank_R), aditivitas, dan sensitivitas skalar. Eksistensi ideal maksimal untuk sebarang gelanggang nonnol (Lema Zorn) diacu dari Buku 18 sebagai hipotesis yang tersedia.</p>
<details>
<summary><h3>A. Membandingkan dua basis berhingga melalui ideal maksimal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: jika R ≠ {0} memiliki ideal maksimal 𝔪, maka R^m ≅ R^n memaksa m = n dengan mereduksi hasil bagi modulo 𝔪R^m menjadi ruang vektor atas medan R/𝔪.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan R^m ≅ R^n ⇒ m = n dengan menginduksi isomorfisme ruang vektor (R/𝔪)^m ≅ (R/𝔪)^n melalui ideal maksimal 𝔪 yang tersedia.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan ideal maksimal 𝔪 ⊊ R ke submodul 𝔪R^m ≤ R^m; • Identifikasi R^m / 𝔪R^m ≅ (R/𝔪)^m sebagai ruang vektor atas medan k = R/𝔪; • Transportasi 𝔪R^m tepat ke 𝔪R^n oleh sebarang isomorfisme φ : R^m → R^n</p>
<h4>Definisi &amp; notasi</h4>
<p>Gelanggang R memenuhi Sifat Basis Invarian (IBN) jika untuk semua m, n ≥ 0, R^m ≅ R^n sebagai R-modul memaksa m = n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Diberikan ideal maksimal 𝔪 ⊊ R (tersedia oleh hipotesis; k = R/𝔪 adalah medan menurut Buku 18). 2) Jika φ : R^m → R^n isomorfisme R-modul, maka φ(𝔪R^m) = 𝔪φ(R^m) = 𝔪R^n dan φ⁻¹(𝔪R^n) = 𝔪R^m. 3) Oleh karena itu φ menginduksi isomorfisme (R/𝔪)-ruang vektor R^m/𝔪R^m ≅ R^n/𝔪R^n. 4) Karena R^m/𝔪R^m ≅ k^m berdimensi m dan R^n/𝔪R^n ≅ k^n berdimensi n atas medan k, invariansi dimensi ruang vektor (Buku 09) memaksa m = n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R = ℤ, pilih ideal maksimal 𝔪 = 2ℤ sehingga k = ℤ/2ℤ = 𝔽₂. Andaikan ℤ² ≅ ℤ³; maka ℤ²/2ℤ² ≅ ℤ³/2ℤ³, yaitu 𝔽₂² ≅ 𝔽₂³. Menghitung kardinalitas memberi 2² = 4 ≠ 2³ = 8 (kontradiksi!). Untuk R = ℤ[x], pilih ideal maksimal 𝔪 = (2, x) sehingga R/𝔪 ≅ 𝔽₂, memberi (ℤ[x])^m ≅ (ℤ[x])^n ⇒ 𝔽₂^m ≅ 𝔽₂^n ⇒ m = n. Latihan: Gunakan ideal maksimal 𝔪 = (x - 1) ⊆ ℝ[x] untuk menunjukkan ℝ[x]⁴ ≇ ℝ[x]⁵ (hasil bagi berdimensi 4 dan 5 atas ℝ).</p>
<h4>Batas Cakupan</h4>
<p>Memakai satu ideal maksimal 𝔪 yang tersedia sebagai data hipotesis (tidak membuktikan Lema Zorn); tidak berlaku bagi gelanggang nol R = {0} maupun gelanggang tak-komutatif tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5D, Bab 7E, Bab 10B, dan Bab 11E; menjadi fondasi definisi peringkat pada Bab 15B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Lang, Algebra Ed. 3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membuktikan R^m ≅ R^n ⇒ m = n dengan membandingkan determinan matriks padahal determinan hanya terdefinisi untuk matriks bujur sangkar, atau lupa mengecualikan R = {0}.</p>
</details>
<details>
<summary><h3>B. Definisi peringkat modul bebas berhingga</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setelah invariansi jumlah unsur basis terbukti pada Bab 15A, bilangan m pada F ≅ R^m menjadi invarian yang terdefinisi baik dan disebut peringkat (rank_R(F)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan peringkat modul bebas berhingga atas R ≠ {0} dan membuktikan kesamaan peringkat untuk setiap pasangan basis berhingga dari F.</p>
<h4>Poin bahasan</h4>
<p>• Syarat ketakbergantungan pilihan basis dari Bab 15A; • Definisi rank_R(F) = |B| untuk sebarang R-basis B dari F; • Invariansi peringkat di bawah isomorfisme modul bebas</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk modul bebas dibangun berhingga F ≠ {0} atas gelanggang komutatif R ≠ {0} (dengan ideal maksimal tersedia), peringkat F atas R, ditulis rank_R(F), adalah banyaknya unsur pada sebarang R-basis dari F (dan rank_R({0}) = 0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tunjukkan F memiliki basis berhingga B₁ dengan |B₁| = m, sehingga F ≅ R^m. 2) Jika B₂ basis lain berhingga dengan |B₂| = n, maka R^m ≅ F ≅ R^n memaksa m = n (Bab 15A). 3) Jika B₂ tak-berhingga, ia tidak mungkin ada karena m unsur B₁ hanya menyentuh berhingga banyak koordinat dalam B₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = ℤ/2ℤ × ℤ/3ℤ adalah modul siklik ≅ ℤ/6ℤ atas ℤ, namun tidak memiliki peringkat bebas karena bukan modul bebas atas ℤ. Sebaliknya, modul F = {(x, y, z) ∈ ℤ³ : x + y + z = 0} adalah ℤ-modul bebas karena memiliki basis {(1, -1, 0), (0, 1, -1)}: cek (x, y, -x-y) = x(1, -1, 0) + (x + y)(0, 1, -1) secara tunggal! Jadi rank_ℤ(F) = 2. Latihan: Tentukan rank_ℝ(ℝ[x]/(x³ - 1)) (jawaban: 3, karena {1, [x], [x²]} adalah ℝ-basis).</p>
<h4>Batas Cakupan</h4>
<p>Peringkat di sini khusus untuk modul bebas; definisi peringkat atas daerah integral via lokalisasi ke medan pecahan (dim_K(K ⊗_R M)) dibahas di Buku 25–26.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 15A dan Bab 11C; diterapkan pada aditivitas jumlah langsung di Bab 15C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Menulis 'rank(M)' untuk modul tak-bebas seperti ℤ/6ℤ atas ℤ tanpa mendefinisikan arti peringkat non-bebas.</p>
</details>
<details>
<summary><h3>C. Aditivitas peringkat pada jumlah langsung modul bebas</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: jika F bebas dengan basis B₁ berukuran m dan G bebas dengan basis B₂ berukuran n, maka F ⊕ G bebas dengan peringkat m + n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan rank_R(F ⊕ G) = rank_R(F) + rank_R(G) dengan menggabungkan basis terbenam dari F dan G.</p>
<h4>Poin bahasan</h4>
<p>• Konstruksi basis gabungan B = ι₁(B₁) ∪ ι₂(B₂) di F ⊕ G; • Verifikasi |B| = m + n dan ekspansi tunggal (f, g) = ∑ a_i (b_i, 0) + ∑ c_j (0, d_j); • Perluasan induktif ke jumlah langsung k modul bebas</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua modul bebas berperingkat berhingga F, G atas R ≠ {0}, jumlah langsungnya F ⊕ G adalah modul bebas dengan rank_R(F ⊕ G) = rank_R(F) + rank_R(G).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Misalkan B₁ = {u₁, …, u_m} basis F dan B₂ = {v₁, …, v_n} basis G. 2) Definisikan B = {(u₁, 0), …, (u_m, 0), (0, v₁), …, (0, v_n)} ⊆ F ⊕ G. 3) Untuk sebarang (f, g) ∈ F ⊕ G, ekspansi tunggal f dalam B₁ dan g dalam B₂ memberi ekspansi tunggal (f, g) dalam B. 4) Jadi B basis berukuran m + n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil F = ℤ² dengan basis {(1, 0), (0, 1)} (rank 2) dan G = 3ℤ dengan basis {3} (rank 1). Maka F ⊕ G memiliki ℤ-basis {((1, 0), 0), ((0, 1), 0), ((0, 0), 3)} yang terdiri atas 3 unsur, sehingga rank_ℤ(ℤ² ⊕ 3ℤ) = 2 + 1 = 3. Sebaliknya, pada ℤ ⊕ ℤ/2ℤ, meskipun rank_ℤ(ℤ) = 1, jumlah langsungnya tidak bebas sehingga tidak berlaku rumus rank bebas. Latihan: Jika F ⊕ G ≅ R⁵ dan F ≅ R², berapa rank_R(G) jika diketahui G bebas? (jawaban: 5 - 2 = 3).</p>
<h4>Batas Cakupan</h4>
<p>Membutuhkan kedua suku F dan G berupa modul bebas; jika salah satu bertorsi, jumlah langsungnya bukan modul bebas.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 4D dan Bab 15B; digunakan pada pembatalan peringkat modul bebas berhingga. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan rank(F + G) dengan rank(F) + rank(G) saat F dan G adalah submodul dengan irisan F ∩ G ≠ {0} (tanpa mengurangkan rank(F ∩ G) atau mengecek kebebasan).</p>
</details>
<details>
<summary><h3>D. Peringkat bukan sekadar jumlah sebarang himpunan pembangkit</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: suatu modul bebas berperingkat n dapat memiliki himpunan pembangkit minimal berukuran lebih besar dari n, sehingga jumlah generator saja tidak menentukan peringkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan jumlah generator minimal terhadap inklusi dari peringkat modul bebas dan menunjukkan bahwa himpunan pembangkit berukuran k &gt; rank_R(F) selalu bergantung linear.</p>
<h4>Poin bahasan</h4>
<p>• Contoh {2, 3} membangkitkan ℤ (minimal berukuran 2) padahal rank_ℤ(ℤ) = 1; • Contoh {e₁, e₂, e₁ + e₂} membangkitkan ℤ² (ukuran 3 &gt; rank 2); • Batas atas dari sifat surjektif: R^k ↠ R^n memaksa k ≥ n</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika F = R^n (R ≠ {0} dengan ideal maksimal 𝔪 tersedia) dan S adalah himpunan pembangkit F, maka |S| ≥ n = rank_R(F), tetapi |S| bisa jauh lebih besar daripada n sekalipun S minimal terhadap inklusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika S membangkitkan R^n, reduksi modulo 𝔪 memberi himpunan pembangkit S̄ bagi (R/𝔪)^n atas medan R/𝔪, sehingga |S| ≥ |S̄| ≥ n. 2) Untuk menunjukkan |S| dapat &gt; n meski minimal, tampilkan S = {2, 3} pada ℤ (rank 1, |S| = 2) atau {e₁, e₂, e₁ + e₂} pada ℤ² (tidak minimal, tapi bergantung: e₁ + e₂ - (e₁ + e₂) = 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Himpunan S = {(1, 0), (0, 1), (1, 1)} membangkitkan ℤ² yang berperingkat rank_ℤ(ℤ²) = 2. Penambahan (1, 1) membuat jumlah generator 3, tetapi relasi 1·(1,0) + 1·(0,1) - 1·(1,1) = (0,0) membuktikan S bukan basis, dan peringkat tetap 2. Bahkan S' = {(2, 0), (3, 0), (0, 2), (0, 3)} adalah himpunan pembangkit minimal terhadap inklusi bagi ℤ² yang berukuran 4, tetap berperingkat 2! Latihan: Buktikan bahwa tiga vektor mana pun di ℤ² pasti bergantung linear atas ℤ (petunjuk: tiga vektor di ℚ² bergantung linear atas ℚ, lalu bersihkan penyebut ke koefisien bulat).</p>
<h4>Batas Cakupan</h4>
<p>Memisahkan ukuran himpunan pembangkit (minimal vs minimum) dari peringkat bebas.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan Bab 8D dengan Bab 15B; menyiapkan cara membaca relasi dari generator berlebih pada Bab 16C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan rank_ℤ(ℤ²) = 3 karena melihat presentasi ℤ² dengan 3 generator, atau mengira himpunan pembangkit minimal bagi modul bebas pasti merupakan basis.</p>
</details>
<details>
<summary><h3>E. Gelanggang skalar wajib eksplisit pada notasi peringkat</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: satu himpunan yang sama memiliki peringkat berbeda (bahkan bisa bebas atas satu gelanggang dan tidak bebas atas gelanggang lain) bergantung pada gelanggang skalarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan rank_ℂ(ℂ) = 1, rank_ℝ(ℂ) = 2, dan ketiadaan peringkat bebas berhingga bagi ℚ atas ℤ.</p>
<h4>Poin bahasan</h4>
<p>• Pentingnya subskrip R pada rank_R(M); • Perhitungan rank_ℂ(ℂ) = 1 versus rank_ℝ(ℂ) = 2; • Perbandingan rank_ℚ(ℚ) = 1 versus ℚ tidak bebas atas ℤ</p>
<h4>Definisi &amp; notasi</h4>
<p>Notasi peringkat modul bebas harus selalu mencantumkan gelanggang skalarnya, yakni rank_R(M), bukan sekadar rank(M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi gelanggang skalar R yang bekerja pada M. 2) Cari R-basis dari M (atau buktikan M tidak memiliki R-basis). 3) Hitung kardinalitas R-basis tersebut guna mendapat rank_R(M).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau himpunan ℂ. Atas R = ℂ, basisnya adalah {1}, jadi rank_ℂ(ℂ) = 1. Atas R = ℝ, basisnya adalah {1, i}, jadi rank_ℝ(ℂ) = 2. Atas R = ℚ, ℂ memiliki basis tak-terhitung (dimensi kontinum), sehingga tidak berperingkat berhingga. Demikian pula untuk himpunan ℚ: rank_ℚ(ℚ) = 1 (basis {1}), tetapi sebagai ℤ-modul, ℚ tidak memiliki ℤ-basis sama sekali (Bab 14D). Latihan: Hitung rank_ℚ(ℚ(√2)) dan rank_{ℚ(√2)}(ℚ(√2)), serta rank_{ℝ}(ℝ[x]/(x² + 1)) (jawaban berturut-turut: 2, 1, dan 2).</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan aturan penulisan notasi sebelum memasuki modul dengan relasi.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15; memperluas Bab 14E ke bahasa peringkat, dan dipakai saat membandingkan k dan k[x] di Bab 18D. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis 'rank(ℂ) = 2' atau 'rank(ℚ) = 1' tanpa menyebutkan gelanggang skalar R pada subskrip.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Relasi sebagai kernel peta generator</h2></summary>
<p><strong>Catatan:</strong> Batas: pemaknaan relasi antar-generator sebagai unsur modul bebas R^n pada label generator, pemetaan M ≅ R^n/Rel, serta syarat perlu dan cukup agar pilihan citra generator menginduksi homomorfisme M → N.</p>
<details>
<summary><h3>A. Relasi sebagai kernel peta generator R^n → M</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk himpunan generator berhingga m₁, …, m_n dari M, modul relasi Rel(m₁, …, m_n) tepat adalah kernel dari epimorfisme evaluasi π : R^n → M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi relasi di antara generator m₁, …, m_n ∈ M dengan elemen-elemen ker(π : R^n → M).</p>
<h4>Poin bahasan</h4>
<p>• Epimorfisme evaluasi π(r₁, …, r_n) = ∑ r_i m_i; • Interpretasi vektor (r₁, …, r_n) ∈ ker(π) sebagai relasi ∑ r_i m_i = 0_M; • Pemisahan ruang relasi Rel ≤ R^n dari modul tujuan M</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan daftar generator terurut (m₁, …, m_n) dari R-modul M, modul relasinya adalah Rel(m₁, …, m_n) = ker(π) = {(r₁, …, r_n) ∈ R^n : ∑_{i=1}^n r_i m_i = 0_M} ≤ R^n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan π : R^n → M melalui π(e_i) = m_i. 2) Cari semua tupel (r₁, …, r_n) ∈ R^n yang memenuhi ∑ r_i m_i = 0_M. 3) Karena ker(π) submodul (Bab 6A), himpunan semua relasi ini membentuk R-submodul dari R^n (bukan dari M!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil dua generator m₁ = [2]_6 dan m₂ = [3]_6 dari M = ℤ/6ℤ (karena [3] - [2] = [1]). Peta π : ℤ² → ℤ/6ℤ mengirim (a, b) ↦ [2a + 3b]_6. Relasinya adalah pasangan (a, b) ∈ ℤ² dengan 2a + 3b ≡ 0 (mod 6). Karena 2a genap dan 3b kelipatan 3, wajib 3 | a (misal a = 3u) dan 2 | b (misal b = 2v), lalu 6u + 6v ≡ 0 (mod 6) selalu terpenuhi! Jadi Rel([2], [3]) = ℤ(3, 0) + ℤ(0, 2) ≤ ℤ². Latihan: Hitung modul relasi Rel(1, x) pada ℤ[x] atas ℤ[x] untuk ideal I = (x, 2) ≤ ℤ[x] dengan generator m₁ = 2, m₂ = x (jawaban: {(p, q) ∈ ℤ[x]² : 2p + xq = 0} = ℤ[x](-x, 2)).</p>
<h4>Batas Cakupan</h4>
<p>Relasi bergantung pada urutan dan pilihan daftar generator (m₁, …, m_n), bukan invarian M semata.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 6A, Bab 8B, dan Bab 12E; langsung menjadi penyebut pada Bab 16B. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap elemen relasi berada di dalam modul M alih-alih di dalam modul bebas R^n berlabel generator.</p>
</details>
<details>
<summary><h3>B. Dari modul relasi ke hasil bagi M ≅ R^n/Rel</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap modul dibangun berhingga M dengan daftar generator (m₁, …, m_n) isomorfik dengan R^n / Rel(m₁, …, m_n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan M ≅ R^n/Rel dan memakainya untuk merekonstruksi struktur modul hanya dari generator dan relasinya.</p>
<h4>Poin bahasan</h4>
<p>• Penerapan Teorema Isomorfisme I pada π : R^n ↠ M; • Korespodensi kelas [(r₁, …, r_n)] di R^n/Rel dengan ∑ r_i m_i di M; • Kasus khusus Rel = {0} berarti {m₁, …, m_n} adalah basis</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap epimorfisme π : R^n → M dengan kernel Rel = ker(π), peta terinduksi π̄ : R^n/Rel → M, [(r₁, …, r_n)] ↦ ∑_{i=1}^n r_i m_i adalah isomorfisme R-modul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan m₁, …, m_n membangkitkan M (π surjektif). 2) Tentukan submodul relasi Rel = ker(π) ≤ R^n. 3) Terapkan Teorema Isomorfisme I (Bab 7E) guna mendapat R^n/Rel ≅ M. 4) Amati bahwa Rel = {0} ⇔ π injektif ⇔ {m₁, …, m_n} basis M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Melanjutkan Bab 16A untuk M = ℤ/6ℤ dengan generator ([2]_6, [3]_6), kita peroleh Rel = ℤ(3, 0) ⊕ ℤ(0, 2) ≤ ℤ². Menurut teorema ini, ℤ² / (3ℤ ⊕ 2ℤ) ≅ ℤ/6ℤ melalui [(a, b)] ↦ [2a + 3b]_6. Verifikasi: [(1, 1)] ↦ [5]_6, dan [(0, 1)] - [(1, 0)] = [(-1, 1)] ↦ [1]_6 (pembangkit ℤ/6ℤ!). Latihan: Gunakan modul relasi dari latihan Bab 16A untuk menyatakan ideal I = (2, x) ⊆ ℤ[x] sebagai hasil bagi ℤ[x]² / ℤ[x](-x, 2).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi struktural M ≅ R^n/Rel; penyajian matriks dari Rel dibahas di Bab 17A.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 7E dan Bab 16A; menjadi teorema dasar presentasi pada Bab 17. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Hungerford, Algebra (1974), Bab IV §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membuktikan bahwa m₁, …, m_n benar-benar membangkitkan seluruh M (surjektivitas π) sebelum menyimpulkan M ≅ R^n/Rel.</p>
</details>
<details>
<summary><h3>C. Menghitung semua relasi pada pembangkit nonminimal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: himpunan pembangkit nonminimal {2, 3} pada ℤ memunculkan relasi tak-nol tunggal (3, -2) yang membangkitkan seluruh modul relasi Rel(2, 3) ≅ ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung semua relasi pada daftar generator {2, 3} dari ℤ-modul ℤ dan membuktikan seluruh relasi dibangkitkan oleh (3, -2).</p>
<h4>Poin bahasan</h4>
<p>• Persamaan relasi 2a + 3b = 0 di ℤ; • Pembuktian Rel(2, 3) = ℤ(3, -2) dengan FPB(2, 3) = 1; • Verifikasi isomorfisme ℤ²/ℤ(3, -2) ≅ ℤ</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk generator (m₁, m₂) = (2, 3) dari ℤ-modul ℤ, Rel(2, 3) = {(a, b) ∈ ℤ² : 2a + 3b = 0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis 2a = -3b. 2) Karena fpb(2, 3) = 1, Lemma Euclid memaksa 3 | a (tulis a = 3k) dan substitusi memberi 6k = -3b ⇒ b = -2k. 3) Cek balik: 2(3k) + 3(-2k) = 0 untuk semua k ∈ ℤ, jadi Rel(2, 3) = ℤ(3, -2). 4) Peta (a, b) ↦ 2a + 3b menginduksi ℤ²/ℤ(3, -2) ≅ ℤ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ dengan generator (2, 3), apakah (-9, 6) merupakan relasi yang sah? Ya, karena (-9, 6) = -3 · (3, -2) ∈ ℤ(3, -2), dan 2(-9) + 3(6) = -18 + 18 = 0. Sebaliknya, pada generator tiga unsur (6, 10, 15) dari ℤ (Bab 8D), relasinya 6a + 10b + 15c = 0 memiliki dua relasi pembangkit bebas: misalnya (5, -3, 0) dan (0, 3, -2) (cek: setiap 6a + 10b + 15c = 0 ⇒ 2 | 15c ⇒ c = 2k, dst., memberi Rel = ℤ(5, -3, 0) ⊕ ℤ(0, 3, -2)!). Latihan: Hitung pembangkit modul relasi Rel(4, 6) pada submodul 2ℤ ≤ ℤ dan nyatakan 2ℤ sebagai hasil bagi ℤ² (jawaban: Rel(4, 6) = ℤ(3, -2), sehingga ℤ²/ℤ(3, -2) ≅ 2ℤ ≅ ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini memperlihatkan bagaimana modul bebas ℤ sekalipun punya presentasi dengan generator &gt; 1 dan relasi tak-nol.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 16A–16B ke contoh Bab 8D dan Bab 15D; menjadi dasar ekuivalensi presentasi di Bab 17D. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena M = ℤ adalah modul bebas, setiap daftar generator dari ℤ pasti bebas relasi.</p>
</details>
<details>
<summary><h3>D. Membangun homomorfisme dari modul melalui pelestarian relasi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: pilihan citra n₁, …, n_n ∈ N bagi generator m₁, …, m_n dari M mendefinisikan homomorfisme R-modul M → N yang sah jika dan hanya jika setiap relasi pada (m_i) juga dipenuhi oleh (n_i).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan prinsip pemetaan modul terpresentasi: f(∑ r_i m_i) = ∑ r_i n_i terdefinisi baik jika dan hanya jika Rel(m₁, …, m_n) ⊆ Rel(n₁, …, n_n).</p>
<h4>Poin bahasan</h4>
<p>• Konstruksi peta bantu g : R^n → N melalui g(e_i) = n_i; • Syarat turun ke hasil bagi: ker(π) = Rel(m) ⊆ ker(g); • Cukup memeriksa pelestarian himpunan pembangkit relasi saja</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan M dibangkitkan oleh m₁, …, m_n dengan Rel = Rel(m₁, …, m_n). Pilihan unsur n₁, …, n_n ∈ N menginduksi peta R-linear f : M → N dengan f(m_i) = n_i jika dan hanya jika ∑ r_i n_i = 0_N untuk setiap (r₁, …, r_n) ∈ Rel (atau cukup untuk setiap pembangkit Rel).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan sifat universal modul bebas (Bab 12C) untuk membuat g : R^n → N dengan g(e_i) = n_i. 2) Menurut sifat universal hasil bagi (Bab 7D), g turun menjadi f̄ : R^n/Rel → N (dan lewat Bab 16B memberi f : M → N) ⇔ Rel ⊆ ker(g). 3) Syarat Rel ⊆ ker(g) tepat berarti untuk setiap (r₁, …, r_n) ∈ Rel berlaku ∑ r_i n_i = 0_N; jika Rel dibangkitkan oleh {v₁, …, v_k}, cukup cek g(v_j) = 0_N bagi j = 1, …, k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bangun peta ℤ-linear f : ℤ → ℤ/5ℤ melalui presentasi ℤ = ⟨2, 3⟩ dengan relasi tunggal 3(2) - 2(3) = 0 (Bab 16C). Jika kita pilih f(2) = [4]_5 dan f(3) = [1]_5, uji relasi: 3f(2) - 2f(3) = 3[4] - 2[1] = [12 - 2] = [10] = [0]_5! Karena relasi pembangkit terlestarikan, peta f sah (dan faktanya f(1) = f(3 - 2) = [1 - 4] = [2]_5, jadi f(k) = [2k]_5). Latihan: Untuk M = ℤ²/ℤ(2, 4) dengan generator ē₁, ē₂, tentukan syarat pada n₁, n₂ ∈ ℤ/6ℤ agar f(ē₁) = n₁, f(ē₂) = n₂ mendefinisikan peta ℤ-linear yang sah (jawaban: 2n₁ + 4n₂ = [0]_6).</p>
<h4>Batas Cakupan</h4>
<p>Prinsip ini adalah padanan modul bagi metode mendefinisikan homomorfisme grup dari presentasi generator-relasi.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 7D, Bab 12C, dan Bab 16B; menjadi fondasi Bab 16E dan Bab 17F. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan citra generator f(m_i) = n_i secara bebas seperti pada modul bebas tanpa mengecek apakah pembangkit relasi ikut menjadi 0.</p>
</details>
<details>
<summary><h3>E. Kegagalan pilihan citra generator akibat rusaknya relasi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: satu relasi yang tidak dipenuhi oleh citra (n₁, …, n_n) langsung menggugurkan keberadaan peta M → N karena elemen yang sama di M mendapat dua citra berbeda di N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menolak usulan peta f(m_i) = n_i melalui satu relasi saksi ∑ r_i m_i = 0_M yang menghasilkan ∑ r_i n_i ≠ 0_N.</p>
<h4>Poin bahasan</h4>
<p>• Saksi penolakan peta dari satu relasi rusak; • Contoh klasik ℤ/6ℤ → ℤ/8ℤ, [1] ↦ [1]; • Menghitung semua pilihan citra yang benar-benar sah</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika terdapat (r₁, …, r_n) ∈ Rel(m₁, …, m_n) dengan ∑_{i=1}^n r_i n_i ≠ 0_N, maka tidak ada homomorfisme R-modul f : M → N yang memenuhi f(m_i) = n_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari minimal satu relasi ∑ r_i m_i = 0_M di domain M. 2) Substitusi m_i oleh kandidat citra n_i di kodomain N. 3) Hitung ∑ r_i n_i; bila ≠ 0_N, simpulkan 0_M = f(∑ r_i m_i) = ∑ r_i n_i ≠ 0_N, kontradiksi!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Seseorang mengusulkan peta ℤ-linear f : ℤ/6ℤ → ℤ/8ℤ dengan mengirim generator m₁ = [1]_6 ke n₁ = [1]_8. Pada domain, terdapat relasi 6 · [1]_6 = [0]_6 (yakni 6 ∈ Rel([1]_6)). Namun di kodomain, 6 · n₁ = 6 · [1]_8 = [6]_8 ≠ [0]_8! Secara konkret, [1]_6 = [7]_6 di domain, tetapi rumus f([x]_6) = [x]_8 memberi f([1]_6) = [1]_8 ≠ [7]_8 = f([7]_6). Peta yang sah dari ℤ/6ℤ ke ℤ/8ℤ menuntut 6 · n₁ = [0]_8 ⇔ 4 | n₁, yakni n₁ ∈ {[0]_8, [4]_8}. Latihan: Tolak usulan peta ℝ[x]-linear f : ℝ[x]/(x² - 1) → ℝ[x]/(x² + 1) dengan f([1]) = [1] menggunakan relasi (x² - 1)·[1] = [0] (jawaban: (x² - 1)[1] = [-2] ≠ [0] mod (x² + 1)).</p>
<h4>Batas Cakupan</h4>
<p>Menutup rangkaian generator-dan-relasi dasar sebelum matriks presentasi di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Mengontraskan langsung Bab 16D dengan Bab 7D; memperkuat kepekaan terhadap well-definedness. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mendefinisikan peta antar-modul hasil bagi hanya dengan menulis rumus wakilnya tanpa menguji apakah pembagi domain membunuh citra wakil tersebut.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Presentasi berhingga, matriks relasi, dan ekuivalensi</h2></summary>
<p><strong>Catatan:</strong> Batas: penyajian relasi oleh matriks A ∈ M_{n×k}(R) sebagai kokernel R^n/im(A), pembedaan keterbangkitan berhingga dari keterpresentasian berhingga, transformasi Tietze, operasi unimodular, dan peta antar modul terpresentasi.</p>
<details>
<summary><h3>A. Matriks presentasi dan kokernel coker(A) = R^n / im(A)</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: bila modul relasi Rel ≤ R^n dibangkitkan oleh k vektor kolom v₁, …, v_k, maka M isomorfik dengan kokernel matriks presentasi A = [v₁ | … | v_k] ∈ M_{n×k}(R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan R-modul terpresentasi berhingga M dalam bentuk kokernel R^n / im(A) dengan kolom-kolom A sebagai pembangkit relasi.</p>
<h4>Poin bahasan</h4>
<p>• Kolom matriks A ∈ M_{n×k}(R) sebagai k relasi pembangkit di R^n; • Definisi kokernel coker(A) = R^n / im(A); • Peringatan: M bukan ker(A), melainkan hasil bagi R^n oleh rentang kolom A</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan matriks presentasi A ∈ M_{n×k}(R) yang memetakan R^k → R^n, kokernel A adalah coker(A) = R^n / im(A). Presentasi berhingga dari M berarti M ≅ coker(A) untuk suatu n, k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan n generator m₁, …, m_n dari M. 2) Cari k vektor relasi v₁, …, v_k ∈ R^n yang membangkitkan seluruh Rel(m₁, …, m_n). 3) Susun v_j secara vertikal menjadi kolom ke-j matriks A berukuran n × k, lalu tuliskan M ≅ R^n / im(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinjau M = ℤ/4ℤ ⊕ ℤ/6ℤ dengan generator e₁ = ([1]_4, [0]_6) dan e₂ = ([0]_4, [1]_6). Relasi pembangkitnya adalah 4e₁ = 0 dan 6e₂ = 0, yaitu kolom (4, 0)^T dan (0, 6)^T di ℤ². Matriks presentasinya A = [[4, 0], [0, 6]] ∈ M_{2×2}(ℤ), sehingga M ≅ ℤ² / im(A). Sebaliknya ker(A) = {(0, 0)}. Latihan: Susun matriks presentasi A ∈ M_{2×1}(ℤ) untuk ℤ dengan generator (2, 3) (jawaban: A = [[3], [-2]]).</p>
<h4>Batas Cakupan</h4>
<p>Khusus untuk modul dengan jumlah generator dan jumlah relasi pembangkit sama-sama berhingga.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 13A dan Bab 16B; menjadi kerangka kerja bagi Bab 17B–17F. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan M = coker(A) dengan ker(A) atau membaca baris matriks A sebagai relasi alih-alih kolomnya.</p>
</details>
<details>
<summary><h3>B. Menghitung kelas hasil bagi dari matriks diagonal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk matriks presentasi diagonal A = diag(d₁, …, d_n), hasil bagi R^n / im(A) terurai langsung menjadi ⊕_{i=1}^n R/(d_i).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung struktur dan kardinalitas hasil bagi ℤ² / im(diag(2, 3)) serta generalisasinya ke matriks diagonal R^n / im(diag(d₁, …, d_n)).</p>
<h4>Poin bahasan</h4>
<p>• Pemisahan im(diag(d₁, …, d_n)) = d₁R ⊕ … ⊕ d_n R; • Isomorfisme (R^n)/(d₁R ⊕ … ⊕ d_n R) ≅ R/(d₁) ⊕ … ⊕ R/(d_n); • Penghitungan sistem wakil tunggal di ℤ² / im(diag(2, 3))</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A = diag(d₁, …, d_n) ∈ M_n(R), maka im(A) = d₁R ⊕ … ⊕ d_n R ≤ R^n dan coker(A) ≅ R/d₁R ⊕ … ⊕ R/d_n R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi im(A) = {(d₁x₁, …, d_n x_n) : x_i ∈ R}. 2) Definisikan φ : R^n → ⊕ R/(d_i) dengan (r₁, …, r_n) ↦ ([r₁], …, [r_n]). 3) Cek φ surjektif dan ker(φ) = im(A), lalu terapkan Teorema Isomorfisme I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ² / im(diag(2, 3)), im(diag(2, 3)) = 2ℤ ⊕ 3ℤ, sehingga koordinat pertama direduksi mod 2 dan kedua mod 3. Diperoleh 2 × 3 = 6 kelas dengan wakil {(0,0), (0,1), (0,2), (1,0), (1,1), (1,2)}, dan ℤ²/(2ℤ ⊕ 3ℤ) ≅ ℤ/2ℤ ⊕ ℤ/3ℤ ≅ ℤ/6ℤ. Latihan: Tentukan struktur ℤ³ / im(diag(2, 0, 5)) (jawaban: ℤ/2ℤ ⊕ ℤ ⊕ ℤ/5ℤ, tak-berhingga).</p>
<h4>Batas Cakupan</h4>
<p>Reduksi matriks umum menjadi bentuk diagonal (Smith Normal Form) hanya berlaku atas PID.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 7E dan Bab 17A; menjadi target penyederhanaan pada Bab 17E. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.4; Artin, Algebra Ed. 2 (2011), Bab 14 §14.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira entri diagonal 0 memberi komponen {0} pada hasil bagi (padahal d_i = 0 berarti tanpa relasi sehingga menyumbang faktor bebas R).</p>
</details>
<details>
<summary><h3>C. Modul dibangun berhingga versus terpresentasi berhingga</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap modul terpresentasi berhingga pasti dibangun berhingga, tetapi atas gelanggang non-Noetherian terdapat modul dibangun berhingga yang modul relasinya tidak dibangun berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan keterbangkitan berhingga (n generator) dari keterpresentasian berhingga (n generator dan k relasi) melalui R/I pada k[x₁, x₂, …].</p>
<h4>Poin bahasan</h4>
<p>• Definisi dibangun berhingga vs terpresentasi berhingga; • Kesetaraan kedua sifat bila R Noetherian; • Contoh pemisah: R/I pada R = k[x₁, x₂, …] dengan I = (x₁, x₂, …)</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M disebut terpresentasi berhingga atas R jika M ≅ R^n / Rel dengan n berhingga dan Rel ≤ R^n juga dibangun berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah M dibangun oleh n unsur berhingga. 2) Periksa apakah kernel Rel dari R^n ↠ M dapat dibangkitkan oleh k relasi berhingga. 3) Untuk saksi negatif, ambil M = R/I dengan I ideal yang tidak dibangun berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil R = ℝ[x₁, x₂, …] dan I = (x₁, x₂, …). Modul M = R/I dibangun berhingga oleh SATU unsur [1] (siklik). Namun pada epimorfisme R¹ ↠ M, kernelnya Rel = I tidak dapat dibangkitkan oleh berhingga banyak polinomial (Bab 8E). Jadi M dibangun berhingga tetapi tidak terpresentasi berhingga. Latihan: Mengapa contoh ini tidak terjadi pada R = ℤ atau ℝ[x, y]? (karena keduanya Noetherian, Buku 24).</p>
<h4>Batas Cakupan</h4>
<p>Teorema lengkap tentang gelanggang Noetherian dibahas di Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8E dan Bab 17A dengan batas Buku 24. Rujukan: Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan 'dibangun berhingga' dengan 'terpresentasi berhingga' di atas gelanggang non-Noetherian.</p>
</details>
<details>
<summary><h3>D. Transformasi Tietze: menambah generator dan relasi setara</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: menambah generator baru beserta relasi yang menyatakannya sebagai kombinasi generator lama mempertahankan kelas isomorfisme modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kesetaraan presentasi ℤ dengan dua generator {2, 3} berelasi (3, -2) dan presentasi ℤ dengan satu generator {1} tanpa relasi.</p>
<h4>Poin bahasan</h4>
<p>• Operasi Tietze I: menambah/menghapus relasi redundan; • Operasi Tietze II: menambah/menghapus generator kombinasi linear; • Bukti eksplisit ℤ²/ℤ(3, -2) ≅ ℤ</p>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi Tietze adalah operasi perubahan generator dan relasi yang mempertahankan kelas isomorfisme modul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambahkan generator g baru dengan relasi g - ∑ c_i m_i = 0. 2) Substitusikan g ke relasi lain untuk mengeliminasi generator lama yang sekarang menjadi kombinasi linear. 3) Verifikasi isomorfisme melalui peta eksplisit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari ⟨g₁, g₂ | 3g₁ - 2g₂ = 0⟩, tambah h = g₂ - g₁ (jadi g₂ = g₁ + h). Substitusi memberi 3g₁ - 2(g₁ + h) = 0 ⇒ g₁ = 2h, lalu g₂ = 3h. Keduanya terwakili oleh h tanpa relasi tersisa, sehingga modulnya ≅ ℤ (via [(a, b)] ↦ 2a + 3b). Latihan: Sederhanakan ⟨x, y | x - 2y = 0, 3x - 5y = 0⟩ atas ℤ (jawaban: 3(2y) - 5y = y = 0 ⇒ {0}).</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan padanan modul bagi transformasi Tietze tanpa algoritma basis Gröbner.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 16C dan Bab 17A; melandasi Bab 17E. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus generator m_k begitu saja tanpa mensubstitusikan ekspresinya ke seluruh relasi lain.</p>
</details>
<details>
<summary><h3>E. Operasi baris dan kolom yang dapat dibalik pada coker(A)</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: mengalikan matriks presentasi A dengan P ∈ GL_n(R) di kiri dan Q ∈ GL_k(R) di kanan mempertahankan kelas isomorfisme: coker(PAQ) ≅ coker(A).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan coker(PAQ) ≅ coker(A) untuk P ∈ GL_n(R), Q ∈ GL_k(R) serta mereduksi matriks presentasi atas ℤ.</p>
<h4>Poin bahasan</h4>
<p>• Q ∈ GL_k(R) mempertahankan im(AQ) = im(A); • P ∈ GL_n(R) menginduksi isomorfisme R^n/im(A) ≅ R^n/im(PA); • Tiga operasi elementer unimodular atas R</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua matriks A, A' ∈ M_{n×k}(R) disebut ekuivalen jika A' = PAQ untuk suatu P ∈ GL_n(R) dan Q ∈ GL_k(R).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena Q bijektif, im(AQ) = im(A) sehingga coker(AQ) = coker(A). 2) P isomorfisme yang memetakan im(A) tepat ke im(PA), sehingga R^n/im(A) ≅ R^n/im(PAQ). 3) Pakai operasi elementer: tukar baris/kolom, kali unit u ∈ R^×, tambah r kali baris/kolom lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Reduksi M = ℤ²/im([[2, 4], [2, 6]]): kolom₂ -= kolom₁ memberi [[2, 2], [2, 4]]; baris₂ -= baris₁ memberi [[2, 2], [0, 2]]; kolom₂ -= kolom₁ memberi diag(2, 2). Jadi coker(A) ≅ ℤ/2ℤ ⊕ ℤ/2ℤ (det = 4). Latihan: Reduksi A = [[3, 1], [1, 2]] atas ℤ dan tentukan coker(A) (jawaban: diag(1, 5) ⇒ ℤ/5ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Hanya menggunakan operasi elementer unimodular atas R; dilarang membagi oleh non-unit.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 13D dan Bab 17A–17B; dipakai di Bab 17F. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.4; Artin, Algebra Ed. 2 (2011), Bab 14 §14.5.</p>
<h4>Kesalahan umum</h4>
<p>Membagi baris atau kolom dengan bilangan bukan unit (misal membagi dengan 2 atas ℤ), yang merusak kokernelnya.</p>
</details>
<details>
<summary><h3>F. Homomorfisme antar modul terpresentasi melalui B(im A) ⊆ im C</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: matriks B : R^n → R^m mendefinisikan peta R-linear B̄ : R^n/im(A) → R^m/im(C) jika dan hanya jika B(im A) ⊆ im(C), yakni ∃X sehingga BA = CX.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi syarat B(im A) ⊆ im(C) untuk membangun atau menolak homomorfisme antar dua modul terpresentasi coker(A) → coker(C).</p>
<h4>Poin bahasan</h4>
<p>• Komposisi g = π_C ∘ B : R^n → R^m/im(C); • Ekuivalensi B(im A) ⊆ im(C) ⇔ ∃X ∈ M_{l×k}(R), BA = CX; • Uji penolakan dan verifikasi eksplisit</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan M = R^n/im(A) dan N = R^m/im(C), matriks B ∈ M_{m×n}(R) menginduksi peta R-linear B̄ : M → N melalui [v] ↦ [Bv] jika dan hanya jika ∃X sehingga BA = CX.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tinjau g = π_C ∘ B. 2) Menurut Bab 7D, g turun melalui M = R^n/im(A) ⇔ im(A) ⊆ ker(g) = B⁻¹(im C). 3) Cek apakah setiap kolom BA merupakan kombinasi R-linear kolom-kolom C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ²/im(diag(2, 6)) dan N = ℤ²/im(diag(4, 3)), uji B = [[2, 1], [0, 1]]. Hitung BA = [[4, 6], [0, 6]]. Kolom kedua (6, 6)^T bukan kombinasi kolom C = diag(4, 3) karena 4 ∤ 6, jadi B gagal! Sebaliknya B' = [[2, 2], [0, 1]] memberi B'A = [[4, 12], [0, 6]] = C [[1, 3], [0, 2]], sah! Latihan: Syarat pada p, q, r, s agar B = [[p, q], [r, s]] menginduksi peta ℤ²/im diag(2, 3) → ℤ²/im diag(4, 6) (jawaban: 2|p, 4|q, 3|r, 2|s).</p>
<h4>Batas Cakupan</h4>
<p>Menutup teori presentasi berhingga sebelum aplikasi ke aksi operator polinomial.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 7D, Bab 13B, dan Bab 16D; dirujuk kembali di Bab 19C. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek BA = CX saat mendefinisikan peta antar dua kokernel.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Modul atas k[x] dari operator linear</h2></summary>
<p><strong>Catatan:</strong> Batas: bagaimana operator k-linear T : V → V menjadikan ruang vektor V sebuah k[x]-modul V_T, menyatukan generator, relasi, pemusnah, dan perbandingan skalar.</p>
<details>
<summary><h3>A. Operator linear T menentukan aksi polinomial k[x]</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: untuk k-ruang vektor V dan operator k-linear T : V → V, rumus p(x) · v = p(T)(v) mendefinisikan struktur k[x]-modul yang memperluas aksi k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan p(x) · v = p(T)(v) memenuhi aksioma k[x]-modul dan menyamakan k[x]-submodul dengan subruang T-invarian.</p>
<h4>Poin bahasan</h4>
<p>• Evaluasi (∑ c_i x^i) · v = ∑ c_i T^i(v); • Verifikasi hukum modul via (p + q)(T) dan (pq)(T); • k[x]-submodul W ≤ V_T ⇔ T(W) ⊆ W</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk k-ruang vektor V dan operator k-linear T : V → V, struktur k[x]-modul V_T didefinisikan oleh (∑_{i=0}^d c_i x^i) · v = ∑_{i=0}^d c_i T^i(v) dengan T⁰ = id_V.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek T⁰ = id_V menjamin 1·v = v. 2) Gunakan kelinearan T untuk distribusi terhadap v₁ + v₂. 3) Gunakan sifat substitusi polinomial untuk (p + q)(T) dan (pq)(T) = p(T) ∘ q(T). 4) Verifikasi W submodul ⇔ W subruang dengan T(W) ⊆ W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada V = ℝ² dengan T(a, b) = (b, -a) (T² = -id), hitung (x² + 2x + 3) · (1, 0) = (-1, 0) + 2(0, -1) + 3(1, 0) = (2, -2). Latihan: Untuk T(a, b) = (a, 0) di ℝ², apakah W = ℝ(1, 1) merupakan ℝ[x]-submodul? (tidak, karena T(1, 1) = (1, 0) ∉ W).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi dasar V_T; tidak menurunkan dekomposisi primer/Jordan penuh.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D, Bab 2C, dan Bab 5E; dipakai di Bab 18B–18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Artin, Algebra Ed. 2 (2011), Bab 14 §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua operator T₁, T₂ pada V selalu memberi k[x]-modul isomorfik (V_{T₁} ≅ V_{T₂} ⇔ T₁ dan T₂ serupa).</p>
</details>
<details>
<summary><h3>B. Generator siklik dari operator nilpoten sederhana</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: operator nilpoten T(a, b) = (0, a) pada k² menjadikan k² sebuah k[x]-modul siklik berpemusnah (x²) dengan generator e₁ = (1, 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan e₁ = (1, 0) membangkitkan k² sebagai k[x]-modul untuk T(a, b) = (0, a) dan menentukan presentasinya.</p>
<h4>Poin bahasan</h4>
<p>• Perhitungan T(e₁) = e₂ dan T²(e₁) = 0; • Ekspansi (a, b) = (a + bx) · (1, 0); • Presentasi k²_T ≅ k[x]/(x²)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk V = k² dan T(a, b) = (0, a), V_T memiliki generator siklik e₁ = (1, 0) dengan x · e₁ = e₂ dan x² · e₁ = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung x · (1, 0) = (0, 1). 2) Tulis (a, b) = (a + bx) · (1, 0), jadi e₁ membangkitkan k². 3) Hitung Ann_{k[x]}(e₁): p(x) · (1, 0) = (c₀, c₁) = (0, 0) ⇔ c₀ = c₁ = 0 ⇔ x² | p(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ²_T dengan T(a, b) = (0, a), vektor (3, -5) = (3 - 5x) · (1, 0). Sebaliknya, e₂ = (0, 1) tidak membangkitkan ℚ²_T karena x · e₂ = (0, 0). Jadi ℚ²_T ≅ ℚ[x]/(x²). Latihan: Untuk T(a, b, c) = (0, a, b) di ℝ³, buktikan ℝ³_T ≅ ℝ[x]/(x³).</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan satu blok Jordan nilpoten sebagai contoh konkret modul siklik atas k[x].</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 9C, Bab 17A, dan Bab 18A; menjadi bahan uji Bab 18C–18D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.1; Artin, Algebra Ed. 2 (2011), Bab 14 §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap vektor tak-nol dalam modul siklik V_T dapat menjadi generator siklik.</p>
</details>
<details>
<summary><h3>C. Pemusnah V_T dan matriks relasi skalar xI - T</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: Ann_{k[x]}(V_T) tepat adalah ideal yang dibangkitkan oleh polinomial minimal T, dan relasi pada basis ruang vektor membentuk matriks xI - T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung Ann_{k[x]}(V_T) serta mereduksi matriks xI - T atas k[x].</p>
<h4>Poin bahasan</h4>
<p>• Identitas Ann_{k[x]}(V_T) = (m_T(x)); • Relasi x · v_j - ∑ T_{ij} v_i = 0 sebagai kolom matriks xI - T; • Reduksi unimodular xI - T atas k[x]</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemusnah V_T atas k[x] adalah Ann_{k[x]}(V_T) = (m_T(x)), di mana m_T(x) polinomial minimal T (untuk dim_k V &lt; ∞).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena k[x] PID, Ann_{k[x]}(V_T) dibangkitkan oleh polinomial monik berderajat minimal m_T(x) dengan m_T(T) = 0. 2) Susun relasi x e_j = T(e_j) menjadi matriks xI - T ∈ M_n(k[x]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk T = [[0, 0], [1, 0]] di k², C = xI - T = [[x, 0], [-1, x]]. Tukar baris lalu eliminasi memberi diag(1, x²), sehingga coker(xI - T) ≅ k[x]/(x²) dan Ann = (x²). Latihan: Untuk T = diag(2, 2) di ℝ², tentukan Ann_{ℝ[x]}(V_T) dan struktur ℝ²_T (jawaban: Ann = (x - 2); ℝ[x]/(x - 2) ⊕ ℝ[x]/(x - 2)).</p>
<h4>Batas Cakupan</h4>
<p>Reduksi bentuk normal rasional penuh dibahas pada cabang modul atas PID.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 10A, Bab 17E, dan Bab 18B. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.8; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Ann_{k[x]}(V_T) selalu dibangkitkan oleh polinomial karakteristik det(xI - T) alih-alih polinomial minimal m_T(x).</p>
</details>
<details>
<summary><h3>D. Ruang vektor bebas atas k tetapi bertorsi atas k[x]</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap V berdimensi 0 &lt; n &lt; ∞ bebas atas k (peringkat n), namun sebagai k[x]-modul V_T selalu bertorsi penuh sehingga mustahil bebas atas k[x].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan V_T (0 &lt; dim_k V &lt; ∞) bebas atas k tetapi bertorsi penuh dan tidak bebas atas k[x].</p>
<h4>Poin bahasan</h4>
<p>• Kebebasan V atas medan k dengan rank_k(V) = n; • Eksistensi polinomial pembunuh tak-nol untuk setiap v ∈ V; • Penolakan kebebasan V_T atas k[x] melalui Bab 14B</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika 0 &lt; dim_k(V) = n &lt; ∞, maka rank_k(V) = n, sedangkan Tor_{k[x]}(V_T) = V_T sehingga V_T bukan k[x]-modul bebas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) V punya k-basis berjumlah n (Buku 09). 2) Barisan v, T(v), …, T^n(v) bergantung linear atas k, memberi p(x) ≠ 0 dengan p(T)(v) = 0. 3) Karena k[x] daerah integral, Bab 14B memaksa V_T tidak bebas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada V = ℝ² dengan T(a, b) = (b, -a), rank_ℝ(V) = 2. Namun atas ℝ[x], (x² + 1) · v = 0 untuk semua v ∈ V, sehingga setiap v bertorsi dan V_T tidak bebas atas ℝ[x]. Latihan: Beri contoh ruang vektor berdimensi tak-berhingga yang bebas atas k[x] (jawaban: k[x] dengan T(p) = xp).</p>
<h4>Batas Cakupan</h4>
<p>Memisahkan status kebebasan berdasarkan gelanggang skalar yang aktif.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 14B, Bab 15E, dan Bab 18C; mengantar ke Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan V bebas atas k[x] hanya karena V memiliki basis sebagai ruang vektor atas k.</p>
</details>
<details>
<summary><h3>E. Pembatasan skalar dan perilaku keterbangkitan berhingga</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: melalui homomorfisme gelanggang φ : R → S, himpunan pembangkit atas R tetap membangkitkan atas S, tetapi keterbangkitan berhingga atas S belum tentu turun ke R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis pembatasan skalar melalui k ↪ k[x] dan menjelaskan syarat agar keterbangkitan berhingga terwariskan ke bawah.</p>
<h4>Poin bahasan</h4>
<p>• Konstruksi pembatasan skalar r · m = φ(r)m; • Pewarisan generator dari R ke S; • Kegagalan arah balik pada M = k[x] (dibangun oleh 1 unsur atas k[x], tak-dibangun-berhingga atas k)</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan φ : R → S unital, pembatasan skalar menjadikan setiap S-modul M sebagai R-modul. S-modul dibangun berhingga tetap R-dibangun berhingga jika S sendiri R-dibangun berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika M = ∑ R m_i dan φ(1_R) = 1_S, maka M = ∑ S m_i. 2) Jika S tidak dibangun berhingga atas R (seperti k[x] atas k), modul bebas S¹ juga tidak dibangun berhingga atas R. 3) Jika S = ∑_{j=1}^d R s_j (seperti ℂ atas ℝ), gabungan {s_j m_i} membangkitkan M atas R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℝ ↪ ℝ[x], M = ℝ[x] dibangun oleh {1} atas ℝ[x] namun tak-dibangun-berhingga atas ℝ (Bab 8F). Sebaliknya untuk ℝ ↪ ℂ, jika M = ℂ v₁ + ℂ v₂, maka M = ℝ v₁ + ℝ(iv₁) + ℝ v₂ + ℝ(iv₂) tetap dibangun berhingga atas ℝ. Latihan: Apakah ℚ (dibangun oleh {1} atas ℚ) dibangun berhingga atas ℤ? (tidak, Bab 10D).</p>
<h4>Batas Cakupan</h4>
<p>Perluasan skalar S ⊗_R M dibahas di Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 18; merangkum Bab 8F, 14E, 15E, dan 18D. Rujukan: Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2; Lang, Algebra Ed. 3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira sifat dibangun berhingga atas S selalu turun ke subgelanggang R ⊆ S.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Hasil kali tak-berhingga, sintesis modul, dan jembatan Rumpun 05</h2></summary>
<p><strong>Catatan:</strong> Batas: perbandingan sifat universal ∏ M_i vs ⊕ M_i, submodul bersarang ⊕ ℤ/pⁿℤ vs ∏ ℤ/pⁿℤ, peta keputusan klasifikasi modul, daftar periksa verifikasi, dossier kasus uji atas ℤ dan polinomial, serta jembatan menuju Buku 24–26.</p>
<details>
<summary><h3>A. Sifat universal hasil kali langsung versus jumlah langsung</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: hasil kali langsung ∏ M_i dicirikan oleh peta masuk via proyeksi π_i, sedangkan jumlah langsung ⊕ M_i dicirikan oleh peta keluar via inklusi ι_i, dan keduanya berimpit saat indeks berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sifat universal ∏_{i ∈ I} M_i dan ⊕_{i ∈ I} M_i serta kesamaannya untuk himpunan indeks berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Sifat universal produk: Hom_R(N, ∏ M_i) ≅ ∏ Hom_R(N, M_i); • Sifat universal jumlah langsung: Hom_R(⊕ M_i, N) ≅ ∏ Hom_R(M_i, N); • Kesamaan ⊕_{i=1}^k M_i = ∏_{i=1}^k M_i bila k berhingga</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk keluarga {M_i}_{i ∈ I}: ∏ M_i memiliki proyeksi π_i (peta masuk tunggal dari f_i : N → M_i), sedangkan ⊕ M_i memiliki inklusi ι_i (peta keluar tunggal dari g_i : M_i → N). Bila |I| &lt; ∞, keduanya identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk produk: f(n) = (f_i(n)) tunggal karena π_j ∘ f = f_j. 2) Untuk jumlah langsung: g((m_i)) = ∑_{i ∈ supp(m)} g_i(m_i) (jumlah berhingga!) tunggal karena g ∘ ι_j = g_j. 3) Saat I berhingga, supp(m) otomatis berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Keluarga f_n : ℤ → ℤ/nℤ (n ≥ 2) dengan f_n(1) = [1]_n menginduksi f : ℤ → ∏_{n ≥ 2} ℤ/nℤ, k ↦ ([k]_2, [k]_3, …) yang tidak mendarat di ⊕_{n ≥ 2} ℤ/nℤ. Sebaliknya g_n([1]_n) = [1/n] ∈ ℚ/ℤ meluas ke ⊕_{n ≥ 2} ℤ/nℤ → ℚ/ℤ. Latihan: Hitung |Hom_ℤ(ℤ/6ℤ ⊕ ℤ/9ℤ, ℤ/12ℤ)| (jawaban: fpb(6,12) × fpb(9,12) = 6 × 3 = 18).</p>
<h4>Batas Cakupan</h4>
<p>Tidak memakai bahasa kategori umum (limit/kolimit).</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 4D dan Bab 12A; menopang Bab 19B. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis ∑_{i ∈ I} g_i(m_i) pada ∏_{i ∈ I} M_i saat I tak-berhingga tanpa syarat penopang berhingga.</p>
</details>
<details>
<summary><h3>B. Submodul bersarang pada ⊕ ℤ/pⁿℤ versus ∏ ℤ/pⁿℤ</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: hasil bagi P/S dengan P = ∏_{n ≥ 1} ℤ/pⁿℤ dan S = ⊕_{n ≥ 1} ℤ/pⁿℤ memuat baik unsur tak-bertorsi maupun unsur bertorsi tak-nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis perbedaan torsi antara S = ⊕_{n ≥ 1} ℤ/pⁿℤ, P = ∏_{n ≥ 1} ℤ/pⁿℤ, dan hasil baginya P/S.</p>
<h4>Poin bahasan</h4>
<p>• Saksi S bertorsi penuh (p^N x = 0); • Saksi unsur tak-bertorsi u = ([1]_p, [1]_{p²}, …) di P dan [u] di P/S; • Saksi unsur bertorsi tak-nol v = ([0], [p]_{p²}, [p²]_{p³}, …) di P \ S</p>
<h4>Definisi &amp; notasi</h4>
<p>Tetapkan S = ⨁_{n ≥ 1} ℤ/pⁿℤ ≤ P = ∏_{n ≥ 1} ℤ/pⁿℤ. Setiap anggota S bertorsi, tetapi P maupun P/S bukan modul bertorsi dan juga bukan bebas torsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk x ∈ S, pilih N lebih besar dari indeks koordinat tak-nol terbesar; maka p^N x = 0. 2) Untuk u = ([1]_{p^n})_{n ≥ 1} dan k ≠ 0, pilih p^N &gt; |k| sehingga k · u_n ≠ 0 untuk semua n ≥ N, jadi k · u ∉ S dan [u] tak-bertorsi di P/S. 3) Untuk v = ([p^{n-1}]_{p^n})_{n ≥ 1} (dengan v₁ = 0), p · v = 0 namun supp(v) tak-berhingga sehingga v ∉ S dan [v] ≠ [0] bertorsi orde p di P/S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil p = 2, u = ([1]_2, [1]_4, [1]_8, …), dan v = ([0]_2, [2]_4, [4]_8, [8]_{16}, …) di P. Maka 6 · u = ([0]_2, [2]_4, [6]_8, [6]_{16}, …) ∉ S (tak-bertorsi di P/S), sedangkan 2 · v = ([0]_2, [4]_4, [8]_8, [16]_{16}, …) = 0 ∈ S dengan v ∉ S (sehingga [v] berorde 2 di P/S!). Latihan: Buktikan bahwa u = ([1]_p)_p ∈ ∏_{p prima} ℤ/pℤ juga tidak bertorsi atas ℤ.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas topologi p-adik atau kelengkapan adic.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 12A dan Bab 19A dengan analisis torsi Bab 10C. Rujukan: Lang, Algebra Ed. 3 (2002), Bab III §3; Hungerford, Algebra (1974), Bab IV §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira hasil bagi P/S dari komponen bertorsi ℤ/pⁿℤ pasti seluruhnya bertorsi atau seluruhnya bebas torsi.</p>
</details>
<details>
<summary><h3>C. Peta keputusan klasifikasi dan daftar periksa tiga gerbang</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap R-modul diuji melalui hierarki struktural dan tiga gerbang verifikasi (submodul, peta linear/pelestarian relasi, kelayakan hasil bagi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan alur keputusan klasifikasi modul dan daftar periksa verifikasi G1–G3 untuk audit mandiri soal modul.</p>
<h4>Poin bahasan</h4>
<p>• Hierarki: Bebas Berhingga ⊂ Terpresentasi Berhingga ⊂ Dibangun Berhingga; • Hierarki atas daerah integral: Bebas ⊂ Bebas Torsi; • Tiga gerbang G1 (Submodul), G2 (Peta &amp; Relasi), G3 (Hasil Bagi)</p>
<h4>Definisi &amp; notasi</h4>
<p>Daftar periksa G1–G3: (G1) 0 ∈ N dan rm + n ∈ N; (G2) f(rm + n) = rf(m) + f(n) serta Rel(m) ⊆ Rel(n); (G3) pembagi adalah submodul dan N ⊆ ker(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji siklik M = Rm (Bab 9C). 2) Jika tidak, susun presentasi coker(A) (Bab 17A) dan hitung Ann_R(M) serta Tor(M) (Bab 10A, 10C). 3) Terapkan G1–G3 sebelum menyimpulkan keabsahan submodul, homomorfisme, atau hasil bagi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Uji usulan f : ℤ/10ℤ → ℤ/15ℤ, [x]_10 ↦ [3x]_15. Relasi domain 10[1]_10 = 0 dipetakan ke 10[3]_15 = [30]_15 = [0]_15 (G2 lolos!). Ubah target ke ℤ/12ℤ: 10[3]_12 = [6]_12 ≠ [0]_12 (G2 gagal!). Latihan: Uji φ : ℝ[x]/(x² - 1) → ℝ², [p(x)] ↦ (p(1), p(-1)) memakai G2–G3 (sah dan isomorfisme).</p>
<h4>Batas Cakupan</h4>
<p>Berfungsi sebagai rujukan ringkas terpadu tanpa mengulang bukti lengkap Bab 3–17.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 3A, 5A, 7B–7D, 10, 14, dan 16D–17F. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sifat setia atau bebas torsi otomatis menjamin modul bersifat bebas.</p>
</details>
<details>
<summary><h3>D. Dossier kasus uji atas gelanggang bilangan bulat ℤ</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: lima keluarga uji atas ℤ—yakni ℤ^n, ℤ/nℤ, ℚ, ℚ/ℤ, dan ℤ²/im(A)—mencakup hampir seluruh fenomena dan contoh penyangkalan dasar teori modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonsolidasikan invarian (generator, relasi, pemusnah, torsi, peringkat) pada kasus uji baku atas ℤ.</p>
<h4>Poin bahasan</h4>
<p>• Pembandingan ℤ/4ℤ vs ℤ/2ℤ ⊕ ℤ/2ℤ via Ann_ℤ; • Kontras ℚ (bebas torsi tak-bebas) vs ℚ/ℤ (bertorsi setia); • Reduksi unimodular ℤ²/im(A)</p>
<h4>Definisi &amp; notasi</h4>
<p>Dossier ℤ memuat tolok ukur: ℤ^n (bebas), ℤ/nℤ (siklik bertorsi), ℚ (Tor = 0, tidak dibangun berhingga), ℚ/ℤ (Tor = penuh, Ann = 0), dan coker(A) untuk A ∈ M_{n×k}(ℤ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Ann_ℤ(M) untuk memisahkan modul berorde sama (Bab 9E). 2) Gunakan reduksi unimodular atas ℤ (Bab 17E) untuk mendiagonalkan matriks relasi A. 3) Gunakan batas penyebut untuk membuktikan ℚ tak-dibangun-berhingga (Bab 10D).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = [[6, 2], [0, 4]] atas ℤ (det = 24): tukar kolom → [[2, 6], [4, 0]]; kolom₂ -= 3·kolom₁ → [[2, 0], [4, -12]]; baris₂ -= 2·baris₁ dan kali -1 → diag(2, 12). Jadi ℤ²/im(A) ≅ ℤ/2ℤ ⊕ ℤ/12ℤ dengan Ann_ℤ = 12ℤ. Latihan: Tentukan struktur ℤ²/im([[4, 2], [2, 4]]) (jawaban: ℤ/2ℤ ⊕ ℤ/6ℤ).</p>
<h4>Batas Cakupan</h4>
<p>Sifat submodul bebas dari modul bebas hanya dijamin di sini karena ℤ adalah PID.</p>
<h4>Keterkaitan</h4>
<p>Merujuk balik ke Bab 9E, 10D–10E, 16C, dan 17E. Rujukan: Artin, Algebra Ed. 2 (2011), Bab 14 §14.4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggeneralisasi sifat PID dari ℤ ke gelanggang polinomial banyak peubah seperti ℝ[x, y].</p>
</details>
<details>
<summary><h3>E. Dossier kasus uji atas k[x] dan gelanggang polinomial banyak peubah</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: modul operator V_T atas k[x], ideal tak-utama (x, y) atas k[x, y], dan (x₁, x₂, …) atas k[x₁, x₂, …] memperlihatkan batas antara siklik, terpresentasi berhingga tak-bebas, dan tak-terpresentasi berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengkonsolidasikan tiga tolok ukur polinomial: V_T ≅ k[x]/(m(x)), I = (x, y) ⊆ k[x, y], dan (x₁, x₂, …) ⊆ k[x₁, x₂, …].</p>
<h4>Poin bahasan</h4>
<p>• Operator nilpoten k²_T ≅ k[x]/(x²) melalui xI - T; • Presentasi I = (x, y) ≅ k[x, y]² / k[x, y](-y, x) yang tak-bebas; • R/I pada variabel tak-berhingga sebagai saksi non-terpresentasi berhingga</p>
<h4>Definisi &amp; notasi</h4>
<p>Dossier polinomial mencakup: (P1) V_T atas k[x], (P2) I = (x, y) ⊆ k[x, y] (2 generator, 1 relasi (-y, x)), dan (P3) (x₁, x₂, …) ⊆ k[x₁, x₂, …].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk P1, reduksi xI - T atas k[x] (Bab 18C). 2) Untuk P2, dari xp + yq = 0 di UFD k[x, y], simpulkan (p, q) = h(-y, x), sehingga Rel(x, y) bebas berperingkat 1 meski I tidak bebas (Bab 14C). 3) Untuk P3, gunakan batas jumlah variabel (Bab 17C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℝ[x, y], I = (x, y) memiliki presentasi eksak 0 → ℝ[x, y] →^{(-y, x)^T} ℝ[x, y]² →^{(x, y)} I → 0. Walau I bebas torsi dan Rel(x, y) ≅ ℝ[x, y] bebas, I sendiri tidak bebas karena fpb(x, y) = 1 dan 1 ∉ (x, y). Latihan: Reduksi xI - T untuk T = [[1, 1], [0, 1]] atas ℝ[x] (jawaban: diag(1, (x - 1)²), memberi ℝ[x]/((x - 1)²)).</p>
<h4>Batas Cakupan</h4>
<p>Algoritma basis Gröbner untuk modul banyak peubah tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Merujuk balik ke Bab 8E, 14C, 17C, dan 18B–18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.3; Artin, Algebra Ed. 2 (2011), Bab 14 §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa karena Rel(x, y) ≅ k[x, y] bebas, maka hasil baginya I = k[x, y]²/Rel pasti juga bebas.</p>
</details>
<details>
<summary><h3>F. Jembatan terstruktur menuju Buku 24, Buku 25, dan Buku 26</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: penguasaan generator, relasi, matriks presentasi, dan modul bebas di Buku 23 membuka pintu langsung ke teori Noetherian (Buku 24), lokalisasi (Buku 25), serta urutan eksak dan produk tensor (Buku 26).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan bagaimana konsep kunci Buku 23 berlanjut ke Buku 24, Buku 25, dan Buku 26 tanpa tumpang tindih.</p>
<h4>Poin bahasan</h4>
<p>• Ke Buku 24: ACC dan Teorema Basis Hilbert menjamin submodul tetap dibangun berhingga; • Ke Buku 25: lokalisasi S⁻¹M dan reduksi lokal di ideal maksimal 𝔪; • Ke Buku 26: urutan eksak, modul projektif (dari sifat pengangkatan Bab 12D), dan M ⊗_R N</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta estafet Rumpun 05: Buku 23 (Generator, Relasi, Modul Bebas) → Buku 24 (Noetherian &amp; Dekomposisi Primer) → Buku 25 (Lokalisasi) → Buku 26 (Urutan Eksak, Tensor, Projektif/Injektif).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Soal ACC/submodul dari modul dibangun berhingga diarahkan ke Buku 24. 2) Soal pembalikan penyebut S⁻¹M dan sifat lokal diarahkan ke Buku 25. 3) Soal keeksakan, lemma ular, produk tensor, dan modul projektif/injektif/datar diarahkan ke Buku 26.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Presentasi R^k →^A R^n →^π M → 0 dari Bab 17A menjadi baris pembuka urutan eksak kanan di Buku 26; sifat pengangkatan F → N melewati N ↠ M dari Bab 12D menjadi definisi modul projektif di Buku 26; dan ideal maksimal 𝔪 pada bukti IBN Bab 15A menjadi titik lokalisasi R_𝔪 di Buku 25. Latihan: Kelompokkan topik berikut ke Buku 24, 25, atau 26: (a) ℝ[x, y] Noetherian (Buku 24); (b) ℤ_((p)) ⊗_ℤ ℚ (Buku 25 &amp; 26); (c) Lemma Lima (Buku 26).</p>
<h4>Batas Cakupan</h4>
<p>Menutup Buku 23 secara utuh dan memastikan batas Rumpun 05 terjaga bersih.</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 23 dan menyambungkan ke awal Buku 24 (Gelanggang Noetherian). Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 §10.5; Atiyah &amp; Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan materi Tor/Ext, dekomposisi primer, atau lokalisasi ke dalam pembahasan dasar Buku 23.</p>
</details>
</details>
