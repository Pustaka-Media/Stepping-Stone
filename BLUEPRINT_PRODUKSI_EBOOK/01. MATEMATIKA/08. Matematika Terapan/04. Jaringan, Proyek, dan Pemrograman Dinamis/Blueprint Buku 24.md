<h1>Aliran Maksimum dan Aliran Biaya Minimum</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / Rumpun 08. Matematika Terapan / Cabang 04. Jaringan, Proyek, dan Pemrograman Dinamis / Blueprint Buku 24.md.</p>

<p><strong>Sumber Utama Terverifikasi:</strong> <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

<h2>Daftar Bab Buku 24</h2>
<ol>
  <li>Bab 1: Gagasan aliran maksimum</li>
  <li>Bab 2: Lintasan penambah</li>
  <li>Bab 3: Aliran balik</li>
  <li>Bab 4: Potongan minimum</li>
  <li>Bab 5: Hubungan aliran dan potongan</li>
  <li>Bab 6: Aliran maksimum berulang</li>
  <li>Bab 7: Gagasan aliran biaya minimum</li>
  <li>Bab 8: Menyelesaikan aliran berbiaya minimum</li>
  <li>Bab 9: Aliran pada jaringan bertingkat</li>
  <li>Bab 10: Tabel aliran per ruas</li>
  <li>Bab 11: Kesalahan umum aliran</li>
  <li>Bab 12: Latihan aliran maksimum</li>
  <li>Bab 13: Latihan biaya minimum</li>
  <li>Bab 14: Soal cerita jaringan pipa air</li>
  <li>Bab 15: Menaksir kapasitas angkut</li>
  <li>Bab 16: Aliran dan perluasan jaringan</li>
  <li>Bab 17: Gabungan aliran dan biaya</li>
  <li>Bab 18: Kajian kasus kapasitas jalan lingkar</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan aliran maksimum</h2></summary>

<p><strong>Catatan:</strong> Formulasi masalah Maximum Flow, fungsi aliran layak, dan arti operasional nilai v(f). Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Pengertian nilai aliran v(f) dari S ke T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total aliran bersih yang keluar dari sumber S menuju tujuan T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian nilai aliran v(f) dari S ke T: v(f) = Σ f(S, j) - Σ f(j, S).</li>
    <li>Menghitung total aliran bersih yang keluar dari sumber S menuju tujuan T.</li>
    <li>Contoh acuan: Sumber S mengirim 8 lewat A dan 7 lewat B memberi nilai aliran v(f) = 15 unit/jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v(f) = Σ f(S, j) - Σ f(j, S) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada kebocoran sehingga nilai masuk di T tepat sama dengan v(f).</p>
  <ul>
    <li>Gunakan relasi v(f) = Σ f(S, j) - Σ f(j, S) sesuai konteks pengertian nilai aliran v(f) dari s ke t.</li>
    <li>Jalankan langkah hitung: Pastikan tidak ada kebocoran sehingga nilai masuk di T tepat sama dengan v(f).</li>
    <li>Uji silang hasil numerik terhadap contoh: Sumber S mengirim 8 lewat A dan 7 lewat B memberi nilai aliran v(f) = 15 unit/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumber S mengirim 8 lewat A dan 7 lewat B memberi nilai aliran v(f) = 15 unit/jam.</p>
  <ul>
    <li>Buktikan Σ f(i, T) = v(f) dari hukum kekekalan simpul.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1A berfokus pada pengertian nilai aliran v(f) dari s ke t tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Syarat batas kapasitas dan kekekalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis dua kendala wajib setiap masalah aliran maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas kapasitas dan kekekalan: 0 ≤ f_ij ≤ u_ij dan Σ f_in = Σ f_out.</li>
    <li>Menulis dua kendala wajib setiap masalah aliran maksimum.</li>
    <li>Contoh acuan: Ruas dengan kapasitas 10 dapat dialiri 0..10 tetapi tidak pernah 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ f_ij ≤ u_ij dan Σ f_in = Σ f_out (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap ruas dan simpul transit sebelum menaikkan nilai v(f).</p>
  <ul>
    <li>Gunakan relasi 0 ≤ f_ij ≤ u_ij dan Σ f_in = Σ f_out sesuai konteks syarat batas kapasitas dan kekekalan.</li>
    <li>Jalankan langkah hitung: Periksa setiap ruas dan simpul transit sebelum menaikkan nilai v(f).</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas dengan kapasitas 10 dapat dialiri 0..10 tetapi tidak pernah 11.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas dengan kapasitas 10 dapat dialiri 0..10 tetapi tidak pernah 11.</p>
  <ul>
    <li>Mengapa aliran negatif tidak diperbolehkan pada graf asli?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1B berfokus pada syarat batas kapasitas dan kekekalan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali tujuan maksimasi aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami aplikasi nyata di pipa air, lalu lintas tol, dan bandwidth data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali tujuan maksimasi aliran: max v(f) pada graf berkapasitas G(V,E,u).</li>
    <li>Memahami aplikasi nyata di pipa air, lalu lintas tol, dan bandwidth data.</li>
    <li>Contoh acuan: Operator air bersih ingin memompa debit maksimum tanpa memecahkan pipa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>max v(f) pada graf berkapasitas G(V,E,u) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan masalah memaksimalkan volume dari meminimalkan jarak.</p>
  <ul>
    <li>Gunakan relasi max v(f) pada graf berkapasitas G(V,E,u) sesuai konteks mengenali tujuan maksimasi aliran.</li>
    <li>Jalankan langkah hitung: Bedakan masalah memaksimalkan volume dari meminimalkan jarak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Operator air bersih ingin memompa debit maksimum tanpa memecahkan pipa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator air bersih ingin memompa debit maksimum tanpa memecahkan pipa.</p>
  <ul>
    <li>Berikan satu contoh masalah yang memadukan max flow dengan biaya.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1C berfokus pada mengenali tujuan maksimasi aliran tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menangani banyak sumber atau banyak tujuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan multi-sumber dengan satu super-source S* berkapasitas tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangani banyak sumber atau banyak tujuan: Tambah S* → s_i (u = ∞) dan t_j → T* (u = ∞).</li>
    <li>Menyatukan multi-sumber dengan satu super-source S* berkapasitas tak hingga.</li>
    <li>Contoh acuan: Dua waduk dan tiga kota disederhanakan menjadi satu graf S* ke T*.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambah S* → s_i (u = ∞) dan t_j → T* (u = ∞) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah masalah menjadi satu sumber-satu tujuan standar.</p>
  <ul>
    <li>Gunakan relasi Tambah S* → s_i (u = ∞) dan t_j → T* (u = ∞) sesuai konteks menangani banyak sumber atau banyak tujuan.</li>
    <li>Jalankan langkah hitung: Ubah masalah menjadi satu sumber-satu tujuan standar.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua waduk dan tiga kota disederhanakan menjadi satu graf S* ke T*.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua waduk dan tiga kota disederhanakan menjadi satu graf S* ke T*.</p>
  <ul>
    <li>Bila waduk A hanya memasok maksimal 50, berapa kapasitas S*→A?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1D berfokus pada menangani banyak sumber atau banyak tujuan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Peta algoritma penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan Ford-Fulkerson, Edmonds-Karp, dan Min-Cost Flow pada buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta algoritma penyelesaian: Augmenting Path → Residual → Min-Cut.</li>
    <li>Memetakan Ford-Fulkerson, Edmonds-Karp, dan Min-Cost Flow pada buku ini.</li>
    <li>Contoh acuan: Algoritma Edmonds-Karp (BFS) menjamin berhenti cepat bahkan pada kapasitas besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Augmenting Path → Residual → Min-Cut (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke konsep lintasan penambah di Bab 2.</p>
  <ul>
    <li>Gunakan relasi Augmenting Path → Residual → Min-Cut sesuai konteks peta algoritma penyelesaian.</li>
    <li>Jalankan langkah hitung: Lanjut ke konsep lintasan penambah di Bab 2.</li>
    <li>Uji silang hasil numerik terhadap contoh: Algoritma Edmonds-Karp (BFS) menjamin berhenti cepat bahkan pada kapasitas besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Algoritma Edmonds-Karp (BFS) menjamin berhenti cepat bahkan pada kapasitas besar.</p>
  <ul>
    <li>Lanjut ke lintasan penambah di Bab 2.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1E berfokus pada peta algoritma penyelesaian tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Lintasan penambah</h2></summary>

<p><strong>Catatan:</strong> Menemukan augmenting path dari S ke T dan menaikkan nilai aliran bertahap sebesar bottleneck residual. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Definisi lintasan penambah (augmenting path)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari rute dari S ke T di jaringan residual di mana setiap ruas memiliki r_ij &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi lintasan penambah (augmenting path): ∀(i,j) ∈ P: r_ij &gt; 0.</li>
    <li>Mencari rute dari S ke T di jaringan residual di mana setiap ruas memiliki r_ij &gt; 0.</li>
    <li>Contoh acuan: Lintasan S→A(8)→B(5)→T(10) adalah augmenting path sah karena seluruh sisa kapasitas positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∀(i,j) ∈ P: r_ij di atas  0 (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pencarian lebar (BFS) atau dalam (DFS) untuk menemukan lintasan.</p>
  <ul>
    <li>Gunakan relasi ∀(i,j) ∈ P: r_ij &gt; 0 sesuai konteks definisi lintasan penambah (augmenting path).</li>
    <li>Jalankan langkah hitung: Gunakan pencarian lebar (BFS) atau dalam (DFS) untuk menemukan lintasan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Lintasan S→A(8)→B(5)→T(10) adalah augmenting path sah karena seluruh sisa kapasitas positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lintasan S→A(8)→B(5)→T(10) adalah augmenting path sah karena seluruh sisa kapasitas positif.</p>
  <ul>
    <li>Mengapa lintasan dengan satu ruas sisa 0 bukan augmenting path?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2A berfokus pada definisi lintasan penambah (augmenting path) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung kapasitas penambah Δ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil nilai minimum sisa kapasitas sepanjang lintasan penambah P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung kapasitas penambah Δ: Δ = min_{(i,j) ∈ P} r_ij.</li>
    <li>Mengambil nilai minimum sisa kapasitas sepanjang lintasan penambah P.</li>
    <li>Contoh acuan: Pada jalur S→A(8)→B(5)→T(10), nilai penambah adalah Δ = min(8,5,10) = 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ = min_{(i,j) ∈ P} r_ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan Δ pada nilai aliran total v(f).</p>
  <ul>
    <li>Gunakan relasi Δ = min_{(i,j) ∈ P} r_ij sesuai konteks menghitung kapasitas penambah δ.</li>
    <li>Jalankan langkah hitung: Tambahkan Δ pada nilai aliran total v(f).</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada jalur S→A(8)→B(5)→T(10), nilai penambah adalah Δ = min(8,5,10) = 5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jalur S→A(8)→B(5)→T(10), nilai penambah adalah Δ = min(8,5,10) = 5.</p>
  <ul>
    <li>Perbarui nilai v(f) dari 0 menjadi 5 setelah langkah ini.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2B berfokus pada menghitung kapasitas penambah δ tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Memperbarui kapasitas ruas searah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi sisa kapasitas maju sebesar Δ di setiap ruas lintasan P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperbarui kapasitas ruas searah: r_ij(baru) = r_ij(lama) - Δ.</li>
    <li>Mengurangi sisa kapasitas maju sebesar Δ di setiap ruas lintasan P.</li>
    <li>Contoh acuan: Sesudah Δ=5: S→A tersisa 3, A→B menjadi 0 (jenuh), dan B→T tersisa 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_ij(baru) = r_ij(lama) - Δ (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai ruas yang mencapai nol sebagai jenuh (saturated).</p>
  <ul>
    <li>Gunakan relasi r_ij(baru) = r_ij(lama) - Δ sesuai konteks memperbarui kapasitas ruas searah.</li>
    <li>Jalankan langkah hitung: Tandai ruas yang mencapai nol sebagai jenuh (saturated).</li>
    <li>Uji silang hasil numerik terhadap contoh: Sesudah Δ=5: S→A tersisa 3, A→B menjadi 0 (jenuh), dan B→T tersisa 5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sesudah Δ=5: S→A tersisa 3, A→B menjadi 0 (jenuh), dan B→T tersisa 5.</p>
  <ul>
    <li>Ruas mana yang langsung hilang dari graf residual maju?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2C berfokus pada memperbarui kapasitas ruas searah tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria berhenti algoritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengakhiri iterasi ketika tidak ada lagi jalur residual dari S ke T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria berhenti algoritma: Berhenti ⇔ tidak ada augmenting path S→T.</li>
    <li>Mengakhiri iterasi ketika tidak ada lagi jalur residual dari S ke T.</li>
    <li>Contoh acuan: Jika semua ruas keluar S sudah jenuh, algoritma langsung berhenti optimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berhenti ⇔ tidak ada augmenting path S→T (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada titik berhenti, nilai v(f) saat itu dijamin merupakan aliran maksimum.</p>
  <ul>
    <li>Gunakan relasi Berhenti ⇔ tidak ada augmenting path S→T sesuai konteks kriteria berhenti algoritma.</li>
    <li>Jalankan langkah hitung: Pada titik berhenti, nilai v(f) saat itu dijamin merupakan aliran maksimum.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika semua ruas keluar S sudah jenuh, algoritma langsung berhenti optimal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika semua ruas keluar S sudah jenuh, algoritma langsung berhenti optimal.</p>
  <ul>
    <li>Apakah ada kasus ketika S masih punya sisa namun T tak terjangkau?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2D berfokus pada kriteria berhenti algoritma tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan iterasi Ford-Fulkerson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam tabel (Iterasi, Lintasan P, Δ, Aliran Kumulatif) agar mudah diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan iterasi Ford-Fulkerson: Catat setiap langkah tanpa melompati.</li>
    <li>Merekam tabel (Iterasi, Lintasan P, Δ, Aliran Kumulatif) agar mudah diaudit.</li>
    <li>Contoh acuan: Tiga lintasan dengan Δ = 5, 4, 3 menghasilkan total aliran maksimum 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catat setiap langkah tanpa melompati (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa total kolom Δ tepat sama dengan nilai akhir v(f).</p>
  <ul>
    <li>Gunakan relasi Catat setiap langkah tanpa melompati sesuai konteks ringkasan iterasi ford-fulkerson.</li>
    <li>Jalankan langkah hitung: Periksa total kolom Δ tepat sama dengan nilai akhir v(f).</li>
    <li>Uji silang hasil numerik terhadap contoh: Tiga lintasan dengan Δ = 5, 4, 3 menghasilkan total aliran maksimum 12.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga lintasan dengan Δ = 5, 4, 3 menghasilkan total aliran maksimum 12.</p>
  <ul>
    <li>Lanjut ke konsep aliran balik di Bab 3.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2E berfokus pada ringkasan iterasi ford-fulkerson tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Aliran balik</h2></summary>

<p><strong>Catatan:</strong> Membangun ruas balik (backward edge) pada jaringan residual untuk mengoreksi alokasi awal suboptimal. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Mengapa ruas balik sangat penting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari jebakan algoritma serakah yang mengunci ruas tengah secara keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa ruas balik sangat penting: Aliran maju f_ij membuka ruas balik j→i sebesar f_ij.</li>
    <li>Menghindari jebakan algoritma serakah yang mengunci ruas tengah secara keliru.</li>
    <li>Contoh acuan: Jaringan berlian klasik hanya mencapai aliran maksimum 20 jika aliran awal di tengah bisa ditarik balik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aliran maju f_ij membuka ruas balik j→i sebesar f_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ruas balik sebagai mekanisme 'membatalkan dan mengalihkan' aliran.</p>
  <ul>
    <li>Gunakan relasi Aliran maju f_ij membuka ruas balik j→i sebesar f_ij sesuai konteks mengapa ruas balik sangat penting.</li>
    <li>Jalankan langkah hitung: Gunakan ruas balik sebagai mekanisme 'membatalkan dan mengalihkan' aliran.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jaringan berlian klasik hanya mencapai aliran maksimum 20 jika aliran awal di tengah bisa ditarik balik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan berlian klasik hanya mencapai aliran maksimum 20 jika aliran awal di tengah bisa ditarik balik.</p>
  <ul>
    <li>Apa yang terjadi jika kita melarang ruas balik pada graf berlian?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3A berfokus pada mengapa ruas balik sangat penting tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme graf residual G_f</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan ruas maju (u_ij - f_ij) dan ruas balik (f_ij) dalam satu diagram.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme graf residual G_f: r(i,j) = u_ij - f_ij ; r(j,i) = f_ij.</li>
    <li>Menyatukan ruas maju (u_ij - f_ij) dan ruas balik (f_ij) dalam satu diagram.</li>
    <li>Contoh acuan: Ruas A→B (u=10, f=6) menghasilkan r(A,B)=4 dan ruas balik r(B,A)=6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r(i,j) = u_ij - f_ij ; r(j,i) = f_ij (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan hanya panah yang memiliki nilai residual &gt; 0.</p>
  <ul>
    <li>Gunakan relasi r(i,j) = u_ij - f_ij ; r(j,i) = f_ij sesuai konteks mekanisme graf residual g_f.</li>
    <li>Jalankan langkah hitung: Sertakan hanya panah yang memiliki nilai residual &gt; 0.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas A→B (u=10, f=6) menghasilkan r(A,B)=4 dan ruas balik r(B,A)=6.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas A→B (u=10, f=6) menghasilkan r(A,B)=4 dan ruas balik r(B,A)=6.</p>
  <ul>
    <li>Hitung kedua nilai residual jika f_AB dinaikkan menjadi 10.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3B berfokus pada mekanisme graf residual g_f tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengurangi aliran saat melintasi ruas balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa mengirim Δ lewat ruas balik j→i berarti mengurangi f_ij sebesar Δ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurangi aliran saat melintasi ruas balik: Maju: f_ij + Δ ; Balik: f_ij - Δ.</li>
    <li>Memahami bahwa mengirim Δ lewat ruas balik j→i berarti mengurangi f_ij sebesar Δ.</li>
    <li>Contoh acuan: Mengalirkan 3 lewat ruas balik B→A menurunkan aliran A→B dari 6 menjadi 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maju: f_ij + Δ ; Balik: f_ij - Δ (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan hasil f_ij baru tetap memenuhi 0 ≤ f_ij ≤ u_ij.</p>
  <ul>
    <li>Gunakan relasi Maju: f_ij + Δ ; Balik: f_ij - Δ sesuai konteks mengurangi aliran saat melintasi ruas balik.</li>
    <li>Jalankan langkah hitung: Pastikan hasil f_ij baru tetap memenuhi 0 ≤ f_ij ≤ u_ij.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mengalirkan 3 lewat ruas balik B→A menurunkan aliran A→B dari 6 menjadi 3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengalirkan 3 lewat ruas balik B→A menurunkan aliran A→B dari 6 menjadi 3.</p>
  <ul>
    <li>Verifikasi kekekalan simpul A dan B tetap terjaga!</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3C berfokus pada mengurangi aliran saat melintasi ruas balik tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menelusuri contoh klasik pengalihan aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan ulang graf 4 simpul di mana iterasi 2 menggunakan ruas balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menelusuri contoh klasik pengalihan aliran: Iterasi 1: S→A→B→T; Iterasi 2: S→B→A→T.</li>
    <li>Mengerjakan ulang graf 4 simpul di mana iterasi 2 menggunakan ruas balik.</li>
    <li>Contoh acuan: Aliran balik di B→A melepaskan ruang di A untuk dialirkan langsung ke T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi 1: S→A→B→T; Iterasi 2: S→B→A→T (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati total aliran melonjak dari suboptimal 10 ke optimal 20.</p>
  <ul>
    <li>Gunakan relasi Iterasi 1: S→A→B→T; Iterasi 2: S→B→A→T sesuai konteks menelusuri contoh klasik pengalihan aliran.</li>
    <li>Jalankan langkah hitung: Amati total aliran melonjak dari suboptimal 10 ke optimal 20.</li>
    <li>Uji silang hasil numerik terhadap contoh: Aliran balik di B→A melepaskan ruang di A untuk dialirkan langsung ke T.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Aliran balik di B→A melepaskan ruang di A untuk dialirkan langsung ke T.</p>
  <ul>
    <li>Gambar graf akhir f_ij tanpa menyertakan ruas balik bantu.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3D berfokus pada menelusuri contoh klasik pengalihan aliran tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Validasi hasil akhir terhadap kapasitas asli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan aliran bersih akhir f_ij selalu positif dan memenuhi batas u_ij.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi hasil akhir terhadap kapasitas asli: 0 ≤ f_ij ≤ u_ij setelah pembatalan.</li>
    <li>Memastikan aliran bersih akhir f_ij selalu positif dan memenuhi batas u_ij.</li>
    <li>Contoh acuan: Seluruh ruas balik tidak pernah muncul pada solusi aliran akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ f_ij ≤ u_ij setelah pembatalan (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke konsep potongan minimum di Bab 4.</p>
  <ul>
    <li>Gunakan relasi 0 ≤ f_ij ≤ u_ij setelah pembatalan sesuai konteks validasi hasil akhir terhadap kapasitas asli.</li>
    <li>Jalankan langkah hitung: Lanjut ke konsep potongan minimum di Bab 4.</li>
    <li>Uji silang hasil numerik terhadap contoh: Seluruh ruas balik tidak pernah muncul pada solusi aliran akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh ruas balik tidak pernah muncul pada solusi aliran akhir.</p>
  <ul>
    <li>Lanjut ke potongan minimum di Bab 4.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3E berfokus pada validasi hasil akhir terhadap kapasitas asli tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Potongan minimum</h2></summary>

<p><strong>Catatan:</strong> Definisi partisi s-t cut (A, B), penghitungan kapasitas potongan, dan pencarian min-cut. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Definisi partisi s-t cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi seluruh simpul V menjadi dua himpunan saling lepas A (memuat S) dan B (memuat T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi partisi s-t cut: V = A ∪ B, A ∩ B = ∅, S ∈ A, T ∈ B.</li>
    <li>Membagi seluruh simpul V menjadi dua himpunan saling lepas A (memuat S) dan B (memuat T).</li>
    <li>Contoh acuan: Pada 4 simpul (S, A, B, T), terdapat 2^2 = 4 kemungkinan partisi s-t cut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V = A ∪ B, A ∩ B = ∅, S ∈ A, T ∈ B (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan semua kombinasi partisi valid untuk jaringan kecil.</p>
  <ul>
    <li>Gunakan relasi V = A ∪ B, A ∩ B = ∅, S ∈ A, T ∈ B sesuai konteks definisi partisi s-t cut.</li>
    <li>Jalankan langkah hitung: Tentukan semua kombinasi partisi valid untuk jaringan kecil.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada 4 simpul (S, A, B, T), terdapat 2^2 = 4 kemungkinan partisi s-t cut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4 simpul (S, A, B, T), terdapat 2^2 = 4 kemungkinan partisi s-t cut.</p>
  <ul>
    <li>Berapa jumlah kemungkinan s-t cut untuk graf dengan 6 simpul total?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4A berfokus pada definisi partisi s-t cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung kapasitas potongan c(A, B)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan kapasitas hanya ruas yang bergerak searah dari A menuju B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung kapasitas potongan c(A, B): c(A, B) = Σ_{i ∈ A, j ∈ B} u_ij.</li>
    <li>Menjumlahkan kapasitas hanya ruas yang bergerak searah dari A menuju B.</li>
    <li>Contoh acuan: Jika ruas A→B berkapasitas 8 dan 5 sedangkan B→A berkapasitas 10, kapasitas cut = 8 + 5 = 13.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c(A, B) = Σ_{i ∈ A, j ∈ B} u_ij (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Abaikan ruas yang bergerak berlawanan arah dari B kembali ke A.</p>
  <ul>
    <li>Gunakan relasi c(A, B) = Σ_{i ∈ A, j ∈ B} u_ij sesuai konteks menghitung kapasitas potongan c(a, b).</li>
    <li>Jalankan langkah hitung: Abaikan ruas yang bergerak berlawanan arah dari B kembali ke A.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika ruas A→B berkapasitas 8 dan 5 sedangkan B→A berkapasitas 10, kapasitas cut = 8 + 5 = 13.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ruas A→B berkapasitas 8 dan 5 sedangkan B→A berkapasitas 10, kapasitas cut = 8 + 5 = 13.</p>
  <ul>
    <li>Mengapa ruas balik B→A tidak dihitung dalam kapasitas potongan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4B berfokus pada menghitung kapasitas potongan c(a, b) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali batas atas nilai aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan setiap aliran layak v(f) tidak pernah melampaui kapasitas potongan mana pun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali batas atas nilai aliran: v(f) ≤ c(A, B) untuk semua cut (A, B).</li>
    <li>Membuktikan setiap aliran layak v(f) tidak pernah melampaui kapasitas potongan mana pun.</li>
    <li>Contoh acuan: Cut terkecil 15 langsung membuktikan tidak mungkin ada aliran sebesar 18.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v(f) ≤ c(A, B) untuk semua cut (A, B) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan potongan terkecil yang terlihat untuk menaksir batas atas aliran.</p>
  <ul>
    <li>Gunakan relasi v(f) ≤ c(A, B) untuk semua cut (A, B) sesuai konteks mengenali batas atas nilai aliran.</li>
    <li>Jalankan langkah hitung: Gunakan potongan terkecil yang terlihat untuk menaksir batas atas aliran.</li>
    <li>Uji silang hasil numerik terhadap contoh: Cut terkecil 15 langsung membuktikan tidak mungkin ada aliran sebesar 18.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cut terkecil 15 langsung membuktikan tidak mungkin ada aliran sebesar 18.</p>
  <ul>
    <li>Cari satu cut yang segera menggagalkan klaim aliran 25.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4C berfokus pada mengenali batas atas nilai aliran tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menemukan min-cut dari graf residual akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan semua simpul yang masih terjangkau dari S di graf residual akhir ke himpunan A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan min-cut dari graf residual akhir: A = {v : ada jalur S→v di G_f}; B = V \ A.</li>
    <li>Mengumpulkan semua simpul yang masih terjangkau dari S di graf residual akhir ke himpunan A.</li>
    <li>Contoh acuan: Jika setelah iterasi berakhir hanya S dan A yang terjangkau, min-cut memisahkan {S,A} dari {B,T}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A = {v : ada jalur S→v di G_f}; B = V \ A (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kapasitas seluruh ruas asli dari A ke B.</p>
  <ul>
    <li>Gunakan relasi A = {v : ada jalur S→v di G_f}; B = V \ A sesuai konteks menemukan min-cut dari graf residual akhir.</li>
    <li>Jalankan langkah hitung: Jumlahkan kapasitas seluruh ruas asli dari A ke B.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika setelah iterasi berakhir hanya S dan A yang terjangkau, min-cut memisahkan {S,A} dari {B,T}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika setelah iterasi berakhir hanya S dan A yang terjangkau, min-cut memisahkan {S,A} dari {B,T}.</p>
  <ul>
    <li>Verifikasi bahwa seluruh ruas penyeberangan A→B pasti jenuh penuh.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4D berfokus pada menemukan min-cut dari graf residual akhir tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Arti manajerial potongan minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan ruas-ruas di min-cut sebagai prioritas utama ekspansi kapasitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti manajerial potongan minimum: Melebarkan ruas di luar min-cut tidak menaikkan max flow.</li>
    <li>Menunjukkan ruas-ruas di min-cut sebagai prioritas utama ekspansi kapasitas.</li>
    <li>Contoh acuan: Proyek pelebaran yang menyentuh satu ruas min-cut langsung membuka potensi debit baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melebarkan ruas di luar min-cut tidak menaikkan max flow (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan anggaran investasi hanya pada ruas penyeberangan min-cut.</p>
  <ul>
    <li>Gunakan relasi Melebarkan ruas di luar min-cut tidak menaikkan max flow sesuai konteks arti manajerial potongan minimum.</li>
    <li>Jalankan langkah hitung: Fokuskan anggaran investasi hanya pada ruas penyeberangan min-cut.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek pelebaran yang menyentuh satu ruas min-cut langsung membuka potensi debit baru.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek pelebaran yang menyentuh satu ruas min-cut langsung membuka potensi debit baru.</p>
  <ul>
    <li>Lanjut ke teorema Max-Flow Min-Cut di Bab 5.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4E berfokus pada arti manajerial potongan minimum tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Hubungan aliran dan potongan</h2></summary>

<p><strong>Catatan:</strong> Teorema Max-Flow Min-Cut sebagai sertifikat optimalitas matematis paling elegan di riset operasi. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Pernyataan teorema Max-Flow Min-Cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyetarakan nilai aliran maksimum dengan kapasitas potongan minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema Max-Flow Min-Cut: max v(f) = min c(A, B).</li>
    <li>Menyetarakan nilai aliran maksimum dengan kapasitas potongan minimum.</li>
    <li>Contoh acuan: Menemukan v(f)=15 sekaligus cut bernilai 15 langsung mengesahkan optimalitas tanpa ragu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>max v(f) = min c(A, B) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan ini sebagai bukti mutlak bahwa solusi tidak bisa diperbaiki lagi.</p>
  <ul>
    <li>Gunakan relasi max v(f) = min c(A, B) sesuai konteks pernyataan teorema max-flow min-cut.</li>
    <li>Jalankan langkah hitung: Gunakan persamaan ini sebagai bukti mutlak bahwa solusi tidak bisa diperbaiki lagi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menemukan v(f)=15 sekaligus cut bernilai 15 langsung mengesahkan optimalitas tanpa ragu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan v(f)=15 sekaligus cut bernilai 15 langsung mengesahkan optimalitas tanpa ragu.</p>
  <ul>
    <li>Mengapa v(f)=12 dan cut=15 berarti masih ada augmenting path?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5A berfokus pada pernyataan teorema max-flow min-cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Tiga kondisi ekuivalen optimalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kesetaraan: tidak ada augmenting path, v(f)=c(A,B), dan aliran maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kondisi ekuivalen optimalitas: 1) f max ⇔ 2) no aug path ⇔ 3) ∃ cut c=v(f).</li>
    <li>Memahami kesetaraan: tidak ada augmenting path, v(f)=c(A,B), dan aliran maksimum.</li>
    <li>Contoh acuan: Ketiadaan jalur di G_f otomatis menghasilkan partisi {A, B} yang tepat bernilai v(f).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1) f max ⇔ 2) no aug path ⇔ 3) ∃ cut c=v(f) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan salah satu kondisi untuk memverifikasi kedua kondisi lainnya.</p>
  <ul>
    <li>Gunakan relasi 1) f max ⇔ 2) no aug path ⇔ 3) ∃ cut c=v(f) sesuai konteks tiga kondisi ekuivalen optimalitas.</li>
    <li>Jalankan langkah hitung: Gunakan salah satu kondisi untuk memverifikasi kedua kondisi lainnya.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ketiadaan jalur di G_f otomatis menghasilkan partisi {A, B} yang tepat bernilai v(f).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketiadaan jalur di G_f otomatis menghasilkan partisi {A, B} yang tepat bernilai v(f).</p>
  <ul>
    <li>Tunjukkan bahwa seluruh ruas B→A pada min-cut pasti beraliran 0.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5B berfokus pada tiga kondisi ekuivalen optimalitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Uji dualitas sebagai sertifikat jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan menyediakan kedua angka (aliran dan cut) dalam laporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dualitas sebagai sertifikat jawaban: v(f) adalah batas bawah; c(A,B) batas atas.</li>
    <li>Menjelaskan keuntungan menyediakan kedua angka (aliran dan cut) dalam laporan.</li>
    <li>Contoh acuan: Menyertakan himpunan A={S,A} dan B={B,T} membuat laporan langsung dapat diaudit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v(f) adalah batas bawah; c(A,B) batas atas (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila batas bawah = batas atas, celah optimalitas tepat 0%.</p>
  <ul>
    <li>Gunakan relasi v(f) adalah batas bawah; c(A,B) batas atas sesuai konteks uji dualitas sebagai sertifikat jawaban.</li>
    <li>Jalankan langkah hitung: Bila batas bawah = batas atas, celah optimalitas tepat 0%.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menyertakan himpunan A={S,A} dan B={B,T} membuat laporan langsung dapat diaudit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyertakan himpunan A={S,A} dan B={B,T} membuat laporan langsung dapat diaudit.</p>
  <ul>
    <li>Buat contoh sertifikat optimalitas untuk jaringan 4 simpul.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5C berfokus pada uji dualitas sebagai sertifikat jawaban tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Kepekaan max flow terhadap perubahan kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dampak penambahan 1 unit kapasitas pada ruas min-cut vs non-min-cut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepekaan max flow terhadap perubahan kapasitas: Ruas min-cut: +1 bisa menaikkan max flow.</li>
    <li>Menghitung dampak penambahan 1 unit kapasitas pada ruas min-cut vs non-min-cut.</li>
    <li>Contoh acuan: Menambah kapasitas ruas di luar min-cut memberi dampak nol pada max flow.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruas min-cut: +1 bisa menaikkan max flow (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah ada min-cut alternatif lain yang menahan aliran.</p>
  <ul>
    <li>Gunakan relasi Ruas min-cut: +1 bisa menaikkan max flow sesuai konteks kepekaan max flow terhadap perubahan kapasitas.</li>
    <li>Jalankan langkah hitung: Cek apakah ada min-cut alternatif lain yang menahan aliran.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menambah kapasitas ruas di luar min-cut memberi dampak nol pada max flow.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambah kapasitas ruas di luar min-cut memberi dampak nol pada max flow.</p>
  <ul>
    <li>Identifikasi kondisi ketika dua min-cut kembar sama-sama membatasi.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5D berfokus pada kepekaan max flow terhadap perubahan kapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan teori dasar sebelum Bab 6</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan transisi ke strategi mempercepat iterasi dan masalah biaya minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan teori dasar sebelum Bab 6: Teori selesai → Praktik &amp; Min-Cost.</li>
    <li>Menyiapkan transisi ke strategi mempercepat iterasi dan masalah biaya minimum.</li>
    <li>Contoh acuan: Teorema Max-Flow Min-Cut menjadi tolok ukur seluruh latihan Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teori selesai → Praktik &amp; Min-Cost (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 5 dengan penguatan bukti silang.</p>
  <ul>
    <li>Gunakan relasi Teori selesai → Praktik &amp; Min-Cost sesuai konteks ringkasan teori dasar sebelum bab 6.</li>
    <li>Jalankan langkah hitung: Tutup Bab 5 dengan penguatan bukti silang.</li>
    <li>Uji silang hasil numerik terhadap contoh: Teorema Max-Flow Min-Cut menjadi tolok ukur seluruh latihan Bab 12.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Teorema Max-Flow Min-Cut menjadi tolok ukur seluruh latihan Bab 12.</p>
  <ul>
    <li>Lanjut ke aliran maksimum berulang di Bab 6.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5E berfokus pada ringkasan teori dasar sebelum bab 6 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aliran maksimum berulang</h2></summary>

<p><strong>Catatan:</strong> Algoritma Edmonds-Karp (BFS jalur terpendek) dan penanganan kapasitas bernilai besar/pecahan. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Aturan BFS pada algoritma Edmonds-Karp</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih selalu lintasan penambah dengan jumlah ruas paling sedikit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan BFS pada algoritma Edmonds-Karp: Pilih P dengan hop count minimum.</li>
    <li>Memilih selalu lintasan penambah dengan jumlah ruas paling sedikit.</li>
    <li>Contoh acuan: Pemilihan jalur 2 ruas menghindari bolak-balik ribuan kali pada kapasitas besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih P dengan hop count minimum (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan antrean (queue) sederhana saat mencari di G_f.</p>
  <ul>
    <li>Gunakan relasi Pilih P dengan hop count minimum sesuai konteks aturan bfs pada algoritma edmonds-karp.</li>
    <li>Jalankan langkah hitung: Gunakan antrean (queue) sederhana saat mencari di G_f.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pemilihan jalur 2 ruas menghindari bolak-balik ribuan kali pada kapasitas besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemilihan jalur 2 ruas menghindari bolak-balik ribuan kali pada kapasitas besar.</p>
  <ul>
    <li>Bandingkan jumlah iterasi BFS vs pemilihan acak DFS pada graf berlian.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6A berfokus pada aturan bfs pada algoritma edmonds-karp tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Jaminan kompleksitas polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan Edmonds-Karp selalu berhenti dalam O(V·E^2) langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaminan kompleksitas polinomial: Tidak bergantung pada besar angka kapasitas u_ij.</li>
    <li>Memahami alasan Edmonds-Karp selalu berhenti dalam O(V·E^2) langkah.</li>
    <li>Contoh acuan: Ford-Fulkerson biasa bisa lambat bila u=1.000.000, sedangkan Edmonds-Karp selesai dalam beberapa langkah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak bergantung pada besar angka kapasitas u_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocok untuk masalah pipa/telekomunikasi berkapasitas ribuan atau desimal.</p>
  <ul>
    <li>Gunakan relasi Tidak bergantung pada besar angka kapasitas u_ij sesuai konteks jaminan kompleksitas polinomial.</li>
    <li>Jalankan langkah hitung: Cocok untuk masalah pipa/telekomunikasi berkapasitas ribuan atau desimal.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ford-Fulkerson biasa bisa lambat bila u=1.000.000, sedangkan Edmonds-Karp selesai dalam beberapa langkah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ford-Fulkerson biasa bisa lambat bila u=1.000.000, sedangkan Edmonds-Karp selesai dalam beberapa langkah.</p>
  <ul>
    <li>Mengapa pemilihan lintasan terpendek mencegah degenerasi?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6B berfokus pada jaminan kompleksitas polinomial tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Pembaruan jaringan pada multi-periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengadaptasi aliran maksimum ketika kapasitas u_ij berubah antara pagi dan malam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan jaringan pada multi-periode: Selesaikan per rezim waktu secara terpisah.</li>
    <li>Mengadaptasi aliran maksimum ketika kapasitas u_ij berubah antara pagi dan malam.</li>
    <li>Contoh acuan: Kapasitas jalan turun 30% saat hujan dapat memindahkan lokasi min-cut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selesaikan per rezim waktu secara terpisah (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai v(f) pagi vs malam untuk penjadwalan staf.</p>
  <ul>
    <li>Gunakan relasi Selesaikan per rezim waktu secara terpisah sesuai konteks pembaruan jaringan pada multi-periode.</li>
    <li>Jalankan langkah hitung: Bandingkan nilai v(f) pagi vs malam untuk penjadwalan staf.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kapasitas jalan turun 30% saat hujan dapat memindahkan lokasi min-cut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas jalan turun 30% saat hujan dapat memindahkan lokasi min-cut.</p>
  <ul>
    <li>Hitung ulang max flow bila satu jalur ditutup sementara.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6C berfokus pada pembaruan jaringan pada multi-periode tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Masalah penugasan sebagai max flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pencocokan pekerja-tugas (bipartite matching) ke kapasitas 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah penugasan sebagai max flow: S→Pekerja(1)→Tugas(1)→T(1).</li>
    <li>Mengubah pencocokan pekerja-tugas (bipartite matching) ke kapasitas 1.</li>
    <li>Contoh acuan: Empat pekerja dan empat tugas terhubung maksimal terpecahkan sebagai max flow = 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S→Pekerja(1)→Tugas(1)→T(1) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh aliran akhir otomatis bulat (0 atau 1) berkat sifat integralitas.</p>
  <ul>
    <li>Gunakan relasi S→Pekerja(1)→Tugas(1)→T(1) sesuai konteks masalah penugasan sebagai max flow.</li>
    <li>Jalankan langkah hitung: Seluruh aliran akhir otomatis bulat (0 atau 1) berkat sifat integralitas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Empat pekerja dan empat tugas terhubung maksimal terpecahkan sebagai max flow = 4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat pekerja dan empat tugas terhubung maksimal terpecahkan sebagai max flow = 4.</p>
  <ul>
    <li>Apakah hasil pencocokan dapat bernilai pecahan 0,5?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6D berfokus pada masalah penugasan sebagai max flow tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari max flow ke min-cost flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan biaya c_ij per unit aliran pada Bab 7.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi dari max flow ke min-cost flow: Max Flow (abaikan biaya) → Min-Cost Flow.</li>
    <li>Memperkenalkan biaya c_ij per unit aliran pada Bab 7.</li>
    <li>Contoh acuan: Setelah tahu kapasitas cukup, perusahaan ingin mengirim pada biaya total termurah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Max Flow (abaikan biaya) → Min-Cost Flow (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 6 dengan motivasi efisiensi biaya.</p>
  <ul>
    <li>Gunakan relasi Max Flow (abaikan biaya) → Min-Cost Flow sesuai konteks transisi dari max flow ke min-cost flow.</li>
    <li>Jalankan langkah hitung: Tutup Bab 6 dengan motivasi efisiensi biaya.</li>
    <li>Uji silang hasil numerik terhadap contoh: Setelah tahu kapasitas cukup, perusahaan ingin mengirim pada biaya total termurah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah tahu kapasitas cukup, perusahaan ingin mengirim pada biaya total termurah.</p>
  <ul>
    <li>Lanjut ke gagasan aliran biaya minimum di Bab 7.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6E berfokus pada transisi dari max flow ke min-cost flow tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Gagasan aliran biaya minimum</h2></summary>

<p><strong>Catatan:</strong> Formulasi Minimum Cost Flow Problem (MCFP) yang menggeneralisasi transportasi, penugasan, dan rute terpendek. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Fungsi tujuan minimasi total biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meminimalkan Σ c_ij · x_ij pada jaringan yang memenuhi pasokan dan kapasitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tujuan minimasi total biaya: min Z = Σ c_ij · x_ij.</li>
    <li>Meminimalkan Σ c_ij · x_ij pada jaringan yang memenuhi pasokan dan kapasitas.</li>
    <li>Contoh acuan: Aliran 10 unit (Rp4/unit) + 5 unit (Rp7/unit) menghasilkan total biaya Rp75.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>min Z = Σ c_ij · x_ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan volume aliran tiap ruas dengan biaya per unitnya lalu jumlahkan.</p>
  <ul>
    <li>Gunakan relasi min Z = Σ c_ij · x_ij sesuai konteks fungsi tujuan minimasi total biaya.</li>
    <li>Jalankan langkah hitung: Kalikan volume aliran tiap ruas dengan biaya per unitnya lalu jumlahkan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Aliran 10 unit (Rp4/unit) + 5 unit (Rp7/unit) menghasilkan total biaya Rp75.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Aliran 10 unit (Rp4/unit) + 5 unit (Rp7/unit) menghasilkan total biaya Rp75.</p>
  <ul>
    <li>Mengapa masalah transportasi merupakan kasus khusus MCFP?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7A berfokus pada fungsi tujuan minimasi total biaya tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Kendala pasokan, transit, dan permintaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis keseimbangan aliran untuk seluruh simpul b_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala pasokan, transit, dan permintaan: Σ x_out(i) - Σ x_in(i) = b_i.</li>
    <li>Menulis keseimbangan aliran untuk seluruh simpul b_i.</li>
    <li>Contoh acuan: Pabrik (+50), gudang transit (0), toko A (-30), toko B (-20) seimbang di jumlah 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ x_out(i) - Σ x_in(i) = b_i (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan Σ b_i = 0 agar masalah memiliki solusi layak.</p>
  <ul>
    <li>Gunakan relasi Σ x_out(i) - Σ x_in(i) = b_i sesuai konteks kendala pasokan, transit, dan permintaan.</li>
    <li>Jalankan langkah hitung: Pastikan Σ b_i = 0 agar masalah memiliki solusi layak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pabrik (+50), gudang transit (0), toko A (-30), toko B (-20) seimbang di jumlah 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik (+50), gudang transit (0), toko A (-30), toko B (-20) seimbang di jumlah 0.</p>
  <ul>
    <li>Bagaimana menangani bila total pasokan melebihi permintaan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7B berfokus pada kendala pasokan, transit, dan permintaan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Kendala kapasitas bawah dan atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan syarat kontrak pengiriman minimum l_ij jika berlaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala kapasitas bawah dan atas: l_ij ≤ x_ij ≤ u_ij.</li>
    <li>Memasukkan syarat kontrak pengiriman minimum l_ij jika berlaku.</li>
    <li>Contoh acuan: Ruas distribusi kontrak wajib dialiri minimal 5 dan maksimal 20 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>l_ij ≤ x_ij ≤ u_ij (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada masalah standar tanpa kontrak minimum, l_ij = 0.</p>
  <ul>
    <li>Gunakan relasi l_ij ≤ x_ij ≤ u_ij sesuai konteks kendala kapasitas bawah dan atas.</li>
    <li>Jalankan langkah hitung: Pada masalah standar tanpa kontrak minimum, l_ij = 0.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas distribusi kontrak wajib dialiri minimal 5 dan maksimal 20 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas distribusi kontrak wajib dialiri minimal 5 dan maksimal 20 unit.</p>
  <ul>
    <li>Sebutkan contoh situasi bisnis yang memiliki batas bawah l_ij &gt; 0.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7C berfokus pada kendala kapasitas bawah dan atas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Sifat integralitas otomatis solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan solusi optimal MCFP selalu bulat bila seluruh b_i dan u_ij bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat integralitas otomatis solusi: Unimodularitas matriks kendala jaringan.</li>
    <li>Memastikan solusi optimal MCFP selalu bulat bila seluruh b_i dan u_ij bulat.</li>
    <li>Contoh acuan: Sifat ini menghemat waktu komputasi secara dramatis dibanding integer programming.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unimodularitas matriks kendala jaringan (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak perlu kendala integer khusus saat menyelesaikan MCFP di Solver LP.</p>
  <ul>
    <li>Gunakan relasi Unimodularitas matriks kendala jaringan sesuai konteks sifat integralitas otomatis solusi.</li>
    <li>Jalankan langkah hitung: Tidak perlu kendala integer khusus saat menyelesaikan MCFP di Solver LP.</li>
    <li>Uji silang hasil numerik terhadap contoh: Sifat ini menghemat waktu komputasi secara dramatis dibanding integer programming.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sifat ini menghemat waktu komputasi secara dramatis dibanding integer programming.</p>
  <ul>
    <li>Berikan satu pengecualian yang merusak sifat bulat tersebut.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7D berfokus pada sifat integralitas otomatis solusi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan MCFP dengan masalah klasik lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan rute terpendek, transportasi, dan max flow sebagai kasus khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan MCFP dengan masalah klasik lain: SP (b=±1, u=∞) · Transp (2 lapis) · Max Flow.</li>
    <li>Menunjukkan rute terpendek, transportasi, dan max flow sebagai kasus khusus.</li>
    <li>Contoh acuan: Pemahaman ini menyederhanakan formulasi model logistik multi-tingkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SP (b=±1, u=∞) · Transp (2 lapis) · Max Flow (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu kerangka MCFP untuk memodelkan berbagai kasus industri.</p>
  <ul>
    <li>Gunakan relasi SP (b=±1, u=∞) · Transp (2 lapis) · Max Flow sesuai konteks hubungan mcfp dengan masalah klasik lain.</li>
    <li>Jalankan langkah hitung: Gunakan satu kerangka MCFP untuk memodelkan berbagai kasus industri.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pemahaman ini menyederhanakan formulasi model logistik multi-tingkat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemahaman ini menyederhanakan formulasi model logistik multi-tingkat.</p>
  <ul>
    <li>Lanjut ke penyelesaian aliran berbiaya minimum di Bab 8.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7E berfokus pada hubungan mcfp dengan masalah klasik lain tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Menyelesaikan aliran berbiaya minimum</h2></summary>

<p><strong>Catatan:</strong> Algoritma lintasan penambah termurah (successive shortest path) dan konsep biaya residual. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Biaya negatif pada ruas balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan biaya -c_ij saat aliran dibatalkan melalui ruas balik j→i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya negatif pada ruas balik: Maju: +c_ij ; Balik: -c_ij.</li>
    <li>Menetapkan biaya -c_ij saat aliran dibatalkan melalui ruas balik j→i.</li>
    <li>Contoh acuan: Jika ruas A→B berbiaya +8, ruas balik residual B→A berbiaya -8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maju: +c_ij ; Balik: -c_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Membatalkan aliran di ruas mahal mengembalikan uang sebesar c_ij.</p>
  <ul>
    <li>Gunakan relasi Maju: +c_ij ; Balik: -c_ij sesuai konteks biaya negatif pada ruas balik.</li>
    <li>Jalankan langkah hitung: Membatalkan aliran di ruas mahal mengembalikan uang sebesar c_ij.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika ruas A→B berbiaya +8, ruas balik residual B→A berbiaya -8.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ruas A→B berbiaya +8, ruas balik residual B→A berbiaya -8.</p>
  <ul>
    <li>Mengapa nilai -8 masuk akal secara akuntansi biaya?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8A berfokus pada biaya negatif pada ruas balik tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Langkah successive shortest path</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengirim aliran Δ bertahap pada jalur biaya termurah di jaringan residual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah successive shortest path: Ulangi: cari SP termurah → kirim Δ → update.</li>
    <li>Mengirim aliran Δ bertahap pada jalur biaya termurah di jaringan residual.</li>
    <li>Contoh acuan: Mengirim 10 unit: 6 lewat jalur Rp4 (penuh), lalu 4 lewat jalur Rp7 (total Rp52).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ulangi: cari SP termurah → kirim Δ → update (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berhenti setelah seluruh permintaan V terpenuhi.</p>
  <ul>
    <li>Gunakan relasi Ulangi: cari SP termurah → kirim Δ → update sesuai konteks langkah successive shortest path.</li>
    <li>Jalankan langkah hitung: Berhenti setelah seluruh permintaan V terpenuhi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mengirim 10 unit: 6 lewat jalur Rp4 (penuh), lalu 4 lewat jalur Rp7 (total Rp52).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengirim 10 unit: 6 lewat jalur Rp4 (penuh), lalu 4 lewat jalur Rp7 (total Rp52).</p>
  <ul>
    <li>Kapan algoritma memerlukan Bellman-Ford dibanding Dijkstra?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8B berfokus pada langkah successive shortest path tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi siklus berbiaya negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa keberadaan siklus negatif berarti total biaya masih bisa ditekan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi siklus berbiaya negatif: Total Σ c_ij sepanjang siklus &lt; 0.</li>
    <li>Memahami bahwa keberadaan siklus negatif berarti total biaya masih bisa ditekan.</li>
    <li>Contoh acuan: Jika mengirim 1 unit memutar menghemat Rp2, alirkan hingga satu ruas di siklus jenuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total Σ c_ij sepanjang siklus di bawah  0 (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dorong aliran sebesar bottleneck siklus untuk menurunkan total biaya Z.</p>
  <ul>
    <li>Gunakan relasi Total Σ c_ij sepanjang siklus &lt; 0 sesuai konteks deteksi siklus berbiaya negatif.</li>
    <li>Jalankan langkah hitung: Dorong aliran sebesar bottleneck siklus untuk menurunkan total biaya Z.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika mengirim 1 unit memutar menghemat Rp2, alirkan hingga satu ruas di siklus jenuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mengirim 1 unit memutar menghemat Rp2, alirkan hingga satu ruas di siklus jenuh.</p>
  <ul>
    <li>Buktikan solusi optimal bebas dari siklus negatif residual.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8C berfokus pada deteksi siklus berbiaya negatif tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung biaya total dan biaya rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi Z = Σ c_ij·x_ij serta membandingkannya terhadap anggaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya total dan biaya rata-rata: Biaya_rata = Z / Total_V.</li>
    <li>Mengevaluasi Z = Σ c_ij·x_ij serta membandingkannya terhadap anggaran.</li>
    <li>Contoh acuan: Pengiriman 10 unit berbiaya Rp52 memberi rata-rata Rp5,20/unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya_rata = Z / Total_V (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat perubahan biaya marginal tiap kali bergeser ke jalur cadangan.</p>
  <ul>
    <li>Gunakan relasi Biaya_rata = Z / Total_V sesuai konteks menghitung biaya total dan biaya rata-rata.</li>
    <li>Jalankan langkah hitung: Catat perubahan biaya marginal tiap kali bergeser ke jalur cadangan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pengiriman 10 unit berbiaya Rp52 memberi rata-rata Rp5,20/unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengiriman 10 unit berbiaya Rp52 memberi rata-rata Rp5,20/unit.</p>
  <ul>
    <li>Hitung biaya rata-rata bila permintaan naik menjadi 12 unit.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8D berfokus pada menghitung biaya total dan biaya rata-rata tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Validasi hasil Solver / manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kembali kelayakan kapasitas, kekekalan, dan tidak adanya siklus negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi hasil Solver / manual: Tiga cek: Layak · Bulat · Bebas siklus negatif.</li>
    <li>Memeriksa kembali kelayakan kapasitas, kekekalan, dan tidak adanya siklus negatif.</li>
    <li>Contoh acuan: Hasil tervalidasi siap dipakai sebagai jadwal distribusi perusahaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga cek: Layak · Bulat · Bebas siklus negatif (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke jaringan bertingkat pada Bab 9.</p>
  <ul>
    <li>Gunakan relasi Tiga cek: Layak · Bulat · Bebas siklus negatif sesuai konteks validasi hasil solver / manual.</li>
    <li>Jalankan langkah hitung: Lanjut ke jaringan bertingkat pada Bab 9.</li>
    <li>Uji silang hasil numerik terhadap contoh: Hasil tervalidasi siap dipakai sebagai jadwal distribusi perusahaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil tervalidasi siap dipakai sebagai jadwal distribusi perusahaan.</p>
  <ul>
    <li>Lanjut ke aliran pada jaringan bertingkat di Bab 9.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8E berfokus pada validasi hasil solver / manual tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aliran pada jaringan bertingkat</h2></summary>

<p><strong>Catatan:</strong> Struktur rantai pasok berlapis (pabrik → gudang → ritel) dan penanganan transshipment. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Anatomi tiga lapis rantai pasok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan aliran dari produsen, pusat distribusi (DC), hingga toko ritel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi tiga lapis rantai pasok: Pabrik (+b) → DC (0) → Ritel (-d).</li>
    <li>Memodelkan aliran dari produsen, pusat distribusi (DC), hingga toko ritel.</li>
    <li>Contoh acuan: Dua pabrik, dua DC, dan tiga toko membentuk jaringan bertingkat 7 simpul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pabrik (+b) → DC (0) → Ritel (-d) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Izinkan barang berpindah lewat DC agar memperoleh tarif angkut konsolidasi.</p>
  <ul>
    <li>Gunakan relasi Pabrik (+b) → DC (0) → Ritel (-d) sesuai konteks anatomi tiga lapis rantai pasok.</li>
    <li>Jalankan langkah hitung: Izinkan barang berpindah lewat DC agar memperoleh tarif angkut konsolidasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua pabrik, dua DC, dan tiga toko membentuk jaringan bertingkat 7 simpul.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pabrik, dua DC, dan tiga toko membentuk jaringan bertingkat 7 simpul.</p>
  <ul>
    <li>Kapan pengiriman langsung pabrik→toko tetap perlu dicantumkan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9A berfokus pada anatomi tiga lapis rantai pasok tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menambahkan kapasitas simpan DC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teknik node splitting untuk membatasi daya tampung gudang transit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan kapasitas simpan DC: Pecah DC menjadi DC_in → DC_out (u = cap).</li>
    <li>Menerapkan teknik node splitting untuk membatasi daya tampung gudang transit.</li>
    <li>Contoh acuan: Gudang DC berdaya tampung 40 unit dipecah menjadi dua simpul dengan u=40.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pecah DC menjadi DC_in → DC_out (u = cap) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang biaya bongkar-muat per unit pada busur dalam DC.</p>
  <ul>
    <li>Gunakan relasi Pecah DC menjadi DC_in → DC_out (u = cap) sesuai konteks menambahkan kapasitas simpan dc.</li>
    <li>Jalankan langkah hitung: Pasang biaya bongkar-muat per unit pada busur dalam DC.</li>
    <li>Uji silang hasil numerik terhadap contoh: Gudang DC berdaya tampung 40 unit dipecah menjadi dua simpul dengan u=40.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gudang DC berdaya tampung 40 unit dipecah menjadi dua simpul dengan u=40.</p>
  <ul>
    <li>Mengapa node splitting menjaga format MCFP tetap baku?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9B berfokus pada menambahkan kapasitas simpan dc tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur penalti kekurangan pasokan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan stok kurang (shortage) menggunakan ruas semu berbiaya penalti tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengatur penalti kekurangan pasokan: Dummy S → Toko (c = penalti).</li>
    <li>Memodelkan stok kurang (shortage) menggunakan ruas semu berbiaya penalti tinggi.</li>
    <li>Contoh acuan: Penalti kehilangan penjualan Rp100/unit memaksa model melayani toko prioritas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dummy S → Toko (c = penalti) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Izinkan model memilih menunda pengiriman mahal bila melampaui nilai barang.</p>
  <ul>
    <li>Gunakan relasi Dummy S → Toko (c = penalti) sesuai konteks mengatur penalti kekurangan pasokan.</li>
    <li>Jalankan langkah hitung: Izinkan model memilih menunda pengiriman mahal bila melampaui nilai barang.</li>
    <li>Uji silang hasil numerik terhadap contoh: Penalti kehilangan penjualan Rp100/unit memaksa model melayani toko prioritas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penalti kehilangan penjualan Rp100/unit memaksa model melayani toko prioritas.</p>
  <ul>
    <li>Tentukan nilai penalti agar seluruh pesanan selalu diusahakan penuh.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9C berfokus pada mengatur penalti kekurangan pasokan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan satu tahap vs dua tahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keuntungan biaya konsolidasi muatan di gudang pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan satu tahap vs dua tahap: Bandingkan Z_langsung vs Z_bertingkat.</li>
    <li>Membuktikan keuntungan biaya konsolidasi muatan di gudang pusat.</li>
    <li>Contoh acuan: Konsolidasi truk besar pabrik→DC sering memangkas biaya total 10%–18%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan Z_langsung vs Z_bertingkat (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penghematan total meski ada tambahan biaya bongkar-muat DC.</p>
  <ul>
    <li>Gunakan relasi Bandingkan Z_langsung vs Z_bertingkat sesuai konteks perbandingan satu tahap vs dua tahap.</li>
    <li>Jalankan langkah hitung: Hitung penghematan total meski ada tambahan biaya bongkar-muat DC.</li>
    <li>Uji silang hasil numerik terhadap contoh: Konsolidasi truk besar pabrik→DC sering memangkas biaya total 10%–18%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsolidasi truk besar pabrik→DC sering memangkas biaya total 10%–18%.</p>
  <ul>
    <li>Berapa biaya bongkar-muat maksimum agar DC masih menguntungkan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9D berfokus pada perbandingan satu tahap vs dua tahap tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan struktur bertingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merapikan tabel aliran untuk tiap lapisan jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan struktur bertingkat: Cek Σ keluar pabrik = Σ lewat DC = Σ masuk toko.</li>
    <li>Merapikan tabel aliran untuk tiap lapisan jaringan.</li>
    <li>Contoh acuan: Konsistensi antar-lapisan menjamin tidak ada kesalahan catat transit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek Σ keluar pabrik = Σ lewat DC = Σ masuk toko (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke penyusunan tabel aliran per ruas di Bab 10.</p>
  <ul>
    <li>Gunakan relasi Cek Σ keluar pabrik = Σ lewat DC = Σ masuk toko sesuai konteks ringkasan struktur bertingkat.</li>
    <li>Jalankan langkah hitung: Lanjut ke penyusunan tabel aliran per ruas di Bab 10.</li>
    <li>Uji silang hasil numerik terhadap contoh: Konsistensi antar-lapisan menjamin tidak ada kesalahan catat transit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsistensi antar-lapisan menjamin tidak ada kesalahan catat transit.</p>
  <ul>
    <li>Lanjut ke tabel aliran per ruas di Bab 10.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9E berfokus pada ringkasan struktur bertingkat tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel aliran per ruas</h2></summary>

<p><strong>Catatan:</strong> Template tabel audit profesional untuk mencatat kapasitas, aliran, residual, utilisasi, dan biaya tiap ruas. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Anatomi kolom tabel aliran lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur kolom Asal, Tujuan, u_ij, f_ij, r_ij, c_ij, dan f_ij×c_ij.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi kolom tabel aliran lengkap: r_ij = u_ij - f_ij ; Biaya = f_ij · c_ij.</li>
    <li>Mengatur kolom Asal, Tujuan, u_ij, f_ij, r_ij, c_ij, dan f_ij×c_ij.</li>
    <li>Contoh acuan: Ruas S→A: u=10, f=8, r=2, c=4, biaya=32.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_ij = u_ij - f_ij ; Biaya = f_ij · c_ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu baris per ruas aktif di graf.</p>
  <ul>
    <li>Gunakan relasi r_ij = u_ij - f_ij ; Biaya = f_ij · c_ij sesuai konteks anatomi kolom tabel aliran lengkap.</li>
    <li>Jalankan langkah hitung: Gunakan satu baris per ruas aktif di graf.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas S→A: u=10, f=8, r=2, c=4, biaya=32.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas S→A: u=10, f=8, r=2, c=4, biaya=32.</p>
  <ul>
    <li>Tambahkan kolom Utilisasi = f_ij / u_ij × 100%.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10A berfokus pada anatomi kolom tabel aliran lengkap tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Baris penjumlahan dan audit total biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan kolom biaya untuk memperoleh Z akhir dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris penjumlahan dan audit total biaya: Z = SUM(f_ij · c_ij).</li>
    <li>Menjumlahkan kolom biaya untuk memperoleh Z akhir dengan cepat.</li>
    <li>Contoh acuan: Total biaya 5 baris aliran (32+20+18+12+10) tepat menghasilkan Z = 92.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = SUM(f_ij · c_ij) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan jumlah keluar S terhadap jumlah masuk T di kaki tabel.</p>
  <ul>
    <li>Gunakan relasi Z = SUM(f_ij · c_ij) sesuai konteks baris penjumlahan dan audit total biaya.</li>
    <li>Jalankan langkah hitung: Cocokkan jumlah keluar S terhadap jumlah masuk T di kaki tabel.</li>
    <li>Uji silang hasil numerik terhadap contoh: Total biaya 5 baris aliran (32+20+18+12+10) tepat menghasilkan Z = 92.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total biaya 5 baris aliran (32+20+18+12+10) tepat menghasilkan Z = 92.</p>
  <ul>
    <li>Periksa ulang baris dengan utilisasi tepat 100%.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10B berfokus pada baris penjumlahan dan audit total biaya tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali ruas jenuh dan ruas menganggur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan ruas dengan r_ij = 0 (penuh) vs r_ij besar (longgar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali ruas jenuh dan ruas menganggur: Jenuh: f/u = 100%; Longgar: f/u &lt; 50%.</li>
    <li>Mengelompokkan ruas dengan r_ij = 0 (penuh) vs r_ij besar (longgar).</li>
    <li>Contoh acuan: Ruas S→B (100%) dan A→T (100%) langsung menjadi kandidat kuat evaluasi kapasitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jenuh: f/u = 100%; Longgar: f/u di bawah  50% (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar ruas jenuh untuk menyaring kandidat min-cut.</p>
  <ul>
    <li>Gunakan relasi Jenuh: f/u = 100%; Longgar: f/u &lt; 50% sesuai konteks mengenali ruas jenuh dan ruas menganggur.</li>
    <li>Jalankan langkah hitung: Gunakan daftar ruas jenuh untuk menyaring kandidat min-cut.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas S→B (100%) dan A→T (100%) langsung menjadi kandidat kuat evaluasi kapasitas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas S→B (100%) dan A→T (100%) langsung menjadi kandidat kuat evaluasi kapasitas.</p>
  <ul>
    <li>Apakah ruas menganggur dapat dialihkan anggarannya?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10C berfokus pada mengenali ruas jenuh dan ruas menganggur tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Tabel audit keseimbangan per simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat tabel ringkas kedua berisi Σ_in, Σ_out, dan (Σ_out - Σ_in) = b_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel audit keseimbangan per simpul: Cocokkan terhadap pasokan/permintaan awal.</li>
    <li>Membuat tabel ringkas kedua berisi Σ_in, Σ_out, dan (Σ_out - Σ_in) = b_i.</li>
    <li>Contoh acuan: Tabel 4 simpul mengonfirmasi S(+15), A(0), B(0), T(-15).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cocokkan terhadap pasokan/permintaan awal (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh simpul transit menghasilkan tepat 0.</p>
  <ul>
    <li>Gunakan relasi Cocokkan terhadap pasokan/permintaan awal sesuai konteks tabel audit keseimbangan per simpul.</li>
    <li>Jalankan langkah hitung: Pastikan seluruh simpul transit menghasilkan tepat 0.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tabel 4 simpul mengonfirmasi S(+15), A(0), B(0), T(-15).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel 4 simpul mengonfirmasi S(+15), A(0), B(0), T(-15).</p>
  <ul>
    <li>Tutup Bab 10 sebelum audit kesalahan umum Bab 11.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10D berfokus pada tabel audit keseimbangan per simpul tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Standarisasi pelaporan operasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan tabel aliran bersama diagram visual dan sertifikat cut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standarisasi pelaporan operasional: Diagram + Tabel Ruas + Tabel Simpul.</li>
    <li>Menyajikan tabel aliran bersama diagram visual dan sertifikat cut.</li>
    <li>Contoh acuan: Lanjut ke enam kesalahan umum aliran di Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram + Tabel Ruas + Tabel Simpul (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan manajer non-teknis mudah membaca hasil.</p>
  <ul>
    <li>Gunakan relasi Diagram + Tabel Ruas + Tabel Simpul sesuai konteks standarisasi pelaporan operasional.</li>
    <li>Jalankan langkah hitung: Pastikan manajer non-teknis mudah membaca hasil.</li>
    <li>Uji silang hasil numerik terhadap contoh: Lanjut ke enam kesalahan umum aliran di Bab 11.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjut ke enam kesalahan umum aliran di Bab 11.</p>
  <ul>
    <li>Lanjut ke kesalahan umum aliran di Bab 11.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10E berfokus pada standarisasi pelaporan operasional tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum aliran</h2></summary>

<p><strong>Catatan:</strong> Enam kekeliruan paling sering muncul dalam max flow, ruas balik, potongan minimum, dan biaya minimum. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Lupa menambahkan ruas balik di graf residual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahaya berhenti pada nilai aliran suboptimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa menambahkan ruas balik di graf residual: Wajib sertakan r(j,i) = f_ij.</li>
    <li>Menunjukkan bahaya berhenti pada nilai aliran suboptimal.</li>
    <li>Contoh acuan: Tanpa ruas balik, graf berlian sering macet di aliran 10 padahal optimum 20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib sertakan r(j,i) = f_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selalu graf residual lengkap di tiap iterasi.</p>
  <ul>
    <li>Gunakan relasi Wajib sertakan r(j,i) = f_ij sesuai konteks lupa menambahkan ruas balik di graf residual.</li>
    <li>Jalankan langkah hitung: Gunakan selalu graf residual lengkap di tiap iterasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tanpa ruas balik, graf berlian sering macet di aliran 10 padahal optimum 20.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa ruas balik, graf berlian sering macet di aliran 10 padahal optimum 20.</p>
  <ul>
    <li>Tunjukkan satu iterasi koreksi melalui ruas balik.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11A berfokus pada lupa menambahkan ruas balik di graf residual tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ruas B→A dalam kapasitas cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi salah jumlah pada penyeberangan potongan berlawanan arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ruas B→A dalam kapasitas cut: Hanya jumlahkan u_ij dari A ke B.</li>
    <li>Mengoreksi salah jumlah pada penyeberangan potongan berlawanan arah.</li>
    <li>Contoh acuan: Salah menjumlahkan panah balik membuat kapasitas cut tampak terlalu besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya jumlahkan u_ij dari A ke B (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Abaikan kapasitas panah yang kembali dari B ke A.</p>
  <ul>
    <li>Gunakan relasi Hanya jumlahkan u_ij dari A ke B sesuai konteks menghitung ruas b→a dalam kapasitas cut.</li>
    <li>Jalankan langkah hitung: Abaikan kapasitas panah yang kembali dari B ke A.</li>
    <li>Uji silang hasil numerik terhadap contoh: Salah menjumlahkan panah balik membuat kapasitas cut tampak terlalu besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah menjumlahkan panah balik membuat kapasitas cut tampak terlalu besar.</p>
  <ul>
    <li>Uji ulang perhitungan cut pada contoh Bab 4B.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11B berfokus pada menghitung ruas b→a dalam kapasitas cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengira aliran lewat ruas berarti biaya nol saat dibatalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengabaikan tanda minus (-c_ij) pada ruas balik MCFP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengira aliran lewat ruas berarti biaya nol saat dibatalkan: Biaya balik = -c_ij.</li>
    <li>Mengabaikan tanda minus (-c_ij) pada ruas balik MCFP.</li>
    <li>Contoh acuan: Melupakan tanda negatif menggandakan biaya alih-alih mengembalikannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya balik = -c_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda negatif saat melacak pembatalan rute mahal.</p>
  <ul>
    <li>Gunakan relasi Biaya balik = -c_ij sesuai konteks mengira aliran lewat ruas berarti biaya nol saat dibatalkan.</li>
    <li>Jalankan langkah hitung: Gunakan tanda negatif saat melacak pembatalan rute mahal.</li>
    <li>Uji silang hasil numerik terhadap contoh: Melupakan tanda negatif menggandakan biaya alih-alih mengembalikannya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melupakan tanda negatif menggandakan biaya alih-alih mengembalikannya.</p>
  <ul>
    <li>Jelaskan efek ini pada uji siklus negatif.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11C berfokus pada mengira aliran lewat ruas berarti biaya nol saat dibatalkan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Berhenti saat masih ada augmenting path</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengakhiri pencarian lebih awal sebelum nilai v(f) menyamai min-cut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berhenti saat masih ada augmenting path: Uji silang dengan teorema Max-Flow Min-Cut.</li>
    <li>Mengakhiri pencarian lebih awal sebelum nilai v(f) menyamai min-cut.</li>
    <li>Contoh acuan: Jika masih ada sisa jalur memutar lewat ruas balik, aliran belum maksimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang dengan teorema Max-Flow Min-Cut (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada jalur S→T tersisa di graf residual.</p>
  <ul>
    <li>Gunakan relasi Uji silang dengan teorema Max-Flow Min-Cut sesuai konteks berhenti saat masih ada augmenting path.</li>
    <li>Jalankan langkah hitung: Pastikan tidak ada jalur S→T tersisa di graf residual.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika masih ada sisa jalur memutar lewat ruas balik, aliran belum maksimal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika masih ada sisa jalur memutar lewat ruas balik, aliran belum maksimal.</p>
  <ul>
    <li>Bagaimana DFS/BFS otomatis mencegah kesalahan ini?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11D berfokus pada berhenti saat masih ada augmenting path tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Total pasokan tidak sama dengan permintaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengabaikan syarat keseimbangan global Σ b_i = 0 pada MCFP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total pasokan tidak sama dengan permintaan: Tambah simpul dummy bila Σb ≠ 0.</li>
    <li>Mengabaikan syarat keseimbangan global Σ b_i = 0 pada MCFP.</li>
    <li>Contoh acuan: Pasokan 100 dan permintaan 85 tanpa dummy membuat model tidak layak (infeasible).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambah simpul dummy bila Σb ≠ 0 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jumlah pasokan dan permintaan sebelum masuk ke Solver.</p>
  <ul>
    <li>Gunakan relasi Tambah simpul dummy bila Σb ≠ 0 sesuai konteks total pasokan tidak sama dengan permintaan.</li>
    <li>Jalankan langkah hitung: Periksa jumlah pasokan dan permintaan sebelum masuk ke Solver.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pasokan 100 dan permintaan 85 tanpa dummy membuat model tidak layak (infeasible).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasokan 100 dan permintaan 85 tanpa dummy membuat model tidak layak (infeasible).</p>
  <ul>
    <li>Jelaskan peran biaya 0 pada ruas menuju simpul dummy.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11E berfokus pada total pasokan tidak sama dengan permintaan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>F. Melampaui kapasitas bawah atau atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tidak mengecek batas 0 ≤ f_ij ≤ u_ij setelah pembaruan Δ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melampaui kapasitas bawah atau atas: Hitung Δ = min seluruh r_ij di jalur.</li>
    <li>Tidak mengecek batas 0 ≤ f_ij ≤ u_ij setelah pembaruan Δ.</li>
    <li>Contoh acuan: Mengambil angka rata-rata ruas membuat ruas tersempit meluap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung Δ = min seluruh r_ij di jalur (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pilih nilai terkecil sepanjang lintasan penambah.</p>
  <ul>
    <li>Gunakan relasi Hitung Δ = min seluruh r_ij di jalur sesuai konteks melampaui kapasitas bawah atau atas.</li>
    <li>Jalankan langkah hitung: Selalu pilih nilai terkecil sepanjang lintasan penambah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mengambil angka rata-rata ruas membuat ruas tersempit meluap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengambil angka rata-rata ruas membuat ruas tersempit meluap.</p>
  <ul>
    <li>Lanjut ke latihan aliran maksimum di Bab 12.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11F berfokus pada melampaui kapasitas bawah atau atas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11F terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan aliran maksimum</h2></summary>

<p><strong>Catatan:</strong> Latihan iterasi Ford-Fulkerson lengkap dengan graf residual, ruas balik, dan sertifikat min-cut. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Iterasi graf 4 simpul (berlian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan S→A(10), S→B(10), A→B(1), A→T(10), B→T(10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi graf 4 simpul (berlian): Iterasi 1: S→A→T(10); Iterasi 2: S→B→T(10).</li>
    <li>Mengerjakan S→A(10), S→B(10), A→B(1), A→T(10), B→T(10).</li>
    <li>Contoh acuan: Menggunakan ruas A→B pada iterasi 1 memaksa iterasi tambahan lewat ruas balik B→A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi 1: S→A→T(10); Iterasi 2: S→B→T(10) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bahwa nilai max flow adalah 20.</p>
  <ul>
    <li>Gunakan relasi Iterasi 1: S→A→T(10); Iterasi 2: S→B→T(10) sesuai konteks iterasi graf 4 simpul (berlian).</li>
    <li>Jalankan langkah hitung: Amati bahwa nilai max flow adalah 20.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menggunakan ruas A→B pada iterasi 1 memaksa iterasi tambahan lewat ruas balik B→A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan ruas A→B pada iterasi 1 memaksa iterasi tambahan lewat ruas balik B→A.</p>
  <ul>
    <li>Buktikan kedua strategi akhirnya sama-sama mencapai 20.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12A berfokus pada iterasi graf 4 simpul (berlian) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun graf residual akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar sisa kapasitas sesudah aliran maksimum tercapai di 12A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun graf residual akhir: S→A(0), S→B(0), A→T(0), B→T(0).</li>
    <li>Menggambar sisa kapasitas sesudah aliran maksimum tercapai di 12A.</li>
    <li>Contoh acuan: Karena tidak ada jalan keluar dari S di G_f, algoritma selesai optimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S→A(0), S→B(0), A→T(0), B→T(0) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan himpunan simpul terjangkau dari S hanya {S}.</p>
  <ul>
    <li>Gunakan relasi S→A(0), S→B(0), A→T(0), B→T(0) sesuai konteks menyusun graf residual akhir.</li>
    <li>Jalankan langkah hitung: Tunjukkan himpunan simpul terjangkau dari S hanya {S}.</li>
    <li>Uji silang hasil numerik terhadap contoh: Karena tidak ada jalan keluar dari S di G_f, algoritma selesai optimal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena tidak ada jalan keluar dari S di G_f, algoritma selesai optimal.</p>
  <ul>
    <li>Tentukan himpunan A dan B untuk potongan minimum.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12B berfokus pada menyusun graf residual akhir tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung dan memvalidasi min-cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan kapasitas seluruh ruas dari A={S} ke B={A,B,T}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung dan memvalidasi min-cut: c(A,B) = u(S,A) + u(S,B) = 10 + 10.</li>
    <li>Menjumlahkan kapasitas seluruh ruas dari A={S} ke B={A,B,T}.</li>
    <li>Contoh acuan: Kesetaraan v(f) = c(A,B) = 20 mengesahkan optimalitas penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c(A,B) = u(S,A) + u(S,B) = 10 + 10 (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan terhadap nilai aliran akhir v(f)=20.</p>
  <ul>
    <li>Gunakan relasi c(A,B) = u(S,A) + u(S,B) = 10 + 10 sesuai konteks menghitung dan memvalidasi min-cut.</li>
    <li>Jalankan langkah hitung: Cocokkan terhadap nilai aliran akhir v(f)=20.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kesetaraan v(f) = c(A,B) = 20 mengesahkan optimalitas penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesetaraan v(f) = c(A,B) = 20 mengesahkan optimalitas penuh.</p>
  <ul>
    <li>Cari apakah ada min-cut lain yang juga bernilai 20.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12C berfokus pada menghitung dan memvalidasi min-cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Latihan menaikkan kapasitas satu ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji dampak menaikkan S→A dari 10 ke 15 tanpa mengubah ruas lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan menaikkan kapasitas satu ruas: Cek min-cut baru.</li>
    <li>Menguji dampak menaikkan S→A dari 10 ke 15 tanpa mengubah ruas lain.</li>
    <li>Contoh acuan: Aliran naik dari 20 ke 25 bila ruas A→T ikut diperlebar ke 15.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek min-cut baru (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah max flow naik ke 25 atau tertahan di tempat lain.</p>
  <ul>
    <li>Gunakan relasi Cek min-cut baru sesuai konteks latihan menaikkan kapasitas satu ruas.</li>
    <li>Jalankan langkah hitung: Tentukan apakah max flow naik ke 25 atau tertahan di tempat lain.</li>
    <li>Uji silang hasil numerik terhadap contoh: Aliran naik dari 20 ke 25 bila ruas A→T ikut diperlebar ke 15.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Aliran naik dari 20 ke 25 bila ruas A→T ikut diperlebar ke 15.</p>
  <ul>
    <li>Jelaskan sebab tertahan bila A→T tetap 10.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12D berfokus pada latihan menaikkan kapasitas satu ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 12</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kekekalan simpul dan batas kapasitas di setiap ruas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 12: Semua A→B tidak melebihi u_ij.</li>
    <li>Memverifikasi kekekalan simpul dan batas kapasitas di setiap ruas.</li>
    <li>Contoh acuan: Seluruh iterasi dan sertifikat cut Bab 12 terverifikasi penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua A→B tidak melebihi u_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 12 sebelum latihan biaya minimum di Bab 13.</p>
  <ul>
    <li>Gunakan relasi Semua A→B tidak melebihi u_ij sesuai konteks audit kunci bab 12.</li>
    <li>Jalankan langkah hitung: Tutup Bab 12 sebelum latihan biaya minimum di Bab 13.</li>
    <li>Uji silang hasil numerik terhadap contoh: Seluruh iterasi dan sertifikat cut Bab 12 terverifikasi penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh iterasi dan sertifikat cut Bab 12 terverifikasi penuh.</p>
  <ul>
    <li>Lanjut ke latihan biaya minimum di Bab 13.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12E berfokus pada audit kunci bab 12 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan biaya minimum</h2></summary>

<p><strong>Catatan:</strong> Latihan successive shortest path dan perbandingan biaya antaralokasi aliran. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Pengiriman 10 unit pada dua jalur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jalur 1 (u=6, c=4) dan Jalur 2 (u=8, c=7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengiriman 10 unit pada dua jalur: Isi Jalur 1 penuh (6), sisa 4 di Jalur 2.</li>
    <li>Jalur 1 (u=6, c=4) dan Jalur 2 (u=8, c=7).</li>
    <li>Contoh acuan: Hasil optimal: Z = 24 + 28 = 52 (rata-rata 5,20/unit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isi Jalur 1 penuh (6), sisa 4 di Jalur 2 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total biaya Z = 6×4 + 4×7.</p>
  <ul>
    <li>Gunakan relasi Isi Jalur 1 penuh (6), sisa 4 di Jalur 2 sesuai konteks pengiriman 10 unit pada dua jalur.</li>
    <li>Jalankan langkah hitung: Hitung total biaya Z = 6×4 + 4×7.</li>
    <li>Uji silang hasil numerik terhadap contoh: Hasil optimal: Z = 24 + 28 = 52 (rata-rata 5,20/unit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil optimal: Z = 24 + 28 = 52 (rata-rata 5,20/unit).</p>
  <ul>
    <li>Hitung biaya suboptimal bila dibalik (8 lewat Jalur 2 + 2 lewat Jalur 1).</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13A berfokus pada pengiriman 10 unit pada dua jalur tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menambah permintaan menjadi 14 unit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalirkan seluruh kapasitas tersedia 6 + 8 = 14 unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah permintaan menjadi 14 unit: Z = 6×4 + 8×7 = 80.</li>
    <li>Mengalirkan seluruh kapasitas tersedia 6 + 8 = 14 unit.</li>
    <li>Contoh acuan: Biaya rata-rata naik dari 5,20 menjadi 5,71/unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = 6×4 + 8×7 = 80 (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati lonjakan biaya rata-rata akibat porsi jalur mahal membesar.</p>
  <ul>
    <li>Gunakan relasi Z = 6×4 + 8×7 = 80 sesuai konteks menambah permintaan menjadi 14 unit.</li>
    <li>Jalankan langkah hitung: Amati lonjakan biaya rata-rata akibat porsi jalur mahal membesar.</li>
    <li>Uji silang hasil numerik terhadap contoh: Biaya rata-rata naik dari 5,20 menjadi 5,71/unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya rata-rata naik dari 5,20 menjadi 5,71/unit.</p>
  <ul>
    <li>Mengapa biaya marginal 4 unit tambahan tepat sebesar 7/unit?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13B berfokus pada menambah permintaan menjadi 14 unit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Uji jaringan bertingkat lewat transit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pengiriman dari S(+8) via A/B ke T(-8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji jaringan bertingkat lewat transit: Pilih lintasan termurah di G_f tiap langkah.</li>
    <li>Menyelesaikan pengiriman dari S(+8) via A/B ke T(-8).</li>
    <li>Contoh acuan: Jalur termurah S→A→T terisi penuh dulu sebelum sisa beralih ke S→B→T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih lintasan termurah di G_f tiap langkah (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekekalan aliran di simpul transit A dan B.</p>
  <ul>
    <li>Gunakan relasi Pilih lintasan termurah di G_f tiap langkah sesuai konteks uji jaringan bertingkat lewat transit.</li>
    <li>Jalankan langkah hitung: Periksa kekekalan aliran di simpul transit A dan B.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalur termurah S→A→T terisi penuh dulu sebelum sisa beralih ke S→B→T.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur termurah S→A→T terisi penuh dulu sebelum sisa beralih ke S→B→T.</p>
  <ul>
    <li>Periksa ada tidaknya siklus negatif pada solusi akhir.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13C berfokus pada uji jaringan bertingkat lewat transit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung dampak diskon biaya ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan biaya Jalur 2 dari 7 menjadi 5 pada soal 13A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung dampak diskon biaya ruas: Z_baru = 6×4 + 4×5.</li>
    <li>Menurunkan biaya Jalur 2 dari 7 menjadi 5 pada soal 13A.</li>
    <li>Contoh acuan: Total biaya turun dari 52 menjadi 44 (hemat 8 satuan biaya).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_baru = 6×4 + 4×5 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur penghematan total Z_lama - Z_baru.</p>
  <ul>
    <li>Gunakan relasi Z_baru = 6×4 + 4×5 sesuai konteks menghitung dampak diskon biaya ruas.</li>
    <li>Jalankan langkah hitung: Ukur penghematan total Z_lama - Z_baru.</li>
    <li>Uji silang hasil numerik terhadap contoh: Total biaya turun dari 52 menjadi 44 (hemat 8 satuan biaya).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total biaya turun dari 52 menjadi 44 (hemat 8 satuan biaya).</p>
  <ul>
    <li>Kapan aliran di Jalur 1 perlu dipindahkan seluruhnya ke Jalur 2?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13D berfokus pada menghitung dampak diskon biaya ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum verifikasi seluruh solusi latihan biaya minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 13: Layak · Σb_i = 0 · Bebas siklus negatif.</li>
    <li>Merangkum verifikasi seluruh solusi latihan biaya minimum.</li>
    <li>Contoh acuan: Semua angka biaya Bab 13 lolos pemeriksaan ganda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Layak · Σb_i = 0 · Bebas siklus negatif (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 13 sebelum soal cerita pipa air di Bab 14.</p>
  <ul>
    <li>Gunakan relasi Layak · Σb_i = 0 · Bebas siklus negatif sesuai konteks audit kunci bab 13.</li>
    <li>Jalankan langkah hitung: Tutup Bab 13 sebelum soal cerita pipa air di Bab 14.</li>
    <li>Uji silang hasil numerik terhadap contoh: Semua angka biaya Bab 13 lolos pemeriksaan ganda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua angka biaya Bab 13 lolos pemeriksaan ganda.</p>
  <ul>
    <li>Lanjut ke soal cerita jaringan pipa air di Bab 14.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13E berfokus pada audit kunci bab 13 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita jaringan pipa air</h2></summary>

<p><strong>Catatan:</strong> Aplikasi nyata aliran maksimum dan potongan minimum pada sistem distribusi air bersih kota. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Memodelkan debit instalasi pengolahan ke kota</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapasitas setiap pipa dalam satuan liter/detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memodelkan debit instalasi pengolahan ke kota: u_ij dalam L/detik.</li>
    <li>Menentukan kapasitas setiap pipa dalam satuan liter/detik.</li>
    <li>Contoh acuan: Debit maksimum instalasi ke pusat kota tepat dibatasi oleh dua pipa utama min-cut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u_ij dalam L/detik (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua sambungan percabangan sebagai simpul transit.</p>
  <ul>
    <li>Gunakan relasi u_ij dalam L/detik sesuai konteks memodelkan debit instalasi pengolahan ke kota.</li>
    <li>Jalankan langkah hitung: Tandai semua sambungan percabangan sebagai simpul transit.</li>
    <li>Uji silang hasil numerik terhadap contoh: Debit maksimum instalasi ke pusat kota tepat dibatasi oleh dua pipa utama min-cut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Debit maksimum instalasi ke pusat kota tepat dibatasi oleh dua pipa utama min-cut.</p>
  <ul>
    <li>Berapa debit puncak yang dapat dilayani pada jam mandi pagi?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14A berfokus pada memodelkan debit instalasi pengolahan ke kota tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi pipa pecah untuk perawatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus satu ruas pipa dari jaringan dan menghitung ulang max flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi pipa pecah untuk perawatan: Set u_rusak = 0 → hitung max flow.</li>
    <li>Menghapus satu ruas pipa dari jaringan dan menghitung ulang max flow.</li>
    <li>Contoh acuan: Pecahnya pipa sekunder menurunkan debit total dari 120 menjadi 95 L/detik (-20,8%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Set u_rusak = 0 → hitung max flow (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur persentase penurunan suplai air ke wilayah terdampak.</p>
  <ul>
    <li>Gunakan relasi Set u_rusak = 0 → hitung max flow sesuai konteks simulasi pipa pecah untuk perawatan.</li>
    <li>Jalankan langkah hitung: Ukur persentase penurunan suplai air ke wilayah terdampak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pecahnya pipa sekunder menurunkan debit total dari 120 menjadi 95 L/detik (-20,8%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pecahnya pipa sekunder menurunkan debit total dari 120 menjadi 95 L/detik (-20,8%).</p>
  <ul>
    <li>Apakah kota memerlukan tangki penampung cadangan untuk menutup celah 25 L/detik?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14B berfokus pada simulasi pipa pecah untuk perawatan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Prioritas penggantian pipa berdiameter kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan lokasi min-cut untuk menyusun anggaran belanja modal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas penggantian pipa berdiameter kecil: Ganti pipa yang berada tepat di min-cut.</li>
    <li>Menggunakan lokasi min-cut untuk menyusun anggaran belanja modal.</li>
    <li>Contoh acuan: Mengganti 1 pipa min-cut mengangkat kapasitas total 20 L/detik dibanding 0 di pipa lain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ganti pipa yang berada tepat di min-cut (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari membuang biaya mengganti pipa yang saat ini belum terpakai penuh.</p>
  <ul>
    <li>Gunakan relasi Ganti pipa yang berada tepat di min-cut sesuai konteks prioritas penggantian pipa berdiameter kecil.</li>
    <li>Jalankan langkah hitung: Hindari membuang biaya mengganti pipa yang saat ini belum terpakai penuh.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mengganti 1 pipa min-cut mengangkat kapasitas total 20 L/detik dibanding 0 di pipa lain.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti 1 pipa min-cut mengangkat kapasitas total 20 L/detik dibanding 0 di pipa lain.</p>
  <ul>
    <li>Uji perpindahan min-cut setelah pipa pertama diganti.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14C berfokus pada prioritas penggantian pipa berdiameter kecil tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung biaya energi pemompaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan biaya listrik per liter/detik untuk menjadikannya masalah MCFP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya energi pemompaan: min Σ biaya_listrik × f_ij.</li>
    <li>Memasukkan biaya listrik per liter/detik untuk menjadikannya masalah MCFP.</li>
    <li>Contoh acuan: Memilih jalur bergradien landai memangkas biaya listrik pemompaan 12%/bulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>min Σ biaya_listrik × f_ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seimbangkan debit maksimum dengan efisiensi energi pompa.</p>
  <ul>
    <li>Gunakan relasi min Σ biaya_listrik × f_ij sesuai konteks menghitung biaya energi pemompaan.</li>
    <li>Jalankan langkah hitung: Seimbangkan debit maksimum dengan efisiensi energi pompa.</li>
    <li>Uji silang hasil numerik terhadap contoh: Memilih jalur bergradien landai memangkas biaya listrik pemompaan 12%/bulan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memilih jalur bergradien landai memangkas biaya listrik pemompaan 12%/bulan.</p>
  <ul>
    <li>Kapan pompa berbiaya tinggi tetap wajib dinyalakan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14D berfokus pada menghitung biaya energi pemompaan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa keandalan air kota</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum audit debit, cadangan saat pecah, dan biaya pompa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa keandalan air kota: Debit · Redundansi · Energi.</li>
    <li>Merangkum audit debit, cadangan saat pecah, dan biaya pompa.</li>
    <li>Contoh acuan: Lanjut ke teknik menaksir kapasitas angkut di Bab 15.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debit · Redundansi · Energi (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan sebagai laporan tahunan utilitas kota.</p>
  <ul>
    <li>Gunakan relasi Debit · Redundansi · Energi sesuai konteks daftar periksa keandalan air kota.</li>
    <li>Jalankan langkah hitung: Terapkan sebagai laporan tahunan utilitas kota.</li>
    <li>Uji silang hasil numerik terhadap contoh: Lanjut ke teknik menaksir kapasitas angkut di Bab 15.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjut ke teknik menaksir kapasitas angkut di Bab 15.</p>
  <ul>
    <li>Lanjut ke taksiran kapasitas angkut di Bab 15.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14E berfokus pada daftar periksa keandalan air kota tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir kapasitas angkut</h2></summary>

<p><strong>Catatan:</strong> Estimasi cepat batas atas aliran menggunakan potongan sederhana di sekitar sumber dan tujuan. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Batas cepat kapasitas keluar sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan semua kapasitas ruas langsung keluar dari S.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas cepat kapasitas keluar sumber: UB_S = Σ u(S, j).</li>
    <li>Menjumlahkan semua kapasitas ruas langsung keluar dari S.</li>
    <li>Contoh acuan: Jika S hanya punya dua jalan (15 dan 20), mustahil aliran melampaui 35.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UB_S = Σ u(S, j) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan angka ini sebagai batas atas instan pertama.</p>
  <ul>
    <li>Gunakan relasi UB_S = Σ u(S, j) sesuai konteks batas cepat kapasitas keluar sumber.</li>
    <li>Jalankan langkah hitung: Gunakan angka ini sebagai batas atas instan pertama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika S hanya punya dua jalan (15 dan 20), mustahil aliran melampaui 35.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika S hanya punya dua jalan (15 dan 20), mustahil aliran melampaui 35.</p>
  <ul>
    <li>Bandingkan UB_S terhadap batas masuk tujuan UB_T.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15A berfokus pada batas cepat kapasitas keluar sumber tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Batas cepat kapasitas masuk tujuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan semua kapasitas ruas langsung masuk ke T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas cepat kapasitas masuk tujuan: UB_T = Σ u(i, T).</li>
    <li>Menjumlahkan semua kapasitas ruas langsung masuk ke T.</li>
    <li>Contoh acuan: Jika masuk ke T hanya 12 dan 16 (total 28), batas atas segera turun menjadi 28.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UB_T = Σ u(i, T) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai terkecil antara UB_S dan UB_T.</p>
  <ul>
    <li>Gunakan relasi UB_T = Σ u(i, T) sesuai konteks batas cepat kapasitas masuk tujuan.</li>
    <li>Jalankan langkah hitung: Ambil nilai terkecil antara UB_S dan UB_T.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika masuk ke T hanya 12 dan 16 (total 28), batas atas segera turun menjadi 28.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika masuk ke T hanya 12 dan 16 (total 28), batas atas segera turun menjadi 28.</p>
  <ul>
    <li>Apakah max flow bisa lebih kecil daripada min(UB_S, UB_T)?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15B berfokus pada batas cepat kapasitas masuk tujuan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali potongan leher botol tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memindai secara visual batas sempit yang membelah tengah jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali potongan leher botol tengah: Cari ruas tengah berkapasitas kecil.</li>
    <li>Memindai secara visual batas sempit yang membelah tengah jaringan.</li>
    <li>Contoh acuan: Dua jembatan tengah (10 dan 12) membatasi aliran hanya 22 meski UB_S=35 dan UB_T=28.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cari ruas tengah berkapasitas kecil (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kapasitas seluruh panah pemisah kiri ke kanan.</p>
  <ul>
    <li>Gunakan relasi Cari ruas tengah berkapasitas kecil sesuai konteks mengenali potongan leher botol tengah.</li>
    <li>Jalankan langkah hitung: Jumlahkan kapasitas seluruh panah pemisah kiri ke kanan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua jembatan tengah (10 dan 12) membatasi aliran hanya 22 meski UB_S=35 dan UB_T=28.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua jembatan tengah (10 dan 12) membatasi aliran hanya 22 meski UB_S=35 dan UB_T=28.</p>
  <ul>
    <li>Gambar garis potong vertikal untuk membuktikan batas 22.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15C berfokus pada mengenali potongan leher botol tengah tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir efek menambah satu jalur pintas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung apakah jalan baru memotong min-cut atau tidak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir efek menambah satu jalur pintas: Harus menyeberang dari A ke B.</li>
    <li>Menghitung apakah jalan baru memotong min-cut atau tidak.</li>
    <li>Contoh acuan: Membangun jalur pintas dari S ke A hanya memperbesar UB_S tanpa menembus jembatan tengah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Harus menyeberang dari A ke B (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ruas yang menghubungkan sesama simpul di dalam A tidak menambah max flow.</p>
  <ul>
    <li>Gunakan relasi Harus menyeberang dari A ke B sesuai konteks menaksir efek menambah satu jalur pintas.</li>
    <li>Jalankan langkah hitung: Ruas yang menghubungkan sesama simpul di dalam A tidak menambah max flow.</li>
    <li>Uji silang hasil numerik terhadap contoh: Membangun jalur pintas dari S ke A hanya memperbesar UB_S tanpa menembus jembatan tengah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membangun jalur pintas dari S ke A hanya memperbesar UB_S tanpa menembus jembatan tengah.</p>
  <ul>
    <li>Tunjukkan penempatan jalur pintas yang paling efisien.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15D berfokus pada menaksir efek menambah satu jalur pintas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi taksiran terhadap algoritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa taksiran cut cepat selalu ≥ nilai eksak max flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi taksiran terhadap algoritma: v(f*) ≤ min(UB_S, UB_T, UB_tengah).</li>
    <li>Memverifikasi bahwa taksiran cut cepat selalu ≥ nilai eksak max flow.</li>
    <li>Contoh acuan: Taksiran cepat sangat membantu memeriksa kewajaran output komputer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v(f*) ≤ min(UB_S, UB_T, UB_tengah) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke perluasan jaringan pada Bab 16.</p>
  <ul>
    <li>Gunakan relasi v(f*) ≤ min(UB_S, UB_T, UB_tengah) sesuai konteks kalibrasi taksiran terhadap algoritma.</li>
    <li>Jalankan langkah hitung: Lanjut ke perluasan jaringan pada Bab 16.</li>
    <li>Uji silang hasil numerik terhadap contoh: Taksiran cepat sangat membantu memeriksa kewajaran output komputer.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Taksiran cepat sangat membantu memeriksa kewajaran output komputer.</p>
  <ul>
    <li>Lanjut ke aliran dan perluasan jaringan di Bab 16.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15E berfokus pada kalibrasi taksiran terhadap algoritma tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aliran dan perluasan jaringan</h2></summary>

<p><strong>Catatan:</strong> Perencanaan investasi peningkatan kapasitas ruas dan penambahan tautan baru dengan ROI tertinggi. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Aturan emas ekspansi pada min-cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalokasikan anggaran hanya pada ruas yang membatasi max flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan emas ekspansi pada min-cut: Prioritas = ruas ∈ min-cut.</li>
    <li>Mengalokasikan anggaran hanya pada ruas yang membatasi max flow.</li>
    <li>Contoh acuan: Ekspansi hanya pada 2 ruas min-cut menghemat separuh anggaran dibanding pelebaran seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas = ruas ∈ min-cut (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus usulan proyek di luar himpunan potongan minimum.</p>
  <ul>
    <li>Gunakan relasi Prioritas = ruas ∈ min-cut sesuai konteks aturan emas ekspansi pada min-cut.</li>
    <li>Jalankan langkah hitung: Hapus usulan proyek di luar himpunan potongan minimum.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ekspansi hanya pada 2 ruas min-cut menghemat separuh anggaran dibanding pelebaran seragam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspansi hanya pada 2 ruas min-cut menghemat separuh anggaran dibanding pelebaran seragam.</p>
  <ul>
    <li>Bagaimana menentukan urutan jika ada 2 ruas min-cut?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16A berfokus pada aturan emas ekspansi pada min-cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung biaya per tambahan unit kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi biaya konstruksi dengan kenaikan bersih aliran Δv(f*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya per tambahan unit kapasitas: Cost/unit = Biaya_proyek / Δv(f*).</li>
    <li>Membagi biaya konstruksi dengan kenaikan bersih aliran Δv(f*).</li>
    <li>Contoh acuan: Proyek A (Rp500 jt, +10 unit = Rp50 jt/unit) unggul atas Proyek B (Rp400 jt, +5 unit = Rp80 jt/unit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cost/unit = Biaya_proyek / Δv(f*) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih proyek dengan biaya per unit tambahan terendah.</p>
  <ul>
    <li>Gunakan relasi Cost/unit = Biaya_proyek / Δv(f*) sesuai konteks menghitung biaya per tambahan unit kapasitas.</li>
    <li>Jalankan langkah hitung: Pilih proyek dengan biaya per unit tambahan terendah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Proyek A (Rp500 jt, +10 unit = Rp50 jt/unit) unggul atas Proyek B (Rp400 jt, +5 unit = Rp80 jt/unit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek A (Rp500 jt, +10 unit = Rp50 jt/unit) unggul atas Proyek B (Rp400 jt, +5 unit = Rp80 jt/unit).</p>
  <ul>
    <li>Hitung ulang jika Proyek A memicu bottleneck baru di +8 unit.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16B berfokus pada menghitung biaya per tambahan unit kapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Membentuk redundansi terhadap gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah ketergantungan seluruh kota pada satu jembatan utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membentuk redundansi terhadap gangguan: Uji kehilangan aliran per ruas rusak.</li>
    <li>Mencegah ketergantungan seluruh kota pada satu jembatan utama.</li>
    <li>Contoh acuan: Memiliki dua jalur 15 unit lebih tangguh daripada satu jalur raksasa 30 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kehilangan aliran per ruas rusak (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun dua jalur terpisah (edge-disjoint paths) untuk layanan vital.</p>
  <ul>
    <li>Gunakan relasi Uji kehilangan aliran per ruas rusak sesuai konteks membentuk redundansi terhadap gangguan.</li>
    <li>Jalankan langkah hitung: Bangun dua jalur terpisah (edge-disjoint paths) untuk layanan vital.</li>
    <li>Uji silang hasil numerik terhadap contoh: Memiliki dua jalur 15 unit lebih tangguh daripada satu jalur raksasa 30 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memiliki dua jalur 15 unit lebih tangguh daripada satu jalur raksasa 30 unit.</p>
  <ul>
    <li>Bandingkan risiko padam total kedua desain tersebut.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16C berfokus pada membentuk redundansi terhadap gangguan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Analisis bertahap perluasan multi-tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat peta jalan investasi seiring pertumbuhan permintaan tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis bertahap perluasan multi-tahun: Tentukan tahun pemicu saat utilisasi &gt; 85%.</li>
    <li>Membuat peta jalan investasi seiring pertumbuhan permintaan tahunan.</li>
    <li>Contoh acuan: Pelebaran tahap 1 memenuhi 5 tahun pertama sebelum perluasan tahap 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tentukan tahun pemicu saat utilisasi di atas  85% (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari membangun kapasitas jauh mendahului kebutuhan aktual.</p>
  <ul>
    <li>Gunakan relasi Tentukan tahun pemicu saat utilisasi &gt; 85% sesuai konteks analisis bertahap perluasan multi-tahun.</li>
    <li>Jalankan langkah hitung: Hindari membangun kapasitas jauh mendahului kebutuhan aktual.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pelebaran tahap 1 memenuhi 5 tahun pertama sebelum perluasan tahap 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelebaran tahap 1 memenuhi 5 tahun pertama sebelum perluasan tahap 2.</p>
  <ul>
    <li>Kapan strategi modular lebih hemat NPV?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16D berfokus pada analisis bertahap perluasan multi-tahun tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan keputusan ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan transisi ke integrasi aliran dan biaya di Bab 17.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan keputusan ekspansi: Min-Cut · Biaya/Unit · Redundansi.</li>
    <li>Menyiapkan transisi ke integrasi aliran dan biaya di Bab 17.</li>
    <li>Contoh acuan: Keputusan infrastruktur yang berdasar max flow terhindar dari pemborosan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Min-Cut · Biaya/Unit · Redundansi (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 16 sebelum menggabungkan aliran dan biaya di Bab 17.</p>
  <ul>
    <li>Gunakan relasi Min-Cut · Biaya/Unit · Redundansi sesuai konteks ringkasan keputusan ekspansi.</li>
    <li>Jalankan langkah hitung: Tutup Bab 16 sebelum menggabungkan aliran dan biaya di Bab 17.</li>
    <li>Uji silang hasil numerik terhadap contoh: Keputusan infrastruktur yang berdasar max flow terhindar dari pemborosan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Keputusan infrastruktur yang berdasar max flow terhindar dari pemborosan.</p>
  <ul>
    <li>Lanjut ke gabungan aliran dan biaya di Bab 17.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16E berfokus pada ringkasan keputusan ekspansi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan aliran dan biaya</h2></summary>

<p><strong>Catatan:</strong> Menyeimbangkan volume maksimum dan efisiensi biaya dalam kurva trade-off kapasitas-anggaran. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Mencari biaya minimum untuk target volume V</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan MCFP pada variasi target V dari kecil hingga max flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari biaya minimum untuk target volume V: Z*(V) = biaya minimum pada volume V.</li>
    <li>Menyelesaikan MCFP pada variasi target V dari kecil hingga max flow.</li>
    <li>Contoh acuan: Menyalin 10 unit berbiaya 52, tetapi memaksa 14 unit menaikkan biaya ke 80.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z*(V) = biaya minimum pada volume V (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bentuk fungsi Z*(V) yang makin curam (cembung) mendekati max flow.</p>
  <ul>
    <li>Gunakan relasi Z*(V) = biaya minimum pada volume V sesuai konteks mencari biaya minimum untuk target volume v.</li>
    <li>Jalankan langkah hitung: Amati bentuk fungsi Z*(V) yang makin curam (cembung) mendekati max flow.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menyalin 10 unit berbiaya 52, tetapi memaksa 14 unit menaikkan biaya ke 80.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyalin 10 unit berbiaya 52, tetapi memaksa 14 unit menaikkan biaya ke 80.</p>
  <ul>
    <li>Mengapa biaya marginal tidak pernah turun seiring kenaikan V?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17A berfokus pada mencari biaya minimum untuk target volume v tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan volume optimal bila ada pendapatan p/unit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memaksimalkan laba bersih: p·V - Z*(V) dengan menghentikan aliran saat marginal &gt; p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan volume optimal bila ada pendapatan p/unit: Hentikan saat c_marginal &gt; p.</li>
    <li>Memaksimalkan laba bersih: p·V - Z*(V) dengan menghentikan aliran saat marginal &gt; p.</li>
    <li>Contoh acuan: Jika harga jual Rp6/unit, jalur berbiaya marginal Rp7/unit sebaiknya tidak dipakai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hentikan saat c_marginal di atas  p (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Volume maksimum belum tentu memaksimalkan laba perusahaan.</p>
  <ul>
    <li>Gunakan relasi Hentikan saat c_marginal &gt; p sesuai konteks menentukan volume optimal bila ada pendapatan p/unit.</li>
    <li>Jalankan langkah hitung: Volume maksimum belum tentu memaksimalkan laba perusahaan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika harga jual Rp6/unit, jalur berbiaya marginal Rp7/unit sebaiknya tidak dipakai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika harga jual Rp6/unit, jalur berbiaya marginal Rp7/unit sebaiknya tidak dipakai.</p>
  <ul>
    <li>Berapa laba bersih bila tetap memaksa mengisi jalur Rp7?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17B berfokus pada menentukan volume optimal bila ada pendapatan p/unit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Uji kepekaan terhadap tarif biaya ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah alokasi aliran berubah saat satu tarif naik 20%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kepekaan terhadap tarif biaya ruas: Bandingkan biaya dua jalur bersaing.</li>
    <li>Memeriksa apakah alokasi aliran berubah saat satu tarif naik 20%.</li>
    <li>Contoh acuan: Kenaikan tarif tol membuat aliran berpindah bertahap ke jalur alternatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan biaya dua jalur bersaing (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai ambang perubahan tarif yang menggeser pemenang.</p>
  <ul>
    <li>Gunakan relasi Bandingkan biaya dua jalur bersaing sesuai konteks uji kepekaan terhadap tarif biaya ruas.</li>
    <li>Jalankan langkah hitung: Tandai ambang perubahan tarif yang menggeser pemenang.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kenaikan tarif tol membuat aliran berpindah bertahap ke jalur alternatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan tarif tol membuat aliran berpindah bertahap ke jalur alternatif.</p>
  <ul>
    <li>Tentukan nilai tarif titik impas antar kedua jalur.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17C berfokus pada uji kepekaan terhadap tarif biaya ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan efisiensi alokasi vs max flow murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan selisih biaya besar antara solusi max flow sembarang dan Min-Cost Max-Flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan efisiensi alokasi vs max flow murni: Selesaikan Max Flow lalu optimalkan biaya (hilangkan siklus negatif).</li>
    <li>Menunjukkan selisih biaya besar antara solusi max flow sembarang dan Min-Cost Max-Flow.</li>
    <li>Contoh acuan: Dua solusi sama-sama mencapai V=14 tetapi biaya berbeda dari 98 menjadi 80.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selesaikan Max Flow lalu optimalkan biaya (hilangkan siklus negatif) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tahap kedua ini agar kapasitas penuh tetap termurah.</p>
  <ul>
    <li>Gunakan relasi Selesaikan Max Flow lalu optimalkan biaya (hilangkan siklus negatif) sesuai konteks perbandingan efisiensi alokasi vs max flow murni.</li>
    <li>Jalankan langkah hitung: Gunakan tahap kedua ini agar kapasitas penuh tetap termurah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua solusi sama-sama mencapai V=14 tetapi biaya berbeda dari 98 menjadi 80.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua solusi sama-sama mencapai V=14 tetapi biaya berbeda dari 98 menjadi 80.</p>
  <ul>
    <li>Jelaskan mengapa algoritma Ford-Fulkerson biasa tidak peduli biaya.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17D berfokus pada perbandingan efisiensi alokasi vs max flow murni tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Peralihan ke penjadwalan proyek (PERT/CPM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan jaringan berarah menuju analisis waktu kegiatan proyek di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralihan ke penjadwalan proyek (PERT/CPM): Buku 24 (Aliran) → Buku 25 (PERT &amp; CPM).</li>
    <li>Menghubungkan jaringan berarah menuju analisis waktu kegiatan proyek di Buku 25.</li>
    <li>Contoh acuan: Jaringan proyek memakai struktur graf berarah asiklik tanpa kapasitas aliran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 24 (Aliran) → Buku 25 (PERT &amp; CPM) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup integrasi konseptual sebelum kajian kasus jalan lingkar.</p>
  <ul>
    <li>Gunakan relasi Buku 24 (Aliran) → Buku 25 (PERT &amp; CPM) sesuai konteks peralihan ke penjadwalan proyek (pert/cpm).</li>
    <li>Jalankan langkah hitung: Tutup integrasi konseptual sebelum kajian kasus jalan lingkar.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jaringan proyek memakai struktur graf berarah asiklik tanpa kapasitas aliran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan proyek memakai struktur graf berarah asiklik tanpa kapasitas aliran.</p>
  <ul>
    <li>Lanjut ke kajian kasus kapasitas jalan lingkar di Bab 18.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17E berfokus pada peralihan ke penjadwalan proyek (pert/cpm) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus kapasitas jalan lingkar</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menganalisis kapasitas arus lalu lintas jalan lingkar kota, identifikasi min-cut, dan usulan pelebaran bertahap. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi jaringan jalan lingkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan 5 simpang dan kapasitas satuan mobil penumpang (smp/jam).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi jaringan jalan lingkar: u_ij dalam ratusan smp/jam.</li>
    <li>Mendokumentasikan 5 simpang dan kapasitas satuan mobil penumpang (smp/jam).</li>
    <li>Contoh acuan: Kapasitas keluar barat total 50, sedangkan jembatan sungai tengah hanya 32.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u_ij dalam ratusan smp/jam (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan gerbang barat sebagai S dan kawasan industri timur sebagai T.</p>
  <ul>
    <li>Gunakan relasi u_ij dalam ratusan smp/jam sesuai konteks spesifikasi jaringan jalan lingkar.</li>
    <li>Jalankan langkah hitung: Tetapkan gerbang barat sebagai S dan kawasan industri timur sebagai T.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kapasitas keluar barat total 50, sedangkan jembatan sungai tengah hanya 32.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas keluar barat total 50, sedangkan jembatan sungai tengah hanya 32.</p>
  <ul>
    <li>Hitung batas atas cepat UB_S dan UB_T.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18A berfokus pada spesifikasi jaringan jalan lingkar tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan arus maksimum dan min-cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan Edmonds-Karp hingga diperoleh arus jenuh 32 (3.200 smp/jam).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan arus maksimum dan min-cut: max v(f) = min c(A,B) = 32.</li>
    <li>Menjalankan Edmonds-Karp hingga diperoleh arus jenuh 32 (3.200 smp/jam).</li>
    <li>Contoh acuan: Penutupan salah satu jembatan langsung memangkas arus masuk kota sebesar 50%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>max v(f) = min c(A,B) = 32 (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan dua jembatan sungai sebagai potongan minimum tunggal.</p>
  <ul>
    <li>Gunakan relasi max v(f) = min c(A,B) = 32 sesuai konteks menentukan arus maksimum dan min-cut.</li>
    <li>Jalankan langkah hitung: Tunjukkan dua jembatan sungai sebagai potongan minimum tunggal.</li>
    <li>Uji silang hasil numerik terhadap contoh: Penutupan salah satu jembatan langsung memangkas arus masuk kota sebesar 50%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penutupan salah satu jembatan langsung memangkas arus masuk kota sebesar 50%.</p>
  <ul>
    <li>Catat seluruh iterasi BFS dari kondisi kosong hingga 32.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18B berfokus pada menentukan arus maksimum dan min-cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi pelebaran satu ruas min-cut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji usulan menambah satu lajur jembatan (+10) menjadi 42.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pelebaran satu ruas min-cut: Cek apakah min-cut berpindah ke simpang timur.</li>
    <li>Menguji usulan menambah satu lajur jembatan (+10) menjadi 42.</li>
    <li>Contoh acuan: Pelebaran jembatan mengangkat kapasitas dari 32 ke 42, melampaui permintaan puncak 40.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek apakah min-cut berpindah ke simpang timur (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan arus baru terhadap permintaan jam puncak 40 (4.000 smp/jam).</p>
  <ul>
    <li>Gunakan relasi Cek apakah min-cut berpindah ke simpang timur sesuai konteks evaluasi pelebaran satu ruas min-cut.</li>
    <li>Jalankan langkah hitung: Bandingkan arus baru terhadap permintaan jam puncak 40 (4.000 smp/jam).</li>
    <li>Uji silang hasil numerik terhadap contoh: Pelebaran jembatan mengangkat kapasitas dari 32 ke 42, melampaui permintaan puncak 40.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelebaran jembatan mengangkat kapasitas dari 32 ke 42, melampaui permintaan puncak 40.</p>
  <ul>
    <li>Hitung persentase utilisasi baru (40/42 = 95,2%).</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18C berfokus pada evaluasi pelebaran satu ruas min-cut tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menyeimbangkan biaya pengalihan waktu tempuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalokasikan lalu lintas antara jalan lingkar baru (biaya waktu rendah) dan jalan kota.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyeimbangkan biaya pengalihan waktu tempuh: Min-Cost Max-Flow pada V = 40.</li>
    <li>Mengalokasikan lalu lintas antara jalan lingkar baru (biaya waktu rendah) dan jalan kota.</li>
    <li>Contoh acuan: Pengalihan 28 smp/jam ke jalan lingkar memangkas rata-rata waktu tempuh 14 menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Min-Cost Max-Flow pada V = 40 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jalan pusat kota bebas macet berlebih.</p>
  <ul>
    <li>Gunakan relasi Min-Cost Max-Flow pada V = 40 sesuai konteks menyeimbangkan biaya pengalihan waktu tempuh.</li>
    <li>Jalankan langkah hitung: Pastikan jalan pusat kota bebas macet berlebih.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pengalihan 28 smp/jam ke jalan lingkar memangkas rata-rata waktu tempuh 14 menit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengalihan 28 smp/jam ke jalan lingkar memangkas rata-rata waktu tempuh 14 menit.</p>
  <ul>
    <li>Berapa nilai ekonomi penghematan waktu masyarakat per hari?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18D berfokus pada menyeimbangkan biaya pengalihan waktu tempuh tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi akhir dan penutup Buku 24</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum keputusan infrastruktur jalan lingkar beserta urutan tahap konstruksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi akhir dan penutup Buku 24: Prioritas 1: Jembatan min-cut → Prioritas 2: Simpang timur.</li>
    <li>Merangkum keputusan infrastruktur jalan lingkar beserta urutan tahap konstruksi.</li>
    <li>Contoh acuan: Analisis Max-Flow Min-Cut memastikan setiap rupiah anggaran menyentuh akar kemacetan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas 1: Jembatan min-cut → Prioritas 2: Simpang timur (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup seluruh rangkaian Buku 24 menuju Buku 25.</p>
  <ul>
    <li>Gunakan relasi Prioritas 1: Jembatan min-cut → Prioritas 2: Simpang timur sesuai konteks rekomendasi akhir dan penutup buku 24.</li>
    <li>Jalankan langkah hitung: Tutup seluruh rangkaian Buku 24 menuju Buku 25.</li>
    <li>Uji silang hasil numerik terhadap contoh: Analisis Max-Flow Min-Cut memastikan setiap rupiah anggaran menyentuh akar kemacetan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis Max-Flow Min-Cut memastikan setiap rupiah anggaran menyentuh akar kemacetan.</p>
  <ul>
    <li>Tutup Buku 24 dan bersiap menuju Buku 25 (PERT dan CPM).</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18E berfokus pada rekomendasi akhir dan penutup buku 24 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>
