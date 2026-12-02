<h1>Ruang Vektor dan Transformasi Linear: Basis, Kernel, dan Isomorfisme</h1>

<h2>Daftar Bab Buku 09</h2>

<details>
<summary><h2>Bab 1: Medan skalar dan aksioma ruang vektor</h2></summary>

<p><strong>Catatan:</strong> Memindahkan fokus dari susunan angka menuju himpunan dengan operasi dan medan yang dinyatakan eksplisit.</p>

  <details>
  <summary><h3>A. Menetapkan medan sebelum membahas vektor</h3></summary>

  <p><strong>Catatan:</strong> Dimensi tidak bermakna lengkap sebelum medan skalarnya disebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran skalar dan objek vektor.</p>

  <h4>Poin bahasan</h4>
  <p>ℝ; ℂ; operasi; medan tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V atas 𝔽 dengan 𝔽=ℝ atau ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan medan → tentukan jenis elemen V → periksa operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ℂ mempunyai basis (1,i) atas ℝ tetapi (1) atas ℂ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori medan umum; ℂ hanya memerlukan aljabar dasar, bukan analisis kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Perubahan medan diuji lagi pada Bab 6E dan linearitas pada Bab 10F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Aksioma penjumlahan vektor</h3></summary>

  <p><strong>Catatan:</strong> Daftar lengkap mencegah pemeriksaan berhenti setelah melihat penutupan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa struktur aditif tanpa bergantung bentuk koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>tertutup; asosiatif; komutatif; nol; lawan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u+v∈V, (u+v)+w=u+(v+w), u+v=v+u, v+0=v, v+(−v)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>daftar aksioma → cocokkan operasi → bedakan nol skalar dan nol vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,2]+[3,−2]=[4,0] pada ℝ²; nolnya [0,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan satu contoh benar tidak membuktikan aksioma untuk semua elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Operasi warisan memungkinkan uji subruang lebih pendek pada Bab 2A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Aksioma perkalian skalar</h3></summary>

  <p><strong>Catatan:</strong> Dua distributivitas melibatkan jenis penjumlahan berbeda sehingga ditulis terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kompatibilitas aksi skalar dengan dua penjumlahan.</p>

  <h4>Poin bahasan</h4>
  <p>1v=v; a(bv)=(ab)v; dua distributivitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a(u+v)=au+av dan (a+b)v=av+bv.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih v,u,a,b sembarang → verifikasi tiap identitas dari operasi yang didefinisikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2([1,0]+[0,1])=[2,2]=2[1,0]+2[0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Penutupan skalar juga diperlukan; operasi tidak boleh diasumsikan operasi standar tanpa definisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kombinasi linear Bab 3A dan pembuktian linearitas Bab 10A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Polinomial, matriks, dan fungsi sebagai vektor</h3></summary>

  <p><strong>Catatan:</strong> Objek berbeda dapat memakai aksioma yang sama tanpa dianggap identik secara literal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ruang selain ℝⁿ dengan operasi titik demi titik.</p>

  <h4>Poin bahasan</h4>
  <p>P₂; M₂₂; fungsi pada himpunan hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P₂={a+bt+ct²:a,b,c∈𝔽}; (f+g)(s)=f(s)+g(s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan nol dan skalar → buktikan tertutup → gunakan hukum skalar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1+t)+(2−t+t²)=3+t²; 2[1,0;0,1]=[2,0;0,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai diferensiasi/integrasi sebagai contoh utama; turunan dan integral vektor milik Calculus.</p>

  <h4>Keterkaitan</h4>
  <p>Basis untuk ketiga jenis ruang dibangun pada Bab 5B–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Akibat aksioma dan contoh bukan ruang</h3></summary>

  <p><strong>Catatan:</strong> Satu saksi cukup menolak klaim universal, berbeda dari verifikasi semua aksioma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan 0v=0 serta menolak himpunan yang gagal satu aksioma.</p>

  <h4>Poin bahasan</h4>
  <p>pembatalan aditif; skalar nol; kegagalan penutupan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0v=(0+0)v=0v+0v sehingga 0v=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan konsekuensi umum → cari saksi kegagalan pada kandidat ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{(x,y):x lebih besar dari 0} gagal skalar −1 karena (1,0) berpindah ke (−1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Himpunan dan operasi harus tetap; jangan mengubah operasi untuk menyelamatkan contoh tanpa menyatakannya.</p>

  <h4>Keterkaitan</h4>
  <p>Strategi penyangkal dipakai pada subruang afin Bab 2C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Subruang dan kendala homogen</h2></summary>

<p><strong>Catatan:</strong> Menguji himpunan bagian dengan operasi warisan dan membedakan syarat linear homogen dari batas nonlinear.</p>

  <details>
  <summary><h3>A. Uji subruang dengan kombinasi dua vektor</h3></summary>

  <p><strong>Catatan:</strong> Syarat nonkosong tidak boleh dihilangkan karena penutupan saja berlaku hampa pada himpunan kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kriteria singkat subruang.</p>

  <h4>Poin bahasan</h4>
  <p>nonkosong; au+bv; aksioma diwarisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U≤V iff U≠∅ dan au+bv∈U untuk semua u,v∈U,a,b∈𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan arah perlu → ambil a=b=0 untuk nol → pulihkan penutupan dan lawan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U={(x,y):x+y=0}; 2(1,−1)+3(2,−2)=(8,−8)∈U.</p>

  <h4>Batas Cakupan</h4>
  <p>U menggunakan operasi dan medan yang sama dengan V.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pembuktian kernel dan image subruang pada Bab 11A–B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Sistem homogen sebagai subruang</h3></summary>

  <p><strong>Catatan:</strong> Homogenitas adalah alasan ketertutupan, bukan sekadar bentuk jawaban parametrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengangkat ruang nol konkret menjadi subruang abstrak.</p>

  <h4>Poin bahasan</h4>
  <p>persamaan homogen; penutupan; nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U={x∈ℝ³:x₁+x₂+x₃=0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi nol → jumlahkan dua persamaan → skalakan → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,−1,0)+(0,1,−1)=(1,0,−1) tetap memenuhi kendala.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang prosedur eliminasi Buku 07; fokus alasan struktural.</p>

  <h4>Keterkaitan</h4>
  <p>Parameterisasi memberi basis subruang pada Bab 5A dan kernel pada Bab 11C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Himpunan afin yang bukan subruang</h3></summary>

  <p><strong>Catatan:</strong> Terjemahan himpunan tidak boleh mengubah istilah ruang solusi menjadi ruang vektor secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kendala nonhomogen umumnya menghasilkan translasi.</p>

  <h4>Poin bahasan</h4>
  <p>nol tidak lolos; pangkal; arah homogen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S={v:ℓ(v)=1} untuk ℓ linear tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji nol → tolak subruang → bandingkan selisih dua anggota.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=1 memuat (1,0),(0,1), tetapi tidak (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Himpunan kosong juga bukan subruang; kasus ruas kanan nol berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Serat transformasi ditulis x₀+ker(T) pada Bab 11E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Subruang polinomial dari syarat nilai</h3></summary>

  <p><strong>Catatan:</strong> Contoh menguji struktur fungsi tanpa mengambil materi kalkulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan evaluasi nol memberi subruang P₂.</p>

  <h4>Poin bahasan</h4>
  <p>nilai pada titik tetap; koefisien; penutupan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U={p∈P₂:p(1)=0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>evaluasi ap+bq pada 1 → gunakan nilai nol → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1−t dan t²−t berada di U; jumlahnya 1−2t+t² juga di U.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik input tetap; polinomial nol tetap termasuk.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi menjadi transformasi linear pada Bab 10C dan objek kernel Bab 11D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Subruang matriks dengan kendala entri</h3></summary>

  <p><strong>Catatan:</strong> Struktur yang dikenal dari Buku 08 kini ditafsirkan sebagai ruang yang dapat diberi basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan matriks simetris membentuk subruang.</p>

  <h4>Poin bahasan</h4>
  <p>transpose linear; ukuran sama; parameter entri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S={A∈M₂₂(ℝ):Aᵀ=A}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa nol → transpose aA+bB → gunakan simetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,2;2,3]+[0,1;1,0]=[1,3;3,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eigen matriks simetris atau definiteness.</p>

  <h4>Keterkaitan</h4>
  <p>Basis simetris dibangun pada Bab 5C dan jumlah langsung pada Bab 9D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Gabungan dua subruang tidak selalu subruang</h3></summary>

  <p><strong>Catatan:</strong> Contoh geometris kecil menyiapkan operasi jumlah yang benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh tandingan terhadap penutupan gabungan.</p>

  <h4>Poin bahasan</h4>
  <p>dua sumbu; jumlah lintas anggota; beda union dan sum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U∪W berbeda dari U+W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil u∈U dan w∈W → u+w mungkin di luar gabungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,0),W=span(0,1): (1,1)∉U∪W.</p>

  <h4>Batas Cakupan</h4>
  <p>Gabungan subruang menjadi subruang bila salah satunya memuat yang lain; jangan menyatakan tidak pernah.</p>

  <h4>Keterkaitan</h4>
  <p>U+W dan irisan dipelajari sistematis pada Bab 8. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kombinasi linear dan span</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan konstruksi subruang terkecil dari pembangkit dan membedakan keberadaan representasi dari keunikannya.</p>

  <details>
  <summary><h3>A. Kombinasi linear berhingga</h3></summary>

  <p><strong>Catatan:</strong> Kata berhingga menjaga pemisahan aljabar dari deret dan topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor dari koefisien dan pembangkit.</p>

  <h4>Poin bahasan</h4>
  <p>daftar hingga; koefisien; hasil dalam ruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σᵢaᵢvᵢ adalah kombinasi linear berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tentukan koefisien → hitung operasi → verifikasi jenis objek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2(1,0,1)+3(0,1,1)=(2,3,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Span aljabar memakai jumlah berhingga, juga ketika himpunan pembangkit tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Penutupan kombinasi memberi subruang pada Bab 3B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Span sebagai subruang terkecil</h3></summary>

  <p><strong>Catatan:</strong> Minimalitas adalah klaim inklusi yang harus dibuktikan, bukan hanya deskripsi gambar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan span(S) sama dengan irisan subruang yang memuat S.</p>

  <h4>Poin bahasan</h4>
  <p>memuat nol; tertutup; minimalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>span(S)={Σhingga aᵢsᵢ}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan span subruang → memuat S → setiap subruang yang memuat S memuat semua kombinasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>span{(1,0,1),(0,1,1)}={(a,b,a+b)}.</p>

  <h4>Batas Cakupan</h4>
  <p>span(∅)={0} menggunakan jumlah kosong, bukan himpunan kosong.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan saat menggabungkan pembangkit pada Bab 8B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Keanggotaan span melalui sistem koefisien</h3></summary>

  <p><strong>Catatan:</strong> Solusi satu komponen saja belum memenuhi semua syarat representasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan apakah target dapat dibangun.</p>

  <h4>Poin bahasan</h4>
  <p>target; koefisien tak diketahui; konsistensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a(1,0,1)+b(0,1,1)=(x,y,z) iff z=x+y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cocokkan komponen → selesaikan a,b → cek komponen tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(2,3,5) lolos, (2,3,6) tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Eliminasi hanya alat dari Buku 07; pembaca tetap menyatakan alasan keanggotaan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsistensi Ax=b ditafsirkan sebagai keanggotaan image pada Bab 11B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Menghapus pembangkit redundan</h3></summary>

  <p><strong>Catatan:</strong> Pembaca diminta menjelaskan apa yang tetap setelah daftar dipendekkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan span ketika satu pembangkit kombinasi yang lain.</p>

  <h4>Poin bahasan</h4>
  <p>relasi nontrivial; penghapusan; span tidak berubah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila v₃=v₁+2v₂ maka span(v₁,v₂,v₃)=span(v₁,v₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis v₃ sebagai kombinasi → substitusi setiap kemunculan → buktikan dua inklusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,2,3)=(1,0,1)+2(0,1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua pembangkit boleh dihapus; harus ada relasi yang membenarkan.</p>

  <h4>Keterkaitan</h4>
  <p>Proses ini mengekstrak basis pada Bab 6B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Ruang polinomial semua derajat</h3></summary>

  <p><strong>Catatan:</strong> Contoh ini menandai batas teorema dimensi hingga sebelum penggunaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pembangkit tak hingga dari kombinasi tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>1,t,t²,…; koefisien hampir semua nol; tiada basis hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>𝔽[t]=span{tᵏ:k≥0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil polinomial sembarang → tulis sebagai kombinasi berhingga dari {tᵏ:k≥0} → simpulkan setiap anggota 𝔽[t] berderajat berhingga; bukti bahwa tidak ada pembangkit berhingga dibuktikan umum pada Bab 6F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>3−2t+5t⁴=3·1−2·t+5·t⁴ adalah satu kombinasi berhingga; latihan: tulis t⁷−4t²+1 sebagai kombinasi berhingga dan sebutkan suku-suku tak nolnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap deret formal atau fungsi analitik sebagai polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian 𝔽[t] tak berdimensi hingga menjadi milik Bab 6F; syarat hingga juga dipakai pada rank–nullity Bab 12. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kebebasan linear dan relasi</h2></summary>

<p><strong>Catatan:</strong> Menentukan kapan koefisien representasi dapat dibaca unik serta menguji dependensi di beberapa jenis ruang.</p>

  <details>
  <summary><h3>A. Relasi nol dan definisi independen</h3></summary>

  <p><strong>Catatan:</strong> Dua koordinat dapat menjadi saksi umum tanpa mencoba banyak koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kebebasan melalui koefisien relasi nol.</p>

  <h4>Poin bahasan</h4>
  <p>relasi trivial; semua koefisien nol; daftar terurut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(v₁,…,vₖ) bebas iff Σaᵢvᵢ=0 ⇒ semua aᵢ=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis relasi → cocokkan komponen → tutup semua koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,0,1),(0,1,1) bebas karena komponen pertama dan kedua menentukan a=b=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kebebasan adalah sifat daftar, bukan kualitas sebuah vektor tanpa konteks.</p>

  <h4>Keterkaitan</h4>
  <p>Keunikan representasi dibuktikan pada Bab 4F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Dependensi dari satu relasi nontrivial</h3></summary>

  <p><strong>Catatan:</strong> Saksi nontrivial memberi penolakan yang dapat diperiksa langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun saksi koefisien yang menggugurkan independensi.</p>

  <h4>Poin bahasan</h4>
  <p>relasi eksplisit; satu koefisien tak nol; redundansi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v₁+2v₂−v₃=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung kombinasi → tunjukkan hasil nol → nyatakan koefisien tidak semua nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v₁=(1,0,1),v₂=(0,1,1),v₃=(1,2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Sekadar menghitung banyak vektor tanpa dimensi yang telah diketahui belum menjadi bukti.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungannya dengan penghapusan pembangkit ada pada Bab 3D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Vektor nol, pengulangan, dan daftar kosong</h3></summary>

  <p><strong>Catatan:</strong> Kasus kosong diperlukan agar ruang nol memiliki basis yang konsisten dengan definisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus batas kebebasan tanpa pengecualian diam-diam.</p>

  <h4>Poin bahasan</h4>
  <p>nol; dua vektor sama; daftar kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>daftar kosong bebas; daftar yang memuat nol dependen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis relasi satu atau dua koefisien → bandingkan kasus tanpa anggota.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(0,0) sendiri dependen karena 1·(0,0)=0; dua salinan (1,0) memiliki koefisien 1,−1.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar berulang diperlakukan sebagai daftar, bukan himpunan yang otomatis membuang duplikat.</p>

  <h4>Keterkaitan</h4>
  <p>Basis ruang nol dan dimensi nol dibahas pada Bab 5E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Independensi polinomial dari koefisien</h3></summary>

  <p><strong>Catatan:</strong> Identitas koefisien menyediakan bukti untuk semua input sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan daftar polinomial bebas secara identitas.</p>

  <h4>Poin bahasan</h4>
  <p>kesamaan polinomial; koefisien tiap pangkat; variabel formal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a+bt+ct²=0 sebagai polinomial iff a=b=c=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>perluas relasi → cocokkan koefisien → jangan hanya uji satu nilai t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,1+t,t²) bebas; a+b(1+t)+ct²=0 memberi b=c=a=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan nilai pada satu titik bukan kesamaan polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik digunakan dalam koordinat polinomial Bab 7C dan evaluasi Bab 13C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Independensi matriks melalui entri</h3></summary>

  <p><strong>Catatan:</strong> Struktur matriks tidak memerlukan teori determinan untuk mengenali basis standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan independensi pembangkit matriks tanpa meratakan secara sembarang.</p>

  <h4>Poin bahasan</h4>
  <p>entri pembaca koefisien; M₂₂; basis kandidat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Eᵢⱼ memiliki satu entri 1 pada posisi i,j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>samakan ΣaᵢⱼEᵢⱼ dengan nol → baca tiap entri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E₁₁,E₁₂,E₂₁,E₂₂ bebas karena setiap koefisien adalah satu entri hasil.</p>

  <h4>Batas Cakupan</h4>
  <p>Perataan entri boleh dipakai hanya dengan urutan yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Jumlah empat koefisien menentukan dimensi M₂₂ pada Bab 5C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Keunikan representasi pada span</h3></summary>

  <p><strong>Catatan:</strong> Pemisahan eksistensi dan keunikan mengantar definisi basis tanpa melingkar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi independensi dan representasi unik di span.</p>

  <h4>Poin bahasan</h4>
  <p>selisih dua ekspresi; nol; eksistensi terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σaᵢvᵢ=Σbᵢvᵢ memberi Σ(aᵢ−bᵢ)vᵢ=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan independen ⇒ paling banyak satu → gunakan dua ekspresi nol untuk arah balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(2,3,5)=2(1,0,1)+3(0,1,1) secara unik pada span kedua vektor.</p>

  <h4>Batas Cakupan</h4>
  <p>Unik di span belum berarti daftar membangun seluruh ruang ambien.</p>

  <h4>Keterkaitan</h4>
  <p>Dua syarat basis disatukan pada Bab 5A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Basis pada beberapa jenis ruang</h2></summary>

<p><strong>Catatan:</strong> Memadukan span dan independensi serta memperjelas ruang yang sedang diberi basis.</p>

  <details>
  <summary><h3>A. Dua syarat basis dan ruang ambien</h3></summary>

  <p><strong>Catatan:</strong> Dua bukti pendek lebih informatif daripada mengatakan vektor tampak berbeda arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan suatu daftar merupakan basis bagi ruang yang disebut.</p>

  <h4>Poin bahasan</h4>
  <p>spanning; independensi; ambient space.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B basis V iff span(B)=V dan B bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan tiap v∈V terwakili → buktikan relasi nol trivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,0,1),(0,1,1) basis bidang z=x+y, bukan basis ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Klaim basis harus selalu menyebut V.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 3B dan Bab 4A; koordinat relatif diperkenalkan Bab 7. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Basis standar dan basis bergeser polinomial</h3></summary>

  <p><strong>Catatan:</strong> Basis bergeser mengubah koefisien tanpa mengubah polinomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan basis berbeda untuk P₂.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien baku; pengembangan (t−1)²; independensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E=(1,t,t²), B=(1,t−1,(t−1)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis ekspansi → bentuk hubungan segitiga → buktikan span dan bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1+t²=2+2(t−1)+(t−1)².</p>

  <h4>Batas Cakupan</h4>
  <p>Derajat paling tinggi dua mencakup nol; tidak memakai turunan Taylor.</p>

  <h4>Keterkaitan</h4>
  <p>Koordinat contoh ini dihitung lagi pada Bab 7C dan isomorfisme Bab 16B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Basis matriks umum dan simetris</h3></summary>

  <p><strong>Catatan:</strong> Simetri menyatukan dua posisi entri menjadi satu parameter bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun basis M₂₂ dan subruang simetris.</p>

  <h4>Poin bahasan</h4>
  <p>unit matriks; pasangan entri luar diagonal; jumlah pembangkit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>basis simetris ialah E₁₁,E₁₂+E₂₁,E₂₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis matriks sembarang sesuai bentuk → baca koefisien → buktikan unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[a,b;b,c]=aE₁₁+b(E₁₂+E₂₁)+cE₂₂, sehingga dimensinya 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi dasar dibenarkan jumlah basis, bukan jumlah entri tercetak semata.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil digunakan pada dekomposisi matriks Bab 9D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Basis fungsi pada himpunan hingga</h3></summary>

  <p><strong>Catatan:</strong> Setiap nilai fungsi dibaca oleh satu indikator sehingga contoh abstrak tetap konkret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun basis indikator tanpa kalkulus.</p>

  <h4>Poin bahasan</h4>
  <p>domain tiga titik; nilai bebas; indikator δⱼ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X={a,b,c}, δⱼ(s)=1 jika s=j dan 0 selainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis f=Σf(j)δⱼ → evaluasi di tiap titik untuk independensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(a)=2,f(b)=−1,f(c)=3 memberi f=2δₐ−δ_b+3δ_c.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas klaim basis hingga ini ke semua fungsi pada domain tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi dan ruang dual dipadukan pada Bab 18A–B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Basis ruang nol dan batas klaim daftar</h3></summary>

  <p><strong>Catatan:</strong> Kasus nol menyelesaikan definisi basis secara konsisten pada ujung paling kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa basis {0} salah bagi ruang {0}.</p>

  <h4>Poin bahasan</h4>
  <p>span kosong; relasi trivial; dimensi nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>basis {0} adalah daftar kosong dan dim{0}=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek span daftar kosong → cek independensi hampa → bandingkan daftar berisi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>daftar ((0,0)) memiliki span {0} tetapi dependen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan nol vektor dengan daftar kosong atau himpunan kosong ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna untuk kernel trivial pada Bab 11A dan rank penuh Bab 12C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Dimensi, pertukaran, dan perluasan basis</h2></summary>

<p><strong>Catatan:</strong> Memberi landasan ukuran ruang yang tidak bergantung pilihan basis serta menandai hipotesis hingga.</p>

  <details>
  <summary><h3>A. Lemma pertukaran dan ukuran daftar</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran menyediakan alasan ukuran basis sama, bukan asumsi dari gambar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan daftar bebas tidak lebih panjang dari pembangkit hingga.</p>

  <h4>Poin bahasan</h4>
  <p>pertukaran satu vektor; koefisien tak nol; iterasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>daftar bebas panjang r dan pembangkit panjang n memberi r≤n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gantikan pembangkit dengan vektor bebas satu per satu → pilih koefisien tak nol → pertahankan span.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,0),(0,1),(1,1) tidak mungkin bebas pada ruang yang dibangun dua vektor.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian hanya oleh koefisien yang telah dibuktikan tak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dua arah pada Bab 6D dan pembatas dimensi kernel Bab 12. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Mengekstrak basis dari pembangkit</h3></summary>

  <p><strong>Catatan:</strong> Proses berhenti karena panjang daftar berkurang, bukan karena memilih vektor secara acak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghapus redundansi sampai tersisa basis.</p>

  <h4>Poin bahasan</h4>
  <p>daftar pembangkit hingga; penghapusan aman; berhenti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hapus vⱼ bila berada dalam span anggota lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih relasi nontrivial → isolasi satu vⱼ → hapus → ulangi sampai bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>dari (1,0,1),(0,1,1),(1,2,3) buang anggota ketiga.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil basis mungkin tidak tunggal; ruang span harus tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 3D dan lemma dependensi Bab 4B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Memperluas daftar bebas menjadi basis</h3></summary>

  <p><strong>Catatan:</strong> Penambahan harus menguji span, bukan hanya memilih vektor yang belum tercetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambah vektor di luar span sampai membangun ruang.</p>

  <h4>Poin bahasan</h4>
  <p>bebas awal; pembangkit hingga V; tambah terpilih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika v∉span(S), maka S∪(v) tetap bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan lemma penambahan → ambil dari pembangkit V yang belum terwakili → hentikan saat span V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,1,0) diperluas dengan (0,1,0),(0,0,1) menjadi basis ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>V berdimensi hingga untuk argumen algoritmik berhenti ini; hindari klaim keunikan pelengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar konstruksi pelengkap Bab 9C dan bukti rank–nullity Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Dimensi tidak bergantung basis</h3></summary>

  <p><strong>Catatan:</strong> Bukti ukuran yang sama harus mendahului penggunaan kata dimensi sebagai invariant.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan semua basis hingga mempunyai panjang sama.</p>

  <h4>Poin bahasan</h4>
  <p>dua arah pertukaran; invariant; dimensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dim(V)=|B| untuk basis hingga B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pakai B bebas dan C spanning untuk |B|≤|C| → balikkan peran → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P₂ mempunyai dimensi 3 baik memakai (1,t,t²) maupun (1,t−1,(t−1)²).</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi bukan daftar koefisien suatu vektor dan bukan ukuran entri objek semata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat klasifikasi isomorfisme pada Bab 16A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh medan dan kesamaan dimensi subruang</h3></summary>

  <p><strong>Catatan:</strong> Dua penggunaan angka dimensi dipisahkan agar kesimpulan tidak melompati hipotesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pernyataan dimensi yang memerlukan medan sama.</p>

  <h4>Poin bahasan</h4>
  <p>ℂ atas ℝ/ℂ; inklusi U≤V; dimensi hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dimℝℂ=2, dimℂℂ=1; U≤V dan dim U=dim V lebih kecil dari ∞ ⇒ U=V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan medan → gunakan perluasan basis → tolak subruang proper berdimensi sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ℝ·1≤ℂ atas ℝ berdimensi 1, bukan seluruh ℂ.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai kesamaan dimensi untuk mengidentikkan dua ruang yang tidak dalam relasi inklusi.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ruang berbeda menghasilkan isomorfisme, bukan kesamaan, pada Bab 16. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Batas dimensi hingga dan ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Pembatas derajat menjadi penyangkal umum tanpa membutuhkan deretan uji contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan 𝔽[t] tidak memiliki basis hingga.</p>

  <h4>Poin bahasan</h4>
  <p>derajat maksimum pembangkit hingga; pangkat berikut; ruang tak hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>span(p₁,…,pₙ) berderajat ≤d bila semua pᵢ berderajat ≤d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>andaikan pembangkit hingga → pilih batas d≥0 → tunjukkan tᵈ⁺¹ di luar span.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>span(1,t,t²) tidak memuat t³.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai teori basis tak hingga atau kardinal sebagai materi wajib.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa implikasi injektif⇔surjektif dibatasi pada Bab 12E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Koordinat relatif terhadap basis terurut</h2></summary>

<p><strong>Catatan:</strong> Membaca koefisien sebagai representasi yang bergantung urutan, bukan mengganti vektor dengan daftar angka tanpa label.</p>

  <details>
  <summary><h3>A. Definisi vektor koordinat terurut</h3></summary>

  <p><strong>Catatan:</strong> Label basis adalah bagian jawaban, bukan hiasan notasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis [v]B dari ekspansi unik.</p>

  <h4>Poin bahasan</h4>
  <p>basis terurut; koefisien kolom; label B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika B=(b₁,…,bₙ), v=Σcᵢbᵢ maka [v]B=(c₁,…,cₙ)ᵀ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan urutan B → cocokkan kombinasi → tulis kolom koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>B=((1,1),(1,−1)), v=(3,1) memberi [v]B=(2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat hanya untuk v∈V yang dibangun B; tanpa label basis dapat ambigu.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai saat mendefinisikan matriks transformasi Bab 13A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Rekonstruksi vektor dari koordinat</h3></summary>

  <p><strong>Catatan:</strong> Rekonstruksi memberikan pemeriksa langsung bagi hasil penyelesaian koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembalikan v melalui matriks kolom basis.</p>

  <h4>Poin bahasan</h4>
  <p>basis B di ℝⁿ; P_B; ukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v=P_B[v]B dengan P_B=[b₁ … bₙ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan kolom basis dengan koefisien → jumlahkan → cek target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P_B=[1,1;1,−1] mengirim (2,1) ke (3,1).</p>

  <h4>Batas Cakupan</h4>
  <p>P_B tidak disebut transformasi identik pada angka koordinat yang sama; inputnya berlabel B.</p>

  <h4>Keterkaitan</h4>
  <p>Invers P_B dan pergantian basis dibahas Bab 14A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Koordinat polinomial pada basis bergeser</h3></summary>

  <p><strong>Catatan:</strong> Perbedaan dua daftar tidak menandakan perbedaan polinomial yang direpresentasikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari koefisien pada basis bukan monomial.</p>

  <h4>Poin bahasan</h4>
  <p>ekspansi identitas; koefisien pangkat baku; urutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B=(1,t−1,(t−1)²) pada P₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>perluas Σcᵢbᵢ → samakan koefisien → selesaikan → kembangkan kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1+t²]B=(2,2,1), sedangkan [1+t²]E=(1,0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai pengambilan nilai pada satu titik sebagai pengganti identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 5B dan menyediakan kasus abstrak pergantian basis Bab 14E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Koordinat subruang berdimensi lebih kecil</h3></summary>

  <p><strong>Catatan:</strong> Panjang koordinat mencerminkan dimensi subruang, bukan banyak komponen ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan dimensi ruang ambien dari panjang koordinat relatif.</p>

  <h4>Poin bahasan</h4>
  <p>V≤ℝ³; basis dua anggota; v tiga komponen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B=((1,0,1),(0,1,1)) memberi [v]B∈ℝ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek v∈V → cari dua bobot → rekonstruksi tiga komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v=(2,3,5) memiliki [v]B=(2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks kolom B berukuran 3×2, tidak memiliki invers dua sisi biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Isomorfisme koordinat V≅ℝ² dirumuskan pada Bab 16C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Peta koordinat sebagai peta linear bijektif</h3></summary>

  <p><strong>Catatan:</strong> Pembaca dapat melihat informasi apa yang dijaga meski teori pemetaan belum seluruhnya dibangun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan κ_B:V→𝔽ⁿ memelihara operasi dan punya pembalik.</p>

  <h4>Poin bahasan</h4>
  <p>keunikan ekspansi; penjumlahan koefisien; rekonstruksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>κ_B(v)=[v]B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ekspansikan u,v → cocokkan au+bv → buktikan injektif dan surjektif dari basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk B=((1,1),(1,−1)), κ_B(3,1)=(2,1) dan κ_B⁻¹(2,1)=(3,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah linear dan isomorfisme dibuktikan formal pada Bab 10 dan 16; di sini struktur buktinya dipersiapkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model utama isomorfisme pada Bab 16A–C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Irisan, jumlah, dan rumus dimensi</h2></summary>

<p><strong>Catatan:</strong> Menghitung hubungan subruang melalui basis sambil membedakan jumlah dari gabungan.</p>

  <details>
  <summary><h3>A. Irisan subruang melalui syarat serentak</h3></summary>

  <p><strong>Catatan:</strong> Keanggotaan serentak memberi syarat lebih ketat, bukan menggabungkan daftar pembangkit begitu saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan irisan adalah subruang serta mencari basisnya.</p>

  <h4>Poin bahasan</h4>
  <p>dua keanggotaan; kendala gabungan; nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U∩W={v:v∈U dan v∈W}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan penutupan → gabungkan syarat → parameterkan → pilih basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(e₁,e₂),W=span(e₂,e₃) di ℝ³ mempunyai irisan span(e₂).</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua subruang berada pada ruang dan medan yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Irisan trivial menentukan jumlah langsung pada Bab 9A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Jumlah subruang dari gabungan pembangkit</h3></summary>

  <p><strong>Catatan:</strong> Semua arah ikut tersedia tetapi hubungan antaranggota tetap harus dihapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan U+W=span(B_U∪B_W).</p>

  <h4>Poin bahasan</h4>
  <p>kombinasi penjumlahan; pembangkit gabungan; redundansi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U+W={u+w:u∈U,w∈W}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis u,w sebagai kombinasi → gabungkan → buktikan dua inklusi → ekstrak basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(e₁,e₂),W=span(e₂,e₃) memberi U+W=ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Gabungan basis belum tentu bebas karena ada anggota bersama.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 3B dan ekstraksi basis Bab 6B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Irisan dari persamaan dua kombinasi</h3></summary>

  <p><strong>Catatan:</strong> Pemisahan koefisien dan objek mencegah salah ruang ambien dalam jawaban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung U∩W dari basis tanpa deskripsi kendala awal.</p>

  <h4>Poin bahasan</h4>
  <p>matriks kolom U,V; koefisien α,β; Uα=Vβ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[U −V](α,β)ᵀ=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan sistem koefisien → petakan kembali ke vektor irisan → buang nol/redundansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=[1,0;0,1;0,0], V=[0,0;1,0;0,1] menghasilkan irisan span(0,1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Basis ruang solusi koefisien tidak otomatis basis irisan sebelum dipetakan kembali.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik kernel formal akan tersedia pada Bab 11C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Pembuktian rumus dimensi jumlah</h3></summary>

  <p><strong>Catatan:</strong> Perhitungan ukuran mengikuti konstruksi basis yang nyata agar pengurangan irisan bermakna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dim(U+W)=dim U+dim W−dim(U∩W).</p>

  <h4>Poin bahasan</h4>
  <p>basis irisan; perluasan dua sisi; daftar gabungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U,W berdimensi hingga atas medan sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih basis irisan → perluas ke U dan W → buktikan gabungan dengan irisan sekali bebas dan spanning → hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2+2−1=3 untuk dua bidang koordinat pada Bab 8A.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tidak menyatakan dim(U∪W), karena gabungan belum tentu subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat jumlah langsung pada Bab 9A adalah kasus irisan berdimensi nol. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Perpotongan besar yang dipaksa dimensi</h3></summary>

  <p><strong>Catatan:</strong> Teori dapat memastikan keberadaan sebelum menghitung vektor irisan tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas dim(U∩W)≥dim U+dim W−dim V.</p>

  <h4>Poin bahasan</h4>
  <p>inklusi jumlah; batas ambient; keberadaan vektor tak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila U,W≤V dan dim V=5, dim U=dim W=3 maka dim irisan≥1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pakai dim(U+W)≤dim V → susun ulang rumus → tafsirkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>dua subruang berdimensi 3 dalam ℝ⁵ tidak dapat beririsan hanya di nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah bukan selalu nilai tepat; jangan menyatakan basis irisan tanpa data tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6E dan rumus Bab 8D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Jumlah yang tidak langsung dan banyak dekomposisi</h3></summary>

  <p><strong>Catatan:</strong> Arah yang tersedia pada dua sisi dapat dipindahkan tanpa mengubah hasil total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sumber ketidakunikan u+w.</p>

  <h4>Poin bahasan</h4>
  <p>irisan tak nol; pemindahan vektor bersama; keluarga dekomposisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila h∈U∩W, u+w=(u+h)+(w−h).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih h tak nol → bangun dua pasangan → cek keduanya sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>e₂=e₂+0=0+e₂ untuk U,W Bab 8A.</p>

  <h4>Batas Cakupan</h4>
  <p>Ini ketidakunikan pasangan komponen, bukan kegagalan mendefinisikan vektor jumlah.</p>

  <h4>Keterkaitan</h4>
  <p>Kebalikan sifat ini menjadi kriteria Bab 9B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Jumlah langsung dan pelengkap</h2></summary>

<p><strong>Catatan:</strong> Menyatukan dekomposisi unik, perluasan basis, dan proyeksi aljabar tanpa mengasumsikan ortogonalitas.</p>

  <details>
  <summary><h3>A. Definisi jumlah langsung internal</h3></summary>

  <p><strong>Catatan:</strong> Kedua syarat memastikan eksistensi dan keunikan secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan V=U⊕W melalui dua syarat.</p>

  <h4>Poin bahasan</h4>
  <p>V=U+W; U∩W={0}; ruang tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jumlah langsung berarti setiap v memiliki tepat satu pasangan u,w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek spanning jumlah → cek irisan nol → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ℝ³=span(e₁,e₂)⊕span(e₃).</p>

  <h4>Batas Cakupan</h4>
  <p>Irisan nol saja tidak cukup bila jumlah belum mencakup V.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 8A–B dan mendasari proyeksi Bab 9E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Ekuivalensi irisan nol dan dekomposisi unik</h3></summary>

  <p><strong>Catatan:</strong> Bukti dua arah memperlihatkan tepat letak syarat yang menghapus pilihan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kriteria keunikan pada U+W.</p>

  <h4>Poin bahasan</h4>
  <p>selisih dua dekomposisi; vektor irisan; nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u+w=u′+w′ ⇒ u−u′=w′−w∈U∩W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan irisan nol untuk arah maju → gunakan h+0=0+h untuk arah balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk sumbu x dan y, (3,2)=(3,0)+(0,2) secara unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya keunikan di U+W; untuk menyebut dekomposisi V perlu U+W=V.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai mekanisme ketidakunikan Bab 8F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Pelengkap ada tetapi tidak unik</h3></summary>

  <p><strong>Catatan:</strong> Banyak pilihan basis tambahan menghasilkan banyak cara membagi ruang yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun pelengkap lewat perluasan basis.</p>

  <h4>Poin bahasan</h4>
  <p>basis U; basis V; vektor tambahan; ruang pelengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V=U⊕W dengan W span vektor tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>perluas basis U → ambil span bagian baru → buktikan irisan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,0) di ℝ² mempunyai pelengkap span(0,1) maupun span(1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi hingga tidak menyatakan pelengkap ortogonal sebelum inner product dipilih.</p>

  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan pelengkap ortogonal yang unik relatif hasil kali dalam pada Bab 20A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi simetris dan antisimetris</h3></summary>

  <p><strong>Catatan:</strong> Rumus Buku 08 kini memperoleh makna dekomposisi ruang yang unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan M₂₂(ℝ)=Sym₂⊕Skew₂.</p>

  <h4>Poin bahasan</h4>
  <p>A=(A+Aᵀ)/2+(A−Aᵀ)/2; irisan nol; dimensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sᵀ=S,Kᵀ=−K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bangun dua komponen → cek sifat → buktikan irisan hanya nol → jumlahkan dimensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>rujuk S=(A+Aᵀ)/2 dan K=(A−Aᵀ)/2 dari Buku 08 Bab 5D; contoh baru A=[2,4;0,−1] memberi S=[2,2;2,−1] dan K=[0,2;−2,0]; latihan: buktikan Sym₂∩Skew₂={0} dan keunikan dekomposisi tanpa mengulang derivasi transpose.</p>

  <h4>Batas Cakupan</h4>
  <p>Medan ℝ, sehingga pembagian dua sah; tidak dibawa ke karakteristik dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan basis matriks Bab 5C dan proyeksi aljabar Bab 9E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Proyeksi aljabar sepanjang pelengkap</h3></summary>

  <p><strong>Catatan:</strong> Operasi dapat disebut proyeksi secara aljabar tanpa memakai panjang dan sudut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan p_U(u+w)=u dan menentukan kernel serta image.</p>

  <h4>Poin bahasan</h4>
  <p>dekomposisi unik; linearitas; idempoten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_U²=p_U, image=U, kernel=W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan well-defined dari keunikan → cek linearitas → baca kernel/image.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,0),W=span(1,1) memberi p_U(x,y)=(x−y,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi sepanjang pelengkap tidak selalu ortogonal atau bermatriks simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi kernel/image formal pada Bab 11; proyeksi ortogonal berbeda pada Bab 20C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Transformasi linear dan ruang peta</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan pelestarian operasi dan membangun peta melalui basis sebelum merepresentasikannya dengan matriks.</p>

  <details>
  <summary><h3>A. Definisi linearitas dua skalar</h3></summary>

  <p><strong>Catatan:</strong> Peta dipandang sebagai aturan pada objek, bukan hanya matriks yang sudah tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan T(au+bv)=aT(u)+bT(v).</p>

  <h4>Poin bahasan</h4>
  <p>domain; kodomain; medan sama; universalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T:V→W linear bila identitas berlaku untuk semua a,b,u,v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan domain/kodomain → substitusi kombinasi umum → pisahkan dua suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk T(x,y,z)=(x+y,y+z): T(au+bv)=(a(u₁+u₂)+b(v₁+v₂), a(u₂+u₃)+b(v₂+v₃))=aT(u)+bT(v), jadi T linear ℝ³→ℝ². Latihan ilustrasi (bukan bukti): hitung T(1,2,3)=(3,5) dan T(−1,2,0)=(1,2), lalu nyatakan mengapa dua uji angka saja tidak membuktikan linearitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Menguji beberapa pasangan saja tidak membuktikan linearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel dan image peta ini dipelajari pada Bab 11C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Nol dipertahankan tetapi tidak cukup</h3></summary>

  <p><strong>Catatan:</strong> Contoh sengaja memenuhi uji nol agar pembaca memeriksa syarat penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak kriteria T(0)=0 sebagai bukti linear.</p>

  <h4>Poin bahasan</h4>
  <p>syarat perlu; contoh nonlinear; homogenitas gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T linear ⇒ T(0)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan perlu → berikan peta bernilai nol di nol tetapi gagal tambah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(x)=x² mempunyai f(0)=0, namun f(1+1)=4≠2=f(1)+f(1).</p>

  <h4>Batas Cakupan</h4>
  <p>Satu kegagalan cukup menolak linearitas; peta afin bukan linear bila translasi tak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Strategi contoh tandingan kembali pada audit Bab 21E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi dan pengambilan koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Linearitas dapat muncul tanpa mengoperasikan turunan atau integral.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua jenis fungsional linear tanpa kalkulus.</p>

  <h4>Poin bahasan</h4>
  <p>p(c); koefisien; kodomain skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ev₁(a+bt+ct²)=a+b+c; coeff₂(p)=c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ekspansikan ap+bq → evaluasi/ambil koefisien → cocokkan kombinasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ev₁(1+2t+3t²)=6 dan coeff₂(1+2t+3t²)=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik evaluasi tetap dan berbeda peran dari koefisien bernama c.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi dua titik direpresentasikan pada Bab 13C; fungsional masuk ruang dual Bab 18. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Peta ditentukan nilai pada basis</h3></summary>

  <p><strong>Catatan:</strong> Kebebasan basis adalah alasan semua pilihan citra diizinkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekstensi linear ada dan unik.</p>

  <h4>Poin bahasan</h4>
  <p>basis; data citra bebas; ekspansi unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(Σcᵢbᵢ)=Σcᵢwᵢ ketika T(bᵢ)=wᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan keunikan ekspansi agar terdefinisi → buktikan linear → buktikan setiap ekstensi harus sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>B=((1,1),(1,−1)), T(b₁)=(2,0),T(b₂)=(0,3) memberi T(3,1)=(4,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Data pada pembangkit dependen harus mematuhi relasi; tidak bisa dipilih sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konstruksi matriks peta pada Bab 13A dan isomorfisme Bab 16A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Ruang L(V,W) dengan operasi titik demi titik</h3></summary>

  <p><strong>Catatan:</strong> Ruang baru beranggotakan fungsi, sehingga nolnya adalah peta nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan jumlah dan kelipatan peta linear tetap linear.</p>

  <h4>Poin bahasan</h4>
  <p>operasi pada keluaran; nol peta; domain/kodomain sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(S+T)(v)=S(v)+T(v), (aT)(v)=aT(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa linearitas kombinasi → buktikan aksioma diwarisi W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada ℝ², S(x,y)=(x,0),T(x,y)=(0,y), S+T=I.</p>

  <h4>Batas Cakupan</h4>
  <p>Komposisi berbeda dari penjumlahan; L(V,W) tidak selalu memiliki komposisi internal.</p>

  <h4>Keterkaitan</h4>
  <p>Dimensi L(V,W) dihitung pada Bab 13E dan kasus W=𝔽 memberi dual Bab 18A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Linear atas ℝ tetapi tidak atas ℂ</h3></summary>

  <p><strong>Catatan:</strong> Mempertahankan penjumlahan saja tidak mengunci jenis linearitas yang dimaksud.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketergantungan linearitas pada medan.</p>

  <h4>Poin bahasan</h4>
  <p>konjugasi; skalar i; homogenitas real.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K(z)=conj(z) pada ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan tambah dan skala real → uji skalar i → tolak ℂ-linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>K(i·1)=−i tetapi iK(1)=i.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai fungsi holomorfik, Cauchy–Riemann, atau analisis kompleks Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pembedaan medan Bab 1A dan dimensi Bab 6E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kernel, ruang hasil, dan serat</h2></summary>

<p><strong>Catatan:</strong> Menempatkan kernel di domain dan image di kodomain serta menghubungkan keduanya dengan himpunan prapeta.</p>

  <details>
  <summary><h3>A. Kernel sebagai subruang domain</h3></summary>

  <p><strong>Catatan:</strong> Arah yang hilang pada keluaran tetap merupakan objek dalam ruang masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker(T)={v:T(v)=0} subruang.</p>

  <h4>Poin bahasan</h4>
  <p>nol W; kombinasi; domain V.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ker(T)≤V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T(0)=0 → hitung T(au+bv) untuk u,v dalam kernel → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y,z)=(x+y,y+z) mempunyai arah kernel (1,−1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Vektor nol masukan dan keluaran dapat berbeda ukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel trivial menjadi kriteria injektif pada Bab 12C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Image sebagai subruang kodomain</h3></summary>

  <p><strong>Catatan:</strong> Bukti memakai saksi masukan, bukan menganggap setiap keluaran punya prapeta begitu saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan im(T)={T(v):v∈V} subruang.</p>

  <h4>Poin bahasan</h4>
  <p>preimage saksi; kombinasi keluaran; surjektivitas terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>im(T)≤W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil T(u),T(v) → gabungkan sebagai T(au+bv) → periksa nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y,z)=(x+y,y+z) mencapai (2,3) dari (2,0,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Im(T) tidak otomatis seluruh W; kodomain harus tetap dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Basis image dihitung Bab 11C dan surjektif ditentukan Bab 12D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Basis kernel dan image pada model koordinat</h3></summary>

  <p><strong>Catatan:</strong> Perhitungan warisan sekarang diikat pada dua jenis objek abstrak yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung basis dua ruang dengan keluaran yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>nullspace; kolom asli; bobot; ambient space.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[1,1,0;0,1,1] mewakili T:ℝ³→ℝ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan Ax=0 → ambil kolom asli independen untuk image → periksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ker=span(1,−1,1), im=ℝ² dengan basis (1,0),(0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom pivot diambil dari A asal, bukan sembarang kolom RREF.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Buku 07 dan menjadi contoh rank–nullity Bab 12A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Kernel evaluasi pada ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Contoh nonkoordinat langsung menunjukkan bahwa kernel bukan selalu daftar tuple sebelum basis dipilih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan polinomial yang hilang di dua titik tetap.</p>

  <h4>Poin bahasan</h4>
  <p>E:P₂→ℝ²; p(0),p(1); faktor t(t−1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E(a+bt+ct²)=(a,a+b+c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>set kedua nilai nol → a=0,b=−c → tulis basis kernel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ker E=span(t²−t), dan E(1+2t)=(1,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan teorema turunan; identitas koefisien cukup.</p>

  <h4>Keterkaitan</h4>
  <p>Matriks E dibangun pada Bab 13C dan quotient terkait Bab 17D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Serat kosong atau translasi kernel</h3></summary>

  <p><strong>Catatan:</strong> Bentuk solusi afin memperoleh bukti umum yang tidak bergantung pada eliminasi tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan T⁻¹({w})=v₀+ker(T) bila w tercapai.</p>

  <h4>Poin bahasan</h4>
  <p>satu prapeta; selisih; dua arah; bukan fungsi invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(v₀)=w ⇒ semua prapeta berbentuk v₀+k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tunjukkan T(v₀+k)=w → untuk v lain gunakan k=v−v₀ → jika tak tercapai serat kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T Bab 11A: serat (2,3)=(2,0,3)+s(1,−1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi prapeta himpunan tidak mengandaikan T bijektif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Buku 07 Bab 9 dan menyiapkan kelas quotient Bab 17. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teorema rank–nullity dan kriteria bijeksi</h2></summary>

<p><strong>Catatan:</strong> Membuktikan keseimbangan dimensi lewat perluasan basis kernel dan membatasi kesimpulan dimensi hingga.</p>

  <details>
  <summary><h3>A. Rank dan nullitas sebagai dimensi</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan angka tidak menyamakan himpunan kernel dan image.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan rank(T) dan nullity(T) tanpa menyamakan ruangnya.</p>

  <h4>Poin bahasan</h4>
  <p>dim kernel; dim image; angka dibanding objek.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rank(T)=dim im(T), nullity(T)=dim ker(T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari basis masing-masing → hitung panjangnya → sebut ruang ambien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T:ℝ³→ℝ² dengan matriks [1,1,0;0,1,1] memiliki rank 2,nullitas 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi matriks dari Buku 07 adalah representasi kasus peta setelah basis dipilih.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan jumlah kedua angka dibuktikan pada Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Bukti rank–nullity melalui basis kernel</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian harus menguji kebebasan citra, bukan hanya menghitung daftar yang membangun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dim V=dim ker T+dim im T.</p>

  <h4>Poin bahasan</h4>
  <p>perluasan basis; citra tambahan; bebas dan spanning.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika (k₁,…,k_r,v₁,…,v_s) basis V dengan k basis kernel, maka (Tv₁,…,Tv_s) basis image.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan span dari ekspansi → relasi citra memberi kombinasi v di kernel → independensi basis V mematikan koefisien → hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk contoh Bab 12A, 3=1+2.</p>

  <h4>Batas Cakupan</h4>
  <p>V berdimensi hingga; W boleh lebih besar, tetapi image tetap hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai perluasan basis Bab 6C dan mendasari klasifikasi Bab 12C–E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Injektif tepat ketika kernel trivial</h3></summary>

  <p><strong>Catatan:</strong> Kriteria objek nol lebih umum daripada uji determinan matriks persegi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan T satu-satu iff ker(T)={0}.</p>

  <h4>Poin bahasan</h4>
  <p>T(u)=T(v); selisih; nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(u)=T(v) iff u−v∈ker T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan linearitas pada selisih → dua arah → tafsirkan dim kernel nol pada kasus hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x,y,0) injektif dengan kernel {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Injektif tidak memerlukan dimensi hingga; ekuivalensi dengan angka dimensi memerlukan basis yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11A dan saksi gagal isomorfisme Bab 16E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Surjektif dan basis ruang hasil</h3></summary>

  <p><strong>Catatan:</strong> Satu rumus dapat memperoleh status onto berbeda karena himpunan target berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan T onto iff image sama dengan kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>target semua; span citra basis; dim W.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>im(T)=W, dan untuk W hingga setara rank(T)=dim W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa citra basis membangun W → cocokkan target → jangan ganti kodomain diam-diam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x,0) tidak onto ℝ² tetapi onto span(1,0) bila kodomain dipersempit.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengubah kodomain menghasilkan peta dengan spesifikasi berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai saat teorema isomorfisme pertama menuju image pada Bab 17E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Injektif dan surjektif pada dimensi sama</h3></summary>

  <p><strong>Catatan:</strong> Contoh batas memperjelas hipotesis yang menjadikan dua sifat berbeda ekuivalen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tiga syarat bijeksi setara untuk dim V=dim W lebih kecil dari ∞.</p>

  <h4>Poin bahasan</h4>
  <p>rank–nullity; dim sama; injektif⇔surjektif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T:V→W, dim V=dim W=n memberi satu-satu iff onto iff bijektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>mulai kernel nol atau rank n → gunakan teorema → tutup arah lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x+y,y) bijektif pada ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak diperluas ke ruang tak hingga; pada 𝔽[t], p↦tp injektif tetapi tidak onto.</p>

  <h4>Keterkaitan</h4>
  <p>Invers linear dibuktikan pada Bab 15D dan isomorfisme pada Bab 16A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Batas rank untuk komposisi</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan peta dapat menghilangkan informasi baru, bukan otomatis mempertahankan rank.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rank(S∘T)≤min(rank S,rank T).</p>

  <h4>Poin bahasan</h4>
  <p>image gabungan; restriksi S; kernel mungkin membesar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>im(ST)=S(im T)≤im S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan dua batas melalui pembangkit im T dan inklusi im S → buat contoh penurunan ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x,0),S(x,y)=(0,y) memberi ST=0, rank 0 lebih kecil dari 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang perantara harus cocok; argumen dimensi dibatasi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Dihitung sebagai produk matriks pada Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Matriks representasi transformasi</h2></summary>

<p><strong>Catatan:</strong> Menurunkan matriks dari citra basis dan memastikan koordinat domain/kodomain dilabeli berbeda.</p>

  <details>
  <summary><h3>A. Kolom sebagai koordinat citra basis</h3></summary>

  <p><strong>Catatan:</strong> Angka citra standar belum tentu angka kolom bila basis keluaran tidak standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun [T]C←B menurut definisi.</p>

  <h4>Poin bahasan</h4>
  <p>basis B domain; C kodomain; kolom j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M_C←B(T)=[ [Tb₁]C … [Tbₙ]C ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung citra tiap bⱼ → koordinatkan pada C → susun sebagai kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x+2y,y), B=((1,1),(1,−1)), C=((1,0),(1,1)) memberi M=[2,0;1,−1].</p>

  <h4>Batas Cakupan</h4>
  <p>Basis terurut dan medan sama; matriks berukuran dim W×dim V.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi dengan koordinat dibuktikan pada Bab 13B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Identitas evaluasi koordinat</h3></summary>

  <p><strong>Catatan:</strong> Diagram hitung harus selesai dengan rekonstruksi bila jawaban diminta sebagai objek semula.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan [T(v)]C=M_C←B(T)[v]B.</p>

  <h4>Poin bahasan</h4>
  <p>ekspansi v; linearitas T; rekonstruksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>setiap koefisien [v]B membobot kolom citra.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ekspansikan v → terapkan T → ambil koordinat C → cocokkan produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v=(3,1), [v]B=(2,1), M[2;1]=[4;1], dan T(v)=(5,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyamakan [T(v)]C=(4,1) dengan vektor standar T(v)=(5,1).</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 7B dan memeriksa pergantian basis Bab 14C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Matriks evaluasi dua titik pada P₂</h3></summary>

  <p><strong>Catatan:</strong> Jenis objek berbeda tidak menghalangi satu mekanisme representasi matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merepresentasikan peta antar jenis ruang berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>basis (1,t,t²); evaluasi 0 dan 1; matriks 2×3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E(p)=(p(0),p(1)) memiliki matriks [1,0,0;1,1,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>evaluasi setiap polinomial basis → susun kolom → cek pada p umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>koefisien (1,2,3) dikirim ke (1,6).</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang polinomial tidak dianggap sama literal dengan ℝ³; isomorfisme koefisien harus disebut.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel polinomial Bab 11D cocok dengan nullspace matriks ini. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Rank representasi dan pilihan basis</h3></summary>

  <p><strong>Catatan:</strong> Invariant dimensi bertahan meskipun entri dan label koordinat berganti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rank matriks representasi sama dengan rank peta.</p>

  <h4>Poin bahasan</h4>
  <p>koordinat linear bijektif; image berubah representasi; dim tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rank M_C←B(T)=dim im T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>peta koordinat mengirim image T ke Col(M) bijektif → gunakan basis → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>matriks [2,0;1,−1] pada Bab 13A berdet −2 sehingga rank 2, sama dengan T.</p>

  <h4>Batas Cakupan</h4>
  <p>Determinan hanya alat untuk contoh persegi, bukan definisi rank peta umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pemeriksa perubahan basis Bab 14F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Dimensi ruang semua transformasi</h3></summary>

  <p><strong>Catatan:</strong> Basis ruang peta menjelaskan mengapa seluruh entri matriks dapat dipilih bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun basis L(V,W) dari peta unit.</p>

  <h4>Poin bahasan</h4>
  <p>n basis domain; m basis kodomain; mn peta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Eᵢⱼ(b_k)=δⱼₖcᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan setiap T kombinasi peta unit → baca koefisien melalui citra basis → simpulkan bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>dim L(P₂,ℝ²)=2·3=6.</p>

  <h4>Batas Cakupan</h4>
  <p>V,W hingga dan medan sama; ini bukan dimensi salah satu peta tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus W=𝔽 dipakai untuk dimensi dual pada Bab 18B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pergantian basis dan diagram koordinat</h2></summary>

<p><strong>Catatan:</strong> Menurunkan arah konversi serta rumus dua basis tanpa mengambil diagonalisasi atau bentuk kanonik.</p>

  <details>
  <summary><h3>A. Matriks transisi sebagai koordinat basis lama</h3></summary>

  <p><strong>Catatan:</strong> Arah konversi harus dapat dibaca dari persamaan, bukan tebakan posisi subskrip.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun P_C←B yang mengubah koordinat B ke C.</p>

  <h4>Poin bahasan</h4>
  <p>kolom [bⱼ]C; identitas objek; arah panah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[v]C=P_C←B[v]B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>koordinatkan bⱼ pada C → susun kolom → uji satu vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>B=((1,1),(1,−1)), C=((1,0),(1,1)) memberi P=[0,2;1,−1].</p>

  <h4>Batas Cakupan</h4>
  <p>P merepresentasikan identitas pada objek dengan dua basis, bukan perpindahan geometris vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 7 dan menyiapkan komposisi transisi Bab 14B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Invers dan komposisi matriks transisi</h3></summary>

  <p><strong>Catatan:</strong> Kembali ke objek yang sama menyediakan tes arah yang kuat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan transisi balik dan transisi berantai.</p>

  <h4>Poin bahasan</h4>
  <p>kembali ke basis awal; urutan; identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P_B←C=P_C←B⁻¹; P_D←B=P_D←C P_C←B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan keunikan koordinat untuk identitas → verifikasi produk → buktikan umum pada setiap vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P=[0,2;1,−1] mempunyai invers [1/2,1;1/2,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Semua basis bagi ruang yang sama; dimensi tidak berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan invers Buku 08 dan menjelaskan diagram Bab 14D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Mengubah basis domain dan kodomain sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Penurunan dari arah panah mencegah rumus konjugasi dipakai tanpa hipotesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan M_baru=S⁻¹M_lama R.</p>

  <h4>Poin bahasan</h4>
  <p>R mengirim koordinat domain baru ke lama; S mengirim koordinat kodomain baru ke lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[v]B_lama=R[v]B_baru, [w]C_lama=S[w]C_baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis rantai koordinat → substitusi dua relasi → isolasi keluaran baru → cek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M_lama=[1,2;0,1], R=[1,1;1,−1], S=[1,1;0,1] memberi M_baru=[2,0;1,−1].</p>

  <h4>Batas Cakupan</h4>
  <p>R,S dapat berbeda; jangan memakai rumus satu basis otomatis pada dua ruang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 13B dan menjadi dasar kasus operator pada Bab 14D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Operator dengan basis sama di dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan ruang memungkinkan satu basis dipakai untuk masukan dan keluaran, bukan alasan menukar urutan faktor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan representasi satu operator dalam basis lain.</p>

  <h4>Poin bahasan</h4>
  <p>endomorfisme; domain=kodomain; P satu transisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila [v]lama=P[v]baru, M_baru=P⁻¹M_lama P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan rumus dua ruang dengan R=S=P → cek aksi pada vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M_lama=[1,2;0,1], P=[1,1;1,−1] memberi M_baru=[2,−1;1,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya perubahan representasi umum; tidak mencari eigenbasis, diagonalisasi atau bentuk kanonik.</p>

  <h4>Keterkaitan</h4>
  <p>Materi eigen yang memilih basis khusus ditunda ke Buku 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Pergantian basis polinomial tanpa turunan</h3></summary>

  <p><strong>Catatan:</strong> Basis nonkoordinat memperlihatkan bahwa rumus transisi bukan hanya cerita sumbu bidang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun transisi monomial dan basis bergeser.</p>

  <h4>Poin bahasan</h4>
  <p>ekspansi koefisien; tiga kolom; matriks segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B=(1,t−1,(t−1)²), E=(1,t,t²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ekspansikan tiga anggota B → susun P_E←B → uji polinomial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P=[1,−1,1;0,1,−2;0,0,1] mengirim (2,2,1) ke (1,0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai Taylor atau perubahan variabel integral.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5B dan Bab 7C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Audit invariant dan arah transisi</h3></summary>

  <p><strong>Catatan:</strong> Contoh kedua dipilih agar kesalahan yang tertutup kebetulan contoh pertama dapat terdeteksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi rumus terbalik lewat rekonstruksi dan rank.</p>

  <h4>Poin bahasan</h4>
  <p>rank tetap; domain/kodomain; nilai keluaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P_balik P=I dan rank M_baru=rank M_lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek produk balik → uji koordinat satu vektor → buktikan rank umum dari isomorfisme koordinat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v=(3,1) mempunyai [v]B=(2,1), [v]C=(2,1); gunakan juga v=(1,0) dengan [v]B=(1/2,1/2), [v]C=(1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Satu vektor dapat kebetulan memberi angka sama pada dua basis; jangan menjadikannya satu-satunya uji.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai rank representasi Bab 13D dan diagram Bab 14A–C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Komposisi, restriksi, dan invers linear</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan operasi pada peta dengan representasi serta memastikan domain setiap komposisi benar.</p>

  <details>
  <summary><h3>A. Komposisi linear dengan ruang perantara cocok</h3></summary>

  <p><strong>Catatan:</strong> Titik perantara membantu memeriksa tipe sebelum menghitung nilai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan S∘T linear dan urutan aksi benar.</p>

  <h4>Poin bahasan</h4>
  <p>T:U→V; S:V→W; kanan lebih dahulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(S∘T)(u)=S(T(u)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan linearitas T lalu S pada kombinasi umum → cocokkan kodomain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x+y,y), S(a,b)=a−b memberi ST(x,y)=x.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus S dan T yang tampak cocok belum cukup bila domain/kodomain tidak sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Matriks komposisinya diperoleh pada Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Matriks komposisi dan basis perantara yang sama</h3></summary>

  <p><strong>Catatan:</strong> Ukuran angka dapat cocok meskipun label basis salah, sehingga kedua syarat perlu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan M_D←B(ST)=M_D←C(S)M_C←B(T).</p>

  <h4>Poin bahasan</h4>
  <p>basis C yang sama di tengah; kolom; evaluasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>produk matriks mengikuti urutan komposisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan identitas koordinat dua kali → gabungkan → uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T=[1,1;0,1], S=[1,−1] memberi ST=[1,0] pada basis standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika basis perantara berbeda, sisipkan transisi; tidak langsung mengalikan dua matriks berlabel tak cocok.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 13B dan transisi Bab 14A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Restriksi peta pada subruang</h3></summary>

  <p><strong>Catatan:</strong> Pembatasan domain dapat mengubah kernel dan sifat bijeksi walaupun rumus sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk T|U dan menguji apakah image masuk ruang target yang dipilih.</p>

  <h4>Poin bahasan</h4>
  <p>domain dipersempit; kodomain tetap atau diperjelas; linearitas warisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T|U:U→W linear bila U≤V dan T:V→W linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>batasi input → cek keluaran → gunakan linearitas diwarisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x+y,y), U=span(1,0) menghasilkan image span(1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan setiap subruang dipetakan ke dirinya sendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu membaca syarat peta quotient pada Bab 17C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Invers fungsi bijektif otomatis linear</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan linearitas pembalik menutup celah definisi isomorfisme.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pembalik T linear tanpa mengasumsikannya.</p>

  <h4>Poin bahasan</h4>
  <p>preimage unik; linearitas T; identitas dua sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T bijektif linear memberi T⁻¹(au+bv)=aT⁻¹u+bT⁻¹v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih prapeta x,y → terapkan T pada ax+by → gunakan keunikan prapeta → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x+y,y) memiliki invers (a,b)↦(a−b,b).</p>

  <h4>Batas Cakupan</h4>
  <p>T harus bijektif; notasi prapeta himpunan pada Bab 11E tidak sama dengan inverse fungsi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam kriteria isomorfisme Bab 16A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Kernel komposisi dan relasi citra</h3></summary>

  <p><strong>Catatan:</strong> Ruang yang dimatikan tahap kedua dapat berasal dari keluaran tidak nol tahap pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker(ST)=T⁻¹(ker S).</p>

  <h4>Poin bahasan</h4>
  <p>prapeta subruang; inklusi ker T; syarat lebih besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ST(u)=0 iff T(u)∈ker S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uraikan definisi → buktikan dua arah → tentukan kapan kernel membesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=(x,0), S(a,b)=b memberi ST=0 sehingga kernel ℝ², lebih besar dari ker T=span(0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak selalu ker(ST)=ker T; kesamaan perlu kondisi tambahan pada S di im T.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas rank komposisi Bab 12F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Isomorfisme dan klasifikasi dimensi hingga</h2></summary>

<p><strong>Catatan:</strong> Membedakan kesamaan objek dari kesamaan struktur dan membangun peta pembanding yang eksplisit.</p>

  <details>
  <summary><h3>A. Definisi dan konstruksi isomorfisme dari basis</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme mengkodekan operasi yang dijaga, bukan sekadar banyak elemen himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pemetaan basis ke basis memberi bijeksi linear.</p>

  <h4>Poin bahasan</h4>
  <p>dua ruang atas medan sama; urutan; ekstensi unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(bᵢ)=cᵢ untuk dua basis panjang n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan ekstensi linear → kirim basis balik → cek dua komposisi identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P₁→ℝ², a+bt↦(a,b) adalah isomorfisme.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak perlu objek kedua identik literal dengan objek pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10D dan pembalik linear Bab 15D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Konstruksi konkret membedakan pernyataan ada dari pilihan peta tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi korespondensi P₂ dengan 𝔽³.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien baku; linear; invers rekonstruksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ(a+bt+ct²)=(a,b,c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan linear → kernel nol → setiap tuple punya polinomial → tulis invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1+2t+3t² berpasangan dengan (1,2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Memilih basis lain menghasilkan isomorfisme koordinat lain; tidak ada identifikasi koefisien bebas basis.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 7C dan mewakili prinsip dimensi Bab 16D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Subruang ambien besar isomorfik ke koordinat kecil</h3></summary>

  <p><strong>Catatan:</strong> Besar representasi ambien tidak sama dengan dimensi intrinsik ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun isomorfisme bidang z=x+y dengan ℝ².</p>

  <h4>Poin bahasan</h4>
  <p>dua koefisien; batas subruang; rekonstruksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ(x,y,x+y)=(x,y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan linear dan dua arah → tulis invers (a,b)↦(a,b,a+b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Φ(2,3,5)=(2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim ℝ³ isomorfik ℝ²; domain hanya subruang berdimensi dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan basis bidang Bab 5A dan koordinat Bab 7D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi ruang hingga oleh dimensi</h3></summary>

  <p><strong>Catatan:</strong> Teorema menyatakan keberadaan peta, tetapi tugas tetap dapat meminta pilihan peta eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan V≅W iff dim V=dim W untuk medan sama dan dimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>citra basis; ekstensi basis ke basis; dua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dimensi invariant di bawah isomorfisme.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>isomorfisme mengirim basis ke basis → panjang sama; jika panjang sama bangun peta Bab 16A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P₂ dan Sym₂(ℝ) isomorfik karena sama berdimensi 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan dimensi bukan kesamaan literal; medan sama wajib dan contoh harus menyebutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi antara polinomial dan matriks dipakai pada Bab 21B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Saksi ketidakisomorfikan dan peta yang salah</h3></summary>

  <p><strong>Catatan:</strong> Dua jenis penolakan ini memerlukan alasan yang berbeda dan tidak boleh dicampur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tidak ada isomorfisme dari satu kandidat gagal.</p>

  <h4>Poin bahasan</h4>
  <p>dimensi berbeda; kernel kandidat; onto; klaim global.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V≇W bila dimensi hingga berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek dimensi → jika sama audit peta tertentu → jangan simpulkan tidak ada peta hanya dari satu kegagalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P₂≇ℝ², tetapi T:ℝ²→ℝ²,T(x,y)=(x,0) gagal meski kedua ruang isomorfik.</p>

  <h4>Batas Cakupan</h4>
  <p>Gagal satu kandidat tidak menolak keberadaan kandidat lain.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 12C–D dan klasifikasi Bab 16D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Isomorfisme memindahkan subruang dan basis</h3></summary>

  <p><strong>Catatan:</strong> Struktur bagian dapat dipindahkan sesudah pembalik yang sah tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan T(U) subruang dengan basis citra bila T isomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>linearitas; injektif; dimensi; struktur diwariskan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila (uᵢ) basis U, maka (Tuᵢ) basis T(U).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan spanning citra → tarik relasi nol melalui injektivitas → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Φ:P₂→ℝ³ mengirim span(1,t²) ke span(e₁,e₃).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan setiap peta linear mempertahankan independensi; injektivitas diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penalaran quotient Bab 17 dan basis dual Bab 18. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 8 (Linear Transformations), ditopang Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Ruang quotient dan isomorfisme pertama</h2></summary>

<p><strong>Catatan:</strong> Memberi pengayaan yang menjelaskan hilangnya arah kernel melalui kelas ekuivalensi, bukan sekadar kesamaan angka dimensi.</p>

  <details>
  <summary><h3>A. Kelas v+U dan kesamaan kelas</h3></summary>

  <p><strong>Catatan:</strong> Menyebut kelas secara eksplisit menghindari salah memilih satu wakil sebagai seluruh elemen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan quotient sebagai himpunan kelas, bukan subset pilihan wakil.</p>

  <h4>Poin bahasan</h4>
  <p>U≤V; v−w∈U; nol quotient.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v+U=w+U iff v−w∈U; nolnya U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan relasi ekuivalensi → deskripsikan kelas → identifikasi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,0) pada ℝ² membuat (2,3)+U=(0,3)+U.</p>

  <h4>Batas Cakupan</h4>
  <p>Elemen V/U adalah kelas; wakil tidak unik dan bukan koordinat baru otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Operasi quotient dibuktikan terdefinisi pada Bab 17B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Operasi quotient yang tidak bergantung wakil</h3></summary>

  <p><strong>Catatan:</strong> Penutupan U tepat menjadi alasan pilihan wakil tidak memengaruhi hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan penjumlahan dan skalar pada kelas sah.</p>

  <h4>Poin bahasan</h4>
  <p>perubahan wakil oleh U; penutupan; operasi warisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(v+U)+(w+U)=(v+w)+U, a(v+U)=av+U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ubah wakil v+u,w+u′ → tunjukkan selisih hasil tetap di U → warisi aksioma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk U=span(1,0), (2,3)+U ditambah (4,1)+U menghasilkan (0,4)+U.</p>

  <h4>Batas Cakupan</h4>
  <p>Harus membuktikan kedua operasi well-defined sebelum memakai aksioma quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Peta turun pada Bab 17C memakai mekanisme yang sama. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Peta turun melalui quotient</h3></summary>

  <p><strong>Catatan:</strong> Syarat mematikan U adalah uji inti, bukan tambahan opsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan syarat agar T(v+U)=T(v) terdefinisi.</p>

  <h4>Poin bahasan</h4>
  <p>U⊆ker T; keluaran sama; pemfaktoran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T̄:V/U→W, T̄(v+U)=T(v) ada iff U≤ker T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan v dan v+u → buktikan perlu dan cukup → cek linearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(x,y)=y turun melalui U=span(1,0), tetapi T(x,y)=x tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Kodomain tetap W; jangan menjamin bijektif hanya karena peta turun ada.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke U=ker T pada Bab 17E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Dimensi quotient dari basis yang diperluas</h3></summary>

  <p><strong>Catatan:</strong> Dimensi quotient menghitung arah yang masih dibedakan setelah U dihapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dim(V/U)=dim V−dim U.</p>

  <h4>Poin bahasan</h4>
  <p>basis U; vektor tambahan; kelas tambahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila basis V=(u₁,…,u_r,v₁,…,v_s), basis quotient=(v₁+U,…,v_s+U).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan span kelas → relasi kelas nol berarti kombinasi v masuk U → gunakan basis V untuk independensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P₂/ker E untuk E(p)=(p(0),p(1)) berdimensi 3−1=2.</p>

  <h4>Batas Cakupan</h4>
  <p>V hingga; basis kelas U sendiri adalah nol sehingga tidak ikut basis quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 6C dan kernel evaluasi Bab 11D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Teorema isomorfisme pertama dengan peta eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Peta eksplisit memberi informasi lebih kuat daripada kebetulan dua ruang berdimensi sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan V/ker T≅im T.</p>

  <h4>Poin bahasan</h4>
  <p>well-defined; linear; injektif; onto image.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T̃(v+ker T)=T(v) dengan kodomain im T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan Bab 17C → kernel kelas nol → setiap elemen image memiliki wakil → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E:P₂→ℝ² memberi P₂/span(t²−t)≅ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengganti kodomain dengan seluruh W kecuali T onto W; bukti tidak perlu dimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 11, Bab 12 dan konstruksi quotient Bab 17A–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ruang dual, basis dual, dan annihilator</h2></summary>

<p><strong>Catatan:</strong> Memperlakukan pembaca koefisien sebagai vektor fungsi serta membedakannya dari identifikasi berbasis inner product.</p>

  <details>
  <summary><h3>A. Fungsional linear dan ruang dual</h3></summary>

  <p><strong>Catatan:</strong> Skalar hasil evaluasi tidak berarti fungsional itu sendiri adalah skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan V* sebagai L(V,𝔽).</p>

  <h4>Poin bahasan</h4>
  <p>keluaran skalar; operasi titik demi titik; nol fungsional.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V*={f:V→𝔽 linear}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan penutupan operasi → bandingkan vektor dan fungsional → evaluasi contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(x,y)=2x−y memberi f(3,1)=5.</p>

  <h4>Batas Cakupan</h4>
  <p>Dual aljabar; tidak ada asumsi inner product atau kontinuitas.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai L(V,W) Bab 10E dan menyediakan basis dual Bab 18B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>B. Basis dual sebagai pembaca koefisien</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi pada anggota basis membuat koefisien relasi fungsional terbaca satu per satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun bⁱ dengan bⁱ(bⱼ)=δᵢⱼ.</p>

  <h4>Poin bahasan</h4>
  <p>basis terurut; ekstensi linear; koordinat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bⁱ(Σcⱼbⱼ)=cᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tentukan nilai pada basis → perluas → buktikan bebas dan spanning setiap f dari f(bⱼ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>B=((1,1),(1,−1)) memberi b¹(x,y)=(x+y)/2,b²(x,y)=(x−y)/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Finite-dimensional; basis dual bergantung basis awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10D dan matriks inverse basis Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>C. Matriks dual sebagai transpose</h3></summary>

  <p><strong>Catatan:</strong> Transpose memiliki makna konseptual sebagai menarik pembaca keluaran ke pembaca masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan [T*]B*←C*=[T]C←Bᵀ.</p>

  <h4>Poin bahasan</h4>
  <p>arah berbalik; T*(f)=f∘T; evaluasi basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T*:W*→V*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>evaluasi T*(cⁱ) pada bⱼ → baca entri matriks → cocokkan transpose.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M=[1,1,0;0,1,1] memberi Mᵀ=[1,0;1,1;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Ini dual aljabar, bukan adjoint Hermitian; basis dual harus cocok.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan transpose Buku 08 Bab 5 dengan komposisi Bab 15. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>D. Annihilator subruang dan dimensinya</h3></summary>

  <p><strong>Catatan:</strong> Pernyataan mematikan U tidak memerlukan pilihan panjang dan sudut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung U°={f:f(U)=0} dalam V*.</p>

  <h4>Poin bahasan</h4>
  <p>basis U diperluas; pembaca tambahan; dimensi hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dim U°=dim V−dim U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>perluas basis U → pilih fungsional dual untuk vektor tambahan → buktikan basis annihilator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,1,0)≤ℝ³: tulis fungsional umum f_{a,b,c}(x,y,z)=ax+by+cz; syarat f(1,1,0)=a+b=0 memberi b=−a, jadi U°={f_{a,−a,c} : a,c∈ℝ} berdimensi 2. Tripel (a,−a,c) di sini adalah koordinat fungsional pada basis dual standar, bukan vektor ortogonal di ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Anggota U° adalah fungsional, bukan otomatis vektor ortogonal dalam V.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan komplemen ortogonal pada Bab 20A setelah inner product tersedia. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>E. Dual ganda dan evaluasi alami</h3></summary>

  <p><strong>Catatan:</strong> Identifikasi ke dual ganda berbeda dari memilih pasangan basis untuk dual pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan v↦(f↦f(v)) isomorfisme ketika V hingga.</p>

  <h4>Poin bahasan</h4>
  <p>V; injektif dari pembaca koordinat; dimensi sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J(v)(f)=f(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan linear → jika semua f(v)=0 gunakan basis dual untuk v=0 → samakan dimensi untuk onto.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>V=ℝ²,v=(3,1),f(x,y)=2x−y memberi J(v)(f)=5.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyatakan J onto bagi semua ruang tak hingga; tidak menyamakan V≅V* secara kanonik tanpa struktur tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 18B dan kriteria bijeksi Bab 12E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

  <details>
  <summary><h3>F. Irisan annihilator dan jumlah subruang</h3></summary>

  <p><strong>Catatan:</strong> Identitas menukar operasi jumlah objek dengan irisan pembaca yang menolkan objek tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (U+W)°=U°∩W°.</p>

  <h4>Poin bahasan</h4>
  <p>f mematikan dua bagian; dua inklusi; linearitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(u+w)=f(u)+f(w).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nol pada jumlah ⇒ nol masing-masing dengan komponen lain nol → arah balik dari linearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(e₁),W=span(e₂) pada ℝ³ memberi annihilator jumlah span(e₃*).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan tanda ° dengan ⊥ sebelum inner product ditetapkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 8B dan definisi Bab 18D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces).</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bekal hasil kali dalam real dan ortogonalitas</h2></summary>

<p><strong>Catatan:</strong> Menambah struktur pengukuran secara eksplisit sebagai bekal Buku 11, bukan menganggapnya melekat pada semua ruang vektor.</p>

  <details>
  <summary><h3>A. Aksioma hasil kali dalam real</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali dalam adalah pilihan struktur tambahan yang dapat berbeda pada ruang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bilinear, simetris dan positif definit.</p>

  <h4>Poin bahasan</h4>
  <p>dua masukan; nilai skalar; positif untuk v≠0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨u,v⟩ linear tiap masukan, ⟨u,v⟩=⟨v,u⟩, ⟨v,v⟩ lebih besar dari 0 untuk v≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan rumus → verifikasi tiga sifat → tunjukkan nol hanya untuk v=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>⟨(x,y),(a,b)⟩=2xa+yb memberi ⟨(1,2),(3,4)⟩=14.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini real; rumus kompleks memerlukan konjugasi dan dipetakan sebagai prasyarat lanjutan Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Memisahkan annihilator Bab 18D dari ortogonalitas Bab 20A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>B. Norma dan ortogonalitas dari hasil kali dalam</h3></summary>

  <p><strong>Catatan:</strong> Pilihan rumus menentukan ukuran, sehingga panjang tidak boleh dibaca hanya dari tampilan koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan panjang dan tegak lurus tanpa mengandaikan basis standar.</p>

  <h4>Poin bahasan</h4>
  <p>norma kuadrat; nilai nol; sudut tidak wajib.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>‖v‖²=⟨v,v⟩ dan u⊥v iff ⟨u,v⟩=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung hasil kali dalam → periksa norma → bedakan vektor nol dari ortogonalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada dot standar, (3,4) bernorma 5 dan (1,1)⊥(1,−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai bilinear tak definit sebagai inner product; norma nol harus memaksa v=0.</p>

  <h4>Keterkaitan</h4>
  <p>Normalisasi dan Gram–Schmidt memakai norma ini pada Bab 19E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>C. Cauchy–Schwarz dan tanda positif</h3></summary>

  <p><strong>Catatan:</strong> Bukti ketaksamaan menjadi latihan membedakan kasus nol sebelum pembagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan |⟨u,v⟩|²≤‖u‖²‖v‖².</p>

  <h4>Poin bahasan</h4>
  <p>kasus v=0; norma kuadrat tidak negatif; proyeksi satu arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0≤‖u−(⟨u,v⟩/‖v‖²)v‖² untuk v≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pisahkan v=0 → perluas kuadrat → susun ulang → sebut syarat kesamaan dependen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>u=(1,2),v=(2,1): 16≤25.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian oleh norma kuadrat hanya bila v≠0; tidak mengambil teori norma umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang interpretasi ortogonal Bab 20 tanpa analisis numerik kondisi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>D. Koordinat terhadap basis ortogonal</h3></summary>

  <p><strong>Catatan:</strong> Koefisien diperoleh melalui struktur pengukuran yang kini sudah dinyatakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan koefisien ⟨v,uᵢ⟩/⟨uᵢ,uᵢ⟩.</p>

  <h4>Poin bahasan</h4>
  <p>basis ortogonal nonnol; pembaca koefisien; ortonormal khusus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v=Σcᵢuᵢ memberi cᵢ=⟨v,uᵢ⟩/‖uᵢ‖².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil hasil kali dalam dengan uᵢ → hapus suku silang → bagi normanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>u₁=(1,1),u₂=(1,−1),v=(3,1) memberi koefisien (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tidak berlaku langsung untuk basis tidak ortogonal; v harus di span untuk ekspansi lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan pembaca basis dual Bab 18B dan proyeksi Bab 20B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>E. Gram–Schmidt dan normalisasi yang sah</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian nonnol adalah syarat algoritme, bukan detail yang dapat dilewati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun basis ortogonal dari daftar bebas.</p>

  <h4>Poin bahasan</h4>
  <p>kurangi komponen terdahulu; nonnol; span prefiks sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>uₖ=vₖ−Σⱼ lebih kecil dari ₖ(⟨vₖ,uⱼ⟩/‖uⱼ‖²)uⱼ lalu eₖ=uₖ/‖uₖ‖.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan ortogonal dan span tiap prefiks → uₖ≠0 dari independensi → normalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v₁=(1,1,0),v₂=(1,0,1) memberi u₂=(1/2,−1/2,1), ‖u₂‖²=3/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila input dependen, residu nol tidak boleh dinormalisasi; QR numerik/SVD tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 4A, Bab 19D dan menyediakan basis untuk dekomposisi Bab 20. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Komplemen dan proyeksi ortogonal</h2></summary>

<p><strong>Catatan:</strong> Menafsirkan dekomposisi ruang melalui hasil kali dalam yang telah dipilih serta membedakannya dari pelengkap aljabar umum.</p>

  <details>
  <summary><h3>A. Komplemen ortogonal sebagai subruang</h3></summary>

  <p><strong>Catatan:</strong> Kuantor semua u dapat diganti pengujian basis setelah linearitas dibuktikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan U⊥={v:⟨v,u⟩=0 untuk semua u∈U} subruang.</p>

  <h4>Poin bahasan</h4>
  <p>semua anggota U; basis cukup; ukuran ambien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U⊥≤V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan bilinear untuk penutupan → cukup uji basis U → selesaikan kendala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,1,0) di ℝ³ dengan dot standar memberi U⊥={(a,−a,c)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi sama bentuknya dengan annihilator koordinat tetapi jenis objek berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 18D sebagai perbandingan, bukan identifikasi otomatis. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>B. Proyeksi dari basis ortogonal</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dua syarat memberi alasan proyeksi benar tanpa menebak titik terdekat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan p_U(v)=Σ⟨v,uᵢ⟩uᵢ/‖uᵢ‖².</p>

  <h4>Poin bahasan</h4>
  <p>keluaran dalam U; residual ortogonal; basis nonnol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v−p_U(v)∈U⊥.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bentuk jumlah → cek keanggotaan U → uji residual pada setiap basis → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=span(1,1,0),v=(3,1,2) memberi p=(2,2,0), residual=(1,−1,2).</p>

  <h4>Batas Cakupan</h4>
  <p>U berdimensi hingga dan basis ortogonal tersedia; tidak menggunakan rumus ini untuk basis umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Gram–Schmidt Bab 19E dan menyediakan dekomposisi Bab 20D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>C. Peta proyeksi ortogonal dan idempoten</h3></summary>

  <p><strong>Catatan:</strong> Jenis proyeksi harus dibuktikan, bukan disimpulkan dari satu identitas kuadrat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kernel dan image dari proyeksi yang dipilih.</p>

  <h4>Poin bahasan</h4>
  <p>linear; p²=p; im U; ker U⊥.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>matriks p untuk garis (1,1) ialah (1/2)[1,1;1,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan linear dari formula → p identitas pada U → karakterisasi kernel dari residual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(3,1)=(2,2), p²=p.</p>

  <h4>Batas Cakupan</h4>
  <p>Idempoten saja tidak menjamin ortogonal; proyeksi Bab 9E menjadi pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9E, Bab 11 dan Bab 20B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi V=U⊕U⊥ pada dimensi hingga</h3></summary>

  <p><strong>Catatan:</strong> Positif definit membuat pelengkap ortogonal unik sesudah struktur pengukuran ditetapkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan eksistensi dan keunikan komponen ortogonal.</p>

  <h4>Poin bahasan</h4>
  <p>v=p(v)+(v−p(v)); irisan nol; positif definit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila V real hingga dengan inner product, V=U⊕U⊥.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan formula proyeksi untuk jumlah → w di irisan memiliki ⟨w,w⟩=0 → simpulkan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(3,1,2)=(2,2,0)+(1,−1,2) untuk U Bab 20B.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengklaim dekomposisi setiap subruang pada ruang inner product tak hingga tanpa hipotesis tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pelengkap aljabar tak unik Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>E. Dimensi komplemen dan ortogonal ganda</h3></summary>

  <p><strong>Catatan:</strong> Hasil dimensi mengikuti struktur yang sudah dibuktikan, bukan menjadi tebakan untuk mengganti bukti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dim U⊥=dim V−dim U dan (U⊥)⊥=U.</p>

  <h4>Poin bahasan</h4>
  <p>jumlah langsung; inklusi; dimensi sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V hingga, inner product real tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung dari dekomposisi → buktikan U⊆(U⊥)⊥ → bandingkan dimensi → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U garis dalam ℝ³ memberi dim U⊥=2 dan dim (U⊥)⊥=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan dimensi baru menyimpulkan kesamaan setelah inklusi tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 6E dan Bab 20D; bekal teori spektral tetap dilanjutkan di Buku 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan ortogonalitas bergantung struktur</h3></summary>

  <p><strong>Catatan:</strong> Struktur tambahan yang berubah dapat mengubah proyeksi tanpa mengubah ruang vektornya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pelengkap untuk dua hasil kali dalam.</p>

  <h4>Poin bahasan</h4>
  <p>dot standar; bobot positif; fungsional nol berubah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pada ⟨(x,y),(a,b)⟩₂=2xa+yb, ortogonal (1,1) memenuhi 2x+y=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis rumus terpilih → uji vektor → jangan pakai hasil dot standar begitu saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,−1) ortogonal (1,1) untuk dot standar, tetapi hasil kali dalam berbobotnya 1; (1,−2) ortogonal berbobot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengidentikkan inner product berbobot dengan perubahan medan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perbedaan dual aljabar Bab 18 dengan geometri inner product Bab 19–20. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 4 (Orthogonality).</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Tugas integratif ruang dan peta</h2></summary>

<p><strong>Catatan:</strong> Menguji basis, representasi, kernel/image dan isomorfisme dalam satu argumen yang jelas objek serta medan skalarnya.</p>

  <details>
  <summary><h3>A. Evaluasi, serat, dan quotient polinomial</h3></summary>

  <p><strong>Catatan:</strong> Beberapa bahasa harus saling cocok, bukan menjadi hasil terpisah tanpa pembuktian hubungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasi peta evaluasi P₂→ℝ² secara lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>basis; kernel; image; semua prapeta; peta quotient.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E(p)=(p(0),p(1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buat matriks → cari kernel/image → tulis serat target → bangun isomorfisme quotient.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E⁻¹(1,3)={1+2t+s(t²−t):s∈ℝ}, kernel dimensi 1, image dimensi 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tugas meminta seluruh keluarga, bukan satu polinomial interpolan; tanpa turunan/integral.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 11D–E, Bab 12B, Bab 13C dan Bab 17E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces) dan Bab 8 (Linear Transformations).</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme polinomial dan matriks simetris</h3></summary>

  <p><strong>Catatan:</strong> Struktur yang dijaga harus disebut agar isomorfisme vektor tidak disalahartikan sebagai isomorfisme aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun peta eksplisit serta memeriksa operasi dan pembalik.</p>

  <h4>Poin bahasan</h4>
  <p>Φ(a+bt+ct²)=[a,b;b,c]; tiga parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ:P₂→Sym₂(ℝ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek linear → tulis inverse dari tiga entri → verifikasi dua komposisi → pindahkan basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Φ(1+2t+3t²)=[1,2;2,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan peta ini mempertahankan produk polinomial atau perkalian matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5C dan Bab 16D–F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces) dan Bab 8 (Linear Transformations).</p>

  </details>

  <details>
  <summary><h3>C. Tiga subruang dan jebakan irisan sepasang</h3></summary>

  <p><strong>Catatan:</strong> Contoh tiga arah memaksa pembaca memeriksa hipotesis di luar kasus pasangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak syarat irisan berpasangan nol sebagai cukup untuk tiga jumlah langsung.</p>

  <h4>Poin bahasan</h4>
  <p>L₁,L₂,L₃; relasi tiga komponen; total dimensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L₁=span(e₁),L₂=span(e₂),L₃=span(e₁+e₂) di ℝ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek tiga irisan sepasang nol → tulis e₁+e₂−(e₁+e₂)=0 → tolak jumlah langsung tiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>setiap Lᵢ berdimensi 1 tetapi jumlahnya berdimensi 2, bukan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk banyak subruang, gunakan keunikan semua komponen sekaligus, bukan menerapkan kriteria dua ruang secara salah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9A–B dan rumus dimensi Bab 8D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces) dan Bab 8 (Linear Transformations).</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dengan basis perantara berbeda</h3></summary>

  <p><strong>Catatan:</strong> Label basis dapat mendeteksi kesalahan yang tidak terlihat dari ukuran matriks saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan matriks transisi agar produk mewakili peta yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>label tengah; P transisi; urutan ST.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M(ST)=M(S)P_C′←C M(T) bila keluaran T memakai C dan input S memakai C′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis diagram → hitung P → lakukan produk terurut → cek pada objek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T=I dengan keluaran B=((1,1),(1,−1)), S(x,y)=x dengan input standar: M(T)=1/2[1,1;1,−1], P=[1,1;1,−1], M(S)=[1,0], hasil [1,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Mengalikan M(S)M(T) tanpa P menghasilkan [1/2,1/2] yang salah meskipun ukuran cocok.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 13B, Bab 14A dan Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces) dan Bab 8 (Linear Transformations).</p>

  </details>

  <details>
  <summary><h3>E. Audit klaim universal dengan bukti dan penyangkal</h3></summary>

  <p><strong>Catatan:</strong> Audit akhir meminta alasan tiap koreksi, bukan hanya jawaban benar/salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan uji contoh dari bukti lengkap mengenai ruang dan peta.</p>

  <h4>Poin bahasan</h4>
  <p>kernel nol; contoh nonlinear; proyeksi; batas hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>klaim harus menyertakan kuantor, medan dan domain/kodomain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari hipotesis yang hilang → bangun saksi → ganti dengan pernyataan benar dan buktikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p↦tp pada ℝ[t] injektif tidak onto; f(x)=x² lolos nol tetapi tidak linear; (x,y)↦(x−y,0) idempoten bukan proyeksi ortogonal standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengubah definisi ruang atau hasil kali dalam diam-diam untuk menyelamatkan klaim.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan batas Bab 6F, Bab 10B, Bab 12E dan Bab 20C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 3 (Vector Spaces and Subspaces) dan Bab 8 (Linear Transformations).</p>

  </details>

</details>
