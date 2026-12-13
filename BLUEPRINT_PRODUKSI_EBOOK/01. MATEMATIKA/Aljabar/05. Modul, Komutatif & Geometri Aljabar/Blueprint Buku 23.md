<h1>Modul atas Gelanggang: Generator, Relasi, dan Modul Bebas</h1>
<p><strong>Catatan:</strong> Batas cakupan buku ini adalah modul atas gelanggang komutatif beridentitas — meliputi aksi skalar, submodul, pemetaan linear, modul hasil bagi, generator, relasi, dan modul bebas. Teori ruang vektor atas medan dibahas pada Buku 09, sedangkan barisan eksak, produk tensor, dan turunan funktorial dibahas pada Buku 26.</p>

<h2>Metadata Buku</h2>
<p><strong>level:</strong> S1 GLOBAL</p>
<p><strong>posisi:</strong> Aljabar — Rumpun 05, Buku 23</p>
<p><strong>fokus:</strong> Modul atas Gelanggang: Generator, Relasi, dan Modul Bebas</p>
<p><strong>prasyarat:</strong> Grup abelian (Buku 12), gelanggang, ideal, dan gelanggang hasil bagi (Buku 17–18), serta ruang vektor (Buku 09) sebagai pembanding.</p>
<p><strong>konvensi:</strong> Gelanggang R diasumsikan komutatif dan memiliki unsur satuan 1; semua modul bersifat unital (1·m = m); gelanggang nol dan modul nol diizinkan. Domain integral dan medan diasumsikan tak-nol (1 ≠ 0); ideal prima dan primer diasumsikan sejati.</p>
<p><strong>jalur_inti:</strong> Disusun berurutan dari aksioma dasar menuju konstruksi modul bebas dan presentasi berhingga; fondasi menyediakan definisi baku, inti memuat penurunan teorema, dan uji memeriksa saksi atau batas teorema. Rujukan ke buku lanjutan hanya berfungsi sebagai penanda batas cakupan.</p>
<p><strong>pengayaan:</strong> Perbandingan perilaku skalar gelanggang umum terhadap medan beserta contoh penyangkal; tidak membahas lokalisasi (Buku 25), gelanggang Noetherian (Buku 24), maupun Tor/Ext (Buku 26).</p>
<p><strong>tujuan:</strong> ["Membedakan aksi skalar modul atas gelanggang dari perkalian vektor maupun ruang vektor atas medan.", "Menilai modul selalu bersama gelanggang skalar dan hukum aksinya.", "Menguji submodul melalui penutupan grup tambah dan kestabilan terhadap semua skalar.", "Menurunkan operasi irisan, jumlah, dan syarat ketunggalan jumlah langsung.", "Memeriksa pemetaan linear atas gelanggang dan menerapkan teorema isomorfisme.", "Membangun modul hasil bagi secara terdefinisi baik melalui submodul.", "Menggunakan himpunan pembangun berhingga, modul siklik, anihilator, dan submodul torsi.", "Membangun modul bebas beserta sifat universalnya dan matriks atas gelanggang.", "Membuktikan ketakubahan peringkat modul bebas berhingga melalui ideal maksimal yang tersedia.", "Menyatakan relasi sebagai kernel pemetaan dari modul bebas, menyusun presentasi berhingga, dan menafsirkan operator linear sebagai modul k[x]."]</p>
<p><strong>cakupan:</strong> ["Aksi skalar dan aksioma modul", "Contoh modul dengan gelanggang skalar tetap", "Submodul dan uji penutupan", "Irisan, jumlah, dan jumlah langsung", "Pemetaan linear atas gelanggang", "Kernel, citra, dan teorema isomorfisme", "Modul hasil bagi dan aksi bebas wakil", "Generator dan kombinasi linear berhingga", "Modul siklik sebagai hasil bagi gelanggang skalar", "Anihilator, torsi, dan gelanggang skalar efektif", "Basis dan definisi modul bebas", "Konstruksi modul bebas dan sifat universal", "Pemetaan modul bebas dan matriks atas gelanggang", "Independensi linear dan kegagalan intuisi medan", "Peringkat modul bebas berhingga melalui ideal maksimal yang tersedia", "Relasi sebagai kernel pembangun", "Presentasi berhingga dan matriks relasi", "Aksi polinomial k[x] dan perbandingan skalar"]</p>

<h2>Daftar Bab Buku 23</h2>
<ol>
<li>Bab 1: Aksi skalar dan aksioma modul</li>
<li>Bab 2: Contoh modul dengan gelanggang skalar tetap</li>
<li>Bab 3: Submodul dan uji penutupan</li>
<li>Bab 4: Irisan, jumlah, dan jumlah langsung</li>
<li>Bab 5: Pemetaan linear atas gelanggang</li>
<li>Bab 6: Kernel, citra, dan teorema isomorfisme</li>
<li>Bab 7: Modul hasil bagi dan aksi bebas wakil</li>
<li>Bab 8: Generator dan kombinasi linear berhingga</li>
<li>Bab 9: Modul siklik sebagai hasil bagi gelanggang skalar</li>
<li>Bab 10: Anihilator, torsi, dan gelanggang skalar efektif</li>
<li>Bab 11: Basis dan definisi modul bebas</li>
<li>Bab 12: Konstruksi modul bebas dan sifat universal</li>
<li>Bab 13: Pemetaan modul bebas dan matriks atas gelanggang</li>
<li>Bab 14: Independensi linear dan kegagalan intuisi medan</li>
<li>Bab 15: Peringkat modul bebas berhingga melalui ideal maksimal yang tersedia</li>
<li>Bab 16: Relasi sebagai kernel pembangun</li>
<li>Bab 17: Presentasi berhingga dan matriks relasi</li>
<li>Bab 18: Aksi polinomial dan perbandingan skalar</li>
</ol>

<details>
<summary><h2>Bab 1: Aksi skalar dan aksioma modul</h2></summary>
<p><strong>Catatan:</strong> Modul menggabungkan struktur grup abelian terhadap penjumlahan dengan aksi perkalian skalar dari suatu gelanggang komutatif beridentitas; perkalian antarvektor tidak diwajibkan.</p>
<p><strong>Batas Bab:</strong> Gelanggang skalar R komutatif beridentitas 1; semua modul bersifat unital (1·m = m), termasuk modul nol {0}. Bimodul atas dua gelanggang tak-komutatif tidak dibahas.</p>

<details>
<summary><h3>A. Tipe skalar dan unsur modul</h3></summary>
<p><strong>ID:</strong> B23-01A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Aksi skalar menerima dua masukan dari himpunan yang berbeda tipe, yaitu skalar dari R dan unsur dari M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan tipe skalar r ∈ R dan unsur modul m ∈ M sebelum mengevaluasi hasil kali skalar r·m ∈ M.</p>
<h4>Poin bahasan</h4>
<p>• Pemisahan himpunan skalar R dan grup abelian M; • Domain dan kodomain pemetaan aksi R × M → M; • Ketiadaan syarat perkalian internal M × M → M.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi skalar kiri atas grup abelian (M, +) oleh gelanggang R adalah fungsi μ: R × M → M yang menuliskan μ(r, m) sebagai rm ∈ M. Unsur r disebut skalar, sedangkan m disebut unsur modul (atau vektor modul secara umum).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi himpunan R beserta operasinya (+, ·) dan grup abelian (M, +). 2. Periksa bahwa r berasal dari R dan m berasal dari M. 3. Evaluasi rm sebagai unsur baru di M tanpa mengasumsikan adanya hasil kali m₁m₂ di M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk R = ℤ dan M = ℤ², skalar r = 3 ∈ ℤ dan unsur m = (2, −1) ∈ ℤ² menghasilkan 3·(2, −1) = (6, −3) ∈ ℤ²; perkalian antarvektor seperti (2, −1)·(1, 4) tidak diperlukan oleh definisi modul. Latihan: Pada R = ℤ[x] dan M = ℤ[x]², hitung (x + 1)·(2, x) dan tentukan himpunan asal masing-masing masukan. (Kunci: x + 1 ∈ ℤ[x], (2, x) ∈ ℤ[x]², hasil = (2x + 2, x² + x) ∈ ℤ[x]².)</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menetapkan tanda tangan tipe fungsi R × M → M; empat aksioma kesesuaian aksi modul dibahas pada B23-01B hingga B23-01E.</p>
<h4>Keterkaitan</h4>
<p>Alat: grup abelian (Buku 12) dan fungsi (Buku 01); Pemakai: B23-01B, B23-01D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul harus memiliki perkalian antarunsur M × M → M seperti halnya gelanggang atau aljabar atas medan.</p>
</details>

<details>
<summary><h3>B. Hukum distributif skalar terhadap penjumlahan modul</h3></summary>
<p><strong>ID:</strong> B23-01B</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Satu skalar r dipertahankan tetap sementara dua unsur modul dijumlahkan di dalam M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji dan membuktikan identitas r(m + n) = rm + rn untuk sebarang r ∈ R dan m, n ∈ M.</p>
<h4>Poin bahasan</h4>
<p>• Penjumlahan internal di M; • Evaluasi ruas kiri r(m + n) dan ruas kanan rm + rn; • Penurunan kesamaan per koordinat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum distributif pertama modul mensyaratkan r(m + n) = rm + rn untuk semua r ∈ R dan semua m, n ∈ M, dengan tanda + di dalam m + n maupun rm + rn adalah operasi penjumlahan di grup abelian M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung jumlah u = m + n di dalam M, lalu terapkan skalar r untuk memperoleh ru. 2. Hitung rm dan rn secara terpisah di M, lalu jumlahkan rm + rn. 3. Bandingkan kedua hasil untuk semua unsur umum (bukan hanya satu angka khusus).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ² atas R = ℤ, untuk r = 2, m = (1, 3), n = (−1, 4): ruas kiri 2((1, 3) + (−1, 4)) = 2(0, 7) = (0, 14); ruas kanan 2(1, 3) + 2(−1, 4) = (2, 6) + (−2, 8) = (0, 14). Latihan: Verifikasi kedua ruas pada ℤ³ atas ℤ untuk r = 3, m = (2, −1, 0), dan n = (1, 4, −2). (Kunci: kedua ruas menghasilkan (9, 9, −6).)</p>
<h4>Batas Cakupan</h4>
<p>Pengujian pada contoh numerik hanya memeriksa satu kasus; bukti umum harus berlaku untuk sebarang r ∈ R dan m, n ∈ M.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01A dan distributivitas gelanggang (Buku 17); Pemakai: B23-03A, B23-05A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Modules).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan aksioma modul berlaku secara umum hanya karena cocok pada satu pasangan vektor numerik.</p>
</details>

<details>
<summary><h3>C. Hukum distributif penjumlahan skalar</h3></summary>
<p><strong>ID:</strong> B23-01C</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Penjumlahan r + s terjadi di dalam gelanggang R, sedangkan rm + sm terjadi di dalam modul M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan (r + s)m = rm + sm dari hukum r(m + n) = rm + rn berdasarkan lokasi operasi penjumlahannya.</p>
<h4>Poin bahasan</h4>
<p>• Penjumlahan skalar r + s di gelanggang R; • Penjumlahan hasil aksi rm + sm di modul M; • Ketidakidentikan kedua hukum distributif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum distributif kedua modul mensyaratkan (r + s)m = rm + sm untuk semua r, s ∈ R dan semua m ∈ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung r + s di dalam gelanggang R terlebih dahulu (misalnya modulo n bila R = ℤ/nℤ), lalu kalikan ke m. 2. Hitung rm dan sm di M, lalu jumlahkan di M. 3. Pastikan kedua hasil sama di M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ₆ atas R = ℤ, ambil r = 2, s = 3, dan m = [4] ∈ ℤ₆. Ruas kiri: (2 + 3)[4] = 5[4] = [20] = [2]. Ruas kanan: 2[4] + 3[4] = [8] + [12] = [2] + [0] = [2]. Latihan: Pada M = ℤ₆ atas ℤ, bandingkan (1 + 4)[3] dan 1[3] + 4[3]. (Kunci: ruas kiri 5[3] = [15] = [3]; ruas kanan [3] + [12] = [3] + [0] = [3].)</p>
<h4>Batas Cakupan</h4>
<p>Penjumlahan r + s wajib berada di R yang sama; skalar dari gelanggang berbeda tidak dapat dijumlahkan langsung.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01A dan aksioma penjumlahan gelanggang (Buku 17); Pemakai: B23-01E, B23-05A. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengacaukan operasi tambah di R dengan operasi tambah di M ketika M dan R kebetulan memiliki himpunan dasar berbeda, seperti M = ℤ₆ atas R = ℤ.</p>
</details>

<details>
<summary><h3>D. Kesesuaian perkalian skalar (asosiativitas aksi)</h3></summary>
<p><strong>ID:</strong> B23-01D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Komposisi dua aksi skalar berturut-turut harus selaras dengan perkalian di dalam gelanggang R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan (rs)m = r(sm) pada aksi koordinat maupun aksi modulo tanpa mendefinisikan perkalian antarvektor.</p>
<h4>Poin bahasan</h4>
<p>• Perkalian skalar rs di gelanggang R; • Penerapan aksi bertahap r(sm); • Contoh aksi yang gagal memenuhi asosiativitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksioma asosiativitas campuran mensyaratkan (rs)m = r(sm) untuk semua r, s ∈ R dan m ∈ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung t = rs di gelanggang R, lalu evaluasi tm. 2. Evaluasi u = sm di M, lalu terapkan r untuk memperoleh ru. 3. Uji kesamaan tm = ru secara aljabar untuk sebarang r, s, m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk R = ℤ, M = ℤ², r = −2, s = 3, dan m = (1, −1): ruas kiri (−2·3)(1, −1) = −6(1, −1) = (−6, 6); ruas kanan −2(3(1, −1)) = −2(3, −3) = (−6, 6). Sebaliknya, jika didefinisikan aksi palsu r ⋆ m = r²m pada ℤ², maka (2·3) ⋆ (1, 0) = 36(1, 0), sedangkan 2 ⋆ (3 ⋆ (1, 0)) = 4·9(1, 0) = 36(1, 0), tetapi gagal distributif skalar: (1 + 1) ⋆ (1, 0) = (4, 0) ≠ (2, 0). Latihan: Uji apakah r ⋆ (x, y) = (rx, y) pada ℝ² atas ℝ memenuhi (rs) ⋆ (x, y) = r ⋆ (s ⋆ (x, y)), dan apakah ia memenuhi aksioma distributif skalar. (Kunci: asosiativitas terpenuhi karena (rsx, y) = (r(sx), y), tetapi distributif skalar gagal karena (1 + 1) ⋆ (0, 1) = (0, 1) ≠ (0, 2) = 1 ⋆ (0, 1) + 1 ⋆ (0, 1).)</p>
<h4>Batas Cakupan</h4>
<p>Asosiativitas campuran tidak menyiratkan R komutatif maupun aksinya unital; kondisi unital diperiksa tersendiri pada B23-01E.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01A dan asosiativitas perkalian gelanggang (Buku 17); Pemakai: B23-02D, B23-18A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap aksioma (rs)m = r(sm) sebagai asosiativitas perkalian di M, padahal r dan s keduanya berasal dari R.</p>
</details>

<details>
<summary><h3>E. Syarat unital dan identitas aksi nol</h3></summary>
<p><strong>ID:</strong> B23-01E</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Unsur satuan 1 ∈ R bertindak sebagai identitas, sedangkan akibat aksioma memaksa 0_R·m = 0_M dan r·0_M = 0_M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan 0_R·m = 0_M, r·0_M = 0_M, dan (−1)·m = −m dari aksioma modul unital serta mengenali aksi non-unital.</p>
<h4>Poin bahasan</h4>
<p>• Aksioma unital 1·m = m; • Penurunan 0_R·m = 0_M dan r·0_M = 0_M; • Penurunan (−r)·m = −(rm); • Contoh penyangkal aksi nol (0-aksi).</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M atas gelanggang beridentitas R disebut unital bila 1_R·m = m untuk semua m ∈ M. Konvensi buku ini mewajibkan semua modul bersifat unital.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Dari 0_R·m = (0_R + 0_R)m = 0_R·m + 0_R·m, kurangkan 0_R·m di grup abelian M untuk memperoleh 0_R·m = 0_M. 2. Dari r·0_M = r(0_M + 0_M) = r·0_M + r·0_M, peroleh r·0_M = 0_M. 3. Dari 0_M = 0_R·m = (1 + (−1))m = m + (−1)m, simpulkan (−1)m = −m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Definisikan aksi r ⋆ m = 0 untuk semua r ∈ ℤ dan m ∈ ℤ. Aksi ini memenuhi kedua hukum distributif dan asosiativitas campuran, tetapi gagal menjadi modul unital karena 1 ⋆ 5 = 0 ≠ 5. Latihan: Buktikan bahwa pada sebarang modul unital M atas R, jika (−r)m + rm = 0_M, maka (−r)m = −(rm) dan r(−m) = −(rm). (Kunci: (r + (−r))m = 0_R·m = 0_M sehingga rm + (−r)m = 0_M, dan r(m + (−m)) = r·0_M = 0_M sehingga rm + r(−m) = 0_M.)</p>
<h4>Batas Cakupan</h4>
<p>Sifat (−1)m = −m bergantung pada syarat unital; dalam konvensi buku ini modul non-unital tidak dipakai.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01B, B23-01C, sifat grup abelian (Buku 12); Pemakai: B23-02A, B23-03A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira 0_R·m = 0_M harus dimasukkan sebagai aksioma terpisah atau menyamakan 0_R dengan 0_M.</p>
</details>

<details>
<summary><h3>F. Rangkuman perbandingan aksi modul vs ruang vektor</h3></summary>
<p><strong>ID:</strong> B23-01F</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Secara formal aksioma modul identik dengan aksioma ruang vektor, tetapi mengganti medan skalar menjadi gelanggang komutatif mengubah hampir seluruh sifat pembagian dan basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan aksioma mana yang tetap berlaku pada modul dan sifat ruang vektor mana yang hilang saat 1/r tidak selalu ada di R.</p>
<h4>Poin bahasan</h4>
<p>• Kesamaan 4 aksioma dasar; • Hilangnya invers skalar r⁻¹ untuk r tak-unit; • Munculnya torsi dan kegagalan perluasan basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap ruang vektor atas medan F adalah F-modul; kebalikannya gagal ketika R memiliki unsur tak-nol bukan unit (R \ R× ≠ {0}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Saat melihat langkah pembuktian aljabar linear, tandai setiap langkah yang membagi oleh skalar tak-nol. 2. Ganti pembagian dengan syarat r ∈ R× atau hilangkan pembagian tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ², 2x = (4, 6) memaksa x = (2, 3), sedangkan di (ℤ/4ℤ)², [2]x = ([2], [0]) memiliki 4 solusi: ([1], [0]), ([3], [0]), ([1], [2]), ([3], [2]). Latihan: Tentukan semua solusi [2]x = [0] di ℤ/6ℤ atas ℤ/6ℤ. (Kunci: x ∈ {[0], [3]}.)</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini menjadi benang merah hingga Bab 14 dan Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01A–E, ruang vektor (Buku 09); Pemakai: B23-11D, B23-14C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pembagian skalar tak-nol r⁻¹ secara refleks ketika R = ℤ atau ℤ/nℤ.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Contoh modul dengan gelanggang skalar tetap</h2></summary>
<p><strong>Catatan:</strong> Grup abelian yang sama dapat membentuk modul yang berbeda bila gelanggang skalar atau rumus aksinya diubah; objek modul selalu adalah pasangan (R, M, aksi).</p>
<p><strong>Batas Bab:</strong> Menelaah contoh dasar modul atas ℤ, R, R/I, Rⁿ, dan modul nol tanpa membangun teori submodul atau modul bebas umum.</p>

<details>
<summary><h3>A. Grup abelian sebagai modul atas ℤ</h3></summary>
<p><strong>ID:</strong> B23-02A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Setiap grup abelian memiliki tepat satu struktur modul unital atas gelanggang bilangan bulat ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan aksi kanonik ℤ pada sebarang grup abelian (A, +) dan membuktikan ketunggalan aksi unitalnya.</p>
<h4>Poin bahasan</h4>
<p>• Definisi n·a melalui penjumlahan berulang; • Kasus n &gt; 0, n = 0, dan n &lt; 0; • Ketunggalan struktur ℤ-modul pada grup abelian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk grup abelian (A, +) dan n ∈ ℤ, aksi kanonik didefinisikan oleh 0·a = 0_A, n·a = a + a + … + a (sebanyak n suku) untuk n &gt; 0, dan (−n)·a = −(n·a) untuk n &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi 1·a = a. 2. Karena sebarang aksi unital harus memenuhi (n + 1)a = na + a, induksi pada n &gt; 0 dan n &lt; 0 memaksa nilai na sama dengan kelipatan aditif di grup A. 3. Simpulkan hanya ada satu struktur ℤ-modul pada A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada A = ℤ/12ℤ, hitung (−5)·[7] = −(5·[7]) = −[35] = −[11] = [1]. Latihan: Pada A = ℤ/8ℤ × ℤ/3ℤ, hitung (−4)·([5], [2]) sebagai ℤ-modul. (Kunci: ([−20], [−8]) = ([4], [1]).)</p>
<h4>Batas Cakupan</h4>
<p>Ketunggalan struktur ℤ-modul tidak berlaku untuk gelanggang skalar umum seperti ℚ atau k[x]; pembuktian struktur modul atas PID dibahas pada buku lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01E dan grup abelian (Buku 12); Pemakai: B23-05E, B23-10C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Contoh 2); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira n·a berarti perkalian di dalam A; misalnya pada grup multiplikatif (ℝ₊, ·), aksi ℤ-nya adalah n·a = aⁿ, bukan n × a.</p>
</details>

<details>
<summary><h3>B. Gelanggang dan idealnya sebagai modul atas dirinya sendiri</h3></summary>
<p><strong>ID:</strong> B23-02B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap gelanggang R dapat dipandang sebagai R-modul atas dirinya sendiri melalui perkalian internal R, dan submodulnya tepat berupa ideal R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memandang gelanggang R dan sebarang ideal I ⊆ R sebagai R-modul dengan operasi perkalian gelanggang.</p>
<h4>Poin bahasan</h4>
<p>• Struktur R-modul pada R; • Ideal I sebagai R-modul; • Penurunan sifat modul langsung dari aksioma gelanggang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gelanggang komutatif beridentitas R menjadi R-modul dengan himpunan vektor M = R dan aksi skalar (r, x) ↦ rx (perkalian di R). Jika I ⊆ R ideal, pembatasan (r, x) ↦ rx pada R × I → I menjadikan I suatu R-modul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa (R, +) grup abelian. 2. Gunakan sifat distributif dan asosiatif perkalian R untuk memverifikasi keempat aksioma modul. 3. Untuk ideal I, gunakan syarat serapan rI ⊆ I untuk menjamin aksi tertutup di I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada R = ℤ, ideal I = 6ℤ adalah ℤ-modul tak-nol dengan aksi k·(6m) = 6(km) ∈ 6ℤ; sebagai ℤ-modul, 6ℤ isomorfik dengan ℤ melalui 6m ↦ m, meskipun sebagai gelanggang tanpa identitas 6ℤ tidak isomorfik dengan ℤ. Latihan: Tunjukkan bahwa pada R = k[x], ideal I = (x² + 1) adalah k[x]-modul dan hitung (x − 1)·(x² + 1) di dalamnya. (Kunci: tertutup karena (x − 1)(x² + 1) = x³ − x² + x − 1 ∈ (x² + 1).)</p>
<h4>Batas Cakupan</h4>
<p>Penyetaraan formal antara submodul dari R dan ideal R dilakukan pada B23-03D setelah definisi submodul ditetapkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01B–E dan ideal gelanggang (Buku 17); Pemakai: B23-03D, B23-09A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Contoh 1); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Modules).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan struktur R-modul dari ideal I dengan struktur gelanggangnya; dua ideal bisa isomorfik sebagai R-modul tanpa isomorfik sebagai gelanggang.</p>
</details>

<details>
<summary><h3>C. Modul koordinat Rⁿ</h3></summary>
<p><strong>ID:</strong> B23-02C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Tupel-n atas gelanggang R mewarisi penjumlahan dan perkalian skalar per komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan dan menghitung operasi pada modul koordinat Rⁿ untuk sebarang bilangan bulat n ≥ 1 dan membedakannya dari medan skalar.</p>
<h4>Poin bahasan</h4>
<p>• Himpunan tupel Rⁿ; • Penjumlahan dan aksi skalar per komponen; • Kasus n = 0 sebagai modul nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk n ≥ 1, Rⁿ = {(a₁, …, aₙ) | aᵢ ∈ R} dilengkapi penjumlahan (a₁, …, aₙ) + (b₁, …, bₙ) = (a₁ + b₁, …, aₙ + bₙ) dan aksi skalar r(a₁, …, aₙ) = (ra₁, …, raₙ). Untuk n = 0, R⁰ = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Lakukan penjumlahan dan perkalian skalar pada tiap koordinat ke-i secara independen di dalam R. 2. Verifikasi aksioma modul per koordinat menggunakan aksioma B23-02B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di (ℤ/6ℤ)² atas ℤ/6ℤ, untuk r = [4], u = ([2], [5]), v = ([3], [1]), hitung [4](u + v) = [4]([5], [0]) = ([2], [0]). Perhatikan bahwa [3]·([2], [0]) = ([0], [0]) walaupun [3] ≠ [0] dan ([2], [0]) ≠ ([0], [0]). Latihan: Di (ℤ/5ℤ)³, hitung [2]([4], [1], [3]) + [3]([1], [2], [4]). (Kunci: ([8+3], [2+6], [6+12]) = ([1], [3], [3]).)</p>
<h4>Batas Cakupan</h4>
<p>Pada Rⁿ atas gelanggang umum, keberadaan pembagi nol di R menyebabkan sifat seperti pembatalan skalar gagal; hal ini diperdalam pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02B; Pemakai: B23-11A, B23-12A, B23-13A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Contoh 1); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap unsur tak-nol di Rⁿ dapat diskalakan menjadi (1, 0, …, 0) atau bebas dari pembagi nol seperti pada ruang vektor Fⁿ.</p>
</details>

<details>
<summary><h3>D. Pembatasan skalar melalui homomorfisme gelanggang</h3></summary>
<p><strong>ID:</strong> B23-02D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Homomorfisme gelanggang beridentitas φ: R → S mengubah setiap S-modul menjadi R-modul dengan rumus r·m = φ(r)m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonstruksi R-modul dari S-modul menggunakan homomorfisme gelanggang φ: R → S dan membuktikan aksioma modulnya.</p>
<h4>Poin bahasan</h4>
<p>• Penarikan mundur (pembatasan) skalar r·m := φ(r)m; • Bukti keempat aksioma dari φ(1_R) = 1_S; • Contoh gelanggang hasil bagi R → R/I.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan homomorfisme gelanggang φ: R → S (dengan φ(1_R) = 1_S) dan S-modul M, struktur R-modul pada M oleh pembatasan skalar didefinisikan oleh r ·_φ m = φ(r)m untuk semua r ∈ R, m ∈ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan φ(r₁ + r₂) = φ(r₁) + φ(r₂) untuk membuktikan distributif skalar. 2. Gunakan φ(r₁r₂) = φ(r₁)φ(r₂) untuk asosiativitas aksi. 3. Gunakan φ(1_R) = 1_S untuk syarat unital.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Melalui inklusi φ: ℝ ↪ ℂ, ruang vektor kompleks ℂ² menjadi ℝ-modul berdimensi 4. Melalui proyeksi kanonik π: ℤ → ℤ/6ℤ, modul ℤ/6ℤ atas dirinya sendiri menjadi ℤ-modul dengan aksi n·[a] = [na]. Latihan: Melalui φ: ℚ ↪ ℝ, nyatakan apakah ℝ sebagai ℚ-modul identik dengan ℝ sebagai ℝ-modul. (Kunci: Tidak; sebagai ℝ-modul ia berdimensi 1, sedangkan sebagai ℚ-modul himpunan pembangunnya tak-berhingga.)</p>
<h4>Batas Cakupan</h4>
<p>Pembatasan skalar mempertahankan himpunan M dan hanya mengganti gelanggang skalarnya; perluasan skalar S ⊗_R M dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01D–E dan homomorfisme gelanggang (Buku 17); Pemakai: B23-10D, B23-18A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Restriction and extension of scalars); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat φ(1_R) = 1_S sehingga aksi yang dihasilkan tidak lagi unital.</p>
</details>

<details>
<summary><h3>E. Modul nol dan modul atas gelanggang nol</h3></summary>
<p><strong>ID:</strong> B23-02E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Modul nol {0} adalah R-modul atas sebarang gelanggang R, sedangkan atas gelanggang nol R = {0} hanya modul nol yang dapat menjadi modul unital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi mengapa {0} selalu menjadi R-modul dan membuktikan bahwa R = {0} memaksa setiap R-modul unital bernilai nol.</p>
<h4>Poin bahasan</h4>
<p>• Keberadaan modul nol {0} atas sebarang R; • Bukti 1 = 0 memaksa m = 0; • Pemisahan kasus tepi gelanggang nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul nol M = {0} memiliki operasi 0 + 0 = 0 dan r·0 = 0 untuk semua r ∈ R. Gelanggang nol R = {0} memenuhi 1_R = 0_R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk sebarang R, periksa keempat aksioma pada {0} (semua ruas bernilai 0). 2. Jika 1_R = 0_R dan M modul unital, maka untuk tiap m ∈ M berlaku m = 1_R·m = 0_R·m = 0_M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atas R = ℤ/1ℤ = {[0]}, grup abelian ℤ/2ℤ tidak dapat dijadikan R-modul unital karena [1] = [0] memaksa x = [1]x = [0]x = 0 untuk semua x ∈ ℤ/2ℤ. Latihan: Tentukan semua R-modul unital atas R = ℤ/1ℤ hingga isomorfisme. (Kunci: Hanya satu, yaitu modul nol {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Kasus tepi R = {0} dikecualikan saat membahas domain integral, medan, dan invariansi peringkat pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01E; Pemakai: B23-14A, B23-15A. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa apakah 1 ≠ 0 diperlukan dalam suatu teorema modul (misalnya pada invariansi peringkat modul bebas).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Submodul dan uji penutupan</h2></summary>
<p><strong>Catatan:</strong> Submodul adalah himpunan bagian tak-kosong dari modul M yang menjadi modul terhadap operasi dan aksi skalar yang sama dari seluruh gelanggang R.</p>
<p><strong>Batas Bab:</strong> Pengujian himpunan bagian dari M atas gelanggang R yang tetap; tidak membangun submodul hasil bagi sebelum Bab 7.</p>

<details>
<summary><h3>A. Uji submodul tiga syarat dan uji satu langkah</h3></summary>
<p><strong>ID:</strong> B23-03A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Submodul tidak cukup hanya tertutup terhadap penjumlahan dan satu skalar tertentu; ia harus stabil terhadap semua skalar di R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan dan menerapkan kriteria tiga syarat serta kriteria satu langkah untuk menguji apakah N ⊆ M adalah R-submodul.</p>
<h4>Poin bahasan</h4>
<p>• Kriteria tiga syarat (tak-kosong, tertutup penjumlahan, tertutup perkalian skalar); • Kriteria satu langkah x + ry ∈ N; • Bukti kesetaraan kedua kriteria.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan bagian N ⊆ M adalah R-submodul (ditulis N ≤ M) jika N adalah subgrup dari (M, +) dan r·n ∈ N untuk tiap r ∈ R dan n ∈ N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji satu langkah: N ≤ M jika dan hanya jika (1) N ≠ ∅ (cukup cek 0 ∈ N), dan (2) untuk semua x, y ∈ N dan semua r ∈ R berlaku x + ry ∈ N. Bukti: ambil r = −1 untuk memperoleh x − y ∈ N (uji subgrup) dan ambil x = 0 untuk memperoleh ry ∈ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Himpunan N = {(a, 2a) | a ∈ ℤ} ⊆ ℤ² adalah ℤ-submodul karena (0, 0) ∈ N dan (a, 2a) + r(b, 2b) = (a + rb, 2(a + rb)) ∈ N. Sebaliknya, N' = {(a, a²) | a ∈ ℤ} bukan submodul karena (1, 1) + (1, 1) = (2, 2) ∉ N'. Latihan: Uji apakah H = {(a, b) ∈ ℤ² | a + 2b ≡ 0 (mod 3)} adalah ℤ-submodul dari ℤ². (Kunci: Ya; (0,0) ∈ H, dan jika a₁+2b₁ ≡ 0 serta a₂+2b₂ ≡ 0 (mod 3), maka (a₁+ra₂)+2(b₁+rb₂) = (a₁+2b₁)+r(a₂+2b₂) ≡ 0 (mod 3).)</p>
<h4>Batas Cakupan</h4>
<p>Syarat x + ry ∈ N mensyaratkan 1 ∈ R agar −1 ∈ R tersedia untuk menjamin keberadaan invers aditif.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01B–E dan uji subgrup (Buku 12); Pemakai: B23-03B–E, B23-04A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Proposisi 1); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Menguji penutupan skalar hanya untuk satu atau dua skalar (misalnya r = 2), padahal kondisi harus berlaku untuk semua r ∈ R.</p>
</details>

<details>
<summary><h3>B. Submodul trivial dan submodul sejati</h3></summary>
<p><strong>ID:</strong> B23-03B</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Setiap modul M selalu memuat {0} dan M sebagai submodul; keduanya disebut submodul trivial atau tak-sejati bila N = M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan submodul nol, submodul tak-nol, dan submodul sejati, serta mengenali modul sederhana yang hanya memiliki dua submodul.</p>
<h4>Poin bahasan</h4>
<p>• Submodul {0} dan M; • Definisi submodul sejati N ⊊ M; • Modul tanpa submodul sejati tak-nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Submodul {0} disebut submodul nol. Submodul N ≤ M disebut submodul sejati (proper submodule) bila N ≠ M, ditulis N ⊊ M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa {0} ≤ M menggunakan 0 + r·0 = 0. 2. Periksa M ≤ M langsung dari penutupan operasi M. 3. Untuk menentukan apakah modul tak-nol M memiliki submodul sejati tak-nol, uji submodul siklik Rm untuk m ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ/5ℤ atas ℤ, submodulnya hanya {[0]} dan ℤ/5ℤ karena 5 prima; tidak ada submodul sejati tak-nol. Sebaliknya, di M = ℤ/6ℤ atas ℤ, submodul sejati tak-nolnya adalah {[0], [3]} dan {[0], [2], [4]}. Latihan: Tentukan semua submodul sejati tak-nol dari ℤ/12ℤ sebagai ℤ-modul. (Kunci: 2ℤ/12ℤ berorde 6, 3ℤ/12ℤ berorde 4, 4ℤ/12ℤ berorde 3, dan 6ℤ/12ℤ berorde 2.)</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi menyeluruh modul sederhana (simple modules) dan teorema Jordan–Hölder tidak dibahas di buku ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03A; Pemakai: B23-09B, B23-10B. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Submodules and quotient modules); David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul tak-nol tanpa submodul sejati tak-nol hanya terjadi jika M isomorfik dengan medan, padahal ℤ/pℤ atas ℤ juga demikian.</p>
</details>

<details>
<summary><h3>C. Pengaruh gelanggang skalar terhadap himpunan submodul</h3></summary>
<p><strong>ID:</strong> B23-03C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Memperbesar gelanggang skalar dapat mempersempit daftar submodul karena syarat penutupan berlaku terhadap lebih banyak skalar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan koleksi submodul dari grup abelian M yang sama ketika dipandang atas dua gelanggang skalar berbeda.</p>
<h4>Poin bahasan</h4>
<p>• Hubungan inklusi submodul saat skalar dibatasi φ: R → S; • Contoh grup aditif ℂ sebagai ℝ-modul vs ℂ-modul; • Contoh k[x]-modul vs k-modul.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika R ⊆ S adalah subgelanggang beridentitas yang sama, maka setiap S-submodul N ≤_S M otomatis adalah R-submodul N ≤_R M, tetapi kebalikannya belum tentu berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika S membatasi ke R, penutupan terhadap S menjamin penutupan terhadap R. 2. Untuk membantah kebalikan, cari R-submodul N dan skalar s ∈ S \ R dengan s·n ∉ N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℂ, subhimpunan ℝ ⊂ ℂ tertutup terhadap penjumlahan dan perkalian skalar real, sehingga ℝ adalah ℝ-submodul dari ℂ. Namun i·1 = i ∉ ℝ, sehingga ℝ bukan ℂ-submodul dari ℂ. Latihan: Pandang M = ℝ² sebagai ℚ-modul dan sebagai ℝ-modul; berikan contoh ℚ-submodul sejati tak-nol yang bukan ℝ-submodul. (Kunci: ℚ × {0}; ia ℚ-submodul, tetapi (√2)·(1, 0) = (√2, 0) ∉ ℚ × {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Perubahan koleksi submodul akibat aksi polinomial k[x] dibahas secara khusus pada Bab 18 (submodul invarian operator).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02D, B23-03A; Pemakai: B23-18B, B23-18C. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Menguji submodul menggunakan gelanggang R tanpa memeriksa apakah skalar yang digunakan benar-benar berasal dari R atau dari perluasan S.</p>
</details>

<details>
<summary><h3>D. Submodul dari R adalah ideal</h3></summary>
<p><strong>ID:</strong> B23-03D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Ketika R dipandang sebagai R-modul atas dirinya sendiri, konsep submodul dan konsep ideal berimpit secara eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan N ⊆ R adalah R-submodul dari R jika dan hanya jika N adalah ideal dari R.</p>
<h4>Poin bahasan</h4>
<p>• Kesetaraan definisi ideal dan R-submodul dari R; • Contoh khusus pada R = ℤ dan R = k[x]; • Perbedaan submodul dari Rⁿ dengan ideal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam R-modul R, syarat subgrup (N, +) ditambah syarat serapan rn ∈ N untuk semua r ∈ R dan n ∈ N tepat adalah definisi ideal I ⊆ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis ulang aksioma submodul pada M = R. 2. Cocokkan langsung dengan dua syarat ideal (subgrup aditif dan tertutup perkalian oleh unsur sebarang R).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Semua ℤ-submodul dari ℤ berbentuk nℤ (n ≥ 0); semua k[x]-submodul dari k[x] berbentuk (f(x)) karena k[x] adalah PID. Sebaliknya, pada R = ℤ[x], submodul (2, x) bukan submodul utama. Latihan: Tentukan apakah I = {(f, g) ∈ k[x]² | f(0) = g(0)} adalah k[x]-submodul dari k[x]², dan apakah ia adalah ideal dari k[x] sebagai gelanggang. (Kunci: Ya, ia k[x]-submodul dari k[x]², bukan ideal karena berada di k[x]², bukan himpunan bagian k[x].)</p>
<h4>Batas Cakupan</h4>
<p>Submodul dari Rⁿ untuk n ≥ 2 bukan ideal dari R (kecuali jika Rⁿ diberi struktur gelanggang produk, namun submodul Rⁿ tidak harus berupa ideal gelanggang produk).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02B, B23-03A dan ideal (Buku 17); Pemakai: B23-09A, B23-10A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Submodules and quotient modules).</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap submodul dari R² atas R berbentuk I₁ × I₂; misalnya diagonal {(r, r) | r ∈ R} adalah submodul dari R² tetapi tidak berbentuk I₁ × I₂.</p>
</details>

<details>
<summary><h3>E. Produk ideal-modul IM</h3></summary>
<p><strong>ID:</strong> B23-03E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Untuk ideal I ⊆ R dan R-modul M, himpunan IM dibangun sebagai himpunan semua jumlah berhingga unsur berbentuk aᵢmᵢ, bukan sekadar {am}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan IM dengan benar menggunakan jumlah berhingga, membuktikannya sebagai submodul M, dan menghitungnya pada kasus nyata.</p>
<h4>Poin bahasan</h4>
<p>• Definisi IM = {∑ᵢ₌₁ᵏ aᵢmᵢ | aᵢ ∈ I, mᵢ ∈ M, k ≥ 0}; • Mengapa himpunan hasil kali tunggal {am} bisa gagal tertutup terhadap penjumlahan; • Contoh pada M = Rⁿ dan modul hasil bagi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika I ⊆ R ideal dan M adalah R-modul, maka IM := {∑ᵢ₌₁ᵏ aᵢmᵢ | k ≥ 0, aᵢ ∈ I, mᵢ ∈ M} (dengan jumlah kosong sama dengan 0_M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi 0_M = 0_R·0_M ∈ IM. 2. Jumlah dua jumlah berhingga tetap adalah jumlah berhingga. 3. Untuk r ∈ R dan ∑ aᵢmᵢ ∈ IM, berlaku r(∑ aᵢmᵢ) = ∑ (raᵢ)mᵢ ∈ IM karena raᵢ ∈ I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk R = ℤ[x], I = (2, x), dan M = ℤ[x], unsur 2·1 + x·x = 2 + x² ∈ IM, padahal 2 + x² tetap adalah satu unsur di I·1; namun jika M = ℤ[x]² dengan I = (2, x), maka 2(1, 0) + x(0, 1) = (2, x) tidak dapat ditulis sebagai satu perkalian tunggal a·m dengan a ∈ I dan m ∈ ℤ[x]² (sebab komponennya 2 dan x koprima). Latihan: Hitung IM untuk R = ℤ, I = 6ℤ, dan M = ℤ/15ℤ. (Kunci: 6(ℤ/15ℤ) = 3(ℤ/15ℤ) = {[0], [3], [6], [9], [12]} karena gcd(6, 15) = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Lema Nakayama yang menggunakan I·M = M untuk gelanggang lokal dibahas pada buku lokalisasi/Noetherian lanjutan (Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03A, B23-03D; Pemakai: B23-15A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Latihan 5); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Operations on submodules).</p>
<h4>Kesalahan umum</h4>
<p>Mendefinisikan IM sebagai {am | a ∈ I, m ∈ M} tanpa penjumlahan berhingga, yang umumnya tidak tertutup terhadap penjumlahan modul.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Irisan, jumlah, dan jumlah langsung</h2></summary>
<p><strong>Catatan:</strong> Operasi pada koleksi submodul diturunkan dari sifat penutupan; gabungan himpunan umumnya gagal menjadi submodul, sedangkan jumlah langsung internal dan eksternal menuntut syarat ketunggalan penguraian.</p>
<p><strong>Batas Bab:</strong> Membahas irisan sebarang, jumlah berhingga maupun sebarang, jumlah langsung internal dua atau lebih submodul, dan produk vs jumlah langsung untuk indeks berhingga serta tak-berhingga.</p>

<details>
<summary><h3>A. Irisan sebarang koleksi submodul</h3></summary>
<p><strong>ID:</strong> B23-04A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Irisan dari koleksi tak-kosong submodul mana pun selalu menghasilkan submodul terbesar yang termuat dalam semua anggota koleksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan ⋂_{α ∈ A} N_α adalah R-submodul untuk sebarang indeks A ≠ ∅ dan menghitung irisan eksplisit.</p>
<h4>Poin bahasan</h4>
<p>• Bukti penutupan pada ⋂ N_α; • Ketidaktergantungan pada kehinggaan indeks A; • Sifat ekstremum sebagai submodul terbesar bersama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk koleksi submodul {N_α ≤ M | α ∈ A} dengan A ≠ ∅, irisannya adalah ⋂_{α ∈ A} N_α = {m ∈ M | m ∈ N_α untuk tiap α ∈ A}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena 0 ∈ N_α untuk semua α, maka 0 ∈ ⋂ N_α. 2. Jika x, y ∈ ⋂ N_α dan r ∈ R, maka untuk tiap α berlaku x, y ∈ N_α sehingga x + ry ∈ N_α; jadi x + ry ∈ ⋂ N_α.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ atas ℤ, irisan 6ℤ ∩ 10ℤ = kpk(6, 10)ℤ = 30ℤ. Di ℝ² atas ℝ, irisan garis y = 2x dan y = −x adalah {(0, 0)}. Latihan: Tentukan irisan submodul N₁ = {(a, b, c) ∈ ℤ³ | a + b = 0} dan N₂ = {(a, b, c) ∈ ℤ³ | b − c = 0}. (Kunci: {(t, −t, −t) | t ∈ ℤ}.)</p>
<h4>Batas Cakupan</h4>
<p>Jika koleksi A = ∅, irisan di dalam semesta M adalah seluruh M berdasarkan konvensi logika, namun definisi standar mensyaratkan A ≠ ∅.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03A; Pemakai: B23-04C, B23-08A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira irisan submodul tak-berhingga bisa kosong atau tidak lagi tertutup terhadap skalar.</p>
</details>

<details>
<summary><h3>B. Kegagalan gabungan himpunan dan definisi jumlah submodul</h3></summary>
<p><strong>ID:</strong> B23-04B</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Gabungan dua submodul jarang menjadi submodul; jumlah submodul N₁ + N₂ adalah submodul terkecil yang memuat N₁ ∪ N₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan N₁ ∪ N₂ submodul jika dan hanya jika N₁ ⊆ N₂ atau N₂ ⊆ N₁, serta membangun jumlah N₁ + N₂.</p>
<h4>Poin bahasan</h4>
<p>• Kriteria gabungan dua submodul; • Definisi jumlah dua dan berhingga banyak submodul; • Definisi jumlah tak-berhingga ∑ N_α dengan suku tak-nol berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk N₁, N₂ ≤ M, jumlahnya adalah N₁ + N₂ := {n₁ + n₂ | n₁ ∈ N₁, n₂ ∈ N₂}. Untuk keluarga sebarang {N_α}_{α ∈ A}, ∑_{α ∈ A} N_α adalah himpunan semua jumlah berhingga ∑_{i=1}^k n_{αᵢ} dengan n_{αᵢ} ∈ N_{αᵢ}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika N₁ ⊈ N₂ dan N₂ ⊈ N₁, pilih x ∈ N₁ \ N₂ dan y ∈ N₂ \ N₁; tunjukkan x + y ∉ N₁ ∪ N₂. 2. Untuk N₁ + N₂, verifikasi (n₁ + n₂) + r(n₁' + n₂') = (n₁ + rn₁') + (n₂ + rn₂') ∈ N₁ + N₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ, 2ℤ ∪ 3ℤ bukan submodul karena 2 + 3 = 5 ∉ 2ℤ ∪ 3ℤ, sedangkan jumlahnya 2ℤ + 3ℤ = gcd(2, 3)ℤ = ℤ. Latihan: Di ℤ², diberikan N₁ = ℤ(2, 0) dan N₂ = ℤ(0, 3). Tentukan apakah (4, 6) ∈ N₁ ∪ N₂ dan apakah (4, 6) ∈ N₁ + N₂. (Kunci: (4, 6) ∉ N₁ ∪ N₂, tetapi (4, 6) = 2(2, 0) + 2(0, 3) ∈ N₁ + N₂.)</p>
<h4>Batas Cakupan</h4>
<p>Kriteria bahwa salah satu submodul termuat dalam yang lain hanya berlaku untuk gabungan dua submodul; untuk tiga submodul atau lebih, gabungannya dapat membentuk submodul meski tidak saling memuat (misalnya gabungan tiga subruang 1-dimensi berbeda di 𝔽₂² sama dengan seluruh 𝔽₂²).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04A; Pemakai: B23-04C, B23-04D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 (Proposisi 4); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Operations on submodules).</p>
<h4>Kesalahan umum</h4>
<p>Menggeneralisasi kriteria gabungan dua submodul secara salah ke tiga submodul (contoh penyangkal: 𝔽₂² adalah gabungan tiga subruang berdimensi 1).</p>
</details>

<details>
<summary><h3>C. Jumlah submodul sebagai submodul terkecil yang memuat gabungan</h3></summary>
<p><strong>ID:</strong> B23-04C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> N₁ + N₂ berimpit dengan irisan semua submodul M yang memuat N₁ dan N₂ secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan N₁ + N₂ = ⋂ {K ≤ M | N₁ ⊆ K dan N₂ ⊆ K} serta menerapkannya untuk dua atau lebih submodul.</p>
<h4>Poin bahasan</h4>
<p>• Bukti inklusi dua arah antara jumlah dan irisan penutup; • Sifat asosiatif (N₁ + N₂) + N₃ = N₁ + (N₂ + N₃); • Hukum modular Dedekind pada submodul.</p>
<h4>Definisi &amp; notasi</h4>
<p>Submodul yang dibangkitkan oleh N₁ ∪ N₂ ditulis ⟨N₁ ∪ N₂⟩ := ⋂ {K ≤ M | N₁ ∪ N₂ ⊆ K}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena N₁, N₂ ⊆ N₁ + N₂ dan N₁ + N₂ submodul, maka ⟨N₁ ∪ N₂⟩ ⊆ N₁ + N₂. 2. Sebaliknya, setiap K yang memuat N₁ dan N₂ wajib memuat semua jumlah n₁ + n₂ sehingga N₁ + N₂ ⊆ ⟨N₁ ∪ N₂⟩.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ[x], untuk I₁ = (2) dan I₂ = (x), jumlah I₁ + I₂ = {2f + xg | f, g ∈ ℤ[x]} tepat adalah ideal (2, x), yakni submodul terkecil yang memuat 2 dan x. Latihan: Buktikan hukum modular Dedekind: jika A, B, C ≤ M dengan A ⊆ C, maka A + (B ∩ C) = (A + B) ∩ C. (Kunci: Jelas A + (B ∩ C) ⊆ (A + B) ∩ C; sebaliknya jika x = a + b ∈ C dengan a ∈ A ⊆ C dan b ∈ B, maka b = x − a ∈ C sehingga b ∈ B ∩ C dan x ∈ A + (B ∩ C).)</p>
<h4>Batas Cakupan</h4>
<p>Struktur kisi (lattice) submodul secara umum tidak dianalisis lebih jauh di luar hukum modular.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04A, B23-04B; Pemakai: B23-06D, B23-08A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Operations on submodules); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira hukum distributif (A + B) ∩ C = (A ∩ C) + (B ∩ C) selalu berlaku pada submodul tanpa syarat A ⊆ C atau B ⊆ C (gagal pada tiga garis berbeda melalui titik asal di ℝ²).</p>
</details>

<details>
<summary><h3>D. Jumlah langsung internal dan syarat ketunggalan</h3></summary>
<p><strong>ID:</strong> B23-04D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Jumlah M = N₁ + N₂ baru menjadi jumlah langsung internal M = N₁ ⊕ N₂ jika setiap unsur terurai secara tunggal, setara dengan N₁ ∩ N₂ = {0}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi syarat jumlah langsung internal untuk 2 submodul maupun k submodul dan membuktikan ketunggalan dekomposisinya.</p>
<h4>Poin bahasan</h4>
<p>• Ketunggalan penulisan m = n₁ + n₂; • Kesetaraan dengan N₁ ∩ N₂ = {0}; • Perluasan ke k submodul: Nᵢ ∩ ∑_{j≠i} Nⱼ = {0} (bukan sekadar irisan berpasangan!).</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M adalah jumlah langsung internal dari N₁, …, Nₖ (ditulis M = N₁ ⊕ … ⊕ Nₖ) bila M = N₁ + … + Nₖ dan untuk tiap i = 1, …, k berlaku Nᵢ ∩ ∑_{j≠i} Nⱼ = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk k = 2, cukup uji N₁ + N₂ = M dan N₁ ∩ N₂ = {0}. 2. Untuk k ≥ 3, wajib uji bahwa n₁ + … + nₖ = 0 memaksa n₁ = … = nₖ = 0, yang setara dengan Nᵢ ∩ ∑_{j≠i} Nⱼ = {0} untuk tiap i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℝ², ambil N₁ = ℝ(1, 0), N₂ = ℝ(0, 1), N₃ = ℝ(1, 1). Irisan berpasangan ketiganya masing-masing adalah {(0, 0)}, tetapi jumlahnya bukan jumlah langsung karena (1, 0) + (0, 1) − (1, 1) = (0, 0) dengan suku tak-nol. Contoh berhasil: ℤ/6ℤ = {[0], [3]} ⊕ {[0], [2], [4]} karena {[0], [3]} ∩ {[0], [2], [4]} = {[0]} dan [1] = [3] + [4]. Latihan: Uji apakah ℤ = 2ℤ + 3ℤ adalah jumlah langsung internal. (Kunci: Bukan, karena 2ℤ ∩ 3ℤ = 6ℤ ≠ {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Submodul N₁ ≤ M belum tentu memiliki komplemen langsung N₂ dengan M = N₁ ⊕ N₂ (misalnya 2ℤ ⊆ ℤ tidak memiliki komplemen di ℤ).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04B; Pemakai: B23-04E, B23-11C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 (Proposisi 5); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa Nᵢ ∩ Nⱼ = {0} berpasangan untuk k ≥ 3 submodul, padahal itu tidak cukup menjamin ketunggalan dekomposisi.</p>
</details>

<details>
<summary><h3>E. Produk langsung dan jumlah langsung eksternal</h3></summary>
<p><strong>ID:</strong> B23-04E</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Untuk indeks berhingga, produk langsung dan jumlah langsung eksternal berimpit; untuk indeks tak-berhingga, jumlah langsung membatasi tupel pada penopang berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan produk langsung ∏_{α ∈ A} M_α dari jumlah langsung eksternal ⨁_{α ∈ A} M_α serta menghubungkan versi eksternal dengan versi internal.</p>
<h4>Poin bahasan</h4>
<p>• Definisi ∏ M_α dan ⨁ M_α; • Syarat penopang berhingga (hanya berhingga banyak koordinat tak-nol); • Isomorfisme jumlah langsung eksternal dan internal untuk indeks berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Produk langsung ∏_{α ∈ A} M_α berisi semua fungsi f: A → ⋃ M_α dengan f(α) ∈ M_α. Jumlah langsung eksternal ⨁_{α ∈ A} M_α adalah submodul dari ∏_{α ∈ A} M_α yang terdiri dari f dengan {α ∈ A | f(α) ≠ 0} berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika A berhingga, setiap f memiliki penopang berhingga sehingga ⨁_{α ∈ A} M_α = ∏_{α ∈ A} M_α. 2. Melalui penyisipan ι_β: M_β → ⨁ M_α (mengisi 0 pada indeks selain β), submodul citra ι_β(M_β) membentuk dekomposisi jumlah langsung internal dari ⨁ M_α.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = ℕ dan Mₙ = ℤ, barisan (1, 1, 1, …) termasuk dalam ∏_{n ∈ ℕ} ℤ tetapi tidak termasuk dalam ⨁_{n ∈ ℕ} ℤ; sebaliknya (3, 0, −2, 0, 0, …) termasuk dalam keduanya. Latihan: Tentukan apakah barisan (aₙ) dengan aₙ = 1 jika n prima dan 0 jika bukan berada di ⨁_{n ∈ ℕ} ℤ. (Kunci: Tidak, karena himpunan bilangan prima tak-berhingga sehingga penopangnya tidak berhingga.)</p>
<h4>Batas Cakupan</h4>
<p>Sifat universal produk (proyeksi) dan koproduk (injeksi) dirangkai penuh untuk modul bebas pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04D; Pemakai: B23-12A, B23-12B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan ⨁_{n=1}^∞ R dengan ∏_{n=1}^∞ R untuk indeks tak-berhingga, misalnya mengira polinomial berderajat tak-terbatas sama dengan deret pangkat formal.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Pemetaan linear atas gelanggang</h2></summary>
<p><strong>Catatan:</strong> Homomorfisme R-modul (pemetaan R-linear) adalah fungsi yang menjaga sekaligus penjumlahan modul dan aksi skalar dari gelanggang R yang sama.</p>
<p><strong>Batas Bab:</strong> Menelaah R-linearitas untuk modul atas gelanggang R yang sama, komposisi, invers, serta struktur modul dari Hom_R(M, N).</p>

<details>
<summary><h3>A. Definisi homomorfisme R-modul</h3></summary>
<p><strong>ID:</strong> B23-05A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Pemetaan R-linear wajib menjaga penjumlahan dan seluruh skalar di R; penjagaan grup aditif saja belum cukup jika R ≠ ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji apakah suatu fungsi f: M → N adalah homomorfisme R-modul dengan kriteria dua syarat maupun satu langkah.</p>
<h4>Poin bahasan</h4>
<p>• Aditivitas f(x + y) = f(x) + f(y); • Homogenitas R-skalar f(rx) = rf(x); • Uji satu langkah f(x + ry) = f(x) + rf(y).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi f: M → N antara dua R-modul disebut homomorfisme R-modul (atau pemetaan R-linear) jika f(x + ry) = f(x) + rf(y) untuk semua x, y ∈ M dan semua r ∈ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan domain M dan kodomain N menggunakan gelanggang skalar R yang sama. 2. Uji f(x + ry) = f(x) + rf(y) untuk unsur dan skalar sebarang. 3. Perhatikan konsekuensi otomatis f(0_M) = 0_N dan f(−x) = −f(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan f: ℤ² → ℤ/6ℤ dengan f(a, b) = [2a + 3b] adalah ℤ-linear karena f((a₁, b₁) + r(a₂, b₂)) = [2a₁ + 3b₁] + r[2a₂ + 3b₂]. Sebaliknya, konjugasi z ↦ z̄ pada ℂ adalah ℝ-linear karena c·z̄ = (c·z)̄ untuk c ∈ ℝ, tetapi bukan ℂ-linear karena i·1̄ = i ≠ −i = (i·1)̄. Latihan: Uji apakah f: ℤ/4ℤ → ℤ/6ℤ yang didefinisikan f([x]₄) = [3x]₆ terdefinisi baik dan adalah ℤ-homomorfisme. (Kunci: Terdefinisi baik karena x ≡ y (mod 4) ⇒ 3x − 3y = 3·4k = 12k ≡ 0 (mod 6), dan f([x]₄ + r[y]₄) = [3x + 3ry]₆ = f([x]₄) + rf([y]₄).)</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan semilinear (yang memelintir skalar melalui automorfisme gelanggang) berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01B, B23-01C; Pemakai: B23-05B–E, B23-06A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Modules and module homomorphisms).</p>
<h4>Kesalahan umum</h4>
<p>Mendefinisikan pemetaan dari modul hasil bagi atau modul siklik tanpa memeriksa apakah rumus pemetaan terdefinisi baik (independen terhadap pilihan wakil).</p>
</details>

<details>
<summary><h3>B. Pengujian terpisah atas gelanggang R vs subgelanggang</h3></summary>
<p><strong>ID:</strong> B23-05B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Pemetaan yang aditif selalu ℤ-linear, tetapi belum tentu R-linear bila skalarnya diperbesar dari ℤ ke R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan pemetaan ℤ-linear, ℝ-linear, dan ℂ-linear (atau k[x]-linear) pada himpunan yang sama.</p>
<h4>Poin bahasan</h4>
<p>• Aditivitas setara ℤ-linearitas; • Kegagalan R-linearitas pada skalar tak-bulat atau non-konstan; • Contoh konjugasi dan derivasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika R ⊆ S subgelanggang, maka setiap homomorfisme S-modul otomatis adalah homomorfisme R-modul, tetapi tidak sebaliknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Buktikan f aditif untuk memastikan ℤ-linearitas (melalui induksi n ≥ 0 dan f(−x) = −f(x)). 2. Untuk menguji S-linearitas, cek f(s·m) = s·f(m) untuk pembangun skalar s ∈ S \ R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Operator turunan D: ℝ[x] → ℝ[x], D(p) = p', bersifat ℝ-linear karena (ap + bq)' = ap' + bq' untuk a, b ∈ ℝ, tetapi tidak ℝ[x]-linear karena D(x·1) = 1 ≠ x·D(1) = 0. Latihan: Pada M = ℚ[√2], pemetaan σ(a + b√2) = a − b√2 adalah ℚ-linear; apakah ia ℚ[√2]-linear? (Kunci: Bukan, karena σ(√2·1) = −√2 ≠ √2·σ(1) = √2.)</p>
<h4>Batas Cakupan</h4>
<p>Analisis aksi k[x] yang membuat suatu operator T menjadi k[x]-linear pada Bab 18 menggantikan aksi biasa dengan aksi T.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02D, B23-05A; Pemakai: B23-18A. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §2; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap homomorfisme grup aditif pada R-modul otomatis menghormati perkalian skalar oleh seluruh R.</p>
</details>

<details>
<summary><h3>C. Komposisi dan isomorfisme R-modul</h3></summary>
<p><strong>ID:</strong> B23-05C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Komposisi dua pemetaan R-linear tetap R-linear, dan invers himpunan dari suatu bijeksi R-linear otomatis R-linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan komposisi dan invers dari bijeksi R-linear tetap mempertahankan struktur R-modul, serta mengidentifikasi isomorfisme M ≅ N.</p>
<h4>Poin bahasan</h4>
<p>• Bukti (g ∘ f)(x + ry) = (g ∘ f)(x) + r(g ∘ f)(y); • Bukti f⁻¹ bersifat R-linear bila f bijektif dan R-linear; • Simetri dan transitivitas relasi isomorfisme M ≅ N.</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme R-modul f: M → N disebut isomorfisme R-modul jika terdapat g: N → M (homomorfisme R-modul) dengan g ∘ f = id_M dan f ∘ g = id_N; ditulis M ≅_R N (atau M ≅ N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk invers bijeksi f: M → N, tulis x = f(u) dan y = f(v) sehingga u = f⁻¹(x), v = f⁻¹(y). 2. Hitung f(u + rv) = f(u) + rf(v) = x + ry. 3. Terapkan f⁻¹ ke kedua ruas untuk memperoleh f⁻¹(x + ry) = f⁻¹(x) + rf⁻¹(y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan f: ℤ → 3ℤ, f(k) = 3k, adalah isomorfisme ℤ-modul dengan invers g(3k) = k (meskipun tidak isomorfik sebagai gelanggang). Latihan: Tunjukkan bahwa f: ℤ/6ℤ → ℤ/2ℤ × ℤ/3ℤ oleh f([a]₆) = ([a]₂, [a]₃) adalah isomorfisme ℤ-modul dan tentukan f⁻¹([1]₂, [2]₃). (Kunci: f bijektif dan ℤ-linear oleh Teorema Sisa Tiongkok; f⁻¹([1]₂, [2]₃) = [5]₆.)</p>
<h4>Batas Cakupan</h4>
<p>Menyatakan M ≅ N selalu terikat pada gelanggang skalar R yang sama; dua modul bisa isomorfik atas ℤ tetapi tidak atas ℤ[x].</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-05A; Pemakai: B23-06B, B23-13D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa hanya bijektivitas himpunan atau hanya homomorfisme grup aditif tanpa memverifikasi kesesuaian aksi skalar untuk isomorfisme modul.</p>
</details>

<details>
<summary><h3>D. Modul Hom_R(M, N) dan peran kekomutatifan R</h3></summary>
<p><strong>ID:</strong> B23-05D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Himpunan semua pemetaan R-linear dari M ke N membentuk R-modul secara titik demi titik karena gelanggang R komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan penjumlahan dan perkalian skalar pada Hom_R(M, N), menunjukkan di mana kekomutatifan R digunakan, serta menghitung Hom_R(R, M).</p>
<h4>Poin bahasan</h4>
<p>• Operasi (f + g)(m) = f(m) + g(m) dan (rf)(m) = r·f(m); • Bukti rf ∈ Hom_R(M, N) memakai sr = rs; • Isomorfisme Hom_R(R, M) ≅ M.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hom_R(M, N) := {f: M → N | f homomorfisme R-modul}. Untuk R komutatif, Hom_R(M, N) adalah R-modul dengan (rf)(m) := rf(m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk membuktikan rf R-linear, hitung (rf)(sm) = r(f(sm)) = r(sf(m)) = (rs)f(m) = (sr)f(m) = s((rf)(m)). 2. Pemetaan Φ: Hom_R(R, M) → M, Φ(f) = f(1), mempunyai invers m ↦ (r ↦ rm), sehingga Hom_R(R, M) ≅ M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/4ℤ dan N = ℤ/6ℤ atas R = ℤ, setiap f ∈ Hom_ℤ(ℤ/4ℤ, ℤ/6ℤ) ditentukan oleh f([1]₄) = [c]₆ dengan 4[c]₆ = [0]₆, sehingga c ∈ {0, 3}; jadi Hom_ℤ(ℤ/4ℤ, ℤ/6ℤ) ≅ ℤ/2ℤ. Latihan: Tentukan Hom_ℤ(ℤ/5ℤ, ℤ/7ℤ) dan Hom_ℤ(ℤ, ℤ/6ℤ). (Kunci: Hom_ℤ(ℤ/5ℤ, ℤ/7ℤ) = {0} karena f([1]₅) harus berorde pembagi 5 dan 7; Hom_ℤ(ℤ, ℤ/6ℤ) ≅ ℤ/6ℤ.)</p>
<h4>Batas Cakupan</h4>
<p>Jika R tak-komutatif, (rf)(m) = rf(m) umumnya gagal menjadi R-homomorfisme sehingga Hom_R(M, N) hanya berupa grup abelian; di buku ini R komutatif sehingga selalu R-modul.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-05A, B23-05C; Pemakai: B23-13A, B23-16A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 (Proposisi 2 &amp; Latihan 9); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Modules and module homomorphisms).</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap nilai target m ∈ N dapat dipilih untuk f(1) dalam Hom_ℤ(ℤ/nℤ, N), padahal wajib memenuhi n·m = 0_N.</p>
</details>

<details>
<summary><h3>E. Endomorfisme dan struktur ℤ-modul Hom_ℤ</h3></summary>
<p><strong>ID:</strong> B23-05E</p>
<p><strong>Peran:</strong> pengayaan</p>
<p><strong>Catatan:</strong> Himpunan endomorfisme End_R(M) = Hom_R(M, M) membentuk gelanggang (umumnya tak-komutatif) terhadap penjumlahan dan komposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali struktur gelanggang End_R(M) beserta pemetaan skalar R → End_R(M) yang menafsirkan aksi modul sebagai representasi gelanggang.</p>
<h4>Poin bahasan</h4>
<p>• Penjumlahan dan komposisi di End_R(M); • Homomorfisme gelanggang λ: R → End_ℤ(M) melalui λ(r)(m) = rm; • Contoh End_ℤ(ℤ²) ≅ M₂(ℤ).</p>
<h4>Definisi &amp; notasi</h4>
<p>End_R(M) := Hom_R(M, M) adalah gelanggang beridentitas id_M terhadap penjumlahan titik demi titik dan perkalian berupa komposisi fungsi (g ∘ f).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa sifat distributif f ∘ (g + h) = f ∘ g + f ∘ h dan (g + h) ∘ f = g ∘ f + h ∘ f pada End_R(M). 2. Untuk M grup abelian, aksi r·m mendefinisikan homomorfisme gelanggang λ: R → End_ℤ(M) dengan citra masuk ke pusat jika R komutatif dan M = Rⁿ tidak mengharuskan End_R(M) komutatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: End_ℤ(ℤ/nℤ) ≅ ℤ/nℤ bersifat komutatif karena setiap endomorfisme ditentukan oleh f([1]) = [k]. Sebaliknya, End_ℤ(ℤ²) ≅ M₂(ℤ) bersifat tak-komutatif. Latihan: Tunjukkan bahwa untuk M = ℤ/2ℤ × ℤ/2ℤ atas ℤ, End_ℤ(M) isomorfik dengan M₂(𝔽₂) yang memiliki 16 unsur dan tak-komutatif. (Kunci: M adalah ruang vektor 𝔽₂ berdimensi 2 dan setiap ℤ-linear otomatis 𝔽₂-linear karena 1·m = m dan 0·m = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Teori representasi aljabar atau gelanggang endomorfisme umum berada di luar cakupan; di sini hanya menghubungkan definisi modul dengan End_ℤ(M).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02A, B23-05D; Pemakai: B23-18A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa karena R komutatif, maka End_R(M) pasti komutatif (salah untuk M = Rⁿ dengan n ≥ 2).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Kernel, citra, dan teorema isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Teorema homomorfisme grup aditif diperkuat dengan pemeriksaan aksi skalar sehingga kernel dan citra mewarisi struktur R-submodul secara utuh.</p>
<p><strong>Batas Bab:</strong> Membahas kernel, citra, uji injektivitas/surjektivitas, dan Teorema Isomorfisme Pertama, Kedua, Ketiga, serta Keempat (Korespondensi); barisan eksak panjang dan lemalema homologis dibahas pada Buku 26.</p>

<details>
<summary><h3>A. Kernel dan citra sebagai submodul</h3></summary>
<p><strong>ID:</strong> B23-06A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Untuk setiap pemetaan R-linear f: M → N, ker(f) adalah submodul M dan im(f) adalah submodul N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan ker(f) ≤ M dan im(f) ≤ N serta menghitung keduanya pada modul koordinat maupun modul hasil bagi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi ker(f) dan im(f); • Bukti penutupan skalar pada ker(f) dan im(f); • Uji injektivitas melalui ker(f) = {0}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme R-modul f: M → N, kernel didefinisikan oleh ker(f) := {m ∈ M | f(m) = 0_N} dan citra (image) didefinisikan oleh im(f) := {f(m) | m ∈ M}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk ker(f): 0_M ∈ ker(f); jika x, y ∈ ker(f) dan r ∈ R, maka f(x + ry) = f(x) + rf(y) = 0 + r·0 = 0. 2. Untuk im(f): f(0_M) = 0_N ∈ im(f); f(x) + rf(y) = f(x + ry) ∈ im(f). 3. Uji injektif: f injektif ⇔ ker(f) = {0_M}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk f: ℤ² → ℤ dengan f(a, b) = 4a − 6b, maka ker(f) = {(3k, 2k) | k ∈ ℤ} = ℤ(3, 2) dan im(f) = gcd(4, 6)ℤ = 2ℤ. Latihan: Tentukan ker(f) dan im(f) untuk pemetaan ℤ-linear f: ℤ² → ℤ/6ℤ, f(a, b) = [2a + 3b]₆. (Kunci: im(f) = ℤ/6ℤ karena f(−1, 1) = [1]₆; ker(f) = {(a, b) ∈ ℤ² | 2a + 3b ≡ 0 (mod 6)} = {(3u, 2v) | u, v ∈ ℤ}.)</p>
<h4>Batas Cakupan</h4>
<p>Berbeda dengan ruang vektor atas medan, im(f) ≅ M/ker(f) tidak menjamin adanya submodul komplemen K dengan M ≅ ker(f) ⊕ K.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03A, B23-05A; Pemakai: B23-06B, B23-16A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Submodules and quotient modules).</p>
<h4>Kesalahan umum</h4>
<p>Mengira ker(f) = {0} memaksa f memiliki invers kiri R-linear seperti pada ruang vektor; misalnya inklusi 2ℤ ↪ ℤ berkernel {0} tetapi tidak memiliki retraksi ℤ → 2ℤ.</p>
</details>

<details>
<summary><h3>B. Teorema Isomorfisme Pertama untuk modul</h3></summary>
<p><strong>ID:</strong> B23-06B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap homomorfisme R-modul f: M → N terfaktor secara tunggal melalui M/ker(f) ≅ im(f).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan dan menerapkan M/ker(f) ≅ im(f) untuk mengidentifikasi modul hasil bagi maupun modul siklik.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan terinduksi f̄(m + ker(f)) = f(m); • Bukti terdefinisi baik, R-linear, injektif, dan surjektif ke im(f); • Penerapan pada R/I dan modul koordinat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f: M → N homomorfisme R-modul dengan K = ker(f), maka pemetaan f̄: M/K → im(f) oleh f̄(m + K) = f(m) adalah isomorfisme R-modul: M/ker(f) ≅ im(f).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Konstruksi f: M → N yang surjektif ke N (atau ke target im(f)). 2. Hitung ker(f). 3. Terapkan M/ker(f) ≅ im(f) tanpa perlu membangun invers secara manual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan ev₀: k[x] → k dengan ev₀(p(x)) = p(0) adalah surjektif k[x]-linear (jika k dipandang sebagai k[x]-modul lewat x·c = 0) dengan ker(ev₀) = (x), sehingga k[x]/(x) ≅ k. Demikian pula f: ℤ² → ℤ/4ℤ, f(a, b) = [a + 2b]₄ surjektif dengan ker(f) = {(a, b) | a + 2b ≡ 0 (mod 4)} = ℤ(4, 0) + ℤ(2, 1), sehingga ℤ² / ⟨(4, 0), (2, 1)⟩ ≅ ℤ/4ℤ. Latihan: Gunakan Teorema Isomorfisme Pertama untuk menyederhanakan ℤ³ / ⟨(1, 0, 2), (0, 1, −3)⟩. (Kunci: Ambil f(a, b, c) = c − 2a + 3b ∈ ℤ; f surjektif dan ker(f) = ⟨(1, 0, 2), (0, 1, −3)⟩, sehingga hasil baginya ≅ ℤ.)</p>
<h4>Batas Cakupan</h4>
<p>Definisi formal aksi R pada M/K dirinci pada Bab 7; teorema di sini merujuk pada konstruksi koset yang dibenarkan di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-05C, B23-06A, B23-07A; Pemakai: B23-09A, B23-16B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 (Teorema 4); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa surjektivitas sebelum menyimpulkan M/ker(f) ≅ N (jika tidak surjektif, hasilnya hanya isomorfik dengan im(f), bukan seluruh N).</p>
</details>

<details>
<summary><h3>C. Teorema Isomorfisme Kedua (berlian)</h3></summary>
<p><strong>ID:</strong> B23-06C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Untuk dua submodul A, B ≤ M, berlaku (A + B)/B ≅ A/(A ∩ B).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan dan menghitung isomorfisme (A + B)/B ≅ A/(A ∩ B) melalui pembatasan proyeksi kanonik.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan φ: A → (A + B)/B dengan φ(a) = a + B; • Bukti surjektivitas dan ker(φ) = A ∩ B; • Penerapan pada ideal dan modul koordinat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A, B ≤ M, maka A + B dan A ∩ B adalah submodul M, serta (A + B)/B ≅ A/(A ∩ B) sebagai R-modul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan φ: A → (A + B)/B oleh φ(a) = a + B (komposisi inklusi A ↪ A + B dan proyeksi A + B ↠ (A + B)/B). 2. Setiap unsur (a + b) + B = a + B = φ(a) sehingga φ surjektif. 3. a ∈ ker(φ) ⇔ a ∈ B ⇔ a ∈ A ∩ B. 4. Terapkan Teorema Isomorfisme Pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ, ambil A = 4ℤ dan B = 6ℤ. Maka A + B = 2ℤ dan A ∩ B = 12ℤ, sehingga 2ℤ/6ℤ ≅ 4ℤ/12ℤ (keduanya berorde 3). Latihan: Di M = ℝ[x], ambil A = (x²) dan B = (x − 1). Hitung (A + B)/B dan A/(A ∩ B). (Kunci: Karena gcd(x², x − 1) = 1, A + B = ℝ[x] dan A ∩ B = (x²(x − 1)); keduanya berdimensi 1 atas ℝ sehingga ℝ[x]/(x − 1) ≅ (x²)/(x²(x − 1)) ≅ ℝ.)</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk semua modul atas gelanggang komutatif tanpa syarat Noetherian maupun batas berhingga.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04A, B23-04B, B23-06B; Pemakai: B23-06D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 (Teorema 4); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan A/(A + B) alih-alih (A + B)/B pada ruas kiri atau A ∩ B di pembilang ruas kanan.</p>
</details>

<details>
<summary><h3>D. Teorema Isomorfisme Ketiga (pembatalan hasil bagi bertingkat)</h3></summary>
<p><strong>ID:</strong> B23-06D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Jika K ≤ N ≤ M, maka N/K ≤ M/K dan (M/K)/(N/K) ≅ M/N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan dan menyederhanakan hasil bagi bertingkat (M/K)/(N/K) ≅ M/N saat K ≤ N ≤ M.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan proyeksi bertingkat ψ: M/K → M/N, ψ(m + K) = m + N; • Pemeriksaan terdefinisi baik menggunakan K ⊆ N; • Identifikasi ker(ψ) = N/K.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk rantai submodul K ≤ N ≤ M, terdapat isomorfisme R-modul kanonik (M/K)/(N/K) ≅ M/N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan K ⊆ N agar m₁ − m₂ ∈ K ⇒ m₁ − m₂ ∈ N sehingga ψ(m + K) = m + N terdefinisi baik. 2. ψ jelas surjektif R-linear. 3. m + K ∈ ker(ψ) ⇔ m ∈ N ⇔ m + K ∈ N/K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ, N = 4ℤ, K = 12ℤ (jelas 12ℤ ⊆ 4ℤ ⊆ ℤ), maka (ℤ/12ℤ)/(4ℤ/12ℤ) ≅ ℤ/4ℤ. Latihan: Sederhanakan (k[x]/(x³)) / ((x²)/(x³)) sebagai k[x]-modul. (Kunci: Karena (x³) ⊆ (x²) ⊆ k[x], hasil bagi bertingkat tersebut isomorfik dengan k[x]/(x²).)</p>
<h4>Batas Cakupan</h4>
<p>Syarat K ⊆ N mutlak diperlukan; jika K ⊈ N, N/K bukan submodul dari M/K.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-06B, B23-07A; Pemakai: B23-06E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 (Teorema 4); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat inklusi K ⊆ N sebelum membentuk (M/K)/(N/K).</p>
</details>

<details>
<summary><h3>E. Teorema Korespondensi (Isomorfisme Keempat)</h3></summary>
<p><strong>ID:</strong> B23-06E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Submodul dari M/K berkorespondensi satu-satu dengan submodul dari M yang memuat K, dengan menjaga inklusi, irisan, jumlah, dan hasil bagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan Teorema Korespondensi untuk mendaftarkan seluruh submodul dari M/K melalui submodul M di atas K.</p>
<h4>Poin bahasan</h4>
<p>• Bijeksi N ↦ N/K antara {N ≤ M | K ≤ N} dan {submodul dari M/K}; • Prapeta π⁻¹(L) untuk L ≤ M/K; • Pengawetan inklusi, irisan, dan jumlah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan proyeksi kanonik π: M → M/K, pemetaan N ↦ π(N) = N/K dan L ↦ π⁻¹(L) saling invers antara himpunan submodul M yang memuat K dan himpunan semua submodul M/K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Cari semua submodul N ≤ M yang memenuhi K ⊆ N ≤ M. 2. Petakan setiap N ke N/K untuk memperoleh daftar lengkap submodul M/K tanpa ada yang terlewat atau ganda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ dan K = 12ℤ, submodul ℤ yang memuat 12ℤ adalah dℤ dengan d | 12 (yaitu d ∈ {1, 2, 3, 4, 6, 12}). Jadi ℤ/12ℤ memiliki tepat 6 submodul: ℤ/12ℤ, 2ℤ/12ℤ, 3ℤ/12ℤ, 4ℤ/12ℤ, 6ℤ/12ℤ, dan {0}. Latihan: Daftarkan seluruh submodul dari k[x]/((x − 1)(x − 2)) sebagai k[x]-modul. (Kunci: Pembagi monik dari (x − 1)(x − 2) adalah 1, (x − 1), (x − 2), dan (x − 1)(x − 2); jadi ada 4 submodul.)</p>
<h4>Batas Cakupan</h4>
<p>Korespondensi hanya menangkap submodul M yang memuat K; submodul M yang tidak memuat K dipetakan ke (N + K)/K di M/K (banyak submodul berbeda bisa runtuh ke citra yang sama).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-06B, B23-06D; Pemakai: B23-09B, B23-15A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 (Teorema 4); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Submodules and quotient modules).</p>
<h4>Kesalahan umum</h4>
<p>Mengira pemetaan N ↦ π(N) injektif pada semua submodul M, bukan hanya pada submodul yang memuat K.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Modul hasil bagi dan aksi bebas wakil</h2></summary>
<p><strong>Catatan:</strong> Koset aditif M/K baru memperoleh aksi skalar R yang terdefinisi baik (independen terhadap wakil koset) bila K adalah R-submodul, bukan sekadar subgrup aditif.</p>
<p><strong>Batas Bab:</strong> Menelaah keterdefinisian baik aksi R pada M/K, proyeksi kanonik, sifat universal hasil bagi, serta contoh subgrup aditif yang gagal menjadi R-submodul.</p>

<details>
<summary><h3>A. Aksi skalar pada koset M/K dan bukti bebas wakil</h3></summary>
<p><strong>ID:</strong> B23-07A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Rumus r(m + K) := rm + K sah secara matematis tepat ketika rK ⊆ K untuk seluruh r ∈ R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan r(m + K) = rm + K terdefinisi baik jika dan hanya jika K stabil terhadap seluruh aksi skalar R.</p>
<h4>Poin bahasan</h4>
<p>• Grup hasil bagi aditif M/K; • Uji kebebasan wakil: m₁ + K = m₂ + K ⇒ rm₁ + K = rm₂ + K; • Verifikasi aksioma modul pada M/K.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk K ≤ M, himpunan koset M/K = {m + K | m ∈ M} dilengkapi (m₁ + K) + (m₂ + K) = (m₁ + m₂) + K dan r(m + K) = rm + K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan m₁ + K = m₂ + K, artinya m₁ − m₂ = k ∈ K. 2. Hitung rm₁ − rm₂ = r(m₁ − m₂) = rk. 3. Karena K submodul, rk ∈ K, sehingga rm₁ + K = rm₂ + K. 4. Keempat aksioma modul pada M/K diwariskan langsung dari M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℝ² atas ℝ, untuk K = ℝ(1, 2), ambil dua wakil koset yang sama: (3, 1) + K = (4, 3) + K (selisihnya (1, 2) ∈ K). Kalikan dengan r = 5: 5(3, 1) = (15, 5) dan 5(4, 3) = (20, 15); selisihnya (5, 10) = 5(1, 2) ∈ K sehingga kosetnya tetap sama. Latihan: Di ℤ² atas ℤ, dengan K = ℤ(2, 4), periksa apakah (1, 1) + K = (5, 9) + K dan bandingkan hasil kalinya dengan skalar r = −3. (Kunci: (5, 9) − (1, 1) = (4, 8) = 2(2, 4) ∈ K; −3(1, 1) = (−3, −3) dan −3(5, 9) = (−15, −27), selisihnya (−12, −24) = −6(2, 4) ∈ K.)</p>
<h4>Batas Cakupan</h4>
<p>Jika K hanya subgrup aditif tetapi bukan R-submodul, grup hasil bagi M/K tetap ada sebagai grup abelian (ℤ-modul), tetapi gagal menjadi R-modul dengan rumus r(m + K) = rm + K.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03A dan grup hasil bagi (Buku 12); Pemakai: B23-06B, B23-07B, B23-07C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 (Proposisi 3); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Submodules and quotient modules).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus r(m + K) = rm + K sebelum memeriksa bahwa K tertutup terhadap perkalian oleh semua skalar di R.</p>
</details>

<details>
<summary><h3>B. Kegagalan hasil bagi jika K hanya subgrup aditif</h3></summary>
<p><strong>ID:</strong> B23-07B</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Subgrup aditif K ⊂ M yang tidak stabil terhadap R menghasilkan ketergantungan pada pilihan wakil koset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonstruksi saksi kegagalan bebas wakil ketika K adalah subgrup aditif tetapi bukan R-submodul.</p>
<h4>Poin bahasan</h4>
<p>• Hubungan m + K = 0 + K untuk m ∈ K; • Keharusan rm ∈ K agar r(m + K) = r(0 + K) = 0 + K; • Contoh penyangkal pada ℝ sebagai ℝ-modul vs ℤ-subgrup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah subgrup aditif K ≤_ℤ M gagal mendefinisikan aksi R pada M/K jika terdapat r ∈ R dan k ∈ K dengan rk ∉ K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih k ∈ K \ {0} dan r ∈ R sehingga rk ∉ K. 2. Bandingkan wakil 0 dan k dari koset nol 0 + K = k + K. 3. Tunjukkan r·0 + K = K sedangkan r·k + K ≠ K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pandang M = ℝ sebagai ℝ-modul dan K = ℤ ⊂ ℝ sebagai subgrup aditif. Wakil 0 dan 1 berada dalam koset yang sama (0 + ℤ = 1 + ℤ). Jika diambil skalar r = 1/2 ∈ ℝ, maka (1/2)·0 + ℤ = ℤ, sedangkan (1/2)·1 + ℤ = 1/2 + ℤ ≠ ℤ. Jadi ℝ/ℤ tidak memiliki struktur ℝ-modul terinduksi! Latihan: Pada M = ℝ[x] atas ℝ[x], ambil K = ℝ (polinomial konstan). Tunjukkan saksi kegagalan aksi ℝ[x] pada ℝ[x]/ℝ. (Kunci: 0 + ℝ = 1 + ℝ, tetapi x·0 + ℝ = ℝ sedangkan x·1 + ℝ = x + ℝ ≠ ℝ.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini menguji kegagalan aksi kanonik r(m + K) = rm + K; tentu saja M/K masih tetap memiliki struktur ℤ-modul jika dipandang atas ℤ.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-07A, B23-03C; Pemakai: B23-09A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap grup hasil bagi M/K dari suatu R-modul M otomatis mewarisi aksi R tanpa syarat K submodul.</p>
</details>

<details>
<summary><h3>C. Proyeksi kanonik dan sifat universal modul hasil bagi</h3></summary>
<p><strong>ID:</strong> B23-07C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap homomorfisme R-modul f: M → N yang memusnahkan K (yakni K ⊆ ker(f)) terfaktor secara tunggal melalui proyeksi kanonik π: M → M/K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan dan menggunakan sifat universal hasil bagi untuk membangun pemetaan keluar dari M/K tanpa memeriksa ulang aksioma linearitas secara terpisah.</p>
<h4>Poin bahasan</h4>
<p>• Proyeksi kanonik π(m) = m + K; • Sifat universal: f: M → N dengan K ⊆ ker(f) menghasilkan f̄: M/K → N tunggal dengan f̄ ∘ π = f; • Aplikasi pada M/IM.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan π: M → M/K dengan π(m) = m + K disebut proyeksi kanonik; ia surjektif, R-linear, dan memiliki ker(π) = K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk mendefinisikan g: M/K → N, cukup bangun f: M → N yang R-linear terlebih dahulu. 2. Periksa f(k) = 0_N untuk tiap k ∈ K (atau cukup untuk para pembangun K). 3. Simpulkan f̄(m + K) := f(m) terdefinisi baik, R-linear, dan tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk mendefinisikan g: ℝ[x]/(x² + 1) → ℂ, definisikan f: ℝ[x] → ℂ oleh f(p(x)) = p(i). Karena f adalah ℝ[x]-linear (ketika ℂ dipandang sebagai ℝ[x]-modul dengan x·z = iz) dan f(x² + 1) = i² + 1 = 0, sifat universal menjamin g(p(x) + (x² + 1)) = p(i) terdefinisi baik dan tunggal. Latihan: Gunakan sifat universal hasil bagi untuk menunjukkan adanya pemetaan ℤ-linear tunggal g: ℤ²/⟨(2, 4)⟩ → ℤ/4ℤ yang memenuhi g((1, 0) + K) = [2]₄ dan g((0, 1) + K) = [1]₄. (Kunci: Definisikan f(a, b) = [2a + b]₄; cek f(2, 4) = [4 + 4]₄ = [0]₄, sehingga K ⊆ ker(f) dan g terinduksi tunggal.)</p>
<h4>Batas Cakupan</h4>
<p>Sifat universal ini berlaku untuk semua submodul K ≤ M; tidak mengandaikan M bebas atau K berhingga pembangun.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-07A, B23-06B; Pemakai: B23-15A, B23-16C. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1 (Teorema 1.7); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengecek nilai f(k) = 0 hanya pada satu unsur pembangun K lalu lupa memeriksa pembangun lainnya saat K dibangkitkan oleh lebih dari satu unsur.</p>
</details>

<details>
<summary><h3>D. Hasil bagi modul koordinat oleh submodul ideal I·Rⁿ</h3></summary>
<p><strong>ID:</strong> B23-07D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Modul hasil bagi Rⁿ / IRⁿ isomorfik dengan (R/I)ⁿ sebagai R-modul maupun (R/I)-modul, yang menjadi jembatan ke ruang vektor saat I maksimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan isomorfisme Rⁿ / IRⁿ ≅ (R/I)ⁿ dan menghitung citra koordinat modulo ideal I.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan proyeksi per komponen π_I: Rⁿ → (R/I)ⁿ; • Penentuan ker(π_I) = IRⁿ; • Struktur (R/I)-modul pada M/IM.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ideal I ⊆ R dan R-modul M, M/IM adalah (R/I)-modul dengan aksi (r + I)(m + IM) := rm + IM. Khususnya Rⁿ / IRⁿ ≅ (R/I)ⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan Φ: Rⁿ → (R/I)ⁿ oleh Φ(a₁, …, aₙ) = (a₁ + I, …, aₙ + I). 2. Φ jelas R-linear dan surjektif. 3. (a₁, …, aₙ) ∈ ker(Φ) ⇔ aᵢ ∈ I untuk tiap i ⇔ (a₁, …, aₙ) = ∑ aᵢeᵢ ∈ IRⁿ. 4. Terapkan Teorema Isomorfisme Pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk R = ℤ, I = 3ℤ, n = 2: ℤ² / 3ℤ² ≅ (ℤ/3ℤ)² = 𝔽₃², yang memiliki 9 unsur dan adalah ruang vektor berdimensi 2 atas 𝔽₃. Latihan: Untuk R = ℤ[x], I = (2, x), dan n = 3, tentukan isomorfisme dari ℤ[x]³ / I·ℤ[x]³ dan hitung banyaknya unsurnya. (Kunci: ℤ[x]/(2, x) ≅ 𝔽₂, sehingga ℤ[x]³ / I·ℤ[x]³ ≅ 𝔽₂³, memiliki 2³ = 8 unsur.)</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membangun perkakas Rⁿ/IRⁿ ≅ (R/I)ⁿ sebagai langkah langsung menuju pembuktian invariansi peringkat pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03E, B23-06B, B23-07C; Pemakai: B23-15A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Submodules and quotient modules); David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira IM·Rⁿ = I·Rⁿ hanya berlaku jika I utama; kenyataannya berlaku untuk sebarang ideal I karena I·Rⁿ = I×I×…×I.</p>
</details>

<details>
<summary><h3>E. Hasil bagi oleh submodul tunggal dan pemisahan komponen</h3></summary>
<p><strong>ID:</strong> B23-07E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Hasil bagi jumlah langsung (A ⊕ B)/(A' ⊕ B') selalu terurai menjadi (A/A') ⊕ (B/B') bila submodul yang dibagi terpisah sejajar komponennya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan (A ⊕ B)/(A' ⊕ B') ≅ (A/A') ⊕ (B/B') untuk A' ≤ A dan B' ≤ B, serta mengenali kapan hasil bagi tidak terpisah per komponen.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan (a, b) ↦ (a + A', b + B'); • Penentuan kernel = A' ⊕ B'; • Contoh submodul diagonal yang tidak terpisah per komponen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A' ≤ A dan B' ≤ B, maka (A ⊕ B)/(A' ⊕ B') ≅ (A/A') ⊕ (B/B').</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan f: A ⊕ B → (A/A') ⊕ (B/B') oleh f(a, b) = (a + A', b + B'). 2. Cek f surjektif dan R-linear. 3. Hitung ker(f) = {(a, b) | a ∈ A', b ∈ B'} = A' ⊕ B'.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (ℤ ⊕ ℤ)/(2ℤ ⊕ 3ℤ) ≅ (ℤ/2ℤ) ⊕ (ℤ/3ℤ) ≅ ℤ/6ℤ. Namun jika pembaginya adalah submodul diagonal K = ℤ(1, 1) ⊂ ℤ², K tidak berbentuk A' ⊕ B', dan ℤ²/K ≅ ℤ (melalui (a, b) ↦ a − b). Latihan: Sederhanakan (ℤ ⊕ ℤ/4ℤ) / (3ℤ ⊕ 2ℤ/4ℤ). (Kunci: ≅ (ℤ/3ℤ) ⊕ (ℤ/2ℤ) ≅ ℤ/6ℤ.)</p>
<h4>Batas Cakupan</h4>
<p>Pemisahan komponen ini hanya berlaku bila submodul pembagi berbentuk A' ⊕ B'; untuk submodul miring (seperti relasi kolom matriks), diperlukan reduksi atau Teorema Isomorfisme Pertama (Bab 17).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04E, B23-06B; Pemakai: B23-17B. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §3; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Memotong submodul miring K ⊆ A ⊕ B menjadi (K ∩ A) ⊕ (K ∩ B), padahal K ∩ A dan K ∩ B bisa nol sementara K ≠ {0}.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Generator dan kombinasi linear berhingga</h2></summary>
<p><strong>Catatan:</strong> Submodul yang dibangkitkan oleh suatu himpunan S berisi semua kombinasi linear berhingga atas R; banyaknya pembangun tidak otomatis menentukan peringkat bebas.</p>
<p><strong>Batas Bab:</strong> Membahas rentang (span) dari himpunan berhingga maupun tak-berhingga, modul terbangkit secara berhingga (finitely generated), serta perbedaan jumlah pembangun dengan dimensi.</p>

<details>
<summary><h3>A. Rentang dan kombinasi linear berhingga</h3></summary>
<p><strong>ID:</strong> B23-08A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Sekalipun himpunan pembangun S tak-berhingga, setiap unsur dalam ⟨S⟩ tetap berupa penjumlahan dengan suku tak-nol yang berhingga banyaknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan ⟨S⟩ sebagai himpunan semua R-kombinasi linear berhingga dan membuktikan kesetaraannya dengan irisan semua submodul yang memuat S.</p>
<h4>Poin bahasan</h4>
<p>• Kombinasi linear berhingga ∑_{i=1}^k rᵢsᵢ; • Bukti kesetaraan konstruktif vs irisan; • Kasus S = ∅ menghasilkan {0}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk S ⊆ M, submodul yang dibangkitkan oleh S adalah R·S = ⟨S⟩ := {∑_{i=1}^k rᵢsᵢ | k ≥ 0, rᵢ ∈ R, sᵢ ∈ S} (dengan k = 0 bernilai 0_M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tunjukkan himpunan kombinasi berhingga tertutup terhadap penjumlahan dan skalar R, serta memuat S. 2. Tunjukkan setiap submodul K yang memuat S wajib memuat seluruh kombinasi linear berhingga unsur S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℝ[x] atas ℝ, himpunan S = {1, x, x², …} membangkitkan seluruh ℝ[x] karena tiap polinomial berderajat berhingga adalah kombinasi linear berhingga dari suku-suku S (sedangkan deret pangkat ∑_{n=0}^∞ xⁿ tidak berada di ⟨S⟩). Latihan: Di ℤ², tentukan apakah (5, 7) berada dalam rentang S = {(1, 2), (2, 1)} atas ℤ. (Kunci: Pecahkan a(1, 2) + b(2, 1) = (5, 7) ⇒ a + 2b = 5 dan 2a + b = 7 ⇒ a = 3, b = 1 ∈ ℤ, jadi (5, 7) ∈ ⟨S⟩.)</p>
<h4>Batas Cakupan</h4>
<p>Kombinasi linear tak-berhingga memerlukan topologi/kelengkapan dan tidak didefinisikan dalam teori modul aljabar murni.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04A, B23-04C; Pemakai: B23-08B–E, B23-11A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Finitely generated modules).</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan penjumlahan tak-berhingga ketika menulis unsur dari ⟨S⟩ untuk S tak-berhingga.</p>
</details>

<details>
<summary><h3>B. Modul terbangkit berhingga (finitely generated)</h3></summary>
<p><strong>ID:</strong> B23-08B</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Modul M disebut terbangkit berhingga jika M = ⟨s₁, …, sₙ⟩ untuk sejumlah berhingga unsur, yang setara dengan adanya epimorfisme Rⁿ ↠ M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali modul terbangkit berhingga dan membuktikan kesetaraannya dengan eksistensi pemetaan R-linear surjektif dari Rⁿ ke M.</p>
<h4>Poin bahasan</h4>
<p>• Definisi himpunan pembangun berhingga; • Karakterisasi melalui surjeksi Rⁿ ↠ M; • Contoh modul yang tidak terbangkit berhingga (seperti ℚ atas ℤ).</p>
<h4>Definisi &amp; notasi</h4>
<p>R-modul M disebut terbangkit berhingga bila terdapat n ≥ 0 dan s₁, …, sₙ ∈ M sehingga M = Rs₁ + … + Rsₙ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika M = ⟨s₁, …, sₙ⟩, definisikan φ: Rⁿ → M dengan φ(r₁, …, rₙ) = ∑ rᵢsᵢ; φ jelas R-linear dan surjektif. 2. Sebaliknya, jika φ: Rⁿ ↠ M surjektif, ambil sᵢ = φ(eᵢ) sebagai pembangun M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul ℚ atas ℤ tidak terbangkit berhingga: andaikan ℚ = ⟨a₁/b₁, …, aₙ/bₙ⟩ dengan B = b₁b₂…bₙ ≠ 0, maka setiap kombinasi linear bulat memiliki penyebut pembagi B, sehingga 1/(2B) tidak mungkin tercapai. Latihan: Buktikan bahwa ideal (2, x) ⊂ ℤ[x] adalah ℤ[x]-modul terbangkit berhingga oleh 2 unsur, tetapi tidak dapat dibangkitkan oleh 1 unsur. (Kunci: Dibangkitkan oleh {2, x}; andaikan (2, x) = (d), maka d | 2 dan d | x di ℤ[x] memaksa d = ±1, padahal 1 ∉ (2, x).)</p>
<h4>Batas Cakupan</h4>
<p>Submodul dari modul terbangkit berhingga tidak selalu terbangkit berhingga bila R bukan gelanggang Noetherian; sifat keturunan ini dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08A, B23-06B; Pemakai: B23-08C, B23-16A, B23-17A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Finitely generated modules, Proposisi 2.3); David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap modul terbangkit berhingga bersifat bebas atau bahwa semua submodulnya juga pasti terbangkit berhingga atas sebarang gelanggang.</p>
</details>

<details>
<summary><h3>C. Pewarisan sifat terbangkit berhingga ke hasil bagi dan perluasan</h3></summary>
<p><strong>ID:</strong> B23-08C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Citra homomorfik dan hasil bagi dari modul terbangkit berhingga selalu terbangkit berhingga, demikian pula modul M jika N dan M/N keduanya terbangkit berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan pelestarian sifat terbangkit berhingga di bawah pemetaan surjektif dan perluasan modul.</p>
<h4>Poin bahasan</h4>
<p>• Pelestarian pembangun oleh f: M ↠ N; • Pengangkatan pembangun M/N ke M bersama pembangun N; • Ketidakwarisan otomatis ke submodul N ≤ M.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika N ≤ M dan baik N maupun M/N terbangkit berhingga, maka M terbangkit berhingga dengan banyak pembangun paling banyak |S_N| + |S_{M/N}|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan N = ⟨u₁, …, uₖ⟩ dan M/N = ⟨v̄₁, …, v̄ₘ⟩ dengan wakil vⱼ ∈ M. 2. Untuk sebarang m ∈ M, tulis m + N = ∑ rⱼ(vⱼ + N) ⇒ m − ∑ rⱼvⱼ ∈ N ⇒ m − ∑ rⱼvⱼ = ∑ sᵢuᵢ. 3. Jadi {u₁, …, uₖ, v₁, …, vₘ} membangkitkan M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℝ[x₁, x₂, …], gelanggang polinomial tak-berhingga variabel atas ℝ, ideal I = (x₁, x₂, …) tidak terbangkit berhingga meskipun M = R·1 terbangkit oleh 1 unsur! Ini contoh nyata M terbangkit berhingga dengan submodul I tidak terbangkit berhingga. Latihan: Misalkan N = 2ℤ ⊆ ℤ dan ℤ/2ℤ dibangkitkan oleh [1]₂. Tuliskan himpunan pembangun ℤ yang diperoleh dari prosedur pengangkatan di atas dan sederhanakan bila bisa. (Kunci: Prosedur memberi {2, 1}, yang langsung menyederhana ke {1}.)</p>
<h4>Batas Cakupan</h4>
<p>Kriteria kapan semua submodul dari modul terbangkit berhingga juga terbangkit berhingga adalah syarat Noetherian pada Buku 24.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08B, B23-07A; Pemakai: B23-17A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Finitely generated modules); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jika M terbangkit berhingga dan N ≤ M, maka N pasti terbangkit berhingga (salah atas gelanggang non-Noetherian).</p>
</details>

<details>
<summary><h3>D. Jumlah pembangun minimal bukan peringkat bebas</h3></summary>
<p><strong>ID:</strong> B23-08D</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Jumlah minimum pembangun μ(M) suatu modul tidak sama dengan konsep dimensi ruang vektor dan dapat berperilaku tidak aditif pada jumlah langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan jumlah pembangun minimal μ(M) dari peringkat modul bebas dan menghitung kasus di mana μ(M₁ ⊕ M₂) &lt; μ(M₁) + μ(M₂).</p>
<h4>Poin bahasan</h4>
<p>• Ketidaksamaan μ(M₁ ⊕ M₂) ≤ μ(M₁) + μ(M₂); • Kasus ketat μ(ℤ/2ℤ ⊕ ℤ/3ℤ) = 1 &lt; 1 + 1; • Himpunan pembangun minimal yang memiliki panjang berbeda pada modul yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bilangan μ(M) adalah kardinalitas terkecil dari himpunan pembangun M. Sebuah himpunan pembangun S disebut minimal (tak-terkurangi) bila tidak ada S' ⊊ S yang membangkitkan M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji apakah satu pembangun cukup untuk ℤ/mℤ ⊕ ℤ/nℤ: cukup bila gcd(m, n) = 1. 2. Bandingkan himpunan pembangun minimal berlainan ukuran pada ℤ: {1} berukuran 1, sedangkan {2, 3} berukuran 2 dan tak-terkurangi (karena ⟨2⟩ ≠ ℤ dan ⟨3⟩ ≠ ℤ)!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ, himpunan {2, 3} membangkitkan ℤ (sebab −1·2 + 1·3 = 1) dan tak-satu pun anggotanya bisa dibuang, padahal {1} membangkitkan ℤ dengan 1 unsur! Selain itu, μ(ℤ/2ℤ ⊕ ℤ/3ℤ) = μ(ℤ/6ℤ) = 1 karena dibangkitkan oleh ([1]₂, [1]₃). Latihan: Tunjukkan bahwa {6, 10, 15} adalah himpunan pembangun minimal dari ℤ yang berukuran 3. (Kunci: −1·6 − 1·10 + 1·15 = −1 ⇒ ⟨6, 10, 15⟩ = ℤ; namun ⟨6, 10⟩ = 2ℤ ≠ ℤ, ⟨6, 15⟩ = 3ℤ ≠ ℤ, ⟨10, 15⟩ = 5ℤ ≠ ℤ, sehingga tak ada unsur yang dapat dibuang.)</p>
<h4>Batas Cakupan</h4>
<p>Invariansi ukuran basis pada modul bebas memerlukan kebebasan linear, bukan sekadar minimalitas himpunan pembangun (Bab 11 dan 15).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08A, B23-04E; Pemakai: B23-11B, B23-14B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira himpunan pembangun yang tidak dapat diperkecil lagi (minimal/irredundant) otomatis menjadi basis atau selalu memiliki ukuran sama.</p>
</details>

<details>
<summary><h3>E. Ketergantungan keterbangkitan berhingga pada pilihan gelanggang skalar</h3></summary>
<p><strong>ID:</strong> B23-08E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Modul yang sama bisa tidak terbangkit berhingga atas subgelanggang R, namun menjadi terbangkit berhingga (bahkan siklik) atas gelanggang yang lebih besar S.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan keterbangkitan berhingga suatu modul saat gelanggang skalarnya diubah.</p>
<h4>Poin bahasan</h4>
<p>• M tidak terbangkit berhingga atas R vs terbangkit berhingga atas S ⊇ R; • Kasus ℚ atas ℤ vs ℚ atas ℚ; • Kasus k[x] atas k vs k[x] atas k[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika R ⊆ S dan M adalah S-modul, keterbangkitan berhingga atas R selalu menyiratkan keterbangkitan berhingga atas S, tetapi tidak sebaliknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika M = ∑_{i=1}^n Rsᵢ, maka M = ∑_{i=1}^n Ssᵢ karena R ⊆ S. 2. Sebaliknya, jika S sendiri tidak terbangkit berhingga sebagai R-modul, maka S sebagai S-modul (dibangkitkan oleh 1) tidak terbangkit berhingga sebagai R-modul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: k[x] sebagai k[x]-modul dibangkitkan oleh 1 unsur ({1}), tetapi sebagai k-modul (ruang vektor) ia berdimensi tak-berhingga dengan basis {1, x, x², …}. Demikian pula ℤ[1/2] atas ℤ[1/2] dibangkitkan oleh 1 unsur, tetapi atas ℤ ia tidak terbangkit berhingga. Latihan: Tentukan apakah ℂ[x] terbangkit berhingga sebagai ℝ[x]-modul dan sebagai ℝ-modul. (Kunci: ℂ[x] dibangkitkan oleh 2 unsur {1, i} atas ℝ[x] sehingga terbangkit berhingga sebagai ℝ[x]-modul, tetapi tidak terbangkit berhingga sebagai ℝ-modul karena berdimensi tak-berhingga atas ℝ.)</p>
<h4>Batas Cakupan</h4>
<p>Transisi sistematis antara modul atas k dan atas k[x] melalui operator linear menjadi topik utama Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02D, B23-08B; Pemakai: B23-18B. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Finitely generated modules).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut suatu himpunan "terbangkit berhingga" tanpa menyebutkan gelanggang skalarnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Modul siklik sebagai hasil bagi gelanggang skalar</h2></summary>
<p><strong>Catatan:</strong> Setiap modul siklik Rm adalah citra homomorfik dari gelanggang skalar R melalui pemetaan evaluasi r ↦ rm, sehingga isomorfik dengan R/Ann_R(m).</p>
<p><strong>Batas Bab:</strong> Membahas modul siklik R-modul, karakterisasi hasil bagi R/I, serta modul sederhana sebagai R/m untuk ideal maksimal; belum menyusun teori umum anihilator modul tak-siklik (Bab 10).</p>

<details>
<summary><h3>A. Pemetaan dari R ke Rm dan isomorfisme R/Ann(m)</h3></summary>
<p><strong>ID:</strong> B23-09A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Modul siklik yang dibangkitkan oleh satu unsur m selalu isomorfik dengan R/I untuk tepat satu ideal I = Ann_R(m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan setiap R-modul siklik M = Rm isomorfik dengan R/Ann_R(m) dan menentukan ideal I secara eksplisit.</p>
<h4>Poin bahasan</h4>
<p>• Definisi modul siklik M = Rm; • Pemetaan ev_m: R → M dengan ev_m(r) = rm; • Bukti ker(ev_m) = Ann_R(m) ideal dari R dan M ≅ R/Ann_R(m).</p>
<h4>Definisi &amp; notasi</h4>
<p>Modul M disebut siklik bila terdapat m ∈ M dengan M = Rm = {rm | r ∈ R}. Anihilator unsur m adalah Ann_R(m) := {r ∈ R | rm = 0_M}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan φ: R → M dengan φ(r) = rm. 2. φ adalah homomorfisme R-modul karena (r₁ + sr₂)m = r₁m + s(r₂m). 3. Karena M = Rm, φ surjektif. 4. ker(φ) = {r ∈ R | rm = 0} = Ann_R(m). 5. Oleh Teorema Isomorfisme Pertama, R/Ann_R(m) ≅ Rm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pandang M = ℤ/12ℤ atas R = ℤ dan m = [4]₁₂. Submodul siklik ℤ·[4]₁₂ = {[0], [4], [8]}. Pemetaan φ(r) = r[4]₁₂ memiliki ker(φ) = {r ∈ ℤ | 12 | 4r} = 3ℤ, sehingga ℤ·[4]₁₂ ≅ ℤ/3ℤ. Latihan: Untuk R = ℝ[x] dan M = ℝ[x]/(x² − 1), tentukan submodul siklik yang dibangkitkan oleh m = (x − 1) + (x² − 1) beserta ideal anihilatornya. (Kunci: Ann_{ℝ[x]}(m) = (x + 1), sehingga Rm ≅ ℝ[x]/(x + 1) ≅ ℝ.)</p>
<h4>Batas Cakupan</h4>
<p>Ketunggalan ideal I (bahwa R/I ≅ R/J sebagai R-modul memaksa I = J karena I = Ann_R(R/I)) dibahas pada B23-09C; perlu dicatat bahwa isomorfisma gelanggang R/I ≅ R/J saja tidak menjamin I = J.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03D, B23-06B; Pemakai: B23-09B–E, B23-10A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 &amp; §10.3; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul siklik harus memiliki anihilator nol (yaitu isomorfik dengan R); padahal R/I selalu siklik yang dibangkitkan oleh 1 + I.</p>
</details>

<details>
<summary><h3>B. Modul sederhana dan ideal maksimal</h3></summary>
<p><strong>ID:</strong> B23-09B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> R-modul tak-nol M sederhana (tidak punya submodul sejati tak-nol) jika dan hanya jika M ≅ R/𝔪 untuk suatu ideal maksimal 𝔪 ⊊ R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan karakterisasi modul sederhana atas gelanggang komutatif melalui ideal maksimal R.</p>
<h4>Poin bahasan</h4>
<p>• Mengapa modul sederhana pasti siklik; • Hubungan submodul R/I dengan ideal yang memuat I; • Penyetaraan kesederhanaan dengan kemaksimalan I.</p>
<h4>Definisi &amp; notasi</h4>
<p>R-modul M disebut sederhana (sederhana/tak-tereduksi) jika M ≠ {0} dan satu-satunya submodul dari M adalah {0} dan M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika M sederhana, pilih m ∈ M \ {0}. Karena {0} ≠ Rm ≤ M, kesederhanaan memaksa M = Rm, jadi M siklik ≅ R/I dengan I = Ann_R(m) ≠ R. 2. Menurut Teorema Korespondensi, R/I tidak punya submodul sejati tak-nol ⇔ tidak ada ideal J dengan I ⊊ J ⊊ R ⇔ I ideal maksimal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul ℤ/pℤ atas ℤ sederhana tepat bila p prima (karena pℤ maksimal di ℤ); sedangkan ℤ/6ℤ tidak sederhana karena memuat 2ℤ/6ℤ. Atas ℝ[x], ℝ[x]/(x² + 1) sederhana karena x² + 1 tak-tereduksi di ℝ[x] sehingga (x² + 1) maksimal. Latihan: Tentukan apakah ℝ[x]/(x² − 1) adalah ℝ[x]-modul sederhana. (Kunci: Bukan, karena (x² − 1) ⊊ (x − 1) ⊊ ℝ[x] sehingga (x − 1)/(x² − 1) submodul sejati tak-nol.)</p>
<h4>Batas Cakupan</h4>
<p>Tidak membuktikan keberadaan ideal maksimal untuk sebarang gelanggang tak-nol (yang bergantung pada Lema Zorn).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03B, B23-06E, B23-09A; Pemakai: B23-15A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ideal prima 𝔭 sudah cukup membuat R/𝔭 menjadi modul sederhana (contoh penyangkal: ℤ/(0) = ℤ memiliki submodul sejati 2ℤ).</p>
</details>

<details>
<summary><h3>C. Ketunggalan ideal pembagi pada isomorfisme R/I ≅ R/J</h3></summary>
<p><strong>ID:</strong> B23-09C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Dua modul siklik R/I dan R/J isomorfik sebagai R-modul jika dan hanya jika I = J.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan R/I ≅_R R/J memaksa I = J melalui invarian anihilator modul, serta membandingkannya dengan kasus bukan-R-modul.</p>
<h4>Poin bahasan</h4>
<p>• Bukti Ann_R(R/I) = I; • Pengawetan anihilator oleh isomorfisme R-modul; • Contoh penting: ketunggalan I hanya berlaku sebagai R-modul!</p>
<h4>Definisi &amp; notasi</h4>
<p>Anihilator modul M didefinisikan oleh Ann_R(M) := {r ∈ R | rm = 0 untuk semua m ∈ M}. Untuk M = R/I, Ann_R(R/I) = I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika r ∈ I, maka r(a + I) = ra + I = 0 + I untuk semua a ∈ R, sehingga I ⊆ Ann_R(R/I). 2. Jika r ∈ Ann_R(R/I), evaluasi pada 1 + I memberi r + I = 0 + I ⇒ r ∈ I. 3. Jika φ: R/I → R/J isomorfisme R-modul, maka r(x) = 0 ⇔ r(φ(x)) = 0, sehingga I = Ann_R(R/I) = Ann_R(R/J) = J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R = ℝ[x], modul siklik ℝ[x]/(x − 1) dan ℝ[x]/(x − 2) keduanya isomorfik dengan ℝ sebagai ruang vektor atas ℝ, tetapi TIDAK isomorfik sebagai ℝ[x]-modul karena anihilatornya berbeda: (x − 1) ≠ (x − 2). Latihan: Buktikan bahwa jika φ: ℤ/mℤ → ℤ/nℤ isomorfisme ℤ-modul (dengan m, n ≥ 1), maka m = n. (Kunci: Ann_ℤ(ℤ/mℤ) = mℤ dan Ann_ℤ(ℤ/nℤ) = nℤ; isomorfisme menyamakan mℤ = nℤ ⇒ m = n.)</p>
<h4>Batas Cakupan</h4>
<p>Ketunggalan I = J khusus untuk isomorfisme R-modul atas gelanggang R komutatif yang sama; sebagai grup aditif atau ruang vektor atas submedan, R/I dan R/J bisa isomorfik meski I ≠ J.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-05C, B23-09A; Pemakai: B23-10A, B23-10D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ℝ[x]/(x − 1) ≅ ℝ[x]/(x − 2) sebagai ℝ[x]-modul hanya karena keduanya berdimensi 1 atas ℝ.</p>
</details>

<details>
<summary><h3>D. Submodul dari modul siklik dan masalah non-siklik</h3></summary>
<p><strong>ID:</strong> B23-09D</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Submodul dari modul siklik tidak selalu siklik bila gelanggang R bukan PID; hanya atas PID setiap submodul dari modul siklik dijamin siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan contoh submodul tak-siklik dari modul siklik atas gelanggang polinomial dua peubah atau ℤ[x].</p>
<h4>Poin bahasan</h4>
<p>• Hubungan submodul R/I dengan ideal di atas I; • Contoh penyangkal: R = ℤ[x] dan N = (2, x) ⊂ R; • Mengapa tidak ada paradoks dengan kasus R = ℤ atau k[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap submodul dari R-modul siklik R/I berbentuk J/I untuk suatu ideal J dengan I ⊆ J ⊆ R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih gelanggang R yang memuat ideal bukan-utama J (misalnya ℤ[x] atau k[x, y]). 2. Pandang R sebagai R-modul siklik (dibangkitkan oleh 1). 3. Submodul J ⊂ R tidak dapat dibangkitkan oleh 1 unsur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = k[x, y] adalah k[x, y]-modul siklik (M = k[x, y]·1). Namun submodul N = (x, y) ⊂ M tidak siklik: andaikan (x, y) = k[x, y]·g, maka g membagi x dan y, memaksa g ∈ k×, padahal 1 ∉ (x, y). Latihan: Berikan contoh submodul sejati tak-siklik dari k[x, y]/(x²). (Kunci: Ambil N = (x, y)/(x²); pembangun x̄ dan ȳ tidak bisa direduksi menjadi 1 pembangun karena bila (x, y) = (g, x²), ruang vektor hasil bagi (x, y)/(x², xy, y²) atas k berdimensi 2 dengan basis x̄ dan ȳ, sedangkan citra (g, x²) modulo (x², xy, y²) hanya direntang oleh satu unsur ḡ sehingga berdimensi paling banyak 1 — kontradiksi.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian bahwa atas PID setiap submodul dari modul bebas/siklik berperingkat hingga selalu bebas/siklik dibahas pada teori PID (Buku 26 atau lanjutan).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-06E, B23-09A; Pemakai: B23-11E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 &amp; Bab 12 §12.1; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1.</p>
<h4>Kesalahan umum</h4>
<p>Menggeneralisasi sifat grup siklik ("setiap subgrup dari grup siklik adalah siklik") ke modul siklik atas sembarang gelanggang R.</p>
</details>

<details>
<summary><h3>E. Penguraian modul siklik oleh ideal koprima</h3></summary>
<p><strong>ID:</strong> B23-09E</p>
<p><strong>Peran:</strong> pengayaan</p>
<p><strong>Catatan:</strong> Jika I + J = R (koprima), Teorema Sisa Tiongkok menghasilkan isomorfisme R-modul R/(I ∩ J) ≅ R/I ⊕ R/J.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan Teorema Sisa Tiongkok untuk menguraikan modul siklik R/(I ∩ J) menjadi jumlah langsung dan sebaliknya.</p>
<h4>Poin bahasan</h4>
<p>• Syarat koprima I + J = R; • Pemetaan r + (I ∩ J) ↦ (r + I, r + J); • Syarat koprima untuk menyatukan R/I ⊕ R/J menjadi siklik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua ideal I, J ⊆ R disebut koprima (comaximal) bila I + J = R, yaitu terdapat a ∈ I dan b ∈ J dengan a + b = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan φ: R → R/I ⊕ R/J dengan φ(r) = (r + I, r + J). 2. ker(φ) = I ∩ J. 3. Jika a ∈ I, b ∈ J dengan a + b = 1, maka φ(bx + ay) = (x + I, y + J) sehingga φ surjektif. 4. Jadi R/(I ∩ J) ≅ R/I ⊕ R/J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R = ℝ[x], untuk I = (x − 1) dan J = (x − 2), berlaku (x − 1) − (x − 2) = 1 sehingga I + J = ℝ[x]. Maka ℝ[x]/((x − 1)(x − 2)) ≅ ℝ[x]/(x − 1) ⊕ ℝ[x]/(x − 2). Latihan: Uraikan ℝ[x]/(x³ − x) menjadi jumlah langsung tiga modul siklik dan temukan 1 pembangun sikliknya. (Kunci: x³ − x = x(x − 1)(x + 1) berfaktor koprima berpasangan, sehingga ≅ ℝ[x]/(x) ⊕ ℝ[x]/(x − 1) ⊕ ℝ[x]/(x + 1); pembangunnya adalah 1 + (x³ − x).)</p>
<h4>Batas Cakupan</h4>
<p>Jika I + J ≠ R (misalnya ℤ/2ℤ ⊕ ℤ/2ℤ), modul jumlah langsung tidak lagi siklik.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-06B, B23-09A, Teorema Sisa Tiongkok (Buku 17); Pemakai: B23-18D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.6 &amp; Bab 10 §10.3; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 1 (Operations on ideals, Proposisi 1.10).</p>
<h4>Kesalahan umum</h4>
<p>Mengira jumlah langsung dua modul siklik selalu siklik tanpa memeriksa syarat koprima pada anihilatornya.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Anihilator, torsi, dan gelanggang skalar efektif</h2></summary>
<p><strong>Catatan:</strong> Anihilator satu unsur berbeda dari anihilator seluruh modul; himpunan unsur torsi hanya dijamin membentuk submodul bila gelanggang skalar R adalah domain integral.</p>
<p><strong>Batas Bab:</strong> Membahas Ann_R(m), Ann_R(M), submodul torsi Tor_R(M) dengan hipotesis domain integral, modul setia (faithful), serta contoh kegagalan penutupan torsi saat R memiliki pembagi nol.</p>

<details>
<summary><h3>A. Anihilator unsur vs anihilator modul</h3></summary>
<p><strong>ID:</strong> B23-10A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Ann_R(M) = ⋂_{m ∈ M} Ann_R(m), dan untuk modul yang dibangkitkan oleh {m₁, …, mₙ}, berlaku Ann_R(M) = ⋂_{i=1}^n Ann_R(mᵢ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan Ann_R(m) dari Ann_R(M) dan menghitung Ann_R(M) melalui irisan anihilator para pembangun M.</p>
<h4>Poin bahasan</h4>
<p>• Definisi Ann_R(m) dan Ann_R(M); • Bukti keduanya adalah ideal R; • Rumus irisan pada himpunan pembangun {m₁, …, mₙ}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Anihilator unsur m ∈ M adalah Ann_R(m) = {r ∈ R | rm = 0}. Anihilator modul M adalah Ann_R(M) = {r ∈ R | rm = 0 untuk semua m ∈ M} = ⋂_{m ∈ M} Ann_R(m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika M = ⟨m₁, …, mₙ⟩, maka r ∈ Ann_R(M) ⇒ rmᵢ = 0 untuk tiap i. 2. Sebaliknya, jika rmᵢ = 0 untuk tiap i = 1, …, n, maka r(∑ sᵢmᵢ) = ∑ sᵢ(rmᵢ) = 0 (karena R komutatif), sehingga r ∈ Ann_R(M). 3. Jadi Ann_R(M) = ⋂_{i=1}^n Ann_R(mᵢ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/4ℤ ⊕ ℤ/6ℤ atas R = ℤ, unsur m₁ = ([1]₄, [0]) memiliki Ann_ℤ(m₁) = 4ℤ dan m₂ = ([0], [1]₆) memiliki Ann_ℤ(m₂) = 6ℤ. Jadi Ann_ℤ(M) = 4ℤ ∩ 6ℤ = kpk(4, 6)ℤ = 12ℤ, meskipun tidak ada unsur berorde 12 jika diganti ℤ/4ℤ ⊕ ℤ/2ℤ (yang anihilatornya 4ℤ). Latihan: Hitung Ann_{ℝ[x]}(M) untuk M = ℝ[x]/(x² − 1) ⊕ ℝ[x]/(x − 1)². (Kunci: Ann = (x² − 1) ∩ ((x − 1)²) = ((x − 1)²(x + 1)).)</p>
<h4>Batas Cakupan</h4>
<p>Untuk modul yang tidak terbangkit berhingga, Ann_R(M) tetap adalah ideal R, namun mungkin bernilai {0} meskipun tiap unsur memiliki anihilator tak-nol (misalnya ⨁_{n=1}^∞ ℤ/pⁿℤ atas ℤ).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03D, B23-09A, B23-09C; Pemakai: B23-10D, B23-18D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Latihan 7) &amp; §10.2; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jika setiap m ∈ M memenuhi Ann_R(m) ≠ {0}, maka Ann_R(M) pasti tak-nol (gagal pada ⨁_{k=1}^∞ ℤ/2^kℤ atas ℤ).</p>
</details>

<details>
<summary><h3>B. Unsur torsi dan submodul torsi atas domain integral</h3></summary>
<p><strong>ID:</strong> B23-10B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Atas domain integral R, himpunan semua unsur torsi Tor_R(M) membentuk R-submodul dari M karena perkalian dua skalar tak-nol tetap tak-nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan Tor_R(M) ≤ M bila R domain integral, serta membuktikan bahwa M/Tor_R(M) bersifat bebas torsi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi unsur torsi: Ann_R(m) ≠ {0}; • Bukti penutupan Tor_R(M) menggunakan ketiadaan pembagi nol di R; • Pembuktian Tor_R(M/Tor_R(M)) = {0}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur m ∈ M disebut unsur torsi jika terdapat r ∈ R \ {0} dengan rm = 0. Himpunan semua unsur torsi ditulis Tor_R(M) (atau T(M)). Modul M disebut bebas torsi jika Tor_R(M) = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. 0_M ∈ Tor_R(M) karena 1·0_M = 0_M (1 ≠ 0 pada domain). 2. Jika rm = 0 dan sn = 0 (r, s ≠ 0), maka (rs)(m + n) = s(rm) + r(sn) = 0, dan rs ≠ 0 karena R domain integral. 3. Jika t ∈ R \ {0} dan am = 0 (a ≠ 0), maka a(tm) = t(am) = 0, sehingga tm ∈ Tor_R(M).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ ⊕ ℤ/6ℤ atas domain R = ℤ, Tor_ℤ(M) = {0} ⊕ ℤ/6ℤ, dan hasil baginya M/Tor_ℤ(M) ≅ ℤ bersifat bebas torsi. Latihan: Buktikan bahwa M/Tor_R(M) selalu bebas torsi bila R domain integral. (Kunci: Jika r(m + Tor_R(M)) = 0 + Tor_R(M) untuk r ≠ 0, maka rm ∈ Tor_R(M), sehingga ada s ≠ 0 dengan s(rm) = (sr)m = 0; karena R domain, sr ≠ 0 ⇒ m ∈ Tor_R(M).)</p>
<h4>Batas Cakupan</h4>
<p>Teorema penguraian M ≅ M_bebas ⊕ Tor_R(M) hanya dijamin untuk modul terbangkit berhingga atas PID (dibahas di buku lanjutan), bukan atas sembarang domain integral.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03A, B23-10A, domain integral (Buku 17); Pemakai: B23-10C, B23-14A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Latihan 8) &amp; Bab 12 §12.1; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul bebas torsi atas domain integral pasti bebas (contoh penyangkal: ℚ atas ℤ bersifat bebas torsi tetapi tidak bebas; dan ideal (2, x) atas ℤ[x] bebas torsi tetapi tidak bebas).</p>
</details>

<details>
<summary><h3>C. Kegagalan submodul torsi saat R memiliki pembagi nol</h3></summary>
<p><strong>ID:</strong> B23-10C</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Bila R bukan domain integral, jumlah dua unsur torsi dapat menghasilkan unsur yang bukan unsur torsi, bahkan di dalam modul R itu sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonstruksi contoh penyangkal di mana himpunan unsur yang dimusnahkan skalar tak-nol gagal tertutup terhadap penjumlahan ketika R memiliki pembagi nol.</p>
<h4>Poin bahasan</h4>
<p>• Hubungan pembagi nol di R dengan unsur torsi pada M = R; • Saksi kegagalan penutupan pada R = ℤ/6ℤ dan M = ℤ/6ℤ; • Definisi alternatif unsur torsi atas gelanggang umum (menggunakan unsur reguler).</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur r ∈ R disebut pembagi nol jika r ≠ 0 dan terdapat s ≠ 0 dengan rs = 0. Unsur s ∈ R disebut unsur reguler (bukan pembagi nol) jika sx = 0 memaksa x = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil R = ℤ/6ℤ dan M = ℤ/6ℤ atas R. 2. [2] dan [3] masing-masing dimusnahkan oleh skalar tak-nol ([3]·[2] = [0] dan [2]·[3] = [0]). 3. Namun jumlahnya [2] + [3] = [5] adalah unit di ℤ/6ℤ, sehingga untuk tiap r ∈ ℤ/6ℤ, r·[5] = [0] memaksa r = [0]! Jadi [5] bukan unsur torsi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = R = ℤ/6ℤ atas ℤ/6ℤ, himpunan {m ∈ M | ∃ r ≠ 0, rm = 0} = {[0], [2], [3], [4]} bukan submodul karena [3] + [4] = [1] tidak termasuk di dalamnya. Latihan: Ulangi konstruksi saksi kegagalan serupa pada M = R = ℤ/10ℤ atas ℤ/10ℤ. (Kunci: [2] dimusnahkan oleh [5], [5] dimusnahkan oleh [2], tetapi [2] + [5] = [7] adalah unit di ℤ/10ℤ sehingga Ann([7]) = {[0]}.)</p>
<h4>Batas Cakupan</h4>
<p>Jika definisi torsi dibatasi hanya memakai pengali unsur reguler (bukan pembagi nol), himpunannya kembali tertutup, namun dalam konvensi buku ini torsi didefinisikan terutama atas domain integral.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-10B; Pemakai: B23-14C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Latihan 8); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan Tor_R(M) sebagai submodul untuk gelanggang komutatif sebarang tanpa mengasumsikan R adalah domain integral.</p>
</details>

<details>
<summary><h3>D. Modul setia dan penurunan ke gelanggang skalar efektif R/Ann(M)</h3></summary>
<p><strong>ID:</strong> B23-10D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap R-modul M secara alami menjadi (R/I)-modul untuk sebarang ideal I ⊆ Ann_R(M), dan menjadi modul setia atas R/Ann_R(M).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan struktur (R/Ann_R(M))-modul pada M dan membuktikan bahwa modul tersebut setia (anihilatornya nol).</p>
<h4>Poin bahasan</h4>
<p>• Definisi modul setia (faithful module): Ann_R(M) = {0}; • Aksi terinduksi (r + I)·m := rm untuk I ⊆ Ann_R(M); • Pembuktian Ann_{R/Ann_R(M)}(M) = {0}.</p>
<h4>Definisi &amp; notasi</h4>
<p>R-modul M disebut setia bila Ann_R(M) = {0}, yakni r·m = 0 untuk semua m ∈ M memaksa r = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika r₁ − r₂ ∈ I ⊆ Ann_R(M), maka (r₁ − r₂)m = 0 ⇒ r₁m = r₂m untuk semua m ∈ M, sehingga aksi (r + I)·m := rm terdefinisi baik. 2. Untuk I = Ann_R(M), jika (r + I)·m = 0 untuk semua m ∈ M, maka rm = 0 untuk semua m ∈ M ⇒ r ∈ Ann_R(M) = I ⇒ r + I = 0 + I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Grup abelian ℤ/4ℤ ⊕ ℤ/6ℤ sebagai ℤ-modul memiliki anihilator 12ℤ, sehingga ia tidak setia atas ℤ, namun menjadi modul setia atas ℤ/12ℤ. Latihan: Tentukan apakah M = ℚ/ℤ sebagai ℤ-modul bersifat setia, meskipun setiap unsurnya adalah unsur torsi. (Kunci: Ya, setia! Untuk sebarang n ∈ ℤ \ {0}, elemen m = 1/(2|n|) + ℤ memenuhi n·m = ±1/2 + ℤ ≠ 0, sehingga Ann_ℤ(ℚ/ℤ) = {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Penurunan ke R/Ann_R(M) sangat penting saat membuktikan ketakubahan peringkat melalui ideal maksimal maupun saat memandang ruang vektor atas R/𝔪.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-02D, B23-09C, B23-10A; Pemakai: B23-18D. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul torsi (yang setiap unsurnya beranihilator tak-nol) pasti tidak setia; ℚ/ℤ atas ℤ adalah contoh modul torsi penuh yang tetap setia.</p>
</details>

<details>
<summary><h3>E. Pembatasan vs pengubahan gelanggang skalar efektif pada modul nol dan torsi</h3></summary>
<p><strong>ID:</strong> B23-10E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Modul tak-nol bisa bebas torsi atas gelanggang besar atau atas R/Ann(M), tetapi sepenuhnya torsi atas R jika Ann_R(M) ≠ {0}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai ulang sifat torsi dan kesetiaan ketika gelanggang skalar diganti dari R ke R/Ann_R(M).</p>
<h4>Poin bahasan</h4>
<p>• Perubahan dari R-modul torsi menjadi R/Ann_R(M)-modul setia; • Contoh F₂² sebagai ℤ-modul (torsi, tidak setia) vs sebagai 𝔽₂-modul (bebas, setia); • Kapan R/Ann_R(M) menjadi medan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk M ≠ {0}, Ann_R(M) adalah ideal sejati (karena 1 ∉ Ann_R(M)), sehingga R/Ann_R(M) adalah gelanggang tak-nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung I = Ann_R(M). 2. Periksa struktur gelanggang R/I (apakah medan, domain, atau punya pembagi nol). 3. Evaluasi ulang sifat M sebagai (R/I)-modul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = ℤ/5ℤ × ℤ/5ℤ atas ℤ sepenuhnya torsi (5m = 0 untuk semua m) dan tidak bebas atas ℤ; namun Ann_ℤ(M) = 5ℤ, sehingga atas ℤ/5ℤ = 𝔽₅ ia menjadi ruang vektor bebas berdimensi 2 dan setia! Latihan: Jika M adalah ℝ[x]-modul dengan aksi x·m = 3m untuk semua m ∈ M ≠ {0}, tentukan gelanggang skalar efektifnya R/Ann_{ℝ[x]}(M) dan sifat M di atasnya. (Kunci: Ann_{ℝ[x]}(M) = (x − 3), sehingga gelanggang efektifnya ℝ[x]/(x − 3) ≅ ℝ dan M menjadi ruang vektor bebas atas ℝ.)</p>
<h4>Batas Cakupan</h4>
<p>Ide ini menghubungkan langsung bab anihilator dengan Bab 18 mengenai modul operator linear atas k[x].</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-10D, B23-09B; Pemakai: B23-18C, B23-18D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.2 &amp; Bab 12 §12.1; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan suatu modul "bebas" atau "torsi" secara mutlak tanpa menyebut gelanggang skalar yang sedang digunakan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Basis dan definisi modul bebas</h2></summary>
<p><strong>Catatan:</strong> Modul bebas adalah modul yang memiliki basis — yaitu himpunan bagian yang sekaligus membangkitkan modul dan bebas linear atas R, sehingga setiap unsur memiliki representasi koordinat berhingga yang tunggal.</p>
<p><strong>Batas Bab:</strong> Membahas definisi bebas linear, karakterisasi basis melalui ketunggalan koordinat dan jumlah langsung salinan R, serta contoh modul yang tidak bebas (baik bertorsi maupun bebas torsi).</p>

<details>
<summary><h3>A. Kebebasan linear atas gelanggang komutatif</h3></summary>
<p><strong>ID:</strong> B23-11A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Himpunan bagian B ⊆ M bebas linear atas R bila satu-satunya relasi kombinasi linear berhingga ∑_{i=1}^k rᵢbᵢ = 0 (dengan bᵢ berbeda) adalah r₁ = … = rₖ = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan kebebasan linear untuk himpunan berhingga maupun tak-berhingga di dalam R-modul dan menguji kebebasan linear pada contoh nyata.</p>
<h4>Poin bahasan</h4>
<p>• Definisi kebebasan linear himpunan berhingga dan tak-berhingga; • Perbedaan kondisi b₁, …, bₖ berbeda satu sama lain; • Himpunan {m} bebas linear ⇔ Ann_R(m) = {0}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan B ⊆ M disebut bebas linear atas R bila untuk tiap pilihan berhingga unsur berbeda b₁, …, bₖ ∈ B dan skalar r₁, …, rₖ ∈ R, persamaan r₁b₁ + … + rₖbₖ = 0_M memaksa r₁ = … = rₖ = 0_R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Susun persamaan ∑_{i=1}^k rᵢbᵢ = 0. 2. Selesaikan sistem persamaan di atas gelanggang R (hati-hati: jangan membagi oleh skalar yang bukan unit di R!). 3. Jika ada solusi (r₁, …, rₖ) ≠ (0, …, 0), maka B bergantung linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ² atas ℤ, himpunan B = {(2, 0), (0, 3)} bebas linear karena a(2, 0) + b(0, 3) = (0, 0) ⇒ 2a = 0 dan 3b = 0 ⇒ a = b = 0 di ℤ (walaupun B tidak membangkitkan ℤ²!). Sebaliknya, di M = ℤ/6ℤ atas ℤ/6ℤ, himpunan {[2]} bergantung linear karena [3]·[2] = [0] dengan [3] ≠ [0]. Latihan: Uji apakah B = {(1, 2), (2, 1)} bebas linear di (ℤ/6ℤ)² atas ℤ/6ℤ. (Kunci: Bergantung linear! Persamaan a(1,2)+b(2,1) = (0,0) ⇒ a+2b ≡ 0 dan 2a+b ≡ 0 (mod 6); pilih a = [2], b = [2], maka [2](1,2) + [2](2,1) = ([6], [6]) = ([0], [0]).)</p>
<h4>Batas Cakupan</h4>
<p>Kebebasan linear himpunan kosong ∅ dipenuhi secara hampa (vacuously true), sehingga ∅ adalah basis dari modul nol {0}.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08A, B23-10A; Pemakai: B23-11B–E, B23-14A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan {v₁, v₂} di R² bebas linear hanya karena kedua vektor tidak saling berkelipatan (gagal jika salah satu koordinat pembagi nol atau pada B = {(2, 0), (3, 0)} di ℤ²: 3(2, 0) − 2(3, 0) = (0, 0)!).</p>
</details>

<details>
<summary><h3>B. Basis sebagai himpunan pembangun yang bebas linear</h3></summary>
<p><strong>ID:</strong> B23-11B</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Himpunan B ⊆ M adalah basis R-modul M jika dan hanya jika setiap unsur m ∈ M dapat dinyatakan secara tunggal sebagai kombinasi linear berhingga unsur B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan kesetaraan antara definisi basis (pembangun + bebas linear) dan ketunggalan representasi koordinat berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Definisi basis dan modul bebas; • Bukti ketunggalan representasi ∑ r_b b; • Contoh basis standar Rⁿ dan basis non-standar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan B ⊆ M adalah basis dari R-modul M jika B membangkitkan M dan B bebas linear atas R. Modul M disebut modul bebas atas R jika M memiliki suatu basis B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Eksistensi representasi m = ∑ r_b b berasal dari sifat pembangun M = ⟨B⟩. 2. Ketunggalan: jika ∑ r_b b = ∑ s_b b (dengan penopang berhingga gabungan), maka ∑ (r_b − s_b)b = 0; kebebasan linear memaksa r_b = s_b untuk tiap b ∈ B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ², himpunan {(1, 1), (1, 2)} adalah basis ℤ-modul karena det([[1, 1], [1, 2]]) = 1 adalah unit di ℤ: untuk tiap (x, y) ∈ ℤ², (x, y) = (2x − y)(1, 1) + (y − x)(1, 2) secara tunggal. Sebaliknya, {(2, 0), (0, 3)} bebas linear tetapi bukan basis ℤ² karena (1, 0) tidak berada dalam rentangnya. Latihan: Buktikan bahwa {1, x − 1, (x − 1)²} adalah basis dari submodul polinomial berderajat ≤ 2 di ℤ[x] atas ℤ. (Kunci: Setiap ax² + bx + c = a(x − 1)² + (2a + b)(x − 1) + (a + b + c)·1 secara tunggal.)</p>
<h4>Batas Cakupan</h4>
<p>Berbeda dengan ruang vektor atas medan, himpunan bebas linear berhingga di Rⁿ berukuran n belum tentu adalah basis dari Rⁿ!</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08A, B23-11A; Pemakai: B23-11C, B23-12A, B23-13B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 (Teorema 6); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira n vektor bebas linear di Rⁿ otomatis membangkitkan Rⁿ seperti halnya di ruang vektor Fⁿ.</p>
</details>

<details>
<summary><h3>C. Karakterisasi modul bebas sebagai jumlah langsung salinan R</h3></summary>
<p><strong>ID:</strong> B23-11C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Modul M bebas dengan basis B jika dan hanya jika M = ⨁_{b ∈ B} Rb dengan setiap Rb ≅ R (sehingga M ≅ ⨁_{b ∈ B} R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan kesetaraan antara keberadaan basis B dan dekomposisi M ≅ ⨁_{b ∈ B} R.</p>
<h4>Poin bahasan</h4>
<p>• Bukti Rb ≅ R untuk b ∈ B; • Pembuktian jumlah langsung internal M = ⨁_{b ∈ B} Rb; • Kasus khusus basis berhingga: M ≅ Rⁿ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika B = {b₁, …, bₙ} adalah basis berhingga dari M, maka M = Rb₁ ⊕ … ⊕ Rbₙ ≅ Rⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika B basis, definisikan Φ: ⨁_{b ∈ B} R → M oleh Φ((r_b)_{b ∈ B}) = ∑_{b ∈ B} r_b b. 2. Karena M = ⟨B⟩, Φ surjektif. 3. Karena B bebas linear, ker(Φ) = {0}, sehingga Φ isomorfisme R-modul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gelanggang polinomial R[x] adalah R-modul bebas dengan basis tak-berhingga {1, x, x², …}, sehingga R[x] ≅ ⨁_{n=0}^∞ R. Latihan: Tunjukkan bahwa ideal I = 5ℤ ⊂ ℤ adalah ℤ-modul bebas berperingkat 1 dengan menuliskan basis dan isomorfismenya ke ℤ. (Kunci: Basis {5}; Φ: ℤ → 5ℤ oleh Φ(k) = 5k adalah isomorfisme ℤ-modul.)</p>
<h4>Batas Cakupan</h4>
<p>Karakterisasi ini memberi cara mendefinisikan modul bebas lewat jumlah langsung eksternal ⨁_{b ∈ B} R sebelum membuktikan invariansi kardinalitas B.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04D, B23-04E, B23-11B; Pemakai: B23-12A, B23-15B. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2 (Teorema 2.1); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul bebas berperingkat tak-berhingga sama dengan ∏_{n=1}^∞ R (padahal ∏_{n=1}^∞ ℤ bukan ℤ-modul bebas — fakta terkenal Baer–Specker).</p>
</details>

<details>
<summary><h3>D. Contoh modul tak-bebas: torsi dan penghalang pembagi</h3></summary>
<p><strong>ID:</strong> B23-11D</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Setiap modul bebas atas domain integral wajib bebas torsi; namun atas gelanggang tak-domain (seperti ℤ/6ℤ), modul bebas justru memiliki unsur yang dimusnahkan skalar tak-nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan modul tak-nol yang memiliki unsur torsi tidak bebas atas domain integral, sekaligus memberi contoh modul tak-bebas yang bebas torsi.</p>
<h4>Poin bahasan</h4>
<p>• Bukti R domain dan Tor_R(M) ≠ {0} ⇒ M tidak bebas; • Contoh ℤ/nℤ (n ≥ 2) tidak bebas atas ℤ; • Contoh ℚ tidak bebas atas ℤ (bebas torsi tetapi setiap 2 unsur bergantung linear dan tak siklik).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika R domain integral dan M bebas dengan basis B, maka r(∑ r_b b) = 0 (r ≠ 0) memaksa rr_b = 0 untuk tiap b ⇒ r_b = 0 ⇒ ∑ r_b b = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk membuktikan ℚ tidak bebas atas ℤ: tunjukkan setiap dua bilangan rasional a/b dan c/d memenuhi (bc)(a/b) − (ad)(c/d) = 0 sehingga bergantung linear, jadi basis paling banyak berukuran 1. 2. Namun ℚ tidak siklik atas ℤ, sehingga ukuran basis ≠ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul ℤ/6ℤ tidak bebas atas ℤ (karena [2] ≠ [0] namun 3·[2] = [0]), tetapi ℤ/6ℤ BEBAS berperingkat 1 atas dirinya sendiri ℤ/6ℤ dengan basis {[1]}! Latihan: Buktikan bahwa ideal I = (2, x) ⊂ ℤ[x] bersifat bebas torsi sebagai ℤ[x]-modul, tetapi bukan ℤ[x]-modul bebas. (Kunci: Bebas torsi karena ℤ[x] domain integral; namun dua unsur sebarang f, g ∈ I memenuhi g·f − f·g = 0 sehingga tidak ada basis berukuran ≥ 2, sementara (2, x) bukan ideal utama sehingga ukuran basis ≠ 1.)</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi modul bebas torsi namun tak-bebas menjadi modul projektif (seperti pada gelanggang Dedekind) dibahas pada Buku 26/lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-10B, B23-11A, B23-09D; Pemakai: B23-14D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul bebas torsi atas domain integral pasti adalah modul bebas (salah untuk ℚ atas ℤ dan ideal (2, x) atas ℤ[x]).</p>
</details>

<details>
<summary><h3>E. Submodul dari modul bebas tidak selalu bebas</h3></summary>
<p><strong>ID:</strong> B23-11E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Sifat "setiap submodul dari modul bebas adalah bebas" hanya dijamin atas PID; atas gelanggang umum seperti k[x, y] atau ℤ/4ℤ, submodul dari modul bebas bisa gagal menjadi bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyajikan dua jenis contoh penyangkal: submodul tak-bebas dari R¹ atas gelanggang non-PID dan atas gelanggang berpembagi nol.</p>
<h4>Poin bahasan</h4>
<p>• Penyangkal 1 (bukan PID): ideal (x, y) ⊂ k[x, y]; • Penyangkal 2 (punya pembagi nol): submodul 2ℤ/4ℤ ⊂ ℤ/4ℤ atas ℤ/4ℤ; • Mengapa kedua submodul ini tidak bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Submodul N ≤ F dari modul bebas F atas R gagal bebas bila N tidak memiliki basis atas R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pada R = ℤ/4ℤ, M = ℤ/4ℤ bebas (basis {[1]}), tetapi N = {[0], [2]} hanya memiliki 2 unsur sehingga kardinalitasnya bukan kelipatan |R| = 4 (modul bebas berperingkat ≥ 1 atas ℤ/4ℤ harus punya kelipatan 4 unsur!). 2. Pada R = k[x, y], N = (x, y) tidak dapat memiliki basis berukuran 1 (bukan ideal utama) maupun ≥ 2 (sebarang f, g ∈ N memenuhi (−g)f + f·g = 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul R = ℤ/6ℤ bebas atas ℤ/6ℤ, tetapi submodulnya N = {[0], [2], [4]} berorde 3 tidak bebas atas ℤ/6ℤ karena setiap elemennya dimusnahkan oleh [3] ≠ [0] dan |N| = 3 &lt; 6. Latihan: Tunjukkan bahwa submodul K = {(a, b) ∈ (ℤ/4ℤ)² | [2]a = [2]b = [0]} bukan (ℤ/4ℤ)-modul bebas. (Kunci: Setiap unsur K dimusnahkan oleh [2] ≠ [0] di ℤ/4ℤ, sehingga tidak ada himpunan bebas linear tak-kosong di K, padahal K ≠ {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian bahwa atas PID (seperti ℤ atau k[x]) setiap submodul dari modul bebas berperingkat hingga adalah bebas berperingkat ≤ n dirujuk ke buku lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-09D, B23-11D; Pemakai: B23-16A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 &amp; Bab 12 §12.1; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap submodul dari Rⁿ pasti bebas seperti subruang dari Fⁿ.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Konstruksi modul bebas dan sifat universal</h2></summary>
<p><strong>Catatan:</strong> Untuk sebarang himpunan indeks A (berhingga maupun tak-berhingga) dan gelanggang R, selalu dapat dibangun modul bebas F(A) dengan basis berkorespondensi satu-satu dengan A serta memenuhi sifat universal.</p>
<p><strong>Batas Bab:</strong> Membahas konstruksi F(A) = ⨁_{a ∈ A} R, penyisipan kanonik ι: A → F(A), sifat universal perluasan fungsi himpunan menjadi pemetaan R-linear tunggal, dan proyeksi koordinat.</p>

<details>
<summary><h3>A. Konstruksi F(A) melalui fungsi berpenopang berhingga</h3></summary>
<p><strong>ID:</strong> B23-12A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Modul bebas atas himpunan A dibangun sebagai himpunan fungsi f: A → R yang bernilai nol kecuali di berhingga banyak titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonstruksi modul bebas F(A) atas sebarang himpunan A dan membuktikan bahwa citra indikator δ_a membentuk basis F(A).</p>
<h4>Poin bahasan</h4>
<p>• Himpunan fungsi penopang berhingga R^(A); • Operasi penjumlahan dan skalar titik demi titik; • Fungsi karakteristik e_a = δ_a dan bukti ia basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan A, F(A) = R^(A) := {f: A → R | {a ∈ A | f(a) ≠ 0} berhingga}. Untuk tiap a ∈ A, e_a: A → R didefinisikan oleh e_a(a) = 1 dan e_a(b) = 0 untuk b ≠ a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Setiap f ∈ F(A) memiliki penopang S = {a ∈ A | f(a) ≠ 0} berhingga, sehingga f = ∑_{a ∈ S} f(a)e_a (membuktikan ⟨{e_a}⟩ = F(A)). 2. Jika ∑_{i=1}^k rᵢe_{aᵢ} = 0 (fungsi nol), evaluasi pada aⱼ memberi rⱼ = 0 (membuktikan kebebasan linear).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika A = {x, y, z} dan R = ℤ, fungsi f dengan f(x) = 3, f(y) = −2, f(z) = 0 direpresentasikan oleh 3e_x − 2e_y ∈ F(A) ≅ ℤ³. Jika A = {0, 1, 2, …} = ℕ₀, F(ℕ₀) isomorfik dengan gelanggang polinomial R[t] melalui e_n ↦ tⁿ. Latihan: Untuk A = {p, q} dan R = ℤ/5ℤ, tuliskan unsur f ∈ F(A) dengan f(p) = [4], f(q) = [2] sebagai kombinasi linear basis dan hitung [3]f + [2]e_q. (Kunci: f = [4]e_p + [2]e_q; [3]f + [2]e_q = [2]e_p + [3]e_q.)</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi tidak bergantung pada apakah A berhingga atau tak-berhingga, maupun apakah R = {0} (jika R = {0}, e_a = 0 dan F(A) = {0}).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04E, B23-11B, B23-11C; Pemakai: B23-12B, B23-16A. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2 (Teorema 2.1); David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan ∑_{a ∈ A} r_a e_a tanpa syarat hanya berhingga banyak r_a yang tak-nol ketika A tak-berhingga.</p>
</details>

<details>
<summary><h3>B. Sifat universal modul bebas</h3></summary>
<p><strong>ID:</strong> B23-12B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap fungsi himpunan g: A → M ke sebarang R-modul M meluas secara tunggal menjadi homomorfisme R-modul G: F(A) → M dengan G(e_a) = g(a).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan sifat universal modul bebas dan menggunakannya untuk membangun pemetaan R-linear dari F(A) ke sebarang modul M tanpa uji linearitas ulang.</p>
<h4>Poin bahasan</h4>
<p>• Inklusi himpunan ι: A → F(A), ι(a) = e_a; • Definisi G(∑ r_a e_a) := ∑ r_a g(a); • Bukti keterdefinisian baik, R-linearitas, dan ketunggalan G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan (F(A), ι) memenuhi sifat universal: untuk tiap R-modul M dan setiap fungsi himpunan g: A → M, terdapat tepat satu homomorfisme R-modul G: F(A) → M sehingga G ∘ ι = g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena {e_a} basis F(A), setiap f ∈ F(A) ditulis tunggal sebagai ∑ r_a e_a, sehingga rumus G(f) = ∑ r_a g(a) terdefinisi baik. 2. G(f₁ + sf₂) = ∑ (r₁,a + sr₂,a)g(a) = G(f₁) + sG(f₂). 3. Sebarang G' yang memenuhi G'(e_a) = g(a) wajib memenuhi G'(∑ r_a e_a) = ∑ r_a g(a) = G(f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = {u, v}, R = ℤ, dan M = ℤ/6ℤ, fungsi g(u) = [2]₆ dan g(v) = [5]₆ langsung menginduksi homomorfisme ℤ-modul tunggal G: ℤ² → ℤ/6ℤ oleh G(a, b) = [2a + 5b]₆ tanpa syarat kecocokan apa pun pada g(u), g(v)! Latihan: Gunakan sifat universal untuk mendefinisikan G: ℝ[x] → ℝ dengan G(xⁿ) = 2ⁿ untuk semua n ≥ 0, dan hitung G(x² − 3x + 1). (Kunci: G(p) = p(2) terinduksi tunggal oleh basis {1, x, x², …}; G(x² − 3x + 1) = 4 − 6 + 1 = −1.)</p>
<h4>Batas Cakupan</h4>
<p>Berbeda dengan pemetaan keluar dari hasil bagi M/K (yang menuntut K ⊆ ker(f)), pemetaan keluar dari modul bebas F(A) dapat memilih nilai g(a) ∈ M secara sepenuhnya bebas.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-12A, B23-05A; Pemakai: B23-12C, B23-13A, B23-16A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 (Teorema 6); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menerapkan sifat universal bebas pada himpunan pembangun S yang TIDAK bebas linear (di mana pemilihan g(s) secara sembarang menghasilkan kontradiksi).</p>
</details>

<details>
<summary><h3>C. Ketunggalan modul bebas hingga isomorfisme dan penyajian modul sebagai hasil bagi bebas</h3></summary>
<p><strong>ID:</strong> B23-12C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap R-modul M adalah citra homomorfik dari suatu modul bebas F(A) sehingga isomorfik dengan F(A)/K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan setiap R-modul isomorfik dengan hasil bagi modul bebas F(A)/ker(π) dengan memilih A sebagai himpunan pembangun M.</p>
<h4>Poin bahasan</h4>
<p>• Pemilihan himpunan pembangun A ⊆ M (misalnya A = M); • Pemetaan surjektif F(A) ↠ M dari sifat universal; • Jembatan menuju teori generator dan relasi (Bab 16).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan pembangun S dari M, pemetaan kanonik π: F(S) → M yang ditentukan oleh π(e_s) = s adalah epimorfisme R-modul, sehingga M ≅ F(S)/ker(π).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil inklusi himpunan g: S ↪ M. 2. Terapkan sifat universal B23-12B untuk memperoleh π: F(S) → M. 3. Karena S membangkitkan M, setiap m ∈ M berbentuk ∑ rᵢsᵢ = π(∑ rᵢe_{sᵢ}), sehingga π surjektif. 4. Terapkan Teorema Isomorfisme Pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/4ℤ ⊕ ℤ/6ℤ dengan pembangun S = {u = ([1], [0]), v = ([0], [1])}, pemetaan π: ℤ² → M dengan π(e_u) = u, π(e_v) = v surjektif dengan ker(π) = 4ℤ ⊕ 6ℤ, sehingga M ≅ ℤ²/(4ℤ ⊕ 6ℤ). Latihan: Tuliskan R = k[x]-modul M = k[x]/(x² + 1) ⊕ k sebagai hasil bagi dari k[x]² dengan menentukan π dan ker(π) (di mana k dipandang sebagai k[x]-modul lewat x·c = 0). (Kunci: π(f, g) = (f + (x² + 1), g(0)), ker(π) = (x² + 1) ⊕ (x).)</p>
<h4>Batas Cakupan</h4>
<p>Analisis mendalam tentang struktur ker(π) sebagai modul relasi dibahas secara penuh pada Bab 16 dan 17.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-12B, B23-06B; Pemakai: B23-16A, B23-17A. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2 (Akibat 2.2); Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena M ≅ F(S)/K, maka M sendiri adalah modul bebas.</p>
</details>

<details>
<summary><h3>D. Sifat pemisahan (splitting) pemetaan surjektif ke modul bebas</h3></summary>
<p><strong>ID:</strong> B23-12D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap epimorfisme R-modul p: M ↠ F ke modul bebas F selalu terbelah (splits): terdapat s: F → M dengan p ∘ s = id_F sehingga M ≅ ker(p) ⊕ F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan sifat proyeksi bebas (lifting) bahwa surjeksi ke modul bebas memiliki invers kanan R-linear dan menghasilkan jumlah langsung M ≅ ker(p) ⊕ F.</p>
<h4>Poin bahasan</h4>
<p>• Pemilihan prapeta untuk tiap unsur basis B dari F; • Pembangunan s: F → M melalui sifat universal; • Bukti M = ker(p) ⊕ im(s) ≅ ker(p) ⊕ F.</p>
<h4>Definisi &amp; notasi</h4>
<p>Epimorfisme p: M ↠ F disebut terbelah (split) jika terdapat homomorfisme R-modul s: F → M (disebut penampang/section) dengan p ∘ s = id_F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan B basis F. Untuk tiap b ∈ B, karena p surjektif, pilih m_b ∈ M dengan p(m_b) = b. 2. Sifat universal memberi s: F → M dengan s(b) = m_b. 3. p(s(b)) = p(m_b) = b untuk semua b ∈ B ⇒ p ∘ s = id_F. 4. Untuk tiap m ∈ M, tulis m = (m − s(p(m))) + s(p(m)) ∈ ker(p) + im(s) dan cek ker(p) ∩ im(s) = {0}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk p: ℤ² → ℤ dengan p(a, b) = 2a + 3b (surjektif karena p(−1, 1) = 1), pilih s(1) = (−1, 1) sehingga s(k) = (−k, k). Maka p(s(k)) = −2k + 3k = k, dan ker(p) = ℤ(3, −2), sehingga ℤ² = ℤ(3, −2) ⊕ ℤ(−1, 1). Sebaliknya, surjeksi ℤ ↠ ℤ/2ℤ TIDAK terbelah karena target ℤ/2ℤ bukan modul bebas! Latihan: Cari penampang s: ℤ → ℤ² untuk p(a, b) = 3a − 5b dan nyatakan (4, 1) sebagai jumlah unsur di ker(p) dan im(s). (Kunci: p(2, 1) = 1 ⇒ s(k) = (2k, k); p(4, 1) = 7 ⇒ s(7) = (14, 7), sehingga (4, 1) = (−10, −6) + (14, 7) dengan (−10, −6) = −2(5, 3) ∈ ker(p).)</p>
<h4>Batas Cakupan</h4>
<p>Perhatikan bahwa pemetaan terbelah ke modul bebas memaksa kodomain bebas (bukan domain); barisan eksak dan modul projektif umum dibahas pada Buku 26.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-12B, B23-04D; Pemakai: B23-15A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.5 (sebagai sifat dasar bebas tanpa teori umum barisan eksak); Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pemetaan surjektif F ↠ N dari modul bebas F ke modul sebarang N juga pasti terbelah (salah: ℤ ↠ ℤ/2ℤ tidak terbelah).</p>
</details>

<details>
<summary><h3>E. Proyeksi koordinat dan fungsi linear pada modul bebas</h3></summary>
<p><strong>ID:</strong> B23-12E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Setiap unsur basis b ∈ B pada F(B) memunculkan fungsional koordinat b*: F(B) → R yang R-linear dan memenuhi b*(b') = δ_{b, b'}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan fungsional koordinat b* dan menggunakannya untuk mengekstrak koefisien tunggal dari kombinasi linear di modul bebas.</p>
<h4>Poin bahasan</h4>
<p>• Fungsional koordinat b*: F(B) → R; • Rumus rekonstruksi f = ∑_{b ∈ B} b*(f)·b; • Contoh pada Rⁿ dan R[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis B dari F, fungsional koordinat ke-b adalah homomorfisme R-modul π_b: F → R yang ditentukan oleh π_b(b) = 1 dan π_b(b') = 0 untuk b' ≠ b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan sifat universal B23-12B untuk memetakan b ↦ 1 dan b' ↦ 0 ke modul R. 2. Untuk f = ∑ r_c c ∈ F, hitung π_b(f) = ∑ r_c π_b(c) = r_b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ² dengan basis non-standar B = {u = (1, 1), v = (1, 2)}, fungsional koordinat π_u(x, y) = 2x − y dan π_v(x, y) = y − x memenuhi π_u(u) = 1, π_u(v) = 0, π_v(u) = 0, π_v(v) = 1. Latihan: Tentukan fungsional koordinat π_u dan π_v untuk basis B = {u = (2, 1), v = (1, 1)} di ℤ². (Kunci: det = 1; π_u(x, y) = x − y dan π_v(x, y) = −x + 2y.)</p>
<h4>Batas Cakupan</h4>
<p>Modul dual F* = Hom_R(F, R) untuk basis tak-berhingga tidak isomorfik dengan F (sebab F* ≅ ∏ R sedangkan F ≅ ⨁ R); teori dualitas lengkap berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-12B, B23-05D; Pemakai: B23-13B, B23-15A. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira modul bebas berbasis tak-berhingga B isomorfik dengan dualnya Hom_R(F(B), R) (gagal karena ⨁_{n ∈ ℕ} R ≠ ∏_{n ∈ ℕ} R).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Pemetaan modul bebas dan matriks atas gelanggang</h2></summary>
<p><strong>Catatan:</strong> Setiap homomorfisme R-modul antara modul bebas berperingkat hingga Rⁿ → Rᵐ direpresentasikan secara tunggal oleh matriks m × n atas R, tetapi keterbalikan matriks ditentukan oleh apakah determinannya unit di R, bukan sekadar tak-nol.</p>
<p><strong>Batas Bab:</strong> Membahas representasi matriks dari Hom_R(Rⁿ, Rᵐ), komposisi sebagai perkalian matriks, matriks adjugat/kofaktor, serta kriteria GL_n(R) melalui det(A) ∈ R×.</p>

<details>
<summary><h3>A. Korespondensi Hom_R(Rⁿ, Rᵐ) dan matriks M_{m×n}(R)</h3></summary>
<p><strong>ID:</strong> B23-13A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Kolom ke-j dari matriks representasi A untuk f: Rⁿ → Rᵐ adalah koordinat citra f(eⱼ) dalam basis standar Rᵐ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membangun bijeksi R-linear antara Hom_R(Rⁿ, Rᵐ) dan ruang matriks M_{m×n}(R) serta menghitung citra vektor oleh matriks.</p>
<h4>Poin bahasan</h4>
<p>• Kolom matriks A = [f(e₁) | … | f(eₙ)]; • Evaluasi f(x) = Ax pada vektor kolom x ∈ Rⁿ; • Isomorfisme Hom_R(Rⁿ, Rᵐ) ≅ M_{m×n}(R).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f ∈ Hom_R(Rⁿ, Rᵐ), matriks standar [f] = (a_{ij}) ∈ M_{m×n}(R) didefinisikan oleh f(eⱼ) = ∑_{i=1}^m a_{ij} e'_i untuk tiap j = 1, …, n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung f(e₁), …, f(eₙ) di Rᵐ. 2. Susun vektor-vektor kolom tersebut berurutan menjadi matriks m × n. 3. Sebaliknya, setiap matriks A ∈ M_{m×n}(R) mendefinisikan f_A(x) = Ax yang R-linear karena R komutatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan ℤ-linear f: ℤ² → ℤ³ oleh f(x, y) = (2x − y, 3y, x + 4y) memiliki f(1, 0) = (2, 0, 1) dan f(0, 1) = (−1, 3, 4), sehingga matriksnya berukuran 3 × 2: [[2, −1], [0, 3], [1, 4]]. Latihan: Tentukan matriks dari f: (ℤ/5ℤ)³ → (ℤ/5ℤ)² oleh f(x, y, z) = ([2x + 4y + z], [3x + 2z]) dan hitung f([1], [2], [3]). (Kunci: Matriks = [[2, 4, 1], [3, 0, 2]]; f([1], [2], [3]) = ([2+8+3], [3+0+6]) = ([3], [4]).)</p>
<h4>Batas Cakupan</h4>
<p>Representasi matriks memerlukan basis tertentu pada domain dan kodomain; untuk modul yang bukan bebas, tidak ada matriks tunggal atas R.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-05D, B23-12B, B23-12E; Pemakai: B23-13B–E, B23-17A. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1–§14.2; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4 &amp; Bab XIII.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan citra f(eⱼ) sebagai baris ke-j alih-alih kolom ke-j pada konvensi vektor kolom Ax.</p>
</details>

<details>
<summary><h3>B. Komposisi pemetaan dan perubahan basis matriks</h3></summary>
<p><strong>ID:</strong> B23-13B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Komposisi pemetaan R-linear g ∘ f berkorespondensi eksak dengan hasil kali matriks [g][f] atas gelanggang R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan [g ∘ f] = [g][f] atas gelanggang komutatif R serta menuliskan matriks terhadap basis bebas non-standar.</p>
<h4>Poin bahasan</h4>
<p>• Bukti kesesuaian komposisi dengan perkalian matriks; • Matriks perubahan basis P atas R; • Pengaruh perubahan basis pada matriks pemetaan: B = Q⁻¹AP.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f: Rⁿ → Rᵐ dan g: Rᵐ → Rᵖ R-linear, maka [g ∘ f] = [g][f] ∈ M_{p×n}(R). Untuk endomorfisme Rⁿ → Rⁿ dengan perubahan basis P ∈ GL_n(R), matriks barunya adalah P⁻¹AP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung (g ∘ f)(eⱼ) = g(∑_k a_{kj} e'_k) = ∑_k a_{kj} (∑_i b_{ik} e''_i) = ∑_i (∑_k b_{ik} a_{kj}) e''_i. 2. Identifikasi entri (i, j) dari [g ∘ f] tepat sebagai entri (i, j) dari [g][f].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ², jika f(x, y) = (x + 2y, 3x + y) dengan matriks A = [[1, 2], [3, 1]] dan basis baru B = {u = (1, 1), v = (1, 2)} (matriks transisi P = [[1, 1], [1, 2]], P⁻¹ = [[2, −1], [−1, 1]]), maka f(u) = (3, 4) = 2u + v dan f(v) = (5, 5) = 5u + 0v, sehingga matriksnya relatif terhadap B adalah P⁻¹AP = [[2, 5], [1, 0]]. Latihan: Hitung [g ∘ f] untuk f(x, y) = (2x + y, x − y) dan g(u, v) = (u + 3v, 2u) atas ℤ/5ℤ. (Kunci: [g][f] = [[1, 3], [2, 0]][[2, 1], [1, 4]] = [[0, 3], [4, 2]] mod 5.)</p>
<h4>Batas Cakupan</h4>
<p>Matriks perubahan basis P harus dapat dibalik atas R (bukan hanya atas medan pecahan R), yang dibahas pada B23-13C.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13A, B23-11B; Pemakai: B23-13C, B23-17C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.2; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan matriks perubahan basis P yang hanya dapat dibalik atas ℚ saat bekerja atas gelanggang ℤ (misalnya det(P) = 2 bukan unit di ℤ).</p>
</details>

<details>
<summary><h3>C. Determinan unit sebagai syarat perlu dan cukup matriks dapat dibalik</h3></summary>
<p><strong>ID:</strong> B23-13C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Matriks persegi A ∈ Mₙ(R) dapat dibalik di Mₙ(R) (mendefinisikan isomorfisme Rⁿ → Rⁿ) jika dan hanya jika det(A) ∈ R× (unit di R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan kriteria A ∈ GLₙ(R) ⇔ det(A) ∈ R× menggunakan identitas adjugat klasik A·adj(A) = det(A)·Iₙ.</p>
<h4>Poin bahasan</h4>
<p>• Sifat multiplikatif det(AB) = det(A)det(B) atas gelanggang komutatif; • Identitas adjugat A·adj(A) = det(A)·Iₙ; • Pembentukan invers eksplisit A⁻¹ = det(A)⁻¹ adj(A).</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup linear umum atas R adalah GLₙ(R) := {A ∈ Mₙ(R) | ∃ B ∈ Mₙ(R), AB = BA = Iₙ}. Himpunan unit R ditulis R×.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. (⇒) Jika AB = Iₙ, maka det(A)det(B) = det(Iₙ) = 1, sehingga det(A) ∈ R×. 2. (⇐) Jika d = det(A) ∈ R×, maka matriks B = d⁻¹ adj(A) mempunyai entri di R dan memenuhi AB = BA = d⁻¹(d Iₙ) = Iₙ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Matriks A = [[2, 1], [1, 1]] ∈ M₂(ℤ) memiliki det(A) = 2 − 1 = 1 ∈ ℤ× = {±1}, sehingga A ∈ GL₂(ℤ) dengan A⁻¹ = [[1, −1], [−1, 2]]. Sebaliknya, B = [[2, 0], [0, 1]] ∈ M₂(ℤ) memiliki det(B) = 2 ≠ ±1 sehingga B ∉ GL₂(ℤ) (padahal B ∈ GL₂(ℚ)!). Atas ℤ/6ℤ, matriks C = [[2, 1], [1, 2]] memiliki det(C) = [3] ∉ (ℤ/6ℤ)× = {[1], [5]}, sehingga C tidak dapat dibalik. Latihan: Tentukan apakah M = [[3, 2], [1, 3]] dan M' = [[3, 2], [1, 4]] dapat dibalik di M₂(ℤ/7ℤ), lalu hitung inversnya bila ada. (Kunci: det(M) = 9 − 2 = [7] = [0] ∈ ℤ/7ℤ sehingga M tidak dapat dibalik; sebaliknya det(M') = 12 − 2 = 10 ≡ [3] ∈ (ℤ/7ℤ)× dengan [3]⁻¹ = [5], sehingga M'⁻¹ = 5[[4, −2], [−1, 3]] = [[6, 4], [2, 1]] mod 7.)</p>
<h4>Batas Cakupan</h4>
<p>Identitas kofaktor/adjugat berlaku untuk sebarang gelanggang komutatif beridentitas R tanpa syarat domain integral maupun medan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13B dan determinan (Buku 09/17); Pemakai: B23-13D, B23-14C, B23-17C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.2 (Proposisi 14.2.1); Serge Lang, Algebra, Ed. ke-3 (2002), Bab XIII §4.</p>
<h4>Kesalahan umum</h4>
<p>Menguji keterbalikan matriks atas ℤ atau ℤ/nℤ dengan syarat det(A) ≠ 0 alih-alih syarat det(A) ∈ R×.</p>
</details>

<details>
<summary><h3>D. Operasi baris dan kolom elementer atas gelanggang</h3></summary>
<p><strong>ID:</strong> B23-13D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Operasi elementer yang menjaga isomorfisme atas R hanya boleh menukar baris/kolom, menambah kelipatan R suatu baris/kolom ke baris/kolom lain, atau mengalikan dengan UNIT R×.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan operasi matriks elementer yang sah atas gelanggang R dari pembagian skalar tak-unit yang merusak struktur modul.</p>
<h4>Poin bahasan</h4>
<p>• Tiga jenis matriks elementer di GLₙ(R); • Larangan membagi baris oleh unsur tak-unit; • Penerapan pada ekuivalensi matriks PAQ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua matriks A, B ∈ M_{m×n}(R) disebut ekuivalen atas R jika terdapat P ∈ GL_m(R) dan Q ∈ GL_n(R) dengan B = PAQ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Matriks E_{ij}(r) (menambah r kali baris j ke baris i, i ≠ j) memiliki invers E_{ij}(−r) ∈ GL_m(R). 2. Matriks tukar T_{ij} berdeterminan −1 ∈ R×. 3. Matriks penskalaan D_i(u) hanya berada di GL_m(R) bila u ∈ R×.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk mereduksi [[2, 4], [0, 3]] atas ℤ: kita boleh mengganti kolom 2 dengan C₂ − 2C₁ menjadi [[2, 0], [0, 3]], lalu tidak boleh membagi baris 1 oleh 2 karena 2 ∉ ℤ×; bentuk diagonalnya tetap diag(2, 3) (bukan I₂!). Latihan: Reduksi matriks A = [[4, 6], [2, 4]] atas ℤ menggunakan operasi baris/kolom elementer yang sah menjadi matriks diagonal. (Kunci: Tukar R₁ ↔ R₂ ⇒ [[2, 4], [4, 6]]; R₂ ← R₂ − 2R₁ ⇒ [[2, 4], [0, −2]]; C₂ ← C₂ − 2C₁ ⇒ [[2, 0], [0, −2]]; kali R₂ dengan −1 ∈ ℤ× ⇒ diag(2, 2).)</p>
<h4>Batas Cakupan</h4>
<p>Bentuk Normal Smith (Smith Normal Form) yang selalu mendiagonalkan setiap matriks atas PID dibahas penuh di teori PID; di sini ditekankan aturan keabsahan operasi elementer atas gelanggang umum.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13C; Pemakai: B23-17C, B23-17D. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.4; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan eliminasi Gauss-Jordan standar dengan membagi baris oleh entri pivot tak-unit (misalnya membagi dengan 2 di atas ℤ).</p>
</details>

<details>
<summary><h3>E. Ketidaksamaan antara injektivitas, surjektivitas, dan bijektivitas pada endomorfisme Rⁿ</h3></summary>
<p><strong>ID:</strong> B23-13E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Pada ruang vektor Fⁿ, f: Fⁿ → Fⁿ injektif ⇔ surjektif ⇔ bijektif; namun pada Rⁿ, f dapat bersifat injektif tanpa surjektif!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan pemetaan R-linear f: Rⁿ → Rⁿ bisa injektif tetapi tidak surjektif, namun surjektivitas Rⁿ ↠ Rⁿ selalu memaksa bijektivitas (sifat Hopfian/Vasconcelos).</p>
<h4>Poin bahasan</h4>
<p>• Penyangkal injektif ≠ surjektif: f(x) = 2x pada ℤ → ℤ; • Penjelasan mengapa f: Rⁿ ↠ Rⁿ surjektif selalu bijektif (menggunakan Cayley–Hamilton / determinan atau pembagian kasus n = 1); • Hubungan dengan det(A).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk endomorfisme f: Rⁿ → Rⁿ dengan matriks A: f injektif ⇔ tidak ada x ≠ 0 dengan Ax = 0; f surjektif ⇔ A memiliki invers kanan ⇒ det(A) ∈ R× ⇒ f bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika f: Rⁿ → Rⁿ surjektif, pilih kolom-kolom B sehingga f(B_j) = eⱼ; maka AB = Iₙ ⇒ det(A)det(B) = 1 ⇒ det(A) ∈ R× ⇒ A dapat dibalik ⇒ f injektif dan bijektif! 2. Sebaliknya, jika det(A) bukan pembagi nol di R tetapi juga bukan unit, maka Ax = 0 ⇒ det(A)x = adj(A)Ax = 0 ⇒ x = 0 (f injektif), namun im(f) ≠ Rⁿ (tidak surjektif).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan f: ℤ² → ℤ² dengan matriks A = [[2, 0], [0, 3]] memiliki det(A) = 6 ≠ 0 (bukan pembagi nol di ℤ), sehingga ker(f) = {(0, 0)} dan f injektif; namun (1, 0) ∉ im(f) sehingga f tidak surjektif. Latihan: Buktikan langsung untuk n = 1 bahwa setiap homomorfisme R-modul surjektif f: R → R pasti injektif (dan isomorfisme). (Kunci: Karena f surjektif, ada u ∈ R dengan f(u) = 1; maka untuk tiap x ∈ ker(f), 0 = f(x) = x·f(1), dan dari 1 = f(u) = u·f(1) diperoleh f(1) ∈ R× sehingga x = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil bahwa setiap endomorfisme surjektif dari modul terbangkit berhingga M ↠ M atas gelanggang komutatif adalah isomorfisme (Teorema Vasconcelos) dibahas pada buku Aljabar Komutatif lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13C; Pemakai: B23-14C, B23-15A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Proposisi 2.4 / Cayley–Hamilton); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pemetaan linear injektif dari Rⁿ ke Rⁿ otomatis isomorfisme seperti di aljabar linear atas medan.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Independensi linear dan kegagalan intuisi medan</h2></summary>
<p><strong>Catatan:</strong> Intuisi ruang vektor atas medan (seperti memperluas himpunan bebas linear menjadi basis, memangkas himpunan pembangun menjadi basis, atau ketunggalan koordinat lewat pembatalan skalar) sering gagal pada modul atas gelanggang umum.</p>
<p><strong>Batas Bab:</strong> Menguji secara sistematis lima kegagalan intuisi medan pada modul atas ℤ, ℤ/nℤ, dan R[x], serta menandai hipotesis apa yang sebenarnya diperlukan.</p>

<details>
<summary><h3>A. Himpunan bebas linear maksimal yang bukan basis</h3></summary>
<p><strong>ID:</strong> B23-14A</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Di Rⁿ atas gelanggang R bukan medan, himpunan bebas linear bisa maksimal (tak dapat ditambah satu vektor lagi tanpa menjadi bergantung linear) namun gagal membangkitkan Rⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan himpunan bebas linear maksimal di modul bebas tidak selalu menjadi basis dan memberikan saksi konkret di ℤ dan ℤ².</p>
<h4>Poin bahasan</h4>
<p>• Contoh {2} ⊂ ℤ; • Contoh {(2, 0), (0, 3)} ⊂ ℤ²; • Mengapa tidak ada vektor tambahan yang dapat menjaga kebebasan linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan bebas linear B ⊆ M disebut maksimal bebas linear jika untuk tiap v ∈ M \ B, himpunan B ∪ {v} bergantung linear atas R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil B = {2} ⊂ ℤ. Untuk sebarang v ∈ ℤ, persamaan v·2 − 2·v = 0 memberi kombinasi tak-trivial (kecuali v = 0, yang juga bergantung linear). 2. Jadi {2} maksimal bebas linear di ℤ, namun ⟨2⟩ = 2ℤ ≠ ℤ sehingga bukan basis ℤ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ², himpunan B = {(2, 0), (0, 3)} bebas linear. Untuk sebarang (a, b) ∈ ℤ², berlaku 3a(2, 0) + 2b(0, 3) − 6(a, b) = (0, 0) dengan koefisien −6 ≠ 0; jadi B tidak dapat diperluas menjadi basis ℤ², padahal ⟨B⟩ = 2ℤ × 3ℤ ≠ ℤ²! Latihan: Tunjukkan bahwa {x} ⊂ ℝ[x] (sebagai ℝ[x]-modul) adalah himpunan bebas linear maksimal yang bukan basis ℝ[x]. (Kunci: Untuk sebarang p(x) ∈ ℝ[x], p(x)·x − x·p(x) = 0 dengan koefisien tak-nol; namun 1 ∉ (x).)</p>
<h4>Batas Cakupan</h4>
<p>Kegagalan perluasan himpunan bebas linear ini juga berakibat himpunan bebas linear tidak selalu dapat dilengkapi menjadi basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-11A, B23-11B; Pemakai: B23-14B, B23-15B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira proses memperluas himpunan bebas linear hingga maksimal selalu menghasilkan basis seperti pada ruang vektor.</p>
</details>

<details>
<summary><h3>B. Himpunan pembangun minimal yang bukan basis</h3></summary>
<p><strong>ID:</strong> B23-14B</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Sebaliknya dari ruang vektor, himpunan pembangun yang sudah minimal (tak ada unsur yang dapat dibuang) tetap dapat bergantung linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan pemangkasan himpunan pembangun pada modul tidak selalu menghasilkan basis, bahkan ketika modulnya bebas.</p>
<h4>Poin bahasan</h4>
<p>• Hubungan dengan B23-08D; • Saksi {2, 3} ⊂ ℤ; • Mengapa relasi 3·2 − 2·3 = 0 tidak memungkinkan pembuangan salah satu unsur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan pembangun S dari M gagal dipangkas menjadi basis bila tidak terdapat subhimpunan B ⊆ S yang adalah basis dari M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi ⟨2, 3⟩ = ℤ melalui 1 = (−1)·2 + 1·3. 2. Verifikasi relasi tak-trivial 3·(2) + (−2)·(3) = 0, sehingga {2, 3} bergantung linear. 3. Cek semua subhimpunan sejati: ⟨2⟩ = 2ℤ ≠ ℤ dan ⟨3⟩ = 3ℤ ≠ ℤ, sehingga tidak ada subhimpunan S yang menjadi basis ℤ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di k[x] atas k[x], himpunan S = {x, x + 1} membangkitkan k[x] karena (x + 1) − x = 1, tidak satu pun anggotanya bisa dibuang (⟨x⟩ ≠ k[x] dan ⟨x + 1⟩ ≠ k[x]), tetapi bergantung linear karena (x + 1)·x − x·(x + 1) = 0! Latihan: Tunjukkan bahwa S = {(2, 0), (3, 0), (0, 1)} membangkitkan ℤ², bukan basis, dan tidak memuat subhimpunan mana pun yang adalah basis ℤ². (Kunci: ⟨S⟩ = ℤ², namun membuang (2, 0) menyisakan ⟨(3, 0), (0, 1)⟩ = 3ℤ × ℤ ≠ ℤ²; membuang (3, 0) menyisakan 2ℤ × ℤ ≠ ℤ²; membuang (0, 1) menyisakan ℤ × {0} ≠ ℤ².)</p>
<h4>Batas Cakupan</h4>
<p>Ini melengkapi kegagalan dua arah dari teorema dasar ruang vektor: bebas maksimal belum tentu pembangun, dan pembangun minimal belum tentu bebas.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08D, B23-11A; Pemakai: B23-16A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dari setiap himpunan pembangun berhingga suatu modul bebas pasti dapat dipilih suatu basis.</p>
</details>

<details>
<summary><h3>C. Kegagalan pembatalan skalar tak-unit dalam relasi linear</h3></summary>
<p><strong>ID:</strong> B23-14C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Dari persamaan r·m = r·n dengan r ≠ 0, kita TIDAK boleh mencoret r untuk menyimpulkan m = n kecuali jika r bukan pembagi nol terhadap modul (atau unit di R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kapan pembatalan skalar sah dan kapan ia menghasilkan kesimpulan keliru akibat pembagi nol atau torsi.</p>
<h4>Poin bahasan</h4>
<p>• Persamaan r(m − n) = 0 tidak memaksa m = n; • Dua sumber kegagalan: r pembagi nol di R, atau m − n unsur torsi di M; • Kapan pembatalan sah (R domain dan M bebas torsi).</p>
<h4>Definisi &amp; notasi</h4>
<p>Skalar r ∈ R disebut dapat dibatalkan pada M jika rm = rn memaksa m = n untuk semua m, n ∈ M, yang setara dengan ker(μ_r: M → M) = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ubah rm = rn menjadi r(m − n) = 0. 2. Jika M bebas torsi atas domain integral R dan r ≠ 0, maka m − n = 0 ⇒ m = n. 3. Jika R memiliki pembagi nol atau M memiliki unsur torsi, cari r ≠ 0 dan x ≠ 0 dengan rx = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di M = ℤ/6ℤ atas ℤ/6ℤ, [2]·[1] = [2]·[4] = [2], tetapi [1] ≠ [4] karena [2]·([4] − [1]) = [2]·[3] = [0]. Demikian pula di M = ℤ/4ℤ atas ℤ, 2·[1] = 2·[3] = [2], tetapi [1] ≠ [3]. Latihan: Pada R = ℤ[x]/(x² − x) dan M = R, berikan contoh r ≠ 0 dan m ≠ n sehingga rm = rn. (Kunci: Ambil r = x̄, m = x̄, n = 1̄; maka x̄·x̄ = x̄² = x̄ = x̄·1̄, padahal x̄ ≠ 1̄.)</p>
<h4>Batas Cakupan</h4>
<p>Aturan pembatalan ini penting saat memecahkan sistem persamaan linear atas gelanggang (misalnya saat mencari relasi di Bab 16–17).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-10C, B23-13C; Pemakai: B23-16B, B23-17C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §1.</p>
<h4>Kesalahan umum</h4>
<p>Mencoret koefisien skalar r ≠ 0 di kedua ruas persamaan modul tanpa memverifikasi apakah r unit atau apakah modul bebas torsi atas domain integral.</p>
</details>

<details>
<summary><h3>D. Submodul berperingkat penuh tetapi bukan keseluruhan modul bebas</h3></summary>
<p><strong>ID:</strong> B23-14D</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Di Rⁿ, sebuah submodul bebas N ≤ Rⁿ dapat memiliki peringkat n yang sama dengan Rⁿ namun tetap adalah submodul sejati N ⊊ Rⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan bahwa inklusi Rⁿ ↪ Rⁿ berperingkat sama tidak memaksa kesamaan himpunan maupun isomorfisme hasil bagi nol.</p>
<h4>Poin bahasan</h4>
<p>• Contoh 2ℤ ⊊ ℤ (keduanya berperingkat 1); • Contoh N = ℤ(2, 0) ⊕ ℤ(0, 3) ⊊ ℤ² dengan hasil bagi ℤ/2ℤ ⊕ ℤ/3ℤ; • Kontras dengan dim(W) = dim(V) ⇒ W = V di ruang vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Submodul N ≤ Rⁿ berperingkat penuh bila N bebas dengan peringkat n (N ≅ Rⁿ), namun indeks/hasil baginya Rⁿ/N tidak harus nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil matriks persegi A ∈ Mₙ(R) dengan det(A) bukan pembagi nol namun bukan unit (misalnya det(A) = 6 di ℤ). 2. Kolom-kolom A membangun submodul bebas N = im(A) ≅ Rⁿ, dengan Rⁿ/N ≠ {0}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ², submodul N = ⟨(2, 1), (1, 3)⟩ bebas berperingkat 2 (karena det = 5 ≠ 0), tetapi N ⊊ ℤ² dan |ℤ²/N| = |det| = 5 (yakni ℤ²/N ≅ ℤ/5ℤ). Latihan: Untuk N = ⟨(3, 0), (1, 2)⟩ ⊆ ℤ², buktikan N bebas berperingkat 2 dan tentukan |ℤ²/N|. (Kunci: det([[3, 1], [0, 2]]) = 6 ≠ 0 ⇒ bebas berperingkat 2; tidak ada (1, 0) ∈ N karena 3a + b = 1, 2b = 0 tak punya solusi bulat, dan |ℤ²/N| = 6.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus |ℤⁿ/im(A)| = |det(A)| untuk matriks bilangan bulat berdeterminan tak-nol dapat diuji di sini melalui Teorema Nilai Mutlak Determinan / Bentuk Normal Smith.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13E, B23-14A; Pemakai: B23-15C, B23-17D. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.2 &amp; §14.4; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan N = Rⁿ hanya karena N adalah R-modul bebas berperingkat n di dalam Rⁿ.</p>
</details>

<details>
<summary><h3>E. Ketidakberlakuan rumus dimensi subruang dan hasil bagi</h3></summary>
<p><strong>ID:</strong> B23-14E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Peringkat modul tidak selalu terdefinisi untuk modul sebarang, dan bahkan bila F bebas serta K ≤ F bebas, peringkat(F) − peringkat(K) tidak mengukur "peringkat" F/K karena F/K bisa berupa modul torsi!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan perilaku peringkat pada urutan K ≤ F → F/K dengan rumus dimensi ruang vektor dim(V) = dim(K) + dim(V/K).</p>
<h4>Poin bahasan</h4>
<p>• F/K tidak bebas meski K dan F bebas (contoh ℤ/2ℤ); • Kasus di mana K bahkan tidak bebas (contoh (x, y) ⊂ k[x, y]); • Perbandingan dengan rumus dimensi saat semua suku diproyeksikan modulo ideal maksimal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk modul bebas F = Rⁿ dan submodul K ≤ F, hasil bagi F/K hanya terjamin memiliki peringkat bebas bila K adalah penjumlahan langsung (direct summand) atau kasus khusus tertentu; secara umum F/K memiliki torsi atau relasi tak-nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji apakah F/K bebas torsi; jika tidak (misalnya ℤ/2ℤ = ℤ/2ℤ), maka F/K tidak memiliki peringkat bebas atas domain integral R. 2. Catat bahwa atas R = k[x, y], K = (x, y) bahkan tidak memiliki basis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk F = ℤ² dan K = ℤ(2, 0) ⊕ ℤ(0, 3), baik F maupun K bebas berperingkat 2, tetapi F/K ≅ ℤ/2ℤ ⊕ ℤ/3ℤ berorde 6 (bukan modul nol dan bukan modul bebas berperingkat 0 dalam arti ruang vektor). Latihan: Berikan contoh submodul K ≤ ℤ² berperingkat 1 sehingga ℤ²/K masih memiliki unsur torsi maupun bagian bebas berperingkat 1. (Kunci: K = ℤ(2, 0); ℤ²/K ≅ ℤ/2ℤ ⊕ ℤ.)</p>
<h4>Batas Cakupan</h4>
<p>Teorema rank-nullity untuk modul bebas hanya pulih setelah direduksi modulo ideal maksimal 𝔪 (Bab 15) atau diukur sebagai peringkat torsi-bebas atas domain integral (melalui medan pecahan, Buku 25).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-11E, B23-14D; Pemakai: B23-15A, B23-16A. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus dim(F/K) = rank(F) − rank(K) untuk menyimpulkan F/K = {0} ketika rank(K) = rank(F).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Peringkat modul bebas berhingga melalui ideal maksimal yang tersedia</h2></summary>
<p><strong>Catatan:</strong> Rute pembuktian membandingkan dua basis berhingga melalui satu ideal maksimal 𝔪 ⊊ R yang diasumsikan tersedia secara eksplisit, tanpa mengimpor Lema Zorn untuk keberadaan ideal maksimal pada sebarang gelanggang tak-nol.</p>
<p><strong>Batas Bab:</strong> R komutatif beridentitas tak-nol (1 ≠ 0) dengan ideal maksimal 𝔪 ⊊ R yang diberikan (misalnya 2ℤ ⊂ ℤ atau (x, y) ⊂ k[x, y]). Pembuktian keberadaan ideal maksimal untuk gelanggang tak-nol sebarang memerlukan Lema Zorn di luar cakupan buku ini.</p>

<details>
<summary><h3>A. Membandingkan dua basis berhingga lewat reduksi modulo 𝔪</h3></summary>
<p><strong>ID:</strong> B23-15A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Gelanggang nol dikecualikan karena {0}ᵐ ≅ {0}ⁿ untuk semua m, n; untuk R ≠ {0} dengan ideal maksimal 𝔪, isomorfisme Rᵐ ≅ Rⁿ menurunkan isomorfisme ruang vektor (R/𝔪)ᵐ ≅ (R/𝔪)ⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan secara lengkap bahwa Rᵐ ≅_R Rⁿ memaksa m = n ketika R dilengkapi sebuah ideal maksimal 𝔪 ⊊ R.</p>
<h4>Poin bahasan</h4>
<p>• Pengawetan submodul 𝔪·F oleh isomorfisme R-modul φ: Rᵐ → Rⁿ; • Reduksi hasil bagi Rᵐ/𝔪Rᵐ ≅ (R/𝔪)ᵐ; • Invariansi dimensi ruang vektor atas medan k = R/𝔪.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan ideal maksimal 𝔪 ⊊ R, k := R/𝔪 adalah medan (Buku 18, B18-18B). Untuk R-modul F, modul hasil bagi F/𝔪F menjadi ruang vektor atas medan k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan φ: Rᵐ → Rⁿ isomorfisme R-modul. Karena φ R-linear, φ(𝔪·Rᵐ) = 𝔪·φ(Rᵐ) = 𝔪·Rⁿ. 2. Oleh karena itu φ menginduksi isomorfisme R-modul (dan sekaligus k-ruang vektor) φ̄: Rᵐ/𝔪Rᵐ → Rⁿ/𝔪Rⁿ. 3. Melalui B23-07D, diperoleh isomorfisme k-ruang vektor kᵐ ≅ kⁿ. 4. Berdasarkan invariansi dimensi ruang vektor (Buku 09), simpulkan m = n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk membuktikan ℤ² ≇ ℤ³ sebagai ℤ-modul, pilih ideal maksimal eksplisit 𝔪 = 2ℤ ⊂ ℤ (sehingga ℤ/2ℤ = 𝔽₂). Andaikan ℤ² ≅ ℤ³, maka ℤ²/2ℤ² ≅ ℤ³/2ℤ³, yaitu 𝔽₂² ≅ 𝔽₂³ — mustahil karena |𝔽₂²| = 4 ≠ 8 = |𝔽₂³|. Latihan: Buktikan bahwa ℝ[x, y]² ≇ ℝ[x, y]³ sebagai ℝ[x, y]-modul dengan memilih ideal maksimal eksplisit 𝔪 = (x, y). (Kunci: ℝ[x, y]/𝔪 ≅ ℝ; reduksi modulo 𝔪 memberi ℝ² ≅ ℝ³, kontradiksi karena dimensi ruang vektor atas ℝ.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini mengasumsikan tersedianya satu ideal maksimal 𝔪 ⊊ R; untuk gelanggang yang memiliki ideal maksimal eksplisit (seperti ℤ, k[x], k[x₁,…,xₙ], ℤ/nℤ dengan n ≥ 2), bukti bersifat konstruktif tanpa Lema Zorn.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03E, B23-07D, B23-12D, kriteria medan R/𝔪 (Buku 18); Pemakai: B23-15B–E. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 (Proposisi terkait invariansi basis).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan metode ini ke gelanggang nol R = {0} (yang tidak memiliki ideal maksimal sejati dan memenuhi R² = R³ = {0}), atau lupa menjelaskan mengapa φ memetakan 𝔪Rᵐ tepat ke 𝔪Rⁿ.</p>
</details>

<details>
<summary><h3>B. Definisi peringkat modul bebas berhingga (Invariant Basis Number)</h3></summary>
<p><strong>ID:</strong> B23-15B</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Setelah ketunggalan m = n terbukti, peringkat (rank) modul bebas F ≅ Rⁿ terdefinisi baik dan hanya bernilai 0 bagi modul nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menetapkan peringkat (rank_R F) setelah invariansi basis dibuktikan, dan membuktikan bahwa dua basis dari F berhingga pasti sama panjang.</p>
<h4>Poin bahasan</h4>
<p>• Definisi rank_R(F) = n bila F ≅ Rⁿ; • Kesetaraan ukuran semua basis berhingga dari F; • Kasus rank_R({0}) = 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk R tak-nol (dengan 𝔪 tersedia) dan modul bebas F ≅ Rⁿ (n ≥ 0), bilangan bulat n disebut peringkat (rank) dari F atas R, ditulis rank_R(F) = n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan B₁ dan B₂ dua basis berhingga dari F dengan |B₁| = m dan |B₂| = n. 2. Melalui B23-11C, Rᵐ ≅ F ≅ Rⁿ. 3. Melalui B23-15A, m = n, sehingga rank_R(F) bebas dari pilihan basis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atas R = ℤ, ideal I = 5ℤ bebas dengan basis {5} sehingga rank_ℤ(5ℤ) = 1; modul ℤ³ memiliki rank_ℤ(ℤ³) = 3; modul nol {0} memiliki basis ∅ sehingga rank_ℤ({0}) = 0. Latihan: Tentukan rank_R(F) untuk F = (ℤ/6ℤ)² atas R = ℤ/6ℤ dan buktikan bahwa F tidak mungkin memiliki basis berukuran 3. (Kunci: rank_{ℤ/6ℤ}(F) = 2; pilih ideal maksimal 𝔪 = 2ℤ/6ℤ sehingga (ℤ/6ℤ)/𝔪 ≅ 𝔽₂, jika ada basis berukuran 3 maka 𝔽₂² ≅ 𝔽₂³ — mustahil.)</p>
<h4>Batas Cakupan</h4>
<p>Definisi rank ini berlaku khusus untuk modul bebas berperingkat berhingga; untuk gelanggang tak-komutatif tertentu (seperti gelanggang endomorfisme ruang vektor berdimensi tak-berhingga), sifat Invariant Basis Number bisa gagal (di luar cakupan buku ini).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-11C, B23-15A; Pemakai: B23-15C, B23-15D. Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2 (Teorema 2.6); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut "rank" untuk modul yang tidak bebas (misalnya ℤ/6ℤ atas ℤ) tanpa menyatakan bahwa itu bukan peringkat modul bebas.</p>
</details>

<details>
<summary><h3>C. Penjumlahan peringkat pada jumlah langsung modul bebas</h3></summary>
<p><strong>ID:</strong> B23-15C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Untuk dua modul bebas berperingkat berhingga F₁ dan F₂ atas R, jumlah langsung F₁ ⊕ F₂ adalah modul bebas dengan rank_R(F₁ ⊕ F₂) = rank_R(F₁) + rank_R(F₂).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan aditivitas peringkat pada jumlah langsung modul bebas dan menggunakannya untuk menguji ketidakisomorfikan.</p>
<h4>Poin bahasan</h4>
<p>• Penggabungan terpisah dua basis (ι₁(B₁) ∪ ι₂(B₂)); • Bukti Rᵐ ⊕ Rⁿ ≅ R^{m+n}; • Pembuktian kelengkapan sifat aditif menggunakan B23-15A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika F₁ ≅ Rᵐ dan F₂ ≅ Rⁿ, maka F₁ ⊕ F₂ ≅ R^{m+n}, sehingga rank_R(F₁ ⊕ F₂) = rank_R(F₁) + rank_R(F₂).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan B₁ = {u₁, …, uₘ} basis F₁ dan B₂ = {v₁, …, vₙ} basis F₂. 2. Definisikan basis gabungan {(u₁, 0), …, (uₘ, 0), (0, v₁), …, (0, vₙ)} di F₁ ⊕ F₂. 3. Verifikasi sifat pembangun dan kebebasan linear komponen demi komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika F₁ = 3ℤ ≅ ℤ (basis {3}) dan F₂ = ℤ² (basis {(1,0), (0,1)}), maka F₁ ⊕ F₂ bebas dengan basis {(3, (0,0)), (0, (1,0)), (0, (0,1))} dan rank_ℤ(F₁ ⊕ F₂) = 1 + 2 = 3. Latihan: Tentukan basis dan peringkat dari k[x]² ⊕ (x³) sebagai k[x]-modul bebas. (Kunci: k[x]² berperingkat 2 dan (x³) ≅ k[x] berperingkat 1 dengan basis {x³}, sehingga jumlah langsungnya bebas berperingkat 3.)</p>
<h4>Batas Cakupan</h4>
<p>Aditivitas ini berlaku untuk modul bebas berperingkat berhingga; tidak berlaku untuk jumlah pembangun minimal μ(M) pada modul torsi (B23-08D).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-04E, B23-15B; Pemakai: B23-15E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rumus aditif peringkat ke modul yang bukan jumlah langsung (misalnya hanya F₁ + F₂ dengan irisan F₁ ∩ F₂ ≠ {0}).</p>
</details>

<details>
<summary><h3>D. Uji ketiadaan basis berukuran lebih besar atau lebih kecil</h3></summary>
<p><strong>ID:</strong> B23-15D</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Dari B23-15A, himpunan pembangun Rⁿ berukuran m wajib memenuhi m ≥ n, dan setiap epimorfisme Rᵐ ↠ Rⁿ memaksa m ≥ n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan Rⁿ tidak dapat dibangkitkan oleh kurang dari n unsur (jika 𝔪 tersedia) maupun memuat pemetaan surjektif dari Rᵐ untuk m &lt; n.</p>
<h4>Poin bahasan</h4>
<p>• Akibat surjeksi Rᵐ ↠ Rⁿ ⇒ m ≥ n lewat reduksi modulo 𝔪; • Ketidakmungkinan membangkitkan Rⁿ dengan &lt; n unsur; • Mengapa himpunan bebas linear di Rⁿ belum tentu berukuran ≤ n tanpa reduksi 𝔪 (perbandingan langsung lewat Rᵐ ↪ Rⁿ).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk R tak-nol dengan ideal maksimal 𝔪, jika terdapat epimorfisme Rᵐ ↠ Rⁿ, maka m ≥ n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Andaikan φ: Rᵐ ↠ Rⁿ surjektif. 2. Karena φ(𝔪Rᵐ) ⊆ 𝔪Rⁿ, φ menginduksi pemetaan k-linear surjektif φ̄: (R/𝔪)ᵐ ↠ (R/𝔪)ⁿ antara ruang vektor atas medan k = R/𝔪. 3. Oleh teorema dimensi ruang vektor, surjeksi kᵐ ↠ kⁿ memaksa m ≥ n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℤ³ tidak dapat dibangkitkan oleh 2 unsur atas ℤ karena bila bisa, akan ada surjeksi ℤ² ↠ ℤ³, yang setelah direduksi modulo 2ℤ memberi surjeksi 𝔽₂² ↠ 𝔽₂³ (4 unsur tidak mungkin memetakan secara surjektif ke 8 unsur!). Latihan: Gunakan metode reduksi modulo ideal maksimal untuk membuktikan tidak ada epimorfisme ℤ[x]² ↠ ℤ[x]³. (Kunci: Ambil 𝔪 = (2, x); reduksi memberi surjeksi 𝔽₂² ↠ 𝔽₂³, mustahil karena 4 &lt; 8.)</p>
<h4>Batas Cakupan</h4>
<p>Perhatikan ketimpangan dual: secara menakjubkan, untuk R komutatif, injeksi Rᵐ ↪ Rⁿ juga memaksa m ≤ n (dapat dibuktikan via medan pecahan bila R domain, atau via argumen determinan McCoy); di sini difokuskan pada rute surjeksi modulo 𝔪.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08B, B23-15A; Pemakai: B23-16A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 (Finitely generated modules); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira argumen kardinalitas himpunan Rᵐ dan Rⁿ saja cukup untuk membuktikan m ≥ n (gagal jika R tak-berhingga seperti ℤ, karena |ℤ²| = |ℤ³| = ℵ₀).</p>
</details>

<details>
<summary><h3>E. Ketakubahan peringkat untuk modul bebas berbasis tak-berhingga (sketsa batas)</h3></summary>
<p><strong>ID:</strong> B23-15E</p>
<p><strong>Peran:</strong> pengayaan</p>
<p><strong>Catatan:</strong> Bila basis B₁ tak-berhingga, setiap unsur basis B₂ hanya menggunakan berhingga banyak unsur B₁ dalam ekspansinya, sehingga kardinalitas |B₁| = |B₂| juga invarian tanpa perlu ideal maksimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memahami argumen penopang berhingga untuk ketakubahan kardinalitas basis tak-berhingga dan membedakannya dari kasus berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Ekspansi tiap b₂ ∈ B₂ dalam penopang berhingga S(b₂) ⊆ B₁; • Hubungan B₁ = ⋃_{b₂ ∈ B₂} S(b₂) bila B₂ membangkitkan F; • Perbandingan kardinalitas himpunan tak-berhingga: |B₁| ≤ ℵ₀·|B₂| = |B₂|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika F bebas atas R ≠ {0} dengan basis B₁ dan B₂ yang keduanya tak-berhingga, maka |B₁| = |B₂| (dengan asumsi Aksioma Pemilihan untuk aritmetika kardinal).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Setiap b₂ ∈ B₂ ditulis tunggal sebagai kombinasi linear berhingga unsur-unsur B₁ pada himpunan berhingga S(b₂) ⊆ B₁. 2. Karena B₂ membangkitkan semua b₁ ∈ B₁, setiap b₁ harus muncul pada minimal satu S(b₂), jadi B₁ = ⋃_{b₂ ∈ B₂} S(b₂). 3. Karena tiap S(b₂) berhingga dan B₂ tak-berhingga, |B₁| ≤ ℵ₀·|B₂| = |B₂|; dengan simetri diperoleh |B₁| = |B₂|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gelanggang polinomial ℝ[x] dengan basis {1, x, x², …} berperingkat ℵ₀ tidak mungkin isomorfik dengan ℝ^(ℝ) (modul bebas berbasis tak-terhitung) karena |ℕ₀| = ℵ₀ &lt; |ℝ|. Latihan: Jelaskan mengapa argumen penopang berhingga tetap membuktikan B₁ berhingga jika B₂ berhingga, tetapi tidak cukup untuk membuktikan |B₁| = |B₂| pada kasus berhingga. (Kunci: Jika B₂ berhingga, maka B₁ = ⋃_{b₂ ∈ B₂} S(b₂) adalah gabungan berhingga dari himpunan berhingga sehingga B₁ pasti berhingga; namun batas kardinalitas ini tidak mengunci kesamaan |B₁| = |B₂| tanpa reduksi ke ruang vektor atas medan residu R/𝔪 sebagaimana pada Bab 15A.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen kardinalitas ini mengasumsikan Aksioma Pemilihan; detail teori himpunan kardinal berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-12A, B23-15A; Pemakai: tidak ada (pengayaan penutup Bab 15). Sumber: Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2 (Teorema 2.6); Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira argumen penopang berhingga sudah cukup untuk membuktikan m = n ketika kedua basis berhingga (padahal hanya membuktikan bahwa basis tak-berhingga dan berhingga tidak dapat hidup bersama di modul yang sama).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Relasi sebagai kernel pembangun</h2></summary>
<p><strong>Catatan:</strong> Relasi antara himpunan pembangun S dari suatu modul M bukanlah himpunan bagian dari M, melainkan unsur di dalam modul bebas F(S) yang dipetakan ke nol oleh epimorfisme kanonik π: F(S) ↠ M.</p>
<p><strong>Batas Bab:</strong> Membahas modul relasi K = ker(π) ⊆ F(S), pengubahan himpunan pembangun (transformasi Tietze untuk modul), serta modul berelasi berhingga (finitely related) vs tidak berelasi berhingga.</p>

<details>
<summary><h3>A. Definisi relasi sebagai unsur kernel π: F(S) ↠ M</h3></summary>
<p><strong>ID:</strong> B23-16A</p>
<p><strong>Peran:</strong> fondasi</p>
<p><strong>Catatan:</strong> Setiap kesamaan r₁s₁ + … + rₙsₙ = 0 di M berkorespondensi dengan unsur r₁e₁ + … + rₙeₙ ∈ ker(π) ⊆ F(S).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan relasi di F(S) dari unsur di M dan menentukan submodul relasi ker(π) untuk suatu daftar pembangun.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan pembangun π: Rⁿ ↠ M (untuk S = {m₁, …, mₙ}); • Definisi modul relasi Rel(S) := ker(π) ⊆ Rⁿ; • Penulisan R-kombinasi linear yang menghasilkan nol di M.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan pembangun m₁, …, mₙ dari R-modul M, epimorfisme kanonik π: Rⁿ → M diberikan oleh π(r₁, …, rₙ) = ∑_{i=1}^n rᵢmᵢ. Submodul ker(π) ≤ Rⁿ disebut submodul relasi (atau modul sizigi pertama) dari pembangun {m₁, …, mₙ}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan daftar terurut pembangun (m₁, …, mₙ) untuk M. 2. Susun persamaan ∑_{i=1}^n rᵢmᵢ = 0_M. 3. Himpunan semua tupel solusi (r₁, …, rₙ) ∈ Rⁿ tepat adalah ker(π), sehingga M ≅ Rⁿ/ker(π).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/6ℤ atas ℤ dengan pembangun ganda S = (m₁ = [2]₆, m₂ = [3]₆), pemetaan π: ℤ² → ℤ/6ℤ adalah π(a, b) = [2a + 3b]₆. Relasinya adalah 2a + 3b ≡ 0 (mod 6), yang dipenuhi oleh (3, 0), (0, 2), serta kombinasinya; jadi ker(π) = ℤ(3, 0) + ℤ(0, 2) dan ℤ²/⟨(3,0), (0,2)⟩ ≅ ℤ/6ℤ. Latihan: Untuk M = ℤ/4ℤ atas ℤ dengan pembangun (m₁ = [1]₄, m₂ = [2]₄), tentukan pembangun untuk submodul relasi ker(π) ⊆ ℤ². (Kunci: a + 2b ≡ 0 (mod 4) ⇒ a = 4k − 2b = −2b + 4k, jadi (a, b) = b(−2, 1) + k(4, 0); ker(π) = ⟨(−2, 1), (4, 0)⟩ = ⟨(2, 1), (4, 0)⟩.)</p>
<h4>Batas Cakupan</h4>
<p>Modul relasi bergantung pada pilihan daftar pembangun S; dua daftar pembangun yang berbeda untuk M yang sama menghasilkan modul relasi di Rⁿ dan Rᵐ yang berbeda, namun hasil baginya tetap isomorfik dengan M.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-06A, B23-12C; Pemakai: B23-16B–E, B23-17A. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1 &amp; §14.3; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan relasi sebagai unsur dari M alih-alih sebagai tupel koefisien di Rⁿ = F(S).</p>
</details>

<details>
<summary><h3>B. Menguji apakah dua relasi menghasilkan modul isomorfik</h3></summary>
<p><strong>ID:</strong> B23-16B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Penambahan pembangun baru yang sudah berada di dalam rentang pembangun lama (m_{n+1} = ∑ cᵢmᵢ) menambah 1 variabel bebas dan 1 relasi e_{n+1} − ∑ cᵢeᵢ secara berpasangan tanpa mengubah modul hasil bagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan invariansi modul hasil bagi terhadap penambahan pembangun redundan beserta relasi definisinya (transformasi Tietze).</p>
<h4>Poin bahasan</h4>
<p>• Menambah pembangun baru w = ∑ cᵢmᵢ beserta relasi baru (c₁, …, cₙ, −1); • Menghilangkan variabel redundan lewat substitusi; • Kesetaraan isomorfisme hasil bagi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika K ≤ Rⁿ dan c₁, …, cₙ ∈ R, penambahan generator baru e_{n+1} disertai relasi (−c₁, …, −cₙ, 1) mengubah Rⁿ/K menjadi R^{n+1}/(K' + R(−c₁, …, −cₙ, 1)) ≅ Rⁿ/K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan ψ: R^{n+1} → Rⁿ/K dengan ψ(r₁, …, rₙ, r_{n+1}) = (r₁ + c₁r_{n+1}, …, rₙ + cₙr_{n+1}) + K. 2. ψ surjektif (ambil r_{n+1} = 0). 3. ker(ψ) tepat sama dengan K × {0} + R(−c₁, …, −cₙ, 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M = ℤ/5ℤ mempunyai presentasi 1 pembangun ℤ/5ℤ (relasi 5e₁ = 0). Jika kita tambah pembangun baru e₂ yang mewakili 2e₁, kita peroleh pembangun (e₁, e₂) dengan relasi 5e₁ = 0 dan e₂ − 2e₁ = 0; hasil baginya ℤ²/⟨(5, 0), (−2, 1)⟩ tetap ≅ ℤ/5ℤ (melalui (a, b) ↦ [a + 2b]₅). Latihan: Sederhanakan modul ℤ²/⟨(1, −3), (2, 4)⟩ menjadi modul atas 1 pembangun dengan mengeliminasi pembangun pertama menggunakan relasi (1, −3). (Kunci: Dari e₁ = 3e₂, relasi kedua 2e₁ + 4e₂ = 0 menjadi 6e₂ + 4e₂ = 10e₂ = 0, sehingga hasilnya ≅ ℤ/10ℤ.)</p>
<h4>Batas Cakupan</h4>
<p>Substitusi balik ini berlaku tepat bila koefisien pembangun baru di dalam relasi adalah unit (±1 di ℤ atau unit di R); jika bukan unit, pembangun tidak dapat dieliminasi begitu saja.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-06B, B23-16A; Pemakai: B23-17C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3–§14.4; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengeliminasi pembangun e₁ dari relasi 2e₁ − 3e₂ = 0 dengan menuliskan e₁ = (3/2)e₂ padahal 2 tidak dapat dibalik di R = ℤ.</p>
</details>

<details>
<summary><h3>C. Modul terbangkit berhingga yang tidak berelasi berhingga (non-Noetherian)</h3></summary>
<p><strong>ID:</strong> B23-16C</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Modul M yang terbangkit berhingga (bahkan siklik!) atas gelanggang non-Noetherian dapat memiliki modul relasi ker(π) yang tidak terbangkit berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan "terbangkit berhingga" dari "berpresentasi berhingga" melalui contoh modul siklik R/I dengan I tidak terbangkit berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Hubungan M = R/I ⇒ ker(π: R ↠ M) = I; • Contoh R = k[x₁, x₂, …] dan M = R/(x₁, x₂, …) ≅ k; • Mengapa M siklik (1 pembangun) tetapi relasinya tak-berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>R-modul M disebut berpresentasi berhingga (finitely presented) jika terdapat epimorfisme π: Rⁿ ↠ M sehingga ker(π) juga terbangkit berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil R yang memiliki ideal I tidak terbangkit berhingga (misalnya R = k[x₁, x₂, …] dengan I = (x₁, x₂, …)). 2. Definisikan M = R/I. 3. M terbangkit oleh 1 unsur (1 + I), tetapi ker(R ↠ M) = I tidak terbangkit berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atas R = k[x₁, x₂, …], modul M = k (dengan semua xᵢ beraksi sebagai nol) adalah R-modul siklik (1 pembangun), namun submodul relasinya ker(R ↠ k) = (x₁, x₂, …) membutuhkan tak-berhingga banyak pembangun x₁, x₂, …! Latihan: Tunjukkan bahwa atas gelanggang R = ℤ[x₁, x₂, …], modul ℤ = R/(x₁, x₂, …) juga terbangkit berhingga tetapi tidak berelasi berhingga. (Kunci: Andaikan I = (f₁, …, f_m) terbangkit berhingga; maka hanya berhingga banyak variabel muncul di f₁, …, f_m, katakan x₁, …, x_N, sehingga x_{N+1} ∉ (f₁, …, f_m) — kontradiksi.)</p>
<h4>Batas Cakupan</h4>
<p>Atas gelanggang Noetherian (dibahas penuh pada Buku 24), setiap modul terbangkit berhingga otomatis berpresentasi berhingga.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-08C, B23-16A; Pemakai: B23-17A. Sumber: Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2 &amp; Bab 6; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 &amp; Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan istilah "terbangkit berhingga" (finitely generated) dengan "berpresentasi berhingga" (finitely presented) atas gelanggang umum.</p>
</details>

<details>
<summary><h3>D. Kebebasan himpunan pembangun melalui hilangnya modul relasi</h3></summary>
<p><strong>ID:</strong> B23-16D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Daftar pembangun S adalah basis M jika dan hanya jika submodul relasinya ker(π: F(S) ↠ M) bernilai {0}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan basis sebagai himpunan pembangun tanpa relasi tak-trivial (ker(π) = {0}) dan menguji kebergantungan linear melalui pencarian unsur ker(π).</p>
<h4>Poin bahasan</h4>
<p>• Kesetaraan B basis M ⇔ π: F(B) → M isomorfisme ⇔ ker(π) = {0}; • Penemuan relasi sebagai uji kebergantungan linear; • Perbedaan R-modul bebas dan modul berelasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk epimorfisme pembangun π: F(S) ↠ M, S bebas linear ⇔ ker(π) = {0} ⇔ π isomorfisme.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis π(∑ r_s e_s) = ∑ r_s s. 2. Persamaan ketiadaan relasi ∑ r_s s = 0 ⇒ semua r_s = 0 tepat berarti ker(π) = {0}. 3. Jika ker(π) ≠ {0}, setiap unsur tak-nol di ker(π) adalah saksi ketakbebasan S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M = ℤ² dengan S = {(1, 1), (2, 2), (0, 1)}, pemetaan π(a, b, c) = a(1, 1) + b(2, 2) + c(0, 1) = (a + 2b, a + 2b + c) memiliki ker(π) = ℤ(2, −1, 0) ≠ {0}, yang langsung menyatakan relasi 2(1, 1) − 1(2, 2) + 0(0, 1) = (0, 0). Latihan: Tentukan ker(π) untuk S = {(1, 2), (2, 1), (3, 3)} sebagai pembangun ℤ² atas ℤ. (Kunci: (1, 2) + (2, 1) − (3, 3) = (0, 0) dan {(1, 2), (2, 1)} bebas linear di ℤ², sehingga ker(π) = ℤ(1, 1, −1).)</p>
<h4>Batas Cakupan</h4>
<p>Jika ker(π) = {0} untuk satu himpunan pembangun S, tidak berarti ker(π') = {0} untuk himpunan pembangun S' lain pada modul yang sama (misalnya {2, 3} membangkitkan ℤ dengan relasi 3·2 − 2·3 = 0).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-11B, B23-16A; Pemakai: B23-17A. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jika suatu modul M bebas, maka setiap himpunan pembangun M tidak memiliki relasi.</p>
</details>

<details>
<summary><h3>E. Ketakbergantungan sifat berpresentasi berhingga terhadap pilihan pembangun</h3></summary>
<p><strong>ID:</strong> B23-16E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Jika modul M berpresentasi berhingga terhadap satu himpunan pembangun berhingga (ker(π₁) terbangkit berhingga), maka untuk SETIAP epimorfisme Rᵐ ↠ M lain, kernel ker(π₂) juga terbangkit berhingga (Lema Schanuel).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan Lema Schanuel (versi modul bebas) untuk membuktikan bahwa sifat berelasi berhingga tidak bergantung pada pilihan pembangun berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Pernyataan Lema Schanuel: K₁ ⊕ Rᵐ ≅ K₂ ⊕ Rⁿ untuk dua surjeksi Rⁿ ↠ M dan Rᵐ ↠ M; • Pengangkatan pemetaan antar-bebas; • Akibat: K₁ terbangkit berhingga ⇔ K₂ terbangkit berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua epimorfisme π₁: F₁ ↠ M dan π₂: F₂ ↠ M dengan F₁, F₂ modul bebas dan K₁ = ker(π₁), K₂ = ker(π₂), Lema Schanuel menyatakan K₁ ⊕ F₂ ≅ K₂ ⊕ F₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena F₁ bebas dan π₂ surjektif, angkat π₁ ke f: F₁ → F₂ dengan π₂ ∘ f = π₁ (B23-12B). 2. Bentuk submodul pullback K_pullback = {(x, y) ∈ F₁ ⊕ F₂ | π₁(x) = π₂(y)}; proyeksi ke F₁ bersifat surjektif dengan kernel {0} × K₂ ≅ K₂ dan terbelah (B23-12D) sehingga K_pullback ≅ F₁ ⊕ K₂, sedangkan proyeksi ke F₂ memberikan K_pullback ≅ F₂ ⊕ K₁. 3. Dengan demikian F₁ ⊕ K₂ ≅ F₂ ⊕ K₁. Jika K₁, F₁, F₂ terbangkit berhingga, maka F₁ ⊕ K₂ terbangkit berhingga, sehingga hasil bagi/komponennya K₂ juga terbangkit berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M = ℤ/6ℤ, presentasi 1 pembangun (ℤ ↠ ℤ/6ℤ) memberi K₁ = 6ℤ (terbangkit oleh 1 unsur), sedangkan presentasi 2 pembangun (ℤ² ↠ ℤ/6ℤ via (a,b) ↦ [2a+3b]₆) memberi K₂ = ℤ(3,0) ⊕ ℤ(0,2) (terbangkit oleh 2 unsur); Lema Schanuel mengonfirmasi 6ℤ ⊕ ℤ² ≅ K₂ ⊕ ℤ (keduanya ≅ ℤ³!). Latihan: Gunakan Lema Schanuel pada π₁: ℤ ↠ ℤ/4ℤ (K₁ = 4ℤ) dan π₂: ℤ² ↠ ℤ/4ℤ, π₂(a, b) = [a + 2b]₄ (K₂ = ⟨(2, 1), (4, 0)⟩). Periksa peringkat bebas dari K₁ ⊕ ℤ² dan K₂ ⊕ ℤ. (Kunci: K₁ ≅ ℤ sehingga K₁ ⊕ ℤ² ≅ ℤ³; K₂ bebas berperingkat 2 (det = −4 ≠ 0) sehingga K₂ ⊕ ℤ ≅ ℤ³.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti Lema Schanuel di atas hanya memakai sifat pemisahan ke modul bebas (B23-12D), tanpa memerlukan teori modul projektif atau barisan eksak panjang (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-12D, B23-16A; Pemakai: B23-17A. Sumber: Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §4 / Latihan &amp; Bab IV; Thomas W. Hungerford, Algebra (1974), Bab IV §IV.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jika ker(π₁) terbangkit berhingga pada satu pilihan pembangun, kita harus mencari ulang dari nol apakah pilihan pembangun lain juga punya relasi berhingga.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Presentasi berhingga dan matriks relasi</h2></summary>
<p><strong>Catatan:</strong> Jika Rⁿ ↠ M memiliki submodul relasi yang dibangkitkan oleh m unsur, relasi-relasi tersebut tersusun sebagai m kolom dari matriks presentasi A ∈ M_{n×m}(R), sehingga M ≅ Rⁿ / im(A) = coker(A), BUKAN ker(A)!</p>
<p><strong>Batas Bab:</strong> Membahas pembacaan matriks presentasi A (kolom = relasi, hasil bagi = coker(A)), penulisan sistem relasi ke matriks, serta penyederhanaan lewat operasi baris/kolom elementer atas R (B23-13D).</p>

<details>
<summary><h3>A. Matriks presentasi A: kolom sebagai relasi dan M ≅ Rⁿ/im(A)</h3></summary>
<p><strong>ID:</strong> B23-17A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Setiap presentasi berhingga Rᵐ →^A Rⁿ ↠ M menyandikan m relasi pada n pembangun dalam bentuk m kolom matriks A ∈ M_{n×m}(R).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun matriks presentasi A dari daftar generator dan relasi, serta membedakan coker(A) = Rⁿ/im(A) dari ker(A).</p>
<h4>Poin bahasan</h4>
<p>• Konvensi kolom: kolom ke-j dari A adalah relasi ke-j ∑_{i=1}^n a_{ij} gᵢ = 0; • Modul hasil bagi coker(A) = Rⁿ / im(A); • Mengapa ker(A) ⊆ Rᵐ bukan modul M yang disajikan!</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A ∈ M_{n×m}(R) menyajikan modul M bila M ≅ coker(A) := Rⁿ / im(A), di mana im(A) ≤ Rⁿ adalah submodul yang dibangkitkan oleh m kolom matriks A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Beri label n pembangun: g₁, …, gₙ. 2. Tulis tiap dari m relasi dalam bentuk ∑_{i=1}^n a_{ij} gᵢ = 0. 3. Letakkan koefisien (a_{1j}, …, a_{nj})^T sebagai kolom ke-j dari A ∈ M_{n×m}(R). 4. Hasilnya M ≅ Rⁿ/im(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul M atas ℤ dengan 2 pembangun g₁, g₂ dan 2 relasi 2g₁ + 4g₂ = 0 serta 6g₁ = 0 memiliki matriks presentasi A = [[2, 6], [4, 0]] ∈ M_{2×2}(ℤ). Di sini M ≅ ℤ² / ⟨(2, 4), (6, 0)⟩; sedangkan ker(A) = {(0, 0)} karena det(A) = −24 ≠ 0! Jelas M ≠ ker(A). Latihan: Susun matriks presentasi A untuk ℤ-modul M dengan 3 pembangun g₁, g₂, g₃ dan relasi g₁ − 2g₂ + g₃ = 0 serta 3g₂ − 6g₃ = 0. (Kunci: Matriks berukuran 3 × 2: A = [[1, 0], [−2, 3], [1, −6]], dan M ≅ ℤ³/im(A).)</p>
<h4>Batas Cakupan</h4>
<p>Konvensi kolom dapat ditukar menjadi konvensi baris jika menggunakan vektor baris di sebelah kiri matriks (x^T A), namun buku ini konsisten memakai vektor kolom sehingga kolom A adalah relasi dan M = Rⁿ/im(A).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13A, B23-16A; Pemakai: B23-17B–E. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.1 &amp; §14.3; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan koefisien relasi sebagai baris matriks padahal menggunakan Rⁿ/im(A), atau mengira modul yang disajikan adalah ker(A) alih-alih Rⁿ/im(A).</p>
</details>

<details>
<summary><h3>B. Efek operasi kolom elementer terhadap matriks presentasi</h3></summary>
<p><strong>ID:</strong> B23-17B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Operasi kolom elementer atas R pada matriks presentasi A mengganti himpunan pembangun submodul relasi im(A) tanpa mengubah submodul im(A) itu sendiri maupun modul pembangun Rⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan im(AQ) = im(A) untuk tiap Q ∈ GL_m(R) sehingga operasi kolom elementer tidak mengubah modul M = Rⁿ/im(A).</p>
<h4>Poin bahasan</h4>
<p>• Arti aljabar AQ: mengganti daftar relasi melalui komposisi Rᵐ →^Q Rᵐ →^A Rⁿ; • Bukti im(AQ) = im(A) saat Q ∈ GL_m(R); • Contoh penyederhanaan relasi tanpa mengubah pembangun.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Q ∈ GL_m(R), maka Rⁿ/im(AQ) = Rⁿ/im(A) sebagai kesamaan himpunan (bukan sekadar isomorfisme).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena Q surjektif (bahkan bijektif) dari Rᵐ ke Rᵐ, maka (A ∘ Q)(Rᵐ) = A(Q(Rᵐ)) = A(Rᵐ), yaitu im(AQ) = im(A). 2. Lakukan penukaran kolom, perkalian kolom dengan unit u ∈ R×, atau penambahan kelipatan R suatu kolom ke kolom lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = [[2, 6], [4, 0]] ∈ M_{2×2}(ℤ), kurangi kolom 2 dengan 3 kali kolom 1 (C₂ ← C₂ − 3C₁) menjadi A' = [[2, 0], [4, −12]]. Submodul yang dibangkitkan kedua kolom tepat sama: ⟨(2, 4), (6, 0)⟩ = ⟨(2, 4), (0, −12)⟩. Latihan: Sederhanakan matriks presentasi A = [[3, 6], [2, 5]] atas ℤ hanya dengan operasi kolom elementer agar kolom pertama sekecil mungkin. (Kunci: C₂ ← C₂ − 2C₁ ⇒ [[3, 0], [2, 1]]; tukar dan hilangkan bila ingin: C₁ ← C₁ − 2C₂ ⇒ [[3, 0], [0, 1]].)</p>
<h4>Batas Cakupan</h4>
<p>Operasi kolom tidak mengubah daftar pembangun {g₁, …, gₙ}, hanya mengubah daftar persamaan relasi di antara mereka.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13D, B23-17A; Pemakai: B23-17C, B23-17D. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.4; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan operasi kolom dengan mengalikannya oleh skalar tak-unit (misalnya membagi kolom oleh 2 di ℤ), yang memperbesar im(A) dan merusak modul hasil bagi.</p>
</details>

<details>
<summary><h3>C. Efek operasi baris elementer terhadap matriks presentasi</h3></summary>
<p><strong>ID:</strong> B23-17C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Operasi baris elementer atas R (P ∈ GL_n(R)) mengubah matriks A menjadi PA, yang berkorespondensi dengan perubahan basis pada modul pembangun Rⁿ dan menghasilkan Rⁿ/im(PA) ≅ Rⁿ/im(A).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan isomorfisme P: Rⁿ → Rⁿ menginduksi Rⁿ/im(A) ≅ Rⁿ/im(PA) serta menafsirkan operasi baris sebagai penggantian pembangun modul M.</p>
<h4>Poin bahasan</h4>
<p>• Arti aljabar PA: perubahan basis pada Rⁿ; • Bukti P(im(A)) = im(PA) sehingga Rⁿ/im(A) ≅ Rⁿ/im(PA); • Pembacaan pembangun baru setelah operasi baris.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk P ∈ GL_n(R), pemetaan P: Rⁿ → Rⁿ adalah isomorfisme R-modul yang memetakan im(A) tepat ke P(im(A)) = im(PA), sehingga menginduksi isomorfisme Rⁿ/im(A) ≅ Rⁿ/im(PA).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika baris i ditambah r kali baris j (Rᵢ ← Rᵢ + rRⱼ), pada himpunan pembangun {g₁, …, gₙ} hal ini setara mengganti gⱼ dengan gⱼ − r gᵢ (karena r gᵢ + gⱼ tetap muncul di kombinasi). 2. Hasil baginya tetap isomorfik melalui pemetaan x + im(A) ↦ Px + im(PA).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = [[2, 0], [4, −12]] atas ℤ, lakukan R₂ ← R₂ − 2R₁ sehingga menjadi A'' = [[2, 0], [0, −12]]. Maka ℤ²/im(A) ≅ ℤ²/im(A'') ≅ ℤ/2ℤ ⊕ ℤ/12ℤ! (Catatan: pada contoh latihan B23-17B dengan A = [[3, 6], [2, 5]], hasil operasi kolom sudah menjadi [[3, 0], [0, 1]], sehingga ℤ²/im(A) ≅ ℤ/3ℤ ⊕ ℤ/1ℤ ≅ ℤ/3ℤ.) Latihan: Reduksi matriks presentasi A = [[2, 2], [2, 6]] atas ℤ menggunakan kombinasi operasi baris dan kolom elementer yang sah hingga berbentuk diagonal, lalu tentukan struktur M = ℤ²/im(A). (Kunci: C₂ ← C₂ − C₁ ⇒ [[2, 0], [2, 4]]; R₂ ← R₂ − R₁ ⇒ [[2, 0], [0, 4]], sehingga M ≅ ℤ/2ℤ ⊕ ℤ/4ℤ.)</p>
<h4>Batas Cakupan</h4>
<p>Setiap operasi baris harus berupa elemen GL_n(R) (berdeterminan unit di R); pembatalan faktor tak-unit dilarang.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-13B, B23-13D, B23-17B; Pemakai: B23-17D, B23-17E. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.4; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira im(PA) sama dengan im(A) secara himpunan; keduanya umumnya berbeda sebagai himpunan bagian Rⁿ, namun hasil bagi Rⁿ/im(PA) tetap isomorfik dengan Rⁿ/im(A).</p>
</details>

<details>
<summary><h3>D. Eliminasi pembangun redundan saat entri pivot adalah unit</h3></summary>
<p><strong>ID:</strong> B23-17D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Bila matriks presentasi memuat entri bernilai unit u ∈ R×, operasi baris dan kolom dapat memisahkan blok diagonal [1] sehingga 1 pembangun dan 1 relasi tereliminasi bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mereduksi matriks presentasi berukuran n × m menjadi (n − 1) × (m − 1) setiap kali terdapat entri unit di dalam matriks.</p>
<h4>Poin bahasan</h4>
<p>• Pemindahan entri unit ke posisi (1, 1) lewat tukar baris/kolom dan penskalaan u⁻¹; • Pembersihan baris 1 dan kolom 1 menjadi [[1, 0], [0, B]]; • Isomorfisme Rⁿ/im([[1, 0], [0, B]]) ≅ R^{n−1}/im(B).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A ekuivalen atas R dengan matriks blok [[1, 0], [0, B]] dengan B ∈ M_{(n−1)×(m−1)}(R), maka coker(A) ≅ coker(B).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Cari entri unit u ∈ R× di A; pindahkan ke posisi (1, 1) dengan tukar baris dan kolom. 2. Kalikan baris 1 dengan u⁻¹ ∈ R× sehingga posisi (1, 1) menjadi 1. 3. Nolkan sisa baris 1 dengan operasi kolom dan sisa kolom 1 dengan operasi baris. 4. Hapus baris 1 dan kolom 1 (yang mewakili ℤ/1ℤ = {0}) untuk menyisakan blok B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atas R = ℤ, matriks A = [[4, 6], [2, 5]] memiliki banyak cara reduksi: kurangi C₂ ← C₂ − C₁ ⇒ [[4, 2], [2, 3]], lalu R₂ ← R₂ − R₁ ⇒ [[4, 2], [−2, 1]]. Sekarang posisi (2, 2) adalah unit 1! Nolkan baris 2 dan kolom 2: R₁ ← R₁ − 2R₂ ⇒ [[8, 0], [−2, 1]], lalu C₁ ← C₁ + 2C₂ ⇒ [[8, 0], [0, 1]]. Eliminasi baris 2 &amp; kolom 2 menyisakan B = [8], sehingga M ≅ ℤ/8ℤ! (Cek: det(A) = 20 − 12 = 8.) Latihan: Reduksi matriks presentasi atas ℤ berikut menjadi 1 × 1: A = [[3, 1, 0], [2, 2, 1], [1, 0, 2]]. (Kunci: Tukar R₁ ↔ R₃ ⇒ [[1, 0, 2], [2, 2, 1], [3, 1, 0]]; nolkan kolom 1 dan baris 1 ⇒ blok 2 × 2 adalah B = [[2, −3], [1, −6]]; di B posisi (2, 1) = 1, nolkan ⇒ [9], jadi M ≅ ℤ/9ℤ. Cek det(A) = 3(4−0) − 1(4−1) = 12 − 3 = 9!)</p>
<h4>Batas Cakupan</h4>
<p>Prosedur pembersihan ini berhasil untuk tiap matriks yang memiliki minimal satu entri unit di R×; jika seluruh entri berada di dalam suatu ideal sejati (seperti semua entri genap di ℤ), tidak ada pembangun yang dapat dieliminasi.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-07E, B23-16B, B23-17C; Pemakai: B23-18C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.4; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa nilai absolut determinan matriks persegi A atas ℤ hanya memberi orde |M| = |det(A)| jika det(A) ≠ 0, bukan struktur dekomposisinya (misalnya [[2, 0], [0, 2]] berdeterminan 4 memberi ℤ/2ℤ ⊕ ℤ/2ℤ, bukan ℤ/4ℤ).</p>
</details>

<details>
<summary><h3>E. Kegagalan eliminasi saat seluruh entri berada di ideal sejati (contoh non-PID)</h3></summary>
<p><strong>ID:</strong> B23-17E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Atas gelanggang umum seperti k[x, y], matriks presentasi bisa gagal didiagonalkan karena tidak ada algoritma Euclidean atau entri tidak membentuk ideal utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali batas reduksi matriks presentasi atas gelanggang non-PID dan memverifikasi kapan suatu modul tidak dapat disederhanakan menjadi jumlah langsung modul siklik.</p>
<h4>Poin bahasan</h4>
<p>• Presentasi ideal I = (x, y) ⊂ k[x, y] atas k[x, y]: relasi y·e₁ − x·e₂ = 0; • Mengapa matriks [[y], [−x]] tidak dapat direduksi menjadi diagonal dengan unit; • Perbandingan dengan k[x] atau ℤ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A ∈ M_{n×m}(R) disebut tidak tereduksi lebih lanjut jika seluruh entri PAQ untuk sebarang P ∈ GL_n(R), Q ∈ GL_m(R) tetap berada dalam suatu ideal sejati I ⊊ R (misalnya ideal maksimal (x, y) pada k[x, y]).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis presentasi untuk N = (x, y) ⊂ k[x, y]: epimorfisme π: k[x, y]² ↠ (x, y) oleh π(f, g) = fx + gy memiliki ker(π) = k[x, y](y, −x)^T. 2. Matriks presentasi berukuran 2 × 1 adalah A = [[y], [−x]]. 3. Karena kedua entrinya di dalam 𝔪 = (x, y), untuk sebarang P ∈ GL₂(k[x, y]) dan Q ∈ GL₁(k[x, y]), semua entri PAQ tetap berada di 𝔪, sehingga tidak ada unit yang dapat muncul!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modul (x, y) atas k[x, y] disajikan oleh 2 pembangun dan 1 relasi dengan matriks A = [[y], [−x]] ∈ M_{2×1}(k[x, y]), sehingga (x, y) ≅ k[x, y]² / k[x, y](y, −x). Modul ini TIDAK bebas (punya relasi) sekaligus TIDAK siklik (tidak ada pembangun yang dapat dieliminasi). Latihan: Verifikasi bahwa untuk A = [[y], [−x]] ∈ M_{2×1}(k[x, y]), nilai π(y, −x) = 0 dan jelaskan mengapa tidak ada pasangan (a, b) ∈ k[x, y]² dengan ax + by = 1. (Kunci: π(y, −x) = yx − xy = 0; jika ax + by = 1, evaluasi di (x, y) = (0, 0) memberi 0 = 1 — kontradiksi.)</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi presentasi modul atas PID secara lengkap (Bentuk Normal Smith dan teorema struktur) serta resolusi bebas atas gelanggang polinomial banyak peubah berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-11E, B23-17D; Pemakai: tidak ada (penutup Bab 17; lanjutan ke Buku 24). Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.3 &amp; Bab 12 §12.1; Michael F. Atiyah dan Ian G. Macdonald, Introduction to Commutative Algebra (1969), Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap matriks atas gelanggang komutatif sebarang dapat didiagonalkan dengan Bentuk Normal Smith seperti atas ℤ atau k[x].</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Aksi polinomial dan perbandingan skalar</h2></summary>
<p><strong>Catatan:</strong> Satu ruang vektor V atas medan k bersama satu operator k-linear T: V → V membentuk struktur k[x]-modul dengan mendefinisikan x·v := T(v); contoh ini menyatukan konsep pembangun, submodul invarian, relasi, dan pilihan gelanggang skalar.</p>
<p><strong>Batas Bab:</strong> Membahas konstruksi V_T sebagai k[x]-modul, submodul yang tepat berupa subruang T-invarian, anihilator sebagai ideal polinomial minimal, serta contoh matriks 2 × 2 dan 3 × 3; tidak membangun bentuk kanonik rasional maupun Jordan penuh (dibahas pada teori lanjutan PID / aljabar linear lanjutan).</p>

<details>
<summary><h3>A. Ruang vektor bersama operator T sebagai k[x]-modul V_T</h3></summary>
<p><strong>ID:</strong> B23-18A</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Pemetaan evaluasi k[x] → End_k(V) yang mengirim x ↦ T mengubah pasangan (V, T) secara ekuivalen menjadi k[x]-modul V_T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan aksi p(x)·v := p(T)(v) pada ruang vektor V atas medan k dan membuktikan seluruh aksioma k[x]-modul.</p>
<h4>Poin bahasan</h4>
<p>• Definisi p(T) = ∑ aᵢ Tⁱ untuk p(x) = ∑ aᵢ xⁱ ∈ k[x]; • Bukti keempat aksioma k[x]-modul pada V_T; • Kesetaraan antara pemetaan k[x]-linear V_T → W_S dan pemetaan k-linear φ: V → W yang memenuhi φ ∘ T = S ∘ φ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan k-ruang vektor V dan operator k-linear T ∈ End_k(V), k[x]-modul V_T adalah himpunan V dengan penjumlahan vektor biasa dan aksi skalar p(x)·v := (a₀I + a₁T + … + a_d T^d)(v) untuk p(x) = a₀ + a₁x + … + a_d x^d ∈ k[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa p(T) adalah operator k-linear sehingga p(x)(u + v) = p(x)u + p(x)v. 2. Gunakan sifat gelanggang polinomial: (p + q)(T) = p(T) + q(T) dan (pq)(T) = p(T) ∘ q(T), sehingga (pq)·v = p·(q·v). 3. 1·v = I(v) = v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada V = ℝ² dengan T(a, b) = (b, −a) (rotasi 90°), aksi polinomial p(x) = x² + 2x + 3 pada v = (1, 0) adalah (T² + 2T + 3I)(1, 0) = (−1, 0) + 2(0, −1) + 3(1, 0) = (2, −2). Karena T² = −I, diperoleh (x² + 1)·v = 0 untuk semua v ∈ ℝ². Latihan: Untuk V = ℝ² dan T(a, b) = (2a + b, 2b), hitung (x² − 4x + 4)·(1, 1) di V_T. (Kunci: T(1, 1) = (3, 2), T²(1, 1) = (8, 4), sehingga (T² − 4T + 4I)(1, 1) = (8, 4) − (12, 8) + (4, 4) = (0, 0).)</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi ini bergantung pada kekomutatifan satu variabel x; dua operator T₁, T₂ yang tidak saling komut tidak langsung membentuk k[x, y]-modul (hanya bila T₁ ∘ T₂ = T₂ ∘ T₁).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-01D, B23-05E; Pemakai: B23-18B–E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 (Contoh 3) &amp; Bab 12 §12.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membentuk k[x, y]-modul dari dua operator T₁, T₂ yang tidak komut (T₁T₂ ≠ T₂T₁), sehingga aksioma (xy)·v = (yx)·v gagal.</p>
</details>

<details>
<summary><h3>B. Submodul dari V_T adalah subruang T-invarian</h3></summary>
<p><strong>ID:</strong> B23-18B</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Himpunan bagian W ⊆ V adalah k[x]-submodul dari V_T jika dan hanya jika W adalah k-subruang vektor yang memenuhi T(W) ⊆ W.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan kesetaraan antara k[x]-submodul dari V_T dan subruang T-invarian dari V, serta membandingkannya dengan k-subruang biasa.</p>
<h4>Poin bahasan</h4>
<p>• Bukti W k[x]-submodul ⇒ W k-subruang dan T(W) ⊆ W; • Bukti balik lewat induksi pada pangkat T^k(W) ⊆ W; • Hubungan dengan vektor eigen (submodul berdimensi 1 atas k).</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang vektor W ≤_k V disebut T-invarian bila T(w) ∈ W untuk semua w ∈ W.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. (⇒) Karena k ⊆ k[x], setiap k[x]-submodul W adalah k-subruang; ambil skalar x ∈ k[x] untuk memperoleh x·w = T(w) ∈ W. 2. (⇐) Jika T(W) ⊆ W, induksi memberi T^k(W) ⊆ W untuk semua k ≥ 0, sehingga kombinasi k-linear ∑ aᵢ Tⁱ(w) ∈ W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk rotasi T(a, b) = (−b, a) pada ℝ², garis W = ℝ(1, 0) adalah ℝ-subruang berdimensi 1, tetapi BUKAN ℝ[x]-submodul karena T(1, 0) = (0, 1) ∉ W; bahkan T tidak memiliki subruang 1-dimensi T-invarian sama sekali sehingga V_T adalah ℝ[x]-modul sederhana! Latihan: Tentukan semua k[x]-submodul sejati tak-nol dari ℝ² untuk T(a, b) = (3a, 2b). (Kunci: Karena nilai eigen 3 ≠ 2 berbeda, subruang T-invarian sejati tak-nolnya tepat hanya dua sumbu koordinat: ℝ(1, 0) dan ℝ(0, 1).)</p>
<h4>Batas Cakupan</h4>
<p>Teorema dekomposisi primer / Jordan untuk menguraikan V_T atas medan tertutup aljabar tidak dibahas penuh di sini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03C, B23-18A; Pemakai: B23-18C, B23-18D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 10 §10.1 &amp; Bab 12 §12.2; Thomas W. Hungerford, Algebra (1974), Bab VII §VII.4.</p>
<h4>Kesalahan umum</h4>
<p>Menguji hanya apakah W subruang vektor atas k tanpa memeriksa T(W) ⊆ W saat mencari k[x]-submodul dari V_T.</p>
</details>

<details>
<summary><h3>C. Generator siklik V_T dan presentasi melalui matriks xI − A</h3></summary>
<p><strong>ID:</strong> B23-18C</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Jika T direpresentasikan oleh matriks A ∈ Mₙ(k) pada basis {v₁, …, vₙ} dari V, maka k[x]ⁿ ↠ V_T memiliki matriks presentasi xIₙ − A!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan relasi x·vⱼ = ∑ a_{ij} vᵢ sebagai kolom matriks presentasi xI − A dan menyederhanakannya untuk menentukan struktur V_T.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan k[x]ⁿ ↠ V_T oleh eⱼ ↦ vⱼ; • Pembuktian kolom-kolom xI − A berada di kernel dan membangkitkan seluruh ker(π); • Contoh reduksi 2 × 2 atas k[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis {v₁, …, vₙ} dari V dengan T(vⱼ) = ∑_{i=1}^n a_{ij} vᵢ, pemetaan k[x]-linear π: k[x]ⁿ → V_T yang mengirim eⱼ ↦ vⱼ memenuhi im(xIₙ − A) = ker(π), sehingga V_T ≅ k[x]ⁿ / im(xIₙ − A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Susun matriks A = [T] ∈ Mₙ(k). 2. Bentuk matriks xIₙ − A ∈ Mₙ(k[x]). 3. Gunakan operasi baris dan kolom elementer yang sah atas gelanggang polinomial k[x] (B23-17D) untuk mengeliminasi pembangun dan melihat struktur sikliknya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk T dengan matriks A = [[0, −1], [1, 0]] atas ℝ, matriks presentasinya adalah M(x) = [[x, 1], [−1, x]] ∈ M₂(ℝ[x]). Karena posisi (1, 2) adalah unit 1 ∈ ℝ[x]×: lakukan R₂ ← R₂ − xR₁ ⇒ [[x, 1], [−1 − x², 0]], lalu C₁ ← C₁ − xC₂ ⇒ [[0, 1], [−(x² + 1), 0]]. Hapus baris 1 dan kolom 2 (blok unit 1) menyisakan [x² + 1], sehingga V_T ≅ ℝ[x]/(x² + 1) (modul siklik yang dibangkitkan oleh v₁ = (1, 0))! Latihan: Gunakan matriks xI − A untuk menentukan struktur ℝ[x]-modul dari V = ℝ² dengan A = [[2, 1], [0, 2]]. (Kunci: M(x) = [[x − 2, −1], [0, x − 2]]; posisi (1, 2) = −1 unit ⇒ reduksi memberi [(x − 2)²], sehingga V_T ≅ ℝ[x]/((x − 2)²), siklik!)</p>
<h4>Batas Cakupan</h4>
<p>Bukti umum bahwa im(xIₙ − A) tepat sama dengan seluruh ker(π) (menggunakan algoritma pembagian di k[x]ⁿ) dapat dilihat pada kasus n = 2 dan 3 di sini serta teorema struktur penuh atas PID.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-17A, B23-17D, B23-18A; Pemakai: B23-18D, B23-18E. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.7; David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dimensi ruang vektor V = 2 berarti modul V_T atas k[x] berperingkat 2 (padahal V_T selalu modul torsi atas k[x] bila dim_k(V) &lt; ∞!).</p>
</details>

<details>
<summary><h3>D. Anihilator V_T dan polinomial minimal vs polinomial karakteristik</h3></summary>
<p><strong>ID:</strong> B23-18D</p>
<p><strong>Peran:</strong> inti</p>
<p><strong>Catatan:</strong> Ketika V berdimensi berhingga atas k, V_T adalah modul torsi atas k[x] dengan anihilator Ann_{k[x]}(V_T) = (m_T(x)), di mana m_T(x) adalah polinomial minimal dari T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghubungkan anihilator modul V_T dengan polinomial minimal m_T(x) dan membedakannya dari polinomial karakteristik c_T(x).</p>
<h4>Poin bahasan</h4>
<p>• Mengapa Ann_{k[x]}(V_T) ≠ {0} saat dim_k(V) = n &lt; ∞; • Pembangun monik tunggal m_T(x) karena k[x] adalah PID; • Contoh di mana V_T siklik (m_T = c_T) vs tidak siklik (m_T ≠ c_T).</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial minimal m_T(x) adalah pembangun monik tunggal dari ideal anihilator Ann_{k[x]}(V_T) = {p(x) ∈ k[x] | p(T) = 0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena End_k(V) berdimensi n², himpunan {I, T, …, T^{n²}} bergantung linear atas k, sehingga Ann_{k[x]}(V_T) ≠ {0}. 2. Pilih polinomial monik berderajat terkecil di Ann_{k[x]}(V_T); itulah m_T(x). 3. V_T siklik sebagai k[x]-modul jika dan hanya jika deg(m_T) = dim_k(V).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk T = 2I₂ pada ℝ² (matriks [[2, 0], [0, 2]]), matriks xI − A = [[x − 2, 0], [0, x − 2]] sudah diagonal tanpa unit, sehingga V_T ≅ ℝ[x]/(x − 2) ⊕ ℝ[x]/(x − 2). Modul ini TIDAK siklik (butuh 2 pembangun), polinomial minimalnya m_T(x) = x − 2 (berderajat 1), sedangkan polinomial karakteristiknya c_T(x) = (x − 2)² (berderajat 2). Latihan: Bandingkan V_T untuk A₁ = [[3, 0], [0, 3]] dan A₂ = [[3, 1], [0, 3]] atas ℝ sebagai ℝ[x]-modul. (Kunci: Untuk A₁, V_T ≅ ℝ[x]/(x−3) ⊕ ℝ[x]/(x−3) tidak siklik dengan m = x − 3; untuk A₂, V_T ≅ ℝ[x]/((x−3)²) siklik dengan m = (x − 3)². Keduanya tidak isomorfik sebagai ℝ[x]-modul meski berdimensi 2 atas ℝ!)</p>
<h4>Batas Cakupan</h4>
<p>Teorema Cayley–Hamilton (bahwa m_T(x) | c_T(x)) muncul langsung dari determinan matriks xI − A atas k[x], namun teori faktor invarian penuh diselesaikan pada buku Aljabar Linear Lanjutan / PID.</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-09E, B23-10A, B23-18C; Pemakai: B23-18E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 14 §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua operator dengan polinomial karakteristik sama (seperti [[3, 0], [0, 3]] dan [[3, 1], [0, 3]]) menghasilkan k[x]-modul yang isomorfik.</p>
</details>

<details>
<summary><h3>E. Perbandingan sifat V atas k vs V_T atas k[x] (sintesis seluruh buku)</h3></summary>
<p><strong>ID:</strong> B23-18E</p>
<p><strong>Peran:</strong> uji</p>
<p><strong>Catatan:</strong> Contoh (V, T) merangkum pelajaran terpenting teori modul: ruang vektor atas medan k selalu bebas dan tak-bertorsi, tetapi setelah diberi aksi k[x] ia menjadi modul torsi tak-bebas yang strukturnya dikendalikan oleh relasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan lima sifat utama (kebebasan, torsi, submodul, pembangun minimal, isomorfisme) dari objek himpunan yang sama V ketika dipandang sebagai k-modul vs k[x]-modul V_T.</p>
<h4>Poin bahasan</h4>
<p>• V atas k: bebas berperingkat n = dim(V), bebas torsi, setiap subruang punya komplemen; • V_T atas k[x] (dim_k V &lt; ∞): tidak bebas, seluruhnya torsi, submodul = subruang T-invarian (belum tentu punya komplemen T-invarian!); • Penerapan contoh penyangkal terhadap komplemen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan pasangan (V, k) dan (V_T, k[x]) mengilustrasikan prinsip dasar B23-01A dan B23-02D: struktur aljabar suatu modul ditentukan bersama oleh gelanggang skalar dan aksinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji sifat bebas/torsi atas k (selalu bebas) vs atas k[x] (torsi bila dim_k V &lt; ∞). 2. Uji komplemen submodul: untuk A₂ = [[3, 1], [0, 3]], subruang W = ℝ(1, 0) adalah satu-satunya k[x]-submodul sejati tak-nol, sehingga W tidak memiliki komplemen T-invarian di ℝ² (tidak ada K ≤_{k[x]} V_T dengan V_T = W ⊕ K), padahal sebagai ℝ-ruang vektor W memiliki banyak komplemen!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil V = ℝ² dengan T(a, b) = (3a + b, 3b). Submodul W = ℝ(1, 0) adalah satu-satunya submodul 1-dimensi T-invarian karena satu-satunya ruang eigen adalah span{(1, 0)}. Jadi sebagai ℝ[x]-modul, V_T ≅ ℝ[x]/((x − 3)²) tidak dapat dipecah menjadi jumlah langsung dua submodul sejati tak-nol, walaupun sebagai ℝ-modul ℝ² = ℝ(1, 0) ⊕ ℝ(0, 1). Latihan: Untuk V = ℝ³ dengan T(a, b, c) = (b, c, 0) (operator geser nilpoten), buktikan bahwa ker(T) = ℝ(1, 0, 0) adalah submodul T-invarian yang tidak memiliki komplemen T-invarian di V_T, dan tentukan struktur k[x]-modul dari V_T. (Kunci: T³ = 0 dan T²(0, 0, 1) = (1, 0, 0) ≠ 0, sehingga V_T siklik dibangkitkan oleh (0, 0, 1) dengan anihilator (x³), yakni V_T ≅ ℝ[x]/(x³); satu-satunya submodul sejati tak-nolnya berantai ker(T) ⊂ ker(T²) ⊂ V, sehingga ker(T) tak punya komplemen T-invarian.)</p>
<h4>Batas Cakupan</h4>
<p>Langkah berikutnya setelah buku ini adalah mempelajari gelanggang Noetherian dan dekomposisi primer (Buku 24), lokalisasi dan spektrum prima (Buku 25), serta barisan eksak dan produk tensor (Buku 26).</p>
<h4>Keterkaitan</h4>
<p>Alat: B23-03C, B23-04D, B23-18B, B23-18D; Pemakai: Buku 24, Buku 25, Buku 26. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 12 §12.2–§12.3; Serge Lang, Algebra, Ed. ke-3 (2002), Bab III §7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap submodul dari modul terbangkit berhingga pasti memiliki komplemen langsung seperti halnya subruang pada ruang vektor.</p>
</details>
</details>
