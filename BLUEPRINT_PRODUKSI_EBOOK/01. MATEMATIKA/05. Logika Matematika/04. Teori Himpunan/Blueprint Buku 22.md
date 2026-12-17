<h1>Operasi Himpunan</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> operasi gabungan (∪), irisan (∩), selisih (∖), komplemen (c), selisih simetris (△), pengerjaan tiga himpunan, verifikasi komputasional urutan dan pengelompokan, operasi campuran bertanda kurung, operasi dengan himpunan kosong dan semesta, operasi pada interval bilangan real, implementasi komputasi himpunan (Python dan SQL), analisis kesalahan hitung, latihan berjenjang, serta studi kasus terapan. Definisi dasar dan penulisan himpunan menjadi milik Buku 20; representasi diagram Venn menjadi milik Buku 21; hukum, identitas aljabar, serta pembuktian formal identitas himpunan menjadi milik Buku 23; ekuivalensi logika proposisional menjadi milik Buku 06.</p>

<details>
<summary><h2>Bab 1: Irisan himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan operasi irisan dua himpunan dari sudut pandang keanggotaan bersama, notasi baku ∩, prosedur pencarian elemen bersekutu pada himpunan hingga maupun himpunan bagian dari ℤ, konsep himpunan saling lepas, serta verifikasi konsistensi hasil irisan. Representasi visual memakai lingkaran beririsan hanya dirujuk sebagai alat bantu menuju Buku 21, sedangkan pembuktian identitas formal diserahkan ke Buku 23.</p>
  <details>
  <summary><h3>A. Konsep anggota bersama</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kriteria keanggotaan bersama dari dua himpunan sebelum menggunakan simbol operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi seluruh elemen yang sekaligus berada di dua himpunan hingga tanpa melewatkan elemen kembar atau memasukkan elemen eksklusif.</p>
  <h4>Poin bahasan</h4><p>Uji keanggotaan ganda pada setiap kandidat x; perbedaan antara syarat 'dan' inklusif keanggotaan bersama melawan syarat 'atau'; pembacaan daftar elemen terurut untuk mempercepat pencocokan manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen x disebut anggota bersama dari A dan B apabila x ∈ A dan x ∈ B secara serentak. Pengujian dilakukan terhadap himpunan terdefinisi jelas (well-defined) yang elemennya tidak berubah nilai selama pencocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan kedua himpunan jika berelemen bilangan atau abjad. Gunakan dua penunjuk indeks i pada A dan j pada B: bila aᵢ = bⱼ catat sebagai anggota bersama lalu majukan keduanya; bila aᵢ kurang dari bⱼ majukan i; bila aᵢ lebih dari bⱼ majukan j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan daftar peserta klub catur P = {Rina, Bima, Tari, Doni, Sari} dan klub debat Q = {Dian, Bima, Fajar, Sari, Eko}. Pencocokan berurutan menemukan anggota bersama Bima dan Sari. Latihan: Tentukan anggota bersama dari daftar kode mata kuliah X = {MA101, MA102, IF101, FI101} dan Y = {IF101, IF102, MA102, KI101}. Kunci: {IF101, MA102}.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membangun intuisi dan algoritma pencocokan elemen bersama untuk dua himpunan hingga; penulisan lambang formal irisan dibahas di subbab 1B dan visualisasi dua lingkaran tetap milik Buku 21.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: penulisan himpunan eksplisit (Buku 20). Melanjutkan ke: lambang dan definisi formal irisan (1B). Rujukan: Lipschutz (1998), Bab 1, Seksi 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elemen yang berbeda penulisan huruf besar-kecil (misal 'Rina' dan 'rina') selalu sama tanpa menyepakati aturan identifikasi objek di awal.</p>
  </details>
  <details>
  <summary><h3>B. Lambang dan definisi formal irisan</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan anggota bersama menggunakan notasi irisan A ∩ B dan pembentuk himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis dan membaca definisi formal irisan dua himpunan dalam notasi pembentuk himpunan serta menerjemahkan pernyataan keanggotaan ganda ke notasi simbolik.</p>
  <h4>Poin bahasan</h4><p>Simbol irisan ∩; definisi pembentuk himpunan {x : x ∈ A ∧ x ∈ B}; hubungan timbal balik x ∈ A ∩ B ↔ (x ∈ A dan x ∈ B); sifat monoton penyusutan A ∩ B ⊆ A dan A ∩ B ⊆ B.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan himpunan A dan B ditulis A ∩ B (dibaca 'A irisan B'). Definisi formal: A ∩ B = {x ∈ U : x ∈ A ∧ x ∈ B}, dengan U sebagai semesta pembicaraan dan ∧ menyatakan konjungsi logis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menerjemahkan deskripsi verbal ke irisan: (1) tetapkan semesta U; (2) nyatakan syarat pembentuk A sebagai P(x) dan B sebagai Q(x); (3) gabungkan menjadi A ∩ B = {x ∈ U : P(x) ∧ Q(x)}; (4) sederhanakan kondisi gabungan menjadi batas atau daftar elemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada U = ℤ, misalkan A = {x ∈ ℤ : 1 ≤ x ≤ 10} dan B = {x ∈ ℤ : x genap}. Maka A ∩ B = {x ∈ ℤ : 1 ≤ x ≤ 10 ∧ x genap} = {2, 4, 6, 8, 10}. Latihan: Pada U = {1, 2, ..., 15}, nyatakan secara eksplisit C ∩ D jika C = {x : x kelipatan 3} dan D = {x : x ganjil}. Kunci: {3, 9, 15}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat komutatif/asosiatif secara aljabar (Bab 7–8) dan tidak membuktikan ekuivalensi logika ∧ (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: anggota bersama (1A) dan notasi set-builder (Buku 20). Melanjutkan ke: perhitungan irisan pada contoh bilangan dan sistem syarat (1C). Rujukan: Rosen (2019), Bab 2.2, hlm. 133–134.</p>
  <h4>Kesalahan umum</h4><p>Menukar simbol irisan ∩ dengan simbol gabungan ∪ atau menulis irisan tanpa menyertakan kurung kurawal untuk menyatakan hasilnya sebagai himpunan.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan irisan dua himpunan bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan definisi irisan pada himpunan bilangan hingga dan solusi sistem pertidaksamaan atau faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung irisan dua himpunan bilangan yang disajikan secara daftar maupun aturan aljabar, termasuk faktor bilangan bulat dan himpunan penyelesaian persamaan.</p>
  <h4>Poin bahasan</h4><p>Irisan himpunan faktor positif (kaitannya dengan FPB); irisan kelipatan positif (kaitannya dengan KPK); irisan himpunan pasangan titik dua garis lurus sebagai solusi sistem linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan F(n) menyatakan himpunan faktor positif dari n ∈ ℕ+, dan K(n) himpunan kelipatan positif dari n. Maka F(a) ∩ F(b) berisi semua pembagi persekutuan positif dari a dan b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua himpunan aturan: (1) uraikan masing-masing himpunan ke bentuk eksplisit atau selesaikan persamaannya; (2) uji elemen himpunan yang lebih kecil terhadap syarat himpunan yang lebih besar; (3) kumpulkan semua elemen yang lolos sebagai A ∩ B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = F(12) = {1, 2, 3, 4, 6, 12} dan B = F(18) = {1, 2, 3, 6, 9, 18}. Uji setiap anggota A di B menghasilkan A ∩ B = {1, 2, 3, 6}, dengan anggota terbesar 6 = FPB(12, 18). Latihan: Hitung K(4) ∩ K(6) untuk elemen kurang dari atau sama dengan 40. Kunci: {12, 24, 36}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Euclid untuk menghitung FPB maupun teori bilangan lanjut; hanya memakai himpunan faktor dan kelipatan kecil sebagai konteks operasi irisan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: definisi formal irisan (1B). Melanjutkan ke: himpunan saling lepas (1D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menjawab A ∩ B = 6 (sebuah bilangan) padahal pertanyaan meminta himpunan faktor bersama {1, 2, 3, 6}.</p>
  </details>
  <details>
  <summary><h3>D. Himpunan saling lepas dan irisan kosong</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kondisi ketika dua himpunan tidak memiliki satu pun anggota bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi pasangan himpunan saling lepas (disjoint) dan membedakan penulisan himpunan kosong ∅ dari {∅}.</p>
  <h4>Poin bahasan</h4><p>Pengertian himpunan saling lepas A ∩ B = ∅; contoh pasangan saling lepas dalam bilangan (genap dan ganjil); akibat kardinalitas |A ∩ B| = 0; perbedaan simbol ∅ dan {0}.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua himpunan A dan B disebut saling lepas (disjoint) jika dan hanya jika A ∩ B = ∅. Kardinalitas irisan keduanya adalah |A ∩ B| = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji saling lepas: (1) asumsikan ada elemen x ∈ A ∩ B; (2) turunkan syarat dari A dan B secara bersamaan; (3) jika timbul kontradiksi (misal x sekaligus genap dan ganjil), simpulkan A ∩ B = ∅ sehingga A dan B saling lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {2, 4, 6, 8} dan B = {1, 3, 5, 7, 9} tidak berbagi satu pun elemen, sehingga A ∩ B = ∅ (saling lepas). Sebaliknya, C = {1, 2} dan D = {2, 3} tidak saling lepas karena 2 ∈ C ∩ D. Latihan: Tentukan apakah E = {x ∈ ℝ : x^2 + 1 = 0} dan F = {x ∈ ℝ : x ≥ 0} saling lepas. Kunci: Ya, karena E = ∅ sehingga E ∩ F = ∅.</p>
  <h4>Batas Cakupan</h4><p>Operasi sistematis yang melibatkan himpunan kosong dibahas lebih mendalam pada Bab 10; di sini difokuskan pada makna saling lepas dari irisan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: perhitungan irisan dua himpunan (1C). Melanjutkan ke: verifikasi hasil irisan (1E). Rujukan: Epp (2020), Bab 6.1, hlm. 381–383.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil irisan dua himpunan saling lepas sebagai {∅} atau {0}, padahal keduanya masing-masing memiliki 1 elemen.</p>
  </details>
  <details>
  <summary><h3>E. Uji kebenaran dan kardinalitas hasil irisan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa validitas setiap elemen pada hasil irisan menggunakan uji balik dan batas ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaudit hasil A ∩ B terhadap dua syarat utama: ketercakupan (tidak ada anggota bersama yang terlewat) dan ketepatan (tidak ada anggota palsu), serta batas |A ∩ B| ≤ min(|A|, |B|).</p>
  <h4>Poin bahasan</h4><p>Uji keanggotaan positif dan negatif; pemeriksaan batas atas kardinalitas |A ∩ B| ≤ min(|A|, |B|); pengecekan ketunggalan elemen (tanpa duplikasi) pada penulisan daftar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan hingga A dan B, batas ukuran irisan memenuhi 0 ≤ |A ∩ B| ≤ min(|A|, |B|). Kesamaan |A ∩ B| = |A| terjadi tepat saat A ⊆ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa 4 langkah: (1) pastikan tidak ada elemen duplikat di keluaran; (2) periksa setiap x di keluaran memang ada di A dan di B; (3) periksa sisa elemen A \ keluaran tidak ada yang masuk di B; (4) pastikan jumlah elemen ≤ min(|A|, |B|).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klaim bahwa {2, 3, 5, 7} ∩ {1, 3, 4, 5, 9} = {3, 5, 7} gagal pada langkah (2) karena 7 ∉ {1, 3, 4, 5, 9}. Hasil benar adalah {3, 5} dengan |{3, 5}| = 2 ≤ min(4, 5) = 4. Latihan: Audit klaim {a, b, c, d} ∩ {b, d, e} = {b}. Kunci: Tidak lengkap; elemen d terlewat sehingga hasil benar adalah {b, d}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus inklusi-eksklusi tiga himpunan ataupun pembuktian formal ketaksamaan kardinalitas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: saling lepas (1D). Melanjutkan ke: pemeriksaan cepat melalui peta keanggotaan biner (1F). Rujukan: Rosen (2019), Bab 2.2, hlm. 134–136.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa bahwa semua elemen hasil ada di A dan B tanpa memeriksa apakah masih ada elemen bersama yang tertinggal di luar daftar hasil.</p>
  </details>
  <details>
  <summary><h3>F. Tabel keanggotaan dan string bit untuk irisan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa irisan secara sistematis lewat representasi tabel keanggotaan dan operasi AND bit demi bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkodekan dua himpunan bagian dari semesta hingga U ke string bit lalu menghitung irisannya dengan operasi bit AND.</p>
  <h4>Poin bahasan</h4><p>Konversi himpunan bagian A ⊆ U menjadi string bit b_A; operasi ∧ pada setiap posisi bit; pembacaan balik string hasil menjadi himpunan A ∩ B.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika U = {u_1, u_2, ..., u_n} terurut, bit ke-i dari A bernilai 1 bila u_i ∈ A dan 0 bila u_i ∉ A. Bit ke-i dari A ∩ B adalah min(bit_i(A), bit_i(B)) = bit_i(A) ∧ bit_i(B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan urutan tetap semesta U; (2) tulis string bit A dan string bit B sepanjang |U|; (3) sejajarkan kolom lalu hasilkan 1 hanya pada kolom bernilai (1, 1); (4) terjemahkan posisi berbit 1 kembali menjadi elemen U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6}. A = {1, 3, 5} → 101010 dan B = {2, 3, 6} → 011001. AND bit demi bit menghasilkan 001000 → A ∩ B = {3}. Latihan: Pada U = {a, b, c, d, e}, ubah P = {a, c, e} dan Q = {b, c, d, e} ke string bit lalu tentukan P ∩ Q. Kunci: 10101 ∧ 01111 = 00101 → {c, e}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian identitas himpunan menggunakan tabel keanggotaan penuh menjadi milik Buku 23; subbab ini hanya menggunakan tabel bit sebagai alat hitung dan verifikasi irisan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: uji kebenaran irisan (1E). Melanjutkan ke: gabungan himpunan (Bab 2). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan elemen semesta U di tengah pengerjaan sehingga posisi bit pada A dan B tidak sejajar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Gabungan himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas operasi gabungan dua himpunan (∪), makna 'atau' inklusif, prosedur menggabungkan elemen tanpa pengulangan, kardinalitas gabungan dasar (prinsip inklusi-eksklusi dua himpunan), dan pemeriksaan silang lewat string bit OR.</p>
  <details>
  <summary><h3>A. Makna inklusif penggabungan anggota</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kata 'atau' inklusif pada gabungan himpunan dari 'atau' eksklusif sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan seluruh anggota yang berada di himpunan pertama, himpunan kedua, atau keduanya sekaligus tanpa menuliskan elemen bersama dua kali.</p>
  <h4>Poin bahasan</h4><p>Pengertian 'atau' inklusif (minimal satu dari dua syarat terpenuhi); prinsip ketunggalan elemen pada himpunan hasil; perbandingan kasus dua himpunan saling lepas dan bertumpang tindih.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen x masuk ke gabungan A dan B apabila x ∈ A, atau x ∈ B, atau x ∈ A sekaligus x ∈ B. Pengulangan penulisan elemen yang sama tidak mengubah himpunan: {2, 2, 3} = {2, 3}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah manual: (1) salin semua elemen unik dari himpunan A; (2) periksa setiap elemen B satu per satu; (3) tambahkan elemen B ke daftar hasil hanya jika belum tercatat sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {apel, jeruk, mangga} dan B = {jeruk, pisang}. Hasil penggabungan adalah {apel, jeruk, mangga, pisang} (elemen 'jeruk' ditulis sekali). Latihan: Gabungkan daftar nomor loker terpakai L1 = {101, 104, 107} dan L2 = {104, 109, 110}. Kunci: {101, 104, 107, 109, 110}.</p>
  <h4>Batas Cakupan</h4><p>Selisih simetris ('atau' eksklusif) dibahas terpisah di Bab 5; subbab ini khusus membahas penggabungan inklusif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan himpunan (Bab 1). Melanjutkan ke: lambang dan definisi formal gabungan (2B). Rujukan: Halmos (1960), Seksi 4.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan elemen bersama dua kali atau malah membuang elemen bersama karena keliru menganggap 'atau' bersifat eksklusif.</p>
  </details>
  <details>
  <summary><h3>B. Lambang dan definisi formal gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan gabungan dua himpunan secara formal memakai lambang ∪ dan disjungsi logis ∨.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis definisi A ∪ B dalam notasi pembentuk himpunan serta membaca sifat perluasan A ⊆ A ∪ B dan B ⊆ A ∪ B.</p>
  <h4>Poin bahasan</h4><p>Simbol gabungan ∪; definisi A ∪ B = {x ∈ U : x ∈ A ∨ x ∈ B}; hubungan A ⊆ A ∪ B dan B ⊆ A ∪ B; kontras sintaks antara ∪ (gabungan) dan ∩ (irisan).</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan A dan B ditulis A ∪ B = {x ∈ U : x ∈ A ∨ x ∈ B}. Pernyataan x ∈ A ∪ B bernilai benar jika minimal satu dari x ∈ A atau x ∈ B bernilai benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menerjemahkan syarat verbal ke gabungan: (1) identifikasi semesta U; (2) tuliskan predikat P(x) untuk A dan Q(x) untuk B; (3) hubungkan keduanya dengan disjungsi ∨; (4) daftarkan semua x ∈ U yang memenuhi salah satu atau kedua syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada U = {1, 2, ..., 10}, jika A = {x : x kurang dari 4} = {1, 2, 3} dan B = {x : x lebih dari 7} = {8, 9, 10}, maka A ∪ B = {1, 2, 3, 8, 9, 10}. Latihan: Pada U = {1, 2, ..., 8}, tentukan P ∪ Q untuk P = {x : x habis dibagi 3} dan Q = {x : x bilangan prima}. Kunci: {2, 3, 5, 6, 7}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal hukum idempoten dan absorpsi merupakan cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: makna inklusif gabungan (2A). Melanjutkan ke: perhitungan gabungan dua himpunan bilangan dan himpunan bersyarat (2C). Rujukan: Rosen (2019), Bab 2.2, hlm. 133.</p>
  <h4>Kesalahan umum</h4><p>Membaca kondisi gabungan x ≤ 4 atau x ≥ 7 sebagai 7 ≤ x ≤ 4 (irisan kosong) karena tertukar dengan kata hubung 'dan'.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan gabungan dua himpunan dan pengurutan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua himpunan bilangan secara terstruktur dengan metode penggabungan terurut (merge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan dua himpunan bilangan hingga dengan akurat memakai algoritma merge dua penunjuk untuk mencegah elemen ganda atau terlewat.</p>
  <h4>Poin bahasan</h4><p>Pengurutan masing-masing himpunan; pembandingan elemen terkecil tersisa; penanganan elemen sama pada kedua penunjuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk A dan B terurut menaik, bandingkan aᵢ dan bⱼ: ambil nilai terkecil; bila aᵢ = bⱼ tulis satu kali saja dan majukan kedua penunjuk; sisa elemen himpunan yang belum habis disalin berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan algoritma merge langkah demi langkah sambil menandai setiap elemen yang sudah masuk ke hasil akhir agar tidak muncul duplikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {2, 5, 8, 11} dan B = {3, 5, 9, 11, 14}. Merge menghasilkan {2, 3, 5, 8, 9, 11, 14} (5 dan 11 masing-masing muncul sekali). Latihan: Gunakan metode merge untuk menggabungkan X = {-3, 0, 4, 7} dan Y = {-5, -3, 2, 4, 8}. Kunci: {-5, -3, 0, 2, 4, 7, 8}.</p>
  <h4>Batas Cakupan</h4><p>Gabungan untuk lebih dari dua himpunan dibahas di Bab 6; gabungan interval kontinu dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: definisi formal gabungan (2B). Melanjutkan ke: kardinalitas gabungan dua himpunan (2D). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyalin sisa elemen dari himpunan yang lebih panjang setelah penunjuk himpunan lain mencapai ujung.</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas gabungan dan prinsip inklusi-eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak anggota gabungan dua himpunan tanpa menghitung anggota bersama dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan rumus |A ∪ B| = |A| + |B| - |A ∩ B| untuk menghitung salah satu dari empat besaran bila tiga lainnya diketahui, serta kasus khusus saling lepas.</p>
  <h4>Poin bahasan</h4><p>Rumus inklusi-eksklusi dua himpunan; batas bawah dan atas max(|A|, |B|) ≤ |A ∪ B| ≤ |A| + |B|; kasus saling lepas |A ∪ B| = |A| + |B|.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua himpunan hingga A dan B berlaku |A ∪ B| = |A| + |B| - |A ∩ B|. Jika A ∩ B = ∅, maka |A ∪ B| = |A| + |B|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat |A|, |B|, dan |A ∩ B| (atau |A ∪ B|); (2) pastikan apakah A dan B saling lepas; (3) substitusi ke rumus lalu hitung besaran yang dicari; (4) verifikasi bahwa hasil berada pada selang [max(|A|, |B|), |A| + |B|].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A| = 12, |B| = 9, dan |A ∩ B| = 4. Maka |A ∪ B| = 12 + 9 - 4 = 17. Cek: 12 ≤ 17 ≤ 21. Latihan: Jika |P| = 18, |Q| = 14, dan |P ∪ Q| = 25, hitung |P ∩ Q|. Kunci: 18 + 14 - 25 = 7.</p>
  <h4>Batas Cakupan</h4><p>Perluasan inklusi-eksklusi untuk tiga himpunan atau lebih ditangani secara bertahap pada Bab 6 dan soal cerita pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: perhitungan gabungan (2C) dan kardinalitas irisan (1E). Melanjutkan ke: verifikasi gabungan dengan string bit OR (2E). Rujukan: Rosen (2019), Bab 2.2, hlm. 136.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjumlahkan |A| + |B| tanpa mengurangkan |A ∩ B| ketika kedua himpunan tidak saling lepas.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi hasil gabungan dengan string bit OR</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan hasil gabungan lewat representasi biner operasi OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan operasi bit OR (∨) untuk memeriksa hasil gabungan dua himpunan bagian dari semesta hingga U.</p>
  <h4>Poin bahasan</h4><p>String bit A dan B; aturan kolom 0 ∨ 0 = 0 sedangkan pasangan lain menghasilkan 1; rekonsiliasi jumlah bit 1 dengan |A ∪ B|.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bit b_A[i], b_B[i] ∈ {0, 1}, bit gabungan memenuhi b_{A∪B}[i] = max(b_A[i], b_B[i]) = b_A[i] ∨ b_B[i].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis string bit A dan B pada urutan U yang sama; (2) isi 1 pada setiap posisi yang memiliki minimal satu angka 1; (3) konversi balik ke himpunan; (4) pastikan jumlah bit 1 sama dengan hasil |A| + |B| - |A ∩ B|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6}, A = {1, 3, 5} → 101010, B = {2, 3, 6} → 011001. OR menghasilkan 111011 → {1, 2, 3, 5, 6} (5 elemen = 3 + 3 - 1). Latihan: Pada U = {p, q, r, s, t}, hitung R ∪ S dengan string bit bila R = {p, r} dan S = {r, s, t}. Kunci: 10100 ∨ 00111 = 10111 → {p, r, s, t}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi struktur data bitset di tingkat perangkat keras komputer.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kardinalitas gabungan (2D) dan string bit irisan (1F). Melanjutkan ke: selisih himpunan (Bab 3). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan bit 0 pada posisi (1, 1) karena tertukar dengan operasi XOR (selisih simetris).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Selisih himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas operasi selisih himpunan (komplemen relatif) A ∖ B, penekanan bahwa urutan himpunan menentukan hasil (A ∖ B ≠ B ∖ A pada umumnya), perhitungan kardinalitas selisih, dan verifikasi keanggotaan eksklusif.</p>
  <details>
  <summary><h3>A. Anggota eksklusif himpunan pertama</h3></summary>
  <p><strong>Catatan:</strong> Memahami selisih himpunan sebagai proses menghapus seluruh elemen yang juga berada di himpunan kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih elemen dari himpunan pertama yang tidak menjadi anggota himpunan kedua, sambil mengabaikan elemen eksklusif himpunan kedua.</p>
  <h4>Poin bahasan</h4><p>Makna pengurangan himpunan: mengambil A lalu mencoret elemen anggota A ∩ B; nasib elemen di B yang tidak ada di A (diabaikan, tidak menghasilkan elemen negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen x berada di selisih A terhadap B tepat ketika x ∈ A dan x ∉ B. Tidak ada konsep 'elemen minus' dalam teori himpunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis semua elemen A; (2) temukan elemen A ∩ B; (3) hapus seluruh elemen A ∩ B dari daftar A; (4) sisa elemen itulah A ∖ B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {2, 4, 6, 8} dan B = {4, 8, 12}. Elemen bersama adalah {4, 8}; mencoretnya dari A menghasilkan {2, 6}. Elemen 12 diabaikan karena bukan anggota A. Latihan: Tentukan daftar pelanggan aktif X = {Ani, Budi, Cici, Dani} yang belum membeli produk promo Y = {Budi, Dani, Eko}. Kunci: {Ani, Cici}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengurangan aljabar biasa pada bilangan atau multihimpunan (bag).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan himpunan (Bab 1). Melanjutkan ke: lambang selisih dan komplemen relatif (3B). Rujukan: Lipschutz (1998), Bab 1, Seksi 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan elemen 12 ke hasil A ∖ B atau menganggap selisih himpunan sama dengan selisih simetris.</p>
  </details>
  <details>
  <summary><h3>B. Lambang selisih dan definisi komplemen relatif</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan selisih memakai simbol baku A ∖ B atau A - B dan memahaminya sebagai komplemen relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis dan membaca definisi formal A ∖ B = {x : x ∈ A ∧ x ∉ B} serta memahami padanan notasi A - B.</p>
  <h4>Poin bahasan</h4><p>Notasi backslash A ∖ B dan tanda kurang A - B; istilah komplemen relatif B terhadap A; hubungan A ∖ B = A ∖ (A ∩ B) dan A ∖ B ⊆ A.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih A dan B ditulis A ∖ B = {x ∈ U : x ∈ A ∧ x ∉ B}. Sebagian buku menulisnya A - B; keduanya memiliki arti yang sama dalam konteks himpunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi pernyataan verbal ke simbol: (1) tentukan himpunan asal (yang 'diambil'); (2) tentukan himpunan pengecualian (yang 'bukan'); (3) tulis 'asal ∖ pengecualian' = {x : x ∈ asal ∧ x ∉ pengecualian}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan bilangan asli kurang dari atau sama dengan 10 yang bukan kelipatan 3 ditulis A ∖ B dengan A = {1..10} dan B = {3, 6, 9}, hasilnya {1, 2, 4, 5, 7, 8, 10}. Latihan: Nyatakan himpunan bilangan prima ≤ 15 yang bukan bilangan ganjil memakai notasi selisih. Kunci: P ∖ G = {2}.</p>
  <h4>Batas Cakupan</h4><p>Komplemen absolut terhadap semesta U dibahas tersendiri di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: anggota eksklusif (3A). Melanjutkan ke: ketidakkomutatifan selisih (3C). Rujukan: Halmos (1960), Seksi 5.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan 'A kecuali B' menjadi B ∖ A saat menerjemahkan kalimat soal.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakkomutatifan selisih dan perbandingan arah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konkret bahwa A ∖ B dan B ∖ A umumnya merupakan dua himpunan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung A ∖ B dan B ∖ A secara terpisah lalu mengidentifikasi syarat kapan keduanya sama.</p>
  <h4>Poin bahasan</h4><p>Contoh penyangkal A ∖ B ≠ B ∖ A; partisi A ∪ B menjadi tiga bagian saling lepas (A ∖ B, A ∩ B, B ∖ A); syarat khusus A ∖ B = B ∖ A tepat ketika A = B.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum A ∖ B ≠ B ∖ A. Bahkan, A ∖ B dan B ∖ A selalu saling lepas: (A ∖ B) ∩ (B ∖ A) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua himpunan dengan menghitung: (1) A ∖ B; (2) B ∖ A; (3) periksa apakah masih ada elemen berbeda di antara keduanya. Bila A ⊆ B maka A ∖ B = ∅, namun B ∖ A belum tentu kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2, 3, 4} dan B = {3, 4, 5}. Didapat A ∖ B = {1, 2} sedangkan B ∖ A = {5}, jelas berbeda. Latihan: Diberikan P = {a, b} dan Q = {a, b, c, d}, hitung P ∖ Q dan Q ∖ P. Kunci: P ∖ Q = ∅ dan Q ∖ P = {c, d}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal bahwa A ∖ B = B ∖ A ↔ A = B diserahkan ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: lambang selisih (3B). Melanjutkan ke: kardinalitas selisih (3D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan selisih himpunan bersifat komutatif seperti irisan dan gabungan.</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas selisih dan kasus khusus himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak anggota A ∖ B dari ukuran A dan irisan A ∩ B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan |A ∖ B| = |A| - |A ∩ B| serta mengenali kesalahan rumus |A| - |B| saat B tidak termuat di A.</p>
  <h4>Poin bahasan</h4><p>Rumus |A ∖ B| = |A| - |A ∩ B|; kasus khusus B ⊆ A menghasilkan |A ∖ B| = |A| - |B|; kasus saling lepas A ∩ B = ∅ menghasilkan |A ∖ B| = |A|.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan hingga A dan B berlaku |A ∖ B| = |A| - |A ∩ B|. Secara umum |A ∖ B| ≠ |A| - |B| kecuali bila B ⊆ A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) temukan |A| dan |A ∩ B|; (2) kurangkan |A| dengan |A ∩ B|; (3) periksa apakah hasil selalu bernilai tak negatif dan ≤ |A|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A| = 15, |B| = 20, dan |A ∩ B| = 6. Maka |A ∖ B| = 15 - 6 = 9 (bukan 15 - 20 = -5 yang mustahil untuk ukuran himpunan). Latihan: Jika |M| = 24, |N| = 10, dan N ⊆ M, hitung |M ∖ N| dan |N ∖ M|. Kunci: |M ∖ N| = 14 dan |N ∖ M| = 0.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi soal cerita pembagian dua kelompok dibahas lengkap di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: ketidakkomutatifan selisih (3C). Melanjutkan ke: verifikasi selisih dan uji elemen (3E). Rujukan: Epp (2020), Bab 6.1, hlm. 382–385.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan |A| - |B| secara mentah sehingga menghasilkan bilangan negatif atau angka yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi hasil selisih dan pengkodean biner</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada elemen B yang lolos masuk ke A ∖ B melalui uji dua arah dan string bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi A ∖ B dengan memastikan (A ∖ B) ∩ B = ∅ dan (A ∖ B) ∪ (A ∩ B) = A, serta memakai string bit AND-NOT.</p>
  <h4>Poin bahasan</h4><p>Dua uji rekonsiliasi hasil selisih; representasi string bit b_A ∧ (¬b_B); konversi kembali ke himpunan untuk audit.</p>
  <h4>Definisi &amp; notasi</h4><p>String bit A ∖ B bernilai 1 hanya pada posisi i saat bit_i(A) = 1 dan bit_i(B) = 0; pasangan (1, 1), (0, 1), dan (0, 0) seluruhnya menghasilkan 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) cek setiap anggota hasil memang anggota A; (2) cek tidak ada anggota hasil yang juga anggota B; (3) cek jumlah |hasil| + |A ∩ B| = |A|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6}, A = {1, 2, 4, 5} → 110110, B = {2, 3, 5} → 011010. Nilai ¬B = 100101, sehingga A ∧ (¬B) = 100100 → A ∖ B = {1, 4}. Cek: |{1, 4}| + |{2, 5}| = 2 + 2 = 4 = |A|. Latihan: Verifikasi klaim {10, 20, 30, 40} ∖ {20, 50} = {10, 30, 40, 50}. Kunci: Salah; 50 bukan anggota himpunan pertama, hasil benar {10, 30, 40}.</p>
  <h4>Batas Cakupan</h4><p>Hukum selisih A ∖ B = A ∩ B^c dibahas secara operasional di Bab 4 dan dibuktikan formal di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kardinalitas selisih (3D). Melanjutkan ke: komplemen himpunan (Bab 4). Rujukan: Rosen (2019), Bab 2.2, hlm. 135 &amp; 142.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan balik bahwa hasil A ∖ B harus selalu berupa himpunan bagian dari A.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Komplemen himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komplemen absolut terhadap semesta pembicaraan U, ketergantungan mutlak hasil komplemen pada pilihan U, notasi A^c dan A', perhitungan komplemen pada himpunan bilangan dan kata, kardinalitas |A^c| = |U| - |A|, serta pemeriksaan string bit NOT.</p>
  <details>
  <summary><h3>A. Peran wajib semesta pembicaraan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa komplemen sebuah himpunan tidak bermakna tanpa penetapan himpunan semesta U terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa hasil komplemen himpunan yang sama berubah ketika semesta U diperluas atau dipersempit.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan komplemen pada semesta U; definisi verbal 'anggota U di luar A'; perbedaan himpunan A yang sama dalam semesta ℕ, ℤ, atau {1..10}.</p>
  <h4>Definisi &amp; notasi</h4><p>Komplemen himpunan A terhadap semesta U adalah himpunan semua elemen U yang tidak termasuk anggota A, sehingga selalu berlaku A^c = U ∖ A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi dan tulis U secara eksplisit sebelum mulai menghitung; (2) pastikan A ⊆ U; (3) pilih seluruh anggota U yang bukan anggota A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk A = {2, 4}, jika U1 = {1, 2, 3, 4, 5} maka A^c = {1, 3, 5}. Jika semesta diubah menjadi U2 = {1, 2, 3, 4, 5, 6, 7}, maka A^c = {1, 3, 5, 6, 7}. Latihan: Tentukan komplemen B = {a, e} terhadap U_vokal = {a, i, u, e, o} dan terhadap U_awal = {a, b, c, d, e}. Kunci: {i, u, o} dan {b, c, d}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paradoks 'himpunan semua himpunan' atau ketiadaan semesta universal dalam ZFC (ranah teori himpunan aksiomatis lanjutan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: selisih himpunan (Bab 3). Melanjutkan ke: lambang komplemen dan definisi formal (4B). Rujukan: Halmos (1960), Seksi 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis komplemen sebuah himpunan tanpa menyebutkan atau memeriksa semesta U yang berlaku.</p>
  </details>
  <details>
  <summary><h3>B. Lambang komplemen dan hubungan dengan selisih</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ragam notasi baku untuk komplemen dan menyatakannya dalam pembentuk himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menulis komplemen memakai notasi A^c, A', atau Ā secara konsisten serta menghubungkannya dengan selisih U ∖ A.</p>
  <h4>Poin bahasan</h4><p>Ragam notasi: A^c (paling baku dalam teks analisis), A' (teks sekolah), Ā (teks rekayasa/logika); kesetaraan A^c = {x ∈ U : x ∉ A} = U ∖ A.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam buku ini dipakai notasi utama A^c = {x ∈ U : x ∉ A}. Semua notasi alternatif (A', Ā) hanya diperkenalkan untuk kelancaran membaca pustaka lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah translasi: (1) tetapkan semesta U; (2) ubah predikat x ∈ A menjadi negasinya ¬(x ∈ A); (3) tulis A^c = {x ∈ U : ¬P(x)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada U = ℝ, bila A = {x ∈ ℝ : x ≥ 5}, maka A^c = {x ∈ ℝ : x kurang dari 5}. Perhatikan batas x = 5 berpindah dari termasuk (≥) menjadi tidak termasuk. Latihan: Pada U = ℤ, nyatakan komplemen dari K = {x ∈ ℤ : -2 kurang dari x ≤ 4}. Kunci: {x ∈ ℤ : x ≤ -2 ∨ x lebih dari 4}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan hukum De Morgan untuk negasi gabungan/irisan (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: peran semesta (4A). Melanjutkan ke: perhitungan komplemen pada semesta bilangan (4C). Rujukan: Rosen (2019), Bab 2.2, hlm. 135.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tanda ketaksamaan batas tetap ikut di komplemen (misal komplemen x ≥ 5 keliru ditulis x ≤ 5).</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan komplemen pada himpunan bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komplemen himpunan bilangan diskrit (kelipatan, prima, pembagi) dan memisahkan kasus batas 0 dan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan A^c pada semesta bilangan bulat kecil atau bilangan asli dengan memperhatikan status 0 dan 1 (misal 1 bukan prima maupun komposit).</p>
  <h4>Poin bahasan</h4><p>Komplemen himpunan bilangan genap/ganjil, prima/nonprima, kelipatan tertentu; penanganan teliti terhadap angka 1 pada komplemen bilangan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada semesta U = {1, 2, ..., n}, bilangan prima adalah bilangan dengan tepat dua pembagi positif (1 dan dirinya sendiri). Jadi 1 bukan anggota himpunan prima, sehingga 1 selalu masuk ke komplemennya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis daftar lengkap U (untuk n kecil); (2) tandai semua anggota A; (3) kumpulkan semua anggota U yang tidak bertanda; (4) periksa ulang batas awal dan batas akhir U (misal apakah 0 atau n termasuk).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}. Misalkan P = {2, 3, 5, 7} (prima). Maka P^c = {1, 4, 6, 8, 9, 10} (perhatikan 1 ikut masuk ke P^c). Latihan: Pada U = {0, 1, 2, ..., 9}, tentukan komplemen dari M = {x ∈ U : x kelipatan 3 positif}. Kunci: {0, 1, 2, 4, 5, 7, 8}.</p>
  <h4>Batas Cakupan</h4><p>Komplemen interval real kontinu dibahas secara khusus di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: lambang komplemen (4B). Melanjutkan ke: kardinalitas komplemen (4D). Rujukan: Lipschutz (1998), Bab 1, Seksi 1.6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan angka 1 ke komplemen himpunan bilangan prima atau lupa memasukkan angka 0 ke komplemen himpunan kelipatan positif.</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas komplemen dan prinsip pelengkap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran komplemen atau ukuran himpunan asal secara efisien dengan pengurangan dari |U|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai rumus |A^c| = |U| - |A| untuk menyelesaikan hitungan himpunan berukuran besar secara cepat.</p>
  <h4>Poin bahasan</h4><p>Rumus |A^c| = |U| - |A|; akibat |A| + |A^c| = |U|; strategi menghitung 'setidaknya satu' melalui komplemen 'tidak ada sama sekali'.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semesta hingga U dan A ⊆ U berlaku |A^c| = |U| - |A|, sehingga |A| = |U| - |A^c|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung total elemen semesta |U|; (2) hitung ukuran bagian yang lebih mudah dihitung (|A| atau |A^c|); (3) kurangkan dari |U| untuk memperoleh ukuran sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari U = {1, 2, ..., 100}, berapa banyak bilangan yang bukan kelipatan 5? Kelipatan 5 berjumlah 100 / 5 = 20. Maka banyak yang bukan kelipatan 5 adalah 100 - 20 = 80. Latihan: Dari U = {1, 2, ..., 60}, hitung |K^c| jika K adalah himpunan kelipatan 4. Kunci: |K| = 15, sehingga |K^c| = 60 - 15 = 45.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peluang kejadian komplemen P(A^c) = 1 - P(A) karena menjadi milik cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: perhitungan komplemen bilangan (4C). Melanjutkan ke: kesetaraan operasional A ∖ B dengan A ∩ B^c (4E). Rujukan: Epp (2020), Bab 6.1, hlm. 383.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung |U| pada rentang inklusif a sampai b (memakai b - a alih-alih b - a + 1).</p>
  </details>
  <details>
  <summary><h3>E. Menghitung selisih menggunakan irisan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan cara hitung alternatif A ∖ B melalui pasangan operasi A ∩ B^c saat semesta U sudah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung A ∖ B lewat dua langkah: mencari B^c terlebih dahulu terhadap U, lalu mengiriskannya dengan A, serta membandingkan hasilnya dengan cara langsung.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan hasil hitung A ∖ B dan A ∩ B^c pada semesta U; syarat bahwa kedua cara memberi hasil identik saat A, B ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada semesta tetap U dengan A ⊆ U dan B ⊆ U, setiap elemen x yang memenuhi x ∈ A ∧ x ∉ B sekaligus memenuhi x ∈ A ∧ x ∈ B^c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan A dan B sama-sama termuat di U; (2) hitung B^c = U ∖ B; (3) hitung A ∩ B^c; (4) cocokkan hasilnya dengan A ∖ B langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6, 7, 8}, A = {2, 3, 5, 7}, B = {1, 3, 4, 7}. Maka B^c = {2, 5, 6, 8}, lalu A ∩ B^c = {2, 5}, sama persis dengan A ∖ B. Latihan: Gunakan cara A ∩ B^c untuk menghitung {a, b, c, d} ∖ {b, d, e} pada U = {a, b, c, d, e, f}. Kunci: B^c = {a, c, f}, sehingga A ∩ B^c = {a, c}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal kesamaan A ∖ B = A ∩ B^c dengan dua arah inklusi himpunan menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kardinalitas komplemen (4D) dan selisih himpunan (Bab 3). Melanjutkan ke: verifikasi komplemen dengan string bit NOT (4F). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan cara A ∩ B^c ketika semesta U belum lengkap menampung seluruh anggota A.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi komplemen dengan string bit NOT</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hasil komplemen dengan membalik setiap bit pada representasi biner himpunan A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung komplemen A^c dengan membalik bit 0 ↔ 1 dan memeriksa bahwa A ∪ A^c = U serta A ∩ A^c = ∅.</p>
  <h4>Poin bahasan</h4><p>Operasi bitwise NOT pada string sepanjang |U|; uji partisi U menjadi A dan A^c; pengecekan jumlah bit 1 sebelum dan sesudah pembalikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b_A[i] adalah bit ke-i dari A, maka b_{A^c}[i] = 1 - b_A[i]. Jumlah bit 1 pada b_A dan b_{A^c} selalu berjumlah |U|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis string bit A terhadap U; (2) ubah setiap 1 menjadi 0 dan setiap 0 menjadi 1; (3) konversi balik ke elemen U; (4) lakukan uji AND (harus semua 0) dan uji OR (harus semua 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5}, A = {1, 4} → 10010. Pembalikan bit memberi 01101 → A^c = {2, 3, 5}. Uji: 10010 ∧ 01101 = 00000 dan 10010 ∨ 01101 = 11111. Latihan: Pada U = {k, l, m, n, o, p}, verifikasi komplemen dari {k, m, p} lewat string bit. Kunci: 101001 → 010110 → {l, n, o}.</p>
  <h4>Batas Cakupan</h4><p>Komplemen ganda (A^c)^c dibahas terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: selisih lewat komplemen (4E). Melanjutkan ke: selisih simetris (Bab 5). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu bit di ujung saat membalik string biner panjang sehingga panjang string hasil tidak lagi sama dengan |U|.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Selisih simetris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas operasi selisih simetris A △ B (juga ditulis A ⊕ B), yaitu himpunan semua elemen yang tepat berada di salah satu dari dua himpunan saja. Fokus diletakkan pada dua rumus hitung yang setara, sifat komutatifnya, kardinalitasnya, dan operasi XOR pada string bit.</p>
  <details>
  <summary><h3>A. Anggota yang tepat berada di satu himpunan</h3></summary>
  <p><strong>Catatan:</strong> Memahami selisih simetris sebagai pasangan eksklusif yang membuang seluruh anggota bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih elemen yang hanya berada di A atau hanya berada di B serta membuang seluruh elemen A ∩ B.</p>
  <h4>Poin bahasan</h4><p>Makna 'atau eksklusif' (XOR) pada himpunan; perbedaan tegas antara gabungan A ∪ B (inklusif) dan selisih simetris (eksklusif); kasus saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen x berada di selisih simetris A dan B jika dan hanya jika tepat satu dari pernyataan x ∈ A atau x ∈ B bernilai benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kumpulkan semua elemen di A ∖ B; (2) kumpulkan semua elemen di B ∖ A; (3) gabungkan keduanya tanpa elemen bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {merah, biru, hijau} dan B = {biru, kuning, hijau}. Yang hanya di A adalah {merah}; yang hanya di B adalah {kuning}. Maka selisih simetrisnya {merah, kuning}. Latihan: Tentukan daftar file yang hanya ada di satu folder jika Folder1 = {a.pdf, b.pdf, c.pdf} dan Folder2 = {b.pdf, c.pdf, d.pdf, e.pdf}. Kunci: {a.pdf, d.pdf, e.pdf}.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi dua sabit berseberangan pada diagram Venn menjadi milik Buku 21.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: gabungan (Bab 2) dan selisih (Bab 3). Melanjutkan ke: lambang khusus dan dua rumus hitung (5B). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara selisih biasa A ∖ B (yang hanya menyisakan milik A) dan selisih simetris (yang menyertakan juga elemen eksklusif B).</p>
  </details>
  <details>
  <summary><h3>B. Lambang baku dan dua cara hitung selisih simetris</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan selisih simetris dengan notasi △ atau ⊕ serta membandingkan dua rumus operasionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung A △ B baik dengan (A ∖ B) ∪ (B ∖ A) maupun dengan (A ∪ B) ∖ (A ∩ B).</p>
  <h4>Poin bahasan</h4><p>Notasi A △ B dan A ⊕ B; rumus gabungan dua selisih (A ∖ B) ∪ (B ∖ A); rumus gabungan dikurang irisan (A ∪ B) ∖ (A ∩ B).</p>
  <h4>Definisi &amp; notasi</h4><p>A △ B = (A ∖ B) ∪ (B ∖ A) = (A ∪ B) ∖ (A ∩ B). Kedua rumus selalu menghasilkan himpunan yang sama untuk sembarang dua himpunan A dan B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara 1: hitung A ∖ B dan B ∖ A lalu gabungkan. Cara 2: hitung A ∪ B dan A ∩ B lalu kurangkan A ∩ B dari A ∪ B. Gunakan Cara 2 bila irisan mudah dikenali sejak awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2, 3, 4, 5}, B = {4, 5, 6, 7}. Cara 1: {1, 2, 3} ∪ {6, 7} = {1, 2, 3, 6, 7}. Cara 2: {1, 2, 3, 4, 5, 6, 7} ∖ {4, 5} = {1, 2, 3, 6, 7}. Latihan: Hitung {10, 20, 30} △ {20, 30, 40, 50} dengan kedua cara. Kunci: {10, 40, 50}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian identitas umum aljabar himpunan untuk operator △ (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: anggota tepat satu himpunan (5A). Melanjutkan ke: kasus khusus dan sifat dasar selisih simetris (5C). Rujukan: Rosen (2019), Bab 2.2, hlm. 139–140.</p>
  <h4>Kesalahan umum</h4><p>Menulis (A ∪ B) ∖ (A ∩ B) lalu keliru membuang seluruh A ∪ B ketika irisan sama dengan salah satu himpunan.</p>
  </details>
  <details>
  <summary><h3>C. Kasus khusus selisih simetris pada dua himpunan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali hasil cepat A △ B pada kondisi istimewa seperti saling lepas, identik, atau himpunan bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan hasil A △ B secara langsung tanpa perhitungan panjang untuk kasus A = B, A ∩ B = ∅, dan A ⊆ B.</p>
  <h4>Poin bahasan</h4><p>A △ A = ∅; A △ ∅ = A; bila A ∩ B = ∅ maka A △ B = A ∪ B; bila A ⊆ B maka A △ B = B ∖ A; kesimetrian A △ B = B △ A.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari definisi, A △ B = B △ A (bersifat simetris/komutatif). Khusus pada A = B diperoleh A △ A = ∅ karena tidak ada elemen eksklusif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menghitung penuh, periksa cepat: (1) apakah A = B? Bila ya, hasil ∅. (2) apakah saling lepas? Bila ya, hasil A ∪ B. (3) apakah satu himpunan termuat dalam yang lain? Bila ya, cukup kurangkan yang kecil dari yang besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {2, 4, 6} △ {2, 4, 6} = ∅; {1, 3} △ {2, 4} = {1, 2, 3, 4}; {1, 2} △ {1, 2, 3, 4, 5} = {3, 4, 5}. Latihan: Tanpa mendaftar panjang, tentukan ℝ △ ℚ (dengan ℚ ⊆ ℝ). Kunci: ℝ ∖ ℚ, yakni himpunan bilangan irasional.</p>
  <h4>Batas Cakupan</h4><p>Sifat grup abelian pada himpunan kuasa dengan operasi △ berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: dua cara hitung selisih simetris (5B). Melanjutkan ke: kardinalitas selisih simetris (5D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menyangka A △ A = A (mengikuti sifat idempoten gabungan/irisan) padahal seharusnya ∅.</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas selisih simetris</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak elemen pada selisih simetris dari |A|, |B|, dan |A ∩ B|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai rumus |A △ B| = |A| + |B| - 2|A ∩ B| dan memeriksa konsistensinya terhadap |A ∪ B| - |A ∩ B|.</p>
  <h4>Poin bahasan</h4><p>Penurunan hitung dari dua bagian saling lepas |A ∖ B| + |B ∖ A|; koefisien pengurang 2 pada |A ∩ B|; batas 0 ≤ |A △ B| ≤ |A| + |B|.</p>
  <h4>Definisi &amp; notasi</h4><p>|A △ B| = |A ∖ B| + |B ∖ A| = |A| + |B| - 2|A ∩ B| = |A ∪ B| - |A ∩ B|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat |A|, |B|, dan |A ∩ B|; (2) kalikan |A ∩ B| dengan 2; (3) kurangkan dari jumlah |A| + |B|; (4) cocokkan terhadap hasil |A ∪ B| - |A ∩ B|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A| = 14, |B| = 10, |A ∩ B| = 4. Maka |A △ B| = 14 + 10 - 2(4) = 16. Cek silang: |A ∪ B| = 20, sehingga 20 - 4 = 16. Latihan: Jika |P| = 9, |Q| = 11, dan |P △ Q| = 12, berapa |P ∩ Q|? Kunci: 2|P ∩ Q| = 20 - 12 = 8 → |P ∩ Q| = 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk himpunan hingga; perluasan ke tiga himpunan dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kasus khusus selisih simetris (5C) dan kardinalitas gabungan (2D). Melanjutkan ke: verifikasi selisih simetris memakai XOR biner (5E). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengurangkan |A ∩ B| satu kali (yang justru menghasilkan kardinalitas gabungan, bukan selisih simetris).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi selisih simetris dengan operasi bit XOR</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hasil A △ B dengan operasi logika eksklusif XOR (⊕) pada string bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung string bit A ⊕ B (bernilai 1 bila bit berbeda, 0 bila bit sama) dan mengonversinya kembali ke elemen semesta.</p>
  <h4>Poin bahasan</h4><p>Tabel bit XOR: 0⊕0=0, 1⊕0=1, 0⊕1=1, 1⊕1=0; keterkaitan antara operasi XOR dan paritas kemunculan elemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Bit ke-i dari A △ B adalah 1 jika dan hanya jika bit_i(A) ≠ bit_i(B). Bila bit keduanya 1 atau keduanya 0, hasilnya 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis string bit A dan B sejajar terhadap U; (2) tulis 1 pada kolom berbeda dan 0 pada kolom sama; (3) baca balik posisi bit 1; (4) pastikan jumlah bit 1 cocok dengan |A △ B|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6}, A = {1, 2, 4} → 110100, B = {2, 3, 4, 6} → 011101. XOR menghasilkan 101001 → A △ B = {1, 3, 6}. Latihan: Pada U = {a, b, c, d, e}, tentukan X △ Y untuk X = {a, b, d} dan Y = {b, c, d, e} via XOR. Kunci: 11010 ⊕ 01111 = 10101 → {a, c, e}.</p>
  <h4>Batas Cakupan</h4><p>Penerapan XOR pada kriptografi dan kode koreksi galat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kardinalitas selisih simetris (5D). Melanjutkan ke: irisan dan gabungan tiga himpunan (Bab 6). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Menulis 1 pada pasangan bit (1, 1) karena terbiasa dengan aturan OR gabungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Irisan dan gabungan tiga himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas operasi dasar dari dua himpunan ke tiga himpunan (A, B, C) dengan strategi pengerjaan bertahap, pengenalan himpunan saling lepas berpasangan dibandingkan saling lepas bersama, perhitungan kardinalitas inklusi-eksklusi tiga himpunan, serta pemeriksaan silang untuk tiga himpunan sekaligus.</p>
  <details>
  <summary><h3>A. Pengerjaan bertahap irisan tiga himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung A ∩ B ∩ C dengan mencari hasil sementara dua himpunan lalu mengiriskannya dengan himpunan ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung irisan tiga himpunan secara bertahap dan memverifikasi bahwa setiap anggota hasil memenuhi ketiga syarat serentak.</p>
  <h4>Poin bahasan</h4><p>Strategi hasil antara T = A ∩ B lalu T ∩ C; aturan berhenti cepat (bila T = ∅ maka hasil akhir pasti ∅); uji keanggotaan rangkap tiga.</p>
  <h4>Definisi &amp; notasi</h4><p>A ∩ B ∩ C = {x ∈ U : x ∈ A ∧ x ∈ B ∧ x ∈ C}. Komputasi dilakukan sebagai (A ∩ B) ∩ C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih dua himpunan paling kecil terlebih dahulu untuk meminimalkan beban uji; (2) hitung T = A ∩ B; (3) jika T = ∅ langsung simpulkan ∅; (4) uji setiap anggota T terhadap C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2, 3, 4, 6}, B = {2, 4, 6, 8}, C = {3, 4, 6, 9}. T = A ∩ B = {2, 4, 6}. Lalu T ∩ C = {4, 6}. Latihan: Hitung irisan tiga himpunan faktor F(12), F(18), dan F(30). Kunci: F(12) ∩ F(18) = {1, 2, 3, 6}; diiriskan F(30) menghasilkan {1, 2, 3, 6}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal sifat asosiatif dibahas di Buku 23; verifikasi pengelompokan dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan dua himpunan (Bab 1). Melanjutkan ke: gabungan tiga himpunan bertahap (6B). Rujukan: Lipschutz (1998), Bab 1, Seksi 1.6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan elemen yang muncul di dua dari tiga himpunan ke dalam hasil A ∩ B ∩ C.</p>
  </details>
  <details>
  <summary><h3>B. Pengerjaan bertahap gabungan tiga himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung A ∪ B ∪ C dengan menggabungkan dua himpunan pertama lalu menggabungkannya dengan himpunan ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun A ∪ B ∪ C secara teratur tanpa elemen duplikat dan memverifikasi batas bawah serta atas kardinalitasnya.</p>
  <h4>Poin bahasan</h4><p>Hasil sementara S = A ∪ B lalu S ∪ C; batas max(|A|, |B|, |C|) ≤ |A ∪ B ∪ C| ≤ |A| + |B| + |C|; penghilangan elemen kembar.</p>
  <h4>Definisi &amp; notasi</h4><p>A ∪ B ∪ C = {x ∈ U : x ∈ A ∨ x ∈ B ∨ x ∈ C}. Komputasi bertahap memakai S = A ∪ B kemudian S ∪ C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gabungkan A dan B menjadi S; (2) periksa setiap elemen C satu per satu; (3) tambahkan ke S hanya elemen C yang belum ada di S; (4) urutkan hasil agar mudah diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 3, 5}, B = {2, 3, 6}, C = {3, 4, 6, 7}. S = A ∪ B = {1, 2, 3, 5, 6}. Tambahkan elemen C yang baru (4 dan 7) → {1, 2, 3, 4, 5, 6, 7}. Latihan: Hitung X ∪ Y ∪ Z untuk X = {a, b}, Y = {b, c, d}, dan Z = {a, d, e}. Kunci: {a, b, c, d, e}.</p>
  <h4>Batas Cakupan</h4><p>Gabungan terindeks untuk n himpunan secara umum dibahas ringkas sebagai perluasan notasi pada Bab 9 atau lanjutan di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: gabungan dua himpunan (Bab 2) dan irisan tiga himpunan (6A). Melanjutkan ke: beda saling lepas bersama dan berpasangan (6C). Rujukan: Rosen (2019), Bab 2.2, hlm. 140–141.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan elemen yang muncul hanya di himpunan ketiga atau membiarkan elemen bersama tertulis dua kali.</p>
  </details>
  <details>
  <summary><h3>C. Saling lepas berpasangan lawan saling lepas bersama</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kondisi A ∩ B ∩ C = ∅ dari kondisi lebih kuat bahwa setiap pasangan saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji ketiga irisan pasangan (A ∩ B, A ∩ C, B ∩ C) untuk memastikan apakah tiga himpunan benar-benar saling lepas berpasangan (mutually disjoint).</p>
  <h4>Poin bahasan</h4><p>Definisi saling lepas bersama (A ∩ B ∩ C = ∅) versus saling lepas berpasangan (A ∩ B = A ∩ C = B ∩ C = ∅); contoh penyangkal yang hanya memenuhi salah satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Saling lepas berpasangan selalu mengakibatkan saling lepas bersama, tetapi kebalikannya tidak berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) hitung A ∩ B, A ∩ C, dan B ∩ C; (2) bila ketiganya ∅, simpulkan saling lepas berpasangan; (3) bila minimal satu tidak kosong tetapi A ∩ B ∩ C = ∅, simpulkan hanya saling lepas bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2}, B = {2, 3}, C = {3, 1}. Maka A ∩ B = {2}, B ∩ C = {3}, A ∩ C = {1} (tidak ada pasangan saling lepas), namun A ∩ B ∩ C = ∅. Latihan: Cek jenis saling lepas bagi P = {1, 4}, Q = {2, 5}, R = {3, 6}. Kunci: Saling lepas berpasangan karena seluruh irisan pasangan adalah ∅.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konsep partisi keluarga himpunan secara menyeluruh (yang dirujuk ke Buku 20 dan rumpun relasi ekuivalensi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan tiga himpunan (6A). Melanjutkan ke: prinsip inklusi-eksklusi tiga himpunan (6D). Rujukan: Epp (2020), Bab 6.1, hlm. 384.</p>
  <h4>Kesalahan umum</h4><p>Menganggap A ∩ B ∩ C = ∅ otomatis membuat |A ∪ B ∪ C| = |A| + |B| + |C| padahal pasangan masih bisa beririsan.</p>
  </details>
  <details>
  <summary><h3>D. Kardinalitas gabungan tiga himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung |A ∪ B ∪ C| tanpa penghitungan ganda lewat rumus inklusi-eksklusi tiga himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai rumus inklusi-eksklusi tiga himpunan untuk mencari ukuran gabungan atau irisan rangkap tiga.</p>
  <h4>Poin bahasan</h4><p>Rumus |A ∪ B ∪ C| = |A| + |B| + |C| - |A ∩ B| - |A ∩ C| - |B ∩ C| + |A ∩ B ∩ C|; alasan penambahan kembali |A ∩ B ∩ C| (terhitung 3 - 3 = 0 kali).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap elemen yang ada di ketiga himpunan ditambahkan 3 kali, dikurangkan 3 kali, lalu ditambahkan kembali 1 kali sehingga tepat terhitung 1 kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan ukuran tunggal; (2) kurangkan jumlah ukuran tiga irisan pasangan; (3) tambahkan ukuran irisan rangkap tiga; (4) uji terhadap nilai daftar eksplisit bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A| = 10, |B| = 12, |C| = 9; |A ∩ B| = 4, |A ∩ C| = 3, |B ∩ C| = 5; |A ∩ B ∩ C| = 2. Maka |A ∪ B ∪ C| = (10+12+9) - (4+3+5) + 2 = 31 - 12 + 2 = 21. Latihan: Hitung |P ∪ Q ∪ R| jika |P|=8, |Q|=7, |R|=6, ketiga irisan pasangan masing-masing 2, dan irisan ketiganya 1. Kunci: 21 - 6 + 1 = 16.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum prinsip inklusi-eksklusi untuk k himpunan menggunakan koefisien binomial berada di cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: saling lepas berpasangan (6C) dan inklusi-eksklusi dua himpunan (2D). Melanjutkan ke: audit silang tiga himpunan dengan string bit (6E). Rujukan: Rosen (2019), Bab 2.2 &amp; Bab 8.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali |A ∩ B ∩ C| atau malah mengurangkannya untuk kedua kalinya.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi tiga himpunan dengan tabel bit tiga kolom</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit operasi irisan, gabungan, dan selisih pada tiga himpunan sekaligus melalui kode 3-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca setiap baris elemen U sebagai tripel biner (b_A, b_B, b_C) untuk memeriksa keanggotaan di A ∩ B ∩ C, A ∪ B ∪ C, maupun daerah eksklusif.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi 8 pola bit dari 000 hingga 111; jumlah elemen dengan bit (1,1,1) = |A ∩ B ∩ C|; jumlah elemen tidak 000 = |A ∪ B ∪ C|.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x ∈ U, vektor keanggotaannya adalah (1_{x∈A}, 1_{x∈B}, 1_{x∈C}) ∈ {0, 1}^3. Ada 8 kemungkinan pola keanggotaan saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis tabel tiga kolom b_A, b_B, b_C untuk setiap elemen U; (2) beri label operasi untuk tiap baris; (3) jumlahkan baris untuk mengonfirmasi seluruh rumus kardinalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4}, A = {1, 2}, B = {2, 3}, C = {2, 4}. Pola: 1→(1,0,0), 2→(1,1,1), 3→(0,1,0), 4→(0,0,1). Terlihat irisan bertiga = {2} dan gabungan bertiga = {1, 2, 3, 4}. Latihan: Buat tabel 3 kolom untuk menentukan elemen yang tepat ada di 2 himpunan jika P={1,2,3}, Q={2,3,4}, R={3,4,5}. Kunci: {2, 4} (pola 110 dan 011).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan tabel keanggotaan untuk membuktikan identitas aljabar himpunan secara umum menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kardinalitas gabungan tiga himpunan (6D). Melanjutkan ke: verifikasi sifat komutatif operasi (Bab 7). Rujukan: Rosen (2019), Bab 2.2, hlm. 138–143.</p>
  <h4>Kesalahan umum</h4><p>Keliru membaca pola (1, 1, 1) sebagai elemen tepat dua himpunan padahal termasuk ketiga himpunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemeriksaan urutan operand pada operasi dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku komputasional ketika urutan dua himpunan ditukar saat menghitung irisan, gabungan, selisih, dan selisih simetris. Fokus hanya pada uji hitung langsung dan pemilihan urutan yang paling efisien saat mengerjakan soal; pembuktian formal hukum komutatif secara aksiomatis berada pada Buku 23.</p>
  <details>
  <summary><h3>A. Uji tukar posisi pada perhitungan irisan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bahwa menukar posisi A dan B saat menghitung irisan selalu menghasilkan himpunan identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung A ∩ B dan B ∩ A secara terpisah lalu memilih himpunan yang lebih kecil di depan untuk mempercepat uji keanggotaan.</p>
  <h4>Poin bahasan</h4><p>Simetri komputasional irisan A ∩ B = B ∩ A; strategi memilih himpunan terkecil sebagai iterasi luar; pengecekan kesamaan dua himpunan hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika |A| jauh lebih kecil daripada |B|, menguji setiap elemen A apakah ada di B memerlukan maksimal |A| pemeriksaan dan memberi hasil identik dengan B ∩ A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bandingkan |A| dan |B|; (2) letakkan himpunan berkardinalitas lebih kecil sebagai daftar uji; (3) periksa tiap elemennya di himpunan kedua; (4) verifikasi dengan satu uji balik contoh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {3, 7} (2 elemen) dan B = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10} (10 elemen). Menghitung A ∩ B cukup menguji 3 dan 7 di B, hasilnya {3, 7}, sama dengan B ∩ A. Latihan: Pilih urutan termudah untuk menghitung {1, 2, ..., 50} ∩ {12, 25, 37, 50}. Kunci: uji 4 elemen {12, 25, 37, 50} → hasilnya {12, 25, 37, 50}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal A ∩ B = B ∩ A menggunakan ekuivalensi konjungsi logis menjadi milik Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan tiga himpunan (Bab 6). Melanjutkan ke: uji tukar posisi pada gabungan (7B). Rujukan: Rosen (2019), Bab 2.2, hlm. 136–137.</p>
  <h4>Kesalahan umum</h4><p>Memulai iterasi pemeriksaan dari himpunan besar sehingga membuang waktu dan meningkatkan risiko salah coret.</p>
  </details>
  <details>
  <summary><h3>B. Uji tukar posisi pada perhitungan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesamaan hasil ketika urutan operand gabungan dibalik serta memilih himpunan awal terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan hasil A ∪ B dengan B ∪ A dan memanfaatkan strategi menyalin himpunan terbesar terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Simetri komputasional gabungan A ∪ B = B ∪ A; efisiensi menyalin himpunan beranggota terbanyak terlebih dahulu; penataan elemen agar mudah diaudit.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara operasional, himpunan terbesar menjadi basis salinan awal, lalu elemen dari himpunan lebih kecil disisipkan hanya jika belum muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi himpunan dengan anggota terbanyak; (2) salin seluruh anggotanya sebagai draf hasil; (3) periksa tiap anggota himpunan yang lebih kecil dan tambahkan jika belum ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {10, 20} dan B = {5, 10, 15, 20, 25, 30}. Salin B terlebih dahulu, lalu uji 10 (sudah ada) dan 20 (sudah ada). Hasil {5, 10, 15, 20, 25, 30}. Latihan: Gunakan urutan tercepat untuk menggabungkan P = {k, m} dan Q = {a, b, c, d, e, f, m}. Kunci: {a, b, c, d, e, f, k, m}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal hukum komutatif gabungan tidak dibahas di sini dan diserahkan ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: uji tukar irisan (7A). Melanjutkan ke: perbandingan dengan operasi nonkomutatif (7C). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap urutan pencatatan elemen di dalam kurung kurawal menghasilkan dua himpunan yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Kontras antara operasi simetris dan selisih biasa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil penukaran operand pada ∩, ∪, △ melawan operasi selisih ∖.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan keempat operasi biner utama ke dalam kelompok bebas urutan dan kelompok peka urutan lewat pengujian contoh nyata.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi simetris (∩, ∪, △) lawan asimetris (∖); tabel perbandingan empat hasil tukar posisi pada pasangan himpunan yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk A = {1, 2, 3} dan B = {3, 4}, operasi ∩, ∪, dan △ selalu menghasilkan himpunan sama bila A dan B ditukar, sedangkan A ∖ B ≠ B ∖ A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih dua himpunan bertumpang tindih namun tidak identik; (2) hitung keempat operasi dalam urutan (A, B) dan (B, A); (3) tandai operasi mana yang berubah hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {2, 4, 6}, B = {4, 5}. Didapat A ∩ B = B ∩ A = {4}; A ∪ B = B ∪ A = {2, 4, 5, 6}; A △ B = B △ A = {2, 5, 6}; tetapi A ∖ B = {2, 6} ≠ {5} = B ∖ A. Latihan: Ulangi pengujian ini untuk X = {p, q} dan Y = {q, r, s}. Kunci: Hanya selisih yang berubah ({p} vs {r, s}).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komutativitas fungsi komposisi atau perkalian Kartesius (ranah rumpun 05).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: uji tukar gabungan (7B) dan selisih himpunan (Bab 3). Melanjutkan ke: pemeriksaan ganda hasil tukar operand (7D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan selisih tanpa sadar saat menyederhanakan soal cerita berbentuk 'di luar B tetapi di dalam A'.</p>
  </details>
  <details>
  <summary><h3>D. Uji silang hasil tukar operand pada himpunan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bahwa urutan penerapan dua syarat pembentuk himpunan tidak mengubah himpunan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi bahwa {x : P(x) ∧ Q(x)} menghasilkan daftar elemen identik dengan {x : Q(x) ∧ P(x)} pada domain hingga.</p>
  <h4>Poin bahasan</h4><p>Substitusi berurutan dua kondisi pada domain terbatas; penghematan langkah bila syarat yang lebih ketat disaring terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada domain U yang hingga, penyaringan awal memakai syarat dengan kandidat paling sedikit memperkecil daftar uji untuk syarat kedua tanpa mengubah hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) perkirakan jumlah elemen yang lolos syarat P dan syarat Q; (2) jalankan penyaringan dari syarat yang lebih ketat; (3) cek balik satu kali dengan urutan kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada U = {1..30}, syarat P: 'bilangan ganjil' (15 kandidat) dan Q: 'kelipatan 7' (4 kandidat: 7, 14, 21, 28). Saring Q dulu, lalu ambil yang ganjil → {7, 21}. Sama persis dengan menyaring P dulu. Latihan: Pada U = {1..24}, cari {x : x prima ∧ x habis dibagi 6}. Kunci: Mulai dari kelipatan 6 ({6, 12, 18, 24}), tak ada yang prima → ∅.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan hukum komutatif konjungsi dalam pembuktian logika dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kontras simetris dan asimetris (7C). Melanjutkan ke: latihan penyederhanaan hitung lewat penukaran urutan (7E). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan kandidat berbeda karena lupa menerapkan batas domain U saat menyaring syarat pertama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit penukaran urutan untuk operasi ganda</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan mengenali kapan penukaran operand sah dalam rangkaian beberapa operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai pasangan ekspresi yang tampak mirip apakah benar menghasilkan himpunan sama atau berbeda melalui uji elemen konkret.</p>
  <h4>Poin bahasan</h4><p>Pengujian pasangan (A ∩ B) vs (B ∩ A), (A ∖ B) vs (B ∖ A), dan (A ∪ B) ∖ C vs (A ∖ C) ∪ B dengan himpunan kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika dua ekspresi berbeda, cukup satu elemen penyangkal x yang ada di satu hasil tetapi tidak di hasil lain untuk memastikan keduanya tidak sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih himpunan uji kecil A, B, C berukuran 2–3 elemen dengan irisan tidak kosong; (2) hitung ekspresi kiri dan ekspresi kanan terpisah; (3) cari elemen pembeda bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan (A ∪ B) ∖ C dan (A ∖ C) ∪ B untuk A={1,2}, B={2,3}, C={2,3}. Kiri: {1,2,3} ∖ {2,3} = {1}. Kanan: {1} ∪ {2,3} = {1,2,3}. Berbeda; elemen penyangkal adalah 2 dan 3. Latihan: Uji apakah (A ∖ B) ∩ C sama dengan (C ∩ A) ∖ B untuk A={1,2,3}, B={2}, C={2,3,4}. Kunci: Sama, keduanya {3}.</p>
  <h4>Batas Cakupan</h4><p>Tidak merumuskan pembuktian umum untuk pasangan yang bernilai sama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: uji silang himpunan bersyarat (7D). Melanjutkan ke: pemeriksaan cepat melalui matriks biner (7F). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua ekspresi pasti sama hanya karena kebetulan menghasilkan hasil sama pada pasangan himpunan saling lepas.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan simetri melalui tabel pasangan elemen</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan daftar terurut dan tabel silang kecil untuk memastikan tidak ada bias urutan pada operasi ∩ dan ∪.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel biner perbandingan dua operand untuk memastikan simetri nilai pada kolom (A ∩ B) versus (B ∩ A) dan (A ∪ B) versus (B ∪ A).</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan b_A dan b_B dengan kolom tambahan b_A ∧ b_B, b_B ∧ b_A, b_A - b_B, dan b_B - b_A; verifikasi cepat perbedaan selisih.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap baris i semesta U, kolom selisih bernilai sama (1 vs 1 atau 0 vs 0) hanya bila bit_i(A) = bit_i(B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) isi kolom b_A dan b_B untuk setiap x ∈ U; (2) hitung kolom operasi urutan normal dan urutan terbalik; (3) bandingkan baris demi baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3}, A = {1, 2} (110), B = {2, 3} (011). Kolom A ∩ B = 010 dan B ∩ A = 010 (identik). Kolom A ∖ B = 100 sementara B ∖ A = 001 (berbeda). Latihan: Buat tabel serupa untuk A = {a, b} dan B = {a, b, c} pada U = {a, b, c}. Kunci: A ∖ B = 000, B ∖ A = 001.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi diagram Venn tidak diulang di sini (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: latihan audit penukaran urutan (7E). Melanjutkan ke: pemeriksaan pengelompokan tanda kurung (Bab 8). Rujukan: Rosen (2019), Bab 2.2, hlm. 138.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan kolom bit tanpa menukar label kepala kolom sehingga pembacaan elemen menjadi salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemeriksaan pengelompokan pada operasi berantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada perhitungan praktis saat tiga himpunan dihubungkan oleh operator yang sama dan dikelompokkan dengan tanda kurung berbeda. Kontras ditunjukkan antara operasi asosiatif (∩, ∪, △) dan operasi selisih yang tidak asosiatif. Pembuktian formal hukum asosiatif diserahkan ke Buku 23.</p>
  <details>
  <summary><h3>A. Pengelompokan berantai pada irisan tiga himpunan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bahwa (A ∩ B) ∩ C dan A ∩ (B ∩ C) menghasilkan himpunan identik pada perhitungan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung irisan tiga himpunan dengan dua cara pengelompokan dan memilih pengelompokan yang meminimalkan ukuran himpunan antara.</p>
  <h4>Poin bahasan</h4><p>Hasil antara kiri (A ∩ B) dan kanan (B ∩ C); perbandingan beban langkah hitung; kapan tanda kurung boleh dihilangkan saat menulis irisan murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiga himpunan A, B, C, kedua cara pengelompokan irisan selalu berakhir pada elemen yang sama persis: x berada di ketiganya sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung Kiri = (A ∩ B) ∩ C; (2) hitung Kanan = A ∩ (B ∩ C); (3) bandingkan himpunan antara dan hasilnya; (4) pilih jalur yang lebih dahulu mengecilkan kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1..8}, B = {4..10}, C = {9, 10, 11}. Jalur kiri: A ∩ B = {4, 5, 6, 7, 8} (5 elemen), lalu diiriskan C → ∅. Jalur kanan: B ∩ C = {9, 10} (2 elemen), lalu diiriskan A → ∅. Jalur kanan lebih hemat. Latihan: Bandingkan kedua jalur untuk P = {1,2,3,4}, Q = {2,3,5}, R = {3,5,6}. Kunci: Keduanya {3}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan hukum asosiatif secara formal (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pemeriksaan urutan operand (Bab 7). Melanjutkan ke: pengelompokan gabungan tiga himpunan (8B). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung isi tanda kurung terdalam terlebih dahulu saat menguji perbandingan dua jalur.</p>
  </details>
  <details>
  <summary><h3>B. Pengelompokan berantai pada gabungan tiga himpunan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bahwa (A ∪ B) ∪ C dan A ∪ (B ∪ C) selalu menghasilkan himpunan akhir yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kedua pengelompokan gabungan dan menghilangkan tanda kurung berlebih saat seluruh operator berupa ∪.</p>
  <h4>Poin bahasan</h4><p>Perhitungan (A ∪ B) ∪ C versus A ∪ (B ∪ C); konvensi penulisan tanpa kurung A ∪ B ∪ C; verifikasi ketiadaan duplikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua jalur pengelompokan memasukkan seluruh elemen yang ada di paling sedikit satu himpunan dari {A, B, C}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung S1 = A ∪ B lalu S1 ∪ C; (2) hitung S2 = B ∪ C lalu A ∪ S2; (3) urutkan kedua hasil akhir untuk memastikan seluruh elemen identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2}, B = {2, 3, 4}, C = {4, 5}. Kiri: {1, 2, 3, 4} ∪ {4, 5} = {1, 2, 3, 4, 5}. Kanan: {1, 2} ∪ {2, 3, 4, 5} = {1, 2, 3, 4, 5}. Latihan: Cek kedua jalur pengelompokan pada X = {a}, Y = {a, b}, Z = {c, d}. Kunci: Keduanya {a, b, c, d}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal hukum asosiatif gabungan diserahkan ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pengelompokan irisan (8A). Melanjutkan ke: pengelompokan selisih yang tidak asosiatif (8C). Rujukan: Rosen (2019), Bab 2.2, hlm. 136–137.</p>
  <h4>Kesalahan umum</h4><p>Mencampur operator ∪ dan ∩ tanpa tanda kurung lalu menganggap pengelompokan tidak berpengaruh.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakasosiatifan operasi selisih berantai</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lewat contoh konkret bahwa (A ∖ B) ∖ C umumnya berbeda dari A ∖ (B ∖ C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung (A ∖ B) ∖ C dan A ∖ (B ∖ C) secara cermat dan menemukan elemen yang menyebabkan keduanya berbeda.</p>
  <h4>Poin bahasan</h4><p>Bahaya menghilangkan tanda kurung pada selisih berantai; peran elemen yang berada di A ∩ C (atau A ∩ B ∩ C) sebagai pembeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada umumnya (A ∖ B) ∖ C ≠ A ∖ (B ∖ C). Khususnya, elemen x ∈ A ∩ B ∩ C terhapus di sisi kiri tetapi justru bertahan di sisi kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung (A ∖ B) terlebih dahulu lalu kurangkan C; (2) hitung (B ∖ C) terlebih dahulu lalu kurangkan hasilnya dari A; (3) bandingkan elemen yang ada di salah satu hasil saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2, 3, 4}, B = {2, 3}, C = {3, 4}. Kiri: ({1, 4}) ∖ {3, 4} = {1}. Kanan: {1, 2, 3, 4} ∖ {2} = {1, 3, 4}. Berbeda pada elemen 3 dan 4! Latihan: Hitung (P ∖ Q) ∖ R dan P ∖ (Q ∖ R) untuk P = {a, b, c}, Q = {b, c}, R = {c}. Kunci: Kiri = {a}, Kanan = {a, c}.</p>
  <h4>Batas Cakupan</h4><p>Analisis tanda kurung untuk operator campuran ∩, ∪, dan ∖ diperluas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pengelompokan gabungan (8B) dan selisih himpunan (Bab 3). Melanjutkan ke: pengelompokan selisih simetris (8D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis A ∖ B ∖ C tanpa kurung lalu memperlakukannya seolah sama dengan A ∖ (B ∖ C).</p>
  </details>
  <details>
  <summary><h3>D. Uji hitung pengelompokan pada selisih simetris</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku tiga himpunan di bawah operator △: setiap elemen bertahan bila muncul ganjil kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung (A △ B) △ C dan A △ (B △ C) serta memverifikasi bahwa hasilnya memuat elemen dengan kemunculan 1 atau 3 kali.</p>
  <h4>Poin bahasan</h4><p>Aturan paritas kemunculan pada A △ B △ C; kontras dengan himpunan elemen yang muncul tepat 2 kali (hilang dari hasil).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada perhitungan tiga himpunan, (A △ B) △ C = A △ (B △ C) selalu terdiri atas elemen yang berada di tepat satu himpunan atau di ketiga himpunan sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung dua cara pengelompokan bertahap; (2) lakukan uji balik dengan menghitung frekuensi kemunculan tiap elemen di A, B, dan C; (3) ambil elemen berfrekuensi ganjil (1 atau 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2, 3}, B = {2, 3, 4}, C = {3, 4, 5}. Kiri: {1, 4} △ {3, 4, 5} = {1, 3, 5}. Kanan: {1, 2, 3} △ {2, 5} = {1, 3, 5}. Cek frekuensi: 1(1), 2(2), 3(3), 4(2), 5(1) → yang ganjil {1, 3, 5}. Latihan: Tentukan (P △ Q) △ R jika P={1,2}, Q={2,3}, R={1,2,3}. Kunci: {2} (muncul 3 kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian umum sifat asosiatif △ menggunakan aritmetika modulo 2 (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: ketidakasosiatifan selisih (8C) dan selisih simetris (Bab 5). Melanjutkan ke: audit cepat tiga himpunan dengan string bit (8E). Rujukan: Rosen (2019), Bab 2.2, hlm. 140.</p>
  <h4>Kesalahan umum</h4><p>Mengira A △ B △ C hanya memuat elemen yang tepat berada di satu himpunan saja dan membuang elemen irisan bertiga A ∩ B ∩ C.</p>
  </details>
  <details>
  <summary><h3>E. Uji silang pengelompokan memakai string bit</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan barisan bit untuk memastikan hasil kedua pengelompokan dan mendeteksi letak perbedaan pada selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan operasi bit bertahap ((b_A op b_B) op b_C) melawan (b_A op (b_B op b_C)) untuk keempat operator.</p>
  <h4>Poin bahasan</h4><p>Verifikasi bitwise AND, OR, XOR (selalu identik kiri-kanan) melawan AND-NOT (berbeda kiri-kanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengkodean biner mengubah verifikasi pengelompokan tiga himpunan menjadi perhitungan satu baris per jalur sehingga meminimalkan kesalahan salin elemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis string bit A, B, C terhadap U yang tetap; (2) jalankan jalur pengelompokan kiri; (3) jalankan jalur pengelompokan kanan; (4) bandingkan bit hasil tiap posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4}, A = {1, 2, 3} (1110), B = {2, 3, 4} (0111), C = {3, 4} (0011). Selisih kiri: (1110 ∧ 1000) ∧ 1100 = 1000 → {1}. Selisih kanan: 1110 ∧ ¬(0111 ∧ 1100) = 1110 ∧ ¬(0100) = 1010 → {1, 3}. Latihan: Uji kedua pengelompokan XOR untuk string bit yang sama. Kunci: Kiri = Kanan = 1010 → {1, 3}.</p>
  <h4>Batas Cakupan</h4><p>Pengkodean sirkuit gerbang logika fisik menjadi milik Bidang Teknik Elektro.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pengelompokan selisih simetris (8D). Melanjutkan ke: operasi campuran dan tanda kurung (Bab 9). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda negasi seluruh string antara saat menghitung A ∖ (B ∖ C).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Operasi campuran dan tanda kurung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mengevaluasi ekspresi himpunan majemuk yang menggabungkan irisan, gabungan, selisih, dan komplemen. Fokus utama adalah hierarki urutan pengerjaan, pemakaian tanda kurung sebagai pengatur mutlak, strategi menulis langkah antara yang bersih, serta evaluasi terstruktur menggunakan pohon ekspresi sederhana.</p>
  <details>
  <summary><h3>A. Hierarki urutan pengerjaan operator himpunan</h3></summary>
  <p><strong>Catatan:</strong> Memahami urutan prioritas baku saat mengevaluasi ekspresi himpunan yang berisi beberapa operator berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurutkan tahapan evaluasi ekspresi campuran secara konsisten: tanda kurung terdalam, komplemen, lalu operator biner sesuai kurung.</p>
  <h4>Poin bahasan</h4><p>Urutan baku: (1) kurung terdalam, (2) komplemen terhadap U, (3) irisan dan gabungan (wajib diperjelas dengan kurung bila dicampur), (4) selisih dari kiri ke kanan bila tanpa kurung.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari perkalian dan penjumlahan bilangan, konvensi prioritas ∩ atas ∪ bervariasi antar buku; karenanya tanda kurung wajib dipakai untuk menghindari ambiguitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) garis bawahi semua tanda kurung terdalam; (2) beri label nomor urutan pengerjaan di atas setiap operator; (3) jika ada ∩ dan ∪ tanpa kurung, konfirmasi aturan buku yang dipakai atau beri kurung eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A ∪ B ∩ C bila dibaca sebagai A ∪ (B ∩ C) bisa berbeda jauh dari (A ∪ B) ∩ C. Untuk A={1,2}, B={3}, C={4}: A ∪ (B ∩ C) = {1,2}, sedangkan (A ∪ B) ∩ C = ∅. Latihan: Tentukan hasil kedua pembacaan untuk A={1}, B={2}, C={1,3}. Kunci: A ∪ (B ∩ C) = {1}, sedangkan (A ∪ B) ∩ C = {1}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata bahasa parser formal dalam ilmu komputer.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pemeriksaan pengelompokan (Bab 8). Melanjutkan ke: peran tanda kurung sebagai penentu makna (9B). Rujukan: Epp (2020), Bab 6.1, hlm. 383–385.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ∪ selalu didahulukan dari ∩ hanya karena tertulis lebih dahulu di sebelah kiri.</p>
  </details>
  <details>
  <summary><h3>B. Tanda kurung dan pemisahan cakupan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dengan tegas posisi tanda komplemen yang mengenai satu himpunan dibandingkan seluruh ekspresi di dalam kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan arti dan hasil hitung (A ∪ B)^c melawan A^c ∪ B^c, serta (A ∩ B)^c melawan A^c ∩ B^c.</p>
  <h4>Poin bahasan</h4><p>Kontras komplemen di luar kurung (A ∪ B)^c terhadap komplemen per operand A^c ∪ B^c; kontras komplemen pada selisih (A ∖ B)^c terhadap A^c ∖ B^c.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda kurung menentukan objek yang dikomplemenkan: pada (A ∪ B)^c yang dikomplemenkan adalah hasil gabungan, bukan masing-masing himpunan secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tandai batas objek di bawah atau di dalam tanda kurung sebelum simbol ^c; (2) hitung isi kurung hingga menjadi satu himpunan tunggal H; (3) barulah hitung U ∖ H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5}, A = {1, 2}, B = {2, 3}. (A ∪ B)^c = {1, 2, 3}^c = {4, 5}. Bandingkan dengan A^c ∪ B^c = {3, 4, 5} ∪ {1, 4, 5} = {1, 3, 4, 5} (sangat berbeda!). Latihan: Pada U yang sama, bandingkan (A ∩ B)^c dan A^c ∩ B^c. Kunci: (A ∩ B)^c = {1, 3, 4, 5}, sedangkan A^c ∩ B^c = {4, 5}.</p>
  <h4>Batas Cakupan</h4><p>Hukum De Morgan yang menjelaskan kesetaraan (A ∪ B)^c = A^c ∩ B^c dibuktikan secara formal di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: hierarki urutan pengerjaan (9A) dan komplemen (Bab 4). Melanjutkan ke: evaluasi irisan lalu gabungan (9C). Rujukan: Rosen (2019), Bab 2.2, hlm. 137.</p>
  <h4>Kesalahan umum</h4><p>Menyebarkan tanda komplemen masuk ke dalam kurung tanpa membalik operator ∪ menjadi ∩ atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi ekspresi irisan dan gabungan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan ekspresi majemuk seperti (A ∩ B) ∪ (A ∩ C) dan A ∪ (B ∩ C^c) dengan pencatatan langkah sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memecah ekspresi bertingkat menjadi variabel antara T1, T2, dst. lalu merakit hasil akhir dengan rapi tanpa salah salin.</p>
  <h4>Poin bahasan</h4><p>Notasi variabel sementara T1, T2; penyusunan baris evaluasi berjenjang satu langkah per baris; pemeriksaan ulang ukuran himpunan di tiap langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap operasi antara direduksi menjadi satu himpunan eksplisit berurut sebelum dimasukkan ke ekspresi tingkat berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) definisikan T1 untuk sub-ekspresi kurung pertama; (2) definisikan T2 untuk sub-ekspresi kurung kedua; (3) hitung operasi penggabung terakhir pada T1 dan T2; (4) tuliskan jawaban akhir berurut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1..8}, A = {1, 2, 3, 4}, B = {3, 4, 5, 6}, C = {2, 4, 6, 8}. Hitung (A ∩ B) ∪ (C ∖ A): T1 = A ∩ B = {3, 4}; T2 = C ∖ A = {6, 8}; hasil T1 ∪ T2 = {3, 4, 6, 8}. Latihan: Dengan U, A, B, C yang sama, hitung (A ∪ B) ∩ C^c. Kunci: A ∪ B = {1,2,3,4,5,6}, C^c = {1,3,5,7} → hasil {1, 3, 5}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan ekspresi secara aljabar menggunakan hukum distributif (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: tanda kurung dan komplemen (9B). Melanjutkan ke: audit langkah antara dan pohon ekspresi (9D). Rujukan: Lipschutz (1998), Bab 1, Seksi 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung semua operasi di dalam kepala sekaligus sehingga satu elemen terlewat pada langkah akhir.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan silang dengan pohon evaluasi dan uji elemen</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kebenaran hasil ekspresi campuran dengan melacak satu elemen uji dari daun ke akar pohon ekspresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengambil elemen dari hasil akhir dan elemen di luar hasil akhir lalu membuktikan keanggotaannya pada ekspresi asal.</p>
  <h4>Poin bahasan</h4><p>Metode uji titik sampel positif (elemen di hasil) dan negatif (elemen di U ∖ hasil); pelacakan logis bottom-up dari tiap himpunan dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah elemen x memenuhi ekspresi hanya jika nilai kebenaran (B/S) berpropagasi menjadi Benar di simpul operator paling luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih minimal dua elemen dari hasil dan dua elemen di luar hasil; (2) evaluasi status ∈ / ∉ pada A, B, C; (3) hitung status tiap operator menuju luar; (4) bila terjadi pertentangan, periksa ulang sub-ekspresi terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji hasil {3, 4, 6, 8} untuk (A ∩ B) ∪ (C ∖ A) pada data 9C. Uji x = 6: ∈A salah, ∈B benar → (A∩B) salah; ∈C benar, ∉A benar → (C∖A) benar; Salah ∪ Benar = Benar (lolos). Uji x = 2: ∈A benar, ∈B salah → (A∩B) salah; ∈C benar, ∉A salah → (C∖A) salah; hasil Salah (lolos). Latihan: Uji x = 4 dan x = 7 pada (A ∪ B) ∩ C^c. Kunci: x = 4 tidak lolos (∈C), x = 7 tidak lolos (∉ A∪B).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan sirkuit Boolean atau peta Karnaugh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: evaluasi bertingkat (9C). Melanjutkan ke: penulisan kesimpulan dan ringkasan ekspresi (9E). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji satu elemen yang paling mudah padahal galat biasanya tersembunyi di elemen perbatasan irisan.</p>
  </details>
  <details>
  <summary><h3>E. Notasi operasi terindeks untuk gabungan dan irisan majemuk</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara penulisan ringkas ⋃_{i=1}^n A_i dan ⋂_{i=1}^n A_i untuk menghitung banyak himpunan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan dan menghitung gabungan maupun irisan terindeks hingga dengan indeks kecil (n = 3 sampai 5).</p>
  <h4>Poin bahasan</h4><p>Makna notasi ⋃_{i=1}^n A_i dan ⋂_{i=1}^n A_i; evaluasi berulang secara bertahap; perbedaan indeks hingga dengan keluarga tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk keluarga himpunan A_1, A_2, ..., A_n: ⋃_{i=1}^n A_i berisi elemen yang berada di minimal satu A_i; ⋂_{i=1}^n A_i berisi elemen yang berada di seluruh A_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tuliskan setiap himpunan A_1, ..., A_n secara eksplisit; (2) untuk ⋃ kumpulkan semua elemen unik; (3) untuk ⋂ ambil elemen yang muncul pada setiap himpunan tanpa kecuali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan A_i = {i, i+1, i+2} untuk i = 1, 2, 3. Maka A_1={1,2,3}, A_2={2,3,4}, A_3={3,4,5}. Didapat ⋃_{i=1}^3 A_i = {1, 2, 3, 4, 5} dan ⋂_{i=1}^3 A_i = {3}. Latihan: Hitung ⋃ dan ⋂ untuk B_i = {1, 2, ..., 2i} dengan i = 1, 2, 3. Kunci: ⋃ = {1,2,3,4,5,6}, ⋂ = {1,2}.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan irisan/gabungan keluarga tak hingga pada analisis real (misal ⋂_{n=1}^∞ (0, 1/n) = ∅) berada di cabang Kalkulus/Analisis Real.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pohon evaluasi dan uji elemen (9D). Melanjutkan ke: operasi dengan himpunan kosong dan semesta (Bab 10). Rujukan: Rosen (2019), Bab 2.2, hlm. 140–141.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ⋂_{i=1}^n A_i berisi elemen yang muncul di lebih dari separuh himpunan, bukan di seluruh n himpunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Operasi dengan himpunan kosong dan semesta</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara sistematis hasil operasi ketika salah satu atau kedua operand adalah himpunan kosong (∅) atau himpunan semesta (U). Selain itu, ditekankan perbedaan kritis antara ∅, {∅}, dan {0} agar tidak terjadi galat saat menghitung irisan, gabungan, selisih, dan komplemen.</p>
  <details>
  <summary><h3>A. Irisan dengan himpunan kosong dan semesta</h3></summary>
  <p><strong>Catatan:</strong> Memahami perilaku ekstrem irisan saat berhadapan dengan ∅ (penyerap) dan U (netral).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan hasil A ∩ ∅ = ∅ dan A ∩ U = A secara cepat untuk sembarang himpunan A ⊆ U.</p>
  <h4>Poin bahasan</h4><p>Alasan tidak ada elemen yang mungkin berada di ∅; sifat penyerapan A ∩ ∅ = ∅; sifat netral A ∩ U = A; kasus khusus ∅ ∩ U = ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap A ⊆ U berlaku A ∩ ∅ = ∅ dan A ∩ U = A. Himpunan ∅ tidak memiliki anggota, sehingga daftar anggota bersama dengan A selalu kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa apakah salah satu operand adalah ∅; bila ya, langsung hasilkan ∅. (2) bila salah satu operand adalah U dan himpunan lainnya ⊆ U, langsung salin himpunan lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {2, 4, 6} ∩ ∅ = ∅; {2, 4, 6} ∩ {1, 2, 3, 4, 5, 6, 7} = {2, 4, 6}. Latihan: Jika U = ℤ, tentukan {x ∈ ℤ : x^2 = 9} ∩ ∅ dan {x ∈ ℤ : x^2 = 9} ∩ ℤ. Kunci: ∅ dan {-3, 3}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal hukum dominasi dan identitas irisan dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: operasi campuran (Bab 9). Melanjutkan ke: gabungan dengan kosong dan semesta (10B). Rujukan: Lipschutz (1998), Bab 1, Seksi 1.3 &amp; 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil A ∩ ∅ = A karena menyamakannya dengan aturan gabungan atau penjumlahan nol.</p>
  </details>
  <details>
  <summary><h3>B. Gabungan dengan himpunan kosong dan semesta</h3></summary>
  <p><strong>Catatan:</strong> Memahami perilaku gabungan ketika melibatkan ∅ (netral) dan U (penyerap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan A ∪ ∅ = A dan A ∪ U = U secara langsung serta membedakan keduanya dari operasi irisan.</p>
  <h4>Poin bahasan</h4><p>Sifat netral A ∪ ∅ = A; sifat penyerapan A ∪ U = U; ringkasan peran ganda ∅ dan U pada ∩ versus ∪.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap A ⊆ U berlaku A ∪ ∅ = A dan A ∪ U = U. Menambahkan nol elemen tidak mengubah A, sedangkan menggabungkan dengan seluruh semesta U menghasilkan U kembali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek apakah ada operand ∅ pada ∪ — bila ya, abaikan dan ambil operand lainnya; (2) cek apakah ada operand U pada ∪ (dengan syarat himpunan lain ⊆ U) — bila ya, hasil pasti U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {a, b} ∪ ∅ = {a, b}; {a, b} ∪ {a, b, c, d} = {a, b, c, d} = U. Latihan: Evaluasi ({1, 3} ∪ ∅) ∪ ({2} ∩ ∅). Kunci: {1, 3} ∪ ∅ = {1, 3}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peran identitas pada aljabar Boolean abstrak (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan dengan kosong dan semesta (10A). Melanjutkan ke: selisih dan komplemen melibatkan ∅ dan U (10C). Rujukan: Rosen (2019), Bab 2.2, hlm. 136.</p>
  <h4>Kesalahan umum</h4><p>Menukar peran ∅ dan U sehingga keliru menjawab A ∪ ∅ = ∅.</p>
  </details>
  <details>
  <summary><h3>C. Selisih yang melibatkan himpunan kosong dan semesta</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keempat kasus selisih ekstrem: A ∖ ∅, ∅ ∖ A, A ∖ U, dan U ∖ A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan hasil A ∖ ∅ = A dari ∅ ∖ A = ∅ serta A ∖ U = ∅ dari U ∖ A = A^c.</p>
  <h4>Poin bahasan</h4><p>Tabel empat kasus selisih ekstrem; keterkaitan A ∖ A = ∅; kasus khusus ∅^c = U dan U^c = ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada semesta U dengan A ⊆ U berlaku: A ∖ ∅ = A, ∅ ∖ A = ∅, A ∖ U = ∅, U ∖ A = A^c, ∅^c = U, dan U^c = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) baca 'dari himpunan kiri, buang yang ada di kanan'; (2) terapkan harfiah pada tiap kasus ekstrem tanpa menghafal buta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika U = {1, 2, 3, 4} dan A = {1, 3}: A ∖ ∅ = {1, 3}; ∅ ∖ A = ∅ (tidak ada yang bisa diambil dari kosong); A ∖ U = ∅ (semua anggota A terbuang); U ∖ A = {2, 4} = A^c. Latihan: Hitung (∅ ∖ {5}) ∪ ({5} ∖ ∅). Kunci: ∅ ∪ {5} = {5}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengurangan ruang vektor atau aritmetika ordinal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: gabungan dengan kosong dan semesta (10B). Melanjutkan ke: pembedaan ∅, {∅}, dan {0} dalam operasi (10D). Rujukan: Halmos (1960), Seksi 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ∅ ∖ A entah bagaimana menghasilkan komplemen negatif dari A.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan ∅, {∅}, dan {0} dalam perhitungan operasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal akibat menyamakan himpunan kosong dengan himpunan beranggota tunggal ∅ atau 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung irisan, gabungan, dan selisih yang melibatkan ∅, {∅}, dan {0} secara tepat.</p>
  <h4>Poin bahasan</h4><p>Kardinalitas |∅| = 0, |{∅}| = 1, |{0}| = 1; perbandingan keanggotaan ∅ ∈ {∅} namun ∅ ∉ ∅ dan 0 ∉ ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>∅ ≠ {∅} ≠ {0}. Hanya ∅ yang berkardinalitas 0; baik {∅} maupun {0} masing-masing memiliki tepat 1 elemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis daftar elemen di dalam kurung kurawal terluar terlebih dahulu; (2) hitung jumlah elemennya; (3) baru cocokkan elemen antar-himpunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ∅ ∩ {∅} = ∅ (tidak ada elemen di ∅); {∅} ∪ {0} = {∅, 0} (2 elemen); {∅, 0} ∖ {0} = {∅} (bukan ∅!). Latihan: Hitung ({∅} ∖ ∅) ∩ {0, ∅}. Kunci: {∅} ∩ {0, ∅} = {∅}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi bilangan ordinal von Neumann (0 = ∅, 1 = {∅}, dst.).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: selisih ekstrem (10C). Melanjutkan ke: latihan penyederhanaan hitung ekspresi berunsur ∅ dan U (10E). Rujukan: Enderton (1977), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan {∅} ∖ {∅} menjadi {∅} atau menulis hasil A ∩ {∅} = ∅ ketika A sebenarnya memuat ∅ sebagai elemen.</p>
  </details>
  <details>
  <summary><h3>E. Latihan reduksi hitung ekspresi memuat ∅ dan U</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan bertahap ekspresi majemuk yang mengandung ∅ dan U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyederhanakan ekspresi campuran berunsur ∅ dan U dengan memangkas bagian bernilai tetap sejak langkah awal.</p>
  <h4>Poin bahasan</h4><p>Strategi memangkas sub-ekspresi bernilai ∅ atau U lebih dulu; latihan gabungan A ∩ A^c = ∅ dan A ∪ A^c = U dalam rangkaian hitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ekspresi panjang, mendeteksi pasangan seperti (X ∩ X^c) → ∅ atau (X ∪ X^c) → U mempercepat perhitungan secara drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cari kurung yang langsung bernilai ∅ atau U; (2) ganti kurung tersebut dengan ∅ atau U; (3) lanjutkan pengurangan/penggabungan hingga paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung ((A ∩ A^c) ∪ B) ∩ U untuk U={1..5}, A={1,2}, B={2,4}. A ∩ A^c = ∅; ∅ ∪ B = B; B ∩ U = B = {2, 4}. Latihan: Sederhanakan ((A ∪ U) ∩ ∅^c) ∖ A^c untuk A ⊆ U. Kunci: (U ∩ U) ∖ A^c = U ∖ A^c = A.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan pembuktian formal langkah demi langkah menggunakan tabel hukum (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pembedaan ∅, {∅}, {0} (10D). Melanjutkan ke: audit kasus batas pada himpunan kosong tersembunyi (10F). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan penyederhanaan cepat (A ∩ ∅) lalu tetap menguraikan seluruh anggota A secara tidak perlu.</p>
  </details>
  <details>
  <summary><h3>F. Deteksi himpunan kosong tersembunyi dalam soal aturan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali himpunan yang ditulis dalam notasi pembentuk himpunan namun ternyata tidak memiliki satu pun anggota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa apakah himpunan aturan benar-benar tak kosong sebelum melanjutkan operasi irisan, gabungan, atau selisih.</p>
  <h4>Poin bahasan</h4><p>Contoh syarat kontradiktif pada ℕ, ℤ, dan ℝ (misal x^2 + 4 = 0 di ℝ, bilangan prima genap lebih dari 2, x kurang dari 1 dan x lebih dari 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah himpunan pembentuk S = {x ∈ D : P(x)} sama dengan ∅ jika tidak ada satu pun elemen di domain D yang memenuhi P(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa domain D terlebih dahulu (misal ℕ vs ℤ vs ℝ); (2) selesaikan P(x) di dalam D; (3) bila tak ada solusi di D, ganti S dengan ∅ sebelum menjalankan operasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan A = {x ∈ ℝ : x^2 = -9} dan B = {1, 2, 3}. Karena x^2 ≥ 0 untuk semua x ∈ ℝ, maka A = ∅. Akibatnya A ∪ B = {1, 2, 3} dan A ∩ B = ∅. Latihan: Tentukan C ∖ D bila C = {x ∈ ℕ : 3x = 5} dan D = {1, 2}. Kunci: C = ∅ (karena 5/3 ∉ ℕ), sehingga C ∖ D = ∅.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bilangan kompleks untuk x^2 = -9 berada di cabang Aljabar/Analisis Kompleks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: reduksi ekspresi berunsur ∅ dan U (10E). Melanjutkan ke: komplemen ganda (Bab 11). Rujukan: Epp (2020), Bab 6.1, hlm. 381.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai pecahan 5/3 atau bilangan negatif ke himpunan meskipun domain yang diminta adalah ℕ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Komplemen ganda dan pembalikan berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan praktis komplemen dari komplemen ((A^c)^c) serta rangkaian pembalikan berulang terhadap semesta U yang tetap. Pembuktian identitas involusi formal diserahkan ke Buku 23.</p>
  <details>
  <summary><h3>A. Makna operasional komplemen dari komplemen</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa mengambil elemen U di luar A^c mengembalikan seluruh elemen awal A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung (A^c)^c secara eksplisit lewat dua langkah selisih U ∖ (U ∖ A) dan memeriksa kecocokannya dengan A.</p>
  <h4>Poin bahasan</h4><p>Prosedur dua langkah: hitung A^c terhadap U, lalu hitung komplemen dari hasil tersebut terhadap U yang sama; syarat U tidak berubah di antara dua langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila U tetap dan A ⊆ U, maka (A^c)^c = U ∖ (U ∖ A) = A. Perubahan semesta U di tengah jalan membatalkan kesamaan ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan semesta U sama untuk kedua komplemen; (2) tulis A^c = U ∖ A; (3) tulis (A^c)^c = U ∖ A^c; (4) cocokkan daftar hasilnya dengan A awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6}, A = {2, 5}. Langkah 1: A^c = {1, 3, 4, 6}. Langkah 2: (A^c)^c = U ∖ {1, 3, 4, 6} = {2, 5} = A. Latihan: Verifikasi (B^c)^c pada U = {a, b, c, d, e} untuk B = {a, d, e}. Kunci: B^c = {b, c} → (B^c)^c = {a, d, e} = B.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal hukum involusi dua arah inklusi berada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: operasi dengan ∅ dan U (Bab 10) serta komplemen (Bab 4). Melanjutkan ke: jebakan pergantian semesta (11B). Rujukan: Halmos (1960), Seksi 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komplemen dari himpunan A berbeda jika A sendiri adalah himpunan kosong (padahal (∅^c)^c = U^c = ∅).</p>
  </details>
  <details>
  <summary><h3>B. Jebakan pergantian semesta di antara dua komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh nyata ketika komplemen kedua dilakukan terhadap semesta baru U2 ≠ U1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi dan menghitung hasil yang tepat jika semesta berubah di antara langkah komplemen pertama dan kedua.</p>
  <h4>Poin bahasan</h4><p>Kasus perluasan semesta U1 ⊂ U2; rumus hitung U2 ∖ (U1 ∖ A) = A ∪ (U2 ∖ U1); syarat kewaspadaan pembacaan soal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika komplemen pertama diambil terhadap U1 dan komplemen kedua terhadap U2 (dengan A ⊆ U1 ⊆ U2), hasilnya bukan A melainkan A ∪ (U2 ∖ U1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tandai semesta untuk setiap tanda ^c secara terpisah (misal U1 lalu U2); (2) hitung H = U1 ∖ A; (3) hitung U2 ∖ H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A = {1, 2}, U1 = {1, 2, 3, 4}, U2 = {1, 2, 3, 4, 5, 6}. Maka H = U1 ∖ A = {3, 4}. Komplemen terhadap U2 adalah {1, 2, 5, 6} ≠ {1, 2}. Latihan: Ulangi jika A = {x}, U1 = {x, y}, U2 = {x, y, z}. Kunci: H = {y}, lalu U2 ∖ H = {x, z}.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai peringatan batas semesta; konvensi baku buku ini selalu memakai satu semesta tetap U per soal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: komplemen ganda (11A). Melanjutkan ke: paritas rangkaian komplemen bertingkat (11C). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan semesta yang tercantum tersirat pada kalimat kedua soal.</p>
  </details>
  <details>
  <summary><h3>C. Aturan paritas untuk rangkaian komplemen bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan hasil (((A^c)^c)...) dengan jumlah tanda komplemen ganjil atau genap secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyederhanakan k lapis tanda komplemen pada semesta tetap U: bernilai A jika k genap dan A^c jika k ganjil.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi k genap vs k ganjil; penyederhanaan notasi berulang; penerapan pada pembalikan string bit berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ∈ ℕ+ pada semesta tetap U: jika k genap maka hasil = A; jika k ganjil maka hasil = A^c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan tidak ada operator biner di antara tanda-tanda ^c; (2) hitung total jumlah tanda komplemen k; (3) cek sisa pembagian k dibagi 2; (4) jika 0 tulis A, jika 1 tulis A^c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk U = {1..5} dan A = {1, 3}, hitung (((A^c)^c)^c) (k = 3, ganjil) → hasilnya A^c = {2, 4, 5}. Jika k = 4 (genap) → kembali ke {1, 3}. Latihan: Tentukan hasil 5 kali komplemen berturut-turut pada U = {0,1,2,3} dan B = {0, 2}. Kunci: k = 5 ganjil → B^c = {1, 3}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penerapan negasi berulang pada kalimat logika (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: jebakan pergantian semesta (11B). Melanjutkan ke: komplemen ganda pada ekspresi majemuk (11D). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung jumlah tanda komplemen akibat tanda kurung bertumpuk atau menulis 0 sebagai ganjil.</p>
  </details>
  <details>
  <summary><h3>D. Komplemen ganda pada ekspresi bertanda kurung</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola ((ekspresi)^c)^c versus bentuk yang tidak dapat saling membatalkan karena terpisah operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyederhanakan hitung ((A ∩ B)^c)^c menjadi A ∩ B, sambil membedakannya dari (A^c ∩ B)^c.</p>
  <h4>Poin bahasan</h4><p>Pemilahan kurung luar versus kurung dalam; evaluasi langsung pada pasangan himpunan contoh.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua tanda komplemen hanya saling membatalkan bila keduanya melingkupi objek ekspresi yang tepat sama tanpa operator sisipan di antaranya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) evaluasi apakah seluruh isi di antara ^c pertama dan ^c kedua terbungkus kurung yang sama; (2) bila ya, batalkan keduanya; (3) bila tidak, hitung bertahap dari dalam ke luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1..6}, A = {1, 2, 3}, B = {2, 3, 4}. Ekspresi ((A ∩ B)^c)^c langsung menghasilkan A ∩ B = {2, 3}. Sebaliknya, (A^c ∩ B)^c: A^c = {4, 5, 6}, A^c ∩ B = {4}, komplemennya {1, 2, 3, 5, 6}. Latihan: Hitung ((A ∪ B)^c)^c ∩ A^c untuk U, A, B yang sama. Kunci: (A ∪ B) ∩ A^c = {1,2,3,4} ∩ {4,5,6} = {4}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan hukum De Morgan pada (A^c ∩ B)^c (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: aturan paritas (11C). Melanjutkan ke: verifikasi pembalikan bit ganda (11E). Rujukan: Rosen (2019), Bab 2.2, hlm. 137.</p>
  <h4>Kesalahan umum</h4><p>Mencoret kedua tanda ^c pada (A^c ∪ B)^c sehingga keliru menjawab A ∪ B.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi pembalikan ganda pada string bit</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi bahwa dua kali operasi bitwise NOT mengembalikan seluruh posisi bit tepat ke kondisi semula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menunjukkan langkah b_A → ¬b_A → ¬(¬b_A) serta memastikan panjang string dan nilai tiap indeks tidak berubah.</p>
  <h4>Poin bahasan</h4><p>Tabel tiga baris (b_A, ¬b_A, ¬(¬b_A)); uji kesetaraan per bit; pengecekan jumlah bit 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bit b ∈ {0, 1}, berlaku 1 - (1 - b) = b sehingga setiap indeks kembali identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis string bit A; (2) balik semua bit menjadi ¬b_A; (3) balik kembali menjadi ¬(¬b_A); (4) bandingkan baris pertama dan ketiga kolom demi kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = {1, 2, 3, 4, 5, 6}, A = {2, 4, 5} → 010110. Baris 2 (A^c): 101001. Baris 3 ((A^c)^c): 010110 (identik dengan A). Latihan: Terapkan pembalikan 3 kali pada string 1100100. Kunci: 1100100 → 0011011 → 1100100 → 0011011.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gerbang inverter perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: komplemen ganda ekspresi (11D). Melanjutkan ke: operasi pada interval bilangan real (Bab 12). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin satu bit dari baris kedua ke baris ketiga sehingga terlihat seolah pembalikan ganda tidak kembali ke semula.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Operasi pada interval bilangan real</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas operasi himpunan dari daftar diskrit ke interval kontinu pada garis bilangan real ℝ. Perhatian khusus diberikan pada batas terbuka vs tertutup (kurung biasa vs kurung siku), penanganan titik ujung saat mengiris, menggabung, mengurang, dan mengomplemenkan interval, serta penulisan hasil sebagai gabungan interval saling lepas.</p>
  <details>
  <summary><h3>A. Irisan dua interval dan uji titik ujung</h3></summary>
  <p><strong>Catatan:</strong> Menentukan interval irisan dengan membandingkan batas kiri terbesar dan batas kanan terkecil serta status keterbukaan ujungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung irisan dua interval real (terbuka, tertutup, setengah terbuka, maupun tak hingga) beserta status tepat kedua titik ujungnya.</p>
  <h4>Poin bahasan</h4><p>Aturan max(a, c) sebagai batas kiri dan min(b, d) sebagai batas kanan; titik ujung tertutup hanya bila termasuk di kedua interval; kasus irisan berupa satu titik {b} atau kosong ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk [a, b] dan [c, d], irisan tidak kosong bila max(a, c) ≤ min(b, d) (untuk ujung terbuka, diperlukan ketaksamaan tegas). Ujung bersama masuk ke irisan tepat ketika keduanya tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan batas kiri L = max(a, c) dan batas kanan R = min(b, d); (2) bila L lebih dari R maka hasil ∅; (3) bila L = R maka hasil {L} hanya jika L termasuk di kedua interval, selain itu ∅; (4) bila L kurang dari R, uji keanggotaan L dan R pada masing-masing interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (-2, 5] ∩ [1, 7) → L = 1 (di (-2,5] dan di [1,7), jadi tertutup), R = 5 (di (-2,5] dan di [1,7), jadi tertutup) → [1, 5]. Contoh titik tunggal: [-3, 2] ∩ [2, 6] = {2}, sedangkan [-3, 2) ∩ [2, 6] = ∅. Latihan: Hitung (-∞, 4) ∩ [0, 9]. Kunci: [0, 4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi ruang metrik atau sifat keterbukaan himpunan umum (cabang Topologi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: komplemen ganda (Bab 11) dan notasi interval (Buku 20). Melanjutkan ke: gabungan dua interval (12B). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis (-3, 2) ∩ [2, 6] = {2} padahal angka 2 tidak termasuk pada interval pertama.</p>
  </details>
  <details>
  <summary><h3>B. Gabungan dua interval: menyatu lawan terpisah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kapan gabungan dua interval dapat disederhanakan menjadi satu interval dan kapan harus ditulis sebagai dua interval terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gabungan dua interval real dan menyederhanakannya bila kedua interval saling tumpang tindih atau bersentuhan di titik ujung tertutup.</p>
  <h4>Poin bahasan</h4><p>Syarat penyatuan: ada irisan atau minimal satu interval mencakup titik temu bersama; penulisan notasi gabungan A ∪ B bila kedua interval terpisah jarak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ≤ c, interval (a, b) dan (c, d) menyatu menjadi satu interval jika c kurang dari b, atau jika c = b dan minimal salah satu interval memuat titik b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) urutkan interval menurut batas kiri terkecil; (2) periksa apakah batas kanan interval pertama menyentuh atau melewati batas kiri interval kedua; (3) bila bersentuhan, cek apakah titik temu termasuk di minimal salah satu interval; (4) bila terpisah, biarkan dalam bentuk ∪.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [1, 4) ∪ [4, 7] menyatu menjadi [1, 7] karena 4 termasuk di interval kedua. Sebaliknya, [1, 4) ∪ (4, 7] tidak dapat disatukan (titik 4 hilang) dan dapat ditulis [1, 7] ∖ {4} atau [1, 4) ∪ (4, 7]. Latihan: Sederhanakan (-5, 2] ∪ (0, 6). Kunci: (-5, 6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran panjang (ukuran Lebesgue) gabungan interval.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan dua interval (12A). Melanjutkan ke: selisih dan komplemen interval (12C). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan [1, 3) ∪ (3, 5] menjadi [1, 5] sehingga secara keliru menambahkan titik 3 ke dalam himpunan.</p>
  </details>
  <details>
  <summary><h3>C. Selisih dan komplemen interval pada garis bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung A ∖ B dan A^c terhadap semesta ℝ dengan membalik status terbuka-tertutup pada setiap titik ujung yang terpotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung selisih dua interval serta komplemen interval terhadap ℝ (termasuk kasus hasil terpecah menjadi dua interval tak hingga).</p>
  <h4>Poin bahasan</h4><p>Aturan pembalikan kurung saat dipotong: membuang titik tertutup menyisakan titik terbuka, membuang titik terbuka menyisakan titik tertutup; komplemen [a, b]^c = (-∞, a) ∪ (b, ∞).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika semesta U = ℝ, komplemen interval terbatas selalu berupa gabungan dua sinar tak hingga: [a, b]^c = (-∞, a) ∪ (b, ∞); (a, b)^c = (-∞, a] ∪ [b, ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah selisih A ∖ B: (1) temukan irisan I = A ∩ B; (2) buang I dari A; (3) bila I berada di tengah A, hasil terbelah menjadi dua bagian (kiri dan kanan); (4) balik status titik ujung I yang tadinya bersinggungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: [0, 10] ∖ (3, 7] = [0, 3] ∪ (7, 10] (perhatikan 3 tetap tertutup karena tidak ikut di (3, 7], sedangkan 7 menjadi terbuka karena terbuang oleh (3, 7]). Latihan: Pada U = ℝ, hitung komplemen dari (-∞, 2] dan selisih (-1, 5) ∖ [2, 8]. Kunci: (2, ∞) dan (-1, 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas operasi pada domain selain ℝ (misal bilangan rasional ℚ atau kompleks ℂ).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: gabungan dua interval (12B) dan komplemen (Bab 4). Melanjutkan ke: latihan gabungan tiga interval dan garis bilangan (12D). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan titik ujung potongan tetap tertutup atau lupa menuliskan simbol ∪ saat komplemen terpecah menjadi dua sinar.</p>
  </details>
  <details>
  <summary><h3>D. Operasi campuran tiga interval dan skema garis bilangan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi ekspresi campuran interval bertanda kurung memakai skema garis bilangan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan operasi seperti (A ∪ B) ∩ C^c pada garis bilangan real dengan menandai titik-titik kritis terurut.</p>
  <h4>Poin bahasan</h4><p>Metode partisi titik kritis pada garis bilangan; pengurutan seluruh titik ujung dari kecil ke besar; pengujian status tiap sub-selang dan tiap titik ujung secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika semua batas interval diurutkan t_1 kurang dari t_2 kurang dari ... kurang dari t_m, status keanggotaan di setiap sub-selang terbuka (t_k, t_{k+1}) selalu konstan di seluruh isinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kumpulkan semua titik batas dari seluruh interval; (2) urutkan di garis bilangan; (3) uji satu titik sampel di tiap sub-selang terbuka; (4) uji setiap titik batas t_k satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = ℝ, A = [-2, 4], B = (2, 7), C = [0, 5). Hitung (A ∪ B) ∩ C^c. A ∪ B = [-2, 7); C^c = (-∞, 0) ∪ [5, ∞). Irisannya: [-2, 0) ∪ [5, 7). Latihan: Dengan data sama, hitung A ∖ (B ∩ C). Kunci: B ∩ C = (2, 5), sehingga [-2, 4] ∖ (2, 5) = [-2, 2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pertidaksamaan rasional atau nilai mutlak lanjutan (milik cabang Aljabar).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: selisih dan komplemen interval (12C). Melanjutkan ke: audit batas dan titik terpencil hasil interval (12E). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji sub-selang terbuka sehingga keliru memasukkan atau membuang titik-titik ujung t_k.</p>
  </details>
  <details>
  <summary><h3>E. Uji titik sampel dan batas untuk hasil operasi interval</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hasil operasi interval menggunakan uji titik dalam, titik luar, dan seluruh titik ujung batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan kesalahan tanda kurung siku vs biasa pada hasil operasi interval melalui tabel uji titik batas.</p>
  <h4>Poin bahasan</h4><p>Pemilihan titik sampel tepat di kiri, tepat di titik, dan tepat di kanan setiap ujung batas (t - ε, t, t + ε); pencatatan status tiap operand.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua interval dianggap identik hanya jika status keanggotaannya sama di semua titik dalam maupun di semua titik batasnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) daftar semua titik batas pada jawaban akhir; (2) untuk tiap titik batas t, uji nilai t secara langsung pada ekspresi asal; (3) uji nilai sedikit di kiri dan sedikit di kanan t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klaim bahwa [1, 5] ∖ [3, 6] = [1, 3] diuji di titik batas t = 3. Pada ekspresi asal: 3 ∈ [1, 5] dan 3 ∈ [3, 6] sehingga 3 seharusnya TIDAK masuk hasil. Klaim salah; hasil benar [1, 3). Latihan: Audit klaim (-2, 4) ∪ [4, 6) = (-2, 6]. Kunci: Salah pada titik batas 6; 6 tidak masuk kedua interval, hasil benar (-2, 6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulus limit maupun konsep epsilon-delta analisis real.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: operasi campuran tiga interval (12D). Melanjutkan ke: operasi himpunan dalam pemrograman dan basis data (Bab 13). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengujian pada titik ujung karena hanya memilih bilangan bulat di tengah interval.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Operasi himpunan dalam pemrograman dan basis data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan operasi himpunan matematis dengan praktik komputasi nyata, khususnya tipe data set di Python dan operator himpunan di SQL (UNION, INTERSECT, EXCEPT). Perhatian diberikan pada penghapusan duplikat otomatis, perbedaan urutan daftar vs himpunan, serta perbandingan kinerja dasar saat mencari irisan dua kumpulan data.</p>
  <details>
  <summary><h3>A. Pemodelan kumpulan data sebagai himpunan Python</h3></summary>
  <p><strong>Catatan:</strong> Mengubah daftar data (list) menjadi himpunan (set) untuk menghilangkan duplikat dan menyiapkan operasi himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami perilaku tipe data set Python (elemen unik, tanpa urutan tetap, harus hashable) serta menerjemahkan notasi matematis ke sintaks Python.</p>
  <h4>Poin bahasan</h4><p>Konversi list ke set; syarat objek hashable (bilangan, string, tuple); korespondensi operator: | (∪), &amp; (∩), - (∖), ^ (△).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam Python, set(A) | set(B) menghitung gabungan, set(A) &amp; set(B) irisan, set(A) - set(B) selisih, dan set(A) ^ set(B) selisih simetris. Himpunan kosong wajib ditulis set(), bukan {} (karena {} adalah dictionary).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan tipe elemen dapat di-hash (hindari list di dalam set); (2) konversi tiap sumber data dengan set(...); (3) terapkan operator yang sesuai; (4) bila butuh keluaran terurut untuk laporan, bungkus dengan sorted(...).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data_a = [101, 102, 102, 105] dan data_b = [102, 105, 109]. set(data_a) menghasilkan {101, 102, 105}; irisannya set(data_a) &amp; set(data_b) menghasilkan {102, 105}. Latihan: Tulis ekspresi Python untuk mencari kode yang hanya muncul di salah satu daftar data_a atau data_b. Kunci: set(data_a) ^ set(data_b) → {101, 109}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi tabel hash internal CPython ataupun struktur data frozenset lanjutan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: operasi pada interval (Bab 12). Melanjutkan ke: irisan dua daftar nyata (13B). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Menulis s = {} untuk membuat himpunan kosong di Python atau mengandalkan urutan pencetakan set untuk indeks ke-0.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung irisan dan selisih dua daftar data besar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan operasi irisan dan selisih untuk membandingkan dua daftar seperti daftar undangan dan daftar kehadiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung irisan (hadir sesuai undangan), selisih A ∖ B (tidak hadir), dan selisih B ∖ A (tamu tak terdaftar) dari dua daftar.</p>
  <h4>Poin bahasan</h4><p>Pola tiga output rekonsiliasi data: hadir_terdaftar (U_und ∩ H_hadir), absen (U_und ∖ H_hadir), tambahan (H_hadir ∖ U_und); penanganan duplikat sebelum dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengubah daftar ke set terlebih dahulu, setiap uji keanggotaan berjalan rata-rata dalam waktu O(1), sehingga pencocokan dua daftar berukuran n dan m berbiaya O(n + m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) normalisasi penulisan teks (misal huruf kecil dan hapus spasi tepi); (2) ubah kedua daftar ke set; (3) hitung irisan dan kedua arah selisih; (4) verifikasi jumlah ketiga bagian sama dengan ukuran gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: undangan = {'ani', 'budi', 'cici', 'dani'}, hadir = {'budi', 'dani', 'eko'}. Hadir terdaftar = {'budi', 'dani'} (2), absen = {'ani', 'cici'} (2), tambahan = {'eko'} (1). Cek: 2 + 2 + 1 = 5 = |undangan ∪ hadir|. Latihan: Dari daftar lulus L={'R01','R02','R03'} dan bayar B={'R02','R04'}, cari siapa yang lulus namun belum bayar. Kunci: L - B = {'R01', 'R03'}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pencocokan kabur (fuzzy matching) untuk salah eja nama manusia.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pemodelan set Python (13A). Melanjutkan ke: operator himpunan dalam SQL (13C). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan normalisasi spasi atau huruf kapital sehingga 'Budi' dan 'budi ' dianggap dua orang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Operator himpunan dalam kueri SQL</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gabungan, irisan, dan selisih matematis dengan perintah SQL UNION, INTERSECT, dan EXCEPT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih perintah SQL yang tepat untuk menggabungkan, mengiris, atau mengurangkan hasil dua kueri SELECT dengan kolom setara.</p>
  <h4>Poin bahasan</h4><p>UNION (menghapus duplikat) versus UNION ALL (mempertahankan duplikat); INTERSECT (irisan); EXCEPT (selisih kiri terhadap kanan); syarat kesamaan jumlah dan tipe kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara baku SQL, UNION setara dengan ∪ himpunan, INTERSECT setara dengan ∩, dan EXCEPT setara dengan ∖ (tanpa duplikat). UNION ALL memperlakukan hasil sebagai multihimpunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan kedua kueri SELECT menghasilkan jumlah dan tipe kolom yang kompatibel; (2) pilih UNION/INTERSECT/EXCEPT sesuai tujuan; (3) perhatikan urutan kueri pada EXCEPT karena tidak komutatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel pelanggan_2025 memiliki ID {1, 2, 3, 4} dan pelanggan_2026 memiliki ID {3, 4, 5}. Kueri 'SELECT id FROM pelanggan_2025 EXCEPT SELECT id FROM pelanggan_2026' menghasilkan {1, 2} (pelanggan yang berhenti). Latihan: Operator SQL mana yang menghasilkan pelanggan setia (muncul di kedua tahun)? Kunci: INTERSECT → {3, 4}.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan dialek vendor seperti MINUS di Oracle tidak dibahas mendalam; cukup catatan singkat bahwa fungsinya setara EXCEPT.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: irisan dua daftar (13B). Melanjutkan ke: kompleksitas waktu dan efisiensi (13D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan UNION ALL ketika laporan meminta himpunan unik sehingga baris ganda tetap terhitung dua kali.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi pendekatan daftar vs himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menilai mengapa operasi himpunan (hash-based) jauh lebih cepat dibanding pencarian bersarang pada daftar besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan perbandingan jumlah langkah antara pencarian dua loop bersarang O(n × m) dan metode himpunan O(n + m).</p>
  <h4>Poin bahasan</h4><p>Hitungan kasar jumlah perbandingan untuk n = m = 100, 1.000, dan 10.000; kapan list kecil masih wajar dipakai; trade-off memori tambahan untuk struktur set.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua koleksi berukuran n, pencarian linear bersarang membutuhkan hingga n^2 perbandingan, sedangkan pencocokan berbasis himpunan hanya sekitar 2n operasi rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur ukuran n dan m kedua kumpulan data; (2) hitung perkiraan n × m dibandingkan n + m; (3) pertimbangkan apakah urutan asli dan duplikat perlu dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membandingkan 10.000 nomor resi dengan 10.000 data bank, pencarian bersarang memerlukan hingga 100.000.000 perbandingan, sedangkan berbasis set sekitar 20.000 operasi (sekitar 5.000× lebih sedikit langkah). Latihan: Hitung rasio perkiraan langkah (n^2)/(2n) saat n = 2.000. Kunci: 4.000.000 / 4.000 = 1.000× lebih hemat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kasus terburuk tabrakan hash (hash collision) ataupun algoritma sorting eksternal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: operator SQL (13C). Melanjutkan ke: penanganan duplikat dan kehilangan frekuensi (13E). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konversi set() untuk data transaksi yang memang membutuhkan penghitungan frekuensi kemunculan tiap produk.</p>
  </details>
  <details>
  <summary><h3>E. Kapan operasi himpunan tidak tepat: masalah duplikat</h3></summary>
  <p><strong>Catatan:</strong> Menyadari batas pemodelan himpunan ketika jumlah kemunculan elemen (multiplisitas) memiliki makna penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kasus yang sah memakai himpunan dari kasus yang wajib mempertahankan duplikat (daftar transaksi/multihimpunan).</p>
  <h4>Poin bahasan</h4><p>Sifat himpunan yang melebur duplikat; contoh kehilangan informasi pada nota belanja atau log absensi; alternatif pemodelan berupa multihimpunan (Counter/bag).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena {x, x} = {x}, mengubah daftar transaksi ke set menghilangkan informasi berapa kali transaksi x terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kecocokan: (1) tanyakan 'apakah dua baris identik berarti kejadian berbeda atau sekadar duplikasi catatan?'; (2) bila kejadian berbeda, jangan ubah ke set murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keranjang belanja ['roti', 'roti', 'susu'] bila diubah ke set menjadi {'roti', 'susu'}, sehingga hitungan harga 2 roti hilang. Namun untuk mencari 'jenis barang unik yang pernah dibeli', set justru tepat. Latihan: Tentukan apakah daftar nilai ujian kelas [80, 80, 90, 70] boleh diubah ke set saat menghitung rata-rata. Kunci: Tidak boleh secara umum; meski pada [80, 80, 90, 70] rata-rata kebetulan tetap 80, pada kasus seperti [80, 80, 50] rata-rata asli bernilai 70 sedangkan rata-rata set menjadi 65.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori multihimpunan formal secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: perbandingan efisiensi (13D). Melanjutkan ke: verifikasi otomatis hasil program (13F). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata atau total pendapatan dari kolom yang sudah disaring dengan UNION atau set().</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi otomatis hasil operasi himpunan dalam kode</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengujian sederhana (assertion) untuk memastikan fungsi operasi himpunan pada program bekerja benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis kasus uji batas (himpunan kosong, saling lepas, identik, himpunan bagian) untuk memverifikasi kode operasi himpunan.</p>
  <h4>Poin bahasan</h4><p>Skenario uji wajib: kasus kosong (∅), saling lepas, bertumpang tindih, dan himpunan bagian; pengecekan sifat ukuran |A ∪ B| + |A ∩ B| == |A| + |B|.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap pasang set A dan B di program, identitas hitungan len(A | B) + len(A &amp; B) == len(A) + len(B) dan len(A - B) == len(A) - len(A &amp; B) harus selalu bernilai True.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) siapkan 4 pasang data uji (umum, saling lepas, kosong, identik); (2) jalankan operasi; (3) periksa assertion kardinalitas dan keanggotaan eksklusif; (4) laporkan bila ada satu pun uji yang gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk A = {1, 2, 3} dan B = {2, 3, 4}: assert len(A | B) + len(A &amp; B) == len(A) + len(B) → 4 + 2 == 3 + 3 (True). Latihan: Buat dua assertion untuk memastikan hasil fungsi selisih_saya(A, B) benar. Kunci: set(hasil).issubset(A) dan set(hasil).isdisjoint(B) serta len(hasil) == len(A) - len(A &amp; B).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerangka pengujian perangkat lunak lanjutan seperti pytest atau property-based testing.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: batas pemodelan duplikat (13E). Melanjutkan ke: kesalahan umum operasi himpunan (Bab 14). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji fungsi pada dua himpunan berukuran sama tanpa menguji kasus salah satu himpunan kosong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan umum dalam operasi himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis kesalahan paling sering terjadi saat mengerjakan operasi himpunan secara manual maupun berbasis simbol, dilengkapi contoh galat nyata, cara mendeteksi, dan prosedur perbaikan cepat.</p>
  <details>
  <summary><h3>A. Tertukar antara irisan, gabungan, dan kata hubung logis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesalahan paling klasik: menukar ∩ ('dan') dengan ∪ ('atau').</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi dan memperbaiki hasil yang tertukar antara irisan dan gabungan dari kata kunci soal serta ukuran himpunan.</p>
  <h4>Poin bahasan</h4><p>Asosiasi mnemonic: ∩ seperti huruf n pada 'irisaN' / 'daN', ∪ seperti huruf U pada 'Union'; uji ukuran cepat (hasil irisan tak mungkin lebih besar dari operand terkecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila hasil yang diperoleh memiliki anggota lebih banyak daripada himpunan terkecilnya, operasi tersebut hampir pasti bukan irisan melainkan gabungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) tandai kata 'dan/sekaligus/keduanya' → ∩; (2) tandai kata 'atau/minimal salah satu' → ∪; (3) periksa apakah |hasil| sesuai batas ukuran operasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk A = {1, 2, 3} dan B = {3, 4}, jawaban 'A ∩ B = {1, 2, 3, 4}' langsung terdeteksi keliru karena 4 lebih dari min(3, 2) = 2. Hasil benar adalah {3}. Latihan: Diagnosis kesalahan pada kalimat 'bilangan prima yang genap adalah {2, 3, 4, 5, 6, 7}'. Kunci: Tertukar antara ∩ dan ∪; seharusnya {2}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel kebenaran logika proposisional penuh (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: operasi dalam program (Bab 13). Melanjutkan ke: lupa menetapkan semesta pada komplemen (14B). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata 'atau' inklusif dengan selisih simetris eksklusif pada soal syarat gabungan.</p>
  </details>
  <details>
  <summary><h3>B. Lupa semesta dan kesalahan titik batas komplemen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah dua galat utama pada komplemen: tidak mendefinisikan semesta U serta salah memasukkan titik batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis jawaban komplemen yang kabur (tanpa U) atau salah batas tanda ≤ versus kurang dari.</p>
  <h4>Poin bahasan</h4><p>Audit keberadaan U sebelum ^c; pemeriksaan setiap titik batas pada semesta bilangan bulat maupun interval real; pengecekan A ∩ A^c = ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan A dan A^c harus saling lepas dan gabungannya harus tepat sama dengan U. Bila ada titik batas yang muncul di keduanya atau hilang dari keduanya, komplemen tersebut salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa apakah U tertulis jelas; (2) cek satu titik batas apakah ganda (muncul di A dan A^c) atau hilang (tidak muncul di keduanya); (3) perbaiki tanda kurung atau batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U = ℝ, A = {x : x ≥ 3}. Jawaban keliru A^c = {x : x ≤ 3} gagal uji karena angka 3 muncul di A sekaligus A^c. Perbaikan: {x : x kurang dari 3}. Latihan: Perbaiki komplemen B = {2, 4, 6} jika jawabannya tertulis {1, 3, 5} padahal U = {1, 2, 3, 4, 5, 6, 7}. Kunci: Tambahkan 7 → {1, 3, 5, 7}.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan paradoks himpunan semesta universal berada di ranah teori himpunan aksiomatis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: tertukar irisan dan gabungan (14A). Melanjutkan ke: salah urutan kurung dan selisih (14C). Rujukan: Halmos (1960), Seksi 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komplemen himpunan bilangan genap di ℝ adalah bilangan ganjil (melupakan bilangan pecahan dan irasional).</p>
  </details>
  <details>
  <summary><h3>C. Salah urutan tanda kurung dan arah selisih</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi galat akibat mengabaikan tanda kurung atau membalik urutan operand pada operasi selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperbaiki evaluasi ekspresi campuran yang salah urutan serta mengoreksi pembalikan A ∖ B menjadi B ∖ A.</p>
  <h4>Poin bahasan</h4><p>Pola galat (A ∪ B)^c dikerjakan sebagai A^c ∪ B^c; pola galat A ∖ (B ∖ C) dikerjakan sebagai (A ∖ B) ∖ C; pola galat terbalik pada kalimat 'selisih A oleh B'.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu kerjakan isi kurung terdalam lebih dahulu; setiap ekspresi bertanda kurung harus direduksi menjadi satu himpunan eksplisit sebelum operator luar diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) lingkari seluruh tanda kurung; (2) beri nomor urutan evaluasi dari dalam ke luar; (3) periksa arah tanda ∖ untuk memastikan himpunan kiri sebagai sumber elemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada U={1..5}, A={1,2}, B={2,3}, evaluasi (A ∪ B)^c secara keliru sebagai A^c ∪ B^c menghasilkan {1, 3, 4, 5} (3 elemen terlalu banyak). Hasil benar: {1, 2, 3}^c = {4, 5}. Latihan: Koreksi hasil A ∖ B = {3, 4} untuk A = {1, 2, 3} dan B = {3, 4}. Kunci: Terbalik (itu B ∖ A); hasil benar {1, 2}.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian hukum De Morgan (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: kesalahan komplemen (14B). Melanjutkan ke: galat penulisan himpunan kosong dan elemen ganda (14D). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Membuang elemen B dari himpunan semesta alih-alih dari himpunan A saat mengerjakan A ∖ B.</p>
  </details>
  <details>
  <summary><h3>D. Galat penulisan himpunan kosong, elemen ganda, dan tipe objek</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan hasil akhir dari cacat notasi seperti {∅}, elemen kembar, atau jawaban berupa bilangan bukan himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi kesalahan penulisan akhir agar sesuai standar himpunan baku.</p>
  <h4>Poin bahasan</h4><p>Perbaikan {∅} → ∅; penghapusan elemen berulang {2, 2, 3} → {2, 3}; penambahan kurung kurawal pada hasil irisan tunggal 5 → {5}.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil setiap operasi himpunan selalu berupa sebuah himpunan (kecuali bila pertanyaan secara eksplisit meminta kardinalitas |...| yang berupa bilangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit akhir: (1) pastikan keluaran terbungkus kurung kurawal atau simbol ∅; (2) coret semua elemen duplikat; (3) pastikan tidak ada angka telanjang tanpa kurung untuk hasil operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga jawaban cacat untuk {1, 2} ∩ {2, 3}, {1, 2} ∩ {3, 4}, dan {1, 2} ∪ {2, 3}: '2', '{∅}', dan '{1, 2, 2, 3}'. Perbaikan berturut-turut: '{2}', '∅', dan '{1, 2, 3}'. Latihan: Perbaiki penulisan hasil dari |{a, b} ∪ {b, c}| = {3} dan {a} ∖ {a} = 0. Kunci: 3 (tanpa kurung karena kardinalitas) dan ∅.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format LaTeX tingkat lanjut untuk penerbitan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: salah urutan kurung (14C). Melanjutkan ke: prosedur audit cepat perbaikan jawaban (14E). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda kurung kurawal pada jawaban kardinalitas seperti |A| = {4}.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur diagnostik lima langkah sebelum mengunci jawaban</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh pencegahan galat menjadi satu daftar periksa singkat sebelum menyelesaikan soal operasi himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaudit lembar pengerjaan operasi himpunan secara mandiri dalam waktu singkat dengan daftar periksa lima poin.</p>
  <h4>Poin bahasan</h4><p>Lima cek wajib: (1) kejelasan U, (2) makna operator dan kurung, (3) status titik batas/kosong, (4) keunikan dan notasi kurawal, (5) rekonsiliasi kardinalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil operasi dinyatakan lolos periksa bila memenuhi kelima kriteria sekaligus tanpa satu pun anomali ukuran atau keanggotaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jalankan cek (1) sampai (5) secara berurutan pada hasil akhir; bila satu cek gagal, lacak mundur ke langkah antara terakhir yang masih benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit klaim pada U = {1..10}, A = {2, 4, 6}, B = {4, 8}: 'A ∪ B = {2, 4, 4, 6, 8}, |A ∪ B| = 5'. Cek (4) gagal karena 4 ditulis dua kali; setelah diperbaiki menjadi {2, 4, 6, 8}, cek (5) memperbaiki |A ∪ B| = 3 + 2 - 1 = 4. Latihan: Terapkan 5 cek pada klaim U={1..6}, P={1,3,5}, Q={2,4}: P^c ∩ Q = {2, 4, 6}. Kunci: Cek (5) gagal karena 6 ∉ Q; hasil benar {2, 4}.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan formal menggunakan pembuktian deduktif di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: galat notasi dan tipe objek (14D). Melanjutkan ke: latihan operasi dasar berjenjang (Bab 15). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemeriksaan kardinalitas ketika daftar himpunan tampak sudah rapi dan terurut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan terstruktur operasi dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi paket latihan berjenjang untuk menguatkan keterampilan hitung irisan, gabungan, selisih, komplemen, dan selisih simetris pada himpunan hingga maupun bersyarat. Setiap subbab memisahkan soal dari pembahasan rinci agar pembaca dapat berlatih mandiri.</p>
  <details>
  <summary><h3>A. Paket soal irisan dua himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan variasi soal irisan dari daftar eksplisit, faktor bilangan, kelipatan, hingga sistem syarat pembentuk himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan 4 tingkat kesulitan soal irisan dua himpunan secara akurat beserta uji kardinalitasnya.</p>
  <h4>Poin bahasan</h4><p>Soal level 1 (daftar kata/angka), level 2 (faktor dan kelipatan), level 3 (himpunan bersyarat di ℤ), level 4 (deteksi kasus saling lepas).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan notasi ∩ baku dan tuliskan hasil selalu dalam bentuk himpunan terurut atau ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: kerjakan seluruh soal tanpa melihat pembahasan, catat waktu dan langkah antara, lalu cocokkan dengan subbab pembahasan (15D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terukur: (1) {a, c, e, g} ∩ {b, c, f, g}; (2) F(18) ∩ F(24); (3) {x ∈ ℤ : -3 ≤ x ≤ 3} ∩ {x ∈ ℤ : x^2 ≥ 4}; (4) {x ∈ ℕ : x genap} ∩ {x ∈ ℕ : x prima lebih dari 2}. Kunci ringkas: {c, g}; {1, 2, 3, 6}; {-3, -2, 2, 3}; ∅.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup irisan tiga himpunan atau interval real (lihat Bab 16).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: prosedur diagnostik (Bab 14). Melanjutkan ke: paket soal gabungan (15B). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis elemen yang sama dua kali atau membiarkan faktor negatif ikut pada definisi faktor positif.</p>
  </details>
  <details>
  <summary><h3>B. Paket soal gabungan dan kardinalitas dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan soal gabungan dua himpunan sekaligus soal mencari besaran hilang pada rumus |A ∪ B| = |A| + |B| - |A ∩ B|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan penggabungan daftar eksplisit, syarat disjungtif, dan hitung balik kardinalitas dua himpunan.</p>
  <h4>Poin bahasan</h4><p>Soal penggabungan merge, gabungan syarat 'kelipatan 3 atau 5', soal cerita mini kardinalitas dua himpunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan rumus |A ∪ B| = |A| + |B| - |A ∩ B| dipakai dengan tanda minus yang tepat pada irisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: selesaikan tiap soal dengan menuliskan daftar unik (untuk soal elemen) atau tabel tiga besaran diketahui (untuk soal kardinalitas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terukur: (1) {1, 4, 7, 10} ∪ {2, 4, 8, 10}; (2) {x ∈ {1..15} : 3 | x ∨ 5 | x}; (3) |A| = 22, |B| = 17, |A ∩ B| = 6, tentukan |A ∪ B|; (4) |P| = 13, |Q| = 19, |P ∪ Q| = 27, tentukan |P ∩ Q|. Kunci ringkas: {1, 2, 4, 7, 8, 10}; {3, 5, 6, 9, 10, 12, 15}; 33; 5.</p>
  <h4>Batas Cakupan</h4><p>Soal cerita kontekstual penuh dua kelompok dibahas tersendiri di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: paket soal irisan (15A). Melanjutkan ke: paket soal selisih dan komplemen (15C). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kelipatan 15 dua kali pada soal (2) sehingga total elemen menjadi 8 bukan 7.</p>
  </details>
  <details>
  <summary><h3>C. Paket soal selisih, komplemen, dan selisih simetris</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembedaan cepat antara A ∖ B, B ∖ A, A^c, dan A △ B pada satu semesta U yang seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung keempat operasi pengurangan/pelengkap secara serentak dari satu pasangan himpunan tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Satu semesta U dengan dua himpunan A dan B diuji ke empat operasi sekaligus; satu soal khusus melibatkan ∅ dan U.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada semesta tetap U, periksa bahwa (A ∖ B) ∪ (B ∖ A) selalu sama dengan A △ B dan saling lepas dengan A ∩ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung A ∩ B terlebih dahulu sebagai poros bantu, lalu turunkan A ∖ B, B ∖ A, A^c, B^c, dan A △ B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terukur: U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, A = {1, 2, 4, 5, 8}, B = {2, 5, 6, 9}. Hitung A ∖ B, B ∖ A, A^c, dan A △ B. Kunci: A ∖ B = {1, 4, 8}; B ∖ A = {6, 9}; A^c = {3, 6, 7, 9, 10}; A △ B = {1, 4, 6, 8, 9}.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian identitas umum pada sembarang U.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: paket soal gabungan (15B). Melanjutkan ke: pembahasan dan rubrik koreksi (15D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan elemen 3, 7, dan 10 (di luar A dan B) ke dalam hasil selisih simetris A △ B.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan langkah demi langkah dan analisis jebakan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kunci lengkap dengan alasan tiap langkah serta penandaan titik rawan kesalahan pada paket soal 15A–15C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi hasil kerja sendiri secara objektif dengan membandingkan setiap baris antara dan bukan hanya jawaban akhir.</p>
  <h4>Poin bahasan</h4><p>Uraian alasan per soal, uji silang kardinalitas pada tiap jawaban, daftar koreksi untuk jawaban salah yang paling sering muncul.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor ketepatan dihitung dari dua aspek: ketepatan daftar elemen (ketiadaan galat elemen) dan ketepatan notasi (kurung kurawal/simbol ∅).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: periksa satu per satu jawaban Anda; untuk setiap soal yang meleset, klasifikasikan penyebabnya memakai kategori galat Bab 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembahasan mendalam: Pada soal 15A(3), syarat x^2 ≥ 4 di ℤ dipenuhi oleh x ≤ -2 atau x ≥ 2. Saat diiriskan dengan -3 ≤ x ≤ 3, sisi negatif menghasilkan {-3, -2} dan sisi positif menghasilkan {2, 3}, sehingga gabungan kedua sisi adalah {-3, -2, 2, 3}. Kesalahan umum adalah melupakan akar negatif (-3 dan -2). Latihan refleksi: Periksa ulang soal 15C apakah |(A ∖ B)| + |(B ∖ A)| + |A ∩ B| = |A ∪ B|. Kunci: 3 + 2 + 2 = 7 = |{1,2,4,5,6,8,9}|.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas soal berbasis interval kontinu atau tiga himpunan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: paket soal 15A–15C. Melanjutkan ke: penyajian jawaban bersih dan audit akhir (15E). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin jawaban akhir tanpa memetakan ulang alasan mengapa satu elemen gagal masuk ke himpunan.</p>
  </details>
  <details>
  <summary><h3>E. Format baku penyajian hasil dan soal ulang mandiri</h3></summary>
  <p><strong>Catatan:</strong> Melatih kerapian penulisan jawaban matematis lengkap beserta satu paket mini uji ulang untuk menutup celah penguasaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyajikan penyelesaian operasi himpunan yang siap dibaca orang lain dengan deklarasi semesta, variabel antara, dan kesimpulan berurut.</p>
  <h4>Poin bahasan</h4><p>Template tiga baris penyelesaian: (1) Diketahui/Semesta, (2) Langkah antara, (3) Kesimpulan berurut; 3 soal uji ulang dengan angka baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kesimpulan wajib menuliskan ulang ekspresi yang ditanyakan di ruas kiri tanda sama dengan (misal P ∖ Q = {1, 3}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pilih 3 soal uji ulang, tulis dengan template tiga baris, lalu cek pakai daftar periksa 5 langkah Bab 14E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji ulang: Pada U = {0, 1, 2, 3, 4, 5, 6, 7}, P = {0, 2, 4, 6}, Q = {2, 3, 5, 7}. Hitung (a) P ∩ Q, (b) Q ∖ P, (c) (P ∪ Q)^c. Kunci: (a) {2}; (b) {3, 5, 7}; (c) {1}.</p>
  <h4>Batas Cakupan</h4><p>Latihan tingkat lanjut (tiga himpunan, interval, campuran) dikumpulkan pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pembahasan paket dasar (15D). Melanjutkan ke: latihan operasi campuran (Bab 16). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya himpunan hasil akhir tanpa mencantumkan label ekspresi mana yang sedang dijawab.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan terstruktur operasi campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan tingkat lanjut yang menggabungkan tiga himpunan, komplemen bertanda kurung, operasi pada interval bilangan real, serta pengecekan melalui string bit dan kasus uji kode.</p>
  <details>
  <summary><h3>A. Soal operasi campuran tiga himpunan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengerjaan ekspresi tiga himpunan seperti (A ∪ B) ∩ C^c dan A ∖ (B ∩ C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan soal campuran tiga himpunan menggunakan variabel antara T1 dan T2 tanpa salah salin.</p>
  <h4>Poin bahasan</h4><p>Satu semesta U = {1..12} dengan tiga himpunan A, B, C; kombinasi ∪, ∩, ∖, △, dan ^c; variasi posisi tanda kurung.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap soal wajib diselesaikan minimal dua baris antara sebelum menuliskan jawaban akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tulis definisi A, B, C secara eksplisit; hitung sub-ekspresi kurung terdalam dulu; urutkan keluaran akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terukur: U = {1..12}, A = kelipatan 2 = {2,4,6,8,10,12}, B = kelipatan 3 = {3,6,9,12}, C = prima = {2,3,5,7,11}. Hitung: (1) (A ∩ B) ∪ C; (2) (A ∪ B) ∩ C^c; (3) (A ∖ B) ∩ C. Kunci: (1) {2,3,5,6,7,11,12}; (2) {4,6,8,9,10,12}; (3) {2}.</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta pembuktian aljabar umum (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: latihan operasi dasar (Bab 15). Melanjutkan ke: soal komplemen bersarang (16B). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan angka 6 dan 12 pada (A ∪ B) ∩ C^c karena menganggap kelipatan 2 atau 3 tidak boleh keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Soal komplemen luar kurung dan komplemen ganda</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian membedakan komplemen di luar kurung dari komplemen di tiap operand pada tiga himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan ekspresi bersarang seperti ((A ∩ B) ∪ C)^c dan (A^c ∖ B)^c tanpa salah langkah.</p>
  <h4>Poin bahasan</h4><p>Perbandingan berpasangan ekspresi mirip pada semesta U = {1..10}; uji pengecekan elemen dari U yang tersisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan semua komplemen dihitung terhadap satu semesta tetap U = {1..10}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: beri warna atau garis bawah pada cakupan tiap tanda ^c; kerjakan dari tanda ^c paling dalam ke paling luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terukur: U = {1..10}, A = {1,2,3,4}, B = {3,4,5,6}, C = {5,6,7,8}. Hitung: (1) ((A ∩ B) ∪ C)^c; (2) (A^c ∖ B)^c; (3) (((B △ C)^c)^c). Kunci: (1) {3,4,5,6,7,8}^c = {1,2,9,10}; (2) A^c={5,6,7,8,9,10}, A^c∖B={7,8,9,10}, komplemennya {1,2,3,4,5,6}; (3) B △ C = {3,4,7,8}.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hukum De Morgan secara simbolik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: soal tiga himpunan (16A). Melanjutkan ke: soal campuran interval real (16C). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa (A^c ∖ B)^c bukan sama dengan A ∖ B^c.</p>
  </details>
  <details>
  <summary><h3>C. Soal operasi campuran pada interval bilangan real</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan batas terbuka/tertutup saat menggabungkan irisan, gabungan, selisih, dan komplemen pada ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi ekspresi interval majemuk dan menyatakannya sebagai gabungan paling ringkas dari interval saling lepas.</p>
  <h4>Poin bahasan</h4><p>Interval terbatas, setengah terbuka, sinar tak hingga; penentuan status setiap titik ujung kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Semesta untuk komplemen interval adalah seluruh garis bilangan real ℝ = (-∞, ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gambar garis bilangan dengan semua titik batas terurut; uji tiap sub-selang dan tiap titik batas satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terukur: Pada U = ℝ, A = [-3, 2], B = (0, 5), C = [2, 7]. Hitung: (1) (A ∪ B) ∩ C^c; (2) (A ∩ B) ∖ C; (3) (B ∪ C) ∩ A^c. Kunci: (1) [-3, 5) ∩ ((-∞, 2) ∪ (7, ∞)) = [-3, 2); (2) (0, 2] ∖ [2, 7] = (0, 2); (3) (0, 7] ∩ ((-∞, -3) ∪ (2, ∞)) = (2, 7].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas himpunan terbuka/tertutup umum dalam analisis real.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: soal komplemen bersarang (16B) dan Bab 12. Melanjutkan ke: soal kardinalitas inklusi-eksklusi tiga himpunan (16D). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Keliru mempertahankan angka 2 pada hasil (0, 2] ∖ [2, 7] karena lupa bahwa 2 termasuk di C.</p>
  </details>
  <details>
  <summary><h3>D. Soal kardinalitas tiga himpunan dan daerah eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencarian ukuran gabungan, irisan bertiga, serta banyak anggota yang hanya ada di tepat satu himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan sistem ukuran tiga himpunan baik dengan rumus inklusi-eksklusi maupun dengan pemecahan 7 daerah dalam saling lepas.</p>
  <h4>Poin bahasan</h4><p>Perhitungan |A ∪ B ∪ C|; perhitungan ukuran daerah eksklusif |A ∖ (B ∪ C)|; pemeriksaan total ukuran tidak melampaui |U|.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus daerah eksklusif A saja: |A| - |A ∩ B| - |A ∩ C| + |A ∩ B ∩ C| (tambahkan kembali irisan bertiga agar tidak terkurang dua kali).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) isi ukuran irisan bertiga terlebih dahulu dari pusat; (2) isi ketiga daerah irisan tepat dua himpunan; (3) isi ketiga daerah tepat satu himpunan; (4) jumlahkan ketujuh daerah dan cocokkan dengan rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: |A| = 15, |B| = 14, |C| = 13, |A∩B| = 6, |A∩C| = 5, |B∩C| = 4, |A∩B∩C| = 2. Daerah bertiga = 2; A∩B saja = 4; A∩C saja = 3; B∩C saja = 2; A saja = 15-4-3-2 = 6; B saja = 14-4-2-2 = 6; C saja = 13-3-2-2 = 6. Total gabungan = 6+6+6+4+3+2+2 = 29. Cek rumus: 42 - 15 + 2 = 29. Latihan: Cari banyak elemen yang tepat berada di dua himpunan saja. Kunci: 4 + 3 + 2 = 9.</p>
  <h4>Batas Cakupan</h4><p>Representasi gambar tiga lingkaran tidak digambar ulang di sini (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: soal interval (16C) dan Bab 6D. Melanjutkan ke: pembahasan dan kunci koreksi (16E). Rujukan: Rosen (2019), Bab 8.5.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan |A ∩ B| dan |A ∩ C| dari |A| tanpa mengembalikan |A ∩ B ∩ C| sehingga nilai daerah eksklusif terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan rinci dan diagnosis galat paket campuran</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pembahasan langkah antara dan penjelasan titik jebakan dari seluruh soal 16A–16D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan tepat di langkah mana kesalahan terjadi saat membandingkan pekerjaannya dengan solusi referensi.</p>
  <h4>Poin bahasan</h4><p>Uraian langkah T1, T2, dan hasil akhir tiap soal; daftar jebakan khusus (titik batas interval, komplemen kurung, dan double-subtraction pada inklusi-eksklusi).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pembahasan menyertakan uji silang berupa elemen sampel atau rekonsiliasi jumlah seluruh daerah saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: cocokkan hasil antara terlebih dahulu (bukan hanya hasil akhir); tandai jika kesalahan muncul akibat salah baca simbol atau salah hitung aritmetika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh analisis: Pada soal 16D, jika seseorang menjawab daerah tepat dua himpunan = 6 + 5 + 4 = 15, itu salah karena irisan bertiga (bernilai 2) ikut terhitung di ketiga angka tersebut sehingga berlebih 3 × 2 = 6; nilai tepat adalah 15 - 6 = 9. Latihan: Verifikasi soal 16A(2) dengan menguji elemen x = 2, 3, 5, dan 6. Kunci: 2 dan 3 gagal (∈C), 5 gagal (∉A∪B), 6 lolos (∈A∪B dan ∉C).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembahasan soal dasar Bab 15.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: paket soal 16A–16D. Melanjutkan ke: verifikasi terintegrasi dengan string bit (16F). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah |A| + |B| + |C| tanpa memverifikasi apakah data himpunan memiliki irisan tak kosong.</p>
  </details>
  <details>
  <summary><h3>F. Audit terpadu paket campuran dengan string bit</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ulang satu soal campuran tiga himpunan memakai operasi string bit dan membandingkan hasilnya dengan cara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi ekspresi bertingkat ke operasi bitwise berurutan untuk validasi independen.</p>
  <h4>Poin bahasan</h4><p>Penulisan string bit 8-bit atau 12-bit; pelaksanaan AND, OR, NOT, XOR sesuai urutan kurung; pemeriksaan kesamaan bit per bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk U = {1..12}, setiap himpunan diwakili tepat 12 bit dengan indeks posisi ke-i menyatakan keanggotaan angka i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis string bit A, B, C sepanjang |U|; (2) jalankan operasi bitwise dari dalam kurung; (3) terjemahkan posisi bit 1 ke angka anggota; (4) cocokkan dengan kunci 16A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh validasi soal 16A(2) (A∪B)∩C^c pada U={1..12}: A=010101010101, B=001001001001, C=011010100010. A|B = 011101011101, ~C = 100101011101. Hasil (A|B)&amp;~C = 000101011101 → {4, 6, 8, 9, 10, 12} (identik!). Latihan: Gunakan cara yang sama untuk memverifikasi (A ∖ B) ∩ C. Kunci: 010100010100 &amp; 011010100010 = 010000000000 → {2}.</p>
  <h4>Batas Cakupan</h4><p>Pengkodean biner dilakukan hanya untuk validasi akhir himpunan hingga kecil.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pembahasan paket campuran (16E). Melanjutkan ke: soal cerita dua kelompok (Bab 17). Rujukan: Rosen (2019), Bab 2.2, hlm. 142–143.</p>
  <h4>Kesalahan umum</h4><p>Menggeser satu posisi bit pada U = {1..12} saat menyalin angka dua digit (10, 11, 12).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita dua kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerjemahan masalah verbal dua kategori (survei, kursus, produk, keanggotaan) ke dalam notasi operasi himpunan (U, A, B, A ∩ B, A ∪ B, A ∖ B, (A ∪ B)^c) dan penyelesaian hitung yang terverifikasi.</p>
  <details>
  <summary><h3>A. Ekstraksi data verbal menjadi himpunan dan kardinalitas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kalimat soal cerita menjadi definisi tegas U, A, B, serta daftar angka kardinalitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kalimat bermakna 'total A' (|A|) dari kalimat bermakna 'hanya A' (|A ∖ B|), dan 'keduanya' (|A ∩ B|) dari 'tidak keduanya' (|(A ∪ B)^c|).</p>
  <h4>Poin bahasan</h4><p>Kamus frasa soal cerita ke notasi himpunan: 'suka A', 'hanya suka A', 'suka keduanya', 'minimal satu', 'tepat satu', 'tidak suka keduanya'.</p>
  <h4>Definisi &amp; notasi</h4><p>Frasa 'suka A' merujuk pada seluruh |A| (termasuk yang juga suka B), sedangkan 'hanya suka A' merujuk khusus pada |A ∖ B|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) definisikan U, A, dan B secara tertulis; (2) petakan tiap angka dalam soal ke simbol kardinalitas yang tepat; (3) periksa apakah total semua informasi konsisten dengan |U|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 50 mahasiswa (|U| = 50), 28 mengambil Python (|P| = 28), 22 mengambil SQL (|S| = 22), dan 8 tidak mengambil keduanya (|(P ∪ S)^c| = 8). Jadi |P ∪ S| = 50 - 8 = 42. Latihan: Terjemahkan kalimat '15 orang hanya ikut basket, 6 ikut basket dan voli' menjadi simbol himpunan. Kunci: |B ∖ V| = 15, |B ∩ V| = 6, sehingga |B| = 21.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan tiga kelompok survei secara panjang (prinsipnya sudah di Bab 16D).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: latihan operasi campuran (Bab 16). Melanjutkan ke: menyusun persamaan operasi dua kelompok (17B). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 'hanya A' ke dalam slot |A| sehingga irisan terkurang secara keliru.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun persamaan dan menemukan nilai yang hilang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh bagian saling lepas dari dua kelompok menjadi satu sistem penjumlahan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memecah semesta U menjadi empat bagian saling lepas (hanya A, irisan, hanya B, di luar keduanya) untuk mencari besaran tak diketahui.</p>
  <h4>Poin bahasan</h4><p>Empat partisi saling lepas: |A ∖ B| + |A ∩ B| + |B ∖ A| + |(A ∪ B)^c| = |U|; penyelesaian persamaan linear satu peubah untuk mencari |A ∩ B|.</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat bagian selalu saling lepas dan berjumlah tepat |U|. Menjumlahkan keempatnya memberi uji keseimbangan mutlak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung |A ∪ B| = |U| - |(A ∪ B)^c|; (2) cari |A ∩ B| = |A| + |B| - |A ∪ B|; (3) hitung |A ∖ B| = |A| - |A ∩ B| dan |B ∖ A| = |B| - |A ∩ B|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (lanjut 17A): |P ∪ S| = 42, maka |P ∩ S| = 28 + 22 - 42 = 8. Hanya Python = 28 - 8 = 20; hanya SQL = 22 - 8 = 14. Latihan: Jika 40 siswa disurvei, 25 suka teh, 20 suka kopi, dan 5 tak suka keduanya, berapa yang suka keduanya? Kunci: |T ∪ K| = 35 → |T ∩ K| = 25 + 20 - 35 = 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai aljabar sistem linear banyak peubah (cabang Aljabar Linear).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: ekstraksi data verbal (17A). Melanjutkan ke: perhitungan besaran turunan (17C). Rujukan: Rosen (2019), Bab 2.2 &amp; Bab 8.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan kelompok 'tidak keduanya' dari |U| saat mencari |A ∪ B|.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung pertanyaan turunan: tepat satu, minimal satu, dan batas</h3></summary>
  <p><strong>Catatan:</strong> Menjawab variasi pertanyaan lanjutan seperti 'tepat satu kategori', 'paling banyak satu kategori', dan rentang nilai irisan yang mungkin bila data kurang lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung |A △ B| untuk 'tepat satu', |U| - |A ∩ B| untuk 'paling banyak satu', serta batas min/max |A ∩ B|.</p>
  <h4>Poin bahasan</h4><p>Kaitan frasa 'tepat satu' = |A △ B|; 'paling banyak satu' = |(A ∩ B)^c|; batas max(0, |A| + |B| - |U|) ≤ |A ∩ B| ≤ min(|A|, |B|).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila |A ∪ B| tidak diketahui, irisan terkecil yang mungkin terjadi adalah max(0, |A| + |B| - |U|) dan terbesar adalah min(|A|, |B|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) terjemahkan pertanyaan lanjutan ke operasi himpunan yang sesuai; (2) substitusikan nilai 4 bagian saling lepas; (3) periksa kewajaran angka terhadap batas 0 hingga |U|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (lanjut 17A–B): Tepat satu mata kuliah = 20 + 14 = 34 (sama dengan |P △ S|). Paling banyak satu = 50 - 8 = 42. Latihan: Jika |U| = 100, |A| = 70, dan |B| = 60 tanpa info irisan, tentukan rentang nilai mungkin bagi |A ∩ B|. Kunci: minimal max(0, 70+60-100) = 30 dan maksimal min(70, 60) = 60.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas soal optimasi pemrograman linear.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: menyusun persamaan dua kelompok (17B). Melanjutkan ke: verifikasi konsistensi dan penafsiran (17D). Rujukan: Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Menjawab 'tepat satu' dengan |A ∪ B| (yang seharusnya mencakup juga mereka yang mengambil keduanya).</p>
  </details>
  <details>
  <summary><h3>D. Uji konsistensi data survei dan deteksi kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali data soal cerita yang secara matematis mustahil (misal menghasilkan kardinalitas negatif atau melampaui |U|).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa kelayakan laporan survei dengan memastikan seluruh keempat partisi bernilai ≥ 0 dan berjumlah |U|.</p>
  <h4>Poin bahasan</h4><p>Tanda data cacat: |A ∩ B| lebih dari min(|A|, |B|), |A ∪ B| lebih dari |U|, atau daerah eksklusif bernilai negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah laporan survei dua kelompok konsisten secara himpunan hanya jika keempat ukuran partisi saling lepas berupa bilangan bulat tak negatif dan berjumlah tepat |U|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung keempat daerah partisi; (2) cek apakah ada nilai negatif atau pecahan; (3) cek jumlah keempat daerah dibandingkan |U|; (4) laporkan anomali konkret bila ditemukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan menyatakan dari 30 pegawai, 20 hadir rapat A, 18 hadir rapat B, dan 12 tak hadir keduanya. Berarti |A ∪ B| = 30 - 12 = 18, sehingga |A ∩ B| = 20 + 18 - 18 = 20. Namun |A ∩ B| = 20 melebihi |B| = 18 (mustahil, sebab |B ∖ A| = -2!). Latihan: Cek apakah data |U|=40, |A|=25, |B|=22, |A∩B|=5 konsisten. Kunci: |A ∪ B| = 25 + 22 - 5 = 42 lebih dari 40 (tidak konsisten!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji statistik chi-kuadrat untuk data sampel survei.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: besaran turunan (17C). Melanjutkan ke: menyusun laporan ringkas jawaban soal cerita (17E). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka negatif sebagai 'kekurangan responden' alih-alih mendeteksinya sebagai data tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>E. Penulisan simpulan terverifikasi dalam bahasa operasional</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil perhitungan ke dalam kalimat kesimpulan utuh beserta tabel rekonsiliasi 4 sel (tabel kontingensi 2×2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyajikan hasil dua kelompok dalam tabel ringkas 2×2 sehingga total baris dan kolom dapat diaudit seketika.</p>
  <h4>Poin bahasan</h4><p>Format tabel 2×2 (A vs A^c pada baris, B vs B^c pada kolom, total pinggir = |A|, |A^c|, |B|, |B^c|, pojok = |U|).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap total baris dan total kolom pada tabel 2×2 harus cocok dengan data awal soal serta berjumlah tepat |U| di pojok kanan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) isi keempat sel dalam dari hasil 17B; (2) jumlahkan ke kanan dan ke bawah; (3) tulis satu kalimat simpulan yang langsung menjawab pertanyaan awal soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tabel untuk data 17A–B: Baris P: (P∩S=8, P∖S=20, total=28); Baris P^c: (S∖P=14, (P∪S)^c=8, total=22); Total kolom: (S=22, S^c=28, total U=50). Simpulan: 'Terdapat 8 mahasiswa mengambil kedua kelas dan 34 mahasiswa mengambil tepat satu kelas.' Latihan: Susun tabel 2×2 untuk data |U|=60, |A|=35, |B|=30, |A∩B|=15. Kunci: Sel (15, 20; 15, 10), total baris (35, 25), total kolom (30, 30).</p>
  <h4>Batas Cakupan</h4><p>Tabel kontingensi dipakai hanya sebagai ringkasan hitung himpunan, bukan analisis korelasi statistik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: uji konsistensi data (17D). Melanjutkan ke: studi kasus pembagian tugas panitia (Bab 18). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar label baris dan kolom pada tabel 2×2 sehingga sel hanya A tertukar dengan sel hanya B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagian tugas panitia</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh keterampilan operasi himpunan (daftar eksplisit, irisan, gabungan, selisih, komplemen, selisih simetris, kardinalitas, dan audit rekonsiliasi) dalam satu studi kasus nyata pembagian divisi panitia acara kampus yang terdiri dari 16 anggota.</p>
  <details>
  <summary><h3>A. Pemetaan daftar panitia dan penetapan semesta U</h3></summary>
  <p><strong>Catatan:</strong> Membaca skenario penugasan panitia, membersihkan nama kembar/penulisan ganda, dan menetapkan semesta U secara tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun himpunan semesta U dan himpunan anggota tiap divisi (Acara, Logistik, Dokumentasi) secara bersih dan siap dihitung.</p>
  <h4>Poin bahasan</h4><p>Data kasus 16 panitia dengan kode P01–P16; penetapan tiga himpunan divisi A (Acara), L (Logistik), dan D (Dokumentasi); aturan normalisasi kode identitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan kode unik P01–P16 mencegah konflik bila dua panitia memiliki nama depan sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan U = {P01, ..., P16}; (2) daftar anggota masing-masing divisi dari tabel tugas; (3) pastikan tidak ada kode di luar U atau kode duplikat dalam satu divisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh data kasus: U = {P01..P16} (|U| = 16). Divisi Acara A = {P01, P02, P03, P04, P05, P06}; Logistik L = {P04, P05, P07, P08, P09, P10}; Dokumentasi D = {P02, P05, P09, P11, P12, P13}. Latihan: Verifikasi apakah seluruh kode di A, L, D adalah anggota U dan hitung |A|, |L|, |D|. Kunci: Ya, masing-masing 6 anggota.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus fokus pada operasi himpunan murni tanpa menjadwalkan jam kerja atau anggaran biaya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: soal cerita dua kelompok (Bab 17). Melanjutkan ke: identifikasi rangkap tugas dengan irisan (18B). Rujukan: Munir (2022), IF2120 Himpunan.</p>
  <h4>Kesalahan umum</h4><p>Mencatat nama panggilan berbeda untuk satu orang yang sama sehingga ukuran |U| membesar secara fiktif.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi rangkap tugas melalui operasi irisan</h3></summary>
  <p><strong>Catatan:</strong> Menemukan seluruh panitia yang memegang dua divisi sekaligus maupun tiga divisi sekaligus menggunakan irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ketiga irisan pasangan (A ∩ L, A ∩ D, L ∩ D) dan irisan rangkap tiga (A ∩ L ∩ D) untuk audit beban kerja.</p>
  <h4>Poin bahasan</h4><p>Identifikasi beban kerja ganda (irisan 2 divisi) dan beban kerja penuh (irisan 3 divisi); pemisahan daftar 'tepat dua divisi' dari daftar 'tiga divisi'.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan A ∩ L ∩ D memuat panitia berisiko kelelahan tertinggi karena wajib hadir di seluruh rapat koordinasi ketiga divisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung A ∩ L, A ∩ D, dan L ∩ D; (2) iriskan ketiganya untuk mendapat A ∩ L ∩ D; (3) kurangkan irisan bertiga dari tiap irisan pasangan untuk mendapat daftar rangkap tepat dua divisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (data 18A): A ∩ L = {P04, P05}; A ∩ D = {P02, P05}; L ∩ D = {P05, P09}; A ∩ L ∩ D = {P05}. Jadi pemegang tepat dua divisi adalah P04 (A–L), P02 (A–D), dan P09 (L–D); pemegang tiga divisi adalah P05. Latihan: Jika ada aturan maksimal 2 divisi per orang, siapa yang harus dilepas dari salah satu divisi? Kunci: {P05}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema pembobotan jam kerja antar-divisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pemetaan data panitia (18A). Melanjutkan ke: deteksi panitia belum kebagian divisi (18C). Rujukan: Lipschutz (1998), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut jumlah pemegang tepat dua divisi adalah 2 + 2 + 2 = 6 karena lupa mengeluarkan P05 dari masing-masing irisan pasangan.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi panitia tunggal tugas dan belum tertugas</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan operasi gabungan, selisih, dan komplemen untuk mencari panitia fokus satu divisi serta panitia cadangan tanpa divisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung anggota eksklusif tiap divisi (misal A ∖ (L ∪ D)) serta komplemen gabungan (A ∪ L ∪ D)^c.</p>
  <h4>Poin bahasan</h4><p>Gabungan A ∪ L ∪ D (semua panitia aktif); komplemen (A ∪ L ∪ D)^c (panitia belum tertugas); selisih eksklusif masing-masing divisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap anggota di (A ∪ L ∪ D)^c belum ditugaskan ke divisi mana pun dan tersedia untuk menggantikan beban rangkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung A ∪ L ∪ D; (2) hitung komplemen terhadap U untuk menemukan panitia tanpa tugas; (3) hitung anggota eksklusif tiap divisi dengan selisih terhadap gabungan dua divisi lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (data 18A): A ∪ L ∪ D = {P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13} (13 orang). Komplemen terhadap U = {P14, P15, P16} (3 orang cadangan). Hanya Acara: A ∖ (L ∪ D) = {P01, P03, P06} (3). Hanya Logistik: {P07, P08, P10} (3). Hanya Dokumentasi: {P11, P12, P13} (3). Latihan: Verifikasi total seluruh kelompok saling lepas terhadap |U|. Kunci: 3 + 3 + 3 (tunggal) + 3 (ganda) + 1 (tiga) + 3 (cadangan) = 16 = |U|.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penentuan kompensasi atau jadwal piket hari pelaksanaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: deteksi rangkap tugas (18B). Melanjutkan ke: penyeimbangan tugas dengan operasi pembaruan himpunan (18D). Rujukan: Rosen (2019), Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah panitia aktif adalah |A| + |L| + |D| = 18 orang padahal total panitia hanya 16.</p>
  </details>
  <details>
  <summary><h3>D. Penyeimbangan beban divisi menggunakan operasi himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ulang keanggotaan divisi baru sehingga tidak ada rangkap tiga divisi dan seluruh panitia cadangan ikut bertugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodelkan perubahan keanggotaan memakai operasi selisih (mengeluarkan anggota) dan gabungan (memasukkan cadangan) lalu menghitung ulang metrik beban.</p>
  <h4>Poin bahasan</h4><p>Strategi penugasan ulang: keluarkan P05 dari L (L' = L ∖ {P05}); masukkan P14 ke A, P15 ke L, P16 ke D; hitung ulang irisan dan komplemen baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi pembaruan himpunan menjamin setiap perubahan tercatat transparan sebagai operasi selisih atau gabungan terhadap himpunan lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) definisikan A', L', D' hasil revisi; (2) periksa A' ∩ L' ∩ D' harus ∅; (3) periksa (A' ∪ L' ∪ D')^c harus ∅; (4) laporkan ukuran tiap divisi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: A' = A ∪ {P14} (7 orang), L' = (L ∖ {P05}) ∪ {P15} (6 orang), D' = D ∪ {P16} (7 orang). Kini A' ∩ L' ∩ D' = ∅ (tidak ada rangkap tiga!), dan (A' ∪ L' ∪ D')^c = ∅ (semua 16 panitia aktif!). Latihan: Hitung selisih simetris L △ L' untuk melihat siapa saja yang masuk atau keluar dari Divisi Logistik. Kunci: L △ L' = {P05, P15}.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan satu iterasi perbaikan; penjadwalan optimasi kombinatorial berada di Matematika Diskrit.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: panitia tunggal dan cadangan (18C). Melanjutkan ke: audit akhir dan laporan eksekutif kasus (18E). Rujukan: Doerr &amp; Levasseur (2022), Bab 1.2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan anggota cadangan baru ke dua divisi sekaligus tanpa memeriksa efeknya pada irisan baru.</p>
  </details>
  <details>
  <summary><h3>E. Audit akhir dan ringkasan struktur laporan kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyusun laporan akhir studi kasus yang lengkap, dapat ditelusuri, dan lolos seluruh pemeriksaan kardinalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum perbandingan kondisi awal vs kondisi sesudah penyeimbangan dalam format ringkasan operasional yang terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Rekonsiliasi awal vs akhir: jumlah aktif (13 → 16), cadangan (3 → 0), rangkap tiga (1 → 0), rangkap dua (3 → 4, karena P05 bergeser dari rangkap tiga menjadi rangkap dua A'∩D'); konfirmasi dengan rumus inklusi-eksklusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi akhir: |A'| + |L'| + |D'| - |A'∩L'| - |A'∩D'| - |L'∩D'| + |A'∩L'∩D'| = 7 + 6 + 7 - 1 - 2 - 1 + 0 = 16 = |U|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) susun tabel perbandingan awal vs revisi; (2) jalankan uji rumus inklusi-eksklusi tiga himpunan; (3) tulis kesimpulan singkat rekomendasi penugasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil audit revisi: A'∩L'={P04} (1), A'∩D'={P02, P05} (2), L'∩D'={P09} (1), A'∩L'∩D'=∅ (0). Total tepat dua divisi = 1 + 2 + 1 = 4 orang. Uji rumus: (7 + 6 + 7) - (1 + 2 + 1) + 0 = 16 = |U| (lolos 100%). Latihan akhir: Bila P05 juga dikeluarkan dari A', hitung ulang seluruh metrik rangkap dua dan ukuran A''. Kunci: |A''| = 6, A''∩D' = {P02}, rangkap dua menjadi 3 orang (P04, P02, P09), uji rumus: (6+6+7) - (1+1+1) + 0 = 16.</p>
  <h4>Batas Cakupan</h4><p>Mengakhiri cakupan buku Operasi Himpunan; pembuktian hukum serta identitas operasi diteruskan ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: penyeimbangan beban divisi (18D). Melanjutkan ke: Hukum dan Identitas Himpunan (Buku 23). Rujukan: Rosen (2019), Bab 2.2; Epp (2020), Bab 6.1.</p>
  <h4>Kesalahan umum</h4><p>Mengubah ukuran |L'| ketika P05 dikeluarkan namun lupa memperbarui hitungan irisan A' ∩ D' sehingga pemeriksaan jumlah meleset.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Doerr, A., &amp; Levasseur, K. (2022). <em>Applied Discrete Structures</em>. Mathematics LibreTexts, Bab 1.2 (Basic Set Operations).</li>
  <li>Enderton, H. B. (1977). <em>Elements of Set Theory</em>. Academic Press, Bab 1–2 (Introduction; Axioms and Operations).</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (Ed. 5, Metric Version). Cengage Learning, Bab 6.1 (Set Theory: Definitions and the Element Method of Proof, hlm. 377–390).</li>
  <li>Halmos, P. R. (1960). <em>Naive Set Theory</em>. D. Van Nostrand, Seksi 1–5 (Extension, Specification, Unordered Pairs, Unions and Intersections, Complements and Powers).</li>
  <li>Lipschutz, S. (1998). <em>Schaum's Outline of Theory and Problems of Set Theory and Related Topics</em> (Ed. 2). McGraw-Hill, Bab 1 (Sets and Basic Operations on Sets, Seksi 1.1–1.6).</li>
  <li>Munir, R. (2022). <em>Diktat IF2120 Matematika Diskrit: Himpunan</em>. Program Studi Teknik Informatika, STEI Institut Teknologi Bandung.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (Ed. 8). McGraw-Hill Education, Bab 2.2 (Set Operations, hlm. 133–146).</li>
</ul>
</details>
