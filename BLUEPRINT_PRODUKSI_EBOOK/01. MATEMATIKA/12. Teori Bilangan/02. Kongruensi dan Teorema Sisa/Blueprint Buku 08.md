<h1>Teorema Sisa Cina dan Sistem Kongruensi Simultan</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 02. Kongruensi dan Teorema Sisa | Berkas: Blueprint Buku 08.md | Level: SMA Olimpiade / Sarjana Awal | Struktur: 18 Bab, 91 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan penguasaan menyeluruh atas sistem kongruensi simultan, mulai dari pernyataan dan bukti eksistensi–keunikan Teorema Sisa Cina (CRT) untuk modulus saling prima berpasangan, metode konstruksi langsung dengan bobot tetap dan substitusi berurutan, penanganan sistem dengan modulus tidak saling prima (uji keselarasan dan prime power splitting), aplikasi sisa berantai dan perpangkatan komposit, penerjemahan soal cerita, hingga kajian kasus penentuan tanggal berulang.</p>

<p><strong>Batas Cakupan:</strong> Teorema Sisa Cina, sistem dua atau lebih kongruensi simultan (saling prima maupun umum), uji keselarasan, dan penerapannya. Sifat dasar kongruensi dibahas pada Buku 06, persamaan kongruensi linier tunggal pada Buku 07, dan fungsi Euler serta akar primitif pada Rumpun 03.</p>

<h2>Daftar Bab Buku 08</h2>

<details>
<summary><h2>Bab 1: Gagasan sistem kongruensi simultan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan masalah mencari satu bilangan bulat x yang sekaligus memenuhi beberapa syarat sisa modulo berbeda.</p>
  <details>
  <summary><h3>A. Pengertian sistem kongruensi simultan dan sejarah Sun Zi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan masalah klasik abad ke-3 'ada barang tak diketahui: dibagi 3 sisa 2, dibagi 5 sisa 3, dibagi 7 sisa 2'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penyelesaian satu kongruensi dari irisan beberapa kongruensi sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi sistem x ≡ a_i (mod m_i) untuk i = 1..k</li>
    <li>Arti 'x memenuhi seluruh baris secara bersamaan'</li>
    <li>Solusi klasik Sun Zi: x = 23 (mod 105)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem kongruensi simultan meminta semua x ∈ ℤ yang memenuhi x ≡ a_i (mod m_i) untuk setiap i = 1, 2, ..., k (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kandidat x terhadap persamaan pertama. 2. Pastikan kandidat sama memenuhi persamaan kedua, ketiga, hingga ke-k. 3. Nyatakan jawaban dalam modulus gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan 23 memenuhi 23 ≡ 2 (mod 3), 23 ≡ 3 (mod 5), dan 23 ≡ 2 (mod 7) sekaligus; seluruh solusi lainnya berbentuk 23 + 105t. Latihan: uji apakah x = 52 memenuhi x ≡ 1 (mod 3), x ≡ 2 (mod 5), x ≡ 3 (mod 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi formal dibahas pada Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengantar dua kongruensi dari Buku 07 Bab 7 (Rosen, 2011; Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan tiap persamaan secara terpisah lalu menuliskan banyak jawaban berbeda alih-alih irisannya.</p>
  </details>
  <details>
  <summary><h3>B. Arti 'saling prima berpasangan' (pairwise coprime)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat ketat gcd(m_i, m_j) = 1 untuk setiap i ≠ j dari syarat lemah gcd(m_1, ..., m_k) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah sekumpulan tiga atau lebih modulus memenuhi syarat saling prima berpasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ∀ i ≠ j, gcd(m_i, m_j) = 1</li>
    <li>Contoh gagal: {6, 10, 15} (gcd total = 1 tetapi berpasangan &gt; 1)</li>
    <li>Konsekuensi bagi keberlakuan CRT klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus m_1, ..., m_k saling prima berpasangan jika dan hanya jika gcd(m_i, m_j) = 1 bagi setiap pasangan i ≠ j (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung FPB untuk seluruh C(k, 2) pasangan modulus. 2. Jika semuanya 1, sistem memenuhi syarat CRT klasik. 3. Jika ada satu pasangan &gt; 1, gunakan Bab 6–7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Trio {3, 5, 7} saling prima berpasangan, sedangkan trio {6, 10, 15} memiliki gcd(6,10,15) = 1 tetapi gcd(6,10) = 2 sehingga tidak saling prima berpasangan. Latihan: uji trio {4, 9, 25} dan {4, 6, 9}.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas penguraian faktor prima umum (lihat Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak Teorema Sisa Cina pada Bab 2 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gcd(m_1, m_2, m_3) = 1 sudah cukup untuk memakai rumus CRT klasik.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah sistem linier ax ≡ b ke bentuk baku x ≡ r_i</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap baris sudah berbentuk koefisien 1 di depan x sebelum menerapkan Teorema Sisa Cina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan sistem persamaan a_ix ≡ b_i (mod m_i) ke bentuk standar x ≡ r_i (mod m_i').</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan tiap baris memakai metode Buku 07</li>
    <li>Pastikan tidak ada baris yang 0 solusi</li>
    <li>Siapkan bentuk x ≡ r_i (mod m_i')</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kanonik CRT mewajibkan koefisien di depan x tepat 1 pada seluruh k baris kongruensi (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada baris berkoefisien a_i ≠ 1. 2. Selesaikan a_ix ≡ b_i (mod m_i) menjadi x ≡ r_i (mod m_i'). 3. Bila satu baris gagal (d ∤ b_i), seluruh sistem langsung tanpa solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem 2x ≡ 3 (mod 5) dan 3x ≡ 1 (mod 7), reduksi dulu menjadi x ≡ 4 (mod 5) dan x ≡ 5 (mod 7) baru digabungkan menjadi x ≡ 19 (mod 35). Latihan: ubah 3x ≡ 2 (mod 4) dan 2x ≡ 1 (mod 5) ke bentuk baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ada d &gt; 1 solusi di satu baris, tetap dapat disatukan menjadi mod m_i/d.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh keterampilan Buku 07 ke input Buku 08 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai b_i langsung ke rumus CRT padahal koefisien a_i masih bukan 1.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi irisan barisan aritmetika</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi bahwa solusi simultan merupakan titik temu beberapa barisan aritmetika di garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi kecil dengan mendaftar dua barisan lalu mengamati kemunculan berulang setiap M.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x ≡ r_i (mod m_i) sebagai barisan r_i, r_i+m_i, r_i+2m_i, ...</li>
    <li>Titik temu pertama sebagai solusi terkecil</li>
    <li>Jarak antar-titik temu berikutnya tepat M</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan dua atau lebih barisan aritmetika yang tak kosong selalu membentuk satu barisan aritmetika baru berjarak lcm(m_1, ..., m_k) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis beberapa suku awal dari barisan dengan beda terbesar. 2. Uji satu per satu terhadap syarat modulus lainnya. 3. Begitu bertemu, tambahkan KPK untuk seluruh pertemuan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 2 (mod 5) dan x ≡ 3 (mod 7), daftar barisan mod 7: 3, 10, 17, 24, 31, ... — angka pertama yang bersisa 2 mod 5 adalah 17! Latihan: cari pertemuan pertama x ≡ 1 (mod 4) dan x ≡ 3 (mod 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode daftar manual hanya efisien untuk modulus kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar metode 'saring bertahap' pada Bab 13 dan Bab 16 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan jarak pengulangan lcm saat menuliskan daftar solusi penuh.</p>
  </details>
  <details>
  <summary><h3>E. Peta isi Buku 08: eksistensi, konstruksi, dan syarat umum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alur belajar mulai dari CRT klasik, konstruksi eksplisit, sistem tidak saling prima, hingga aplikasi kalender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui alat mana yang tepat untuk sistem dua, tiga, saling prima, maupun tak saling prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bab 2–4: teori CRT klasik dan keunikan mod M</li>
    <li>Bab 5–7: tiga modulus, tak saling prima, dan konsistensi</li>
    <li>Bab 8–18: aplikasi, latihan, tabel, dan kasus kalender</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Sisa Cina adalah salah satu teorema jembatan terpenting antara teori bilangan elementer, kriptografi, dan komputasi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pelajari bukti dan rumus konstruksi (Bab 2–3). 2. Kuasai uji konsistensi umum (Bab 6–7). 3. Terapkan pada soal cerita dan kalender (Bab 15–18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemecahan perhitungan bilangan berpangkat besar mod 100 mudah dilakukan dengan memecahnya ke mod 4 dan mod 25 melalui CRT (misalnya mencari dua digit terakhir 7^100). Latihan: sebutkan dua contoh penerapan nyata CRT dalam kehidupan sehari-hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema isomorfisme gelanggang ℤ/Mℤ ≅ ∏ ℤ/m_iℤ disebut singkat di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan belajar menyeluruh bagi Buku 08 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus tanpa mengerti syarat saling prima berpasangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teorema sisa cina</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pernyataan formal dan bukti menyeluruh Teorema Sisa Cina (Chinese Remainder Theorem / CRT) untuk k modulus saling prima berpasangan.</p>
  <details>
  <summary><h3>A. Pernyataan formal Teorema Sisa Cina (CRT)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan hipotesis, hasil eksistensi, dan klaim keunikan secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan syarat penuh CRT beserta arti modulus produk M = m_1·m_2·...·m_k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis: gcd(m_i, m_j) = 1 untuk i ≠ j</li>
    <li>Eksistensi: minimal satu solusi x ∈ ℤ</li>
    <li>Keunikan: seluruh solusi membentuk tepat satu kelas modulo M</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika m_1, ..., m_k saling prima berpasangan, sistem x ≡ a_i (mod m_i) memiliki tepat satu solusi unik modulo M = m_1·m_2·...·m_k (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua m_i ≥ 2. 2. Cek gcd(m_i, m_j) = 1 untuk seluruh pasangan. 3. Hitung M = ∏ m_i sebagai modulus solusi tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk {m_1, m_2, m_3} = {3, 5, 7}, M = 105, sehingga setiap triple sisa (a_1, a_2, a_3) memiliki tepat satu x ∈ {0..104}. Latihan: hitung M untuk {4, 7, 9}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak langsung berlaku bila ada gcd(m_i, m_j) &gt; 1 (lihat Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti teoretis seluruh Buku 08 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira CRT hanya menjamin adanya solusi tanpa menjamin keunikannya modulo M.</p>
  </details>
  <details>
  <summary><h3>B. Bukti bagian eksistensi melalui konstruksi eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa M_i = M/m_i selalu relatif prima terhadap m_i sehingga memiliki invers y_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa x = Σ a_i·M_i·y_i benar-benar memenuhi seluruh k kongruensi sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi M_i = M/m_i dan sifat gcd(M_i, m_i) = 1</li>
    <li>Keberadaan invers y_i sehingga M_i·y_i ≡ 1 (mod m_i)</li>
    <li>Evaluasi x mod m_j melenyapkan seluruh suku i ≠ j</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan M_i = M/m_i dan y_i = M_i⁻¹ mod m_i, suku a_i·M_i·y_i bernilai ≡ a_i (mod m_i) dan ≡ 0 (mod m_j) untuk semua j ≠ i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan gcd(M_i, m_i) = 1 karena faktor prima M_i dan m_i terpisah. 2. Gunakan sifat bahwa m_j | M_i untuk semua j ≠ i. 3. Jumlahkan seluruh k suku lalu reduksi mod m_j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = (3, 5, 7): M_1 = 35 ≡ 2 (mod 3) → y_1 = 2; M_2 = 21 ≡ 1 (mod 5) → y_2 = 1; M_3 = 15 ≡ 1 (mod 7) → y_3 = 1. Suku 35·2 = 70 memenuhi 70 ≡ 1 (mod 3) dan 0 (mod 5, 7). Latihan: verifikasi sifat serupa pada 21 dan 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti alternatif memakai induksi k juga sah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung metode konstruksi Bab 3 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan indeks i (suku) dan j (modulus pengujian) saat membuktikan x mod m_j.</p>
  </details>
  <details>
  <summary><h3>C. Bukti bagian keunikan modulo M</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika x dan x' sama-sama solusi, maka selisih x − x' pasti habis dibagi M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti keunikan CRT dengan memanfaatkan sifat keterbagian faktor saling prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x ≡ x' (mod m_i) untuk semua i</li>
    <li>Akibat: m_i | (x − x') untuk semua i</li>
    <li>Karena saling prima berpasangan ⇒ ∏ m_i | (x − x')</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x dan x' sama-sama memenuhi sistem CRT, maka M | (x − x'), yaitu x ≡ x' (mod M) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Asumsikan x dan x' dua solusi. 2. Kurangkan tiap kongruensi menghasilkan x − x' ≡ 0 (mod m_i). 3. Gabungkan semua keterbagian saling prima menjadi M | (x − x').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila x dan x' keduanya bersisa 2 mod 3, 3 mod 5, dan 2 mod 7, maka selisih x − x' habis dibagi 3, 5, dan 7 sekaligus, sehingga habis dibagi 105. Latihan: sebutkan di mana tepat syarat saling prima berpasangan digunakan dalam bukti ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus tak saling prima, M diganti lcm(m_1, ..., m_k).</p>
  <h4>Keterkaitan</h4>
  <p>Diulas lebih dalam secara konseptual pada Bab 4 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim dua solusi pasti sama di ℤ (seharusnya kongruen mod M).</p>
  </details>
  <details>
  <summary><h3>D. Versi induktif (penggabungan dua-dua bertahap)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif membuktikan dan menghitung CRT dengan menggabungkan persamaan 1–2, lalu hasilnya dengan 3, dst.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kesetaraan metode konstruksi jumlah langsung vs penggabungan bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: gabungkan 1 dan 2 menjadi mod m_1m_2</li>
    <li>Langkah 2: karena gcd(m_1m_2, m_3) = 1, gabungkan lagi</li>
    <li>Kelebihan: dapat bekerja pula untuk sistem tak saling prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CRT untuk k persamaan dapat diperoleh dengan menerapkan kasus k = 2 sebanyak k − 1 kali secara berurutan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan dua kongruensi pertama menjadi x ≡ r_{12} (mod m_1m_2). 2. Gabungkan hasil ini dengan kongruensi ketiga. 3. Lanjutkan sampai persamaan ke-k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 2 (mod 3), 3 (mod 5), 2 (mod 7): gabung 1 &amp; 2 → x ≡ 8 (mod 15); gabung dengan x ≡ 2 (mod 7) → x ≡ 23 (mod 105). Latihan: uji urutan lain (mulai dari mod 5 dan mod 7) lalu bandingkan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Lihat perbandingan efisiensi di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 Bab 7 langsung ke sistem besar Bab 5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira urutan penggabungan mengubah hasil akhir mod M.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi CRT: korespondensi satu-ke-satu residu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara elementer bahwa setiap angka 0..M−1 memiliki 'alamat sisa' (x mod m_1, ..., x mod m_k) yang unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan representasi vektor sisa untuk mempercepat operasi tambah dan kali mod M.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan bijektif x ↦ (x mod m_1, ..., x mod m_k)</li>
    <li>Banyak pasangan tepat sama dengan M</li>
    <li>Gagasan dasar Residue Number System (RNS)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CRT menetapkan pemetaan bijektif antara {0, ..., M−1} dan produk Kartesius ∏ {0, ..., m_i−1} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan dua bilangan besar ke tuple sisanya di tiap modulus kecil. 2. Kalikan/jumlahkan komponen per komponen. 3. Kembalikan ke mod M memakai CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan modulus (3, 5, 7) (M = 105), 11 ↔ (2, 1, 4) dan 8 ↔ (2, 3, 1); maka 11×8 = 88 ↔ (2·2 mod 3, 1·3 mod 5, 4·1 mod 7) = (1, 3, 4). Cek: 88 mod (3,5,7) = (1,3,4)! Latihan: hitung 13 × 9 lewat tuple mod (3, 5, 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur perangkat keras RNS.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka perspektif komputasi dari CRT (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi balik hasil kali per komponen terhadap masing-masing m_i.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi solusi langsung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguasaan rumus konstruktif x = Σ a_i·M_i·y_i mod M beserta perbandingan kecepatannya terhadap substitusi berurutan.</p>
  <details>
  <summary><h3>A. Empat langkah baku rumus konstruksi CRT</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penggunaan rumus Σ a_i·M_i·y_i agar sistematis dan bebas salah hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan empat langkah konstruksi CRT dengan rapi dalam format tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung M = ∏ m_i</li>
    <li>Hitung M_i = M/m_i untuk tiap i</li>
    <li>Cari invers y_i = M_i⁻¹ mod m_i lalu jumlahkan a_i·M_i·y_i mod M</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi konstruktif CRT diberikan oleh x ≡ Σ_{i=1}^k a_i·M_i·y_i (mod M) dengan M_i·y_i ≡ 1 (mod m_i) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel kolom (i, a_i, m_i, M_i, M_i mod m_i, y_i, a_i·M_i·y_i). 2. Jumlahkan kolom terakhir. 3. Reduksi total modulo M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (a=(2,3,2), m=(3,5,7)): M=105, M_i=(35,21,15), y_i=(2,1,1), produk=(140, 63, 30), jumlah=233 ≡ 23 (mod 105). Latihan: jalankan tabel serupa untuk a=(1,2,3), m=(3,5,7).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib memastikan seluruh m_i saling prima berpasangan sebelum memulai.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan bukti Bab 2 subbab B menjadi prosedur hitung operasional (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan invers dari M_i modulo M alih-alih modulo m_i.</p>
  </details>
  <details>
  <summary><h3>B. Menyimpan bobot satuan e_i = (M_i·y_i) mod M</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi pra-perhitungan bobot 'idempoten' e_i saat harus menyelesaikan banyak sistem dengan modulus sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai vektor bobot tetap (e_1, ..., e_k) untuk langsung menemukan x dari berbagai sisa (a_1, ..., a_k).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat e_i ≡ 1 (mod m_i) dan e_i ≡ 0 (mod m_j)</li>
    <li>Penggunaan ulang untuk banyak soal berbeda</li>
    <li>Cek jumlah Σ e_i ≡ 1 (mod M)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modulus tetap m_1, ..., m_k, bobot satuan e_i = M_i·y_i selalu memenuhi Σ e_i ≡ 1 (mod M) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung e_i sekali saja. 2. Uji cepat: Σ e_i harus ≡ 1 (mod M). 3. Untuk setiap sistem baru, cukup hitung (Σ a_i·e_i) mod M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = (3, 5, 7), bobotnya adalah (70, 21, 15). Cek: 70 + 21 + 15 = 106 ≡ 1 (mod 105)! Untuk a = (2, 4, 1): x ≡ 2(70) + 4(21) + 1(15) = 239 ≡ 29 (mod 105). Latihan: gunakan (70, 21, 15) untuk a = (1, 0, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku selama daftar modulus tidak berubah.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk Bab 14 latihan tiga modulus (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah satu bobot meleset tanpa melakukan uji cepat Σ e_i ≡ 1 (mod M).</p>
  </details>
  <details>
  <summary><h3>C. Metode substitusi berurutan (back-substitution) langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan metode substitusi yang sangat efisien ketika modulus hanya 2–3 buah dan mudah dicek di setiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem tiga kongruensi melalui dua substitusi berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari modulus terbesar agar langkah iterasi kecil</li>
    <li>Substitusikan x = m_1t + r_1 ke persamaan 2</li>
    <li>Ulangi untuk persamaan 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi berurutan selalu menghasilkan solusi unik mod M sama persis dengan rumus konstruksi (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan modulus dari terbesar ke terkecil. 2. Susun x = m_1t + a_1. 3. Substitusi ke baris 2, selesaikan t, perbarui x. 4. Substitusi ke baris 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 3 (mod 5), 1 (mod 7), 6 (mod 8): mulai dari x = 8k + 6 ≡ 1 (mod 7) ⇒ k ≡ 2 (mod 7) ⇒ x = 56t + 22. Lanjut 56t + 22 ≡ 3 (mod 5) ⇒ t ≡ 1 (mod 5) ⇒ x = 280s + 78, jadi x ≡ 78 (mod 280). Latihan: selesaikan ulang dengan urutan 5 → 7 → 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk k ≥ 5 modulus, tabel konstruksi atau algoritma komputer lebih rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Buku 07 Bab 7 ke tiga modulus (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui nilai konstanta saat mengganti k dengan 7t + 2.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung angka besar tanpa meluap memakai reduksi tiap suku</h3></summary>
  <p><strong>Catatan:</strong> Menjaga setiap perkalian antara tetap kecil dengan mereduksi mod M di setiap langkah penjumlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung (a_i·M_i·y_i) mod M secara hemat ruang tanpa menjumlahkan ratusan ribu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi y_i ke 0..m_i−1</li>
    <li>Reduksi e_i ke residu terkecil mutlak mod M</li>
    <li>Reduksi setiap suku a_i·e_i mod M sebelum dijumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti e_i dengan residu terkecil mutlak modulo M (boleh negatif) memangkas ukuran angka setengahnya (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi e_i ke [−M/2, M/2]. 2. Hitung a_i·e_i mod M untuk tiap suku. 3. Jumlahkan satu per satu sambil terus mengambil mod M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = (3, 5, 7) (M = 105), e_1 = 70 dapat diganti dengan −35 (mod 105). Untuk a = (2, 3, 2): 2(−35) + 3(21) + 2(15) = −70 + 63 + 30 = 23! Latihan: hitung untuk a = (2, 4, 1) memakai e_1 = −35.</p>
  <h4>Batas Cakupan</h4>
  <p>Kembalikan selalu hasil negatif akhir ke rentang 0..M−1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan residu terkecil mutlak Buku 06 Bab 3 ke CRT (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan angka mentah a_i·M_i·y_i tanpa reduksi hingga salah kali.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi: konstruksi langsung vs substitusi vs saring</h3></summary>
  <p><strong>Catatan:</strong> Membantu siswa memilih alat tercepat menurut jumlah modulus dan besaran angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan metode substitusi, saring, atau tabel bobot CRT paling unggul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>2 modulus kecil: substitusi langsung</li>
    <li>Banyak soal bermodulus sama: bobot tetap e_i</li>
    <li>Modulus tak saling prima: substitusi berurutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu cara paling cepat di segala kondisi; pilih berdasarkan jumlah modulus dan ketersediaan syarat saling prima (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek saling prima. 2. Hitung jumlah persamaan k. 3. Pilih metode terhemat dan selalu verifikasi seluruh k baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 2 (mod 7) dan x ≡ 5 (mod 11), substitusi 11k + 5 ≡ 2 (mod 7) langsung memberi k = 1 ⇒ x = 16 (mod 77) dalam 5 detik. Latihan: pilih metode terbaik untuk tiga sistem contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3 sebelum membahas keunikan modulo M pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan praktis sebelum Bab 4–5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus konstruksi penuh untuk sistem 2 modulus sederhana.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi bobot tetap CRT untuk sistem {5, 7, 8}</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan bobot satuan baru bagi tiga modulus populer yang tidak terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan memvalidasi (e_1, e_2, e_3) modulo 280 dengan cek jumlah ≡ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>M = 5 × 7 × 8 = 280</li>
    <li>M_1 = 56, M_2 = 40, M_3 = 35</li>
    <li>Uji e_1 + e_2 + e_3 ≡ 1 (mod 280)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bobot satuan untuk {5, 7, 8} adalah (56, 120, 105) karena 56·1 = 56, 40·3 = 120, 35·3 = 105 dan 56 + 120 + 105 = 281 ≡ 1 (mod 280).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung M_i mod m_i: 56≡1 (mod 5), 40≡5 (mod 7), 35≡3 (mod 8). 2. Cari invers: y_1=1, y_2=3, y_3=3. 3. Hitung e_i = M_i·y_i mod 280.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan y = (1, 3, 3): e_1 = 56, e_2 = 120, e_3 = 105. Cek jumlah: 56 + 120 + 105 = 281 ≡ 1 (mod 280)! Untuk a = (3, 1, 6): 3(56)+1(120)+6(105) = 168+120+630 = 918 ≡ 78 (mod 280). Latihan: uji untuk a = (0, 2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Cocok digunakan berulang untuk modulus {5, 7, 8}.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan verifikasi lengkap bobot tetap (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan y_1 = 4 alih-alih 1 sehingga jumlah bobot gagal ≡ 1 (mod 280).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Solusi tunggal modulo hasil kali</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami sifat keunikan solusi tunggal modulo M = ∏ m_i, rekonstruksi bilangan besar, dan pemecahan modulus komposit.</p>
  <details>
  <summary><h3>A. Mengapa hasil kali M adalah modulus paling rapat</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa pada modulus saling prima, tidak ada periode pengulangan yang lebih kecil daripada M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika x dan x + P sama-sama memenuhi sistem CRT, maka M | P.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat m_i | P untuk semua i</li>
    <li>Implikasi lcm(m_1, ..., m_k) = M | P</li>
    <li>Konsekuensi tepat satu solusi di setiap blok sepanjang M</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode positif terkecil solusi sistem CRT saling prima berpasangan tepat sama dengan M = ∏ m_i (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Asumsikan x dan x + P sama-sama solusi. 2. Turunkan m_i | P bagi setiap i. 3. Karena pairwise coprime, M | P sehingga P ≥ M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada {3, 5, 7}, setiap blok 105 bilangan bulat berurutan memuat tepat satu solusi untuk setiap kombinasi sisa. Latihan: berapa banyak solusi di [0, 419] bagi sistem mod (3, 5, 7)?</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk modulus tidak saling prima, periode rapatnya adalah lcm(m_i) &lt; M.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam bukti keunikan Bab 2 subbab C (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira solusi bisa berulang sebelum mencapai M pada modulus saling prima.</p>
  </details>
  <details>
  <summary><h3>B. Memecah satu kongruensi bermodulus besar ke faktor pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Membalik arah CRT: mengganti satu persamaan mod 100 atau mod 105 menjadi sistem modulus kecil yang mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan kongruensi rumit modulo M dengan memecahnya menjadi faktor pangkat prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah ax ≡ b (mod 100) menjadi mod 4 dan mod 25</li>
    <li>Selesaikan masing-masing secara independen</li>
    <li>Gabungkan kembali dengan CRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi P(x) ≡ 0 (mod M) ekuivalen dengan sistem P(x) ≡ 0 (mod p_i^{e_i}) untuk semua faktor pangkat prima dari M (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan M = ∏ p_i^{e_i}. 2. Selesaikan tiap kongruensi kecil mod p_i^{e_i}. 3. Gabungkan kombinasi solusi memakai CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3x ≡ 1 (mod 100): pecah ke mod 4 (3x ≡ 1 ⇒ x ≡ 3) dan mod 25 (3x ≡ 1 ⇒ x ≡ 17). Gabung: x = 25k + 17 ≡ 3 (mod 4) ⇒ k ≡ 2 (mod 4) ⇒ x = 67 (mod 100). Latihan: selesaikan 7x ≡ 3 (mod 77) dengan memecah ke mod 7 dan mod 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kongruensi kuadratik (2 solusi per prima), CRT memunculkan 2^r solusi gabungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 16 subbab D dengan kekuatan penuh CRT (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah modulus menjadi dua faktor yang tidak saling prima.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali banyak solusi kongruensi kuadratik mod komposit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana CRT menjelaskan mengapa x² ≡ 1 (mod 15) punya 4 solusi bukan 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah solusi kongruensi kuadratik modulo pq dari kombinasi solusi mod p dan mod q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x² ≡ 1 (mod 3) punya 2 solusi (±1)</li>
    <li>x² ≡ 1 (mod 5) punya 2 solusi (±1)</li>
    <li>2 × 2 = 4 kombinasi CRT: 1, 4, 11, 14 (mod 15)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(x) ≡ 0 (mod m_i) memiliki s_i solusi, maka P(x) ≡ 0 (mod ∏ m_i) memiliki tepat ∏ s_i solusi berbeda mod M (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan persamaan mod tiap faktor prima. 2. Bentuk seluruh kombinasi pasangan (r_1, r_2). 3. Rekonstruksi masing-masing via CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x² ≡ 1 (mod 15): kombinasi (1,1)→1, (1,4)→4, (2,1)→11, (2,4)→14 (mod 15). Latihan: temukan seluruh 4 solusi x² ≡ 1 (mod 21).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian lengkap residu kuadratik berada pada Rumpun 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menarik menuju Rumpun 04 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus 4 dan 11 karena mengira persamaan kuadrat hanya punya maksimal dua solusi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi unik dengan menguji selisih dua kandidat</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan uji cepat untuk memastikan dua siswa yang mendapat angka berbeda sebenarnya sama atau salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua hasil x_1 dan x_2 melalui selisih modulo M.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek (x_1 − x_2) mod M = 0</li>
    <li>Jika ≠ 0, uji keduanya ke k persamaan asli</li>
    <li>Deteksi solusi palsu akibat salah modulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bilangan x_1, x_2 ∈ {0, ..., M−1} tidak mungkin keduanya menjadi solusi berbeda bagi satu sistem CRT saling prima (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi kedua jawaban ke [0, M−1]. 2. Jika sama, keduanya sepakat. 3. Jika berbeda, pasti setidaknya satu salah hitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu siswa menjawab x = 128 dan siswa lain x = 23 untuk mod 105: karena 128 ≡ 23 (mod 105), keduanya benar dan sama kelas! Latihan: periksa apakah 183 dan 23 ekuivalen mod 105.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh sistem konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian keunikan Bab 4 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 128 dan 23 adalah dua solusi berbeda dalam mod 105.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar intuitif isomorfisme ℤ/Mℤ dengan produk modulus kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringan bahwa seluruh aritmetika mod 105 identik dengan bekerja serentak di mod 3, 5, dan 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan pangkat besar mod M memakai pemecahan ke faktor prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep paralelisasi aritmetika</li>
    <li>Menghitung a^n mod 105 via mod 3, mod 5, dan mod 7</li>
    <li>Rekonstruksi akhir via CRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi tambah, kurang, kali, dan pangkat menghormati pemecahan CRT: f(x) mod M ditentukan penuh oleh f(x) mod m_i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung a^n mod m_i di tiap faktor kecil. 2. Gunakan hasil itu sebagai vektor sisa baru (a_1, ..., a_k). 3. Rekonstruksi ke mod M dengan CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2^10 mod 15: mod 3 → (−1)^10 = 1; mod 5 → (2^4)^2·4 ≡ 4. Bilangan 0..14 yang ≡ 1 (mod 3) dan 4 (mod 5) adalah 4 (cek: 1024 = 68×15 + 4). Latihan: hitung 3^20 mod 35 dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal teori gelanggang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan tingkat lanjut sebelum sistem tiga kongruensi Bab 5 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa merekonstruksi kembali vektor sisa ke modulus M.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sistem tiga kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan latihan dan strategi terpadu menyelesaikan sistem tiga kongruensi simultan (k = 3) secara efisien.</p>
  <details>
  <summary><h3>A. Pola klasik Sun Zi dan sistem {3, 5, 7}</h3></summary>
  <p><strong>Catatan:</strong> Menguasai sistem paling populer dengan bobot tetap (70, 21, 15) modulo 105.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sebarang sistem mod (3, 5, 7) dengan cepat menggunakan bobot tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hafalan verifikasi bobot 70, 21, 15</li>
    <li>Uji 70+21+15 = 106 ≡ 1 (mod 105)</li>
    <li>Substitusi cepat a_1(70) + a_2(21) + a_3(15) mod 105</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modulus (3, 5, 7), solusi unik mod 105 diberikan oleh x ≡ 70a_1 + 21a_2 + 15a_3 (mod 105) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai (a_1, a_2, a_3). 2. Kalikan masing-masing dengan (70, 21, 15). 3. Jumlahkan dan reduksi mod 105.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = (2, 3, 2): 140 + 63 + 30 = 233 ≡ 23 (mod 105). Untuk a = (1, 2, 3): 70 + 42 + 45 = 157 ≡ 52 (mod 105). Latihan: selesaikan a = (2, 1, 4) dan a = (0, 4, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Bila salah satu a_i bernilai 0, suku terkait langsung diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 subbab B pada sistem paling dikenal (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengingat satu bobot tanpa mengecek jumlahnya ≡ 1 (mod 105).</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan tiga kongruensi berurutan (substitusi dua kali)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan dua tahap substitusi untuk trio modulus sebarang seperti {5, 7, 8}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi unik mod 280 dari sistem tiga kongruensi tanpa tabel invers panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan modulus terbesar dahulu: 8 → 7 → 5</li>
    <li>Tahap 1: gabungkan mod 8 dan mod 7 menjadi mod 56</li>
    <li>Tahap 2: gabungkan mod 56 dan mod 5 menjadi mod 280</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan berurutan (8, 7) → 56 → (56, 5) → 280 selalu menghasilkan solusi unik mod 280 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai x = 8k + a_3. 2. Substitusi ke mod 7, selesaikan k, bentuk x = 56t + r_{12}. 3. Substitusi ke mod 5, selesaikan t, kembalikan ke x mod 280.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 3 (mod 5), 1 (mod 7), 6 (mod 8): tahap 1 memberi x = 56t + 22; tahap 2 memberi 56t + 22 ≡ 3 ⇒ t + 2 ≡ 3 ⇒ t ≡ 1 (mod 5) ⇒ x ≡ 78 (mod 280). Latihan: selesaikan x ≡ 2 (mod 5), 3 (mod 7), 5 (mod 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Cocok untuk k = 3 dengan angka menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3 subbab C (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 8t sebagai koefisien tahap 2 alih-alih 56t.</p>
  </details>
  <details>
  <summary><h3>C. Menyelesaikan tiga kongruensi yang menyertakan koefisien bukan 1</h3></summary>
  <p><strong>Catatan:</strong> Melatih tahap pra-pemrosesan bila satu atau lebih baris berbentuk a_ix ≡ b_i (mod m_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mereduksi ketiga baris ke bentuk x ≡ r_i (mod m_i') sebelum digabung CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan tiap baris dengan invers atau penyederhanaan</li>
    <li>Cek konsistensi bila salah satu baris menghasilkan mod m_i/d</li>
    <li>Gabungkan seluruh tiga hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi awal setiap baris menjamin sistem memenuhi bentuk standar CRT (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah baris 1, 2, 3 menjadi x ≡ r_i (mod m_i'). 2. Cek apakah m_i' saling prima. 3. Selesaikan dengan CRT atau substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2x ≡ 1 (mod 3), 3x ≡ 2 (mod 5), 4x ≡ 5 (mod 7): reduksi memberi x ≡ 2 (mod 3), x ≡ 4 (mod 5), x ≡ 3 (mod 7) → x ≡ 70(2)+21(4)+15(3) = 269 ≡ 59 (mod 105). Cek: 2(59)=118≡1 (mod 3), 3(59)=177≡2 (mod 5), 4(59)=236≡5 (mod 7). Latihan: selesaikan 2x ≡ 1 (mod 5), 3x ≡ 1 (mod 7), 5x ≡ 1 (mod 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ada satu baris tanpa solusi, hentikan segera.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan penuh Buku 07 dan Buku 08 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan angka b_i ke rumus 70b_1 + 21b_2 + 15b_3.</p>
  </details>
  <details>
  <summary><h3>D. Jalan pintas saat dua modulus berbagi sisa yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik menggabungkan dua baris bersisa sama dalam satu detik sebelum memproses baris ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghemat separuh pekerjaan saat dua dari tiga syarat memiliki residu identik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika x ≡ r (mod m_1) dan mod m_2 ⇒ x ≡ r (mod lcm(m_1, m_2))</li>
    <li>Sistem 3 baris langsung menyusut menjadi 2 baris</li>
    <li>Berlaku juga untuk kekurangan −k yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyatuan dua baris bersisa identik mereduksi sistem tiga kongruensi menjadi dua kongruensi dalam satu langkah (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada dua sisa yang sama (atau sama-sama ≡ −k). 2. Gabungkan keduanya menjadi mod m_1m_2. 3. Selesaikan sisa dua baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7): baris 1 &amp; 3 sama-sama bersisa 2 ⇒ gabung jadi x ≡ 2 (mod 21). Lalu x = 21k + 2 ≡ 3 (mod 5) ⇒ k ≡ 1 ⇒ x = 23 (mod 105)! Latihan: selesaikan x ≡ 4 (mod 5), x ≡ 4 (mod 8), x ≡ 2 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Trik ini sangat sering keluar pada soal olimpiade.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Buku 07 Bab 7 subbab C di dalam sistem 3 modulus (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah ada pasangan bersisa negatif yang sama (misalnya x ≡ 4 mod 5 dan x ≡ 6 mod 7 sama-sama ≡ −1).</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat konstruksi bobot untuk trio modulus baru</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemandirian menurunkan vektor bobot (e_1, e_2, e_3) bagi trio modulus apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan memvalidasi bobot satuan bagi {3, 4, 5} dan {2, 5, 9}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung M, M_i, y_i</li>
    <li>Tulis bobot e_i = M_i·y_i mod M</li>
    <li>Wajib cek Σ e_i ≡ 1 (mod M)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap trio saling prima berpasangan memiliki vektor bobot satuan unik modulo M (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung M = m_1m_2m_3. 2. Cari y_i = M_i⁻¹ mod m_i. 3. Hitung e_i = M_i·y_i mod M. 4. Konfirmasi Σ e_i ≡ 1 (mod M).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk {3, 4, 5} (M = 60): M_i = (20, 15, 12), y_i = (2, 3, 3), e_i = (40, 45, 36). Cek: 40 + 45 + 36 = 121 ≡ 1 (mod 60)! Latihan: cari vektor bobot untuk {2, 5, 9} (M = 90).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan CRT klasik sebelum memasuki kasus tak saling prima Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengecek Σ e_i ≡ 1 (mod M) sehingga salah satu y_i keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sistem dengan modulus tidak saling prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan metode umum memecahkan sistem kongruensi dengan modulus yang berbagi faktor persekutuan lebih dari satu.</p>
  <details>
  <summary><h3>A. Syarat perlu dan cukup sistem umum (CRT diperumum)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema konsistensi berpasangan untuk k kongruensi sebarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah sebuah sistem tak saling prima bersolusi atau bertentangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: ∀ i ≠ j, gcd(m_i, m_j) | (a_i − a_j)</li>
    <li>Modulus solusi tunggal: L = lcm(m_1, ..., m_k)</li>
    <li>Mengapa cukup memeriksa seluruh pasangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem x ≡ a_i (mod m_i) (i = 1..k) memiliki solusi jika dan hanya jika gcd(m_i, m_j) | (a_i − a_j) untuk seluruh pasangan i ≠ j; jika ada, solusinya unik modulo lcm(m_1, ..., m_k) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d_{ij} = gcd(m_i, m_j) untuk semua pasangan. 2. Cek apakah a_i ≡ a_j (mod d_{ij}). 3. Jika satu pasangan gagal, himpunan solusi kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 2 (mod 4) dan x ≡ 5 (mod 6): gcd(4,6) = 2 namun 2 ≢ 5 (mod 2) ⇒ tanpa solusi! Pada x ≡ 1 (mod 6) dan x ≡ 7 (mod 10): gcd(6,10) = 2 dan 1 ≡ 7 (mod 2) ⇒ solusi unik mod lcm(6,10) = 30, yakni x ≡ 7 (mod 30). Latihan: uji konsistensi trio x ≡ 1 (mod 6), x ≡ 4 (mod 9), x ≡ 7 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji berpasangan sekaligus perlu dan cukup karena sifat pangkat prima di subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas syarat Buku 07 Bab 7 ke k persamaan (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek gcd total semua modulus alih-alih tiap pasangan.</p>
  </details>
  <details>
  <summary><h3>B. Metode pemecahan ke faktor pangkat prima (prime power splitting)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara paling bersih mengubah sistem tak saling prima menjadi sistem CRT klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah tiap modulus m_i ke pangkat prima p^e lalu menyaring syarat paling ketat per prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uraikan tiap m_i = ∏ p^e</li>
    <li>Kelompokkan semua kongruensi dengan basis prima p yang sama</li>
    <li>Cek konsistensi per prima lalu ambil pangkat tertinggi p^{e_max}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kongruensi mod m_i ekuivalen dengan satu kongruensi untuk masing-masing faktor pangkat prima dari m_i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan seluruh m_i. 2. Kumpulkan syarat per prima p. 3. Pastikan syarat pangkat kecil cocok dengan pangkat terbesar; buang syarat duplikat yang lebih lemah. 4. Selesaikan sisa dengan CRT klasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 6), x ≡ 7 (mod 10): mod 2 keduanya ≡ 1 (cocok), mod 3 memberi x ≡ 1, mod 5 memberi x ≡ 2. Sisa CRT {2, 3, 5}: x ≡ 1 (mod 2), 1 (mod 3), 2 (mod 5) → x ≡ 7 (mod 30)! Latihan: pecahkan x ≡ 3 (mod 4), x ≡ 5 (mod 6), x ≡ 2 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Pangkat prima berbeda basis otomatis saling prima berpasangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan dekomposisi Bab 4 subbab B untuk sistem umum (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua syarat berbasis prima sama masuk bersamaan ke rumus CRT klasik.</p>
  </details>
  <details>
  <summary><h3>C. Metode substitusi berurutan untuk modulus tak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa substitusi bertahap bekerja otomatis pada sistem tak saling prima tanpa perlu memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan tiga kongruensi tak saling prima dengan substitusi dan penyederhanaan modulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan dua persamaan menghasilkan mod lcm</li>
    <li>Deteksi otomatis kontradiksi bila d ∤ b</li>
    <li>Keuntungan untuk modulus berfaktor prima besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi berurutan secara otomatis memelihara kelayakan dan menghitung lcm bertahap tanpa memerlukan pemfaktoran prima (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari persamaan pertama x = m_1k + a_1. 2. Substitusikan ke persamaan kedua dan selesaikan k. 3. Perbarui modulus menjadi lcm(m_1, m_2). 4. Ulangi sampai baris akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 6), x ≡ 4 (mod 9), x ≡ 7 (mod 15): x = 9k + 4 ≡ 1 (mod 6) → 3k ≡ 3 ⇒ k ≡ 1 (mod 2) ⇒ x = 18t + 13. Uji ke mod 15: 18t + 13 ≡ 7 → 3t ≡ 9 ⇒ t ≡ 3 (mod 5) ⇒ x ≡ 67 (mod 90). Latihan: verifikasi 67 mod 6, 9, dan 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih lambat bila ada sangat banyak baris dibanding kode otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif utama bila modulus sulit difaktorkan (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi modulus dengan gcd saat menyelesaikan langkah substitusi.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung KPK (lcm) modulus solusi akhir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghindari kesalahan umum mengalikan seluruh modulus saat ada faktor bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lcm(m_1, ..., m_k) secara tepat memakai pangkat prima tertinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>lcm mengambil pangkat maksimum tiap prima</li>
    <li>Kontras dengan gcd yang mengambil pangkat minimum</li>
    <li>Contoh penghematan ukuran modulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus keunikan solusi sistem konsisten selalu L = lcm(m_1, ..., m_k) = ∏ p^{max e_i} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan tiap m_i. 2. Ambil pangkat tertinggi dari setiap prima yang muncul. 3. Kalikan semuanya untuk memperoleh L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk {6, 9, 15} = {2·3, 3², 3·5}, L = 2·3²·5 = 90 (jauh lebih kecil dari produk mentah 6×9×15 = 810). Latihan: hitung L untuk {4, 6, 10, 12}.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat hanya bila sistem konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketepatan modulus pada seluruh latihan Bab 6–7 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis mod 810 alih-alih mod 90 sehingga melupakan banyak solusi di [0, 809].</p>
  </details>
  <details>
  <summary><h3>E. Contoh klasik tiga modulus konsisten vs tidak konsisten</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan perbedaan sangat tipis satu angka pada sisa yang mengubah sistem bersolusi menjadi kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit tiga sistem yang hampir identik untuk melatih kepekaan cek konsistensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pasangan (6, 10), (10, 15), (6, 15)</li>
    <li>Perhatikan satu baris gagal meruntuhkan seluruh sistem</li>
    <li>Cara memperbaiki satu sisa agar konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cukup satu pasangan (i, j) gagal memenuhi gcd(m_i, m_j) | (a_i − a_j) agar keseluruhan sistem tanpa solusi (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah sisa salah satu baris. 2. Uji ulang seluruh pasangan. 3. Selesaikan bila semua lolos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x ≡ 1 (mod 6), x ≡ 4 (mod 9), x ≡ 7 (mod 15) konsisten (solusi 67 mod 90); ubah saja baris terakhir menjadi x ≡ 8 (mod 15) ⇒ 8 ≢ 1 (mod 3) sehingga langsung kosong! Latihan: perbaiki sisa baris ketiga menjadi angka lain yang sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 menuju prosedur audit Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan Bab 7 secara mendalam (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua baris pertama konsisten berarti baris ketiga pasti cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Memeriksa keselarasan sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan prosedur sistematis menguji keselarasan (consistency) sistem kongruensi sebelum melakukan perhitungan solusi.</p>
  <details>
  <summary><h3>A. Matriks cek konsistensi untuk sistem banyak persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pasangan FPB untuk sistem 3–4 kongruensi agar tidak ada satu pasangan pun terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan tabel segitiga atas C(k, 2) untuk memvalidasi kelayakan seluruh sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah pasangan untuk k persamaan: k(k−1)/2</li>
    <li>Kolom pasangan, gcd, selisih |a_i − a_j|, status</li>
    <li>Berhenti seketika pada baris 'TIDAK' pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi sistem k persamaan memerlukan pemeriksaan paling banyak k(k−1)/2 pasangan modulus (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua pasangan (i, j) dengan i &lt; j. 2. Lewati pasangan dengan gcd = 1 (selalu selaras). 3. Uji d_{ij} | |a_i − a_j| bagi pasangan sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 4 modulus {4, 6, 9, 10}: hanya pasangan (4,6), (4,10), (6,9), (6,10) yang perlu dicek karena gcd(4,9)=gcd(9,10)=1. Latihan: cek keselarasan x ≡ 3 (mod 4), 1 (mod 6), 4 (mod 9), 7 (mod 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk k sangat besar, pengelompokan faktor prima lebih cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 subbab A ke prosedur audit praktis (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pasangan non-berurutan seperti (persamaan 1, persamaan 3).</p>
  </details>
  <details>
  <summary><h3>B. Mengidentifikasi kontradiksi tersembunyi melalui faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Menemukan konflik antar-syarat pada pangkat prima yang sama (misalnya x ≡ 1 mod 4 vs x ≡ 3 mod 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyaring kontradiksi antar-modulus berfaktor prima sama secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat lebih besar harus konsisten bila direduksi ke pangkat lebih kecil</li>
    <li>Syarat x ≡ 5 (mod 8) otomatis menuntut x ≡ 1 (mod 4)</li>
    <li>Penggabungan instan tanpa Euclid</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p^a | p^b (a ≤ b), maka x ≡ r_1 (mod p^a) dan x ≡ r_2 (mod p^b) selaras jika dan hanya jika r_2 ≡ r_1 (mod p^a) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil semua baris dengan faktor prima p. 2. Urutkan dari pangkat tertinggi ke terendah. 3. Pastikan nilai terbesar sesuai modulo tiap pangkat lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Syarat x ≡ 3 (mod 4) dan x ≡ 5 (mod 8): karena 5 mod 4 = 1 ≠ 3, keduanya langsung bertentangan. Sebaliknya x ≡ 3 (mod 4) dan x ≡ 7 (mod 8) selaras (7 mod 4 = 3) dan cukup ditulis x ≡ 7 (mod 8). Latihan: uji x ≡ 2 (mod 3) vs x ≡ 11 (mod 27).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau faktor prima tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung metode prime power splitting Bab 6 subbab B (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan kedua syarat mod 4 dan mod 8 lalu menggabungkannya dengan CRT klasik.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi syarat berlebih (redundant congruence)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa beberapa baris dalam sistem besar sering kali sudah terkandung sepenuhnya di dalam baris lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghapus persamaan berlebih untuk menyederhanakan sistem tanpa mengubah himpunan solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi syarat redundan</li>
    <li>Contoh: x ≡ 1 (mod 3) otomatis tercakup oleh x ≡ 7 (mod 6)</li>
    <li>Keuntungan: ukuran k mengecil sebelum CRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika m_j | m_i dan a_i ≡ a_j (mod m_j), maka persamaan ke-j redundan dan dapat dihapus (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada modulus yang membagi modulus lain. 2. Cek kecocokan sisanya. 3. Bila cocok, hapus modulus yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 2), x ≡ 1 (mod 3), x ≡ 7 (mod 6): karena 7 mod 2 = 1 dan 7 mod 3 = 1, dua baris pertama redundan sehingga seluruh sistem cukup x ≡ 1 (mod 6)! Latihan: sederhanakan x ≡ 2 (mod 3), x ≡ 3 (mod 4), x ≡ 11 (mod 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan cocok dulu sebelum menghapus (jika tidak cocok, sistem kosong!).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan input menuju Bab 8 dan Bab 14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus baris modulus kecil tanpa memeriksa kesesuaian sisanya.</p>
  </details>
  <details>
  <summary><h3>D. Menyarankan perubahan sisa minimal untuk memperbaiki sistem</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis perbaikan saat soal atau spesifikasi jadwal tidak selaras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan perubahan terkecil pada satu sisa a_j agar sistem menjadi selaras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi baris penyebab konflik</li>
    <li>Tentukan kelas sisa yang diwajibkan oleh baris lain</li>
    <li>Ubah a_j ke nilai terdekat di kelas sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem tak selaras sering dapat dipulihkan dengan menggeser satu nilai a_j sebesar selisih mod d_{ij} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan pasangan (i, j) yang gagal. 2. Pertahankan baris lainnya. 3. Ubah a_j agar memenuhi a_j ≡ a_i (mod d_{ij}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 6) dan x ≡ 4 (mod 9) (selaras mod 3), jika baris ketiga x ≡ 5 (mod 15) konflik (5≢1 mod 3), cukup ubah 5 menjadi 4 atau 7 mod 15. Latihan: perbaiki x ≡ 2 (mod 4) dan x ≡ 5 (mod 6) agar selaras.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbaikan minimal satu baris.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori konsistensi dengan perbaikan jadwal nyata (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kedua baris sekaligus padahal cukup menggeser satu baris.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat audit 4 sistem kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Menguji refleks pembaca membedakan sistem saling prima, selaras tak saling prima, redundan, dan bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan empat contoh sistem dengan tepat dalam waktu singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saling prima ⇒ selalu selaras</li>
    <li>Tak saling prima selaras ⇒ mod lcm</li>
    <li>Bertentangan ⇒ himpunan kosong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi awal yang akurat menghindari kesalahan fatal sebelum perhitungan CRT (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek saling prima. 2. Jika tidak, cek matriks pasangan dan pangkat prima. 3. Hapus baris redundan bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x ≡ 2 (mod 3), 2 (mod 4), 2 (mod 6) langsung teridentifikasi redundan pada mod 6 sehingga cukup x ≡ 2 (mod 12). Latihan: klasifikasikan tiga sistem pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kajian keselarasan menuju penerapan sisa berantai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 ke aplikasi Bab 8–10 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung rumus CRT tanpa tahap klasifikasi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penerapan pada sisa berantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan sistem kongruensi simultan pada masalah sisa berantai, pembagian bertingkat, dan rekonstruksi angka dari beberapa sisa.</p>
  <details>
  <summary><h3>A. Masalah pembagian berantai bertingkat (chained division)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah soal 'membagi x oleh 3 menyisakan 1, hasilnya dibagi 4 menyisakan 2' menjadi sistem CRT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun persamaan berantai dalam bentuk eksak x ≡ r (mod m_1m_2...).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel perantara q_1, q_2</li>
    <li>Substitusi mundur membentuk satu kongruensi</li>
    <li>Pemastian tidak salah urutan pembagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian berantai x = m_1q_1 + r_1 dengan q_1 = m_2q_2 + r_2 langsung menghasilkan x = m_1m_2q_2 + (m_1r_2 + r_1) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis setiap pembagian sebagai persamaan x = m_1q_1 + r_1. 2. Substitusikan q_1 dari langkah berikutnya. 3. Sederhanakan menjadi kongruensi tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x dibagi 3 sisa 1, hasil baginya dibagi 4 sisa 2, maka x = 3(4k + 2) + 1 = 12k + 7, yakni x ≡ 7 (mod 12). Latihan: teruskan bila hasil bagi kedua dibagi 5 sisa 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan CRT biasa karena sisa kedua dikenakan pada hasil bagi, bukan x asli.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat pembagian Buku 06 ke sistem bertingkat (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis syarat kedua langsung sebagai x ≡ 2 (mod 4) padahal berlaku pada q_1.</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi nilai besar dari sisa terhadap prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan teknik komputasi modern memecah perhitungan bilangan besar ke beberapa modulus prima kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekonstruksi bilangan 0..M−1 yang tidak diketahui dari tiga atau empat nilai sisanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan dasar aritmetika paralel</li>
    <li>Keunggulan mencegah overflow bilangan bulat</li>
    <li>Rekonstruksi akhir via CRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh hasil perkalian atau jumlah di bawah M = ∏ m_i dapat direkonstruksi tepat tanpa kehilangan satu bit pun (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan himpunan modulus prima kecil yang produknya melampaui batas hasil. 2. Hitung operasi di masing-masing modulus. 3. Gabungkan kembali dengan CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung 13 × 7 di bawah batas 105 = 3·5·7: mod 3 → 1×1=1; mod 5 → 3×2=1; mod 7 → 6×0=0. CRT memberi 70(1)+21(1)+15(0) = 91 (eksak!). Latihan: rekonstruksi 11 × 8 memakai modulus (3, 5, 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bilangan pecahan atau pembagian umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam wawasan komputasi dari Bab 2 subbab E (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih himpunan modulus yang produknya lebih kecil dari jawaban sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi penggabungan sisa pada kode kesalahan dan penyebaran beban</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran CRT dalam pembagian paket data ke server paralel dan protokol penjadwalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan alamat kunci tunggal dari indeks partisi di beberapa lapis sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi dua tingkat modulo m_1 dan m_2</li>
    <li>Jaminan tiap kunci jatuh di kombinasi unik</li>
    <li>Penggunaan praktis pada skema sharding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan k ↦ (k mod m_1, k mod m_2) menaruh seluruh kunci 0..m_1m_2−1 secara merata ke setiap kombinasi server bila gcd(m_1, m_2) = 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ukuran shard yang saling prima. 2. Petakan ID ke pasangan sisa. 3. Gunakan CRT untuk memulihkan ID asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lapis distribusi dengan 5 dan 7 wadah menampung 35 kombinasi unik sehingga setiap ID 0..34 memiliki posisi tersendiri. Latihan: cari ID di [0, 34] dengan alamat (3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; tidak membahas optimasi jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bilangan dengan rekayasa sistem dasar (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran shard yang sama (misalnya 4 dan 4) sehingga gagal mencakup kombinasi penuh.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung sisa pangkat besar terhadap modulus komposit</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan CRT sebagai alat ampuh mencari a^n mod 100, mod 77, atau mod 105.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah pangkat besar menjadi dua atau tiga pangkat kecil lalu menggabungkannya dengan CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah M ke faktor pangkat prima</li>
    <li>Hitung residu pangkat di masing-masing faktor</li>
    <li>Gabungkan menjadi satu jawaban mod M</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknik CRT memangkas eksponen siklus mod M menjadi siklus jauh lebih pendek pada tiap faktor prima (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan M. 2. Cari a^n mod masing-masing faktor. 3. Gabungkan kembali dengan CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 3^100 mod 77 (= 7×11): mod 7 → 3^6≡1 ⇒ 3^4≡4; mod 11 → 3^5≡1 ⇒ 3^0≡1. Cari x ∈ [0, 76] dengan x ≡ 4 (mod 7) dan x ≡ 1 (mod 11): 11k+1≡4 (mod 7) ⇒ 4k≡3 ⇒ k=6 ⇒ x = 67 (mod 77). Latihan: hitung 2^100 mod 35.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Fermat/Euler mempercepat langkah pangkat di Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 16 ke CRT penuh (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah satu pangkat kecil meleset sehingga merusak seluruh hasil CRT.</p>
  </details>
  <details>
  <summary><h3>E. Latihan singkat membedakan sisa berantai vs CRT biasa</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian siswa membedakan kalimat 'dibagi 5 sisanya 3' dari 'hasilnya dibagi 5 sisanya 3'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan dua jenis narasi dengan tepat tanpa tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa pada x asli ⇒ CRT</li>
    <li>Sisa pada hasil bagi sebelumnya ⇒ substitusi berantai</li>
    <li>Cek jawaban akhir ke tiap kalimat soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan satu kata ('bilangan itu' vs 'hasil baginya') menghasilkan dua sistem matematika berbeda total (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Garis bawahi subjek kalimat setiap syarat. 2. Pilih CRT bila semua subjek adalah x; pilih berantai bila merujuk hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 'x dibagi 3 sisa 1, lalu x dibagi 4 sisa 2', x ≡ 10 (mod 12). Untuk 'x dibagi 3 sisa 1, lalu hasilnya dibagi 4 sisa 2', x ≡ 7 (mod 12). Latihan: bandingkan hasil kedua jenis narasi pada pembagi 5 dan 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup aplikasi sisa berantai menuju Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan penerjemahan soal Bab 9 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan CRT langsung pada soal yang jelas berpola pembagian berantai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menyusun soal sisa menjadi sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan soal cerita panjang berbahasa alami menjadi sistem kongruensi siap hitung.</p>
  <details>
  <summary><h3>A. Kamus frasa soal cerita ke notasi kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh variasi redaksi umum ('bersisa r', 'kurang k', 'habis dibagi', 'berlebih r') ke x ≡ a (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah empat jenis kalimat cerita menjadi baris kongruensi yang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Habis dibagi m' ⇒ x ≡ 0 (mod m)</li>
    <li>'Kurang k untuk penuh m' ⇒ x ≡ m − k (mod m)</li>
    <li>'Berlebih r di atas kelipatan m' ⇒ x ≡ r (mod m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap frasa pembagian harus dinormalisasi ke residu tak negatif 0 ≤ a_i &lt; m_i sebelum masuk tabel CRT (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi modulus m_i (ukuran kelompok). 2. Identifikasi tanda (lebih vs kurang). 3. Ubah ke residu 0..m_i−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Frasa 'dikelompokkan per 8 kurang 3 orang' langsung ditulis x ≡ −3 ≡ 5 (mod 8). Latihan: ubah lima frasa pengelompokan siswa ke sistem kongruensi baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup batasan rentang akhir (dibahas pada Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Buku 06 Bab 15 subbab A ke banyak baris sekaligus (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'kurang 3 mod 8' sebagai x ≡ 3 (mod 8).</p>
  </details>
  <details>
  <summary><h3>B. Menangani kondisi tambahan berupa 'kelipatan c' di luar sisa</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan syarat 'dan jumlah total merupakan kelipatan 7' sebagai baris x ≡ 0 (mod 7).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambah baris nol secara tepat dan memeriksa apakah ia saling prima dengan modulus lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelipatan c sama dengan sisa 0 mod c</li>
    <li>Gunakan sebagai baris terakhir (atau pertama bila c besar)</li>
    <li>Sangat memudahkan bila digabung substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat 'x kelipatan c' tepat merupakan kongruensi x ≡ 0 (mod c) sehingga dapat langsung diintegrasikan ke dalam sistem (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan x ≡ 0 (mod c) ke sistem. 2. Jadikan x = ck sebagai titik awal substitusi untuk menghemat hitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam teka-teki klasik telur: dibagi 2,3,4,5,6 selalu sisa 1, dan habis dibagi 7 ⇒ x ≡ 1 (mod 60) dan x ≡ 0 (mod 7) → x = 60k + 1 ≡ 0 (mod 7) ⇒ 4k ≡ 6 ⇒ k = 5 ⇒ x = 301! Latihan: selesaikan bila diganti habis dibagi 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat kelipatan linier.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat membantu soal cerita Bab 15 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendaftar puluhan angka habis dibagi 7 secara acak tanpa menulis mod 60 terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali soal dengan dua variabel atau syarat pergeseran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara merapikan soal seperti 'jika ditambah 2 lalu dibagi 5 bersisa 4'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan x + c ≡ r (mod m) menjadi bentuk baku x ≡ r − c (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pindahkan konstanta penggeser c ke ruas kanan</li>
    <li>Reduksi (r − c) mod m ke rentang 0..m−1</li>
    <li>Uji kembali kalimat asli dengan satu angka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran awal x + c ≡ r (mod m) setara langsung dengan x ≡ (r − c) mod m (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan sesuai urutan kalimat soal. 2. Isolasi x di ruas kiri. 3. Reduksi konstanta kanan mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat 'jika 2 buku ditambahkan lalu dibagi 5 tersisa 4' menjadi x + 2 ≡ 4 (mod 5) ⇒ x ≡ 2 (mod 5). Latihan: ubah 'jika dikurangi 3 lalu dibagi 7 tersisa 1' ke bentuk baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ada faktor pengali (2x + 1 ≡ 3), selesaikan dulu memakai metode Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah tanda sebelum memasuki CRT (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan +2 ke kanan tanpa mengubah tanda menjadi −2.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun sistem dari masalah selisih atau sisa sama</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan penyederhanaan instan saat beberapa kelompok sama-sama bersisa r atau kurang k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum 4–5 kalimat menjadi 2 baris ringkas menggunakan KPK.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan semua pembagi bersisa sama</li>
    <li>Ambil KPK dari kelompok tersebut</li>
    <li>Gabungkan sisa baris lain dengan CRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan seluruh baris bersisa identik menjadi satu modulus lcm memangkas ukuran sistem secara drastis (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai baris dengan sisa atau kekurangan sama. 2. Satukan menjadi satu kongruensi mod lcm. 3. Lanjutkan dengan CRT biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada teka-teki telur (mod 2,3,4,5,6 sisa 1; mod 7 sisa 0), lima kalimat pertama menyusut menjadi satu baris x ≡ 1 (mod 60)! Latihan: ringkas 4 syarat 'sisa 3 untuk 4, 6, 8 dan sisa 2 untuk 5'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan tanda sama persis (sisa +1 semua, bukan campur +1 dan −1).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 Bab 7 subbab C dengan CRT (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x ≡ 1 (mod 4) dan x ≡ 3 (mod 6) bersisa sama (padahal tidak).</p>
  </details>
  <details>
  <summary><h3>E. Audit kesesuaian model dengan narasi sebelum menghitung</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pembaca memeriksa kembali bahwa setiap baris benar-benar sesuai bunyi soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan translasi sejak awal sebelum melakukan hitungan CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baca ulang tiap kalimat terhadap baris kongruensi</li>
    <li>Pastikan modulus dan sisa tidak tertukar</li>
    <li>Verifikasi bahwa sisa &lt; modulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Translasi akurat adalah syarat mutlak karena solusi matematis benar untuk model salah tetap menjawab salah (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek a_i &lt; m_i pada setiap baris. 2. Cek apakah kata 'lebih' dan 'kurang' diterjemahkan tepat. 3. Baru jalankan perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika soal menyebut 'sisa 5 saat dibagi 4', itu bukan kongruensi kanonik — koreksi ke sisa 1 atau cek salah baca! Latihan: audit tiga model sistem buatan teman.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup tahap pemodelan menuju pembatasan rentang Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin soal cerita Bab 15 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dengan teliti namun pada sistem yang salah baca dari soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran solusi terbesar di bawah batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pencarian solusi terbesar ≤ B, terkecil ≥ A, dan banyaknya solusi dalam rentang [A, B] dari hasil CRT x ≡ x₀ (mod L).</p>
  <details>
  <summary><h3>A. Mencari solusi terbesar yang kurang dari atau sama dengan B</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembulatan bawah pada x = Lt + x₀ ≤ B agar tidak meleset satu kelipatan L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung solusi terbesar ≤ B secara eksak untuk batas B besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus t_max = ⌊(B − x₀)/L⌋</li>
    <li>Substitusi balik x_max = L·t_max + x₀</li>
    <li>Perbedaan batas '&lt; B' vs '≤ B'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi terbesar dari x ≡ x₀ (mod L) yang tidak melebihi B adalah x_max = x₀ + L·⌊(B − x₀)/L⌋ (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila syarat ketat '&lt; B', ganti B dengan B − 1. 2. Hitung t_max = ⌊(B − x₀)/L⌋. 3. Evaluasi x₀ + L·t_max.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 23 (mod 105) dengan syarat x &lt; 1000 (gunakan B = 999): t_max = ⌊976/105⌋ = 9, sehingga x_max = 23 + 9(105) = 968. Latihan: cari solusi terbesar &lt; 500 bagi x ≡ 78 (mod 280).</p>
  <h4>Batas Cakupan</h4>
  <p>Periksa bahwa x_max masih memenuhi batas bawah soal (misalnya &gt; 0).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Buku 07 Bab 8 ke modulus CRT (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan (B − x₀)/L ke atas sehingga nilai x melewati batas B.</p>
  </details>
  <details>
  <summary><h3>B. Mencari solusi terkecil yang lebih dari atau sama dengan A</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembulatan atas untuk menemukan kejadian pertama sesudah batas bawah A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung solusi terkecil ≥ A secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus t_min = ⌈(A − x₀)/L⌉</li>
    <li>Substitusi x_min = L·t_min + x₀</li>
    <li>Kasus khusus x₀ ≥ A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi terkecil dari x ≡ x₀ (mod L) yang minimal bernilai A adalah x_min = x₀ + L·⌈(A − x₀)/L⌉ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila syarat ketat '&gt; A', ganti A dengan A + 1. 2. Hitung t_min = ⌈(A − x₀)/L⌉. 3. Evaluasi x₀ + L·t_min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 23 (mod 105) yang &gt; 500 (A = 501): t_min = ⌈478/105⌉ = 5, sehingga x_min = 23 + 5(105) = 548. Latihan: cari solusi terkecil ≥ 1000 bagi x ≡ 52 (mod 105).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan lupa kasus saat x₀ sendiri sudah memenuhi ≥ A.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan floor alih-alih ceil untuk batas bawah.</p>
  </details>
  <details>
  <summary><h3>C. Mencari bilangan n-digit terbesar dan terkecil</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan subbab A dan B pada rentang khusus 3-digit [100, 999] atau 4-digit [1000, 9999].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan bilangan 3-digit atau 4-digit terbesar dan terkecil yang memenuhi sistem CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang 3-digit: [100, 999]</li>
    <li>Rentang 4-digit: [1000, 9999]</li>
    <li>Hitung sekaligus banyaknya solusi n-digit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah 'bilangan k-digit' cukup menerapkan batas [10^{k−1}, 10^k − 1] pada solusi umum x ≡ x₀ (mod L) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan A = 10^{k−1} dan B = 10^k − 1. 2. Cari t_min dan t_max. 3. Hitung x_min, x_max, dan jumlah t_max − t_min + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 23 (mod 105) 3-digit [100, 999]: t_min = ⌈77/105⌉ = 1 (x = 128), t_max = ⌊976/105⌋ = 9 (x = 968), total 9 bilangan 3-digit. Latihan: cari bilangan 4-digit terkecil yang memenuhi x ≡ 52 (mod 105).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan L lebih kecil dari lebar rentang agar minimal satu solusi ada.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi variasi soal paling umum pada kompetisi (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 1000 sebagai bilangan 3-digit terbesar.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan 'x = 0' dan 'solusi lebih kecil dari syarat'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan mengambil x₀ langsung tanpa memeriksa konteks fisik soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyaring x₀ terhadap kewajaran nyata seperti jumlah barang positif atau tahun berjalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan x₀ = 0 harus diganti L</li>
    <li>Cek syarat tersirat ('lebih dari satu kotak')</li>
    <li>Verifikasi batas atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap solusi matematis x₀ mod L wajib dievaluasi kembali terhadap domain kontekstual soal cerita (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setelah menemukan x₀ ∈ [0, L−1], baca ulang pertanyaan ('terkecil positif', 'lebih dari 100', 'paling banyak 500'). 2. Geser t hingga tepat masuk domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem dengan x ≡ 0 (mod 60), jumlah barang positif terkecil adalah 60, bukan 0. Latihan: tentukan nilai yang sah bila soal menyatakan 'terdapat lebih dari 100 butir telur'.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan interpretasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi jawaban akhir Bab 15 dan 18 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis hasil residu kanonik tanpa mengecek batas cerita.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat menyimpulkan banyak solusi tanpa mendaftar</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat refleks menghitung t_max − t_min + 1 pada berbagai rentang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjawab pertanyaan 'ada berapa bilangan' dengan presisi 100%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tepi saat A atau B tepat menjadi solusi</li>
    <li>Hati-hati bila t_max &lt; t_min (0 solusi)</li>
    <li>Cek silang dengan perkiraan K/L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya solusi di [A, B] selalu max(0, t_max − t_min + 1) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung t_min dan t_max. 2. Pastikan bila t_max &lt; t_min jawabannya 0. 3. Hitung selisih lalu tambah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 78 (mod 280) di [100, 200]: t_min = ⌈22/280⌉ = 1, t_max = ⌊122/280⌋ = 0 ⇒ karena t_max &lt; t_min, ada tepat 0 solusi! Latihan: hitung untuk [1, 1000] pada x ≡ 78 (mod 280).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 menuju tabel langkah Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan taksiran Bab 16 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 0 − 1 + 1 = 0 kebetulan benar namun gagal pada kasus selisih lebih negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel langkah sisa cina</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan ringkasan satu halaman alur langkah, tabel bobot tetap populer, serta panduan keputusan cepat CRT.</p>
  <details>
  <summary><h3>A. Diagram alur lengkap sistem kongruensi simultan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kasus saling prima dan tidak saling prima dalam satu bagan langkah standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengikuti alur penyelesaian bebas celah dari pembacaan soal sampai verifikasi akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: ubah ke bentuk baku x ≡ a_i (mod m_i)</li>
    <li>Langkah 2: cek saling prima atau matriks konsistensi</li>
    <li>Langkah 3–5: CRT/substitusi, batas rentang, verifikasi seluruh k baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur baku mencegah pemakaian rumus CRT klasik pada sistem tak saling prima atau tak konsisten (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Standarkan tiap baris. 2. Cek apakah pairwise coprime. 3. Jika ya, pakai bobot e_i atau substitusi; jika tidak, uji konsistensi dulu lalu pakai prime splitting/substitusi. 4. Sesuaikan rentang. 5. Substitusikan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penelusuran alur untuk x ≡ 1 (mod 6), x ≡ 3 (mod 10), x ≡ 7 (mod 9): modulus tidak saling prima → uji konsistensi (gcd(6,10)=2 dengan 1≡3; gcd(6,9)=3 dengan 1≡7) → pecah ke faktor prima (mod 2: 1, mod 5: 3, mod 9: 7) → solusi unik x ≡ 43 (mod 90). Latihan: telusuri jalur alur yang sama untuk sistem {6, 10, 15} dengan sisa (1, 1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sistem &gt; 5 baris, gunakan skrip Python/kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh Bab 1–10 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkahi pemeriksaan pairwise coprime.</p>
  </details>
  <details>
  <summary><h3>B. Tabel bobot tetap (e_1, ..., e_k) untuk kombinasi modulus umum</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun vektor bobot siap pakai bagi himpunan modulus yang paling sering muncul dalam soal dan ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan vektor bobot dari tabel dan memverifikasinya dengan uji jumlah ≡ 1 (mod M).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>{3, 5, 7} → M = 105, e = (70, 21, 15)</li>
    <li>{3, 4, 5} → M = 60, e = (40, 45, 36)</li>
    <li>{5, 7, 8} → M = 280, e = (56·1, 40·3, 35·3) = (56, 120, 105).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris tabel selalu memenuhi Σ e_i ≡ 1 (mod M), e_i ≡ 1 (mod m_i), dan e_i ≡ 0 (mod m_j) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih baris modulus yang cocok. 2. Hitung x ≡ Σ a_i·e_i (mod M). 3. Uji satu baris untuk memastikan tidak salah ketik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada {3, 4, 5} (M = 60): e = (40, 45, 36), cek 40+45+36 = 121 ≡ 1 (mod 60). Latihan: uji vektor {5, 7, 8} M = 280 dengan mencari y_i dari 56 mod 5 (=1→1), 40 mod 7 (=5→3), 35 mod 8 (=3→3).</p>
  <h4>Batas Cakupan</h4>
  <p>Cek selalu setiap bobot yang disalin sebelum dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung latihan cepat Bab 13–14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin bobot tanpa memverifikasi jumlahnya ≡ 1 (mod M).</p>
  </details>
  <details>
  <summary><h3>C. Tabel pemecahan kasus: saling prima vs tak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keduanya dari syarat, modulus hasil, jumlah solusi, dan metode terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode yang paling sesuai tanpa tertukar antara M = ∏ m_i dan L = lcm(m_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat eksistensi selalu ada vs gcd | selisih</li>
    <li>Modulus akhir M = ∏ m_i vs L = lcm</li>
    <li>Contoh pembanding langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CRT klasik adalah kasus khusus CRT diperumum ketika seluruh gcd(m_i, m_j) = 1 sehingga lcm = ∏ m_i (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa pairwise coprime. 2. Baca kolom yang sesuai untuk menentukan rumus modulus dan langkah uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Trio {3, 5, 7} selalu bersolusi mod 105, sedangkan trio {6, 9, 15} harus diuji mod 3 dan mod 5 serta bersolusi mod 90 bila konsisten. Latihan: klasifikasikan {4, 7, 11} dan {4, 6, 11}.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan teoretis siap cetak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai produk mentah pada kolom kanan untuk sistem tak saling prima.</p>
  </details>
  <details>
  <summary><h3>D. Tabel uji cepat kesalahan angka pada CRT</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan empat tes kilat untuk mendeteksi salah hitung di tengah tabel CRT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit pengerjaan CRT dalam 10 detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tes 1: e_i mod m_i = 1</li>
    <li>Tes 2: Σ e_i mod M = 1</li>
    <li>Tes 3–4: x akhir mod m_i = a_i dan 0 ≤ x &lt; L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Σ e_i ≡ 1 (mod M) mampu menangkap hampir seluruh kesalahan pencarian invers y_i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Begitu mendapat e_i, cek e_i mod m_i = 1. 2. Jumlahkan semua e_i mod M harus 1. 3. Di akhir, substitusi x ke semua k baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika untuk {3, 5, 7} seseorang mendapat bobot (35, 21, 15), jumlahnya 71 ≢ 1 (mod 105) sehingga langsung ketahuan y_1 kurang dikali 2! Latihan: periksa tabel bobot yang mengandung kesalahan pada {3, 4, 5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan substitusi akhir pada soal cerita.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan aritmetika sebelum katalog Bab 12 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek Σ e_i ≡ 1 (mod M).</p>
  </details>
  <details>
  <summary><h3>E. Panduan memilih substitusi vs tabel bobot CRT</h3></summary>
  <p><strong>Catatan:</strong> Memberi aturan praktis kapan memakai masing-masing metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari pemborosan waktu saat ujian maupun tugas pemrograman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1 soal 2–3 modulus: substitusi</li>
    <li>Banyak soal modulus sama: bobot tetap e_i</li>
    <li>Modulus tak saling prima besar: substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode adaptif memberi kecepatan dan akurasi terbaik (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah soal dan modulus. 2. Pilih substitusi untuk kasus tunggal kecil. 3. Pilih bobot e_i untuk penggunaan berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengerjakan 5 soal mod (3, 5, 7) berturut-turut jauh lebih cepat dengan (70, 21, 15) daripada mengulang 5 kali substitusi. Latihan: pilih metode paling hemat untuk tiga skenario.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab referensi tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki Bab 12–14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Terpaku pada satu metode untuk semua ukuran masalah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sisa cina</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima kesalahan paling fatal saat menerapkan Teorema Sisa Cina beserta contoh tandingan dan solusinya.</p>
  <details>
  <summary><h3>A. Memakai rumus CRT klasik saat modulus tidak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan langsung M_i = M/m_i ketika ada faktor bersama antar-modulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi mengapa invers y_i = M_i⁻¹ mod m_i tidak akan pernah ada saat pairwise coprime gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>gcd(M_i, m_i) &gt; 1 membuat invers tak ada</li>
    <li>Salah memakai M = ∏ m_i bukan lcm</li>
    <li>Solusi: prime splitting atau substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada pasangan (m_i, m_j) dengan gcd &gt; 1, maka gcd(M_i, m_i) ≥ gcd(m_i, m_j) &gt; 1 sehingga invers y_i mustahil ada (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hentikan rumus CRT klasik jika ada satu saja pasangan dengan gcd &gt; 1. 2. Uji konsistensi. 3. Pindah ke Bab 6 subbab B atau C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada {6, 10}, M_1 = 10 sehingga gcd(10, 6) = 2 ≠ 1 — invers tidak ada. Latihan: jelaskan mengapa {6, 10, 15} juga tidak punya invers M_i mod m_i.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh k ≥ 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1 subbab B dan Bab 6 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa mencari invers M_i padahal FPB bukan 1.</p>
  </details>
  <details>
  <summary><h3>B. Mencari invers M_i terhadap modulus M alih-alih m_i</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan indeks modulus yang sering membuat perhitungan buntu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan invers selalu dicari sebagai M_i·y_i ≡ 1 (mod m_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah: M_i·y_i ≡ 1 (mod M) (mustahil karena M_i | M!)</li>
    <li>Benar: M_i·y_i ≡ 1 (mod m_i)</li>
    <li>Alasan: gcd(M_i, M) = M_i &gt; 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena M_i adalah pembagi M, invers M_i tidak pernah ada mod M; invers selalu dicari modulo m_i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis eksplisit '(mod m_i)' saat menghitung y_i. 2. Reduksi M_i terlebih dahulu modulo m_i sebelum mencari y_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk {3, 5, 7} dan M_1 = 35, cari invers 35 mod 3 (= 2 mod 3 → y_1 = 2), bukan 35 mod 105! Latihan: periksa langkah y_2 pada {3, 4, 5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan notasi paling umum bagi pemula CRT.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 3 subbab A (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara huruf kapital M dan huruf kecil m_i.</p>
  </details>
  <details>
  <summary><h3>C. Mengira 'tidak ada solusi' hanya dicek pada dua baris pertama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh tiga baris di mana pasangan (1,2) dan (2,3) lolos tetapi (1,3) gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek seluruh C(k, 2) pasangan agar tidak melewatkan kontradiksi tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat 'selaras berpasangan' tidak transitif otomatis pada modulus berbeda</li>
    <li>Contoh: (4, 5) dan (5, 6) lolos tetapi (4, 6) gagal</li>
    <li>Wajib cek matriks segitiga atas Bab 7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada k ≥ 3, konsistensi baris (1,2) dan (2,3) belum menjamin baris (1,3) konsisten (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji seluruh k(k−1)/2 pasangan. 2. Khususnya periksa semua pasangan dengan gcd &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 4), x ≡ 2 (mod 5), x ≡ 2 (mod 6): pasangan (4,5) dan (5,6) keduanya coprime (lolos!), namun pasangan (4,6) memberi 1 ≢ 2 (mod 2) — sistem kosong! Latihan: cari satu contoh lain dengan tiga modulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi bukti pentingnya Bab 7 subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian audit sistem (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gcd(m_1, m_2)=1 dan gcd(m_2, m_3)=1 menjamin gcd(m_1, m_3)=1.</p>
  </details>
  <details>
  <summary><h3>D. Lupa menyederhanakan koefisien a_i ≠ 1 pada tiap baris</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akibat fatal memasukkan b_i langsung sebagai sisa x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan setiap baris sudah berbentuk x ≡ r_i (mod m_i) sebelum CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh salah: 2x ≡ 1 (mod 3) langsung ditulis a_1 = 1</li>
    <li>Perbaikan: x ≡ 2 (mod 3) sehingga a_1 = 2</li>
    <li>Uji substitusi akhir langsung menangkap kesalahan ini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus CRT Σ a_i·M_i·y_i hanya sah ketika seluruh baris telah dinormalisasi menjadi x ≡ a_i (mod m_i) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa koefisien depan x di setiap baris. 2. Bila bukan 1, selesaikan dulu dengan Buku 07. 3. Baru gabungkan dengan CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2x ≡ 1 (mod 3) dan x ≡ 2 (mod 5), memakai a_1 = 1 memberi x ≡ 7 (padahal 2×7=14≡2≠1 mod 3). Dengan normalisasi x ≡ 2 (mod 3), didapat x ≡ 2 (mod 15) — benar! Latihan: perbaiki sistem 3x ≡ 1 (mod 4) dan 2x ≡ 3 (mod 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Termasuk memeriksa apakah ada baris tunggal yang memang tak bersolusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 subbab C dengan disiplin eksekusi (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar konstanta ruas kanan b_i dengan nilai residu x.</p>
  </details>
  <details>
  <summary><h3>E. Lupa mengurangi total akhir mod L atau salah pilih solusi domain</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kewajiban mereduksi Σ a_i·M_i·y_i ke [0, L−1] lalu menyesuaikannya dengan rentang soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan hasil akhir berada di rentang yang benar dan lolos cek semua k persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil jumlah awal biasanya jauh lebih besar dari M</li>
    <li>Reduksi mod L wajib</li>
    <li>Cek syarat positif/maksimal/minimal dari soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban baku sistem kongruensi simultan selalu berbentuk x ≡ r (mod L) dengan 0 ≤ r &lt; L sebelum disesuaikan ke batas soal (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sisa total penjumlahan dibagi L. 2. Baca ulang rentang yang diminta soal cerita. 3. Substitusikan nilai akhir ke seluruh persamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem Sun Zi, jumlah awal 233 adalah solusi sah tetapi belum direduksi; bentuk kanoniknya adalah 23 (mod 105). Latihan: reduksi 587 ke rentang baku mod 105.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup katalog kesalahan sebelum rangkaian latihan Bab 13–14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12 ke latihan Bab 13 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan 233 sebagai 'solusi terkecil positif' untuk mod 105.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan dua modulus</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terhitung sistematis untuk seluruh sistem dua kongruensi, baik saling prima maupun tidak saling prima.</p>
  <details>
  <summary><h3>A. Latihan dua modulus saling prima dengan substitusi</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan dan ketelitian menyelesaikan sistem dua persamaan dengan substitusi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan lima pasangan kongruensi saling prima secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari modulus lebih besar</li>
    <li>Substitusikan ke modulus lebih kecil</li>
    <li>Verifikasi kedua sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua modulus saling prima selalu menghasilkan satu solusi unik modulo m_1·m_2 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x = m_1k + a_1. 2. Substitusikan ke baris 2. 3. Selesaikan k dan hitung x mod (m_1m_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan x ≡ 3 (mod 5) dan x ≡ 4 (mod 9): x = 9k + 4 ≡ 3 (mod 5) ⇒ 4k ≡ 4 ⇒ k ≡ 1 (mod 5) ⇒ x = 13 (mod 45). Latihan: selesaikan x ≡ 2 (mod 7) dan x ≡ 5 (mod 11), serta x ≡ 1 (mod 4) dan x ≡ 3 (mod 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua baris bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3 subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi hasil akhir terhadap modulus pertama.</p>
  </details>
  <details>
  <summary><h3>B. Latihan dua modulus dengan metode rumus konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan rumus x ≡ a_1m_2y_1 + a_2m_1y_2 (mod m_1m_2) sebagai pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi yang sama dengan subbab A memakai rumus CRT langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari m_2⁻¹ mod m_1 dan m_1⁻¹ mod m_2</li>
    <li>Jumlahkan kedua suku</li>
    <li>Reduksi mod m_1m_2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k = 2 saling prima, rumus CRT sangat ringkas: x ≡ a_1m_2(m_2⁻¹ mod m_1) + a_2m_1(m_1⁻¹ mod m_2) (mod m_1m_2) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari kedua invers kecil. 2. Hitung jumlah kedua suku. 3. Reduksi mod m_1m_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 3 (mod 5) dan x ≡ 4 (mod 9): 9⁻¹ mod 5 = 4, 5⁻¹ mod 9 = 2 → x ≡ 3(9)(4) + 4(5)(2) = 108 + 40 = 148 ≡ 13 (mod 45). Latihan: ulangi untuk x ≡ 2 (mod 7), 5 (mod 11).</p>
  <h4>Batas Cakupan</h4>
  <p>Konfirmasi kecocokan dengan substitusi.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan dua metode Bab 3 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara a_1 dengan a_2 saat mengalikan m_2·y_1.</p>
  </details>
  <details>
  <summary><h3>C. Latihan dua modulus tidak saling prima (konsisten dan kosong)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyaringan FPB dan penentuan modulus lcm pada pasangan tak saling prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan dan menyelesaikan empat pasangan dua modulus ber-gcd &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung d = gcd(m_1, m_2)</li>
    <li>Cek d | (a_2 − a_1)</li>
    <li>Nyatakan hasil mod lcm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila d | (a_2 − a_1), solusi unik muncul modulo lcm(m_1, m_2) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji konsistensi mod d. 2. Bila lolos, substitusi x = m_1k + a_1. 3. Nyatakan mod lcm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 6) dan x ≡ 7 (mod 10): d = 2, 2 | 6 (lolos) ⇒ x ≡ 7 (mod 30). Pada x ≡ 2 (mod 4) dan x ≡ 5 (mod 6): d = 2, 2 ∤ 3 ⇒ ∅. Latihan: uji dan selesaikan x ≡ 5 (mod 12) dan x ≡ 11 (mod 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat pula dicek dengan pemecahan pangkat prima.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis mod 60 untuk sistem mod 6 dan mod 10.</p>
  </details>
  <details>
  <summary><h3>D. Latihan memecah satu kongruensi mod 100 atau 77 menjadi dua</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan memakai CRT untuk menghitung dua angka terakhir atau menyelesaikan persamaan mod besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung x mod 100 dari hasil mod 4 dan mod 25.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mod 4 dan mod 25 saling prima</li>
    <li>Gunakan x = 25k + r_{25}</li>
    <li>Cari k agar cocok mod 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 100 = 4 × 25, setiap sisa mod 100 ditentukan tunggal oleh pasangannya di mod 4 dan mod 25 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari r_4 dan r_{25}. 2. Substitusi x = 25k + r_{25} ≡ r_4 (mod 4). 3. Hitung x dalam 00..99.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x ≡ 0 (mod 4) dan x ≡ 2 (mod 25): 25k + 2 ≡ 0 (mod 4) → k ≡ 2 (mod 4) ⇒ x = 52 (mod 100). Latihan: cari dua angka terakhir bila x ≡ 1 (mod 4) dan x ≡ 7 (mod 25).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung pada Buku 06 Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 4 subbab B dengan latihan (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menulis nol depan bila hasil mod 100 kurang dari 10.</p>
  </details>
  <details>
  <summary><h3>E. Latihan dua persamaan dengan koefisien bukan 1</h3></summary>
  <p><strong>Catatan:</strong> Melatih reduksi Buku 07 sebelum menggabungkan dua kongruensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem ax ≡ b (mod m_1) dan cx ≡ d (mod m_2) dari awal hingga akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi tiap baris</li>
    <li>Cek konsistensi hasil normalisasi</li>
    <li>Gabungkan menjadi satu kongruensi mod lcm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi wajib selesai pada kedua baris sebelum tahap penggabungan CRT (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan masing-masing baris memakai Buku 07. 2. Gabungkan dua kongruensi standar. 3. Uji langsung ke persamaan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3x ≡ 2 (mod 5) dan 2x ≡ 3 (mod 7): menjadi x ≡ 4 (mod 5) dan x ≡ 5 (mod 7) → x ≡ 19 (mod 35). Cek: 3(19)=57≡2 mod 5, 2(19)=38≡3 mod 7. Latihan: selesaikan 2x ≡ 3 (mod 5) dan 4x ≡ 1 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup latihan dua modulus menuju tiga modulus Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji hasil akhir ke persamaan hasil reduksi tanpa menguji ke persamaan awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan tiga modulus</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur menyelesaikan sistem tiga kongruensi simultan memakai bobot tetap, substitusi, dan prime splitting.</p>
  <details>
  <summary><h3>A. Latihan sistem mod (3, 5, 7) dengan bobot (70, 21, 15)</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran luar biasa pada sistem tiga modulus paling terkenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan empat sistem mod (3, 5, 7) dalam satu menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan x ≡ 70a_1 + 21a_2 + 15a_3 (mod 105)</li>
    <li>Manfaatkan residu negatif −35 untuk 70</li>
    <li>Uji hasil ke ketiga modulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh kombinasi (a_1, a_2, a_3) menghasilkan satu solusi unik di {0..104} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai (a_1, a_2, a_3). 2. Evaluasi Σ a_i·e_i. 3. Reduksi ke [0, 104].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = (2, 4, 1): x ≡ 2(70) + 4(21) + 1(15) = 239 ≡ 29 (mod 105). Cek: 29 mod 3=2, mod 5=4, mod 7=1. Latihan: selesaikan a = (1, 3, 5) dan a = (0, 2, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus modulus (3, 5, 7).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 subbab A (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi hasil akhir mod 105.</p>
  </details>
  <details>
  <summary><h3>B. Latihan substitusi berurutan pada {4, 7, 9} dan {5, 7, 8}</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur dua tahap substitusi pada trio modulus lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem dengan M = 252 dan M = 280 secara rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan modulus terbesar ke terkecil</li>
    <li>Catat modulus gabungan sementara (m_1m_2)</li>
    <li>Verifikasi semua 3 sisa akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi terurut mencegah angka besar dan mudah diaudit per langkah (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x = m_1k + a_1. 2. Substitusi ke baris 2 untuk mendapat x = m_1m_2t + r_{12}. 3. Substitusi ke baris 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 3 (mod 5), 1 (mod 7), 6 (mod 8): diperoleh x ≡ 78 (mod 280). Latihan: selesaikan x ≡ 1 (mod 4), 3 (mod 7), 2 (mod 9) (M = 252).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu menghafal bobot untuk tiap trio baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 subbab B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memperbarui modulus sementara pada tahap kedua.</p>
  </details>
  <details>
  <summary><h3>C. Latihan sistem tiga modulus tak saling prima via prime splitting</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan ke faktor pangkat prima dan penghapusan syarat redundan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem tiga kongruensi seperti {6, 9, 15} atau {4, 6, 10}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uraikan ke basis prima {2, 3, 5, ...}</li>
    <li>Pastikan semua syarat per prima konsisten</li>
    <li>Gabungkan pangkat tertinggi per prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prime splitting selalu mengubah sistem konsisten tak saling prima ke CRT klasik (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah setiap baris ke pangkat prima. 2. Cek kecocokan per prima. 3. Ambil pangkat tertinggi lalu jalankan CRT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 1 (mod 6), x ≡ 4 (mod 9), x ≡ 7 (mod 15): menjadi x ≡ 1 (mod 2), x ≡ 4 (mod 9), x ≡ 2 (mod 5) → M = 90 → x ≡ 67 (mod 90). Latihan: selesaikan x ≡ 3 (mod 4), x ≡ 5 (mod 6), x ≡ 1 (mod 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika satu basis prima bertentangan, nyatakan sistem kosong.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab B (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil pangkat prima kecil alih-alih pangkat tertinggi saat menggabung.</p>
  </details>
  <details>
  <summary><h3>D. Latihan jalan pintas dua sisa sama / kurang k sama</h3></summary>
  <p><strong>Catatan:</strong> Melatih kejelian menggabungkan dua baris sekaligus sebelum menyelesaikan baris ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memangkas waktu kerja sistem 3 baris menjadi cukup 1 kali substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi residu positif sama atau negatif sama</li>
    <li>Gabung jadi mod lcm</li>
    <li>Selesaikan sisa 2 baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua baris dengan sisa sama mod m_1 dan m_2 langsung menyatu menjadi mod lcm(m_1, m_2) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai kesamaan r_i atau m_i − r_i. 2. Satukan keduanya. 3. Selesaikan baris terakhir dengan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 4 (mod 5), x ≡ 7 (mod 8), x ≡ 2 (mod 9): perhatikan baris 1 dan 2 sama-sama ≡ −1! Jadi x ≡ −1 (mod 40) ⇒ x = 40k − 1 ≡ 2 (mod 9) ⇒ 4k ≡ 3 ⇒ k = 3 ⇒ x = 119 (mod 360). Latihan: selesaikan x ≡ 2 (mod 5), 2 (mod 7), 4 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat efektif untuk soal olimpiade.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 subbab D (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengenali bahwa 4 mod 5 dan 7 mod 8 sama-sama bernilai −1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menulis jawaban dalam rentang tertentu (terkecil &amp; terbesar)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan penyelesaian tiga modulus dengan pembatasan interval [A, B].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan solusi terkecil &gt; 100 dan terbesar &lt; 1000 dari hasil CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung solusi baku r mod L</li>
    <li>Gunakan ceil untuk batas bawah dan floor untuk batas atas</li>
    <li>Verifikasi bahwa kedua nilai memenuhi seluruh 3 baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyesuaikan r mod L ke [A, B] memerlukan pembulatan tepat pada pertidaksamaan A ≤ Lt + r ≤ B (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan CRT hingga mendapat r mod L. 2. Cari t_min dan t_max. 3. Hitung nilai akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari x ≡ 78 (mod 280), solusi terkecil &gt; 500 adalah 78 + 2(280) = 638 dan terbesar &lt; 1500 adalah 78 + 5(280) = 1478. Latihan: cari semua bilangan 3-digit yang memenuhi x ≡ 52 (mod 105).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup latihan tiga modulus menuju soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 10 secara utuh (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membulatkan ujung interval.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita jumlah barang bersisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh strategi pemodelan dan pemecahan CRT pada soal cerita pengemasan, inventaris, dan pembagian tim.</p>
  <details>
  <summary><h3>A. Teka-teki klasik Sun Zi dan variasi pengemasan buah/buku</h3></summary>
  <p><strong>Catatan:</strong> Mengubah soal tiga ukuran kotak menjadi sistem CRT {3, 5, 7} atau sejenisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan cerita pengemasan lengkap hingga menemukan jumlah barang paling masuk akal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terjemahkan tiga kalimat pembagian menjadi tiga baris kongruensi</li>
    <li>Gunakan bobot tetap (70, 21, 15)</li>
    <li>Sesuaikan dengan batas kapasitas kotak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah pengemasan dengan tiga ukuran kotak saling prima langsung terpecahkan secara unik mod ∏ m_i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun sistem tiga kongruensi baku. 2. Hitung solusi CRT mod M. 3. Pilih nilai dalam rentang kapasitas gudang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jeruk dikemas per 3 sisa 2, per 5 sisa 4, per 7 sisa 1. CRT memberi x ≡ 29 (mod 105). Bila diketahui ada antara 200 dan 300 jeruk, jawabannya 29 + 2(105) = 239 jeruk. Latihan: cari jawaban bila antara 400 dan 500 jeruk.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi seluruh jeruk utuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 dan Bab 5 dalam soal cerita klasik (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada 29 tanpa memeriksa rentang 200–300 yang diminta soal.</p>
  </details>
  <details>
  <summary><h3>B. Soal cerita pembagian pasukan/siswa dengan kondisi sisa kurang</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerjemahan frasa 'kurang k orang untuk penuh barisan m'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan cerita barisan yang menggunakan campuran frasa 'tersisa' dan 'kurang'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah 'kurang k' menjadi m − k</li>
    <li>Cek apakah ada beberapa baris sama-sama ≡ −k</li>
    <li>Selesaikan dengan CRT atau lcm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi konsisten ke residu 0..m_i−1 atau residu negatif −k menjaga akurasi pemodelan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah tiap kalimat ke kongruensi. 2. Kelompokkan bila ada kekurangan sama. 3. Selesaikan mod lcm dan sesuaikan rentang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Siswa berbaris 4-4 kurang 1, 5-5 kurang 1, dan 7-7 pas (sisa 0): maka x ≡ −1 (mod 20) dan x ≡ 0 (mod 7) → x = 20k − 1 ≡ 0 (mod 7) ⇒ 6k ≡ 1 ⇒ k = 6 ⇒ x = 119 siswa! Latihan: cari jumlah terkecil &gt; 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Cek selalu kewajaran ukuran kelas/pasukan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 9 subbab A–B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'kurang 1 mod 4' sebagai x ≡ 1 alih-alih x ≡ 3.</p>
  </details>
  <details>
  <summary><h3>C. Soal cerita inventaris dengan ukuran kotak tidak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menghadapi masalah kotak isi 6, 8, dan 10 yang memerlukan cek konsistensi dan modulus lcm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan atau membuktikan ketidakmungkinan cerita pengemasan ber-gcd &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek keselarasan mod gcd sebelum menghitung</li>
    <li>Hitung modulus lcm</li>
    <li>Sajikan seluruh jumlah yang mungkin di batas gudang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada ukuran kotak berbagi faktor (seperti 6 dan 10), cek konsistensi mencegah pencarian sia-sia (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun sistem. 2. Jalankan matriks cek konsistensi Bab 7. 3. Bila selaras, selesaikan mod lcm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Stok botol dibagi 6 sisa 1, dibagi 10 sisa 7, dibagi 9 sisa 4: semua selaras mod 2 dan 3 ⇒ solusi unik mod 90 yaitu x ≡ 67 (mod 90). Bila diminta stok &lt; 200, pilihannya 67 dan 157. Latihan: uji bila baris 6 diganti sisa 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup barang pecah/rusak di tengah jalan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6–7 dalam narasi nyata (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 6×9×10 = 540 sebagai modulus sehingga kehilangan jawaban 157.</p>
  </details>
  <details>
  <summary><h3>D. Soal cerita pembagian berantai bertingkat (chained story)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengenalan cerita yang membagi 'sisa' atau 'hasil bagi sebelumnya'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan cerita sisa berantai dari CRT biasa dan menyelesaikannya tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis variabel perantara q_1, q_2</li>
    <li>Substitusi dari bawah ke atas</li>
    <li>Verifikasi alur cerita dengan nilai x akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cerita pembagian bertingkat diselesaikan mundur dari tahap terakhir ke x awal (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x = m_1q_1 + r_1. 2. Tulis q_1 = m_2q_2 + r_2. 3. Substitusi hingga menjadi x = Lt + r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sekumpulan koin dibagi 3 orang sama rata sisa 1; lalu bagian satu orang dibagi 4 sisa 2 ⇒ x = 3(4k+2)+1 = 12k+7 (terkecil 7 atau 19 koin). Latihan: uji 19 koin mengikuti kalimat soal langkah demi langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat pula memuat cerita 'sisa dikurangi' (monkey and coconuts klasik).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 8 subbab A (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah soal berantai menjadi x ≡ 1 (mod 3) dan x ≡ 2 (mod 4) (salah total!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membuat soal cerita CRT sendiri dan mengujinya</h3></summary>
  <p><strong>Catatan:</strong> Membalik peran: merancang satu soal cerita barang bersisa yang selaras dan memiliki jawaban unik di rentang tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun sistem bermakna yang dijamin memiliki tepat satu solusi di rentang target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih target rahasia x*</li>
    <li>Pilih 3 modulus dan hitung r_i = x* mod m_i</li>
    <li>Tulis narasi dan batas [A, B] yang memuat tepat 1 solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Merancang soal dari solusi x* selalu menjamin sistem 100% selaras tanpa risiko kontradiksi (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih x* (misalnya 173). 2. Ambil 3 pembagi (misalnya 4, 5, 7) dan hitung sisanya (1, 3, 5). 3. Tulis rentang [100, 200] (lebar &lt; 140) agar jawaban unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan x* = 173 dan (4,5,7), M = 140 sehingga di [100, 200] hanya 173 yang memenuhi! Latihan: rancang satu soal cerita CRT untuk x* = 247.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup soal cerita menuju taksiran solusi terkecil Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam penguasaan desain masalah CRT (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rentang lebih lebar dari M sehingga soal punya dua jawaban benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir solusi terkecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teknik cepat memperkirakan dan mencari solusi positif terkecil dari sistem kongruensi simultan.</p>
  <details>
  <summary><h3>A. Metode saring (sieving) mulai dari modulus terbesar</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa melompat dengan beda m_max paling cepat menemukan x terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari solusi terkecil secara efisien untuk 2–3 modulus kecil–menengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan modulus terbesar ke terkecil</li>
    <li>Uji x = a_max, a_max+m_max, ...</li>
    <li>Begitu cocok baris 2, lompat dengan m_max·m_2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode sieving memangkas kandidat secara eksponensial pada setiap baris yang berhasil dipenuhi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari baris bermodulus terbesar m_1. 2. Naik dengan beda m_1 sampai baris 2 terpenuhi. 3. Perbarui beda menjadi lcm(m_1, m_2) dan ulangi untuk baris 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 2 (mod 3), 3 (mod 5), 2 (mod 7): daftar mod 7 adalah 2, 9, 16, 23 (mod 5 = 3! cocok!). Kini lompat mod 35: 23 mod 3 = 2 (cocok!). Hanya 4 pengujian langsung menemukan x = 23! Latihan: pakai sieving untuk x ≡ 1 (mod 4), 2 (mod 5), 3 (mod 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak cocok untuk modulus raksasa ratusan digit (gunakan CRT Euclid).</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan intuisi Bab 1 subbab D menjadi algoritma cepat (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat memakai modulus terkecil sehingga butuh puluhan pengujian.</p>
  </details>
  <details>
  <summary><h3>B. Batas atas solusi terkecil berdasarkan lcm modulus</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa untuk sistem konsisten, solusi terkecil tak negatif pasti &lt; lcm(m_1, ..., m_k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui sejak awal batas maksimal pencarian sebelum menyimpulkan tanpa solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi terkecil tak negatif selalu di [0, L−1]</li>
    <li>Kasus khusus x = 0 bila semua sisa 0</li>
    <li>Bila tak ada di [0, L−1], sistem pasti tidak selaras</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu sistem kongruensi memiliki solusi di ℤ jika dan hanya jika memiliki tepat satu solusi di [0, lcm(m_1, ..., m_k) − 1] (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung L = lcm(m_1, ..., m_k). 2. Batasi pencarian selalu di bawah L. 3. Jika tak ditemukan satupun, hentikan dan nyatakan tak selaras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada trio {6, 9, 15} (L = 90), kita tidak pernah perlu menguji di atas 89; bila tidak ada solusi di [0, 89], sistem pasti tidak punya solusi di mana pun! Latihan: hitung batas atas pencarian untuk {4, 6, 8}.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk solusi positif terkecil saat x₀ = 0, batas atasnya tepat L.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 subbab D dengan algoritma sieving (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menebak angka melampaui L untuk sistem yang sebenarnya kosong.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali pola sisa konstan atau berpola linier</h3></summary>
  <p><strong>Catatan:</strong> Menangkap struktur tersembunyi (seperti a_i = m_i − 1) yang langsung memberi solusi terkecil dalam 1 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pintasan saat sisa a_i membentuk hubungan sederhana dengan m_i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua a_i = r ⇒ x₀ = r</li>
    <li>Semua a_i = m_i − k ⇒ x₀ = L − k</li>
    <li>Semua a_i = (m_i − 1)/2 ⇒ 2x ≡ −1 (mod L)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola linier a_i ≡ c·m_i + d sering menghasilkan solusi instan tanpa perlu CRT penuh (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah semua a_i sama. 2. Cek apakah semua m_i − a_i sama. 3. Cek hubungan 2a_i mod m_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x ≡ 1 (mod 3), x ≡ 2 (mod 5), x ≡ 3 (mod 7): perhatikan 2x ≡ −1 di ketiga modulus (2·1=2≡−1 mod 3, 2·2=4≡−1 mod 5, 2·3=6≡−1 mod 7)! Jadi 2x ≡ −1 (mod 105) ⇒ x = 52! Latihan: gunakan trik serupa untuk x ≡ 2 (mod 5), 3 (mod 7), 4 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Trik khusus untuk soal berpola rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas jalan pintas Bab 5 subbab D (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru mengerjakan tabel panjang tanpa melihat pola 2x ≡ −1.</p>
  </details>
  <details>
  <summary><h3>D. Perkiraan cepat banyak percobaan sieving rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa sieving membutuhkan rata-rata sekitar m_1/2 + m_2/2 + ... langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan apakah sieving manual masih praktis dibanding tabel CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata langkah untuk baris ke-j sekitar m_j/2</li>
    <li>Contoh {3, 5, 7}: ≈ 1 + 2 + 3 = 6 langkah</li>
    <li>Kapan beralih ke rumus konstruksi Euclid</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengurutan modulus besar ke kecil, jumlah uji sieving bertambah linier dengan Σ m_i, bukan ∏ m_i (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan separuh dari tiap modulus selain yang pertama. 2. Jika &lt; 15, sieving sangat cepat. 3. Bila &gt; 25, gunakan tabel CRT Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk trio {11, 13, 17}, perkiraan sieving hanya sekitar 6 + 7 = 13 pengujian kecil, jauh lebih cepat daripada menguji 2.431 angka satu per satu! Latihan: bandingkan perkiraan langkah urutan (17→13→11) vs (11→13→17).</p>
  <h4>Batas Cakupan</h4>
  <p>Ini adalah perkiraan rata-rata, bukan batas kasus terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan pemilihan metode Bab 11 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sieving selalu buruk seolah menguji semua M nilai.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat memperkirakan dan memverifikasi solusi terkecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih perpaduan trik pola, sieving, dan uji balik untuk tiga sistem berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi terkecil positif dalam waktu minimal tanpa kesalahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas 1: cek pola sama/kurang k</li>
    <li>Prioritas 2: sieving dari terbesar</li>
    <li>Prioritas 3: bobot CRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan prioritas ini menjaga kecepatan kerja pada ujian teori bilangan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai pola sisa. 2. Bila tak ada pola, sieving dari m terbesar. 3. Cek seluruh sisa pada nilai x yang ditemukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Temukan solusi terkecil x ≡ 3 (mod 4), 4 (mod 5), 5 (mod 6): semua kurang 1 (≡ −1) ⇒ L = lcm(4,5,6) = 60 ⇒ x = 59! Latihan: cari solusi terkecil x ≡ 2 (mod 3), 3 (mod 5), 4 (mod 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 menuju tabel sistem dan solusi Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan tabel Bab 17 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah hasil terkecil memenuhi syarat positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel sistem dan solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun tabel referensi sistem kongruensi, sifat modulus gabungan, dan contoh terverifikasi untuk belajar mandiri dan audit.</p>
  <details>
  <summary><h3>A. Tabel contoh solusi sistem dua modulus terpilih</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 8 contoh terverifikasi lintas kasus saling prima, tak saling prima, dan kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan tabel sebagai pembanding latihan mandiri dan pengecekan konsep.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan saling prima (4,5), (5,9), (7,11)</li>
    <li>Pasangan tak saling prima (4,6), (6,10)</li>
    <li>Contoh kontradiksi sebagai pengingat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris tabel dapat diverifikasi langsung lewat substitusi ke kedua modulus asli (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tutupi kolom jawaban. 2. Selesaikan sendiri sistem pada kolom kiri. 3. Cocokkan solusi dan modulus gabungannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris {x ≡ 1 (mod 4), x ≡ 3 (mod 5)} memberi x ≡ 13 (mod 20); baris {x ≡ 1 (mod 6), x ≡ 7 (mod 10)} memberi x ≡ 7 (mod 30). Latihan: uji ulang 3 baris pilihan memakai rumus CRT.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyediakan referensi cepat untuk dua modulus.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7 dan Bab 13 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin solusi tanpa mencoba menurunkan sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Tabel contoh solusi sistem tiga modulus (saling prima &amp; umum)</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun sistem klasik {3,5,7}, {3,4,5}, {5,7,8}, dan {6,9,15} lengkap dengan modulus akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan M = ∏ m_i dengan L = lcm(m_i) secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trio saling prima: {3,5,7}, {3,4,5}, {5,7,8}</li>
    <li>Trio tak saling prima selaras: {6,9,15}</li>
    <li>Trio tak selaras: {4,6,10}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan antara kasus klasik dan umum tampak langsung dari perbandingan kolom produk M dan kolom modulus L (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan tiap baris menggunakan tabel bobot atau prime splitting. 2. Cocokkan nilai r dan L. 3. Pastikan semua baris lolos substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada {x ≡ 2 (mod 3), 3 (mod 5), 2 (mod 7)} tertulis x ≡ 23 (mod 105); pada {x ≡ 1 (mod 6), 4 (mod 9), 7 (mod 15)} tertulis x ≡ 67 (mod 90). Latihan: periksa apakah ada solusi lain di [0, 89].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup contoh kanonik.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 5, Bab 6, dan Bab 14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan L dan M saat membaca tabel.</p>
  </details>
  <details>
  <summary><h3>C. Tabel sifat modulus dan panjang rentang pencarian</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan himpunan modulus ke ukuran M, lcm L, serta jumlah solusi rata-rata per 1000 bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan kerapatan solusi sistem kongruensi pada rentang besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom L = lcm(m_i)</li>
    <li>Kepadatan solusi 1/L</li>
    <li>Taksiran banyak solusi di [1, 1000]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin besar lcm(m_1, ..., m_k), semakin jarang solusi sistem muncul pada garis bilangan (kepadatan = 1/L) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca nilai L. 2. Hitung rasio 1000/L untuk perkiraan jumlah di [1, 1000]. 3. Gunakan floor/ceil bila perlu eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk {3, 5, 7} (L = 105), terdapat 9 atau 10 solusi per 1000 bilangan; untuk {5, 7, 8} (L = 280), hanya 3 atau 4 solusi per 1000. Latihan: taksir untuk {3, 4, 5} (L = 60).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sistem konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 dan Bab 16 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah syarat baru selalu mempertahankan kepadatan yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Tabel pemetaan masalah nyata ke bentuk sistem kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola penerjemahan untuk barang, jadwal, kalender, sandi, dan pangkat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dengan cepat bahwa suatu soal aplikasi sebenarnya dapat dipecahkan dengan CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah kotak/pengemasan → sisa barang</li>
    <li>Masalah jadwal/kalender → periode waktu</li>
    <li>Masalah pangkat komposit → pemecahan faktor prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CRT menyatukan berbagai domain terapan ke dalam satu kerangka aljabar kongruensi simultan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca konteks masalah. 2. Cocokkan ke baris tabel pemetaan. 3. Susun sistem dan selesaikan dengan metode paling hemat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Masalah 'kapan tiga jadwal berperiode 5, 7, dan 12 bertemu lagi?' langsung terpetakan ke CRT mod 420. Latihan: petakan satu masalah kriptografi dan satu masalah pembagian tugas ke tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan pembaca memasuki kajian kasus kalender Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8, Bab 9, dan Bab 18 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan setiap domain seolah butuh rumus berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir keabsahan solusi tabel</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tiga cek wajib saat membangun tabel solusi atau menguji jawaban ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin setiap entri jawaban memenuhi seluruh k baris dan batas modulus L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>0 ≤ r &lt; L</li>
    <li>r mod m_i = a_i untuk setiap i = 1..k</li>
    <li>Tidak ada pasangan tak selaras terlewat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi tiga langkah selalu menjamin 100% keakuratan hasil sistem kongruensi simultan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek rentang r. 2. Hitung r mod m_i untuk tiap baris. 3. Tandai 'TERVERIFIKASI' sesudah seluruh baris cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 67 mod 90: 67 mod 6 = 1, 67 mod 9 = 4, 67 mod 15 = 7 — seluruh tiga syarat terpenuhi tepat! Latihan: verifikasi r = 281 mod 420 terhadap x ≡ 1 (mod 7), 5 (mod 12), 1 (mod 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab tabel referensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju kajian kasus penutup Bab 18 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu baris saja sesudah perhitungan panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus penentuan tanggal berulang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu penyelesaian utuh kasus penentuan hari/tanggal pertemuan tiga siklus kalender (mingguan, bulanan, dan lima harian) memakai CRT.</p>
  <details>
  <summary><h3>A. Skenario tiga siklus: mingguan (7), bulanan (12), dan perawatan (5)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sistem pertemuan tiga jadwal independen ke dalam satu sistem CRT mod 420.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun sistem x ≡ 1 (mod 7), x ≡ 5 (mod 12), x ≡ 1 (mod 5) beserta pengujian saling prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek gcd(7,12)=gcd(7,5)=gcd(12,5)=1</li>
    <li>Modulus produk M = 7×12×5 = 420</li>
    <li>Jaminan tepat satu pertemuan unik tiap 420 satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena {5, 7, 12} saling prima berpasangan, CRT menjamin tepat satu solusi unik modulo M = 420 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi panjang tiap siklus. 2. Pastikan saling prima berpasangan. 3. Tulis sisa awal masing-masing ke dalam tiga baris kongruensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan muncul pada hari ke-1 dalam siklus 7 hari, ke-5 dalam siklus 12 bulan, dan ke-1 dalam siklus 5 hari. Maka sistemnya adalah x ≡ 1 (mod 7), x ≡ 5 (mod 12), x ≡ 1 (mod 5). Latihan: hitung M jika siklus ketiga diganti 10 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan panjang siklus tetap konstan (abaikan variasi 28/30/31 hari).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 2, dan Bab 5 dalam kasus nyata (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa FPB bila salah satu siklus diganti angka genap.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan sistem dengan metode substitusi berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan penyelesaian rapi mod 420 mulai dari modulus terbesar 12 → 7 → 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi unik x ≡ 281 (mod 420) dan memverifikasinya ke ketiga syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: x = 12k + 5 ≡ 1 (mod 7)</li>
    <li>Tahap 2: gabung menjadi x = 84t + 29</li>
    <li>Tahap 3: 84t + 29 ≡ 1 (mod 5) ⇒ x ≡ 281 (mod 420)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi berurutan mengonfirmasi x ≡ 281 (mod 420) sebagai solusi tunggal sistem kalender tersebut (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dari x = 12k + 5 ≡ 1 (mod 7): 5k ≡ 3 ⇒ k ≡ 2 (mod 7) ⇒ x = 84t + 29. 2. Substitusi ke mod 5: 4t + 4 ≡ 1 ⇒ 4t ≡ 2 ⇒ t ≡ 3 (mod 5). 3. Hitung x = 84(3) + 29 = 281.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji balik: 281 = 40×7 + 1 ≡ 1 (mod 7), 281 = 23×12 + 5 ≡ 5 (mod 12), dan 281 = 56×5 + 1 ≡ 1 (mod 5). Latihan: bila sisa pertama diubah menjadi 2 (mod 7), tentukan solusi baru modulo 420 (kunci cek: 401 mod 420).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib memverifikasi tiap baris substitusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 subbab C dan audit Bab 11 subbab D (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menguji balik x = 281 ke semua tiga modulus.</p>
  </details>
  <details>
  <summary><h3>C. Mengonversi x = 281 (mod 420) menjadi tanggal dan pertemuan berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan angka solusi CRT ke batas rentang nyata (1000 satuan pertama).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tanggal pertemuan pertama, kedua, dan terbesar di bawah 1.000.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar x = 281, 701, 1121, ...</li>
    <li>Banyaknya pertemuan di [1, 1000]</li>
    <li>Interpretasi pergeseran satu siklus penuh 420</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh pertemuan berulang membentuk barisan aritmetika x_n = 281 + 420n untuk n ≥ 0 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat pertemuan pertama x_0 = 281. 2. Tambahkan 420 berulang kali. 3. Hentikan sebelum melewati batas atas 1000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam rentang [1, 1000], pertemuan terjadi tepat dua kali yaitu pada indeks ke-281 dan ke-701 (yang ketiga pada 1121 sudah melewati 1000). Latihan: hitung berapa kali pertemuan terjadi dalam 2.000 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada asumsi siklus seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 10 pada kasus kalender (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan solusi dasar 281 saat menghitung pertemuan pertama.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sensitivitas: jika siklus ketiga berubah menjadi 10 hari</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dampak langsung ketika siklus menjadi tak saling prima dengan 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji konsistensi sistem {7, 12, 10} dan menemukan perubahan modulus menjadi lcm = 420.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>gcd(12, 10) = 2</li>
    <li>Uji 5 ≡ 1 (mod 2) — lolos!</li>
    <li>Ternyata lcm(7, 12, 10) tetap 420</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti satu modulus dengan kelipatannya tetap menghasilkan lcm = 420 asalkan syarat paritas mod gcd terpenuhi (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gcd(12, 10) = 2. 2. Cek apakah a_2 ≡ a_3 (mod 2). 3. Bila cocok, selesaikan dengan prime splitting (mod 7, 4, 3, 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena 5 dan 1 keduanya ganjil, sistem x ≡ 1 (mod 7), 5 (mod 12), 1 (mod 10) tetap konsisten dan memiliki solusi yang sama: x ≡ 281 (mod 420). Latihan: apa yang terjadi bila siklus 10 hari dimulai pada sisa 2?</p>
  <h4>Batas Cakupan</h4>
  <p>Jika sisa berubah menjadi genap, pertemuan langsung mustahil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6–7 dengan analisis kasus nyata (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengganti 5 dengan 10 selalu menggandakan modulus menjadi 840.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Rumpun 02 dan transisi ke Rumpun 03</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh rangkaian Buku 06, Buku 07, dan Buku 08 sebagai satu kesatuan utuh kongruensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau kembali kompetensi yang dikuasai sebelum melangkah ke Teorema Fermat, Euler, dan Fungsi Aritmetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 06: sifat kongruensi, residu, dan ciri habis-bagi</li>
    <li>Buku 07: persamaan ax ≡ b (mod m) dan Euclid diperluas</li>
    <li>Buku 08: Teorema Sisa Cina dan sistem simultan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga buku Rumpun 02 membangun fondasi aritmetika modular yang langsung digunakan oleh Teorema Fermat Kecil, Teorema Euler, dan akar primitif di Rumpun 03 (Rosen, 2011; Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan invers modulo, Euclid, dan CRT telah dikuasai mantap. 2. Lanjutkan ke Rumpun 03 (Fungsi Aritmetik dan Akar Primitif) untuk penerapan kriptografi RSA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menguasai CRT, memecahkan pangkat besar di kriptografi modern (seperti RSA-CRT) dapat dipercepat hingga empat kali lipat. Latihan: rangkum perbedaan utama tujuan Buku 06, 07, dan 08 dalam tiga kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian RSA dan fungsi φ(n) dibahas pada Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Rumpun 02 (Kongruensi dan Teorema Sisa) dan menjembatani ke Rumpun 03 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke kriptografi RSA tanpa menguasai CRT dan Euclid terlebih dahulu.</p>
  </details>
</details>

<section>
<h2>Daftar Pustaka</h2>
<ul>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill. ISBN 978-0-07-338314-9. https://www.mheducation.com/highered/product/elementary-number-theory-burton.html</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-0-471-62546-9. https://books.google.com/books/about/An_Introduction_to_the_Theory_of_Numbers.html?id=V52HIcKguJ4C</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Pearson / Addison-Wesley. ISBN 978-0-321-50031-1.</li>
</ul>
</section>
