<h1>Barisan Tepat, Eksisi, dan Deret Mayer-Vietoris</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 07. Permukaan, Bidang, dan Homologi — Blueprint Buku 32 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> rangkaian deret tepat, teorema eksisi, dan deret Mayer-Vietoris beserta perhitungannya; homologi sel beserta karakteristik Euler menjadi milik Buku 33, dan teori koherensi tingkat lanjut menjadi milik jenjang lanjut.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press.</li>
<li>May, J. P. (1999). <em>A Concise Course in Algebraic Topology</em>. University of Chicago Press.</li>
<li>Munkres, J. R. (1984). <em>Elements of Algebraic Topology</em>. Addison-Wesley.</li>
<li>Rotman, J. J. (1988). <em>An Introduction to Algebraic Topology</em>. Springer.</li>
<li>Bredon, G. E. (1993). <em>Topology and Geometry</em>. Springer.</li>
</ul>

<h2>Daftar Bab Buku 32</h2>

<details>
<summary><h2>Bab 1: Gagasan barisan tepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bahasa barisan tepat (exact sequence) grup abelian sebagai mesin aljabar utama untuk menghitung grup homologi ruang topologi.</p>
  <details>
  <summary><h3>A. Definisi ketepatan di satu grup B</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Definisi ketepatan di satu grup B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat tepat im(f) = ker(g) pada dua homomorfisma berurutan A →^f B →^g C.</p>
  <h4>Poin bahasan</h4><p>Notasi im(f) = ker(g); inklusi g ∘ f = 0 saja belum cukup; makna aljabar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan homomorfisma grup abelian A →^f B →^g C disebut tepat di B apabila im(f) = ker(g) (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua arah inklusi: (1) g(f(a)) = 0 bagi semua a ∈ A (im ⊆ ker); (2) bila g(b) = 0 maka ada a ∈ A dengan f(a) = b (ker ⊆ im).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℤ →^{×2} ℤ →^{mod 2} ℤ₂: im(×2) = 2ℤ dan ker(mod 2) = 2ℤ → TEPAT di ℤ tengah! Sebaliknya ℤ →^{×4} ℤ →^{mod 2} ℤ₂ memiliki 4ℤ ⊊ 2ℤ sehingga gagal tepat! Latihan: Cek ketepatan ℤ₂ →^i ℤ₄ →^q ℤ₂ dengan i(1) = 2 dan q(x) = x mod 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas grup abelian; grup non-abelian bukan kebutuhan utama Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju barisan tepat pendek (Bab 2) dan panjang (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira g ∘ f = 0 sudah otomatis membuktikan im(f) = ker(g).</p>
  </details>
  <details>
  <summary><h3>B. Membaca injektif, surjektif, dan isomorfisma dari panah nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Membaca injektif, surjektif, dan isomorfisma dari panah nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kemunculan grup nol (0) di kiri, kanan, atau kedua sisi sebagai sifat injektif, surjektif, dan isomorfisma.</p>
  <h4>Poin bahasan</h4><p>0 → A →^f B (injektif); A →^f B → 0 (surjektif); 0 → A →^f B → 0 (isomorfisma).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada barisan tepat, 0 → A →^f B tepat di A jika dan hanya jika f injektif, dan A →^f B → 0 tepat di B jika dan hanya jika f surjektif (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa peta dari 0 memiliki citra {0} dan peta ke 0 memiliki kernel seluruh domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 0 → ℤ →^{×3} ℤ → ℤ₃ → 0: peta ×3 injektif (ker = 0), peta mod 3 surjektif (im = ℤ₃), dan im = 3ℤ = ker → barisan tepat penuh! Latihan: Jelaskan mengapa pada 0 → A →^f B → 0, f wajib berupa isomorfisma.</p>
  <h4>Batas Cakupan</h4><p>Pola dasar yang dipakai ribuan kali dalam diagram homologi.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk membaca grup homologi tak dikenal di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi 0 sehingga mengira A →^f B → 0 berarti f injektif.</p>
  </details>
  <details>
  <summary><h3>C. Aturan cepat saat muncul dua nol mengapit grup B</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Aturan cepat saat muncul dua nol mengapit grup B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa potongan 0 → B → 0 langsung memaksa B ≅ 0, dan 0 → A → B → 0 memaksa A ≅ B.</p>
  <h4>Poin bahasan</h4><p>Aturan pemotongan barisan panjang; isolasi satu grup di antara dua nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah barisan tepat memuat segmen 0 → B → 0, maka B = 0; bila memuat 0 → A →^f B → 0, maka f: A → B adalah isomorfisma (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali menemukan grup nol di dalam barisan tepat panjang, potong barisan tepat di kiri dan kanan grup nol tersebut untuk membaca isomorfisma.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam barisan ... → 0 → H₂(D², S¹) → H₁(S¹) → 0 → ..., tanpa menghitung rantai apa pun kita langsung memperoleh H₁(S¹) ≅ H₂(D², S¹) = ℤ! Latihan: Apa kesimpulan dari segmen tepat ... → 0 → G → ℤ → 0 → ...?</p>
  <h4>Batas Cakupan</h4><p>Trik perhitungan tercepat dalam seluruh topologi aljabar.</p>
  <h4>Keterkaitan</h4><p>Dipakai terus-menerus pada Bab 4, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyimpulkan A ≅ B dari potongan ℤ → A → B → ℤ tanpa memeriksa kedua peta ujungnya.</p>
  </details>
  <details>
  <summary><h3>D. Menangani peta nol di tengah barisan tepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Menangani peta nol di tengah barisan tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa apabila sebuah homomorfisma g: B → C adalah peta nol, barisan terpecah menjadi dua pernyataan injektif dan surjektif.</p>
  <h4>Poin bahasan</h4><p>Jika g = 0 pada A →^f B →^g C →^h D: maka f surjektif dan h injektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam barisan tepat, setiap kemunculan peta nol g: B → C memotong barisan menjadi A →^f B → 0 dan 0 → C →^h D (Munkres, 1984, Bab 3, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ker(g) = B sehingga im(f) = B (f surjektif), dan hitung im(g) = 0 sehingga ker(h) = 0 (h injektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ℤ →^f G →^0 H →^h ℤ₂ tepat di G dan H, maka f surjektif (G hasil bagi ℤ) dan h injektif (H subgrup ℤ₂)! Latihan: Sebutkan semua pasangan (G, H) yang mungkin pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan alat pemecahan barisan panjang.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna ketika peta inklusi i_* bernilai nol.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peta nol di tengah barisan sehingga tidak menyadari barisan dapat dipotong menjadi dua.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengecek ketepatan lima barisan pendek</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Latihan mengecek ketepatan lima barisan pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketepatan lima contoh barisan grup abelian menggunakan perhitungan kernel dan citra secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>ℤ → ℤ → ℤ₃; ℤ → ℤ → ℤ₂; ℤ₂ → ℤ₄ → ℤ₂; ℤ → ℤ ⊕ ℤ → ℤ; ℤ → 0 → ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan ketepatan selalu dilakukan di setiap grup dalam yang memiliki panah masuk maupun panah keluar (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap grup dalam, tulis secara berdampingan: (1) im(peta masuk); (2) ker(peta keluar); (3) sama atau tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 0 → ℤ →^{i₁} ℤ ⊕ ℤ →^{p₂} ℤ → 0 dengan i₁(a) = (a, 0) dan p₂(a, b) = b: im(i₁) = ℤ × {0} dan ker(p₂) = ℤ × {0} → TEPAT! Latihan: Uji apakah 0 → ℤ →^{×2} ℤ →^{q} ℤ₂ → 0 tepat jika q(n) = n mod 2.</p>
  <h4>Batas Cakupan</h4><p>Latihan aljabar murni pembuka buku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 2 (barisan tepat pendek).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji ketepatan di satu grup tengah dan lupa menguji injektivitas di ujung kiri atau surjektivitas di ujung kanan.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 33 dan homologi lanjut</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Batas cakupan terhadap Buku 33 dan homologi lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan Buku 32 sebagai kotak perkakas perhitungan homologi (deret tepat, eksisi, Mayer-Vietoris), bukan homologi sel (Buku 33).</p>
  <h4>Poin bahasan</h4><p>Buku 32: deret tepat, eksisi, Mayer-Vietoris; Buku 33: CW-kompleks, Euler, derajat, Lefschetz.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga alat utama Buku 32 — barisan tepat pasangan, eksisi, dan Mayer-Vietoris — menjadi dasar bagi komputasi homologi ruang umum sebelum masuk kompleks sel pada Buku 33 (Hatcher, 2002, Bab 2, §2.1–§2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika soal meminta memotong ruang X = A ∪ B → gunakan Mayer-Vietoris (Buku 32); jika meminta mencacah sel dan karakteristik Euler → serahkan ke Buku 33.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung H_n(Sⁿ) secara induktif memakai dua belahan terbuka adalah ranah Buku 32; menghitung χ(T²) = 1 − 2 + 1 = 0 dari struktur sel adalah ranah Buku 33. Latihan: Tentukan apakah teorema eksisi termasuk Buku 32 atau Buku 33.</p>
  <h4>Batas Cakupan</h4><p>Penjaga batas cakupan lintas buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 menautkan Buku 31 → 32 → 33.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan pembuktian Euler seluler ke dalam latihan deret tepat pasangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Barisan tepat pendek</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada barisan tepat pendek 0 → A → B → C → 0, lema pemecahan (splitting lemma), serta peran fundamentalnya pada rantai homologi.</p>
  <details>
  <summary><h3>A. Struktur 0 → A → B → C → 0 dan arti hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Struktur 0 → A → B → C → 0 dan arti hasil bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa barisan tepat pendek tepat menyatakan A sebagai subgrup B dan C sebagai isomorfik terhadap grup hasil bagi B / im(f).</p>
  <h4>Poin bahasan</h4><p>f injektif, g surjektif, im(f) = ker(g); Teorema Isomorfisma Pertama C ≅ B / f(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap barisan tepat pendek 0 → A →^f B →^g C → 0, berlaku isomorfisma C ≅ B / f(A) berdasarkan Teorema Isomorfisma Pertama (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi A dengan subgrup f(A) ≤ B, lalu baca C sebagai grup hasil bagi B / f(A).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 0 → ℤ →^{×n} ℤ → ℤ_n → 0, ℤ_n tepat isomorfik terhadap hasil bagi ℤ / nℤ! Latihan: Tuliskan barisan tepat pendek yang memperlihatkan ℝ / ℤ ≅ S¹.</p>
  <h4>Batas Cakupan</h4><p>Fondasi aljabar untuk memahami homologi relatif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 3 (barisan tepat pasangan ruang).</p>
  <h4>Kesalahan umum</h4><p>Mengira B selalu otomatis isomorfik terhadap A ⊕ C (salah pada 0 → ℤ₂ → ℤ₄ → ℤ₂ → 0!).</p>
  </details>
  <details>
  <summary><h3>B. Lema Pemecahan (Splitting Lemma) untuk grup abelian</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Lema Pemecahan (Splitting Lemma) untuk grup abelian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan B terpecah bersih menjadi jumlah langsung A ⊕ C melalui penarikan kiri atau bagian kanan.</p>
  <h4>Poin bahasan</h4><p>Syarat terpecah: ada r: B → A (r ∘ f = id_A) atau s: C → B (g ∘ s = id_C); kasus C grup abelian bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan tepat pendek grup abelian 0 → A →^f B →^g C → 0 terpecah (B ≅ A ⊕ C) jika dan hanya jika f punya invers kiri atau g punya invers kanan (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cara tercepat: bila C adalah grup abelian bebas (seperti ℤ^k), cukup bangun bagian kanan s: C → B pada basis C sehingga g(s(e_i)) = e_i, lalu simpulkan B ≅ A ⊕ C!</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan 0 → ℤ₂ → ℤ₄ → ℤ₂ → 0 TIDAK terpecah (sebab ℤ₄ tidak isomorfik ke ℤ₂ ⊕ ℤ₂!). Sebaliknya 0 → ℤ₃ → B → ℤ → 0 PASTI terpecah sebab ℤ bebas, sehingga B ≅ ℤ₃ ⊕ ℤ! Latihan: Tentukan semua grup abelian B yang memenuhi barisan tepat 0 → ℤ₂ → B → ℤ → 0.</p>
  <h4>Batas Cakupan</h4><p>Sangat penting ketika membaca H_n(X) dari ujung barisan tepat panjang.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan pada Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan B ≅ A ⊕ C tanpa mengecek apakah C grup bebas atau apakah ada peta pemecah s.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung rank (bilangan Betti) dari barisan tepat pendek</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Menghitung rank (bilangan Betti) dari barisan tepat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat aditif rank pada 0 → A → B → C → 0 meski barisan belum tentu terpecah.</p>
  <h4>Poin bahasan</h4><p>rank(B) = rank(A) + rank(C); sifat aditif torsi untuk grup berhingga |B| = |A|·|C|.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada barisan tepat pendek grup abelian terhingga-pembangkit 0 → A → B → C → 0, selalu berlaku rank(B) = rank(A) + rank(C) (Munkres, 1984, Bab 3, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rank(A) dan rank(C) secara terpisah (mengabaikan bagian torsi), lalu jumlahkan untuk memperoleh rank(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 0 → ℤ₂ → ℤ₄ → ℤ₂ → 0: rank semuanya 0, namun orde grup memenuhi |ℤ₄| = 4 = 2 × 2! Pada 0 → ℤ → B → ℤ ⊕ ℤ₃ → 0: rank(B) = 1 + 1 = 2 (terpecah pula menjadi ℤ² ⊕ ℤ₃ atau bisa memuat ekstensi tak trivial). Latihan: Hitung rank(B) dan kemungkinan bentuk B pada 0 → ℤ → B → ℤ₂ → 0.</p>
  <h4>Batas Cakupan</h4><p>Berguna untuk menaksir hasil sebelum perhitungan detail di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi cikal bakal sifat aditif karakteristik Euler di Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mengira 0 → ℤ → B → ℤ₂ → 0 selalu memaksa B ≅ ℤ ⊕ ℤ₂ (bisa juga B ≅ ℤ melalui ×2!).</p>
  </details>
  <details>
  <summary><h3>D. Barisan tepat pendek kompleks rantai (0 → A_• → B_• → C_• → 0)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Barisan tepat pendek kompleks rantai (0 → A_• → B_• → C_• → 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana satu barisan tepat pendek kompleks rantai melahirkan barisan tepat panjang homologi beserta homomorfisma penghubung ∂.</p>
  <h4>Poin bahasan</h4><p>Kompleks rantai C_•; peta rantai; eksistensi peta penghubung ∂: H_n(C) → H_{n−1}(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap barisan tepat pendek kompleks rantai 0 → A_• →^i B_• →^j C_• → 0 menginduksi barisan tepat panjang homologi ... → H_n(A) → H_n(B) → H_n(C) →^∂ H_{n−1}(A) → ... (Hatcher, 2002, Bab 2, Teorema 2.16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti &#x27;pengejaran diagram&#x27; (zig-zag) untuk mendefinisikan ∂[c]: angkat c ke b ∈ B_n (pakai j surjektif), ambil batas ∂b ∈ B_{n−1}, tarik kembali ke a ∈ A_{n−1} (pakai i injektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan (X, A), barisan tepat pendek rantai 0 → C_n(A) → C_n(X) → C_n(X)/C_n(A) → 0 tepat menjadi mesin yang menghasilkan barisan tepat panjang pasangan! Latihan: Mengapa elemen ∂b di langkah tengah pasti berada di dalam im(i)?</p>
  <h4>Batas Cakupan</h4><p>Teorema ular (Snake Lemma) dalam bentuk homologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi induk bagi Bab 3 (pasangan ruang) dan Bab 7 (Mayer-Vietoris).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa peta penghubung ∂ menurunkan indeks dimensi dari n ke n − 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan grup tengah B pada empat barisan tepat pendek</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Latihan menentukan grup tengah B pada empat barisan tepat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keterampilan menemukan semua kemungkinan grup B dari 0 → A → B → C → 0 beserta bukti apakah terpecah.</p>
  <h4>Poin bahasan</h4><p>Kasus C bebas; kasus B = ℤ₄ vs ℤ₂ ⊕ ℤ₂; kasus 0 → ℤ → B → ℤ₂ → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi ekstensi abelian 0 → A → B → C → 0 langsung diselesaikan dengan lema pemecahan bila C bebas, dan dengan uji elemen berorde bila C berhingga (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah C bebas; bila ya tulis B ≅ A ⊕ C; bila tidak cek kemungkinan ekstensi ber-orde lain (misal ×2).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 0 → ℤ →^f B →^g ℤ₂ → 0, ada tepat 2 kelas isomorfisma: B = ℤ ⊕ ℤ₂ (terpecah) dan B = ℤ dengan f(n) = 2n (tak terpecah)! Latihan: Tentukan apakah barisan 0 → ℤ → ℤ² → ℤ → 0 wajib terpecah.</p>
  <h4>Batas Cakupan</h4><p>Latihan pengayaan aljabar homologi dasar.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 3 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan hanya ada satu kemungkinan B pada barisan 0 → ℤ → B → ℤ₂ → 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Barisan tepat pasangan ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun barisan tepat panjang homologi bagi pasangan ruang (X, A) serta versi tereduksinya (reduced homology) untuk memudahkan kasus n = 0.</p>
  <details>
  <summary><h3>A. Homologi relatif H_n(X, A) dari rantai hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Homologi relatif H_n(X, A) dari rantai hasil bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan rantai relatif C_n(X, A) = C_n(X)/C_n(A) dan memaknainya secara geometris sebagai siklus di X yang batasnya boleh berada di A.</p>
  <h4>Poin bahasan</h4><p>C_n(X, A) = C_n(X)/C_n(A); siklus relatif (∂c ∈ C_{n−1}(A)); batas relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Grup homologi relatif H_n(X, A) adalah homologi dari kompleks rantai hasil bagi C_n(X, A) = C_n(X) / C_n(A) (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bayangkan semua rantai di dalam A diciutkan menjadi nol: suatu rantai c di X menjadi siklus relatif jika ujung/batasnya ∂c seluruhnya berada di dalam A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasangan (D², S¹), cakram D² itu sendiri bukan siklus di D², tetapi menjadi siklus relatif karena batasnya ∂D² = S¹ ⊆ S¹! Ini menghasilkan H₂(D², S¹) ≅ ℤ. Latihan: Mengapa sebuah lintasan dari kutub utara ke kutub selatan pada (D¹, S⁰) menjadi siklus relatif berdimensi 1?</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk homologi singular umum.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menghitung H_n(Dⁿ, S^{n−1}) di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira H_n(X, A) hanya berarti homologi dari ruang selisih X \ A tanpa menganggap A diciutkan.</p>
  </details>
  <details>
  <summary><h3>B. Barisan tepat panjang pasangan (X, A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Barisan tepat panjang pasangan (X, A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan secara lengkap barisan tepat panjang ... → H_n(A) →^{i_*} H_n(X) →^{j_*} H_n(X, A) →^∂ H_{n−1}(A) → ... hingga ujung H₀(X, A) → 0.</p>
  <h4>Poin bahasan</h4><p>Peta inklusi i_*, peta proyeksi j_*, peta batas ∂; ujung kanan H₀(X, A) → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap pasangan ruang (X, A), barisan tepat pendek rantai 0 → C_•(A) → C_•(X) → C_•(X, A) → 0 menghasilkan barisan tepat panjang homologi pasangan (Hatcher, 2002, Bab 2, Teorema 2.13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis berurutan tiga jenis grup yang berulang: A → X → (X, A) lalu turunkan dimensi ke A di tingkat n − 1, ulangi sampai n = 0 lalu tutup dengan → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasangan (ℝ, ∅): semua H_n(∅) = 0 sehingga 0 → H_n(ℝ) → H_n(ℝ, ∅) → 0 langsung memberi H_n(ℝ, ∅) ≅ H_n(ℝ)! Latihan: Tuliskan barisan tepat panjang lengkap untuk pasangan (D², S¹) dari dimensi n = 2 hingga n = 0.</p>
  <h4>Batas Cakupan</h4><p>Alat hitung pertama dari tiga alat utama Buku 32.</p>
  <h4>Keterkaitan</h4><p>Diterapkan intensif pada Bab 4 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menutup ujung kanan barisan di H₀(A) alih-alih H₀(X, A) → 0.</p>
  </details>
  <details>
  <summary><h3>C. Keuntungan homologi tereduksi H̃_n pada dimensi nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Keuntungan homologi tereduksi H̃_n pada dimensi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan homologi tereduksi H̃_n agar grup H̃₀(pt) = 0, sehingga semua bola kontrak Dⁿ memiliki H̃_n(Dⁿ) = 0 di setiap dimensi.</p>
  <h4>Poin bahasan</h4><p>Augmentasi ε: C₀(X) → ℤ; H̃₀(X) ⊕ ℤ ≅ H₀(X) (untuk X ≠ ∅); H̃_n = H_n untuk n ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan tepat panjang pasangan tetap tepat apabila seluruh H_n(A) dan H_n(X) diganti homologi tereduksi H̃_n(A) dan H̃_n(X) selama A ≠ ∅ (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali A tak kosong dan X (atau A) terhubung-lintasan, ganti H₀ dengan H̃₀ agar muncul banyak grup 0 tambahan di ekor kanan barisan tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (D¹, S⁰): S⁰ = {−1, 1} mempunyai H̃₀(S⁰) = ℤ dan D¹ mempunyai H̃_n(D¹) = 0 untuk semua n! Segmen tepat 0 → H₁(D¹, S⁰) → H̃₀(S⁰) → 0 langsung memberi H₁(D¹, S⁰) ≅ ℤ! Latihan: Hitung H̃₀(X) bila X memiliki 4 komponen terhubung-lintasan.</p>
  <h4>Batas Cakupan</h4><p>Pastikan A ≠ ∅ saat memakai versi tereduksi.</p>
  <h4>Keterkaitan</h4><p>Menghemat separuh kerja aljabar pada Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai homologi tereduksi pada pasangan (X, ∅) (salah karena H̃_{−1}(∅) = ℤ tidak cocok tanpa kehati-hatian!).</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi geometris peta penghubung ∂: H_n(X, A) → H_{n−1}(A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Interpretasi geometris peta penghubung ∂: H_n(X, A) → H_{n−1}(A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa ∂([c]) secara nyata berarti mengambil batas geometri rantai relatif c yang jatuh ke dalam subruang A.</p>
  <h4>Poin bahasan</h4><p>∂[D²] = [S¹]; ∂[busur] = [ujung akhir − ujung awal].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta penghubung ∂ pada barisan tepat pasangan membawa kelas siklus relatif [c] ∈ H_n(X, A) ke kelas batas [∂c] ∈ H_{n−1}(A) (Munkres, 1984, Bab 3, §24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu wakil rantai c yang mewakili kelas di H_n(X, A), terapkan operator batas biasa ∂, dan pandang hasilnya sebagai siklus tertutup di dalam A.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk generator [D²] ∈ H₂(D², S¹), batasnya adalah lingkaran tepi ∂[D²] = [S¹] yang merupakan generator H₁(S¹) = ℤ! Latihan: Jelaskan citra ∂ pada generator H₁([0, 1], {0, 1}).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan aljabar panah dengan geometri gambar.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pengecekan kealamian (naturality) di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira ∂ hanya simbol abstrak tanpa hubungan dengan batas fisik ruang Dⁿ.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menulis barisan tepat untuk pasangan tiga ruang (X, A, B)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Latihan menulis barisan tepat untuk pasangan tiga ruang (X, A, B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal perluasan alami barisan tepat pasangan menjadi barisan tepat tripel untuk B ⊆ A ⊆ X.</p>
  <h4>Poin bahasan</h4><p>Tripel B ⊆ A ⊆ X; 0 → C_•(A, B) → C_•(X, B) → C_•(X, A) → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap tripel ruang B ⊆ A ⊆ X terdapat barisan tepat panjang ... → H_n(A, B) → H_n(X, B) → H_n(X, A) → H_{n−1}(A, B) → ... (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti posisi (A, X, (X, A)) pada barisan pasangan dengan ((A, B), (X, B), (X, A)) untuk menyusun barisan tripel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tripel (D², S¹, {pt}): karena H_n(D², {pt}) = H̃_n(D²) = 0 untuk semua n, langsung diperoleh isomorfisma H₂(D², S¹) ≅ H₁(S¹, {pt}) ≅ H₁(S¹) = ℤ! Latihan: Tuliskan barisan tepat tripel untuk (S², D², S¹) (dengan D² belahan utara).</p>
  <h4>Batas Cakupan</h4><p>Alat tambahan ringkas dari barisan pasangan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan ruang kuotient Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan tripel menjadi B ⊆ X ⊆ A.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Memakai barisan tepat untuk menghitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perhitungan homologi nyata memakai barisan tepat pasangan: pasangan (Dⁿ, S^{n−1}), homologi bola Sⁿ, dan ketiadaan retraksi Dⁿ → S^{n−1}.</p>
  <details>
  <summary><h3>A. Menghitung H_k(Dⁿ, S^{n−1}) untuk semua n ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Menghitung H_k(Dⁿ, S^{n−1}) untuk semua n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa H_k(Dⁿ, S^{n−1}) ≅ H̃_{k−1}(S^{n−1}) ≅ ℤ untuk k = n dan 0 untuk k ≠ n.</p>
  <h4>Poin bahasan</h4><p>Kekontraktilan Dⁿ ⇒ H̃_k(Dⁿ) = 0; segmen 0 → H_k(Dⁿ, S^{n−1}) → H̃_{k−1}(S^{n−1}) → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena Dⁿ dapat diciutkan (contractible), barisan tepat tereduksi pasangan (Dⁿ, S^{n−1}) memberi isomorfisma H_k(Dⁿ, S^{n−1}) ≅ H̃_{k−1}(S^{n−1}) untuk setiap k (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi H̃_k(Dⁿ) = 0 dan H̃_{k−1}(Dⁿ) = 0 ke dalam barisan tepat pasangan tereduksi sehingga tersisa isomorfisma langsung antara H_k(Dⁿ, S^{n−1}) dan H̃_{k−1}(S^{n−1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 1: H₁(D¹, S⁰) ≅ H̃₀(S⁰) = ℤ dan H_k = 0 untuk k ≠ 1. Untuk n = 2: H₂(D², S¹) ≅ H₁(S¹) = ℤ! Latihan: Hitung seluruh grup H_k(D³, S²) memakai hasil H̃_m(S²).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan wajib sebelum homologi sel Buku 33.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada perhitungan derajat di Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan kasus k = 0 (H₀(Dⁿ, S^{n−1}) = 0 karena Dⁿ terhubung dan S^{n−1} tak kosong).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung homologi lingkaran S¹ dari pasangan (S¹, {pt})</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Menghitung homologi lingkaran S¹ dari pasangan (S¹, {pt}).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati contoh paling sederhana bagaimana H_k(S¹) dibandingkan terhadap H_k(S¹, {pt}) = H̃_k(S¹).</p>
  <h4>Poin bahasan</h4><p>H_k(X, {pt}) ≅ H̃_k(X) untuk semua X tak kosong; H₁(S¹) = ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap ruang tak kosong X dan titik x₀ ∈ X, barisan tepat pasangan tereduksi memberi H_k(X, {x₀}) ≅ H̃_k(X) bagi semua k ≥ 0 (Munkres, 1984, Bab 3, §24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena H̃_k({x₀}) = 0 di seluruh dimensi k, kedua panah nol mengapit j_* : H̃_k(X) → H_k(X, {x₀}) sehingga langsung isomorfisma.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil ini menjelaskan mengapa H_k(S¹, {x₀}) tepat sama dengan ℤ pada k = 1 dan 0 pada k ≠ 1 (untuk k = 0: H̃₀(S¹) = 0 karena S¹ terhubung). Latihan: Mengapa relasi H_k(X, {x₀}) ≅ H̃_k(X) sangat berguna saat menghitung homologi ruang hasil bagi X/A?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan homologi relatif dengan homologi tereduksi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira H₀(S¹, {x₀}) = ℤ (sebenarnya 0!).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung H_k(X, A) saat A adalah retrak deformasi dari X</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Menghitung H_k(X, A) saat A adalah retrak deformasi dari X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila A retrak deformasi dari X, seluruh homologi relatif H_k(X, A) lenyap menjadi 0.</p>
  <h4>Poin bahasan</h4><p>i_* isomorfisma untuk semua k; akibat H_k(X, A) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A merupakan retrak deformasi dari X, maka inklusi i: A ↪ X adalah ekuivalensi homotopi sehingga i_* isomorfisma dan H_k(X, A) = 0 untuk semua k (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan i_* isomorfisma di kiri dan kanan H_k(X, A): j_* menjadi nol (sebab i_* surjektif) dan ∂ menjadi nol (sebab i_* injektif), memaksa H_k(X, A) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasangan (ℝ² \ {0}, S¹), lingkaran S¹ adalah retrak deformasi dari bidang berlubang ℝ² \ {0}; maka H_k(ℝ² \ {0}, S¹) = 0 di seluruh dimensi k! Latihan: Tentukan semua grup H_k(S¹ × [0, 1], S¹ × {0}).</p>
  <h4>Batas Cakupan</h4><p>Alat pemotong kerja sangat praktis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup A menjadi retrak biasa (tanpa deformasi) agar H_k(X, A) = 0 (salah: S¹ × {0} adalah retrak dari T², tetapi H₁(T², S¹ × {0}) = ℤ ≠ 0).</p>
  </details>
  <details>
  <summary><h3>D. Akibat saat A adalah retrak biasa (r ∘ i = id_A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Akibat saat A adalah retrak biasa (r ∘ i = id_A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa jika ada retraksi r: X → A, maka barisan tepat panjang pasangan terpecah menjadi barisan tepat pendek H_k(X) ≅ H_k(A) ⊕ H_k(X, A).</p>
  <h4>Poin bahasan</h4><p>r_* ∘ i_* = id ⇒ i_* injektif ⇒ ∂ = 0; pemecahan via Splitting Lemma.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A adalah retrak dari X, maka untuk setiap k berlaku isomorfisma H_k(X) ≅ H_k(A) ⊕ H_k(X, A) (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena r_* ∘ i_* = id_{H_k(A)}, maka i_* selalu injektif dan r_* surjektif; sehingga barisan panjang pecah menjadi barisan tepat pendek terpecah di tiap dimensi k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasangan (T², S¹ × {p}), proyeksi ke faktor pertama adalah retraksi T² → S¹! Maka H₁(T²) ≅ H₁(S¹) ⊕ H₁(T², S¹), memberi ℤ² ≅ ℤ ⊕ ℤ! Latihan: Gunakan sifat retraksi untuk membuktikan kembali bahwa S¹ tidak mungkin menjadi retrak dari cakram D².</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik kekuatan Splitting Lemma pada homologi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.B dan Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa ∂ = 0 terjadi karena i_* injektif di dimensi k − 1, bukan hanya di dimensi k.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca tiga segmen barisan tepat untuk menemukan grup hilang</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Latihan membaca tiga segmen barisan tepat untuk menemukan grup hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembaca menghitung grup H_k tak dikenal dari potongan barisan tepat yang memuat grup 0, ℤ, dan ℤ₂.</p>
  <h4>Poin bahasan</h4><p>Tiga soal isian aljabar; identifikasi injektif, surjektif, dan terpecah.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan membaca potongan barisan tepat secara cepat adalah kunci mengerjakan perhitungan Mayer-Vietoris dan eksisi (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap potongan, tandai semua peta yang nol akibat grup 0 di sekitarnya, lalu gunakan pemotongan atau Splitting Lemma untuk menentukan grup target.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Dari potongan tepat 0 → G → ℤ →^{×2} ℤ → H → 0, karena ×2 injektif maka G = 0, dan H ≅ ℤ/2ℤ = ℤ₂! Latihan: Tentukan grup G yang mungkin pada ℤ →^0 G → ℤ →^0 ℤ₂.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis aljabar homologi.</p>
  <h4>Keterkaitan</h4><p>Siap memasuki teorema kedua Buku 32: eksisi (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menghitung H dari ℤ →^{×2} ℤ → H → 0 sebagai ℤ alih-alih hasil bagi ℤ₂.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gagasan eksisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Teorema Eksisi — kemampuan memotong dan membuang bagian &#x27;dalam&#x27; subruang Z ⊆ A ⊆ X tanpa mengubah homologi relatif H_n(X, A).</p>
  <details>
  <summary><h3>A. Intuisi memotong bagian yang tak relevan (Z ⊆ A ⊆ X)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Intuisi memotong bagian yang tak relevan (Z ⊆ A ⊆ X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa membuang subruang Z yang jauh di dalam interior A tidak mengubah siklus relatif maupun batas relatif di (X, A).</p>
  <h4>Poin bahasan</h4><p>Syarat cl(Z) ⊆ int(A); isomorfisma H_n(X \ Z, A \ Z) ≅ H_n(X, A).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Eksisi menyatakan bahwa jika Z ⊆ A ⊆ X memenuhi cl(Z) ⊆ int(A), maka inklusi (X \ Z, A \ Z) ↪ (X, A) menginduksi isomorfisma H_n(X \ Z, A \ Z) ≅ H_n(X, A) untuk semua n (Hatcher, 2002, Bab 2, Teorema 2.20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membuang himpunan Z dari pasangan (X, A), wajib verifikasi satu syarat topologis: penutup cl(Z) seluruhnya termuat di dalam interior int(A) pada X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasangan (S², D²_selatan), kita dapat membuang kutub selatan Z = {p_S} karena cl(Z) = {p_S} berada jauh di dalam int(D²_selatan)! Latihan: Mengapa kita tidak boleh membuang seluruh cakram D²_selatan (termasuk ekuator tepinya) sebagai Z?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pembuktian subdivisi barisentris penuh (cukup gagasannya di 5.C).</p>
  <h4>Keterkaitan</h4><p>Alat utama kedua dalam Buku 32 dan menjadi pondasi bukti Mayer-Vietoris.</p>
  <h4>Kesalahan umum</h4><p>Membuang Z = A secara utuh (gagal karena cl(A) tidak mungkin termuat di dalam int(A) kecuali A clopen!).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk setara eksisi menggunakan liputan dua terbuka (X = int(A) ∪ int(B))</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Bentuk setara eksisi menggunakan liputan dua terbuka (X = int(A) ∪ int(B)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan syarat cl(Z) ⊆ int(A) menjadi bentuk yang lebih simetris: H_n(B, A ∩ B) ≅ H_n(X, A).</p>
  <h4>Poin bahasan</h4><p>Penetapan B = X \ Z; kesetaraan cl(Z) ⊆ int(A) ⇔ X = int(A) ∪ int(B).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Eksisi ekuivalen dengan menyatakan: bila A, B ⊆ X memenuhi X = int(A) ∪ int(B), maka inklusi (B, A ∩ B) ↪ (X, A) menginduksi isomorfisma H_n(B, A ∩ B) ≅ H_n(X, A) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan B = X \ Z dan periksa apakah interior A bersama interior B menutupi seluruh ruang X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran S¹, ambil A = S¹ \ {N} dan B = S¹ \ {S} (keduanya terbuka!); maka X = A ∪ B sehingga H_n(B, A ∩ B) ≅ H_n(S¹, A) langsung berlaku! Latihan: Tunjukkan bahwa untuk A = [0, 1] dan B = [1, 2] pada X = [0, 2], syarat eksisi gagal di titik x = 1.</p>
  <h4>Batas Cakupan</h4><p>Bentuk paling ramah untuk menurunkan Mayer-Vietoris di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Bab 5 dengan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira X = A ∪ B saja sudah cukup memenuhi syarat eksisi (padahal butuh interior!).</p>
  </details>
  <details>
  <summary><h3>C. Gagasan pembuktian: subdivisi barisentris untuk rantai kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Gagasan pembuktian: subdivisi barisentris untuk rantai kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap intuisi di balik mengapa rantai besar di X dapat dipecah menjadi rantai-rantai kecil yang seluruhnya berada di dalam A atau di dalam B.</p>
  <h4>Poin bahasan</h4><p>Rantai 𝒰-kecil C_n^{𝒰}(X); subdivisi barisentris; ekuivalensi homologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kelas homologi pada X dapat diwakili oleh rantai singular yang tiap simpleksnya termuat seluruhnya dalam int(A) atau int(B), sehingga inklusi C_•(A) + C_•(B) ↪ C_•(X) adalah ekuivalensi homologi (Hatcher, 2002, Bab 2, Proposisi 2.21).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bayangkan memecah segitiga menjadi 6 segitiga kecil berulang kali sampai diameternya lebih kecil dari bilangan Lebesgue liputan {int(A), int(B)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lintasan dari utara ke selatan di S¹ terlalu besar untuk masuk A atau B sendiri, tetapi setelah dibagi dua di titik ekuator, bagian kiri berada di A dan bagian kanan berada di B! Latihan: Di mana syarat X = int(A) ∪ int(B) digunakan pada pemecahan bilangan Lebesgue?</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi gagasan intuitif tanpa menulis ulang rumus operator subdivisi penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sekaligus mengapa eksisi dan Mayer-Vietoris membutuhkan syarat interior.</p>
  <h4>Kesalahan umum</h4><p>Mengira subdivisi barisentris dapat memecah rantai melewati titik batas tempat int(A) ∪ int(B) tidak menutupi X.</p>
  </details>
  <details>
  <summary><h3>D. Kapan pasangan baik (good pair) menggantikan syarat interior</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Kapan pasangan baik (good pair) menggantikan syarat interior.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami trik menebalkan subruang tertutup A menjadi lingkungan V yang berdeformasi retrak ke A agar eksisi tetap sah dipakai.</p>
  <h4>Poin bahasan</h4><p>Definisi good pair (X, A); H_n(X, A) ≅ H̃_n(X/A); contoh pasangan CW.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (X, A) disebut pasangan baik (good pair) bila A tertutup tak kosong dan menjadi retrak deformasi dari suatu lingkungan terbuka V ⊆ X; pada kasus ini berlaku H_n(X, A) ≅ H̃_n(X/A) (Hatcher, 2002, Bab 2, Proposisi 2.22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti (X, A) menjadi (X, V) (via homotopi), buang Z = A dari V memakai eksisi karena cl(A) = A ⊆ int(V) = V, lalu satukan kembali ke X/A!</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (D², S¹): tebalkan lingkaran tepi S¹ menjadi anulus terbuka V = {x : 0,5 kurang dari ‖x‖ ≤ 1} yang berdeformasi retrak ke S¹! Maka H_n(D², S¹) ≅ H̃_n(D²/S¹) = H̃_n(S²)! Latihan: Cek mengapa syarat &#x27;good pair&#x27; gagal untuk pasangan (ℝ, {0} ∪ {1/n : n ≥ 1})?</p>
  <h4>Batas Cakupan</h4><p>Jembatan kuat menuju Bab 10 (tafsiran hasil bagi).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa homologi relatif sama dengan homologi hasil bagi pada ruang wajar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap H_n(X, A) ≅ H̃_n(X/A) berlaku untuk sembarang subruang A tanpa cek pasangan baik.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji syarat cl(Z) ⊆ int(A) pada empat kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Latihan menguji syarat cl(Z) ⊆ int(A) pada empat kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan sah atau tidaknya penerapan eksisi pada empat tripel (X, A, Z) di ℝ dan ℝ².</p>
  <h4>Poin bahasan</h4><p>Tiga kasus sah; satu kasus gagal di titik batas; identifikasi interior dan penutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan eksisi hampir selalu terjadi karena cl(Z) menyentuh batas ∂A di luar int(A) (Munkres, 1984, Bab 3, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap tripel: (1) hitung cl(Z); (2) hitung int(A) di dalam X; (3) uji inklusi cl(Z) ⊆ int(A).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 1: X = ℝ, A = [−2, 2], Z = [−1, 1] → cl(Z) = [−1, 1] ⊆ (−2, 2) = int(A) → SAH! Kasus 2: X = ℝ, A = [−2, 2], Z = [−2, 0] → cl(Z) memuat −2 ∉ (−2, 2) → GAGAL! Latihan: Uji apakah X = ℝ², A = B̄(0, 2), Z = B(0, 1) dan Z = B(0, 2) memenuhi syarat eksisi.</p>
  <h4>Batas Cakupan</h4><p>Latihan ketelitian dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 6 (menerapkan eksisi).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek Z ⊆ int(A) tanpa mengambil penutup cl(Z) terlebih dahulu (gagal untuk Z = B(0, 2)!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menerapkan eksisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan penerapan langsung Teorema Eksisi pada perhitungan homologi lokal, invariansi dimensi ℝᵐ ≇ ℝⁿ, serta hubungan bola dan selimutnya.</p>
  <details>
  <summary><h3>A. Homologi lokal H_n(X, X \ {x}) di sekitar sebuah titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Homologi lokal H_n(X, X \ {x}) di sekitar sebuah titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan eksisi untuk membuang seluruh bagian ruang di luar bola kecil B(x, r) sehingga homologi lokal hanya bergantung pada lingkungan kecil x.</p>
  <h4>Poin bahasan</h4><p>Definisi H_n(X, X \ {x}); eksisi Z = X \ U; lokal ℝⁿ memberi H_n(ℝⁿ, ℝⁿ \ {0}).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang lingkungan terbuka U yang memuat x ∈ X, eksisi menghasilkan isomorfisma H_n(X, X \ {x}) ≅ H_n(U, U \ {x}) (Hatcher, 2002, Bab 2, Teorema 2.26).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Z = X \ U (tertutup!) dan A = X \ {x} (terbuka bila T₁); karena Z ⊆ A dan keduanya memenuhi cl(Z) = Z ⊆ A = int(A), langsung buang Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada manifold n-dimensi M, tiap titik punya lingkungan terbuka U ≅ ℝⁿ; maka homologi lokal di setiap titik M tepat sama dengan H_k(ℝⁿ, ℝⁿ \ {0}) = ℤ untuk k = n dan 0 untuk k ≠ n! Latihan: Hitung homologi lokal H_k(X, X \ {p}) untuk titik persimpangan p pada grafik huruf X.</p>
  <h4>Batas Cakupan</h4><p>Penerapan paling elegan dari Teorema Eksisi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti invariansi dimensi di 6.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat titik {x} tertutup (T₁) saat menyatakan int(X \ {x}) = X \ {x}.</p>
  </details>
  <details>
  <summary><h3>B. Bukti invariansi dimensi: ℝᵐ tidak homeomorfik ke ℝⁿ (m ≠ n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Bukti invariansi dimensi: ℝᵐ tidak homeomorfik ke ℝⁿ (m ≠ n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan sangat ringkas bahwa jika ℝᵐ ≅ ℝⁿ maka wajib m = n melalui homologi lokal.</p>
  <h4>Poin bahasan</h4><p>H_k(ℝⁿ, ℝⁿ \ {0}) ≅ H̃_{k−1}(S^{n−1}); nilai tak nol tunggal tepat di k = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Homologi lokal H_k(ℝⁿ, ℝⁿ \ {0}) bernilai ℤ tepat ketika k = n dan 0 selainnya; akibatnya homeomorfisma ℝᵐ ≅ ℝⁿ memaksa m = n (Hatcher, 2002, Bab 2, Teorema 2.26).</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan f: ℝᵐ → ℝⁿ homeomorfisma dengan f(0) = 0; maka f menginduksi isomorfisma H_k(ℝᵐ, ℝᵐ \ {0}) ≅ H_k(ℝⁿ, ℝⁿ \ {0}) untuk semua k → bandingkan satu-satunya dimensi k yang bernilai ℤ!</p>
  <h4>Contoh &amp; latihan</h4><p>Mengapa garis ℝ dan bidang ℝ² tidak mungkin homeomorfik? Karena di k = 1: H₁(ℝ, ℝ \ {0}) = ℤ sementara H₁(ℝ², ℝ² \ {0}) = 0! Latihan: Terapkan argumen homologi lokal untuk membuktikan [0, 1) tidak homeomorfik ke (0, 1).</p>
  <h4>Batas Cakupan</h4><p>Salah satu teorema monumental topologi aljabar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung Bab 4.A dan Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira membuktikan ℝᵐ ≇ ℝⁿ mudah dilakukan memakai sifat keterhubungan saja untuk semua m, n ≥ 2.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung H_k(Sⁿ, Sⁿ \ {p}) dan isomorfisma ke H̃_k(Sⁿ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Menghitung H_k(Sⁿ, Sⁿ \ {p}) dan isomorfisma ke H̃_k(Sⁿ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan eksisi untuk menghubungkan homologi bola penuh Sⁿ dengan homologi lokal di satu titik.</p>
  <h4>Poin bahasan</h4><p>Membuang titik antipodal atau belahan bola; H_k(Sⁿ, Sⁿ \ {p}) ≅ H̃_k(Sⁿ).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena Sⁿ \ {p} ≅ ℝⁿ dapat diciutkan, barisan tepat pasangan memberi H_k(Sⁿ, Sⁿ \ {p}) ≅ H̃_k(Sⁿ) (Munkres, 1984, Bab 3, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan eksisi membuang komplemen belahan utara yang mengelilingi p untuk mengganti Sⁿ dengan cakram terbuka Dⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola S²: H_k(S²) ≅ H_k(S², S² \ {p}) ≅ H_k(ℝ², ℝ² \ {0}) = ℤ tepat di k = 2! Latihan: Gunakan metode eksisi sama untuk menghitung H_k(S¹, S¹ \ {p}) dan bandingkan dengan H̃_k(S¹).</p>
  <h4>Batas Cakupan</h4><p>Jalur alternatif yang bersih untuk homologi bola.</p>
  <h4>Keterkaitan</h4><p>Dikonfirmasi ulang dengan Mayer-Vietoris di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan Sⁿ \ {p} (kontraktibel) dari Sⁿ \ {p, q} (homotopi ke S^{n−1}).</p>
  </details>
  <details>
  <summary><h3>D. Eksisi pada gabungan baji (wedge sum) X ∨ Y</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Eksisi pada gabungan baji (wedge sum) X ∨ Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa homologi tereduksi dari gabungan baji dua ruang wajar tepat sama dengan jumlah langsung H̃_k(X) ⊕ H̃_k(Y).</p>
  <h4>Poin bahasan</h4><p>Pasangan (X ∨ Y, X); eksisi sekitar titik tempel p; H̃_k(X ∨ Y) ≅ H̃_k(X) ⊕ H̃_k(Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika titik dasar x₀ ∈ X dan y₀ ∈ Y memiliki lingkungan terbuka kontraktibel (pasangan baik), maka H̃_k(X ∨ Y) ≅ H̃_k(X) ⊕ H̃_k(Y) untuk semua k (Hatcher, 2002, Bab 2, Korolari 2.25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tebalkan X menjadi X ∪ V_Y (lingkungan kontraktibel y₀ di Y), buang bagian X \ {p} memakai eksisi sehingga H_k(X ∨ Y, X) ≅ H̃_k(Y), lalu pecah barisan tepat memakai retraksi X ∨ Y → X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada figur delapan S¹ ∨ S¹: H₁(S¹ ∨ S¹) ≅ H₁(S¹) ⊕ H₁(S¹) = ℤ ⊕ ℤ = ℤ², dan H_k = 0 untuk k ≥ 2! Latihan: Hitung seluruh grup homologi H_k(S¹ ∨ S²).</p>
  <h4>Batas Cakupan</h4><p>Alat hitung kilat untuk graf dan baji bola.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Bab 9 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus jumlah langsung H_k(X ∨ Y) = H_k(X) ⊕ H_k(Y) berlaku untuk k = 0 tanpa tanda tereduksi H̃₀.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji batas manifold lewat homologi lokal</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Latihan menguji batas manifold lewat homologi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan titik interior dari titik batas pada manifold berbatas M menggunakan homologi lokal.</p>
  <h4>Poin bahasan</h4><p>Titik interior: ℤ di k = n; titik batas: 0 di semua k (karena setengah bola dapat diciutkan!).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik batas x ∈ ∂M pada manifold berbatas n-dimensi, lingkungan setengah bola menghasilkan H_k(M, M \ {x}) = 0 bagi seluruh k ≥ 0 (Munkres, 1984, Bab 3, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan homologi lokal H_k(ℝ_+ⁿ, ℝ_+ⁿ \ {0}) = H̃_{k−1}(D^{n−1}) = 0 untuk titik batas terhadap ℤ (k = n) untuk titik interior.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cakram tertutup D²: untuk titik dalam (0, 0), H₂ lokal = ℤ; untuk titik tepi (1, 0), H_k lokal = 0 untuk semua k! Maka tak ada homeomorfisma D² → D² yang dapat memetakan titik dalam ke titik tepi! Latihan: Hitung homologi lokal di titik sudut dan titik sisi pada persegi tertutup [0, 1]².</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju invariansi batas manifold Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 32 langsung dengan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik sudut persegi [0, 1]² memiliki homologi lokal berbeda dari titik tepi lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gagasan barisan Mayer-Vietoris</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alat paling ampuh dan paling sering dipakai dalam Buku 32: Barisan Tepat Mayer-Vietoris untuk memecah ruang X = int(A) ∪ int(B).</p>
  <details>
  <summary><h3>A. Menulis rumus barisan tepat Mayer-Vietoris lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Menulis rumus barisan tepat Mayer-Vietoris lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan seluruh panah dan grup pada barisan tepat panjang Mayer-Vietoris dari dimensi n hingga n = 0.</p>
  <h4>Poin bahasan</h4><p>X = int(A) ∪ int(B); pola (A ∩ B) → (A ⊕ B) → X → (A ∩ B)_{n−1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X = int(A) ∪ int(B), terdapat barisan tepat panjang ... → H_n(A ∩ B) →^Φ H_n(A) ⊕ H_n(B) →^Ψ H_n(X) →^∂ H_{n−1}(A ∩ B) → ... (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hafalkan siklus tiga posisi: irisan (A ∩ B) → jumlah langsung potongan (A ⊕ B) → gabungan (X) → turun dimensi ke irisan (A ∩ B).</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk tereduksi juga berlaku selama A ∩ B ≠ ∅: akhiri di H̃₀(A ∩ B) → H̃₀(A) ⊕ H̃₀(B) → H̃₀(X) → 0! Latihan: Tuliskan barisan Mayer-Vietoris tereduksi untuk S¹ = A ∪ B dengan A, B dua busur terbuka saling tumpang tindih.</p>
  <h4>Batas Cakupan</h4><p>Teorema pusat Bab 7–9 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menurunkan langsung dari eksisi Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat X = int(A) ∪ int(B) (atau penebalan deformasi) saat memotong X menjadi dua bagian tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Arti tanda minus pada peta Φ(x) = (i_*(x), −j_*(x)) dan Ψ(a, b) = k_*(a) + l_*(b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Arti tanda minus pada peta Φ(x) = (i_*(x), −j_*(x)) dan Ψ(a, b) = k_*(a) + l_*(b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa tanda minus mutlak diperlukan agar komposisi Ψ ∘ Φ = 0 terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Φ(x) = (i_*(x), −j_*(x)); Ψ(a, b) = k_*(a) + l_*(b); bukti Ψ(Φ(x)) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Mayer-Vietoris, pemilihan Φ(x) = (i_*(x), −j_*(x)) dan Ψ(a, b) = k_*(a) + l_*(b) memastikan Ψ ∘ Φ = k_*i_* − l_*j_* = 0 karena k ∘ i = l ∘ j adalah inklusi A ∩ B ↪ X (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi langsung pada x ∈ H_n(A ∩ B): Ψ(Φ(x)) = k_*(i_*(x)) + l_*(−j_*(x)) = (k ∘ i)_*(x) − (l ∘ j)_*(x) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam S¹ = A ∪ B, generator x = [p] − [q] ∈ H̃₀(A ∩ B) dikirim ke (0, 0) di H̃₀(A) ⊕ H̃₀(B) = 0, sedangkan di H₁ bila Φ(x) = (a, −b) kita membaca tepat hubungan tempel antara batas A dan batas B! Latihan: Buktikan bahwa memilih tanda (+, +) pada keduanya akan menggagalkan Ψ ∘ Φ = 0.</p>
  <h4>Batas Cakupan</h4><p>Memperjelas aljabar di balik panah Mayer-Vietoris.</p>
  <h4>Keterkaitan</h4><p>Sangat penting saat menghitung H₁(T²) dan botol Klein di Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus sehingga salah membaca relasi 2a = 0 pada botol Klein menjadi 0 = 0.</p>
  </details>
  <details>
  <summary><h3>C. Bagaimana Mayer-Vietoris diturunkan dari barisan pendek rantai</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Bagaimana Mayer-Vietoris diturunkan dari barisan pendek rantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat hubungan langsung antara barisan pendek 0 → C_•(A ∩ B) → C_•(A) ⊕ C_•(B) → C_•(A) + C_•(B) → 0 dan eksisi.</p>
  <h4>Poin bahasan</h4><p>Inklusi C_•(A) + C_•(B) ↪ C_•(X) ekuivalensi homologi via Bab 5.C.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan tepat panjang Mayer-Vietoris lahir langsung dari barisan tepat pendek rantai 0 → C_•(A ∩ B) → C_•(A) ⊕ C_•(B) → C_•(A) + C_•(B) → 0 setelah mengganti H(C_•(A) + C_•(B)) dengan H(X) melalui eksisi (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga langkah: (1) cek Φ rantai injektif; (2) cek Ψ rantai surjektif; (3) gunakan eksisi X = int(A) ∪ int(B) untuk menyamakan homologi jumlah rantai dengan homologi X.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap rantai c ∈ C_n(A) + C_n(B) berformat c = a + b, dan ker(Ψ) terdiri atas pasangan (a, −a) dengan a ∈ C_n(A) ∩ C_n(B) = C_n(A ∩ B)! Latihan: Verifikasi ketepatan di suku tengah C_n(A) ⊕ C_n(B).</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan kesatuan seluruh teori Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.D, Bab 5.C, dan Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira Mayer-Vietoris berlaku otomatis bagi potongan tiga himpunan sekaligus tanpa bertahap.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi geometris peta penghubung ∂: H_n(X) → H_{n−1}(A ∩ B)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Interpretasi geometris peta penghubung ∂: H_n(X) → H_{n−1}(A ∩ B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca ∂[c] sebagai &#x27;memecah siklus c di X menjadi a ∈ A dan b ∈ B, lalu mengambil batas ∂a yang jatuh di irisan A ∩ B&#x27;.</p>
  <h4>Poin bahasan</h4><p>c = a + b ⇒ ∂a = −∂b ∈ C_{n−1}(A ∩ B); contoh lingkaran S¹ dipecah dua busur.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kelas [c] ∈ H_n(X) diwakili siklus c = a + b dengan a ∈ C_n(A) dan b ∈ C_n(B), maka ∂[c] = [∂a] = [−∂b] ∈ H_{n−1}(A ∩ B) (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Potong siklus tertutup c di sepanjang wilayah tumpang tindih A ∩ B menjadi dua potongan a dan b, lalu ambil batas geometris dari potongan a.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran S¹, siklus utama c dipecah menjadi busur atas a dan busur bawah b; batas busur atas adalah ∂a = [kanan] − [kiri] yang tepat merupakan generator H̃₀(A ∩ B) = ℤ! Latihan: Gambarkan citra ∂ pada generator H₂(S²) saat S² dipotong menjadi dua belahan terbuka.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan aljabar Mayer-Vietoris dengan intuisi pemotongan ruang.</p>
  <h4>Keterkaitan</h4><p>Memudahkan perhitungan di Bab 8 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengambil batas ∂(a + b) (pasti 0!) alih-alih batas dari satu potongan ∂a saja.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merancang potongan A dan B yang memenuhi syarat interior</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan merancang potongan A dan B yang memenuhi syarat interior.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih cara menebalkan dua bagian tertutup (seperti belahan bola utara/selatan) sedikit melewati garis batas agar X = int(A) ∪ int(B).</p>
  <h4>Poin bahasan</h4><p>Menebalkan Sⁿ di sekitar ekuator; menebalkan torus jadi dua tabung terbuka; irisan berdeformasi retrak.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam praktik, kita memilih A dan B sebagai lingkungan terbuka sedikit lebih besar dari potongan tertutup agar X = int(A) ∪ int(B) sekaligus menjaga tipe homotopi A, B, dan A ∩ B (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memotong X di sepanjang subruang C: perlebar sedikit kedua sisi melewati C membentuk pita terbuka sekitar C yang berdeformasi retrak ke C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S²: ambil A = S² \ {S} (≅ ℝ²) dan B = S² \ {N} (≅ ℝ²); keduanya terbuka, menutupi seluruh S², dan irisannya A ∩ B ≅ S¹ × (−1, 1) berdeformasi retrak ke S¹! Latihan: Rancang potongan terbuka A dan B serupa untuk torus T².</p>
  <h4>Batas Cakupan</h4><p>Keterampilan desain paling vital sebelum masuk Bab 8.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh soal Bab 8–9 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih potongan tertutup seperti belahan utara dan selatan persis di ekuator tanpa menebalkannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Menerapkan Mayer-Vietoris</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan Barisan Mayer-Vietoris pada ruang-ruang klasik paling terkenal: bola Sⁿ, torus T², botol Klein K, dan bidang proyektif ℝP².</p>
  <details>
  <summary><h3>A. Menghitung homologi bola Sⁿ secara induktif untuk semua n ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Menghitung homologi bola Sⁿ secara induktif untuk semua n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan isomorfisma H̃_k(Sⁿ) ≅ H̃_{k−1}(S^{n−1}) dan membuktikan H̃_k(Sⁿ) = ℤ tepat di k = n.</p>
  <h4>Poin bahasan</h4><p>A = Sⁿ \ {S} ≅ ℝⁿ; B = Sⁿ \ {N} ≅ ℝⁿ; A ∩ B ≃ S^{n−1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memotong Sⁿ menjadi A = Sⁿ \ {S} dan B = Sⁿ \ {N}, Mayer-Vietoris tereduksi langsung menghasilkan isomorfisma H̃_k(Sⁿ) ≅ H̃_{k−1}(S^{n−1}) untuk semua n ≥ 1 dan semua k (Hatcher, 2002, Bab 2, Korolari 2.14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena A dan B keduanya dapat diciutkan (H̃_k(A) = H̃_k(B) = 0), setiap segmen tepat langsung terjepit di antara dua nol: 0 → H̃_k(Sⁿ) →^∂ H̃_{k−1}(S^{n−1}) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus dasar S⁰ mempunyai H̃₀(S⁰) = ℤ; induksi memberi H̃₁(S¹) = ℤ, H̃₂(S²) = ℤ, dan secara umum H̃_n(Sⁿ) = ℤ serta 0 pada k ≠ n! Latihan: Tuliskan barisan tepat lengkap saat menghitung H_k(S³) dari H_k(S²).</p>
  <h4>Batas Cakupan</h4><p>Contoh paling terkenal dan paling bersih dari Mayer-Vietoris.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang di seluruh topologi aljabar dan Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan kasus n = 0 (H₀(S⁰) = ℤ², H̃₀(S⁰) = ℤ) dari kasus n ≥ 1 (H₀(Sⁿ) = ℤ, H̃₀(Sⁿ) = 0).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung homologi torus T² = S¹ × S¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Menghitung homologi torus T² = S¹ × S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memotong torus T² menjadi dua silinder terbuka A dan B yang irisannya homotopi ke gabungan lepas dua lingkaran S¹ ⊔ S¹.</p>
  <h4>Poin bahasan</h4><p>A ≃ S¹, B ≃ S¹, A ∩ B ≃ S¹ ⊔ S¹; peta Φ(1, 0) = (1, −1); hasil H₀ = ℤ, H₁ = ℤ², H₂ = ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memotong T² menjadi dua anulus terbuka bertumpang tindih, Mayer-Vietoris menghasilkan H₀(T²) = ℤ, H₁(T²) = ℤ², dan H₂(T²) = ℤ (Hatcher, 2002, Bab 2, Contoh 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Φ: H₁(A ∩ B) = ℤ² → H₁(A) ⊕ H₁(B) = ℤ²: kedua lingkaran irisan membungkus kedua silinder dengan arah sama sehingga Φ(a, b) = (a + b, −a − b); hitung ker(Φ) = ℤ dan coker(Φ) = ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari barisan tepat: H₂(T²) ≅ ker(Φ) = ℤ, dan H₁(T²) terpecah menjadi coker(Φ) ⊕ ker(H̃₀(A ∩ B) → 0) = ℤ ⊕ ℤ = ℤ²! Latihan: Jelaskan mengapa H̃₀(A ∩ B) = ℤ muncul dan menghasilkan satu salinan ℤ tambahan pada H₁(T²).</p>
  <h4>Batas Cakupan</h4><p>Penerapan penuh pertama di mana Φ tidak nol.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan botol Klein di 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua salinan ℤ pada H₁(T²) sama-sama berasal dari coker(Φ).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung homologi botol Klein K (munculnya torsi ℤ₂!)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Menghitung homologi botol Klein K (munculnya torsi ℤ₂!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memotong botol Klein K menjadi dua pita Möbius (atau dua silinder berpelintiran) untuk melihat lahirnya torsi ℤ₂ pada H₁(K) dan hilangnya H₂(K).</p>
  <h4>Poin bahasan</h4><p>A, B pita Möbius (≃ S¹); A ∩ B anulus (≃ S¹); Φ(1) = (2, −2); hasil H₁ = ℤ ⊕ ℤ₂, H₂ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk botol Klein K = M₁ ∪ M₂ dari dua pita Möbius yang ditempel di tepinya, Mayer-Vietoris memberi H₀(K) = ℤ, H₁(K) = ℤ ⊕ ℤ₂, dan H₂(K) = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tepi pita Möbius membungkus lingkar tengahnya sebanyak dua kali, tulis Φ: ℤ → ℤ ⊕ ℤ sebagai Φ(1) = (2, −2); lalu hitung ker(Φ) = 0 dan coker(Φ) = ℤ²/⟨(2, −2)⟩ ≅ ℤ ⊕ ℤ₂!</p>
  <h4>Contoh &amp; latihan</h4><p>Ubah basis ℤ² menjadi e₁ = (1, −1) dan e₂ = (0, 1); dalam basis ini Φ(1) = 2e₁, sehingga ℤ²/⟨2e₁⟩ = (ℤ/2ℤ) ⊕ ℤ ≅ ℤ₂ ⊕ ℤ! Latihan: Hitung homologi satu pita Möbius tunggal dan bandingkan dengan K.</p>
  <h4>Batas Cakupan</h4><p>Contoh perdana munculnya torsi pada homologi permukaan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan orientabilitas pada H₂.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan hasil bagi ℤ²/⟨(2, −2)⟩ menjadi ℤ (keliru melupakan faktor bersama 2!).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung homologi bidang proyektif nyata ℝP²</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Menghitung homologi bidang proyektif nyata ℝP².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memotong ℝP² menjadi pita Möbius A (≃ S¹) dan cakram terbuka B (kontraktibel) dengan irisan anulus A ∩ B (≃ S¹).</p>
  <h4>Poin bahasan</h4><p>A ≃ S¹, B ≃ pt, A ∩ B ≃ S¹; Φ: ℤ → ℤ adalah perkalian ×2; H₁ = ℤ₂, H₂ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bidang proyektif nyata ℝP², Mayer-Vietoris menghasilkan H₀(ℝP²) = ℤ, H₁(ℝP²) = ℤ₂, dan H_k(ℝP²) = 0 untuk k ≥ 2 (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan segmen 0 → H₂(ℝP²) → H₁(S¹) →^{×2} H₁(S¹) → H₁(ℝP²) → 0; karena ×2 injektif, H₂ = 0 dan H₁ ≅ ℤ/2ℤ = ℤ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan dengan H₁(S²) = 0 dan H₂(S²) = ℤ: meskipun ℝP² memiliki selisih sederhana (mengidentifikasi titik antipodal pada S²), homologinya berubah drastis menjadi H₁ = ℤ₂ dan H₂ = 0! Latihan: Tuliskan perubahan hasil bagi bila peta penggulungan ×2 diganti ×m (ruang lensa / dunce cap).</p>
  <h4>Batas Cakupan</h4><p>Contoh terpendek munculnya torsi dari Mayer-Vietoris.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Buku 29 dan 33.</p>
  <h4>Kesalahan umum</h4><p>Menulis H₁(ℝP²) = 0 karena menyangka cakram B menutupi seluruh lubang pita Möbius.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merangkum tabel 4 ruang klasik dari Mayer-Vietoris</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan merangkum tabel 4 ruang klasik dari Mayer-Vietoris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi hasil H₀, H₁, H₂ untuk S², T², K, dan ℝP² sekaligus mengaitkannya dengan sifat orientabilitas.</p>
  <h4>Poin bahasan</h4><p>Orientabel (S², T²): H₂ = ℤ; non-orientabel (K, ℝP²): H₂ = 0 dan torsi ℤ₂ di H₁.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk permukaan kompak terhubung tertutup, H₂(M) bernilai ℤ tepat ketika M orientabel dan bernilai 0 disertai torsi ℤ₂ di H₁ ketika M non-orientabel (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 baris × 3 kolom (H₀, H₁, H₂) dan cek pola pasangan (H₂ = ℤ, bebas torsi) vs (H₂ = 0, ada ℤ₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci tabel: S² → (ℤ, 0, ℤ); T² → (ℤ, ℤ², ℤ); K → (ℤ, ℤ ⊕ ℤ₂, 0); ℝP² → (ℤ, ℤ₂, 0). Latihan: Prediksikan tabel (H₀, H₁, H₂) untuk jumlah terhubung ℝP² # ℝP² (isomorfik botol Klein!).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan akhir Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 9 (homologi gabungan umum).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan ruang non-orientabel bisa mempunyai H₂ = ℤ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menghitung homologi gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas Mayer-Vietoris untuk menghitung homologi jumlah terhubung permukaan (M₁ # M₂), suspensi SX, dan gabungan ruang di sepanjang subruang.</p>
  <details>
  <summary><h3>A. Homologi suspensi ruang SX = CX_+ ∪ CX_−</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Homologi suspensi ruang SX = CX_+ ∪ CX_−.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rumus suspensi H̃_{k+1}(SX) ≅ H̃_k(X) dengan memotong SX menjadi dua kerucut terbuka yang beririsan pada X × (−1, 1).</p>
  <h4>Poin bahasan</h4><p>Kerucut CX dapat diciutkan; A ∩ B ≃ X; pergeseran dimensi +1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap ruang topologi tak kosong X, suspensi SX memenuhi isomorfisma H̃_{k+1}(SX) ≅ H̃_k(X) untuk semua k ≥ 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Potong SX menjadi dua kerucut terbuka A dan B (keduanya H̃ = 0!), lalu gunakan segmen tepat 0 → H̃_{k+1}(SX) →^∂ H̃_k(X) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Suspensi lingkaran S(S¹) homeomorfik ke S², sehingga langsung memberi H̃₂(S²) ≅ H̃₁(S¹) = ℤ! Suspensi torus S(T²) langsung mempunyai H̃₀=0, H̃₁=0, H̃₂=ℤ², H̃₃=ℤ! Latihan: Hitung seluruh grup homologi suspensi bidang proyektif S(ℝP²).</p>
  <h4>Batas Cakupan</h4><p>Pabrik pembuat contoh ruang dengan torsi di dimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 8.A (bola Sⁿ) ke sembarang ruang X.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 pada indeks dimensi (menulis H̃_k(SX) ≅ H̃_k(X) alih-alih H̃_{k+1}(SX)).</p>
  </details>
  <details>
  <summary><h3>B. Homologi jumlah terhubung dua torus T² # T² (genus g)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Homologi jumlah terhubung dua torus T² # T² (genus g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung homologi permukaan orientabel bergenus g dengan memotong satu cakram terbuka dan menempel sepanjang lingkaran S¹.</p>
  <h4>Poin bahasan</h4><p>T² \ D² ≃ S¹ ∨ S¹; H₁ = ℤ²ᵍ, H₂ = ℤ; peta Φ(1) = (0, 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk permukaan orientabel kompak tertutup Σ_g bergenus g ≥ 1, Mayer-Vietoris memberikan H₀(Σ_g) = ℤ, H₁(Σ_g) = ℤ²ᵍ, dan H₂(Σ_g) = ℤ (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Potong Σ_g menjadi A = T² \ D² (≃ S¹ ∨ S¹) dan B = Σ_{g−1} \ D² yang beririsan pada anulus (≃ S¹); gunakan fakta lingkaran tepi merupakan produk komutator [a, b] = 0 di abelianisasi H₁!</p>
  <h4>Contoh &amp; latihan</h4><p>Karena batas lingkaran tepi T² \ D² tepat sama dengan a + b − a − b = 0 di H₁(A), maka Φ: H₁(S¹) → H₁(A) ⊕ H₁(B) bernilai peta nol! Ini menghasilkan ker(Φ) = ℤ (→ H₂ = ℤ) dan coker(Φ) = ℤ² ⊕ ℤ^{2g−2} = ℤ²ᵍ! Latihan: Hitung seluruh grup H_k(Σ₃) untuk torus berlubang tiga.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Buku 32 dengan klasifikasi permukaan Buku 29.</p>
  <h4>Keterkaitan</h4><p>Aplikasi paling berharga dari Mayer-Vietoris permukaan.</p>
  <h4>Kesalahan umum</h4><p>Mengira menempelkan dua torus T² # T² mengurangi H₂ menjadi ℤ² alih-alih tetap ℤ.</p>
  </details>
  <details>
  <summary><h3>C. Homologi gabungan ruang di sepanjang dua titik (X ∪_{2pt} Y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Homologi gabungan ruang di sepanjang dua titik (X ∪_{2pt} Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bagaimana menempelkan dua ruang terhubung di dua titik berbeda menambah tepat satu salinan ℤ pada H₁.</p>
  <h4>Poin bahasan</h4><p>A ∩ B = {p, q} ⇒ H̃₀(A ∩ B) = ℤ; H₁ bertambah +ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Menempelkan dua ruang terhubung-lintasan X dan Y di sepanjang dua titik (misal membentuk pegangan) menghasilkan H₁ ≅ H₁(X) ⊕ H₁(Y) ⊕ ℤ dan H_k ≅ H_k(X) ⊕ H_k(Y) untuk k ≥ 2 (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta H̃₀({p, q}) = ℤ dan H_k({p, q}) = 0 untuk semua k ≥ 1, lalu baca barisan tepat Mayer-Vietoris tereduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempelkan dua bola S² pada kutub utara dan kutub selatannya menghasilkan satu lubang lingkar 1D tambahan sehingga H₀ = ℤ, H₁ = ℤ, H₂ = ℤ², dan H_k = 0 lainnya! Latihan: Hitung seluruh grup H_k jika dua lingkaran S¹ ditempel pada 2 titik berbeda (membentuk huruf Θ).</p>
  <h4>Batas Cakupan</h4><p>Memperjelas asal-usul H₁ pada graf.</p>
  <h4>Keterkaitan</h4><p>Kontras menarik terhadap gabungan baji (1 titik) di Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira menempel dua ruang di 2 titik sama seperti baji 1 titik (lupa tambahan +ℤ di H₁).</p>
  </details>
  <details>
  <summary><h3>D. Homologi baji bola dengan S¹ dan gabungan lepas X ⊔ Y</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Homologi baji bola dengan S¹ dan gabungan lepas X ⊔ Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kasus paling sederhana gabungan lepas (A ∩ B = ∅) dan membandingkannya dengan baji satu titik.</p>
  <h4>Poin bahasan</h4><p>H_k(X ⊔ Y) ≅ H_k(X) ⊕ H_k(Y) untuk semua k ≥ 0; H̃_k(X ∨ Y) ≅ H̃_k(X) ⊕ H̃_k(Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gabungan lepas X ⊔ Y, berlaku H_k(X ⊔ Y) ≅ H_k(X) ⊕ H_k(Y) di seluruh dimensi k ≥ 0 termasuk k = 0 (Hatcher, 2002, Bab 2, Proposisi 2.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat aditif langsung tanpa panah silang karena A ∩ B = ∅ berarti seluruh H_k(A ∩ B) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = S¹ ⊔ S²: H₀ = ℤ², H₁ = ℤ, H₂ = ℤ; bandingkan dengan baji X&#x27; = S¹ ∨ S²: H₀ = ℤ, H₁ = ℤ, H₂ = ℤ! Latihan: Hitung H_k untuk gabungan lepas tiga torus T² ⊔ T² ⊔ T².</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dasar sebelum masuk kasus hasil bagi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan komponen pada H₀ untuk gabungan lepas X ⊔ Y.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merakit homologi dari dua potongan beririsan lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan merakit homologi dari dua potongan beririsan lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung homologi ruang berbentuk kapsul/gelembung yang dibentuk dari dua ruang uji beririsan pada satu lingkaran S¹.</p>
  <h4>Poin bahasan</h4><p>A = S² \ D², B = ℝP² \ D², A ∩ B ≃ S¹; identifikasi hasil = ℝP².</p>
  <h4>Definisi &amp; notasi</h4><p>Pemotongan ruang majemuk menjadi dua bagian standar beririsan pada S¹ selalu dapat diselesaikan dengan mengevaluasi satu peta Φ: ℤ → H₁(A) ⊕ H₁(B) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung H₁(A) dan H₁(B), tentukan citra generator lingkaran irisan di masing-masing bagian, lalu ambil kernel dan kokernel dari Φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Dua salinan ℝP² ditempel sepanjang cakram terbuka (ℝP² # ℝP²): A dan B masing-masing pita Möbius (≃ S¹), irisan ≃ S¹, Φ(1) = (2, −2) → kembali ke botol Klein dengan H₁ = ℤ ⊕ ℤ₂, H₂ = 0! Latihan: Hitung H₁ dan H₂ untuk jumlah terhubung T² # ℝP².</p>
  <h4>Batas Cakupan</h4><p>Latihan integratif Bab 8–9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan kelas 2a pada tepi pita Möbius saat menghitung jumlah terhubung non-orientabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran hasil bagi ruang rumit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan pasangan baik H_n(X, A) ≅ H̃_n(X/A) untuk menafsirkan dan menghitung homologi ruang hasil bagi yang rumit seperti S² / {p, q} dan ℝPⁿ.</p>
  <details>
  <summary><h3>A. Menghitung homologi bola dengan dua titik ditempel S² / {p, q}</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Menghitung homologi bola dengan dua titik ditempel S² / {p, q}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan isomorfisma H_n(S², {p, q}) ≅ H̃_n(S² / {p, q}) alih-alih mencoba memotong ruang hasil bagi secara langsung.</p>
  <h4>Poin bahasan</h4><p>Pasangan (S², {p, q}) baik; H̃₀({p, q}) = ℤ; hasil H₁ = ℤ, H₂ = ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ruang hasil bagi S² / {p, q} (bola dengan dua titik kutub diidentifikasi), barisan tepat pasangan (S², {p, q}) langsung memberi H₀ = ℤ, H₁ = ℤ, dan H₂ = ℤ (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti H̃_n(S² / {p, q}) menjadi H_n(S², {p, q}), lalu masukkan H̃_k(S²) dan H̃_k({p, q}) ke dalam barisan tepat pasangan tereduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dimensi 2: 0 → H₂(S²) → H₂(S², {p, q}) → 0 memberi H₂ = ℤ. Di dimensi 1: 0 → H₁(S², {p, q}) → H̃₀({p, q}) → 0 memberi H₁ = ℤ! (Secara geometris ini homotopi ke S² ∨ S¹!). Latihan: Hitung semua grup H_k untuk S² dengan 3 titik berbeda ditempel jadi satu.</p>
  <h4>Batas Cakupan</h4><p>Trik pasangan baik jauh lebih cepat daripada menggambar potongan di ruang hasil bagi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengira S² / {p, q} homeomorfik ke torus T² (salah: H₁(T²) = ℤ² ≠ ℤ!).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung homologi torus yang satu lingkarannya diciutkan T² / S¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Menghitung homologi torus yang satu lingkarannya diciutkan T² / S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung H_k(T² / (S¹ × {pt})) melalui barisan tepat pasangan (T², S¹ × {pt}).</p>
  <h4>Poin bahasan</h4><p>Inklusi i_*: ℤ → ℤ² injektif (memetakan 1 ke (1, 0)); coker = ℤ; hasil H₁ = ℤ, H₂ = ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pasangan baik (T², S¹ × {pt}), inklusi S¹ ↪ T² bersifat injektif pada H₁ sehingga barisan tepat pasangan menghasilkan H̃₁(T²/S¹) = ℤ dan H̃₂(T²/S¹) = ℤ (Munkres, 1984, Bab 3, §24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 0 → H₂(T²) → H₂(T², S¹) → H₁(S¹) →^{i_*} H₁(T²) → H₁(T², S¹) → 0, substitusi i_*(1) = (1, 0) (injektif!), lalu baca H₂ = ℤ dan H₁ = ℤ²/⟨(1, 0)⟩ = ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Secara geometris, menciutkan satu lingkaran meridian torus menghasilkan &#x27;bola dengan dua kutub menempel&#x27; (pinched torus), yang homotopi ke S² ∨ S¹! Latihan: Hitung H_k untuk T² / (S¹ ∨ S¹) (menciutkan kedua lingkaran pembentuk menjadi satu titik → S²!).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan geometri pemencetan dengan aljabar inklusi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi homologi sel Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mengira menciutkan satu lingkaran pada T² menghasilkan bola S² biasa (lupa masih ada satu lubang H₁ = ℤ!).</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan isomorfisma H_k(X, A) ≅ H̃_k(X/A) lewat ruang kerucut</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Membuktikan isomorfisma H_k(X, A) ≅ H̃_k(X/A) lewat ruang kerucut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alternatif konstruksi ruang X ∪_A CA (menempelkan kerucut pada A) sebagai cara membuktikan hasil bagi secara bersih.</p>
  <h4>Poin bahasan</h4><p>X ∪_A CA ≃ X/A (bila pasangan baik); eksisi kerucut CA \ {v}.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika (X, A) pasangan baik, ruang X ∪_A CA homotopi ekuivalen terhadap X/A, dan eksisi pada puncak kerucut membuktikan H_k(X ∪_A CA, CA) ≅ H_k(X, A) (Hatcher, 2002, Bab 2, Proposisi 2.22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan kerucut CA sepanjang A → kerucut dapat diciutkan sehingga H̃_k(X ∪ CA) ≅ H_k(X ∪ CA, CA) → buang ujung kerucut via eksisi → diperoleh H_k(X, A).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (S², {p, q}), menempelkan kerucut pada {p, q} sama saja dengan menyambungkan kedua kutub bola memakai satu busur garis lurus (sumbu bumi)! Maka S² ∪_{2pt} [0, 1] jelas homotopi ke S² ∨ S¹! Latihan: Gambarkan secara intuitif ruang yang terbentuk bila sebuah garis dipasang menghubungkan dua titik pada lingkaran S¹.</p>
  <h4>Batas Cakupan</h4><p>Memberi visualisasi geometris yang sangat kuat bagi ruang hasil bagi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 5.D dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menempelkan kerucut CA pada A selalu menghasilkan ruang yang sama dengan X/A untuk subruang A patologis.</p>
  </details>
  <details>
  <summary><h3>D. Menangani ruang hasil bagi ℝPⁿ dari pasangan (Dⁿ, S^{n−1})</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Menangani ruang hasil bagi ℝPⁿ dari pasangan (Dⁿ, S^{n−1}).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan pandangan ringkas bagaimana menempelkan Dⁿ pada ℝP^{n−1} melalui peta 2-ke-1 melahirkan hubungan rekursif homologi ℝPⁿ.</p>
  <h4>Poin bahasan</h4><p>ℝPⁿ / ℝP^{n−1} ≅ Sⁿ; pasangan baik (ℝPⁿ, ℝP^{n−1}); cikal bakal kompleks sel Buku 33.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan baik (ℝPⁿ, ℝP^{n−1}) memiliki hasil bagi ℝPⁿ / ℝP^{n−1} homeomorfik terhadap bola Sⁿ, sehingga H_k(ℝPⁿ, ℝP^{n−1}) ≅ H̃_k(Sⁿ) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan barisan tepat pasangan (ℝPⁿ, ℝP^{n−1}) untuk membuktikan bahwa H_k(ℝPⁿ) ≅ H_k(ℝP^{n−1}) bagi semua k lebih kecil dari n − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari barisan tepat 0 → H_k(ℝP^{n−1}) → H_k(ℝPⁿ) → 0 untuk k ≤ n − 2, sifat H₁(ℝPⁿ) = ℤ₂ yang sudah dihitung pada ℝP² otomatis bertahan untuk seluruh ℝPⁿ dengan n ≥ 2! Latihan: Tuliskan barisan tepat pasangan untuk (ℝP³, ℝP²) pada dimensi k = 3, 2, 1.</p>
  <h4>Batas Cakupan</h4><p>Transisi alami menuju homologi sel Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8.D dengan Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah sel berdimensi 3 pada ℝP² untuk membentuk ℝP³ mengubah grup H₁.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menafsirkan tiga ruang hasil bagi lewat pasangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan menafsirkan tiga ruang hasil bagi lewat pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seluruh grup homologi bagi tiga ruang hasil bagi: S¹ / {a, b}, D² / S¹, dan (S¹ × [0, 1]) / (S¹ × {0, 1}).</p>
  <h4>Poin bahasan</h4><p>Tiga pasangan baik; substitusi langsung ke barisan tepat pasangan; verifikasi geometris.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali sebuah ruang ditulis sebagai hasil bagi X/A dari pasangan baik, barisan tepat (X, A) mengubah masalah yang sulit menjadi perhitungan sederhana pada X dan A (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan (X, A), masukkan grup homologi tereduksi X dan A ke barisan tepat, lalu tafsirkan kembali hasilnya secara geometris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (S¹ × [0, 1]) / (S¹ × {0, 1}): hasil baginya adalah dua tutup silinder yang ditempel menjadi satu titik (seperti bola tercapit!). Dari pasangan (S¹ × [0, 1], S¹ × {0, 1}) — di mana S¹ × [0, 1] ≃ S¹ dan S¹ × {0, 1} ≅ S¹ ⊔ S¹ — diperoleh H₀ = ℤ, H₁ = ℤ, H₂ = ℤ! Latihan: Hitung homologi D² / S¹ dan S¹ / {a, b} (dua titik berbeda di lingkaran).</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis penutup blok teori Bab 1–10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan apakah {a, b} diciutkan menjadi satu titik (menghasilkan S¹ ∨ S¹) atau dibiarkan terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel alat dan kegunaannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh perkakas hitung Buku 32 (barisan tepat pendek, pasangan, eksisi, Mayer-Vietoris, pasangan baik) dalam satu tabel keputusan praktis.</p>
  <details>
  <summary><h3>A. Merumuskan kolom alat, syarat pakai, keluaran, dan contoh khas</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Merumuskan kolom alat, syarat pakai, keluaran, dan contoh khas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan struktur lima kolom baku: Nama Alat, Syarat Pakai, Bentuk Hubungan/Keluaran, Keunggulan Utama, dan Contoh Khas.</p>
  <h4>Poin bahasan</h4><p>Struktur 5 kolom baku; pemetaan masalah → alat paling cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Memilih alat homologi yang tepat dari lima perkakas standar Buku 32 memangkas panjang pembuktian secara signifikan (Hatcher, 2002, Bab 2, §2.1–§2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun header 5 kolom konsisten dan wajibkan setiap baris mencantumkan syarat mutlak yang harus dicek sebelum alat dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris acuan: Mayer-Vietoris | X = int(A) ∪ int(B) | MV panjang A∩B → A⊕B → X | Menghitung ruang gabungan | Sⁿ, T², K, ℝP². Latihan: Susun baris kerangka serupa untuk Teorema Eksisi.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan nama alat tanpa mencantumkan syarat pakainya (seperti syarat interior atau pasangan baik).</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris lima alat utama Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris lima alat utama Buku 32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi baris perbandingan antara Splitting Lemma, Barisan Pasangan, Eksisi, Mayer-Vietoris, dan Pasangan Baik.</p>
  <h4>Poin bahasan</h4><p>Lima baris terisi lengkap; perbandingan keunggulan masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelima alat ini saling menopang: Splitting Lemma memecah barisan tepat, pasangan mengurus relatif, eksisi membuang interior, Mayer-Vietoris memotong gabungan, dan pasangan baik mengurus hasil bagi (Munkres, 1984, Bab 3, §23–§25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kelima baris dengan satu rumus inti dan satu ruang ikon di setiap baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Pasangan Baik: A tertutup + lingkungan V retrak deformasi ke A | H_n(X, A) ≅ H̃_n(X/A) | Mengubah hasil bagi jadi relatif | S²/{p, q}, T²/S¹. Latihan: Tandai alat mana yang paling tepat untuk membuktikan ℝᵐ ≇ ℝⁿ.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan utama seluruh Buku 32.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada Bab 13–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira Mayer-Vietoris selalu lebih cepat daripada pasangan baik untuk ruang hasil bagi X/A.</p>
  </details>
  <details>
  <summary><h3>C. Tabel hasil homologi ruang-ruang baku Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Tabel hasil homologi ruang-ruang baku Buku 32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan satu tabel referensi cepat H₀, H₁, H₂, H₃ bagi ruang: pt, S¹, S², Sⁿ, T², K, ℝP², dan Σ₂.</p>
  <h4>Poin bahasan</h4><p>Delapan ruang klasik; kolom H₀, H₁, H₂, H₃; penanda torsi dan orientabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Menguasai tabel homologi delapan ruang dasar memungkinkan verifikasi cepat pada langkah perhitungan ruang yang lebih kompleks (Hatcher, 2002, Bab 2, §2.1–§2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh hasil yang sudah dibuktikan pada Bab 4, 6, 8, dan 9 ke dalam tabel seragam, lalu cek konsistensi H₀ = ℤ untuk semua ruang terhubung-lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Σ₂ (torus genus 2): H₀ = ℤ | H₁ = ℤ⁴ | H₂ = ℤ | H₃ = 0. Baris K (botol Klein): H₀ = ℤ | H₁ = ℤ ⊕ ℤ₂ | H₂ = 0 | H₃ = 0. Latihan: Tambahkan baris ke-9 untuk S¹ ∨ S² dan baris ke-10 untuk ℝP³.</p>
  <h4>Batas Cakupan</h4><p>Bank jawaban referensi cepat.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk mengaudit perkiraan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis H₂(ℝP²) = ℤ atau lupa mencatat torsi ℤ₂ pada H₁(K).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris terhadap syarat topologis</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris terhadap syarat topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap alat dipakai hanya saat syarat topologisnya sah dan memeriksa keterkaitan H₀–H₂.</p>
  <h4>Poin bahasan</h4><p>Cek A ≠ ∅ untuk tereduksi; cek cl(Z) ⊆ int(A) untuk eksisi; cek X = int(A) ∪ int(B) untuk MV.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran satu syarat topologis pada barisan tepat atau eksisi langsung menghasilkan perhitungan grup yang keliru (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit 3 pertanyaan sebelum menerima hasil: (1) apakah syarat interior/pasangan baik terpenuhi? (2) apakah panah tanda minus benar? (3) apakah H₀ sesuai jumlah komponen?</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah perhitungan untuk torus T² menghasilkan H₀ = ℤ², pasti ada kesalahan membaca ujung kanan H̃₀(A ∩ B) → H̃₀(A) ⊕ H̃₀(B)! Latihan: Periksa kesalahan apa yang menyebabkan seseorang mendapat H₂(S²) = 0.</p>
  <h4>Batas Cakupan</h4><p>Checklist keamanan pembuktian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek aljabar kernel/kokernel tanpa memverifikasi syarat interior potongan ruang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memilih alat tercepat untuk lima soal baru</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan memilih alat tercepat untuk lima soal baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketepatan memilih satu dari lima alat Buku 32 untuk lima masalah homologi yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Lima masalah: D³/S², S² \ {p,q}, ℝP² × {0} ⊂ ℝP², graf bunga 3 kelopak, Σ₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Identifikasi alat pertama yang tepat mencegah perhitungan berputar-putar yang tidak perlu (Hatcher, 2002, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan tiap soal ke satu nama alat dan tulis tepat 1 kalimat alasan pemilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci cepat: (1) D³/S² → Pasangan Baik; (2) graf 3 kelopak → Baji (S¹∨S¹∨S¹); (3) Σ₃ → Mayer-Vietoris; (4) T² di dalam ℝ³ → cek MV/Künneth; (5) homologi lokal di titik → Eksisi. Latihan: Pilih alat terbaik untuk menghitung H_k(S¹ × D² / S¹ × S¹).</p>
  <h4>Batas Cakupan</h4><p>Latihan strategi pembuktian.</p>
  <h4>Keterkaitan</h4><p>Menuju Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memotong baji 3 lingkaran memakai eksisi bertumpuk alih-alih sifat baji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum barisan tepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima kekeliruan tersering saat bekerja dengan barisan tepat, eksisi, dan Mayer-Vietoris beserta saksi perbaikannya.</p>
  <details>
  <summary><h3>A. Mengira B ≅ A ⊕ C dari sembarang barisan tepat pendek</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Mengira B ≅ A ⊕ C dari sembarang barisan tepat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan aljabar paling umum: menganggap semua barisan tepat pendek otomatis terpecah.</p>
  <h4>Poin bahasan</h4><p>Saksi 0 → ℤ₂ → ℤ₄ → ℤ₂ → 0; saksi 0 → ℤ →^{×2} ℤ → ℤ₂ → 0; peran grup bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada barisan tepat pendek 0 → A → B → C → 0, jumlah langsung B ≅ A ⊕ C hanya terjamin jika C bebas atau terdapat homomorfisma pemecah (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah grup kanan C adalah grup abelian bebas (ℤ^k) sebelum menyimpulkan B ≅ A ⊕ C.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis B = ℤ ⊕ ℤ₂ dari 0 → ℤ → B → ℤ₂ → 0 adalah cacat fatal karena B = ℤ (via peta ×2) juga tepat! Latihan: Berikan satu saksi dari barisan Mayer-Vietoris atau pasangan di mana peta perkalian ×2 muncul.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan aljabar nomor satu di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung memecah setiap 0 → A → B → C → 0 tanpa mengecek apakah C mengandung torsi.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan syarat interior pada eksisi dan Mayer-Vietoris</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Mengabaikan syarat interior pada eksisi dan Mayer-Vietoris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan contoh potongan tertutup tanpa penebalan yang meruntuhkan Mayer-Vietoris (seperti himpunan Cantor atau sisir topologi).</p>
  <h4>Poin bahasan</h4><p>A ∪ B tertutup namun X ≠ int(A) ∪ int(B); cara aman: tebalkan sedikit.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat X = int(A) ∪ int(B) mutlak wajib pada Mayer-Vietoris; tanpa syarat ini, terdapat ruang patologis di mana barisan tepat gagal total (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali memilih A dan B tertutup pada ruang wajar, nyatakan secara eksplisit bahwa Anda menebalkannya menjadi lingkungan terbuka A&#x27; dan B&#x27; yang berdeformasi retrak ke A dan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran S¹, menulis A = busur atas tertutup dan B = busur bawah tertutup tanpa menebalkannya ke dua busur terbuka membuat x = (±1, 0) gagal masuk int(A) ∪ int(B)! Latihan: Mengapa pada pasangan (ℝ, ℚ) dan (ℝ, ℝ \ ℚ), syarat Mayer-Vietoris gagal total?</p>
  <h4>Batas Cakupan</h4><p>Disiplin topologis sebelum menyentuh aljabar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.B dan 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap gabungan X = A ∪ B memenuhi Mayer-Vietoris secara otomatis.</p>
  </details>
  <details>
  <summary><h3>C. Salah membaca tanda dan indeks pada peta penghubung ∂</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Salah membaca tanda dan indeks pada peta penghubung ∂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa ∂ selalu menurunkan dimensi dari n ke n − 1, dan Φ pada Mayer-Vietoris memakai pasangan tanda (+, −).</p>
  <h4>Poin bahasan</h4><p>∂: H_n → H_{n−1}; kesalahan menulis H_n(X) → H_n(A ∩ B); dampak tanda pada botol Klein.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan arah dimensi atau hilangnya tanda minus pada Φ membuat kernel dan kokernel bergeser secara diam-diam (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu tiap segmen: pastikan indeks grup tepat turun satu langkah hanya ketika melintasi panah ∂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada botol Klein K: bila Φ(1) = (2, −2) diganti Φ(1) = (2, 2), kebetulan ℤ²/⟨(2, 2)⟩ masih ℤ ⊕ ℤ₂; namun bila pada T² Φ(a, b) = (a + b, −a − b) salah tanda menjadi (a + b, a − b), maka ker berubah dari ℤ menjadi 0 (H₂ lenyap!). Latihan: Hitung ker dan coker dari ψ(a, b) = (a + b, a − b) pada ℤ² → ℤ².</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kesalahan hitung yang paling sering merusak hasil akhir.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.D dan 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis semua grup dalam satu baris barisan tepat memakai indeks n yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Lupa membedakan H₀ dan H̃₀ pada pasangan dengan A = ∅</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Lupa membedakan H₀ dan H̃₀ pada pasangan dengan A = ∅.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan saat mengganti H_n dengan homologi tereduksi pada pasangan (X, ∅).</p>
  <h4>Poin bahasan</h4><p>H̃₀(X) ⊕ ℤ = H₀(X) untuk X ≠ ∅; aturan aman A ≠ ∅ untuk versi tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan homologi tereduksi pada barisan tepat pasangan dan Mayer-Vietoris mensyaratkan A ≠ ∅ (dan A ∩ B ≠ ∅) agar tidak muncul suku H̃_{−1}(∅) = ℤ (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sebelum menulis simbol tilde (~): pastikan himpunan terkecil (A atau A ∩ B) tidak kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = S¹ ⊔ S² (A ∩ B = ∅): memakai versi tereduksi naif ... → 0 → H̃₀(S¹) ⊕ H̃₀(S²) → H̃₀(X) → 0 memberi 0 → 0 → ℤ → 0 (KONTRADIKSI!). Pakai versi biasa H₀! Latihan: Mengapa versi biasa H₀ langsung memberi jawaban benar H₀(X) = ℤ²?</p>
  <h4>Batas Cakupan</h4><p>Jebakan klasik pada ruang tidak terhubung.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 3.C dan 7.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis simbol H̃₀ pada setiap perhitungan Mayer-Vietoris tanpa memeriksa A ∩ B ≠ ∅.</p>
  </details>
  <details>
  <summary><h3>E. Mengira homologi relatif H_n(X, A) sama dengan H_n(X \ A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Mengira homologi relatif H_n(X, A) sama dengan H_n(X \ A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantah kesalahpahaman ini memakai contoh paling mencolok: (D², S¹) vs D² \ S¹.</p>
  <h4>Poin bahasan</h4><p>H₂(D², S¹) = ℤ sedangkan H₂(D² \ S¹) = H₂(ℝ²) = 0!</p>
  <h4>Definisi &amp; notasi</h4><p>Homologi relatif H_n(X, A) bekerja dengan menciutkan A menjadi satu titik (pada pasangan baik), bukan dengan membuang A (Munkres, 1984, Bab 3, §24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengingat bedanya: tanyakan apa yang tersisa saat tepi cakram D² disatukan (bola S² → H₂ = ℤ) vs dibuang (bidang terbuka ℝ² → H₂ = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (D², S¹): H₂(D², S¹) = ℤ, sedangkan ruang selisih D² \ S¹ adalah cakram terbuka yang dapat diciutkan sehingga H₂(D² \ S¹) = 0! Latihan: Bandingkan pula H₁([0, 1], {0, 1}) terhadap H₁((0, 1)).</p>
  <h4>Batas Cakupan</h4><p>Meluruskan salah kaprah geometris paling mendasar tentang homologi relatif.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.A dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pasangan (X, A) dengan ruang selisih X \ A saat menghitung homologi relatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan barisan tepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat untuk mengasah perhitungan aljabar pada barisan tepat pendek, panjang, dan pasangan ruang.</p>
  <details>
  <summary><h3>A. Soal potongan barisan tepat pendek dan pemecahan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal potongan barisan tepat pendek dan pemecahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan grup hilang dan status terpecah dari empat barisan tepat pendek yang diberikan.</p>
  <h4>Poin bahasan</h4><p>0 → ℤ → B → ℤ³ → 0; 0 → ℤ₃ → B → ℤ → 0; 0 → ℤ →^{×5} ℤ → C → 0; 0 → A → ℤ⁶ → ℤ₂ → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap barisan tepat pendek dengan grup kanan abelian bebas ℤ^k langsung terpecah tanpa perlu memeriksa peta pemecah eksplisit (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dulu apakah kanan bebas; bila tidak, gunakan Teorema Isomorfisma Pertama untuk menghitung kernel atau hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: 0 → ℤ →^{×5} ℤ → C → 0 memberi C ≅ ℤ/5ℤ = ℤ₅. Soal: 0 → ℤ₃ → B → ℤ → 0 langsung terpecah sehingga B ≅ ℤ₃ ⊕ ℤ! Latihan: Tentukan grup A yang mungkin pada 0 → A → ℤ⁶ → ℤ₂ → 0 (ingat ℤ⁶ = grup bebas rank 6!).</p>
  <h4>Batas Cakupan</h4><p>Latihan aljabar murni pembuka.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan 0 → A → ℤ → ℤ₂ → 0 mempunyai A = ℤ₂ (seharusnya A = 2ℤ ≅ ℤ!).</p>
  </details>
  <details>
  <summary><h3>B. Soal menghitung homologi pasangan ruang sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal menghitung homologi pasangan ruang sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seluruh grup H_k(X, A) untuk pasangan (ℝ², ℝ² \ {0}), (S¹, S⁰), dan (D², {0}).</p>
  <h4>Poin bahasan</h4><p>Substitusi H̃_k(X) dan H̃_k(A); analisis panah inklusi i_*; baca segmen tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pasangan (S¹, S⁰), kedua titik kutub membagi lingkaran menjadi dua busur yang masing-masing menjadi siklus relatif berdimensi 1 sehingga H₁(S¹, S⁰) ≅ ℤ² (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan barisan tepat tereduksi mulai dari n = 2 turun ke n = 0, isi grup X dan A yang diketahui, lalu selesaikan tiap grup (X, A).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (S¹, S⁰): 0 → H₁(S¹) → H₁(S¹, S⁰) → H̃₀(S⁰) → 0 yaitu 0 → ℤ → H₁(S¹, S⁰) → ℤ → 0 (terpecah!) → H₁(S¹, S⁰) ≅ ℤ²! Latihan: Hitung seluruh grup H_k(D², {0}) dan H_k(ℝ², ℝ² \ {0}).</p>
  <h4>Batas Cakupan</h4><p>Melatih penguasaan barisan pasangan.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis H₁(S¹, S⁰) = ℤ karena lupa bahwa dua titik memotong lingkaran menjadi 2 busur bebas.</p>
  </details>
  <details>
  <summary><h3>C. Soal pasangan di mana peta i_* tidak nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal pasangan di mana peta i_* tidak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani perhitungan H_k(X, A) ketika peta inklusi i_*: H₁(A) → H₁(X) berupa peta perkalian ×m.</p>
  <h4>Poin bahasan</h4><p>Contoh pasangan pita Möbius M dengan tepinya ∂M ≃ S¹; i_*(1) = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pasangan pita Möbius (M, ∂M), inklusi tepi ke lingkar tengah menginduksi perkalian ×2 pada H₁, sehingga H₁(M, ∂M) ≅ ℤ₂ dan H₂(M, ∂M) = 0 (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan i_*: ℤ →^{×2} ℤ ke dalam barisan tepat pasangan lalu hitung kernel (menjadi H₂ relatif) dan kokernel (menjadi H₁ relatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Segmen 0 → H₂(M, ∂M) → H₁(∂M) →^{×2} H₁(M) → H₁(M, ∂M) → 0 memberi ker(×2) = 0 → H₂(M, ∂M) = 0, dan coker(×2) = ℤ/2ℤ → H₁(M, ∂M) = ℤ₂! Latihan: Hitung H₁(X, A) dan H₂(X, A) bila M diganti silinder S¹ × [0, 1] dan A = S¹ × {0, 1}.</p>
  <h4>Batas Cakupan</h4><p>Latihan utama memunculkan torsi dari pasangan.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan munculnya torsi pada botol Klein.</p>
  <h4>Kesalahan umum</h4><p>Mengira H₂(M, ∂M) = ℤ seperti cakram (D², S¹) padahal pita Möbius non-orientabel!</p>
  </details>
  <details>
  <summary><h3>D. Soal menerapkan eksisi untuk menyederhanakan pasangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Soal menerapkan eksisi untuk menyederhanakan pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung H_k(ℝ³, ℝ³ \ S¹) dan H_k(S³, S³ \ S¹) memakai eksisi serta homotopi.</p>
  <h4>Poin bahasan</h4><p>Eksisi membuang komplemen lingkungan tabung; reduksi ke H_k(S², S² \ {pt}) atau H̃_{k−1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan membuang bagian luar ruang melalui eksisi, homologi pasangan di ℝⁿ sering dapat direduksi menjadi pasangan bola (Dⁿ, S^{n−1}) yang sudah dikenal (Munkres, 1984, Bab 3, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih lingkungan terbuka A = ℝ³ \ S¹, konfirmasikan sifat kontraktibel ℝ³, lalu baca H_k(ℝ³, ℝ³ \ S¹) ≅ H̃_{k−1}(ℝ³ \ S¹).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (ℝ³, ℝ³ \ S¹): karena ℝ³ kontraktibel, langsung diperoleh H_k(ℝ³, ℝ³ \ S¹) ≅ H̃_{k−1}(ℝ³ \ S¹). Memakai eksisi sekitar S¹ atau fakta ℝ³ \ S¹ ≃ S¹ ∨ S², didapat H₂ = ℤ dan H₃ = ℤ! Latihan: Hitung H_k(ℝ³, ℝ³ \ {0, p}) untuk dua titik berbeda.</p>
  <h4>Batas Cakupan</h4><p>Latihan perpaduan eksisi dan barisan pasangan.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℝ³ \ S¹ homotopi ke satu bola S² saja (lupa satu lingkaran kecil melilit S¹!).</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan kunci verifikasi diagram tepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Pembahasan dan kunci verifikasi diagram tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format kunci 3 baris: barisan terisi, evaluasi ker/coker tiap peta, dan kesimpulan seluruh grup.</p>
  <h4>Poin bahasan</h4><p>Penulisan eksplisit peta inklusi/batas; konfirmasi bebas vs torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci verifikasi yang baik selalu menuliskan rumus peta yang tak nol sebelum menyimpulkan kernel maupun kokernelnya (Rotman, 1988, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dalam tiga langkah: (1) segmen tepat tereduksi; (2) rumus peta tak nol; (3) hasil akhir H_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci: &#x27;Untuk (M, ∂M): 0 → H₂ → ℤ →^{×2} ℤ → H₁ → 0; ker = 0, coker = ℤ₂ → H₂ = 0, H₁ = ℤ₂.&#x27; Latihan: Tulis kunci 3 baris serupa untuk (T², S¹ × {0}).</p>
  <h4>Batas Cakupan</h4><p>Standar format jawaban mandiri.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis hasil akhir torsi ℤ₂ tanpa memperlihatkan peta ×2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Mayer-Vietoris</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada perancangan potongan terbuka A dan B, evaluasi peta Φ dan Ψ, serta perhitungan lengkap homologi ruang gabungan.</p>
  <details>
  <summary><h3>A. Soal memotong bola berlubang dan silinder</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal memotong bola berlubang dan silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung homologi ruang S² ∪ D² (bola dengan bidang ekuator menutup bagian dalam) memakai Mayer-Vietoris.</p>
  <h4>Poin bahasan</h4><p>A = belahan atas + D² (≃ S²); B = belahan bawah + D² (≃ S²); A ∩ B ≃ D² (kontraktibel!).</p>
  <h4>Definisi &amp; notasi</h4><p>Bola S² yang diberi sekat cakram D² di ekuatornya homotopi ekuivalen terhadap baji dua bola S² ∨ S², sehingga H₂ = ℤ² dan H₁ = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tebalkan belahan atas A dan belahan bawah B sedikit melewati cakram D² agar keduanya menutupi D² secara terbuka; maka A ≃ S², B ≃ S², dan A ∩ B ≃ D² ≃ pt!</p>
  <h4>Contoh &amp; latihan</h4><p>Karena H̃_k(A ∩ B) = 0 di seluruh dimensi, Mayer-Vietoris langsung memberi H₂(S² ∪ D²) ≅ H₂(S²) ⊕ H₂(S²) = ℤ² dan H₁ = 0! Latihan: Hitung seluruh grup homologi S² yang ditambah satu diameter lurus dari kutub utara ke kutub selatan.</p>
  <h4>Batas Cakupan</h4><p>Contoh bagus bahwa menempelkan sekat cakram menambah satu generator H₂.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 7.E dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menebalkan kedua sisi melewati D² sehingga salah mengira irisannya hanya S¹.</p>
  </details>
  <details>
  <summary><h3>B. Soal memotong torus yang ditambal satu cakram</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal memotong torus yang ditambal satu cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung homologi torus T² dengan sebuah cakram D² dipasang menyumbat lingkaran meridian dalamnya.</p>
  <h4>Poin bahasan</h4><p>A = T² (diperlebar ke dalam cakram), B = D² terbuka, A ∩ B ≃ S¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Menutup satu lingkaran meridian pada torus T² dengan cakram D² menghilangkan satu generator H₁ dan menghasilkan ruang homotopi ekuivalen terhadap S² ∨ S¹ (sehingga H₁ = ℤ dan H₂ = ℤ) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih A = torus T² (diperlebar sedikit ke cakram) dan B = cakram terbuka D², dengan irisan A ∩ B ≃ S¹; evaluasi Φ: H₁(S¹) → H₁(T²) ⊕ 0 sebagai 1 ↦ (1, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Segmen: 0 → H₂(T²) → H₂(X) → H₁(S¹) →^{Φ} H₁(T²) → H₁(X) → 0 yaitu 0 → ℤ → H₂(X) → ℤ →^{1↦(1,0)} ℤ² → H₁(X) → 0! Karena Φ injektif, H₂(X) = ℤ dan H₁(X) = ℤ²/⟨(1,0)⟩ = ℤ! Latihan: Cek mengapa hasilnya sama dengan T²/S¹ dari Bab 10.B.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kekuatan Mayer-Vietoris saat satu faktor B dapat diciutkan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8.B dan Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira menyumbat satu lubang torus membunuh kedua generator H₁ sekaligus.</p>
  </details>
  <details>
  <summary><h3>C. Soal menghitung homologi dua torus yang disambung pada satu lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal menghitung homologi dua torus yang disambung pada satu lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seluruh grup H_k untuk ruang X = T² ∪_{S¹} T² di sepanjang satu lingkaran meridian bersama.</p>
  <h4>Poin bahasan</h4><p>A ≃ T², B ≃ T², A ∩ B ≃ S¹; Φ(1) = ((1, 0), (−1, 0)).</p>
  <h4>Definisi &amp; notasi</h4><p>Menempelkan dua torus T² di sepanjang lingkaran meridian bersama mempertahankan H₂ = ℤ² dan menghasilkan H₁ = ℤ³ (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Φ: ℤ → ℤ² ⊕ ℤ² dengan Φ(1) = (1, 0, −1, 0); karena Φ injektif, ker = 0 dan coker ≅ ℤ³.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil akhir: H₀ = ℤ, H₁ = ℤ³, H₂ = ℤ², dan H_k = 0 untuk k ≥ 3! (Berbeda tajam dari jumlah terhubung T² # T² yang punya H₁ = ℤ⁴ dan H₂ = ℤ!). Latihan: Bandingkan pula dengan kasus dua torus ditempel hanya pada 1 titik (T² ∨ T²).</p>
  <h4>Batas Cakupan</h4><p>Kontras menarik antara tempel 1 titik vs tempel 1 lingkaran vs jumlah terhubung.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.B dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan T² ∪_{S¹} T² dengan jumlah terhubung T² # T².</p>
  </details>
  <details>
  <summary><h3>D. Soal memotong bidang ℝ² berlubang satu dan dua (persiapan Bab 18)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Soal memotong bidang ℝ² berlubang satu dan dua (persiapan Bab 18).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung H₁(ℝ² \ {p}) = ℤ dan H₁(ℝ² \ {p, q}) = ℤ² menggunakan garis pemisah terbuka di antara kedua lubang.</p>
  <h4>Poin bahasan</h4><p>A = setengah bidang kiri terbuka (berlubang p); B = setengah bidang kanan terbuka (berlubang q); A ∩ B strip terbuka ≃ ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Memotong bidang berlubang dua menjadi dua bidang terbuka masing-masing berlubang satu dengan irisan berupa strip terbuka kontraktibel langsung memberi H₁(ℝ² \ {p, q}) ≅ ℤ ⊕ ℤ (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih garis pemisah vertikal di tengah antara p dan q, lebarkan menjadi strip terbuka kontraktibel A ∩ B, lalu gunakan H̃_k(A ∩ B) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena H_k(A) = H_k(ℝ² \ {p}) = H_k(S¹) dan H_k(B) = H_k(S¹) serta A ∩ B ≃ pt, langsung diperoleh H₁ = ℤ ⊕ ℤ = ℤ² dan H_k = 0 untuk k ≥ 2! Latihan: Perluas argumen ini secara induktif untuk ℝ² berlubang n titik.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan kajian kasus penuh Bab 18.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan potongan berbentuk lingkaran di sekitar lubang sehingga irisannya tidak lagi kontraktibel.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit bukti Mayer-Vietoris yang cacat</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan audit bukti Mayer-Vietoris yang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan celah pada draf perhitungan Mayer-Vietoris yang melupakan peta Φ atau salah menebalkan potongan.</p>
  <h4>Poin bahasan</h4><p>Audit 2 kesalahan klasik: mengasumsikan ker(Φ) = 0 tanpa cek; memakai A ∩ B tertutup tanpa syarat interior.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembuktian Mayer-Vietoris yang sah selalu memverifikasi (1) X = int(A) ∪ int(B), (2) tipe homotopi A, B, A ∩ B, dan (3) rumus eksplisit peta Φ sebelum membaca kernel/kokernel (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai satu kesalahan utama pada draf mahasiswa lalu tuliskan perbaikan ringkas dua kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p>Draf cacat: &#x27;Untuk T², H₂(T²) = 0 sebab H₂(A) = H₂(B) = 0.&#x27; Perbaikan: Salah! Ada panah penghubung ∂: H₂(T²) → H₁(A ∩ B) yang tak nol karena Φ: ℤ² → ℤ² punya kernel ℤ! Latihan: Audit klaim &#x27;H₁(ℝP²) = 0 sebab cakram B tidak punya lubang&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Mengasah ketelitian pembuktian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan H_n(X) = 0 begitu mengetahui H_n(A) = H_n(B) = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita menghitung lewat potongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan deskripsi objek fisik, pipa bercabang, ruang berongga, dan topologi peta ke dalam potongan A dan B untuk dihitung dengan Mayer-Vietoris.</p>
  <details>
  <summary><h3>A. Membaca masalah jaringan pipa atau terowongan sebagai graf</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Membaca masalah jaringan pipa atau terowongan sebagai graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan jaringan koridor/pipa bercabang menjadi graf 1D lalu menghitung jumlah lubang siklus bebas H₁.</p>
  <h4>Poin bahasan</h4><p>Jaringan terhubung dengan V simpul dan E sisi; H₁ ≅ ℤ^{E − V + 1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap graf berhingga terhubung dengan V simpul dan E sisi homotopi ekuivalen terhadap baji E − V + 1 lingkaran, sehingga H₁ ≅ ℤ^{E − V + 1} (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya simpul V dan sisi E, terapkan rumus baji/pohon rentang untuk menentukan E − V + 1 sebagai rank H₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Denah koridor gedung dengan 6 ruangan (simpul) dan 9 lorong (sisi) yang terhubung memiliki H₁ = ℤ^{9−6+1} = ℤ⁴ (ada 4 siklus independen!). Latihan: Gunakan Mayer-Vietoris dengan memotong satu lorong terbuka untuk memeriksa bahwa membuang 1 sisi dari siklus menurunkan rank H₁ sebesar 1.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi praktis pertama dari Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 32 dengan rumus Euler Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah semua siklus tertutup (termasuk gabungan siklus) alih-alih siklus bebas (rank H₁).</p>
  </details>
  <details>
  <summary><h3>B. Kasus memotong ruang kamar dengan dua jendela/pintu melingkar</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Kasus memotong ruang kamar dengan dua jendela/pintu melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah terowongan independen pada cangkang permukaan berongga seperti pelampung ganda atau teko bertangkai.</p>
  <h4>Poin bahasan</h4><p>Teko bertangkai 1 → genus 1 (T²); cangkir bertangkai 2 → genus 2 (Σ₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah tangkai tertutup (pegangan) pada permukaan tertutup orientabel tepat sama dengan setengah rank H₁(M), yakni genus g = (rank H₁)/2 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap pegangan terowongan sebagai satu penambahan genus (T² # ...), lalu tuliskan H₁ = ℤ²ᵍ dan H₂ = ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pelampung berongga dengan 3 lubang (genus 3) memiliki H₀ = ℤ, H₁ = ℤ⁶, dan H₂ = ℤ! Latihan: Mengapa sebuah bola pejal berlubang tembus 1 (donat pejal D² × S¹) memiliki H₁ = ℤ tetapi H₂ = 0?</p>
  <h4>Batas Cakupan</h4><p>Membedakan objek pejal vs cangkang permukaan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan donat pejal (H₁ = ℤ, H₂ = 0) dengan donat berongga/torus (H₁ = ℤ², H₂ = ℤ).</p>
  </details>
  <details>
  <summary><h3>C. Kasus mendeteksi rongga tertutup (H₂) di dalam objek 3D</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Kasus mendeteksi rongga tertutup (H₂) di dalam objek 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa H₂ menghitung rongga 2D yang terkurung penuh seperti gelembung udara di dalam balok pejal.</p>
  <h4>Poin bahasan</h4><p>ℝ³ \ {1 bola kecil} ≃ S² (H₂ = ℤ); ℝ³ \ {k bola} ≃ ⋁_k S² (H₂ = ℤᵏ).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang 3D yang memiliki k rongga bola terpisah saling lepas homotopi ekuivalen terhadap baji k bola S², sehingga H₂ = ℤᵏ dan H₁ = 0 (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Potong ruang menjadi k buah bagian terbuka masing-masing memuat tepat 1 rongga dengan irisan kontraktibel (seperti 14.D pada ℝ²), lalu jumlahkan H₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Balok beton dengan 3 gelembung udara terpisah di dalamnya mempunyai H₀ = ℤ, H₁ = 0, dan H₂ = ℤ³! Latihan: Bagaimana berubahnya H₁ dan H₂ jika dua gelembung udara tersebut ditembus oleh satu pipa silinder tipis?</p>
  <h4>Batas Cakupan</h4><p>Visualisasi rongga fisik dalam 3 dimensi.</p>
  <h4>Keterkaitan</h4><p>Memperjelas makna H₁ (terowongan) vs H₂ (rongga tertutup).</p>
  <h4>Kesalahan umum</h4><p>Mengira rongga bola di dalam ℝ³ terdeteksi oleh H₁ (sebenarnya oleh H₂!).</p>
  </details>
  <details>
  <summary><h3>D. Kasus memilih apakah pemotongan merusak simetri</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Kasus memilih apakah pemotongan merusak simetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bidang potong yang menghasilkan dua potongan paling sederhana (misal kontraktibel atau S¹) ketimbang potongan berpola rumit.</p>
  <h4>Poin bahasan</h4><p>Prinsip potong di leher tersempit; menghindari irisan tak terhubung bila mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan bidang potong yang membuat irisan A ∩ B kontraktibel atau berupa satu lingkaran S¹ meminimalkan perhitungan peta Φ pada Mayer-Vietoris (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memotong, cari &#x27;leher&#x27; paling sederhana pada objek (seperti titik, segmen, cakram, atau satu lingkaran S¹) lalu tebalkan sedikit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola S² dengan dua tangkai (Σ₂), memotong tepat di bagian tengah &#x27;pinggang&#x27; menghasilkan dua torus berlubang satu yang beririsan pada satu lingkaran S¹ sederhana! Latihan: Jelaskan mengapa memotong torus T² sepanjang satu garis meridian lebih sederhana daripada memotongnya secara miring acak.</p>
  <h4>Batas Cakupan</h4><p>Strategi praktis memecah geometri.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Memotong objek di bagian paling rumit sehingga A ∩ B lebih susah dihitung dari X sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat verifikasi pemotongan dalam ringkasan empat baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat verifikasi pemotongan dalam ringkasan empat baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum strategi Mayer-Vietoris satu soal cerita dalam empat baris rapi.</p>
  <h4>Poin bahasan</h4><p>Objek X, Potongan (A, B, A ∩ B), Peta Φ kunci, Hasil (H₀, H₁, H₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi empat baris menjaga keterlacakan antara model ruang cerita dan hasil grup homologi akhirnya (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi empat butir tetap: (1) X; (2) tipe homotopi A, B, A ∩ B; (3) rumus singkat Φ; (4) kesimpulan H₀, H₁, H₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X = ℝ³ \ 2 rongga | A ≃ S², B ≃ S², A ∩ B ≃ pt | Φ = 0 | H₀ = ℤ, H₁ = 0, H₂ = ℤ². Latihan: Susun ringkasan 4 baris serupa untuk denah 2 ruang berlubang lingkaran yang disambung 1 koridor.</p>
  <h4>Batas Cakupan</h4><p>Format komunikasi teknis ringkas.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian pemodelan cerita sebelum Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan daftar H_k tanpa mencatat bagaimana ruang X dipotong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir hasil sebelum menghitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi untuk menebak rank H₀, H₁, H₂, serta kemungkinan adanya torsi sebelum menulis seluruh barisan tepat Mayer-Vietoris.</p>
  <details>
  <summary><h3>A. Menaksir H₀ dari banyaknya potongan yang terpisah</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Menaksir H₀ dari banyaknya potongan yang terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca langsung rank H₀ sebagai banyaknya komponen terhubung-lintasan pada ruang X.</p>
  <h4>Poin bahasan</h4><p>H₀(X) ≅ ℤ^c; selalu bebas torsi; selalu diketahui paling awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap ruang topologi X, H₀(X) adalah grup abelian bebas yang dibangkitkan oleh komponen terhubung-lintasan X (Hatcher, 2002, Bab 2, Proposisi 2.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung berapa banyak potongan terpisah yang tak bisa saling dihubungkan oleh lintasan kontinu di dalam X.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X terdiri dari 1 torus, 1 bola, dan 2 titik terpisah, maka H₀(X) = ℤ⁴ tanpa perlu menjalankan satu pun panah eksisi! Latihan: Tentukan H₀(ℝ \ {−1, 0, 1}) dalam sekejap.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kewajaran paling pertama dan termurah.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk mengaudit seluruh hasil Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menulis H₀(X) memiliki torsi ℤ₂ (mustahil!).</p>
  </details>
  <details>
  <summary><h3>B. Menaksir rank H₁ dan H₂ dari jenis lubang</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Menaksir rank H₁ dan H₂ dari jenis lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara visual antara lubang 1D (lingkaran/terowongan → H₁) dan rongga 2D (gelembung tertutup → H₂).</p>
  <h4>Poin bahasan</h4><p>H₁ = siklus/tangkai; H₂ = rongga tertutup; aturan cepat sebelum hitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara intuitif, bilangan Betti β_k = rank(H_k) mencacah banyaknya lubang bebas berdimensi k (β₀ komponen, β₁ terowongan, β₂ rongga tertutup) (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai objek: hitung jumlah siklus independen untuk taksiran β₁ dan jumlah rongga terbungkus untuk taksiran β₂, lalu konfirmasi lewat Mayer-Vietoris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cangkang bola S² (1 komponen, 0 terowongan, 1 rongga dalam): taksiran (β₀, β₁, β₂) = (1, 0, 1). Pada torus T² (1 komponen, 2 siklus meridian-lintang, 1 rongga dalam): (1, 2, 1)! Latihan: Taksir (β₀, β₁, β₂) untuk silinder berongga S¹ × [0, 1] sebelum menghitung.</p>
  <h4>Batas Cakupan</h4><p>Taksiran awal — selalu wajib diverifikasi oleh perhitungan formal.</p>
  <h4>Keterkaitan</h4><p>Jembatan intuitif ke karakteristik Euler Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Menghitung lubang ujung terbuka silinder sebagai rongga tertutup H₂.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi potensi munculnya torsi sebelum menghitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Mendeteksi potensi munculnya torsi sebelum menghitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala geometris yang memunculkan torsi ℤ_m: pita Möbius, identifikasi antipodal, atau penempelan sel berderajat m ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Pita Möbius (×2 → ℤ₂); peta e^{iθ} ↦ e^{imθ} (×m → ℤ_m); ruang orientabel tanpa tempel lipat cenderung bebas torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi dalam homologi muncul ketika sebuah batas sel atau lingkaran irisan membungkus siklus di potongan ruang sebanyak m ≥ 2 kali (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa peta tempel antar potongan: bila hanya 1-ke-1 atau komutator nol, duga bebas torsi; bila ada pelipatan m-ke-1 (seperti pita Möbius), waspadai torsi ℤ_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang dunce cap dan ℝP² keduanya memiliki peta tempel berlipat 2-ke-1 (pada ℝP² → ℤ₂); sementara T² dan Σ_g tidak memiliki pelipatan m-ke-1 sehingga bebas torsi! Latihan: Prediksikan apakah jumlah terhubung T² # ℝP² berpotensi mengandung torsi.</p>
  <h4>Batas Cakupan</h4><p>Peringatan dini sebelum menghitung kokernel Φ.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 8.C–8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang non-orientabel bebas dari torsi atau setiap hasil Mayer-Vietoris pasti bebas torsi.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan batas atas dimensi untuk memotong hitungan H_k tinggi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Menggunakan batas atas dimensi untuk memotong hitungan H_k tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa pada kompleks dimensi d (seperti graf 1D atau permukaan 2D), seluruh homologi H_k untuk k lebih besar dari d pasti bernilai 0.</p>
  <h4>Poin bahasan</h4><p>Graf 1D: H_k = 0 untuk k ≥ 2; permukaan 2D: H_k = 0 untuk k ≥ 3; batas aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ruang X tersusun dari potongan berdimensi paling tinggi d, maka seluruh grup homologi di atas dimensi d lenyap menjadi H_k(X) = 0 untuk k lebih besar dari d (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dimensi maksimum potongan ruang lalu langsung isi 0 pada semua k lebih besar dari d tanpa perlu menulis panah panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada seluruh permukaan 2D (T², K, ℝP², Σ_g), kita tidak pernah perlu menghitung H₃, H₄, ... karena semuanya pasti 0! Latihan: Untuk graf terhubung G (dimensi 1), dimensi mana saja yang mungkin memiliki H_k ≠ 0?</p>
  <h4>Batas Cakupan</h4><p>Hemat banyak waktu pada perhitungan panjang.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan kompleks sel di Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan dimensi 0 saat menyebut H_k = 0 di atas dimensi d.</p>
  </details>
  <details>
  <summary><h3>E. Latihan triase taksiran cepat pada empat objek campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan triase taksiran cepat pada empat objek campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir (β₀, β₁, β₂, potensi torsi) untuk empat ruang sebelum memverifikasi dengan satu potongan Mayer-Vietoris.</p>
  <h4>Poin bahasan</h4><p>Empat objek: ℝ² \ 2 titik; T² \ 1 cakram; Σ₃; ℝP² ⊔ S².</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi taksiran awal (β₀, β₁, β₂) dan pemeriksaan silang Mayer-Vietoris mempercepat deteksi kesalahan aljabar (Hatcher, 2002, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan tebakan 4 atribut terlebih dahulu, baru bandingkan terhadap rumus potongan baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Tebakan cepat: ℝ² \ 2 titik → (1, 2, 0, tidak); T² \ 1 cakram (≃ S¹∨S¹) → (1, 2, 0, tidak); Σ₃ → (1, 6, 1, tidak); ℝP² ⊔ S² → (2, 0, 1, ada ℤ₂ di H₁!). Latihan: Lakukan taksiran serupa untuk S¹ × S² dan botol Klein berlubang satu (K \ D²).</p>
  <h4>Batas Cakupan</h4><p>Latihan kecepatan intuisi topologi aljabar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menebak H₂(T² \ D²) = 1 karena mengira masih mirip torus penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Alat aljabar dan intuisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum bagaimana sifat aljabar (eksisi, Mayer-Vietoris, naturalitas) menyatu dengan intuisi geometris serta menyiapkan kajian kasus Bab 18.</p>
  <details>
  <summary><h3>A. Prinsip kealamian (naturality) peta antar barisan tepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Prinsip kealamian (naturality) peta antar barisan tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa sebuah peta kontinu f: (X, A) → (Y, B) menginduksi diagram komutatif yang menghubungkan seluruh barisan tepat pasangan kedua ruang.</p>
  <h4>Poin bahasan</h4><p>Diagram komutatif f_*; f_* ∘ ∂ = ∂ ∘ f_*; jembatan ke Lema Lima.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan tepat panjang pasangan dan Mayer-Vietoris bersifat alami (natural): setiap peta kontinu antar pasangan menginduksi peta berantai yang membuat setiap persegi diagram komutatif (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan dua ruang lewat peta f: X → Y, tulis kedua barisan tepat sejajar vertikal, tarik panah f_* ke bawah, lalu pakai komutativitas persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kealamian inilah yang memungkinkan kita memindahkan hasil dari (Dⁿ, S^{n−1}) ke sel-sel kompleks CW pada Buku 33! Latihan: Tuliskan persamaan komutatif antara peta batas ∂ dan peta induksi f_*.</p>
  <h4>Batas Cakupan</h4><p>Pengantar ringan sifat fungtorial.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Lema Lima di 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira panah f_* hanya bekerja di dalam satu dimensi k tanpa berkomutasi dengan ∂.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal Lema Lima (Five Lemma) sebagai detektor isomorfisma</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Mengenal Lema Lima (Five Lemma) sebagai detektor isomorfisma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa pada dua barisan tepat sejajar 5 kolom, bila 4 peta vertikal luar isomorfisma maka peta tengah otomatis isomorfisma.</p>
  <h4>Poin bahasan</h4><p>Diagram 5 kolom; 4 isomorfisma luar ⇒ 1 isomorfisma tengah; contoh pemakaian pada ruang produk/CW.</p>
  <h4>Definisi &amp; notasi</h4><p>Lema Lima menyatakan bahwa dalam diagram komutatif 5 kolom dengan dua baris tepat, bila empat homomorfisma vertikal luar adalah isomorfisma maka homomorfisma tengah juga isomorfisma (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keempat panah luar (dua di kiri, dua di kanan) seluruhnya isomorfisma dan pastikan semua persegi komutatif; langsung simpulkan panah tengah isomorfisma.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila f: (X, A) → (Y, B) menginduksi isomorfisma pada H_k(A) → H_k(B) dan H_k(X, A) → H_k(Y, B) untuk semua k, Lema Lima langsung memaksa H_k(X) ≅ H_k(Y) untuk semua k! Latihan: Cek apakah Lema Lima masih berlaku bila hanya 3 peta luar isomorfisma.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan operasional tanpa pengejaran diagram penuh.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk membuktikan ekuivalensi homologi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa komutativitas persegi sebelum mengutip Lema Lima.</p>
  </details>
  <details>
  <summary><h3>C. Menilai kekuatan homologi vs grup pokok π₁</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Menilai kekuatan homologi vs grup pokok π₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapan Mayer-Vietoris (homologi) lebih mudah dan lebih kuat daripada Seifert-van Kampen (grup pokok).</p>
  <h4>Poin bahasan</h4><p>π₁ bekerja di dimensi 1 (non-abelian!); homologi bekerja di semua dimensi n ≥ 0 (abelian!).</p>
  <h4>Definisi &amp; notasi</h4><p>Homologi lebih mudah dihitung daripada grup pokok karena seluruh grupnya abelian, dan mampu membedakan bola berdimensi tinggi S² vs S³ yang keduanya memiliki π₁ trivial (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila masalah berada di dimensi ≥ 2 atau membutuhkan torsi abelian/Euler → pilih homologi; bila perlu informasi non-abelian di dimensi 1 (seperti simpul) → pilih π₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua ruang S² dan S³ memiliki π₁ = 0 (gagal dibedakan oleh grup pokok!), tetapi Mayer-Vietoris langsung membedakannya lewat H₂(S²) = ℤ ≠ 0 = H₂(S³)! Latihan: Sebutkan satu alasan mengapa grup pokok π₁ justru lebih tajam daripada H₁ pada kasus baji lingkaran S¹ ∨ S¹.</p>
  <h4>Batas Cakupan</h4><p>Mengikat kembali materi Buku 24–28 dengan Buku 32.</p>
  <h4>Keterkaitan</h4><p>Memberi gambaran besar seluruh seri Topologi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap homologi selalu menggantikan sepenuhnya kegunaan grup pokok π₁.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpan jembatan menuju Buku 33 (Homologi Sel &amp; Euler)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Menyimpan jembatan menuju Buku 33 (Homologi Sel &amp; Euler).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana tiga alat Buku 32 (pasangan, eksisi, Mayer-Vietoris) menjadi mesin pembuktian tepat di balik homologi kompleks sel (CW) pada Buku 33.</p>
  <h4>Poin bahasan</h4><p>H_n(Xⁿ, X^{n−1}) = jumlah sel n-dimensi (via eksisi!); χ = Σ(−1)ⁿ c_n = Σ(−1)ⁿ rank H_n.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleks rantai seluler Buku 33 dibangun langsung memakai barisan tepat pasangan (Xⁿ, X^{n−1}) dan eksisi sehingga selalu isomorfik dengan homologi singular (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dua fakta warisan ke Buku 33: (1) H_k(Dⁿ, S^{n−1}) = ℤ (k = n) dari Bab 4.A; (2) H_k(X, A) ≅ H̃_k(X/A) dari Bab 5.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh jembatan: satu kali eksisi pada rangka-n kompleks CW langsung memetakan setiap sel n-dimensi ke satu salinan ℤ di H_n(Xⁿ, X^{n−1})! Latihan: Mengapa membuktikan H_n(Dⁿ, S^{n−1}) = ℤ terlebih dahulu di Buku 32 wajib sebelum masuk Buku 33?</p>
  <h4>Batas Cakupan</h4><p>Transisi mulus ke Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan Buku 32 → Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke homologi sel tanpa memahami bahwa isomorfismanya bertumpu pada eksisi dan pasangan baik.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus bidang berlubang dua Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus bidang berlubang dua Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ruang uji X = ℝ² \ {p, q} (bidang dengan dua lubang titik) beserta lima tahap audit penuh untuk Bab 18.</p>
  <h4>Poin bahasan</h4><p>p = (−1, 0), q = (1, 0); potongan A = {x lebih besar dari −0,5}, B = {x kurang dari 0,5}; lima tahap verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kajian kasus X = ℝ² \ {p, q} menyatukan seluruh teknik Buku 32 (potongan terbuka, eksisi/retraksi, Mayer-Vietoris, dan perbandingan dengan baji S¹ ∨ S¹) dalam satu contoh transparan (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan 5 langkah: (1) definisikan A, B terbuka dan cek X = A ∪ B; (2) tentukan tipe homotopi A, B, A ∩ B; (3) tulis Mayer-Vietoris lengkap; (4) selesaikan H₀, H₁, H₂+; (5) konfirmasi lewat baji S¹ ∨ S¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji awal: p = (−1, 0) berada hanya di B, q = (1, 0) berada hanya di A, dan irisan A ∩ B adalah strip terbuka (−0,5; 0,5) × ℝ yang jelas dapat diciutkan! Latihan: Prediksikan hasil akhir H₀, H₁, dan H₂ dari X = ℝ² \ {p, q}.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Agenda terukur penutup Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Memilih garis vertikal x = 0 tanpa menebalkannya menjadi strip terbuka (−0,5; 0,5) × ℝ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus homologi bidang berlubang dua</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyelesaikan secara tuntas perhitungan seluruh grup homologi bidang berlubang dua X = ℝ² \ {(−1, 0), (1, 0)} menggunakan Mayer-Vietoris dan verifikasi silang.</p>
  <details>
  <summary><h3>A. Menentukan potongan terbuka A, B dan memeriksa syarat interior</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Menentukan potongan terbuka A, B dan memeriksa syarat interior.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan A = {(x, y) ∈ X : x lebih besar dari −0,5} dan B = {(x, y) ∈ X : x kurang dari 0,5} serta memverifikasi X = int(A) ∪ int(B).</p>
  <h4>Poin bahasan</h4><p>A terbuka (memuat (1, 0)); B terbuka (memuat (−1, 0)); A ∩ B = (−0,5; 0,5) × ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena A dan B keduanya terbuka di dalam X dan setiap (x, y) ∈ X memenuhi x lebih besar dari −0,5 atau x kurang dari 0,5, syarat Mayer-Vietoris X = int(A) ∪ int(B) terpenuhi utuh (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga inklusi: (1) A terbuka di X; (2) B terbuka di X; (3) gabungan A ∪ B = X dan titik lubang (−1, 0) ∉ A, (1, 0) ∉ B.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek titik batas x = 0: masuk ke A maupun B! Titik (1, 0) tidak di X sehingga A hanya kehilangan tepat satu titik (yaitu (1, 0)), dan B hanya kehilangan satu titik (yaitu (−1, 0)). Latihan: Tunjukkan apakah pilihan strip lebih sempit (−0,1; 0,1) × ℝ tetap memenuhi syarat interior.</p>
  <h4>Batas Cakupan</h4><p>Tahap 1 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7.E dan Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan garis batas tepat x = 0 sehingga A = {x ≥ 0} bukan himpunan terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan tipe homotopi A, B, dan irisan A ∩ B</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Menentukan tipe homotopi A, B, dan irisan A ∩ B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi A ≃ S¹, B ≃ S¹, dan A ∩ B ≃ pt melalui retraksi deformasi eksplisit.</p>
  <h4>Poin bahasan</h4><p>Retraksi radial ke lingkaran berpusat (1, 0) dan (−1, 0); kontraksi strip ke titik (0, 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Setengah bidang berlubang satu berdeformasi retrak ke sebuah lingkaran kecil S¹ yang mengelilingi titik lubangnya, sementara strip terbuka berdeformasi retrak ke satu titik (Munkres, 1984, Bab 3, §25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk A: pilih jari-jari r = 0,5 sekitar (1, 0), tarik titik luar secara radial ke lingkaran (x − 1)² + y² = 0,25. Untuk A ∩ B: kontrak (x, y) ↦ (tx, ty) menuju (0, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil homologi tereduksi potongan: H̃₁(A) = ℤ, H̃₁(B) = ℤ, H̃_k(A) = H̃_k(B) = 0 untuk k ≠ 1, dan H̃_k(A ∩ B) = 0 untuk seluruh k ≥ 0! Latihan: Mengapa lingkaran S¹ kecil di A harus berjari-jari kurang dari 1,5 agar seluruhnya muat di dalam A?</p>
  <h4>Batas Cakupan</h4><p>Tahap 2 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan sifat invariansi homotopi dan Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira A ∩ B homotopi ke garis ℝ yang masih punya H₁ = ℤ (padahal ℝ dapat diciutkan!).</p>
  </details>
  <details>
  <summary><h3>C. Menyelesaikan barisan tepat Mayer-Vietoris untuk semua k ≥ 0</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Menyelesaikan barisan tepat Mayer-Vietoris untuk semua k ≥ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Substitusi seluruh grup tereduksi ke dalam barisan tepat Mayer-Vietoris dan membaca H₀, H₁, serta H_k untuk k ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Dimensi k = 1: 0 → ℤ ⊕ ℤ → H₁(X) → 0; dimensi k ≥ 2: 0 → H_k(X) → 0; dimensi k = 0: H̃₀(X) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena H̃_k(A ∩ B) = 0 di seluruh dimensi k ≥ 0, barisan tepat Mayer-Vietoris terpecah di setiap dimensi menjadi isomorfisma H̃_k(X) ≅ H̃_k(A) ⊕ H̃_k(B) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi terpisah k = 0, k = 1, dan k ≥ 2 menggunakan pemotongan oleh grup 0 di kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil eksak: H₀(X) = ℤ (karena H̃₀(X) = 0); H₁(X) ≅ ℤ ⊕ ℤ = ℤ² (dua generator: satu melilit p, satu melilit q); H_k(X) = 0 untuk semua k ≥ 2! Latihan: Tuliskan barisan tepat Mayer-Vietoris untuk k = 2 secara penuh.</p>
  <h4>Batas Cakupan</h4><p>Tahap 3 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1.C, Bab 7.A, dan Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis H₀(X) = ℤ² karena lupa bahwa irisan A ∩ B tidak kosong.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang dengan baji S¹ ∨ S¹ dan tabel akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Verifikasi silang dengan baji S¹ ∨ S¹ dan tabel akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi hasil melalui retraksi deformasi X ≃ S¹ ∨ S¹ dan menyatukan seluruh hasil ke dalam satu tabel perbandingan akhir.</p>
  <h4>Poin bahasan</h4><p>X ≃ figur delapan S¹ ∨ S¹; tabel pembanding ℝ², ℝ² \ {p}, ℝ² \ {p, q}, ℝ² \ {p, q, r}.</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang berlubang n titik berdeformasi retrak ke baji n lingkaran ⋁_n S¹, sehingga H₁ ≅ ℤⁿ dan H_k = 0 untuk k ≥ 2 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan empat baris (0 lubang, 1 lubang, 2 lubang, 3 lubang) pada kolom H₀, H₁, H₂, dan interpretasi geometris.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel kunci: 0 lubang → (ℤ, 0, 0); 1 lubang → (ℤ, ℤ, 0); 2 lubang → (ℤ, ℤ², 0); 3 lubang → (ℤ, ℤ³, 0)! Latihan: Mengapa satu lubang di bidang ℝ² menghasilkan H₁ = ℤ sementara satu lubang titik di ruang ℝ³ menghasilkan H₂ = ℤ?</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℝ² \ {p, q} dan ℝ³ \ {p, q} mempunyai grup homologi yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir dan jembatan ke Buku 33</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Verifikasi akhir dan jembatan ke Buku 33.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh kompetensi barisan tepat, eksisi, dan Mayer-Vietoris telah tuntas serta memberi pratinjau menuju homologi sel pada Buku 33.</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; daftar 5 alat utama Buku 32; pratinjau CW-kompleks &amp; Euler.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh perkakas Buku 32 — barisan tepat pasangan, eksisi, dan Mayer-Vietoris — menjadi dasar formal bagi homologi sel, karakteristik Euler, derajat pemetaan, dan Teorema Lefschetz pada Buku 33 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa akhir: (1) kuasai 5 alat hitung &amp; syarat pakainya; (2) mampu menghitung Sⁿ, T², K, ℝP², dan Σ_g; (3) mampu menaksir (β₀, β₁, β₂, torsi) sebelum berhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan ke Buku 33: untuk ruang besar seperti kompleks sel berdimensi tinggi, memotong berulang kali memakai Mayer-Vietoris diganti oleh satu kompleks rantai seluler yang langsung mencacah sel dan menghitung karakteristik Euler χ = Σ(−1)ⁿ c_n! Latihan: Hitung χ(T²) = β₀ − β₁ + β₂ memakai tabel Bab 8.E.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 32 langsung ke Buku 33 (Homologi Sel, Karakteristik Euler, dan Derajat).</p>
  <h4>Kesalahan umum</h4><p>Melompat ke Buku 33 tanpa memahami mengapa syarat interior dan pasangan baik wajib dalam eksisi.</p>
  </details>
</details>
