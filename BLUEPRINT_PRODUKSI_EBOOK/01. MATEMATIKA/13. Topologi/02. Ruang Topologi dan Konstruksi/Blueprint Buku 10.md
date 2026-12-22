<h1>Homeomorfisma, Penyematan, dan Topologi Induks</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 13. Topologi | Rumpun 02. Ruang Topologi dan Konstruksi | Buku 10.</p>

<p><strong>Batas Cakupan:</strong> definisi dan kriteria uji homeomorfisme (peta terbuka/tertutup, korespondensi basis, invers eksplisit), contoh ruang homeomorfik dan tak homeomorfik (termasuk proyeksi stereografis dan argumen cut point), invarian topologis dasar versus bukan invarian, penyematan topologis (embedding) dan kriterianya, serta kerangka topologi induksi, awal, dan akhir beserta sifat universalnya. Aksioma ruang topologi, konstruksi subruang/produk/kuotien, dan fungsi kontinu umum menjadi milik Buku 06–09; teori formal keterhubungan, kekompakan, dan teorema invers kompak–Hausdorff menjadi milik Rumpun 03.</p>

<h2>Daftar Bab Buku 10</h2>
<ol>
  <li>Bab 1: Gagasan homeomorfisma</li>
  <li>Bab 2: Uji homeomorfisma</li>
  <li>Bab 3: Contoh ruang homeomorfik</li>
  <li>Bab 4: Contoh ruang tak homeomorfik</li>
  <li>Bab 5: Invarian topologis</li>
  <li>Bab 6: Penyematan topologis</li>
  <li>Bab 7: Kriteria penyematan</li>
  <li>Bab 8: Topologi induksi dari pemetaan</li>
  <li>Bab 9: Topologi awal dan akhir</li>
  <li>Bab 10: Tafsiran kesetaraan bentuk</li>
  <li>Bab 11: Tabel pasangan ruang</li>
  <li>Bab 12: Kesalahan umum homeomorfisma</li>
  <li>Bab 13: Latihan uji homeomorfisma</li>
  <li>Bab 14: Latihan penyematan</li>
  <li>Bab 15: Soal cerita bentuk yang sama</li>
  <li>Bab 16: Menaksir kesetaraan bentuk</li>
  <li>Bab 17: Homeomorfisma dan klasifikasi</li>
  <li>Bab 18: Kajian kasus tiga bentuk bidang diuji</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan homeomorfisma</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan kesetaraan bentuk paling mendasar dalam topologi: homeomorfisme.</p>
  <details>
  <summary><h3>A. Arti 'sama secara topologi'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan analogi peregangan kontinu tanpa merobek dan tanpa menempelkan titik berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan definisi formal homeomorfisme f: X → Y beserta makna intuitifnya.</p>
  <h4>Poin bahasan</h4>
  <p>Bijeksi dua arah kontinu; korespondensi satu-satu antara keluarga himpunan terbuka T_X dan T_Y; notasi X ≅ Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y disebut homeomorfisme jika f bijektif, f kontinu, dan f^{-1}: Y → X kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi empat syarat berurutan: (1) injektif, (2) surjektif, (3) f kontinu, (4) f^{-1} kontinu (atau f peta terbuka/tertutup).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 2x + 3 memetakan R ke R secara homeomorfik dengan invers f^{-1}(y) = (y - 3)/2 yang juga kontinu. Latihan: periksa apakah g(x) = x^3 dari R ke R merupakan homeomorfisme.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diffeomorfisme atau kelancaran turunan (cabang Kalkulus/Geometri Diferensial).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka seluruh tema kesetaraan ruang pada Buku 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bijeksi kontinu otomatis mempunyai invers yang kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Homeomorfisme sebagai relasi ekuivalensi antar ruang</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa hubungan X ≅ Y bersifat refleksif, simetris, dan transitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan refleksivitas, simetri, dan transitivitas relasi homeomorfisme.</p>
  <h4>Poin bahasan</h4>
  <p>id_X homeomorfisme; invers dari homeomorfisme adalah homeomorfisme; komposisi dua homeomorfisme adalah homeomorfisme.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ≅ X; X ≅ Y ⇒ Y ≅ X; (X ≅ Y ∧ Y ≅ Z) ⇒ X ≅ Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta komposisi dua fungsi kontinu tetap kontinu dan (g ∘ f)^{-1} = f^{-1} ∘ g^{-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena (0, 1) ≅ (-1, 1) dan (-1, 1) ≅ R, langsung disimpulkan (0, 1) ≅ R tanpa menulis ulang peta gabungannya. Latihan: buktikan bahwa f^{-1} juga merupakan homeomorfisme bila f homeomorfisme.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paradoks ukuran kelas semua ruang topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong pemanfaatan ruang perantara sederhana pada Bab 3. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa invers dari fungsi identitas tidak perlu dicari saat memakai sifat refleksif.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa bijeksi kontinu saja tidak cukup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh klasik kegagalan kekontinuan invers f^{-1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa f: [0, 1) → S^1, f(t) = (cos 2πt, sin 2πt) bijektif kontinu tetapi bukan homeomorfisme.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan [0, 0,5) terbuka di [0, 1), tetapi bayangannya tidak terbuka di S^1 (kehilangan busur kiri di titik (1, 0)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat f^{-1} kontinu tidak dapat dibuang dari definisi homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu himpunan terbuka U ⊆ X sehingga f(U) = (f^{-1})^{-1}(U) tidak terbuka di Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f: [0, 1) → S^1, titik (1, 0) ∈ f([0, 0,5)) tidak memiliki busur terbuka di S^1 yang seluruhnya termuat di f([0, 0,5)) karena titik mendekati (1, 0) dari bawah berasal dari t → 1^-. Latihan: berikan contoh bijeksi kontinu lain dari (R, d_diskret) ke (R, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema invers otomatis bagi domain kompak dan kodomain Hausdorff (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas alasan syarat (4) pada definisi Subbab 1.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap '1-1, pada, dan kontinu' sudah cukup menamai sebuah peta sebagai homeomorfisme.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan isomorfisme himpunan, isometri, dan homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga tingkat kesamaan struktur dari yang terlemah hingga terkuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan kekuatan bijeksi murni, homeomorfisme, dan isometri.</p>
  <h4>Poin bahasan</h4>
  <p>Bijeksi (kardinalitas saja); homeomorfisme (struktur terbuka); isometri (jarak eksak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isometri ⇒ homeomorfisme ⇒ bijeksi, dan kedua implikasi tidak dapat dibalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah jarak eksak berubah atau hanya bentuk himpunan terbuka yang dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 2x pada R adalah homeomorfisme tetapi bukan isometri (jarak berlipat dua); f: (0, 1) → R via tan(π(x - 1/2)) juga bukan isometri. Sebaliknya [0, 1] dan (0, 1) punya bijeksi tetapi tidak homeomorfik. Latihan: klasifikasikan translasi T(x) = x + 5 pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesetaraan homotopi (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Buku 01 (isometri) dengan Buku 10 (homeomorfisme). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'homeomorfik' untuk menyatakan kedua ruang memiliki ukuran panjang atau luas yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 10 dalam Rumpun 02</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan homeomorfisme, penyematan, dan topologi induksi sebagai penutup Rumpun 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan Buku 10 dengan Buku 08 (konstruksi) dan Buku 09 (kontinuitas).</p>
  <h4>Poin bahasan</h4>
  <p>Rumpun 02: definisi (06) → contoh khusus (07) → konstruksi (08) → fungsi kontinu (09) → homeomorfisme/penyematan/topologi awal-akhir (10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua arah induksi: topologi awal (initial, ditarik mundur) dan topologi akhir (final, didorong maju).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas ini untuk menahan pembahasan penuh kekompakan dan keterhubungan hingga Rumpun 03.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invarian topologis seperti jumlah titik terisolasi atau status Hausdorff diuji di Buku 10, sedangkan pembuktian umum kekompakan/keterhubungan ditunda ke Rumpun 03. Latihan: sebutkan dua invarian topologis sederhana yang sudah dipelajari di Buku 06–08.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup homotopi atau invarian homologi (Rumpun 06–07).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 menuju teknik uji homeomorfisme pada Bab 2. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggunakan invarian aljabar lanjut sebelum menguasai uji bijeksi terbuka/tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Uji homeomorfisma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan teknik praktis untuk membuktikan atau membantah status homeomorfisme suatu pemetaan.</p>
  <details>
  <summary><h3>A. Kriteria peta terbuka dan peta tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mengganti uji kekontinuan f^{-1} dengan uji bayangan himpunan terbuka atau tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bijeksi kontinu f: X → Y adalah homeomorfisme ⇔ f terbuka ⇔ f tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas (f^{-1})^{-1}(U) = f(U) bagi bijeksi; kesetaraan U terbuka ⇒ f(U) terbuka dan F tertutup ⇒ f(F) tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f bijeksi kontinu: (f homeomorfisme) ⇔ (f open map) ⇔ (f closed map).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan f homeomorfisme, periksa empat pilihan: cari rumus eksplisit f^{-1} kontinu, uji f terbuka, uji f tertutup, atau gunakan korespondensi basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika f(x) = 3x - 1 pada R, peta interval terbuka (a, b) menjadi (3a - 1, 3b - 1) langsung membuktikan f peta terbuka sehingga f homeomorfisme. Latihan: buktikan bahwa jika f bijeksi, maka f terbuka ⇔ f tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pemetaan terbuka analisis fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Alat operasional utama bagi Bab 3 dan Bab 13. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'f peta terbuka' berlaku pada f(U) tanpa mengasumsikan f bijektif.</p>
  </details>
  <details>
  <summary><h3>B. Korespondensi satu-satu pada basis topologi</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan uji homeomorfisme dengan hanya memeriksa anggota basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bijeksi f: X → Y adalah homeomorfisme jika f(U) ∈ B_Y untuk setiap U ∈ B_X dan f^{-1}(V) ∈ B_X untuk setiap V ∈ B_Y.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta dan bayangan bijektif selalu menjaga gabungan; efisiensi uji pada basis kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_X basis X, B_Y basis Y: f(B_X) = B_Y (bijeksi) ⇒ f homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan f bijeksi; tunjukkan f memetakan tiap anggota basis X ke himpunan terbuka Y dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dua ruang Sierpiński {0, 1} dengan T_1 = {∅, {1}, {0, 1}} dan T_2 = {∅, {0}, {0, 1}}, peta tukar swap(0) = 1, swap(1) = 0 memetakan satu-satunya basis {1} ke {0} sehingga keduanya homeomorfik. Latihan: uji apakah translasi T_c(x) = x + c pada R_ℓ (batas bawah) memetakan basis [a, b) ke [a + c, b + c).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas basis lokal pada ruang tak first-countable.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat uji homeomorfisme pada ruang berbasis sederhana di Bab 3 dan 13. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu arah f(B_X) ⊆ T_Y tanpa memastikan f^{-1}(B_Y) ⊆ T_X.</p>
  </details>
  <details>
  <summary><h3>C. Uji lewat rumus invers eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus kalkulus/aljabar di mana f^{-1} mudah ditulis dan diuji kekontinuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan uji homeomorfisme memakai dua fungsi kontinu yang saling invers (g ∘ f = id_X, f ∘ g = id_Y).</p>
  <h4>Poin bahasan</h4>
  <p>Strategi ganda: cek f kontinu, cek g kontinu, cek g(f(x)) = x dan f(g(y)) = y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y dan g: Y → X kontinu dengan g ∘ f = id_X dan f ∘ g = id_Y, maka f homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah melewatkan salah satu dari dua komposisi g ∘ f atau f ∘ g saat membuktikan bijeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^x dari R ke (0, ∞) dan g(y) = ln y dari (0, ∞) ke R keduanya kontinu dan saling invers sehingga R ≅ (0, ∞). Latihan: uji f(x) = x^3 dan g(y) = y^{1/3} dari R ke R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema fungsi invers terdiferensialkan.</p>
  <h4>Keterkaitan</h4>
  <p>Metode paling sering digunakan pada Bab 3. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan f ∘ g = id_Y saja tanpa memeriksa g ∘ f = id_X (gagal bila bukan injektif!).</p>
  </details>
  <details>
  <summary><h3>D. Menjaga kewaspadaan: tidak semua bijeksi punya invers aljabar sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan kriteria kompak-Hausdorff atau kriteria basis jauh lebih bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui batas metode invers eksplisit pada pemetaan trigonometri seperti proyeksi S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh f(x) = x + sin(x)/2 pada R (monoton naik ketat dan kontinu ⇒ homeomorfisme meski tak punya invers elementer!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R: setiap fungsi kontinu naik ketat dan surjektif adalah homeomorfisme ke R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji turunan f'(x) ≥ 1/2 > 0 untuk memastikan naik ketat dan lim_{x→±∞} f(x) = ±∞ untuk surjektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + (1/2)sin x memenuhi f'(x) = 1 + (1/2)cos x ≥ 1/2 > 0 sehingga bijektif kontinu dari R ke R dan memetakan interval terbuka ke interval terbuka (homeomorfisme!). Latihan: uji g(x) = x^3 + x dari R ke R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema fungsi implisit multivariabel.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan f bukan homeomorfisme hanya karena rumus f^{-1} tidak bisa ditulis dengan fungsi elementer.</p>
  </details>
  <details>
  <summary><h3>E. Strategi membantah homeomorfisme (mencari invarian pembeda)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa membantah X ≅ Y tidak menuntut menguji semua bijeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat topologis (invarian) untuk langsung menyimpulkan X ≇ Y.</p>
  <h4>Poin bahasan</h4>
  <p>Kardinalitas berbeda; banyak himpunan terbuka berbeda; sifat T_1/T_2; titik terisolasi; titik potong (cut point).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat sifat topologis P sehingga X memenuhi P tetapi Y tidak, maka X ≇ Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari sifat P paling sederhana yang memisahkan X dan Y; buktikan P terpelihara oleh homeomorfisme; tunjukkan satu ruang punya P dan satunya tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (R, d_2) dan (R, d_diskret) punya kardinalitas sama, tetapi {0} terbuka di ruang diskret dan tidak di d_2; lebih tajam lagi, semua singleton terbuka di diskret (invarian!) sedangkan tidak ada di d_2 ⇒ tak homeomorfik! Latihan: bedakan {a, b} (diskret) dari {a, b} (Sierpiński) memakai sifat T_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai grup pokok π_1 atau homologi (Rumpun 06–07).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sistematis Bab 4 dan Bab 5. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji satu fungsi tertentu f: X → Y gagal kontinu lalu menyimpulkan X ≇ Y (salah! Mungkin fungsi lain bekerja).</p>
  </details>
  <details>
  <summary><h3>F. Uji homeomorfisme pada ruang hingga melalui matriks/daftar terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menangani verifikasi lengkap pada ruang 2 dan 3 titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan mencocokkan ukuran |T_X| serta distribusi ukuran himpunan terbuka di kedua ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ruang hingga, jika X ≅ Y maka |X| = |Y| dan banyak himpunan terbuka berukuran k harus sama di kedua ruang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian distribusi ukuran: |{U ∈ T_X : |U| = k}| = |{V ∈ T_Y : |V| = k}| untuk setiap k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |T_X| terlebih dahulu; bila berbeda langsung X ≇ Y; bila sama, cocokkan ukuran tiap himpunan terbuka dan temukan bijeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada {a, b, c}, topologi {∅, {a}, {a, b, c}} tidak homeomorfik dengan {∅, {a, b}, {a, b, c}} karena yang pertama memuat terbuka berukuran 1 sedangkan yang kedua berukuran 2. Latihan: uji apakah {∅, {a}, {b}, {a, b}, {a, b, c}} homeomorfik dengan {∅, {b}, {c}, {b, c}, {a, b, c}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung seluruh 29 topologi pada 3 titik (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 menuju galeri contoh Bab 3. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |T_X| = |T_Y| sudah cukup menjamin X ≅ Y pada ruang hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh ruang homeomorfik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun galeri pasangan ruang yang tampak berbeda secara ukuran atau bentuk tetapi identik secara topologi.</p>
  <details>
  <summary><h3>A. Kesetaraan seluruh interval terbuka: (a, b) ≅ (-1, 1) ≅ R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa panjang dan keterbatasan bukan halangan bagi homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun peta linear dari (a, b) ke (c, d) dan peta tangen/rasional dari (-1, 1) ke R.</p>
  <h4>Poin bahasan</h4>
  <p>f(x) = c + (d - c)(x - a)/(b - a); f(x) = tan(πx/2); alternatif aljabar g(x) = x/(1 - |x|).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ a < b, ∀ c < d: (a, b) ≅ (c, d) ≅ R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan invers eksplisit pada kedua peta dan sifat transitivitas Subbab 1.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = tan(πx/2) memetakan (-1, 1) ke R dengan f(-0,5) = -1, f(0) = 0, f(0,5) = 1 dan invers f^{-1}(y) = (2/π) arctan y. Latihan: tuliskan rumus homeomorfisme eksplisit dari (2, 5) ke (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interval setengah terbuka [0, 1) (berbeda!).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh paling fundamental untuk membedakan panjang dari topologi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai batas πx alih-alih πx/2 pada tan sehingga domainnya melompat di x = ±1/2.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi stereografis: S^1 \ {N} ≅ R</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri lingkaran berlubang satu titik dengan garis bilangan riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus proyeksi stereografis p(x, y) = x/(1 - y) beserta inversnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kutub utara N = (0, 1); garis dari N melewati (x, y) memotong sumbu-x di t = x/(1 - y); invers (2t/(t^2 + 1), (t^2 - 1)/(t^2 + 1)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p: S^1 \ {(0, 1)} → R, p(x, y) = x/(1 - y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi x^2 + y^2 = 1 pada rumus invers; substitusi kedua komposisi p(p^{-1}(t)) = t dan sebaliknya; pastikan penyebut 1 - y ≠ 0 dan t^2 + 1 ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (1, 0) dipetakan ke t = 1/(1 - 0) = 1; kutub selatan (0, -1) dipetakan ke t = 0. Latihan: verifikasi bahwa t = 2 menghasilkan titik (4/5, 3/5) pada S^1 dan hitung kembali p(4/5, 3/5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompaktifikasi satu titik S^n secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik interaksi geometri dan topologi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuang kutub utara (0, 1) sehingga penyebut 1 - y bernilai 0.</p>
  </details>
  <details>
  <summary><h3>C. Cakram terbuka B_2(0, 1), persegi terbuka (-1, 1)^2, dan R^2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sudut tajam pada persegi bukanlah halangan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara intuitif dan aljabar bahwa B_2(0, 1) ≅ (-1, 1)^2 ≅ R^2.</p>
  <h4>Poin bahasan</h4>
  <p>Peta radial dari bola d_2 ke bola d_∞: p ↦ (d_2(p)/d_∞(p)) · p (0 ↦ 0); peta (x, y) ↦ (tan(πx/2), tan(πy/2)) ke R^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_2(0, 1) ≅ B_∞(0, 1) = (-1, 1)^2 ≅ R^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Subbab 3.A dan produk fungsi kontinu (tan × tan) untuk (-1, 1)^2 ≅ R^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta (x, y) ↦ (tan(πx/2), tan(πy/2)) langsung membuktikan (-1, 1)^2 ≅ R^2 lewat dua baris sifat universal produk! Latihan: periksa ke mana titik sudut (0,5, 0,5) pada (-1, 1)^2 dipetakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homeomorfisme R^m ≅ R^n untuk m ≠ n (butuh homologi/invariansi domain).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 3.A ke dimensi dua. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sudut tajam 90° pada persegi mencegahnya homeomorfik dengan lingkaran/cakram.</p>
  </details>
  <details>
  <summary><h3>D. Grafik fungsi kontinu homeomorfik dengan domainnya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kurva grafik {(x, f(x)) : x ∈ X} selalu memiliki topologi identik dengan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan X ≅ G(f) ⊆ X × Y untuk sembarang fungsi kontinu f: X → Y.</p>
  <h4>Poin bahasan</h4>
  <p>Peta Φ(x) = (x, f(x)) dan inversnya adalah pembatasan proyeksi π_1|_{G(f)}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu ⇒ X ≅ G(f) = {(x, f(x)) : x ∈ X}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai sifat universal produk untuk kontinuitas Φ; pakai sifat subruang dan proyeksi π_1 untuk kontinuitas inversnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parabola y = x^2 di R^2 homeomorfik dengan garis lurus R melalui Φ(x) = (x, x^2). Latihan: buktikan kurva y = e^x dan y = sin x keduanya homeomorfik dengan R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grafik fungsi tak kontinu (bisa gagal!).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi elegan dari konstruksi subruang dan produk Buku 08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan grafik G(f) selalu homeomorfik dengan X tanpa syarat f kontinu (gagal untuk f(x) = 1/x yang digeser atau fungsi tangga).</p>
  </details>
  <details>
  <summary><h3>E. Contoh ruang homeomorfik dari kuotien: S^1 dan T^2</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kembali hasil konstruksi Buku 08 sebagai contoh homeomorfisme utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kesetaraan [0, 1]/(0 ~ 1) ≅ R/Z ≅ S^1 dan [0, 1]^2/~ ≅ S^1 × S^1 = T^2.</p>
  <h4>Poin bahasan</h4>
  <p>Pengingat bahwa kedua pasangan ini sudah teridentifikasi sebagai bijeksi kuotien kontinu yang tertutup/terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>[0, 1]/(0 ~ 1) ≅ R/Z ≅ S^1; [0, 1]^2/~ ≅ T^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan peta kuotien bijektif adalah homeomorfisme langsung dari definisi T_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menganggap S^1 sebagai [0, 1]/(0 ~ 1) atau sebagai R/Z atau sebagai {(x, y) : x^2 + y^2 = 1} semuanya sah secara topologi. Latihan: sebutkan mengapa memilih model R/Z paling nyaman untuk sifat penjumlahan sudut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti ulang detail S^1 ≅ [0, 1]/(0 ~ 1) (sudah tuntas di Buku 08 Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju contoh tak homeomorfik di Bab 4. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua representasi kuotien berbeda tak dapat saling homeomorfik bila ruang asalnya tak homeomorfik ([0, 1] ≇ R).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Contoh ruang tak homeomorfik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan cara membantah homeomorfisme memakai invarian dasar sebelum teori lanjut Rumpun 03.</p>
  <details>
  <summary><h3>A. Membedakan R dari (R, d_diskret) dan dari Q</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat terisolasi dan kardinalitas sebagai pembeda paling cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan R ≇ R_{diskret} dan R ≇ Q dengan argumen dua baris.</p>
  <h4>Poin bahasan</h4>
  <p>R tak terhitung sedangkan Q terhitung; R_{diskret} memiliki singleton terbuka sedangkan R tidak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kardinalitas |Q| = ℵ_0 < 2^{ℵ_0} = |R|; titik terisolasi di R_{diskret} ada, di R tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kardinalitas terlebih dahulu; bila sama, uji keberadaan titik terisolasi atau jumlah himpunan terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tak ada satu pun bijeksi antara R dan Q, sehingga mustahil ada homeomorfisme. Antara R dan R_{diskret}, ada bijeksi namun R_{diskret} punya singleton terbuka sementara R tidak. Latihan: buktikan Z ≇ Q memakai sifat titik terisolasi (Z punya, Q tidak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan teorema kekompakan.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh kontras paling bersih bagi Subbab 2.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Z dan Q homeomorfik karena keduanya terhitung dan memiliki topologi subruang dari R.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan [0, 1] dari (0, 1) dan dari [0, 1)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan teknik menghapus satu titik (cut point) untuk memisahkan interval tanpa kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan argumen jumlah komponen setelah penghapusan satu titik x untuk membuktikan [0, 1] ≇ (0, 1) ≇ [0, 1).</p>
  <h4>Poin bahasan</h4>
  <p>Menghapus titik mana pun di (0, 1) selalu memutusnya menjadi 2 bagian (0 titik tak-memutus); [0, 1) punya tepat 1 (titik 0); [0, 1] punya tepat 2 (titik 0 dan 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah titik ujung (bukan cut point): (0, 1) = 0; [0, 1) = 1; [0, 1] = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f: X → Y homeomorfisme, maka f|_{X\{x\}}: X \ {x} → Y \ {f(x)} tetap homeomorfisme; bandingkan sifat keterputusan ruang sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena [0, 1] memiliki tepat 2 titik yang bila dihapus menyisakan ruang terhubung sedangkan (0, 1) memiliki 0 titik demikian, maka [0, 1] ≇ (0, 1)! Latihan: gunakan argumen sama untuk membedakan [0, 1) dari [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema keterhubungan interval secara penuh (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kecerdikan invarian 'hapus satu titik'. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyatakan bahwa [0, 1] \ {x} terhubung hanya untuk x ∈ {0, 1}.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan lingkaran S^1 dari interval [0, 1] dan dari R</h3></summary>
  <p><strong>Catatan:</strong> Memperluas argumen hapus satu titik ke lingkaran S^1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan S^1 ≇ [0, 1] dan S^1 ≇ R memakai penghapusan satu titik.</p>
  <h4>Poin bahasan</h4>
  <p>Pada S^1, menghapus titik mana pun tetap menyisakan ruang terhubung (homeomorfik R); pada [0, 1] dan R, menghapus titik tengah memutusnya menjadi 2 bagian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ p ∈ S^1: S^1 \ {p} ≅ R (tetap terhubung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan f: S^1 → R homeomorfisme; pilih x_0 ∈ S^1 dengan f(x_0) = 0; maka S^1 \ {x_0} ≅ R \ {0} (kontradiksi: kiri terhubung, kanan terputus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memotong lingkaran di satu titik hanya membukanya menjadi tali lurus, tidak membelahnya jadi dua; memotong garis R di 0 membelahnya menjadi (-∞, 0) dan (0, ∞). Latihan: buktikan S^1 ≇ [0, 1) dengan argumen hapus satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai grup pokok π_1(S^1) = Z (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik ujung 0 pada [0, 1] alih-alih titik tengah 1/2 saat membantah S^1 ≅ [0, 1].</p>
  </details>
  <details>
  <summary><h3>D. Membedakan huruf X, T, dan Y (atau titik cabang berderajat ≥ 3)</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan penghitungan komponen saat satu titik cabang dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan huruf X (4 cabang), huruf T (3 cabang), dan interval [0, 1] (2 cabang) saling tak homeomorfik.</p>
  <h4>Poin bahasan</h4>
  <p>Menghapus titik pusat pada X menghasilkan 4 bagian; pada T/Y menghasilkan 3 bagian; pada [0, 1] maksimal 2 bagian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Maksimum banyak komponen setelah menghapus 1 titik: X → 4, T → 3, [0, 1] → 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f: X → T homeomorfisme, hapus titik pusat p ∈ X dan bayangannya f(p) ∈ T; jumlah komponen X \ {p} (= 4) tak mungkin sama dengan ≤ 3 komponen di T \ {f(p)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walau T dan Y tampak berbeda secara estetika, keduanya homeomorfik (3 cabang bertemu di 1 titik), namun keduanya tidak homeomorfik dengan X (4 cabang). Latihan: tentukan pasangan huruf kapital (A, B, C, E, I, O, P) yang saling homeomorfik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invarian homotopi graf.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju soal cerita Bab 15. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Y dan T tidak homeomorfik karena sudut cabangnya berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan dua topologi pada himpunan yang sama (R vs R_ℓ)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu himpunan titik dapat memiliki banyak kelas homeomorfisme berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan garis bilangan baku R terhadap garis Sorgenfrey R_ℓ (basis [a, b)).</p>
  <h4>Poin bahasan</h4>
  <p>R memiliki basis terhitung (second-countable), sedangkan R_ℓ tidak (karena setiap basis wajib memuat himpunan dengan titik minimum x bagi setiap x ∈ R!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R ≇ R_ℓ karena second-countable adalah invarian topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan B basis R_ℓ; untuk setiap x ∈ R, pilih B_x ∈ B dengan x ∈ B_x ⊆ [x, x + 1); maka min(B_x) = x sehingga peta x ↦ B_x injektif ⇒ |B| ≥ |R|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: argumen sederhana min(B_x) = x langsung membuktikan R_ℓ gagal second-countable, sehingga R_ℓ ≇ R walaupun himpunan titiknya identik! Latihan: uji apakah R_ℓ bersifat Hausdorff (ya, karena T_R ⊆ T_{R_ℓ}).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat Lindelöf R_ℓ secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju daftar invarian topologis Bab 5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bila dua ruang memiliki himpunan titik sama dan sama-sama Hausdorff maka pasti homeomorfik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Invarian topologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan konsep invarian topologis secara formal dan mengelompokkan invarian dasar versus bukan invarian.</p>
  <details>
  <summary><h3>A. Definisi formal invarian topologis</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat agar suatu sifat P disebut sifat topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa suatu sifat yang didefinisikan murni lewat himpunan terbuka pasti invarian.</p>
  <h4>Poin bahasan</h4>
  <p>P adalah invarian topologis bila (X memiliki P ∧ X ≅ Y) ⇒ Y memiliki P.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh invarian: kardinalitas, |T_X|, T_0, T_1, T_2, first/second-countable, metrisabel, titik terisolasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan P invarian, terjemahkan semua objek bukti P di X ke Y memakai f(U) terbuka dan f^{-1}(V) terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan sifat Hausdorff adalah invarian cukup 3 baris: pisahkan f^{-1}(y_1), f^{-1}(y_2) oleh U, V disjoin di X, lalu f(U), f(V) memisahkan y_1, y_2 di Y. Latihan: buktikan sifat 'memiliki minimal satu titik terisolasi' adalah invarian topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invarian aljabar (grup pokok, homologi).</p>
  <h4>Keterkaitan</h4>
  <p>Formalisasi dari strategi Bab 2.E dan Bab 4. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'setiap bola berjari-jari 1 memiliki luas π' adalah invarian topologis.</p>
  </details>
  <details>
  <summary><h3>B. Katalog bukan invarian: diameter, keterbatasan, dan kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat ruang metrik yang hancur di bawah homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan pasangan ruang metrik homeomorfik yang berbeda keterbatasan atau kelengkapannya.</p>
  <h4>Poin bahasan</h4>
  <p>R (tak terbatas, lengkap) ≅ (-1, 1) (terbatas, tak lengkap) via tan(πx/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukan invarian topologis: panjang, luas, diameter, keterbatasan, jarak eksak, dan kelengkapan Cauchy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pasangan R ≅ (-1, 1) untuk langsung mematahkan klaim bahwa sifat metrik adalah invarian topologis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan x_n = 1 - 1/n di (-1, 1) adalah barisan Cauchy tanpa limit di (-1, 1), padahal bayangannya tan(πx_n/2) → ∞ tidak Cauchy di R! Latihan: periksa apakah 'merupakan himpunan terbatas' adalah invarian topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelengkapan penuh secara teknis (Rumpun 01 Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan kembali Bab 1.D dan Buku 01 Bab 17.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang metrik yang homeomorfik dengan ruang lengkap pasti ikut lengkap.</p>
  </details>
  <details>
  <summary><h3>C. Invarian lokal: titik terisolasi dan derajat titik cabang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana invarian di sekitar satu titik dapat menggagalkan homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika f: X → Y homeomorfisme dan x terisolasi di X, maka f(x) terisolasi di Y.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat {x} ∈ T_X ⇒ {f(x)} = f({x}) ∈ T_Y; sifat jumlah komponen lokal di sekitar titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x terisolasi di X ⇔ {x} ∈ T_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan banyaknya titik terisolasi di X versus Y (invarian bilangan kardinal!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X = {0} ∪ [1, 2], titik 0 terisolasi (ada tepat 1 titik terisolasi), sehingga X ≇ [1, 2] (0 titik terisolasi). Latihan: bandingkan jumlah titik terisolasi pada Z, N, dan Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas titik cabang berderajat tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong argumen Bab 4.A dan Bab 4.D. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah jumlah titik terisolasi sama di kedua ruang sebelum mengklaim homeomorfik.</p>
  </details>
  <details>
  <summary><h3>D. Invarian keterhitungan: second-countable dan separabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua sifat ukuran topologi yang selalu terjaga oleh homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat second-countable dan separabel keduanya adalah invarian topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Jika B basis terhitung X, maka {f(U) : U ∈ B} basis terhitung Y; jika D padat terhitung di X, maka f(D) padat terhitung di Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ≅ Y ⇒ (X second-countable ⇔ Y second-countable) dan (X separabel ⇔ Y separabel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa f memelihara kardinalitas, basis, dan keterpadatan himpunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena R separabel (Q padat terhitung) dan R_ℓ juga separabel (Q tetap padat di R_ℓ!), separabilitas gagal membedakan R dari R_ℓ; kita butuh second-countable (Bab 4.E). Latihan: tunjukkan Q tetap padat di garis Sorgenfrey R_ℓ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat c.c.c. (countable chain condition).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 4.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat separabel cukup membedakan R dari R_ℓ.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip batas pemisahan invarian</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa kecocokan seluruh invarian yang diketahui belum tentu membuktikan X ≅ Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami arah satu arah: (X ≅ Y ⇒ invarian sama), bukan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh Q dan Q^2? Faktanya keduanya sama-sama ruang metrik terhitung tanpa titik terisolasi (homeomorfik menurut Teorema Sierpiński!); namun ruang metrik separabel tak terhitung bisa sangat berbeda meski sama-sama T_2 dan second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian hanya efektif sebagai alat penyaring (membantah) atau pembangun dugaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan X ≅ Y secara sah, wajib mengonstruksi satu pemetaan homeomorfisme f eksplisit (atau memakai teorema klasifikasi terbukti).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R dan R^2 sama-sama tak terhitung, Hausdorff, second-countable, separabel, tanpa titik terisolasi, dan lengkap — namun R ≇ R^2 (terlihat lewat penghapusan satu titik!). Latihan: sebutkan invarian mana yang membedakan R dari R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Sierpiński tentang karakterisasi Q secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju penyematan topologis pada Bab 6. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'semua invarian di daftar cocok, jadi X pasti homeomorfik dengan Y'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penyematan topologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperumuskan konsep embedding (penyematan): menaruh salinan homeomorfik X di dalam ruang lebih besar Y.</p>
  <details>
  <summary><h3>A. Definisi formal penyematan (embedding)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan penyematan sebagai homeomorfisme ke bayangannya f(X) ⊆ Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan syarat agar f: X → Y disebut penyematan topologis.</p>
  <h4>Poin bahasan</h4>
  <p>f injektif, f kontinu, dan f: X → f(X) (dengan topologi subruang dari Y) adalah homeomorfisme.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y adalah penyematan (embedding) ⇔ f injektif dan f: X → f(X) homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tiga syarat: (1) injektif, (2) kontinu ke Y, (3) untuk setiap U terbuka di X, ∃ W terbuka di Y sehingga f(U) = f(X) ∩ W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inklusi i: [0, 1] ↪ R dan peta kurva α: R → R^2, α(t) = (t, t^2) adalah penyematan. Latihan: periksa apakah inklusi i: (X, d_diskret) ↪ (X, d_2) untuk X = R merupakan penyematan (tidak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyematan halus (smooth embedding) manifold.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1–2 dengan konstruksi subruang Buku 08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peta kontinu injektif f: X → Y otomatis merupakan penyematan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh penyangkal: peta kontinu injektif yang bukan penyematan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa syarat terbuka relatif pada bayangan f(X) wajib dicek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan f: [0, 1) → R^2, f(t) = (cos 2πt, sin 2πt) kontinu injektif tetapi gagal menjadi penyematan.</p>
  <h4>Poin bahasan</h4>
  <p>Bayangan f([0, 1)) = S^1; f([0, 0,5)) tidak terbuka relatif di S^1 (karena mendekati dari arah 1^-).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontinu + injektif TIDAK cukup ⇒ bukan penyematan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari himpunan terbuka U di X sehingga bayangan f(U) gagal berupa f(X) ∩ W untuk W terbuka di Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: contoh klasik lain adalah 'kurva angka 8' (α: (-π, π) → R^2 yang memetakan ujung mendekati titik tengah (0, 0)) yang gagal menjadi penyematan di titik silang. Latihan: jelaskan mengapa inklusi i: (R, T_{R_ℓ}) → (R, T_R) kontinu injektif tetapi bukan penyematan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas imersi terdiferensialkan.</p>
  <h4>Keterkaitan</h4>
  <p>Versi subruang dari contoh Subbab 1.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua kurva injektif kontinu di R^2 sebagai salinan homeomorfik interval.</p>
  </details>
  <details>
  <summary><h3>C. Inklusi subruang sebagai penyematan kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa inklusi i: A ↪ X selalu merupakan penyematan bila A memakai topologi subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan i: (A, T_A) → (X, T_X) adalah penyematan untuk sembarang A ⊆ X.</p>
  <h4>Poin bahasan</h4>
  <p>Injektif jelas; kontinu dari definisi T_A; bayangan i(U) = U = A ∩ W terbuka relatif di A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>i: (A, T_A) ↪ (X, T_X) selalu penyematan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang syarat U ∈ T_A ⇔ ∃ W ∈ T_X, U = A ∩ W untuk melihat langsung inversnya kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inklusi S^1 ↪ R^2 adalah penyematan jika S^1 memakai topologi subruang Euclid. Latihan: periksa apakah inklusi Q ↪ R merupakan penyematan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyematan tertutup (closed embedding) secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali Buku 08 Bab 2 ke bahasa Buku 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira inklusi i selalu gagal bila A tidak terbuka di X.</p>
  </details>
  <details>
  <summary><h3>D. Penyematan terbuka dan penyematan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua tipe penyematan khusus yang sangat rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penyematan f: X → Y yang bayangannya f(X) terbuka di Y versus tertutup di Y.</p>
  <h4>Poin bahasan</h4>
  <p>Penyematan terbuka: f terbuka; penyematan tertutup: f tertutup; keduanya langsung menjamin sifat penyematan bila f kontinu injektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu + injektif + (terbuka atau tertutup) ⇒ f penyematan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f tertutup, maka untuk F tertutup di X, f(F) tertutup di Y sehingga f(F) = f(X) ∩ f(F) tertutup relatif di f(X).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f: R → R^2, f(x) = (x, 0) adalah penyematan tertutup; f: (0, 1) → R, f(x) = x adalah penyematan terbuka. Latihan: klasifikasikan penyematan Φ(x) = (x, x^2) dari R ke R^2 (terbuka atau tertutup?).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyematan tepat (proper embedding).</p>
  <h4>Keterkaitan</h4>
  <p>Syarat cukup paling praktis untuk Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penyematan selalu memiliki bayangan tertutup di Y (gagal pada (0, 1) ↪ R).</p>
  </details>
  <details>
  <summary><h3>E. Penyematan ruang produk dan kurva di R^n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh penyematan ruang berdimensi rendah ke ruang lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali penyematan S^1 ↪ R^2, S^1 × [0, 1] ↪ R^3, dan T^2 ↪ R^3.</p>
  <h4>Poin bahasan</h4>
  <p>Parameterisasi donat torus di R^3: ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) dengan R > r > 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torus tersemat secara tertutup di R^3 untuk setiap R > r > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat R > r > 0 agar permukaan tidak saling bersinggungan sendiri (injektif!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika R = r pada torus, lingkaran dalam mengkerut menjadi satu titik di asal sehingga peta kehilangan injektivitas dan bukan penyematan (horn torus). Latihan: tuliskan rumus penyematan silinder S^1 × [0, 1] ke R^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyematan pita Möbius atau botol Klein (butuh R^4 untuk botol Klein).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju kriteria umum penyematan Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih R ≤ r pada parameterisasi torus lalu tetap menyebutnya penyematan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kriteria penyematan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan kriteria operasional untuk membuktikan f: X → Y adalah penyematan.</p>
  <details>
  <summary><h3>A. Kriteria prapeta/bayangan basis untuk penyematan</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi uji basis Bab 2.B ke kasus injektif yang tidak surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan f kontinu injektif adalah penyematan ⇔ ∀ U ∈ B_X, ∃ W ∈ T_Y dengan f(U) = f(X) ∩ W.</p>
  <h4>Poin bahasan</h4>
  <p>Uji langsung pada anggota basis tanpa harus menguji seluruh U ∈ T_X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(U) terbuka relatif di f(X) untuk semua U ∈ B_X ⇔ f penyematan (bila f kontinu injektif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih basis B_X yang sederhana; untuk tiap U ∈ B_X bangun W ∈ T_Y secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f: (0, 1) → R^2, f(t) = (t, t^2), bayangan interval basis (a, b) adalah f((0, 1)) ∩ ((a, b) × R), langsung terbuka relatif! Latihan: gunakan kriteria ini pada f(t) = (t, 0) dari R_ℓ ke R^2? (gagal!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat basis lokal umum.</p>
  <h4>Keterkaitan</h4>
  <p>Versi injektif dari Bab 2.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyamakan f(U) dengan W penuh di Y alih-alih irisan f(X) ∩ W.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria penyematan lewat fungsi kiri-invers (retraksi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik elegan: jika ada g: Y → X kontinu sehingga g ∘ f = id_X, maka f pasti penyematan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema kiri-invers: g kontinu dan g ∘ f = id_X ⇒ f penyematan (bila f kontinu).</p>
  <h4>Poin bahasan</h4>
  <p>Otomatis injektif (dari g ∘ f = id_X); invers pada f(X) tepat adalah g|_{f(X)} yang otomatis kontinu!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y dan g: Y → X kontinu dengan g ∘ f = id_X ⇒ f adalah penyematan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan injektif (f(x_1) = f(x_2) ⇒ g(f(x_1)) = g(f(x_2)) ⇒ x_1 = x_2); cek invers pada f(X) adalah g|_{f(X)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk grafik Φ(x) = (x, f(x)), pilih g = π_1: X × Y → X; karena π_1 ∘ Φ = id_X dan keduanya kontinu, Φ langsung terbukti penyematan! Latihan: gunakan kriteria ini untuk membuktikan f(x) = (x, 0) dari R ke R^2 adalah penyematan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi retraksi deformasi (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2.C dan Bab 3.D dalam satu teorema serbaguna. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai syarat kanan-invers f ∘ g = id_Y (itu menjadikan f peta kuotien, bukan penyematan!).</p>
  </details>
  <details>
  <summary><h3>C. Kriteria penyematan ke ruang produk (Teorema Penyematan Diagonal)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gagasan menyematkan X ke ∏ Y_α memakai keluarga pemetaan pemisah titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan syarat agar peta evaluasi e: X → ∏_{α} Y_α, e(x) = (f_α(x)) bersifat penyematan.</p>
  <h4>Poin bahasan</h4>
  <p>Keluarga {f_α} memisahkan titik (injektif) dan memisahkan titik dari himpunan tertutup (terbuka relatif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>e(x) = (f_α(x)) adalah penyematan bila {f_α} memisahkan titik dan memisahkan titik dari tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dua hal: (1) x ≠ y ⇒ ∃ α, f_α(x) ≠ f_α(y); (2) F tertutup, x ∉ F ⇒ ∃ α, f_α(x) ∉ cl(f_α(F)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua proyeksi π_1, π_2 pada R^2 langsung memisahkan titik dan memisahkan titik dari himpunan tertutup di R^2. Latihan: cek apakah satu fungsi f(x) = x^2 saja cukup memisahkan titik di R (tidak, f(-1) = f(1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan penuh Teorema Metrisasi Urysohn (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan teoretis bagi topologi awal di Bab 8–9. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memisahkan titik saja sudah cukup untuk penyematan (gagal pada [0, 1) → S^1!).</p>
  </details>
  <details>
  <summary><h3>D. Kriteria kompak–Hausdorff sebagai ringkasan ke depan</h3></summary>
  <p><strong>Catatan:</strong> Memberi penanda penting mengenai kekuatan syarat kompak pada domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan teorema (untuk dipakai nanti di Rumpun 03) bahwa bijeksi/injeksi kontinu dari kompak ke Hausdorff selalu penyematan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X kompak dan Y Hausdorff, maka tiap himpunan tertutup F ⊆ X dipetakan ke f(F) kompak sehingga tertutup di Y (peta tertutup!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak, Y Hausdorff, f kontinu injektif ⇒ f penyematan tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai fakta ini sebagai peta penanda; bukti rinci kekompakan ditangguhkan ke Rumpun 03.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inilah alasan mengapa f: [0, 1] → R^2 yang injektif dan kontinu selalu aman menjadi penyematan, sedangkan f: [0, 1) → R^2 gagal! Latihan: identifikasi syarat mana yang hilang pada contoh [0, 1) → S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan sifat dasar ruang kompak (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 10 ke Rumpun 03. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan kriteria tertutup otomatis ini pada domain yang tidak kompak seperti R atau (0, 1).</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa membedakan penyematan, peta terbuka, dan kuotien</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat agar ketiga istilah struktural tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan syarat injektif, surjektif, dan sifat peta pada penyematan versus kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Penyematan = injektif kontinu + homeomorfik ke bayangan; Kuotien = surjektif kontinu + T_q = T_Y; Homeomorfisme = keduanya sekaligus!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisme ⇔ (penyematan sekaligus peta kuotien) ⇔ (injektif + surjektif + keduanya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek injektif dan surjektif terlebih dahulu, baru cek syarat keterbukaan/ketertutupan relatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inklusi (0, 1) ↪ R adalah penyematan (bukan kuotien); proyeksi π_1: R^2 → R adalah peta kuotien (bukan penyematan); f(x) = 2x adalah keduanya (homeomorfisme). Latihan: klasifikasikan q: [0, 1] → S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat morfisma kategori lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju topologi induksi pada Bab 8. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu peta dapat gagal keduanya hanya karena tak bijektif (π_1 tak bijektif namun tetap kuotien).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Topologi induksi dari pemetaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menarik mundur (pullback) topologi dari kodomain Y ke domain X memakai f: X → Y.</p>
  <details>
  <summary><h3>A. Definisi topologi terinduksi mundur f^{-1}(T_Y)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan topologi paling kasar di X yang membuat pemetaan f: X → Y kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa T_f = {f^{-1}(V) : V ∈ T_Y} memenuhi ketiga aksioma (T1)–(T3).</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta menjaga ∅, X, gabungan sembarang, dan irisan berhingga secara tepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_f = {f^{-1}(V) : V ∈ T_Y}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji (T1): f^{-1}(∅) = ∅, f^{-1}(Y) = X; (T2): f^{-1}(⋃ V_α) = ⋃ f^{-1}(V_α); (T3): f^{-1}(⋂ V_i) = ⋂ f^{-1}(V_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f: R → R, f(x) = x^2, himpunan terbuka di T_f adalah semua himpunan terbuka simetris terhadap 0 (seperti (-2, 2) atau (-3, -1) ∪ (1, 3)). Latihan: periksa apakah (0, 2) terbuka di T_f untuk f(x) = x^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi induksi dari keluarga banyak peta hingga Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Memperumum topologi subruang (kasus khusus f = inklusi i!). Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil bayangan maju f(U) alih-alih prapeta f^{-1}(V) saat membentuk topologi awal.</p>
  </details>
  <details>
  <summary><h3>B. Topologi subruang sebagai kasus khusus topologi induksi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan Bab 2 Buku 08 ke dalam kerangka topologi induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk inklusi i: A ↪ X, topologi induksi T_i tepat sama dengan T_A.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas i^{-1}(U) = A ∩ U untuk setiap U ∈ T_X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_i = {i^{-1}(U) : U ∈ T_X} = {A ∩ U : U ∈ T_X} = T_A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan f = i ke definisi T_f dan bandingkan dengan definisi subruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua bukti sifat universal subruang langsung mengikuti sifat topologi induksi pada inklusi i. Latihan: tuliskan syarat agar g: Z → A kontinu memakai sifat universal i: A ↪ X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang pewarisan subruang (Buku 08 Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 08 dan Buku 10 dalam satu konsep besar. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira i^{-1}(U) berbeda himpunan dari A ∩ U.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa T_f biasanya tidak Hausdorff bila f tidak injektif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan akibat langsung ketika f(x_1) = f(x_2) dengan x_1 ≠ x_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika f(x_1) = f(x_2) dengan x_1 ≠ x_2, maka T_f bahkan gagal memenuhi T_0.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap himpunan terbuka f^{-1}(V) selalu memuat x_1 dan x_2 secara bersamaan atau tidak memuat keduanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f tidak injektif ⇒ (X, T_f) gagal T_0 (apalagi T_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih x_1 ≠ x_2 dengan f(x_1) = f(x_2); tunjukkan x_1 ∈ f^{-1}(V) ⇔ x_2 ∈ f^{-1}(V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x^2 di R, titik 2 dan -2 tidak dapat dipisahkan oleh himpunan terbuka mana pun di T_f. Latihan: periksa apakah f(x) = |x| menghasilkan T_f yang Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hasil bagi pemisah pseudometrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan hubungan antara injektivitas dan aksioma separasi pada topologi awal. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menarik mundur topologi Hausdorff selalu menghasilkan topologi Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria kontinuitas masuk ke (X, T_f)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sifat universal bagi topologi yang diinduksi satu peta f: X → Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan g: Z → (X, T_f) kontinu ⇔ f ∘ g: Z → Y kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas g^{-1}(f^{-1}(V)) = (f ∘ g)^{-1}(V).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g: Z → (X, T_f) kontinu ⇔ f ∘ g: Z → Y kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan langsung definisi T_f = {f^{-1}(V) : V ∈ T_Y} pada syarat prapeta g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila f(x) = x^2 di R, maka g(t) = -|t| dari R ke (R, T_f) kontinu karena (f ∘ g)(t) = t^2 kontinu! Latihan: periksa kontinuitas fungsi g(t) = t bila t ≥ 0 dan g(t) = -t bila t < 0 ke (R, T_f).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi dari keluarga indeks tak hingga sampai Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju topologi awal umum Bab 9. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek f ∘ g untuk fungsi masuk tetapi lupa domain Z.</p>
  </details>
  <details>
  <summary><h3>E. Topologi ko-induksi (dorong maju) oleh satu peta surjektif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pasangan dual dari T_f: topologi terhalus di Y agar f: X → Y kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan T_f = {f^{-1}(V)} (awal) dengan T^f = {V ⊆ Y : f^{-1}(V) ∈ T_X} (akhir/kuotien).</p>
  <h4>Poin bahasan</h4>
  <p>Arah panah berbalik; kesamaan T^f dengan topologi kuotien Buku 08 Bab 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T^f = {V ⊆ Y : f^{-1}(V) ∈ T_X}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah topologi diletakkan di domain (awal) atau di kodomain (akhir).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = e^{2πix} dari R ke S^1, T^f tepat adalah topologi kuotien S^1. Latihan: tuliskan perbedaan satu kalimat antara T_f dan T^f.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang kembali sifat himpunan jenuh (Buku 08 Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju sintesis topologi awal dan akhir Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan simbol T_f dan T^f pada satu pemetaan f.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Topologi awal dan akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini merampungkan kerangka umum yang menyatukan subruang, produk, kuotien, dan disjoint union.</p>
  <details>
  <summary><h3>A. Topologi awal (initial topology) dari keluarga {f_α: X → Y_α}</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan topologi terkasar pada X yang membuat semua f_α kontinu serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun subbasis S = ⋃_α {f_α^{-1}(V_α) : V_α ∈ T_{Y_α}} bagi topologi awal.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa perlu subbasis (bukan sekadar gabungan koleksi prapeta); irisan berhingga menghasilkan basis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_{awal} = topologi terkecil pada X yang memuat seluruh f_α^{-1}(V_α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis S; ambil irisan berhingga anggota S untuk membentuk basis; ambil gabungan sembarang untuk memperoleh T_{awal}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X = ∏ X_α dan f_α = π_α, topologi awal tepat sama dengan topologi produk Tychonoff! Latihan: identifikasi topologi awal bila keluarga peta hanya terdiri atas inklusi i: A ↪ X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi lemah (weak topology) ruang Banach secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 8.A dan Buku 08 Bab 6–7. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan ⋃_α f_α^{-1}(T_{Y_α}) sudah tertutup terhadap irisan berhingga.</p>
  </details>
  <details>
  <summary><h3>B. Sifat universal topologi awal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan g: Z → (X, T_{awal}) kontinu ⇔ ∀ α, f_α ∘ g kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas sifat universal produk menjadi sifat universal semua topologi awal.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta elemen subbasis g^{-1}(f_α^{-1}(V_α)) = (f_α ∘ g)^{-1}(V_α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g: Z → (X, T_{awal}) kontinu ⇔ ∀ α, f_α ∘ g kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria kontinuitas subbasis (Buku 09) pada S = ⋃_α f_α^{-1}(T_{Y_α}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruang produk tak berhingga R^ω, fungsi komponen π_α ∘ g kontinu langsung menjamin g kontinu tanpa menyentuh kotak berdimensi tak hingga. Latihan: sebutkan dua kasus khusus sifat universal topologi awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas proyektif (inverse limit) umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kesatuan penuh arsitektur topologi umum. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa syarat harus berlaku untuk SEMUA indeks α, bukan hanya satu.</p>
  </details>
  <details>
  <summary><h3>C. Topologi akhir (final topology) dari keluarga {f_α: X_α → Y}</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan topologi terhalus pada Y yang membuat semua f_α: X_α → Y kontinu serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan T_{akhir} = {V ⊆ Y : ∀ α, f_α^{-1}(V) ∈ T_{X_α}} dan memverifikasi (T1)–(T3).</p>
  <h4>Poin bahasan</h4>
  <p>Kasus khusus 1 peta surjektif = kuotien; kasus khusus keluarga inklusi dari ruang disjoin = jumlah disjoin (coproduct).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_{akhir} = {V ⊆ Y : ∀ α, f_α^{-1}(V) ∈ T_{X_α}}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek (T1)–(T3) memakai fakta prapeta memelihara gabungan dan irisan di masing-masing X_α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah disjoin X_1 ⊔ X_2 adalah ruang Y = X_1 ⊔ X_2 dengan V terbuka ⇔ V ∩ X_1 terbuka di X_1 dan V ∩ X_2 terbuka di X_2. Latihan: verifikasi aksioma (T3) pada T_{akhir}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi kolimit umum seperti CW-kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kuotien (Buku 08) dan disjoint union dalam satu definisi. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti syarat 'untuk semua α' menjadi 'ada satu α' dalam definisi T_{akhir}.</p>
  </details>
  <details>
  <summary><h3>D. Sifat universal topologi akhir</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan g: (Y, T_{akhir}) → Z kontinu ⇔ ∀ α, g ∘ f_α kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan kriteria kontinuitas fungsi yang keluar dari ruang disjoint union atau kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas f_α^{-1}(g^{-1}(W)) = (g ∘ f_α)^{-1}(W).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g: (Y, T_{akhir}) → Z kontinu ⇔ ∀ α, g ∘ f_α kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kontinuitas g ∘ f_α pada tiap ruang asal X_α secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada disjoint union X_1 ⊔ X_2, sebuah fungsi g: X_1 ⊔ X_2 → Z kontinu jika dan hanya jika pembatasannya pada X_1 dan pada X_2 masing-masing kontinu! Latihan: bandingkan sifat universal disjoint union dengan Pasting Lemma.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lem tertutup Pasting Lemma secara panjang (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Dual eksak dari Subbab 9.B. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah panah sehingga mencoba menerapkan sifat akhir pada kodomain.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tabel dualitas awal versus akhir</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh arsitektur konstruksi topologi dalam satu tabel simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan arah panah, definisi (terkasar vs terhalus), contoh utama, dan sifat universal.</p>
  <h4>Poin bahasan</h4>
  <p>Awal: keluar dari X, terkasar, subruang/produk; Akhir: masuk ke Y, terhalus, kuotien/disjoint union.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pilar tunggal: T_{awal} (subbasis f_α^{-1}) dan T_{akhir} (irisan syarat f_α^{-1}(V) terbuka).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel dualitas ini untuk langsung memilih alat pembuktian pada setiap konstruksi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap konstruksi dasar di seluruh Buku 08–10 jatuh tepat ke salah satu dari dua pilar ini. Latihan: klasifikasikan topologi lemah f_α: X → R dan topologi CW-kompleks ke dalam awal atau akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kategori adjungsi forgetful functor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju tafsiran kesetaraan bentuk Bab 10. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira produk tak berhingga adalah topologi akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran kesetaraan bentuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara berpikir geometris dan struktural di balik homeomorfisme.</p>
  <details>
  <summary><h3>A. Geometri lentur tanpa sobek atau tempel</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan definisi teknis dengan intuisi 'karet elastis'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan apa yang boleh dilakukan (regang, tekuk, putar) dan apa yang dilarang (sobek, tempel titik berbeda).</p>
  <h4>Poin bahasan</h4>
  <p>Sobek = memutus kekontinuan f; tempel = merusak injektivitas atau kekontinuan f^{-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisme = tidak merobek (f kontinu) + tidak menempel (bijektif &amp; f^{-1} kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membayangkan transformasi benda, periksa apakah ada celah yang terbuka baru (sobek) atau dua titik jauh menyatu (tempel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menekuk sedotan menjadi cangkir (torus) sah karena tak ada sobekan/tempelan baru; menutup kedua ujung sedotan menjadi bola terlarang karena menempelkan lingkaran tepi. Latihan: identifikasi pelanggaran (sobek atau tempel) saat mengubah S^1 menjadi [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat isotopi ambient di R^3.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 1.A dan contoh Bab 3–4. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memelintir pita lalu menempelkan ujungnya tetap berupa homeomorfisme.</p>
  </details>
  <details>
  <summary><h3>B. Cangkir kopi dan donat torus dalam bahasa matematis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa analogi populer 'donat = cangkir' sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan mengapa keberadaan tepat satu lubang pegangan (genus 1) mendasari homeomorfisme T^2 ≅ permukaan cangkir.</p>
  <h4>Poin bahasan</h4>
  <p>Keduanya permukaan tertutup terorientasikan dengan 1 lubang (genus 1); perbedaan ketebalan atau cekungan tidak mengganggu topologi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara topologis, permukaan donat T^2 ≅ permukaan cangkir kopi bertangkai satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sifat global (tanpa batas, satu lubang) bukan bentuk lokal seperti kelengkungan atau sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cekungan wadah cangkir diratakan terus ke atas hingga menjadi datar di samping pegangan, menyisakan satu tabung berlubang tunggal (donat). Latihan: bandingkan mangkuk tanpa pegangan (homeomorfik S^2) dengan cangkir bertangkai satu (T^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Klasifikasi Permukaan Tertutup (Rumpun 07).</p>
  <h4>Keterkaitan</h4>
  <p>Ilustrasi paling terkenal dari kesetaraan bentuk. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mangkuk padat (dengan volume) sama dengan permukaan mangkuk (2D).</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan intuisi visual di ruang abstrak</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahwa homeomorfisme juga berlaku pada Q, R_ℓ, dan ruang fungsi yang tak tergambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa definisi terbuka/prapeta lebih tepercaya daripada gambar mental.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh R versus R_ℓ (sama-sama berupa garis secara himpunan tetapi tak homeomorfik); contoh {0, 1}^ω ≅ Cantor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi formal via T_X dan T_Y berlaku sama kuatnya untuk ruang tak berdimensi atau ruang diskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menghadapi ruang non-geometris, selalu kembali ke uji prapeta dan basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor di [0, 1] tampak penuh 'debu titik', namun secara topologi ia persis sama dengan produk tak hingga {0, 1}^ω. Latihan: sebutkan mengapa intuisi 'regang karet' sulit dipakai untuk membuktikan R ≇ R_ℓ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat total disconnectedness secara penuh (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan antara Bab 3–4 dan Bab 8–9. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak kebenaran teorema topologi abstrak hanya karena sulit divisualisasikan di R^3.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi ruang sebagai tujuan utama topologi</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas mengapa seluruh ruang topologi dikelompokkan modulo homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan arti 'unik sampai homeomorfisme' dalam matematika.</p>
  <h4>Poin bahasan</h4>
  <p>Kelas ekuivalensi [X] modulo ≅; menghemat usaha dengan hanya mempelajari satu wakil paling sederhana (misal S^1 alih-alih elips).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua elips di R^2 berada dalam satu kelas ekuivalensi [S^1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mempelajari sifat topologis suatu ruang rumit, cari dulu ruang sederhana yang homeomorfik dengannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung sifat topologis parabola y = 3x^2 - 7x + 1 cukup dikerjakan pada R karena parabola ≅ R (Subbab 3.D). Latihan: pilih wakil paling sederhana bagi persegi panjang terbuka (2, 7) × (-3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah klasifikasi tak-terputuskan (undecidable) pada 4-manifold.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.B ke gambaran besar cabang Topologi. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'semua interval terbuka sama' berarti semua ukuran panjangnya tidak penting dalam analisis.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan menuju penyempurnaan konsep di Rumpun 03</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa invarian dasar Buku 10 masih membutuhkan kekompakan dan keterhubungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pasangan ruang yang membutuhkan invarian Rumpun 03 (seperti R^2 vs R^2 \ {0} atau T^2 vs S^2).</p>
  <h4>Poin bahasan</h4>
  <p>Batas metode hapus 1 titik: pada S^2 dan T^2, menghapus 1 titik sama-sama menyisakan ruang terhubung!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Membedakan S^2 dari T^2 membutuhkan invarian lanjut (seperti grup pokok π_1 di Rumpun 06).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat dengan jujur pasangan mana yang bisa diselesaikan di Buku 10 dan mana yang butuh alat lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghapus satu titik dari S^2 menyisakan R^2 (terhubung), menghapus satu titik dari T^2 juga menyisakan ruang terhubung; baru memotong sepanjang lingkaran tertentu membedakan keduanya! Latihan: sebutkan satu pasangan ruang yang berhasil dibedakan di Bab 4 hanya dengan hapus 1 titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan π_1(T^2) = Z × Z (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel pasangan ruang Bab 11. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim argumen hapus satu titik mampu memisahkan semua pasangan permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel pasangan ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun tabel acuan terverifikasi pasangan ruang yang homeomorfik dan tak homeomorfik.</p>
  <details>
  <summary><h3>A. Tabel pasangan ruang homeomorfik standar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus homeomorfisme eksplisit bagi pasangan paling sering diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca rumus dan invers untuk ((a, b), (c, d)), ((-1, 1), R), (R, (0, ∞)), (S^1\{N}, R), dan ((-1, 1)^2, R^2).</p>
  <h4>Poin bahasan</h4>
  <p>Linear, tan(πx/2), e^x, proyeksi stereografis, dan produk tan × tan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelima pasangan seluruhnya dilengkapi invers eksplisit kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan nilai titik tengah (misal 0 → 0 atau 0 → 1) untuk memastikan rumus invers konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^1 \ {(0, 1)} ≅ R memakai x/(1 - y) dan inversnya (2t/(t^2 + 1), (t^2 - 1)/(t^2 + 1)). Latihan: cek titik t = 1 pada kedua arah proyeksi stereografis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat rumus homeomorfisme untuk permukaan genus ≥ 1.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat dari Bab 3. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membatasi domain (-1, 1) pada rumus tan(πx/2).</p>
  </details>
  <details>
  <summary><h3>B. Tabel pasangan ruang tak homeomorfik beserta pembedanya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu invarian paling ringkas untuk membantah tiap pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan pembeda cepat bagi (R, Q), (R, R_{diskret}), ([0, 1], (0, 1)), (S^1, [0, 1]), (X, T), dan (R, R_ℓ).</p>
  <h4>Poin bahasan</h4>
  <p>Kardinalitas, titik terisolasi, banyak titik ujung, banyak komponen cabang, dan second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris mencantumkan tepat satu invarian pembeda yang sudah sah di Buku 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pilih invarian paling ringan yang berhasil memisahkan kedua ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (R, R_ℓ) dipisahkan oleh second-countable (ya vs tidak), bukan oleh Hausdorff (keduanya ya!) atau separabel (keduanya ya!). Latihan: pilih invarian teringan untuk memisahkan Z dari Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan invarian homologi atau homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat dari Bab 4 dan Bab 5. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'tidak ada rumus bijeksi' sebagai alasan ketidaksamaan.</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan status invarian topologis vs metrik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dengan tegas sifat yang terpelihara homeomorfisme dari yang tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan 10 sifat ke dalam kolom 'Invarian Topologis' dan 'Bukan Invarian'.</p>
  <h4>Poin bahasan</h4>
  <p>Invarian: |X|, |T_X|, T_0–T_2, second-countable, separabel, titik terisolasi; Bukan: diam, terbatas, lengkap Cauchy, jarak eksak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan uji utama bagi kolom 'Bukan Invarian': R ≅ (-1, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji status suatu sifat P, tanyakan apakah ia berlaku sama pada R dan (-1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sifat 'lengkap Cauchy' gugur langsung oleh R ≅ (-1, 1) sehingga masuk kolom 'Bukan Invarian'. Latihan: tempatkan 'berdiameter 1' dan 'Hausdorff' ke kolom yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat uniform completeness (ruang seragam).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama dari Bab 5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan keterbatasan atau kelengkapan ke kolom invarian topologis.</p>
  </details>
  <details>
  <summary><h3>D. Tabel perbandingan penyematan, kuotien, dan homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan syarat definisi, arah panah, dan contoh representatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan i: (0, 1) ↪ R, π_1: R^2 → R, q: [0, 1] → S^1, dan f(x) = e^x: R → (0, ∞).</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: injektif, surjektif, kontinu, sifat terbuka/tertutup relatif, tipe peta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisme = penyematan sekaligus kuotien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek empat kotak (injektif, surjektif, kontinu, invers/prapeta) untuk mengklasifikasikan peta apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f: [0, 1) → S^1 kontinu dan bijektif, tetapi gagal menjadi penyematan maupun peta kuotien sehingga gagal menjadi homeomorfisme. Latihan: lengkapi baris klasifikasi bagi proyeksi stereografis p: S^1 \ {N} → R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peta covering lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat dari Bab 6–7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap bijeksi kontinu otomatis menjadi penyematan.</p>
  </details>
  <details>
  <summary><h3>E. Tabel ringkas konstruksi topologi awal dan akhir</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh empat konstruksi utama (subruang, produk, kuotien, disjoint union).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan tiap konstruksi ke arah panah, sifat optimal (terkasar/terhalus), dan kriteria kontinuitasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang &amp; produk (awal, terkasar); kuotien &amp; disjoint union (akhir, terhalus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria masuk (awal): ∀ α, f_α ∘ g kontinu; Kriteria keluar (akhir): ∀ α, g ∘ f_α kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah panah uji menuju ruang baru (pilih awal) atau meninggalkan ruang baru (pilih akhir).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menguji kurva g: R → S^1 × R, panahnya menuju produk (topologi awal) sehingga cukup cek dua komponennya. Latihan: tentukan tipe awal/akhir untuk menguji peta keluar dari disjoint union [0, 1] ⊔ [2, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit kategori tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju diagnosis kesalahan Bab 12. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan kriteria keluar pada produk atau kriteria masuk pada kuotien.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum homeomorfisma</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan kekeliruan teknis yang paling sering muncul pada pembuktian homeomorfisme.</p>
  <details>
  <summary><h3>A. Lupa memeriksa kekontinuan invers f^{-1}</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah kaprah terklasik di topologi: menganggap bijeksi kontinu = homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi bukti pincang yang hanya memeriksa injektif, surjektif, dan f kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh penyangkal f: [0, 1) → S^1 dan id: (R, d_diskret) → (R, d_2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa f^{-1} kontinu (atau f terbuka/tertutup), bukti belum selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sediakan blok verifikasi ke-4 khusus bagi kekontinuan f^{-1} (atau keterbukaan/ketertutupan f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: id: (R, d_diskret) → (R, d_2) jelas bijektif dan kontinu, tetapi id^{-1} gagal kontinu karena {0} terbuka di domain namun bukan di kodomain. Latihan: periksa klaim bahwa f: [0, 2π) → S^1, f(t) = (cos t, sin t) adalah homeomorfisme.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus khusus domain kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena f bijektif dan kontinu, maka f homeomorfisme'.</p>
  </details>
  <details>
  <summary><h3>B. Menyimpulkan X ≇ Y hanya karena satu peta tertentu gagal</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan logis antara 'f gagal homeomorfisme' dan 'tidak ada satu pun homeomorfisme'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki argumen salah 'karena f(x) = x^2 gagal injektif, maka R ≇ R'.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan kuantifier ∃ (untuk X ≅ Y) versus ¬∃ = ∀ (untuk X ≇ Y).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ≇ Y menuntut bukti bahwa SEMUA bijeksi gagal (biasanya lewat invarian topologis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali melihat bukti X ≇ Y yang menyebut satu rumus f khusus, tandai sebagai cacat logika dan ganti dengan invarian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: g(t) = (t, 0) bukan homeomorfisme dari [0, 1] ke [0, 2] (tak surjektif), namun itu tak menghalangi [0, 1] ≅ [0, 2] lewat h(t) = 2t. Latihan: perbaiki bukti klaim palsu 'R ≇ (0, ∞) karena e^x hanya positif'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pembuktian non-konstruktif lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.E. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kegagalan satu kandidat rumus membuktikan ketidaksamaan dua ruang.</p>
  </details>
  <details>
  <summary><h3>C. Mengira penyematan adalah sembarang peta injektif kontinu</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penghilangan syarat topologi subruang pada bayangan f(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi klaim bahwa f: [0, 1) → R^2, f(t) = (cos 2πt, sin 2πt) adalah penyematan.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan f(U) terbuka relatif di f(X) untuk setiap U ∈ T_X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Injektif + kontinu ≠ penyematan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung bayangan satu himpunan terbuka yang mengandung titik ujung atau titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva [0, 1) → R^2 di atas, bayangan [0, 0,5) bukan irisan S^1 dengan himpunan terbuka mana pun di R^2. Latihan: periksa apakah i: (R, T_{R_ℓ}) → (R, T_R) adalah penyematan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas imersi halus.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 6.A–6.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat terbuka relatif pada bayangan f(X).</p>
  </details>
  <details>
  <summary><h3>D. Menukar topologi awal (pullback) dengan bayangan maju</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas bahwa topologi awal dari f: X → Y memakai f^{-1}(V), bukan f(U).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan membentuk 'topologi' memakai keluarga f(U).</p>
  <h4>Poin bahasan</h4>
  <p>Bayangan maju f(U) tidak selalu memelihara irisan berhingga (f(U_1 ∩ U_2) ⊆ f(U_1) ∩ f(U_2), bisa ketat!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_f = {f^{-1}(V) : V ∈ T_Y}, bukan {f(U) : U ∈ T_X}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta aljabar himpunan: prapeta selalu memelihara irisan, gabungan, dan komplemen secara eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x^2, untuk U_1 = (-2, -1) dan U_2 = (1, 2) berlaku f(U_1 ∩ U_2) = f(∅) = ∅, padahal f(U_1) ∩ f(U_2) = (1, 4) ≠ ∅! Latihan: verifikasi f^{-1}(V_1 ∩ V_2) = f^{-1}(V_1) ∩ f^{-1}(V_2) pada contoh sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peta kuotien terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8.A dan Bab 9.A. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis f(U_1 ∩ U_2) = f(U_1) ∩ f(U_2) untuk fungsi tak injektif.</p>
  </details>
  <details>
  <summary><h3>E. Lupa menghapus titik yang tepat saat memakai argumen cut point</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian dalam membandingkan komponen X \ {x}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki argumen gagal yang membandingkan titik ujung dengan titik interior secara keliru.</p>
  <h4>Poin bahasan</h4>
  <p>Harus membandingkan sifat global: banyak titik yang TIDAK memutus ruang (misal 0 vs 1 vs 2), bukan sekadar memilih satu titik acak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membedakan X dan Y, tunjukkan ∃ x ∈ X yang derajat/status pemutusannya tidak dimiliki oleh y ∈ Y mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji seluruh kasus titik y ∈ Y (interior dan ujung) saat membantah keberadaan f(x) = y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membuktikan S^1 ≇ [0, 1], pilih x = 1/2 ∈ [0, 1] (yang memutus [0, 1] menjadi 2 bagian), lalu buktikan TIDAK ADA satu pun titik p ∈ S^1 yang memutus S^1. Latihan: tuliskan bukti serupa untuk membedakan huruf T dari huruf X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komponen lintasan secara umum (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju latihan Bab 13–14. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik ujung 0 ∈ [0, 1] (yang tak memutus [0, 1]) sehingga gagal mendapat kontradiksi dengan S^1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan uji homeomorfisma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan bertahap untuk membuktikan X ≅ Y dan membantah X ≇ Y.</p>
  <details>
  <summary><h3>A. Latihan membuktikan kesetaraan interval dan sinar</h3></summary>
  <p><strong>Catatan:</strong> Membangun rumus homeomorfisme eksplisit antara (a, b), (0, ∞), dan R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan (0, 1) ≅ (2, 7), (0, 1) ≅ (0, ∞), dan [0, 1) ≅ [0, ∞).</p>
  <h4>Poin bahasan</h4>
  <p>Peta linear, f(x) = x/(1 - x), dan komposisi fungsi kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(x) = x/(1 - x) memetakan [0, 1) secara homeomorfik ke [0, ∞) dengan invers g(y) = y/(1 + y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus f dan invers g; verifikasi kedua domain/kodomain cocok; uji g(f(x)) = x dan f(g(y)) = y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(0) = 0, f(0,5) = 1, dan lim_{x→1^-} f(x) = ∞; invers g(1) = 0,5. Latihan: buktikan (0, 1) ≅ (0, ∞) menggunakan rumus yang sama (dan jelaskan mengapa (a, b) ≅ [0, 1) gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interval tertutup penuh [a, b] ke [c, d] selain secara linear.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.C dan Bab 3.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan tanda + dan - pada penyebut invers y/(1 + y).</p>
  </details>
  <details>
  <summary><h3>B. Latihan uji homeomorfisme memakai kriteria basis</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan korespondensi anggota basis pada ruang diskret dan R_ℓ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan translasi T_c(x) = x + c dan penskalaan S_k(x) = kx (k > 0) adalah homeomorfisme pada R_ℓ.</p>
  <h4>Poin bahasan</h4>
  <p>Menguji apakah k < 0 tetap menjadi homeomorfisme pada R_ℓ (gagal! Mengubah [a, b) menjadi (kb, ka]!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R_ℓ: T_c([a, b)) = [a + c, b + c) ∈ B_{R_ℓ}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bayangan basis [a, b) dan prapeta basis [a, b) di bawah fungsi yang diuji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk k = -1 pada R_ℓ, f(x) = -x memetakan [0, 1) menjadi (-1, 0], yang tidak terbuka di R_ℓ! Latihan: buktikan f(x) = 3x + 2 adalah homeomorfisme dari R_ℓ ke R_ℓ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas garis Sorgenfrey dengan topologi batas atas R_u secara panjang (faktanya R_ℓ ≅ R_u via f(x) = -x!).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(x) = -x adalah homeomorfisme dari R_ℓ ke dirinya sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Latihan membantah homeomorfisme memakai invarian dasar</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilihan invarian tercepat pada 4 pasangan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Z ≇ Q, [0, 1] ≇ [0, 1), S^1 ≇ (0, 1), dan R ≇ R_ℓ.</p>
  <h4>Poin bahasan</h4>
  <p>Titik terisolasi, banyak titik tak-memutus (cut point), dan second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bukti wajib menyebut invarian spesifik dan hasil ujinya pada kedua ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua baris tegas: sifat P berlaku di X, sifat P gagal di Y ⇒ X ≇ Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Z setiap titik x terisolasi ({x} = Z ∩ (x - 1/2, x + 1/2) terbuka), sedangkan di Q tak ada satu pun titik terisolasi ⇒ Z ≇ Q. Latihan: tuliskan bukti dua baris lengkap untuk memisahkan [0, 1] dari [0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai kekompakan sebagai invarian (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 4 dan Bab 5. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan dua invarian berbeda tanpa membuktikan salah satu gagal.</p>
  </details>
  <details>
  <summary><h3>D. Latihan homeomorfisme pada ruang hingga 2 dan 3 titik</h3></summary>
  <p><strong>Catatan:</strong> Melatih verifikasi bijeksi dan distribusi ukuran |T_X| secara lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan dua topologi 3 titik apakah saling homeomorfik.</p>
  <h4>Poin bahasan</h4>
  <p>Uji |T_X| dan banyak terbuka berukuran 1, 2, 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: T_1 = {∅, {a}, {b, c}, X} vs T_2 = {∅, {c}, {a, b}, X} (homeomorfik via swap a ↔ c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan pemetaan bijeksi σ yang menukar peran titik istimewa; cek σ(U) ∈ T_2 untuk semua U ∈ T_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena a di T_1 adalah satu-satunya titik di himpunan terbuka ukuran 1 dan c di T_2 adalah padanannya, pilih σ(a) = c, σ(b) = b, σ(c) = a. Latihan: uji apakah {∅, {a}, {a, b}, X} homeomorfik dengan {∅, {b}, {b, c}, X}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendata seluruh 29 topologi pada 3 titik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.F. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji semua 6 permutasi secara acak tanpa melihat ukuran himpunan terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Latihan proyeksi stereografis S^1 \ {N} → R</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi perhitungan langsung titik-titik pada S^1 dan garis riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pasangan p(x, y) dan p^{-1}(t) pada beberapa titik uji istimewa.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus p(x, y) = x/(1 - y) dan p^{-1}(t) = (2t/(t^2 + 1), (t^2 - 1)/(t^2 + 1)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Belahan bawah y < 0 dipetakan ke (-1, 1); belahan atas y > 0 dipetakan ke |t| > 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan titik ke kedua rumus dan periksa x^2 + y^2 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (-1, 0) dipetakan ke t = -1; titik (3/5, 4/5) dipetakan ke t = (3/5)/(1/5) = 3. Latihan: hitung p^{-1}(3) dan verifikasi hasilnya adalah (3/5, 4/5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke S^2 \ {N} → R^2 secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 3.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada koordinat kedua (1 - t^2) alih-alih (t^2 - 1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan penyematan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pengujian penyematan, fungsi kiri-invers, serta perhitungan topologi awal dan akhir.</p>
  <details>
  <summary><h3>A. Latihan menguji penyematan lewat fungsi kiri-invers</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan kriteria g ∘ f = id_X yang sangat efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa f(t) = (t, t^3) dan g(x) = (x, sin x) dari R ke R^2 adalah penyematan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan kiri-invers π_1(x, y) = x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1 ∘ f = id_R dan π_1 ∘ g = id_R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi f kontinu, pilih g = π_1 kontinu, tunjukkan g(f(t)) = t, simpulkan f penyematan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(t) = (t, t^3), π_1(t, t^3) = t dan kedua peta kontinu ⇒ f penyematan langsung terbukti! Latihan: gunakan kriteria kiri-invers untuk membuktikan h(x) = (x, 0, e^x) dari R ke R^3 adalah penyematan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas retraksi deformasi homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 7.B. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kontinuitas f atau g saat memakai teorema kiri-invers.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menolak penyematan palsu</h3></summary>
  <p><strong>Catatan:</strong> Menajamkan kepekaan terhadap peta kontinu injektif yang gagal menjadi penyematan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa i: (R, T_{R_ℓ}) → (R, T_R) dan f: [0, 1) → S^1 bukan penyematan.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbukaan relatif bayangan f(U) gagal di suatu titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada i: (R, T_{R_ℓ}) → (R, T_R), i([0, 1)) = [0, 1) tidak terbuka di R (padahal bayangan i(R) = R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu himpunan terbuka U di domain sehingga bayangannya gagal berbentuk f(X) ∩ W untuk W terbuka di kodomain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena i(R) = R, syarat terbuka relatif di i(R) sama persis dengan terbuka di R; karena [0, 1) tidak terbuka di R, i bukan penyematan! Latihan: uji apakah j: (R, d_2) → (R, d_diskret) gagal di syarat kontinuitas (ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contoh angka 8 secara analitik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 6.B dan Bab 12.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira injektif kontinu selalu aman menjadi penyematan pada domain tak kompak.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menentukan himpunan terbuka pada topologi awal T_f</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan penarikan mundur f^{-1}(V) untuk fungsi kuadrat dan fungsi tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeskripsikan secara lengkap T_f bagi f(x) = x^2 dan f(x) = |x| pada R.</p>
  <h4>Poin bahasan</h4>
  <p>Semua himpunan terbuka simetris terhadap titik 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) = |x|: f^{-1}((a, b)) = (-b, -a) ∪ (a, b) bila a ≥ 0, dan (-b, b) bila a < 0 < b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f^{-1}(V) untuk seluruh interval terbuka V di kodomain R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = |x|, prapeta (-1, 2) adalah (-2, 2), dan prapeta (1, 3) adalah (-3, -1) ∪ (1, 3). Latihan: uji apakah T_f untuk f(x) = x^2 sama persis dengan T_f untuk f(x) = |x| pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi dari ruang fungsi tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 8.A dan Bab 8.C. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan kasus a < 0 dan a ≥ 0 saat menghitung prapeta interval (a, b).</p>
  </details>
  <details>
  <summary><h3>D. Latihan menguji kontinuitas ke dalam (X, T_{awal})</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat universal topologi awal pada dua fungsi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah g: Z → (X, T_{awal}) kontinu dengan hanya mengecek f_α ∘ g.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk X = R dengan keluarga {f_1(x) = x^2, f_2(x) = sin x}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g: R → (R, T_{awal}) kontinu ⇔ (g(t))^2 dan sin(g(t)) keduanya kontinu di R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Subbab 9.B: evaluasi komposisi dengan tiap anggota keluarga {f_α}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk g(t) = t jika t ≥ 0 dan g(t) = -t jika t < 0, maka g^2(t) = t^2 (kontinu) dan sin(g(t)) = |sin t| (kontinu) ⇒ g kontinu ke T_{awal}! Latihan: uji fungsi g(t) = 1 untuk t ≥ 0 dan -1 untuk t < 0 terhadap keluarga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi lemah f_α ∈ X*.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 9.B. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji g tanpa mengecek seluruh peta f_α dalam keluarga.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji kontinuitas keluar dari disjoint union</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan sifat universal topologi akhir pada X_1 ⊔ X_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan fungsi g: [0, 1] ⊔ [2, 3] → R kontinu jika didefinisikan oleh dua rumus kontinu terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi akhir X_1 ⊔ X_2 memisahkan kedua komponen sehingga tak perlu memeriksa titik batas sambungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g(x) = x^2 pada [0, 1] dan g(x) = 10 pada [2, 3] kontinu pada [0, 1] ⊔ [2, 3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Subbab 9.D: uji kontinuitas g|_{[0, 1]} dan g|_{[2, 3]} secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena tidak ada titik yang saling berdekatan antara [0, 1] dan [2, 3] di ruang disjoint union, lompatan nilai dari 1 ke 10 tidak merusak kontinuitas! Latihan: bandingkan status kontinuitas rumus sama bila domainnya adalah R (gagal di batas) versus [0, 1] ∪ [2, 3] ⊂ R (tetap kontinu!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema Pasting Lemma penuh (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 9.C–9.D. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari syarat penyambungan nilai f(1) = f(2) padahal kedua interval saling lepas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita bentuk yang sama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep homeomorfisme dan invarian ke dalam permainan bentuk huruf, simpul kabel, dan peta jaringan.</p>
  <details>
  <summary><h3>A. Mengelompokkan huruf kapital menurut kelas homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan argumen titik cabang dan lubang pada bentuk huruf alfabet sederhana (sebagai graf 1D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan huruf {C, I, L, M, N, O, P, T, X, Y} ke dalam kelas-kelas homeomorfik.</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa lubang &amp; tanpa cabang: C, I, L, M, N (≅ [0, 1]); 1 cabang derajat 3: T, Y; 1 cabang derajat 4: X; 1 lubang tertutup: O; 1 lubang + 1 ekor: P.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat 5 kelas homeomorfisme berbeda pada himpunan 10 huruf tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (1) apakah ada loop tertutup (lubang), (2) jumlah titik cabang dan derajat tiap cabang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walau M dan C terlihat amat berbeda secara tipografi, keduanya tak bercabang dan tak berlubang sehingga sama-sama homeomorfik dengan [0, 1]. Latihan: tempatkan huruf A, B, D, E, dan Q ke kelas yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan ketebalan font huruf (semua dianggap kurva 1D ideal).</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan Bab 4.D dalam teka-teki klasifikasi visual. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan L dari I karena adanya sudut siku-siku 90°.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa apakah dua peta rute kereta api sama secara topologi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan makna praktis kesetaraan bentuk pada diagram transit (gaya peta bawah tanah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa peta skematik metro tetap sah secara topologi meski jarak dan sudut rel diubah.</p>
  <h4>Poin bahasan</h4>
  <p>Stasiun = titik cabang; jalur antar stasiun = lengkungan homeomorfik [0, 1]; konektivitas/lubang rute terjaga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta geografis dan peta skematik transit saling homeomorfik sebagai ruang graf 1D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah stasiun transit (derajat ≥ 3) dan siklus tertutup antar kedua peta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah lengkungan jalur melingkar menjadi segi delapan tetap mempertahankan semua titik transit dan siklus tertutupnya. Latihan: tentukan apakah jalur bercabang Y dapat digambar ulang menjadi bentuk T tanpa memutus koneksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi waktu tempuh atau bobot jarak (Cabang Teori Graf/Riset Operasi).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 10.D dengan desain informasi modern. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketepatan skala kilometer wajib dipertahankan agar peta tetap 'sama secara topologi'.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa gelanggang karet yang diikat tidak bisa dibuka dengan regangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan halus antara homeomorfisme intrinsik dan kesetaraan posisi di R^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan homeomorfisme (S^1 ≅ simpul trefoil secara intrinsik!) dari isotopi ambient di R^3.</p>
  <h4>Poin bahasan</h4>
  <p>Secara intrinsik, simpul trefoil tetap homeomorfik dengan lingkaran S^1; yang mencegahnya 'lepas' adalah ruang sekitarnya R^3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul trefoil ≅ S^1 sebagai ruang topologi abstrak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sifat 'tersimpul' dimiliki oleh kurva itu sendiri atau oleh penyematannya f: S^1 ↪ R^3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seekor semut yang berjalan di atas simpul trefoil hanya merasakan ruang 1D melingkar yang identik dengan S^1. Latihan: jelaskan mengapa dua penyematan S^1 ↪ R^3 dapat berbeda secara isotopi meski bayangannya homeomorfik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invarian simpul (polinomial Jones/Alexander).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 (penyematan) dengan miskonsepsi populer. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan simpul trefoil tidak homeomorfik dengan lingkaran S^1.</p>
  </details>
  <details>
  <summary><h3>D. Menguji klaim 'persegi tidak mungkin sama dengan lingkaran'</h3></summary>
  <p><strong>Catatan:</strong> Melatih penjelasan ramah dan akurat untuk membantah keraguan intuisi berbasis sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan melalui proyeksi radial bahwa tepi persegi S_∞(0, 1) homeomorfik dengan lingkaran S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus peta radial p ↦ p / ∥p∥_2 dari S_∞ ke S^1 dan inversnya p ↦ p / ∥p∥_∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_∞(0, 1) ≅ S^1 melalui normalisasi norma radial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kedua rumus saling invers dan kontinu karena penyebut tak pernah nol pada sfera.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik sudut (1, 1) pada persegi dipetakan ke (1/√2, 1/√2) pada S^1; titik tengah sisi (1, 0) tetap di (1, 0). Latihan: hitung bayangan titik (1, 0,5) pada tepi persegi di bawah peta radial tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat tak terdiferensialkan peta di sudut persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.C untuk versi batas (1D). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberadaan 4 titik sudut mencegah homeomorfisme karena sudut tak bisa dihaluskan tanpa sobek.</p>
  </details>
  <details>
  <summary><h3>E. Merancang soal cerita invarian dan penyematan sendiri</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pembaca merancang masalah klasifikasi bentuk beserta kunci buktinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun satu soal klasifikasi 4 objek geometris 1D memakai argumen lubang dan titik cabang.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria soal: objek jelas 1D, ada minimal 1 pasangan homeomorfik dan 1 pasangan tak homeomorfik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rubrik wajib: menyebutkan invarian pembeda bagi pasangan ≇ dan peta regangan bagi pasangan ≅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih empat objek; hitung derajat titik cabang dan ada/tidaknya loop; tulis kunci jawabannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan huruf C, I, X, dan O. Latihan: rancang soal serupa menggunakan angka 0, 1, 6, dan 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun standar penilaian kurikulum sekolah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju taksiran kesetaraan bentuk Bab 16. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan objek tanpa menyepakati apakah ia kurva 1D atau bangun 2D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir kesetaraan bentuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyaringan cepat terhadap dugaan X ≅ Y sebelum memulai konstruksi peta eksplisit.</p>
  <details>
  <summary><h3>A. Hierarki 4 langkah uji cepat sebelum membangun homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pemeriksaan dari biaya paling murah hingga termahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan 4 filter berurutan: (1) kardinalitas, (2) titik terisolasi/keterhitungan, (3) cut point/cabang, (4) bangun peta.</p>
  <h4>Poin bahasan</h4>
  <p>Hemat waktu dengan menggugurkan pasangan tak mungkin dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter 1 (|X| = |Y|) → Filter 2 (terisolasi, basis terhitung) → Filter 3 (cut point/loop) → Konstruksi f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berhenti segera pada filter pertama yang gagal dan tulis kesimpulan X ≇ Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan (Q, R) langsung berhenti di Filter 1 (terhitung vs tak terhitung); pasangan (Z, Q) berhenti di Filter 2 (titik terisolasi). Latihan: tentukan di filter mana pasangan (R, R_ℓ) dan (T, X) langsung berhenti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma isomorfisme graf komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis praktis dari Bab 2–5. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari rumus f eksplisit untuk pasangan ruang yang sebenarnya berbeda kardinalitas.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir peluang kegagalan penyematan pada domain tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Mengenali titik rawan (ujung terbuka, mendekati titik sendiri) di mana invers bisa gagal kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi lokasi kegagalan penyematan pada kurva seperti [0, 1) → S^1 atau angka 8.</p>
  <h4>Poin bahasan</h4>
  <p>Titik ujung terbuka t → 1^- menumpuk kembali ke f(0); syarat aman: domain kompak + kodomain Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya utama penyematan tak kompak: lim f(t_n) = f(t_0) padahal t_n ↛ t_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas ujung domain terbuka sebelum yakin bahwa peta injektif kontinu adalah penyematan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva t ↦ (t, sin(1/t)) untuk t ∈ (0, 1) ditambah segmen tutup, ujung t → 0^+ berosilasi tanpa batas dan tidak konvergen ke satu titik. Latihan: periksa ujung t → 1^- pada f(t) = (cos 2πt, sin 2πt) untuk t ∈ [0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kurva topologist's sine curve (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 6.B dan Bab 7.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa perilaku di tengah domain (0, 1) tanpa mengecek limit di ujung.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir kapan dua topologi induksi sama</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kapan mengganti keluarga peta {f_α} tetap menghasilkan topologi awal yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keluarga {f(x) = x} vs {f(x) = 2x + 1} vs {f(x) = x^2} pada R.</p>
  <h4>Poin bahasan</h4>
  <p>Mengganti f dengan komposisi homeomorfisme h ∘ f tidak mengubah T_f.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika h: Y → Z homeomorfisme, maka T_{h ∘ f} = T_f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah tiap peta baru hanyalah versi teregang/tergeser dari peta lama (injektif kontinu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R, f(x) = x dan g(x) = x^3 sama-sama menghasilkan topologi biasa T_R karena h(x) = x^3 homeomorfisme; berbeda dengan f(x) = x^2 yang melipat dua titik. Latihan: tentukan apakah f(x) = e^x menginduksi topologi biasa T_R pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generator minimal keluarga pemisah titik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8.A dan Bab 9.A. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peta naik kontinu tanpa memeriksa surjektivitas/injektivitas pada R.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir jumlah kelas homeomorfisme pada 2 dan 3 titik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pertumbuhan cepat kelas kesetaraan ruang hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan 3 kelas homeomorfisme pada 2 titik (indiskret, Sierpiński, diskret) dan 9 kelas pada 3 titik.</p>
  <h4>Poin bahasan</h4>
  <p>Dari 4 topologi berlabel pada 2 titik hanya ada 3 kelas homeomorfisme (dua Sierpiński saling homeomorfik!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n = 2: 4 topologi berlabel → 3 kelas homeomorfisme; n = 3: 29 topologi berlabel → 9 kelas homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan topologi berlabel yang dapat saling diubah melalui permutasi nama titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 2, {∅, {0}, {0, 1}} dan {∅, {1}, {0, 1}} menyatu menjadi satu kelas tunggal (ruang Sierpiński). Latihan: daftarkan ketiga kelas homeomorfisme pada 2 titik beserta jumlah himpunan terbukanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung seluruh 9 kelas pada 3 titik satu per satu (milik Buku 06 Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Subbab 2.F ke Buku 06. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah topologi berlabel (4) dengan jumlah kelas homeomorfisme (3) pada 2 titik.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga disiplin saat menyusun hipotesis kesetaraan bentuk</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kebiasaan menulis alasan kuat sebelum mengambil kesimpulan X ≅ Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan dugaan visual ('tampaknya bisa diregang') dari bukti homeomorfisme ('ini peta f dan bukti inversnya').</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kebiasaan baku: sebut topologi ruang secara jelas, cek dua arah f dan f^{-1}, gunakan invarian hanya untuk menolak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan visual ≠ bukti; bukti sah = peta eksplisit atau teorema klasifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup setiap jawaban kesetaraan dengan verifikasi keempat syarat definisi Subbab 1.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim 'pita Möbius dan silinder sama karena keduanya dari persegi [0, 1]^2' langsung terbantahkan lewat jumlah lingkaran tepi (1 vs 2). Latihan: tulis satu kalimat alasan mengapa 'sama-sama dibuat dari persegi' bukan bukti homeomorfisme.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode klasifikasi topologi aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju sintesis teoretis Bab 17. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima bukti yang melompati verifikasi injektif atau kontinuitas invers.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Homeomorfisma dan klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan homeomorfisme, penyematan, dan topologi induksi sebagai puncak Rumpun 02.</p>
  <details>
  <summary><h3>A. Arsitektur Rumpun 02: dari aksioma hingga klasifikasi bentuk</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan perjalanan Buku 06 sampai Buku 10 dalam satu peta konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterkaitan logis: definisi (06) → contoh (07) → konstruksi (08) → kontinu (09) → homeomorfisme (10).</p>
  <h4>Poin bahasan</h4>
  <p>Posisi tiap buku dan peran tunggalnya dalam bangunan topologi umum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisme adalah isomorfisme pada kategori ruang topologi (Top).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana setiap konsep Buku 06–09 dipakai ulang dalam definisi homeomorfisme Buku 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi kontinu (Buku 09) pada ruang konstruksi (Buku 08) bertemu di sifat universal topologi awal-akhir (Buku 10 Bab 9). Latihan: sebutkan satu konsep dari Buku 06, 07, 08, dan 09 yang paling sering muncul di Buku 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kategori lanjut (functor, natural transformation).</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis menyeluruh Rumpun 02. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari kelima buku secara terpisah tanpa melihat kaitannya dengan kategori Top.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan invarian dasar dan alasan lahirnya Rumpun 03</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas mengapa kita butuh kekompakan dan keterhubungan sebagai langkah berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan masalah yang tak selesai hanya dengan T_2 dan second-countable (seperti membuktikan [0, 1] ≇ R).</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa Rumpun 03 (Keterhubungan dan Kekompakan) memberikan bukti paling tajam untuk [0, 1] ≇ R dan teorema invers kompak-Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumpun 03 = mesin utama invarian global (terhubung, terhubung lintasan, kompak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan kembali argumen intuitif 'hapus satu titik' di Bab 4.B dengan kebutuhan definisi formal keterhubungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Bab 4.B kita masih meminjam fakta intuitif bahwa (0, 1) terhubung dan (0, 1) \ {1/2} terputus; di Rumpun 03 Buku 11 fakta itu akan dibuktikan secara ketat! Latihan: identifikasi sifat global apa yang memisahkan [0, 1] dari R tanpa menghapus titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendefinisikan secara formal kekompakan atau keterhubungan di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Rumpun 02 ke Rumpun 03 (Buku 11). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan seluruh teorema kekompakan di dalam Buku 10.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa penyematan mengilhami definisi manifold topologis</h3></summary>
  <p><strong>Catatan:</strong> Memberi pandangan ke depan ke Rumpun 08 (Manifold).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat gagasan 'ruang yang secara lokal homeomorfik dengan R^n'.</p>
  <h4>Poin bahasan</h4>
  <p>Homeomorfisme lokal (chart/peta koordinat) pada S^1 dan S^2; peran Hausdorff dan second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manifold-n adalah ruang Hausdorff, second-countable, dan setiap titik punya persekitaran terbuka homeomorfik dengan R^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap titik p ∈ S^1 mempunyai busur terbuka yang homeomorfik dengan (-1, 1) ≅ R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^1 bukan homeomorfik dengan R secara global, tetapi setiap busur terbuka di S^1 homeomorfik dengan R (1-manifold!). Latihan: sebutkan mengapa huruf T bukan 1-manifold (di titik cabang tak ada persekitaran yang homeomorfik dengan R!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas atlas diferensiabel atau struktur Riemannian (Rumpun 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.B dan Bab 4.D dengan konsep manifold. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira manifold harus homeomorfik dengan R^n secara global.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas topologi awal-akhir dalam cabang matematika lain</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan luasnya pemakaian topologi awal dan akhir di luar topologi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan contoh di Analisis Fungsional (topologi lemah) dan Geometri (ruang kuotien/CW).</p>
  <h4>Poin bahasan</h4>
  <p>Topologi lemah = topologi awal dari semua fungsional linier kontinu; CW-kompleks = topologi akhir dari penempelan sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat universal awal-akhir tetap berlaku persis sama di seluruh cabang analisis dan geometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali arah panah peta definisi untuk langsung mengetahui apakah struktur tersebut awal atau akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konsep 'menempelkan cakram D^2 ke lingkaran S^1' adalah topologi akhir yang langsung mewarisi sifat universal Bab 9.D. Latihan: klasifikasikan topologi produk tak hingga R^ω sebagai awal atau akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori ruang vektor topologis secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya tahan konsep Bab 9. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat universal awal-akhir hanya hiasan teori yang tak terpakai lagi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi transisi Rumpun 02 → Rumpun 03</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca siap memasuki Buku 11 (Keterhubungan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan 4 pertanyaan uji kesiapan sebelum meninggalkan Rumpun 02.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: definisi homeomorfisme, beda penyematan vs injektif kontinu, contoh invarian bukan topologis, serta dualitas awal vs akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet selesai: Rumpun 02 tuntas (Buku 06–10) → Rumpun 03 dimulai (Buku 11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan keempat uji secara tertulis singkat tanpa membuka kembali definisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila keempat uji dapat dijawab presisi, pembaca sudah siap mempelajari pembuktian formal keterhubungan dan kekompakan di Buku 11–14. Latihan: tulis satu paragraf ringkasan peran homeomorfisme dalam cabang Topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat daftar bab Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju kajian kasus penutup Bab 18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke Rumpun 03 tanpa menguasai syarat penuh homeomorfisme.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus tiga bentuk bidang diuji</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh perangkat Buku 10 untuk membandingkan tiga bentuk klasik di bidang R^2: cakram terbuka B_2, persegi terbuka (-1, 1)^2, dan lingkaran S^1.</p>
  <details>
  <summary><h3>A. Profil topologis ketiga bentuk sebagai subruang R^2</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi eksak dan sifat dasar masing-masing ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi B_2(0, 1), (-1, 1)^2, dan S^1 sebagai subruang R^2 beserta status Hausdorff dan second-countable.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiganya mewarisi Hausdorff dan second-countable dari R^2 (Buku 08 Bab 3); ketiga-tiganya tak terhitung dan tanpa titik terisolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_2 = {x^2 + y^2 < 1}, Q_2 = (-1, 1) × (-1, 1), S^1 = {x^2 + y^2 = 1} di R^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bahwa seluruh invarian dasar (kardinalitas, T_2, second-countable, tanpa titik terisolasi) sama pada ketiga ruang!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh filter cepat Bab 16.A tampak cocok antara B_2, Q_2, dan S^1, sehingga kita wajib memeriksa peta eksplisit dan argumen cut point! Latihan: uji apakah ketiga ruang sama-sama memiliki titik terisolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat tertutup di R^2 secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5 dan Bab 16.A dalam satu studi kasus nyata. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S^1 dan B_2 sama hanya karena keduanya memiliki batas bundar dan invarian T_2 cocok.</p>
  </details>
  <details>
  <summary><h3>B. Bukti eksplisit homeomorfisme B_2(0, 1) ≅ (-1, 1)^2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus radial eksplisit beserta inversnya dan membuktikan kekontinuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi peta h(p) = (∥p∥_2 / ∥p∥_∞) p (dengan h(0) = 0) dan invers h^{-1}(q) = (∥q∥_∞ / ∥q∥_2) q.</p>
  <h4>Poin bahasan</h4>
  <p>Uji bijeksi dua arah; uji kontinuitas di p ≠ 0 (aljabar); uji kontinuitas di p = 0 (pengapitan ∥h(p)∥_∞ = ∥p∥_2 → 0!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h: B_2(0, 1) → (-1, 1)^2; h(p) = (∥p∥_2 / ∥p∥_∞) p untuk p ≠ 0, dan h(0) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ∥h(p)∥_∞ = (∥p∥_2 / ∥p∥_∞) · ∥p∥_∞ = ∥p∥_2 < 1 (masuk ke (-1, 1)^2 dan → 0 saat p → 0!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0,5, 0) pada B_2 memiliki ∥p∥_2 = ∥p∥_∞ = 0,5 sehingga tetap di (0,5, 0); titik (0,4, 0,4) memiliki ∥p∥_2 ≈ 0,566 dan ∥p∥_∞ = 0,4 sehingga terdorong keluar ke (0,566, 0,566) ∈ (-1, 1)^2. Latihan: verifikasi h^{-1}(h(0,4, 0,4)) = (0,4, 0,4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kelancaran peta di sudut persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 3.C dengan bukti penuh di titik asal. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan kekontinuan h di titik asal p = 0 (padahal penyebut ∥p∥_∞ = 0 di sana!).</p>
  </details>
  <details>
  <summary><h3>C. Bukti (-1, 1)^2 ≅ R^2 lewat sifat universal produk</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hasil 1D menjadi 2D dalam dua baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Φ(x, y) = (tan(πx/2), tan(πy/2)) adalah homeomorfisme dari (-1, 1)^2 ke R^2.</p>
  <h4>Poin bahasan</h4>
  <p>Invers Φ^{-1}(u, v) = ((2/π) arctan u, (2/π) arctan v); kontinuitas kedua arah dari sifat universal produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_2(0, 1) ≅ (-1, 1)^2 ≅ R^2 melalui transitivitas homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kedua komponen kontinu dan keduanya saling invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (0,5, -0,5) dipetakan ke (1, -1) di R^2, dan Φ^{-1}(1, -1) = (0,5, -0,5). Latihan: tuliskan rumus komposisi langsung dari B_2(0, 1) ke R^2 tanpa menyederhanakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dimensi n ≥ 3 secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 1.B, Bab 3.A, Bab 3.C, dan sifat universal produk. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi argumen tan dengan 2 (tan(πx) meledak di x = ±0,5).</p>
  </details>
  <details>
  <summary><h3>D. Bukti S^1 ≇ B_2(0, 1) dan S^1 ≇ (-1, 1)^2</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pemisahan tegas ruang 1D melingkar dari ruang 2D datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dua cara pembeda: penghapusan 2 titik pada S^1 (memutus!) versus R^2 (tetap terhubung!).</p>
  <h4>Poin bahasan</h4>
  <p>Hapus 1 titik: S^1 \ {p} ≅ R (terhubung), B_2 \ {0} (tetap terhubung). Hapus 2 titik: S^1 \ {p, q} TERPUTUS (2 busur!), sedangkan R^2 \ {u, v} (≅ B_2 \ {p, q}) TETAP TERHUBUNG!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ u ≠ v ∈ R^2: R^2 \ {u, v} tetap terhubung; ∀ p ≠ q ∈ S^1: S^1 \ {p, q} terputus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f: S^1 → B_2 homeomorfisme, hapus p ≠ q ∈ S^1 dan f(p) ≠ f(q) ∈ B_2; dapatkan kontradiksi (kiri terputus, kanan tetap terhubung).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: argumen hapus 1 titik gagal memisahkan S^1 dari B_2, tetapi argumen hapus 2 titik langsung membantah S^1 ≅ B_2 dalam satu paragraf! Latihan: gambarkan mengapa bidang R^2 yang berlubang 2 titik tetap bisa dilalui lintasan utuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai grup pokok π_1(S^1) = Z vs π_1(B_2) = 0 (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kecanggihan peningkatan dari hapus 1 titik (Bab 4) ke hapus 2 titik. Sumber: Willard, S. (1970), General Topology, Bab 3 §7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membedakan S^1 dan B_2 dengan menghapus hanya 1 titik (keduanya tetap terhubung!).</p>
  </details>
  <details>
  <summary><h3>E. Penutup Rumpun 02 dan kesimpulan kajian kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan ketiga bentuk bidang: dua sama (B_2 ≅ Q_2 ≅ R^2), satu berbeda (S^1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum seluruh pelajaran Buku 10 dan menutup Rumpun 02 menuju Rumpun 03.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap: kelas kesetaraan {[B_2], [S^1]}; penyematan S^1 ↪ R^2; dua pilar awal-akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi tiga bentuk: B_2(0, 1) ≅ (-1, 1)^2 ≅ R^2, dan S^1 ≇ B_2(0, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembaca dapat membuktikan kedua bagian (positif via peta eksplisit, negatif via hapus 2 titik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: studi kasus ini memperlihatkan keseimbangan sempurna antara sisi konstruktif (membangun h dan Φ) dan sisi eliminatif (argumen hapus 2 titik) dalam topologi. Latihan: tuliskan satu paragraf perbandingan antara uji homeomorfisme positif dan negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang daftar bab Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18, Buku 10, dan seluruh Rumpun 02. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan penyematan S^1 ↪ R^2 dengan homeomorfisme S^1 ≅ R^2.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall. (Bab 2 §16, §18, §22).</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley. (Bab 3 §7–9).</li>
</ul>
