<h1>Simulasi CAE: Pengantar Analisis Elemen Hingga (FEA)</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> Konsep diskritisasi dan jenis elemen hingga; pembuatan mesh (ukuran, jenis, kualitas); kondisi batas dan pembebanan; analisis struktur statik (tegangan, perpindahan, safety factor); pengecekan hasil dan validasi terhadap hitungan tangan; buku ini memiliki prosedur FEA — mesh, kondisi batas, dan validasi — sedangkan fisika modal, mode shape, dan pengujian modal dibahas di Buku 30–31 (Konstruksi dan Perancangan Mekanikal). TIDAK membahas fisika modal dan mode shape (milik Buku 30–31 (Konstruksi dan Perancangan Mekanikal)), sistem kontinu (milik Buku 32 (Konstruksi dan Perancangan Mekanikal)), analisis nonlinier, kontak detail, CFD mendalam, dan optimasi topologi (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pembacaan tabel dan grafik standar pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Membahas kriteria batas aman dan faktor keamanannya pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan mode gagal yang harus dicegah pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pemilihan komponen dari katalog pabrikan pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pemeriksaan silang terhadap hitungan tangan pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kesalahan penerapan yang lazim terjadi di bengkel pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan keputusan desain akhir dan alasan teknisnya pada konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemilihan komponen dari katalog pabrikan pada jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pemeriksaan silang terhadap hitungan tangan pada jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kesalahan penerapan yang lazim terjadi di bengkel pada jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun keputusan desain akhir dan alasan teknisnya pada jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan notasi, simbol, dan satuannya pada jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan keputusan desain akhir dan alasan teknisnya pada pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan notasi, simbol, dan satuannya pada pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun persamaan kerja dan asumsi pemakaiannya pada pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prosedur hitung langkah demi langkah pada pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pembacaan tabel dan grafik standar pada pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kriteria batas aman dan faktor keamanannya pada pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan prosedur hitung langkah demi langkah pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pembacaan tabel dan grafik standar pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kriteria batas aman dan faktor keamanannya pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Memetakan mode gagal yang harus dicegah pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan pemilihan komponen dari katalog pabrikan pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pemeriksaan silang terhadap hitungan tangan pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Membahas kesalahan penerapan yang lazim terjadi di bengkel pada konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menyusun mode gagal yang harus dicegah pada kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pemilihan komponen dari katalog pabrikan pada kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pemeriksaan silang terhadap hitungan tangan pada kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kesalahan penerapan yang lazim terjadi di bengkel pada kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menimbang keputusan desain akhir dan alasan teknisnya pada kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kesalahan penerapan yang lazim terjadi di bengkel pada pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan keputusan desain akhir dan alasan teknisnya pada pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan notasi, simbol, dan satuannya pada pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menimbang persamaan kerja dan asumsi pemakaiannya pada pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Membahas prosedur hitung langkah demi langkah pada pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pembacaan tabel dan grafik standar pada pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan persamaan kerja dan asumsi pemakaiannya pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan prosedur hitung langkah demi langkah pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pembacaan tabel dan grafik standar pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Membahas kriteria batas aman dan faktor keamanannya pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan mode gagal yang harus dicegah pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pemilihan komponen dari katalog pabrikan pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pemeriksaan silang terhadap hitungan tangan pada analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kriteria batas aman dan faktor keamanannya pada pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menimbang mode gagal yang harus dicegah pada pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemilihan komponen dari katalog pabrikan pada pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pemeriksaan silang terhadap hitungan tangan pada pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kesalahan penerapan yang lazim terjadi di bengkel pada pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pemeriksaan silang terhadap hitungan tangan pada pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Membahas kesalahan penerapan yang lazim terjadi di bengkel pada pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan keputusan desain akhir dan alasan teknisnya pada pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan notasi, simbol, dan satuannya pada pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun persamaan kerja dan asumsi pemakaiannya pada pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prosedur hitung langkah demi langkah pada pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Membahas notasi, simbol, dan satuannya pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan persamaan kerja dan asumsi pemakaiannya pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan prosedur hitung langkah demi langkah pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pembacaan tabel dan grafik standar pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kriteria batas aman dan faktor keamanannya pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Memetakan mode gagal yang harus dicegah pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan pemilihan komponen dari katalog pabrikan pada validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pembacaan tabel dan grafik standar pada kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kriteria batas aman dan faktor keamanannya pada kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menyusun mode gagal yang harus dicegah pada kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pemilihan komponen dari katalog pabrikan pada kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pemeriksaan silang terhadap hitungan tangan pada kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan model Kontak Sederhana antar Dua Komponen Tingkat Pengantar dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pemilihan komponen dari katalog pabrikan pada model Kontak Sederhana antar Dua Komponen Tingkat Pengantar, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pemeriksaan silang terhadap hitungan tangan pada model Kontak Sederhana antar Dua Komponen Tingkat Pengantar, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kesalahan penerapan yang lazim terjadi di bengkel pada model Kontak Sederhana antar Dua Komponen Tingkat Pengantar, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan keputusan desain akhir dan alasan teknisnya pada model Kontak Sederhana antar Dua Komponen Tingkat Pengantar, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan notasi, simbol, dan satuannya pada model Kontak Sederhana antar Dua Komponen Tingkat Pengantar, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menimbang persamaan kerja dan asumsi pemakaiannya pada model Kontak Sederhana antar Dua Komponen Tingkat Pengantar, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun keputusan desain akhir dan alasan teknisnya pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan notasi, simbol, dan satuannya pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan persamaan kerja dan asumsi pemakaiannya pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan prosedur hitung langkah demi langkah pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pembacaan tabel dan grafik standar pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Membahas kriteria batas aman dan faktor keamanannya pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan mode gagal yang harus dicegah pada laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prosedur hitung langkah demi langkah pada hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pembacaan tabel dan grafik standar pada hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kriteria batas aman dan faktor keamanannya pada hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menimbang mode gagal yang harus dicegah pada hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Membahas pemilihan komponen dari katalog pabrikan pada hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Memetakan mode gagal yang harus dicegah pada studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan pemilihan komponen dari katalog pabrikan pada studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pemeriksaan silang terhadap hitungan tangan pada studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Membahas kesalahan penerapan yang lazim terjadi di bengkel pada studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan keputusan desain akhir dan alasan teknisnya pada studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan notasi, simbol, dan satuannya pada studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kesalahan penerapan yang lazim terjadi di bengkel pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menimbang keputusan desain akhir dan alasan teknisnya pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Membahas notasi, simbol, dan satuannya pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan persamaan kerja dan asumsi pemakaiannya pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan prosedur hitung langkah demi langkah pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pembacaan tabel dan grafik standar pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kriteria batas aman dan faktor keamanannya pada persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menimbang persamaan kerja dan asumsi pemakaiannya pada pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Membahas prosedur hitung langkah demi langkah pada pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pembacaan tabel dan grafik standar pada pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kriteria batas aman dan faktor keamanannya pada pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menyusun mode gagal yang harus dicegah pada pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Membahas kriteria batas aman dan faktor keamanannya pada simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan mode gagal yang harus dicegah pada simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pemilihan komponen dari katalog pabrikan pada simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pemeriksaan silang terhadap hitungan tangan pada simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kesalahan penerapan yang lazim terjadi di bengkel pada simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan keputusan desain akhir dan alasan teknisnya pada simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pemeriksaan silang terhadap hitungan tangan pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kesalahan penerapan yang lazim terjadi di bengkel pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, dengan batas pemakaian yang berlaku pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun keputusan desain akhir dan alasan teknisnya pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan notasi, simbol, dan satuannya pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan persamaan kerja dan asumsi pemakaiannya pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>F. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan prosedur hitung langkah demi langkah pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>G. Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Menimbang pembacaan tabel dan grafik standar pada analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya dalam lingkup simulasi CAE dan pengantar FEA, dengan batas bahasan yang dijaga agar tidak masuk ke wilayah buku rujukan lain dalam seri ini.</p>

  <details>
  <summary><h3>A. Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan notasi, simbol, dan satuannya pada latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya, beserta syarat keberlakuannya pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Catatan:</strong> Menyusun persamaan kerja dan asumsi pemakaiannya pada latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya, dengan rujukan pada tabel standar yang berlaku untuk komponen terkait.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prosedur hitung langkah demi langkah pada latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya, beserta konsekuensinya bila batasnya dilampaui pada komponen terkait.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pembacaan tabel dan grafik standar pada latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya, dengan penekanan pada besaran yang wajib dicatat perancang komponen terkait.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kriteria batas aman dan faktor keamanannya pada latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya, beserta kaitannya dengan keputusan ukuran akhir komponen terkait.</p>

  </details>

</details>
