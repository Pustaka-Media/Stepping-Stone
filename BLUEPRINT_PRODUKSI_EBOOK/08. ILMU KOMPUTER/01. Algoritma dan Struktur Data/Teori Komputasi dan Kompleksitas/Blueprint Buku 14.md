<h1>Mesin Turing: Decidability dan Reduksi</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Mesin Turing (halting problem, decidability, rekursif vs rekursif enumerable, reduksi); aplikasi (teori komputasi, complexity). TIDAK membahas complexity classes (dibahas di Buku 15)</p>

<details>
<summary><h2>Bab 1: Fondasi Formal TM (TM) Deterministik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model TM pita-tunggal deterministik sebagai fondasi seluruh teori komputabilitas dan decidability.</p>
<details>
<summary><h3>A. Konteks Komputabilitas: Batas PDA dan Kelahiran TM</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan motivasi historis dan matematis peralihan dari PDA ke TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan mengapa otomata pushdown gagal mengenali bahasa seperti {aⁿbⁿcⁿ} dan bagaimana akses pita baca-tulis dua arah mengatasi keterbatasan memori LIFO.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan akses tumpukan LIFO pada PDA (Sipser Ed. 3 Bab 2–3)</li>
<li>Kebutuhan memori acak dua-arah untuk pencocokan tiga bagian simetris</li>
<li>Konteks Entscheidungsproblem Hilbert-Ackermann 1928 dan makalah Turing (1936)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing (TM) ialah model komputasi abstrak dengan kepala baca-tulis yang bergerak bebas ke kiri atau kanan di atas pita tak batas yang terbagi atas sel-sel diskret (Turing 1936, Proc. LMS s2-42(1):230–265; Sipser 2012 Ed. 3 Bab 3 §3.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beda dari PDA yang hanya mengakses puncak tumpukan, TM dapat tulis simbol baru ke sel pita, menimpa simbol masukan, dan kembali ke sel sebelumnya dengan pergeseran kepala L (kiri) atau R (kanan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada w = aabbcc, PDA kehilangan hitungan a setelah mem-pop untuk b hingga gagal mencocokkan c; TM menandai satu a, lalu satu b, lalu satu c berulang hingga seluruh pita bertanda X, Y, Z. Latihan: Rancang sketsa penandaan pita untuk bahasa {aⁿbⁿcⁿdⁿ | n ≥ 1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas motivasi dan perbandingan model memori DFA, PDA, dan TM; tak bahas konstruksi formal NFA/CFG (Buku 12–13) maupun kelas kompleksitas waktu/ruang (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari Buku 13 (CFG dan PDA) menuju definisi 7-tupel TM di Subbab 1.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap PDA deterministik sudah cukup untuk {ww | w ∈ {a,b}*} atau menyamakan pita TM dengan memori RAM beralamat indeks langsung.</p>
</details>
<details>
<summary><h3>B. Definisi Formal 7-Tupel TM Deterministik (DTM)</h3></summary>
<p><strong>Catatan:</strong> Mengunci definisi matematis standar TM pita-tunggal deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan dan menginterpretasikan ketujuh komponen tupel M = (Q, Σ, Γ, δ, q₀, q_accept, q_reject) beserta syarat keterpisahan keadaan terima dan tolak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Himpunan keadaan hingga Q, alfabet input Σ, dan alfabet pita Γ</li>
<li>Syarat mutlak simbol kosong ␣ ∈ Γ \ Σ dan Σ ⊂ Γ</li>
<li>Fungsi transisi total/parsial δ: Q × Γ → Q × Γ × {L, R}</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing deterministik (DTM) didefinisikan sebagai 7-tupel M = (Q, Σ, Γ, δ, q₀, q_accept, q_reject) (Sipser 2012 Ed. 3 Definisi 3.3; Hopcroft, Motwani &amp; Ullman 2007 Ed. 3 §8.2.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi transisi memetakan pasangan (q, a) ∈ Q × Γ ke (r, b, D) dengan D ∈ {L, R}. Jika kepala berada di sel paling kiri pita dan D = L, kepala tetap di sel ujung kiri (atau sesuai konvensi pita satu-arah tak batas ke kanan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan Q = {q₀, q₁, q_accept, q_reject}, Σ = {0, 1}, Γ = {0, 1, x, ␣}, dan δ(q₀, 0) = (q₁, x, R) berarti saat baca 0 di q₀, mesin tulis x, berpindah ke q₁, dan menggeser kepala ke kanan. Latihan: Periksa validitas 7-tupel jika ␣ dimasukkan ke dalam Σ.</p>
<h4>Batas Cakupan</h4>
<p>definisi 7-tupel DTM pita tunggal; varian multi-pita dan nondeterministik di Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A dan mendasari notasi konfigurasi di Subbab 1.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan q_accept dan q_reject, memasukkan simbol kosong ␣ ke dalam Σ, atau lupa menyertakan arah gerak {L, R} pada kodomain δ.</p>
</details>
<details>
<summary><h3>C. Konfigurasi, Relasi Transisi (⊢), dan Sejarah Komputasi</h3></summary>
<p><strong>Catatan:</strong> Memformalkan eksekusi bertahap DTM melalui string konfigurasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mewakili keadaan sesaat TM sebagai string uqv dan turunkan urutan konfigurasi komputasi hingga henti atau berulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen konfigurasi: isi pita u v, posisi kepala pada simbol pertama v, dan keadaan q</li>
<li>Konfigurasi awal q₀w, konfigurasi penerima u q_accept v, dan konfigurasi penolak u q_reject v</li>
<li>Relasi satu-langkah C₁ ⊢ C₂ dan penutupan refleksif-transitif C₁ ⊢* C₂</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi TM ditulis uqv dengan q ∈ Q dan u, v ∈ Γ*, nyatakan bahwa isi pita non-kosong ialah uv, keadaan saat ini q, dan kepala menunjuk simbol pertama dari v (Sipser 2012 Ed. 3 §3.1; Hopcroft et al. 2007 Ed. 3 §8.2.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika δ(q, b) = (r, c, L), maka untuk a ∈ Γ dan u, v ∈ Γ*, berlaku u a q b v ⊢ u r a c v. Jika δ(q, b) = (r, c, R), maka u a q b v ⊢ u a c r v. Untuk kasus batas ujung kiri (u = ε) dan gerak L, q b v ⊢ r b v (atau r c v).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan δ(q₀, 1) = (q₁, 0, R) dan δ(q₁, 1) = (q₂, 1, L), konfigurasi awal q₀11 berevolusi: q₀11 ⊢ 0q₁1 ⊢ q₂01. Latihan: Tuliskan urutan konfigurasi lengkap untuk w = 010 jika mesin membalik setiap bit lalu henti di q_accept.</p>
<h4>Batas Cakupan</h4>
<p>Hanya bahas konfigurasi DTM pita tunggal; sejarah komputasi sebagai string pengode untuk bukti ketakterputusan di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Bergantung pada 7-tupel Subbab 1.B dan dipakai langsung untuk rumuskan bahasa di Subbab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira simbol q berada di dalam pita sebagai karakter masukan, atau lupa menghapus simbol ␣ di ujung kanan saat menormalisasi konfigurasi.</p>
</details>
<details>
<summary><h3>D. Bahasa yang Diterima vs. Bahasa yang Diputuskan (Recognizable vs. Decidable)</h3></summary>
<p><strong>Catatan:</strong> Membedakan tegas antara pengenalan (recognition) dan pemutusan (decision).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan bahasa Turing-recognizable (RE) dan Turing-decidable (rekursif) berdasar perilaku mesin pada di luar bahasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi himpunan string diterima L(M) = {w ∈ Σ* | q₀w ⊢* u q_accept v}</li>
<li>Definisi TM Pengenal (Recognizer) vs. Pemutus (Decider)</li>
<li>Pengaruh kemungkinan non-terminasi (looping) terhadap status decidability</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa L disebut Turing-recognizable jika ada TM M hingga L = L(M). L disebut Turing-decidable (rekursif) jika ada decider M — yaitu TM yang selalu henti (halt) pada setiap input w ∈ Σ* — dengan L = L(M) (Sipser 2012 Ed. 3 Definisi 3.5–3.6; Hopcroft et al. 2007 Ed. 3 §8.2.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk decider M, berlaku ∀w ∈ Σ*: (w ∈ L ⇒ q₀w ⊢* u q_accept v) dan (w ∉ L ⇒ q₀w ⊢* u q_reject v). Untuk recognizer biasa, w ∉ L boleh beri q_reject maupun komputasi tak berujung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mesin yang cari bilangan prima berpasangan tak batas dengan menguji angka satu per satu hanya jadi recognizer untuk himpunan non-kosong tertentu, bukan decider jika tiada batas henti terjamin. Latihan: Berikan contoh kondisi pada transisi δ yang memicu infinite loop pada w = 01.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual R vs. RE; pembuktian eksistensi bahasa RE non-decidable ditunda ke Bab 4 dan Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan notasi konfigurasi Subbab 1.C dan jadi inti klasifikasi di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira mesin yang tak pernah terima string otomatis masuk ke q_reject, padahal bisa saja looping selamanya.</p>
</details>
<details>
<summary><h3>E. Desain TM Dasar untuk Bahasa Non-Bebas-Konteks ({aⁿbⁿcⁿ}, {ww})</h3></summary>
<p><strong>Catatan:</strong> Menerapkan teknik penandaan pita (marking) dan bolak-balik kepala pada bahasa non-CFL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang deskripsi implementasi TM lengkap beserta analisis langkah untuk mengenali dan memutuskan bahasa {aⁿbⁿcⁿ} dan {w#w}.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Strategi zig-zag pencocokan simbol dengan penandaan (a → X, b → Y, c → Z)</li>
<li>Verifikasi urutan terstruktur (a*b*c*) pada lintasan awal sebelum pencocokan</li>
<li>Desain pembanding dua paruh identik untuk {w#w | w ∈ {0,1}*}</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa L₁ = {aⁿbⁿcⁿ | n ≥ 0} dan L₂ = {w#w | w ∈ {0,1}*} bukan CFL menurut lema pemompaan CFL, tetapi keduanya decidable oleh DTM pita tunggal (Sipser 2012 Ed. 3 Contoh 3.7 &amp; 3.9; Hopcroft et al. 2007 Ed. 3 Contoh 8.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk string panjang n, strategi bolak-balik butuh maksimal O(n) lintasan dengan setiap lintasan menempuh paling banyak n sel, menjamin terminasi pasti pada setiap w ∈ Σ*.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk w = 01#01 pada L₂, mesin mencoret 0 pertama jadi x, melompati 1 dan #, mencoret 0 pertama di kanan jadi x, kembali ke kiri setelah x terakhir, lalu mencoret 1 kedua berpasangan hingga seluruh simbol di kiri dan kanan # tercoret. Latihan: Rancang strategi serupa untuk memutuskan {0^(2^n) | n ≥ 0} dengan mencoret separuh jumlah 0 tiap lintasan.</p>
<h4>Batas Cakupan</h4>
<p>Hanya merancang DTM tingkat implementasi untuk bahasa non-CFL dasar; analisis efisiensi asimtotik detail di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dan memotivasi kebutuhan varian multi-pita di Bab 2 untuk menyederhanakan desain kompleks.</p>
<h4>Kesalahan umum</h4>
<p>Lupa cek urutan kemunculan huruf (misalnya terima abacbc) atau gagal kembali tepat ke simbol awal yang belum ditandai.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Varian TM dan Teorema Ekuivalensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini buktikan ketahanan model Turing: berbagai perluasan arsitektur pita dan nondeterminisme tak menambah kelas bahasa yang dapat dikenali.</p>
<details>
<summary><h3>A. Mesin Turing Multi-Pita dan Simulasi Pita Tunggal</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara k-pita mempermudah algoritma tanpa memperluas daya komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memformalkan fungsi transisi k-pita dan menguraikan konstruksi simulasi k-pita pada satu pita tunggal memakai simbol pembatas dan penanda posisi kepala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi δ: Q × Γᵏ → Q × Γᵏ × {L, R, S}ᵏ untuk k ≥ 1</li>
<li>Pengodean isi k pita ke satu pita dengan pemisah # dan simbol bertitik (ȧ)</li>
<li>Prosedur simulasi satu langkah: dua kali pemindaian pita tunggal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing k-pita punya k pita independen dengan kepala baca-tulis masing-masing, namun setiap TM multi-pita punya TM pita-tunggal yang ekuivalen (Sipser 2012 Ed. 3 Teorema 3.13; Hopcroft et al. 2007 Ed. 3 Teorema 8.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika k pita berisi w₁, w₂, …, wₖ, pita tunggal menyimpannya sebagai #w₁#w₂#…#wₖ# tepat satu simbol bertitik per blok pita untuk menandai posisi k kepala.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk meniru 2 pita berisi 01̇0 dan 1̇1, pita tunggal memuat #01̇0#1̇1#. Mesin memindai dari # paling kiri ke kanan untuk baca pasangan (1, 1), lalu memindai ulang untuk memperbarui isi dan menggeser titik; jika pita pertama tumbuh ke kanan, seluruh blok setelah # digeser satu sel ke kanan. Latihan: Hitung jumlah sel terpakai di pita tunggal jika kedua pita virtual masing-masing panjangnya 5.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ekuivalensi komputabilitas k-pita vs 1-pita; analisis batas kuadratik waktu simulasi O(t²(n)) hanya disinggung ringkas tanpa masuk ke teori kelas kompleksitas (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan konstruksi UTM 3-pita di Bab 3 dan mesin bantu reduksi di Bab 9–10.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menggeser seluruh segmen kanan saat kepala virtual mencapai pembatas # dan tulis di luar batas bloknya.</p>
</details>
<details>
<summary><h3>B. Mesin Turing Nondeterministik (NTM) dan Pohon Komputasi</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan cabang komputasi paralel konseptual pada TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memformalkan fungsi transisi NTM dan menggambarkan komputasinya sebagai pohon berderajat hingga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi transisi relasional δ: Q × Γ → 𝒫(Q × Γ × {L, R})</li>
<li>Kriteria penerimaan eksistensial: ada minimal satu cabang mencapai q_accept</li>
<li>Struktur pohon komputasi dengan faktor percabangan maksimum b = max|δ(q, a)|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing Nondeterministik (NTM) memetakan setiap pasangan keadaan dan simbol pita ke himpunan bagian pilihan aksi δ: Q × Γ → 𝒫(Q × Γ × {L, R}) (Sipser 2012 Ed. 3 §3.2; Hopcroft et al. 2007 Ed. 3 §8.4.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Suatu string w diterima oleh NTM N iff pohon komputasi N pada w memuat setidaknya satu simpul daun berkeadaan q_accept.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk mengenali bahasa komposit dalam biner, NTM menebak pembagi p nondeterministik pada pita lalu membaginya deterministik; jika sisa nol, cabang itu masuk q_accept sedang cabang pembagi lain masuk q_reject. Latihan: Gambarkan 3 tingkat pertama pohon komputasi NTM jika |δ(q₀, 0)| = 2 dan |δ(q₁, 1)| = 3.</p>
<h4>Batas Cakupan</h4>
<p>Definisi dan semantik pohon komputasi NTM; tak bahas kelas NP atau NP-completeness (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat langsung bagi pembuktian simulasi BFS di Subbab 2.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap NTM terima string hanya jika semua cabang menerima, atau mengira pohon komputasi NTM selalu berhingga tingginya.</p>
</details>
<details>
<summary><h3>C. Simulasi NTM oleh DTM melalui Pencarian Breadth-First (BFS)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa nondeterminisme tak menambah himpunan bahasa yang dapat dikenali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan mengapa pencarian Depth-First (DFS) gagal dalam simulasi NTM dan susun arsitektur DTM 3-pita berbasis Breadth-First Search (BFS).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kegagalan DFS terjebak pada cabang tak hingga (infinite loop) sebelum cabang terima</li>
<li>Arsitektur 3 pita pada DTM simulator D: pita masukan, pita simulasi, dan pita alamat cabang</li>
<li>Penomoran simpul pohon komputasi dengan string alamat atas alfabet {1, …, b}</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap TM Nondeterministik punya TM Deterministik yang ekuivalen (Sipser 2012 Ed. 3 Teorema 3.16; Hopcroft et al. 2007 Ed. 3 §8.4.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan b = max_{(q,a)} |δ(q, a)|, setiap simpul pada kedalaman d diidentifikasi unik oleh string alamat s ∈ {1, 2, …, b}^d. DTM D bangkitkan alamat urutan leksikografis pendek-ke-panjang (BFS) dan meniru cabang itu dari awal pada pita 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika b = 2, DTM D menguji alamat ε, lalu 1, 2, lalu 11, 12, 21, 22. Jika cabang 1 masuk ke infinite loop setelah 5 langkah, D tetap henti meniru cabang 1 pada kedalaman 5 dan berlanjut ke cabang 2 mungkin terima pada kedalaman 2. Latihan: Tunjukkan urutan 7 alamat pertama yang diuji D saat b = 3.</p>
<h4>Batas Cakupan</h4>
<p>kebenaran algoritma BFS untuk decidability/recognizability; pembengkakan waktu eksponensial tak dianalisis kompleksitas (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan hasil multi-pita Subbab 2.A dengan definisi NTM Subbab 2.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan DFS untuk meniru NTM, atau tak menyalin ulang pita input sebelum meniru setiap alamat baru.</p>
</details>
<details>
<summary><h3>D. Enumerator dan Ekuivalensinya dengan Bahasa Turing-Recognizable</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan model pembangkit daftar string dengan mesin pengenal standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan Enumerator dan buktikan bahwa bahasa ∈ RE iff ada enumerator yang mencetaknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur Enumerator: TM dengan pita output khusus tanpa pita masukan</li>
<li>Konstruksi arah maju (Enumerator → Recognizer): baca cetakan hingga cocok</li>
<li>Konstruksi arah balik (Recognizer → Enumerator): teknik dovetailing pada s₁, s₂, …</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Enumerator ialah TM yang terhubung ke pita cetak dan beri daftar string (boleh berulang dan tak harus terurut); bahasa L ∈ RE iff ada enumerator yang mengenumerasi L (Sipser 2012 Ed. 3 Teorema 3.21; Rogers 1967 Ch. 5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada teknik dovetailing untuk ubah recognizer M jadi enumerator E, pada tahap i = 1, 2, 3, …, E jalankan M pada setiap string s₁, s₂, …, s_i masing-masing paling banyak i langkah, dan cetak s_j jika M terima dalam i langkah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika M tak henti pada s₁ = 'a', simulasi langsung pada s₁ akan macet selamanya hingga s₂ = 'b' (yang diterima dalam 3 langkah) tak pernah tercetak. Dengan dovetailing, pada i = 3, E jalankan s₁ (3 langkah), s₂ (3 langkah → diterima, cetak 'b'), dan s₃ (3 langkah). Latihan: Pada langkah ke-i berapa string s₄ yang diterima M dalam 2 langkah pertama kali dicetak?</p>
<h4>Batas Cakupan</h4>
<p>ekuivalensi enumerator umum dengan RE; enumerator terurut leksikografis di Subbab 4.E.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan asal-usul istilah klasik 'Recursively Enumerable' (RE) yang dipakai di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan recognizer M sampai selesai pada s₁ sebelum mencoba s₂, atau menganggap enumerator harus cetak string unik tanpa duplikasi.</p>
</details>
<details>
<summary><h3>E. Varian Pita Semi-Tak-Terbatas, Multi-Kepala, dan 2-Stack PDA</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan ketahanan kelas komputabilitas terhadap pembatasan atau penambahan perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan ekuivalensi antara TM standar dengan TM pita dua-arah tak batas, TM multi-kepala, serta PDA dengan dua tumpukan (2-stack PDA).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simulasi pita dua-arah tak batas dengan pita dua-jalur</li>
<li>Simulasi TM dengan k kepala pada satu pita oleh TM 1-kepala</li>
<li>Ekuivalensi PDA dengan dua tumpukan (2-stack PDA) dan DTM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TM pita dua-arah tak batas, TM k-kepala, dan otomata pushdown dua-tumpukan (2-stack PDA) semuanya ekuivalen dalam daya komputasi dengan DTM pita-tunggal standar (Hopcroft et al. 2007 Ed. 3 Teorema 8.5–8.6 &amp; §8.5.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada 2-stack PDA, isi pita TM di kiri kepala disimpan di tumpukan 1 (puncak di sel sebelah kiri kepala) dan isi pita mulai posisi kepala ke kanan disimpan di tumpukan 2; pergeseran kepala ke kanan setara dengan pop dari tumpukan 2 dan push ke tumpukan 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk meniru pita dua-arah tak batas memakai satu pita satu-arah, pita dibagi jadi 2 track: track atas menyimpan sel indeks 0, 1, 2, … dan track bawah menyimpan sel indeks -1, -2, -3, … dengan simbol pembatas $ di posisi 0. Latihan: Tuliskan operasi pop/push pada 2-stack PDA untuk meniru transisi δ(q, a) = (r, b, L).</p>
<h4>Batas Cakupan</h4>
<p>Membahas varian struktural TM klasik untuk memperkaya intuisi arsitektur; pembatasan ruang linier (LBA) dibahas khusus di Bab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teorema ekuivalensi Bab 2 sebelum masuk ke pengodean mesin di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penambahan tumpukan ketiga (3-stack PDA) buat mesin lebih kuat lagi dari DTM.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Mesin Turing Universal (UTM), Pengodean, dan Tesis Church-Turing</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ide revolusioner program-sebagai-data, konstruksi TM Universal, serta landasan filosofis-matematis Tesis Church-Turing.</p>
<details>
<summary><h3>A. Pengodean String ⟨M⟩, ⟨M, w⟩, dan Penomoran Gödel</h3></summary>
<p><strong>Catatan:</strong> Memformalkan representasi objek diskret (graf, tata bahasa, mesin) sebagai string biner atau bilangan asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu susun skema pengodean unik tanpa prefiks (prefix-free/delimited) untuk mewakili deskripsi TM M dan pasangan input ⟨M, w⟩.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvensi notasi ⟨O⟩ untuk pengodean objek matematis O ke alfabet {0, 1}</li>
<li>Pengodean transisi δ(q_i, X_j) = (q_k, X_l, D_m) ke format biner 0ⁱ10ʲ10ᵏ10ˡ10ᵐ</li>
<li>Penomoran Gödel dan pemetaan bijektif antara himpunan semua DTM valid dan subset ℕ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap TM M dapat direpresentasikan unik sebagai string biner terbatas ⟨M⟩, dan pasangan mesin beserta masukannya ditulis ⟨M, w⟩ (Sipser 2012 Ed. 3 §3.3; Hopcroft et al. 2007 Ed. 3 §9.1.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menggunakan pengodean unari berpemisah '1': keadaan q_i dikodekan 0ⁱ (dengan q₁ = q₀, q₂ = q_accept, q₃ = q_reject), simbol pita X_j sebagai 0ʲ, arah {L, R} sebagai {0, 00}, dan tiap aturan transisi dipisah oleh '11', serta seluruh ⟨M⟩ dan w dipisah oleh '111'.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Transisi δ(q₁, 0) = (q₂, 1, R) dengan kode 0→0, 1→00, L→0, R→00 dikodekan jadi 010100100100. Jika string input tak mengikuti pola sintaks 0⁺(10⁺)⁴..., dekoder langsung menolak. Latihan: Dekodekan string biner 010010010100 ke aturan transisi δ yang sesuai.</p>
<h4>Batas Cakupan</h4>
<p>pengodean formal TM untuk UTM dan argumen kardinalitas; tak bahas skema kompresi data praktis.</p>
<h4>Keterkaitan</h4>
<p>Memakai definisi 7-tupel Bab 1 dan jadi input langsung bagi UTM di Subbab 3.B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menangani string input yang sintaktis bukan pengodean TM valid (biasanya dianggap mengodekan TM trivial yang langsung menolak).</p>
</details>
<details>
<summary><h3>B. Konstruksi TM Universal (U) dengan Tiga Pita</h3></summary>
<p><strong>Catatan:</strong> Membangun mesin tunggal yang mampu mengeksekusi sembarang deskripsi TM lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur kerja TM Universal U memakai tiga pita dan melacak siklus fetch-decode-execute pada simulasi ⟨M, w⟩.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi pita 1 (deskripsi kode ⟨M⟩), pita 2 (pita kerja simulasi berisi w), dan pita 3 (keadaan aktif M)</li>
<li>Fase validasi sintaks ⟨M, w⟩ pada awal eksekusi</li>
<li>Siklus simulasi: cari pasangan (keadaan di pita 3, simbol pita 2) di dalam pita 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing Universal (UTM) ialah satu TM tetap U yang terima input ⟨M, w⟩ dan meniru komputasi M pada w hingga U terima (menolak/loop) tepat ketika M terima (menolak/loop) pada w (Turing 1936 §6–7; Sipser 2012 Ed. 3 §4.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap langkah simulasi, U baca simbol aktif di pita 2 dan nomor keadaan di pita 3, memindai pita 1 untuk mencocokkan aturan δ yang sesuai, memperbarui pita 2 dan 3, serta menggeser kepala pita 2 sesuai D ∈ {L, R}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan ⟨M, 01⟩ dengan M pada keadaan awal q₁ (disimpan sebagai 0 di pita 3) dan kepala pita 2 di '0'. U mencocokkan awalan 010 pada tabel di pita 1, menemukan target (q₂, 1, R), tulis '1' di pita 2, menggeser kepala pita 2 ke kanan, dan ubah pita 3 jadi 00. Latihan: Jelaskan mengapa U tak pernah jadi decider untuk A_TM walau U meniru M dengan tepat.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan arsitektur 3-pita UTM dan perilaku eksekusinya; bukti formal bahwa L(U) = A_TM tak terputuskan di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan teorematika multi-pita Bab 2.A dan skema pengodean Subbab 3.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira UTM harus dirancang ulang untuk tiap masalah baru, padahal struktur kendali U tetap konstan untuk semua ⟨M, w⟩.</p>
</details>
<details>
<summary><h3>C. Teorema s-m-n (Parameterisasi) dan Interpretasi Program-sebagai-Data</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kemampuan kompilasi parsial pada program TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan dan memakai Teorema s-m-n Kleene untuk susun deskripsi mesin baru dari mesin berparameter dan input tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep program sebagai data: memodifikasi kode ⟨M⟩</li>
<li>Pernyataan Teorema s-m-n Kleene untuk fungsi komputabel parsial</li>
<li>Konstruksi fungsi total komputabel s(⟨M⟩, x) yang beri ⟨M_x⟩</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema s-m-n (Kleene 1938; Kleene 1952 Theorem XXIII; Soare 2016 §1.5) nyatakan bahwa ada fungsi komputabel total yang, diberi deskripsi mesin φ_e(x, y) dan nilai tetap x, beri deskripsi mesin baru s(e, x) yang menghitung y ↦ φ_e(x, y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara operasional untuk TM, diberikan ⟨M, w⟩, ada fungsi komputabel f yang memproduksi kode ⟨M_w⟩ dengan sifat M_w(x) lakukan hal identik seperti M(w) dengan abaikan masukannya x (atau menyambungkan w dengan x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk buktikan masalah bahasa kosong atau masalah lain di Bab 10, kita tak jalankan M pada w, tapi susun TM pembantu yang menanamkan string w sebagai konstanta di dalam kode ⟨M_w⟩ mekanis dalam waktu hingga. Latihan: Tuliskan langkah algoritmis mesin pembuat kode yang ubah ⟨M⟩ dan w jadi ⟨M_w⟩ yang abaikan inputnya dan menyalin w ke pita sebelum jalankan M.</p>
<h4>Batas Cakupan</h4>
<p>aplikasi praktis s-m-n dalam teori reduksi dan rekursi TM; tak masuk ke formalitas indeks penomoran fungsi rekursif-μ yang rumit.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan teknik pembuatan mesin bantu yang akan dipakai intensif di Bab 9, 10, 11, dan 14.</p>
<h4>Kesalahan umum</h4>
<p>Keliru mengira fungsi pembuat kode s(⟨M⟩, w) jalankan M(w); fungsi ini hanya susun kode ⟨M_w⟩ hingga selalu berhenti.</p>
</details>
<details>
<summary><h3>D. Model Komputasi Alternatif: Kalkulus Lambda dan Fungsi Rekursif-μ</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan dua formalisme klasik lain yang terbukti ekuivalen dengan TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu bandingkan paradigma imperatif berbasis keadaan (TM), fungsional berbasis substitusi (λ-kalkulus), dan aritmetik (fungsi rekursif-μ).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalkulus Lambda tak bertipe (Church 1936): abstraksi λx.M, aplikasi (M N), dan reduksi-β</li>
<li>Fungsi Rekursif-μ (Gödel-Herbrand-Kleene): fungsi dasar, komposisi, rekursi primitif, dan operator minimalisasi μ</li>
<li>Mengapa fungsi rekursif primitif saja tak cukup (contoh: Fungsi Ackermann)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selain TM (Turing 1936), model komputasi klasik meliputi Kalkulus Lambda (Church 1936, AJM 58(2):345–363) dan Fungsi Rekursif-μ (Kleene 1952 Introduction to Metamathematics Ch. IX–XI); ketiganya rumuskan kelas fungsi komputabel parsial yang tepat sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi rekursif-μ dibangun dari fungsi nol Z, suksesor S, dan proyeksi P_i^n melalui komposisi, rekursi primitif, serta operator pencarian tak batas μy [f(x, y) = 0] yang dapat tak henti bila tiada y yang memenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Fungsi Ackermann A(m, n) dapat didefinisikan rekursif-μ dan dihitung oleh TM, tetapi tumbuh lebih cepat daripada sembarang fungsi rekursif primitif hingga buktikan perlunya operator-μ. Latihan: Evaluasi reduksi-β untuk ekspresi lambda (λx. (λy. x y)) z.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual λ-kalkulus dan fungsi rekursif-μ serta ekuivalensinya dengan TM; bukan kursus penuh pemrograman fungsional.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat argumen invariansi komputabilitas menuju Tesis Church-Turing di Subbab 3.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira fungsi rekursif primitif (yang selalu berhenti) sudah mencakup semua fungsi yang bisa dihitung oleh TM.</p>
</details>
<details>
<summary><h3>E. Tesis Church-Turing dan Batas Komputabilitas Efektif</h3></summary>
<p><strong>Catatan:</strong> Mengartikulasikan makna filosofis dan praktis dari ekuivalensi semua model komputasi wajar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan Tesis Church-Turing dengan tepat, jelaskan mengapa tesis ini tak terbukti formal, dan menggunakannya untuk membenarkan deskripsi TM tingkat tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyelarasan gagasan intuitif 'algoritma' dengan definisi formal TM</li>
<li>Mengapa Tesis Church-Turing berstatus tesis/hipotesis ilmiah, bukan teorema matematis</li>
<li>Validitas deskripsi tingkat-tinggi (pseudocode) untuk buktikan eksistensi TM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tesis Church-Turing nyatakan bahwa gagasan intuitif mengenai prosedur efektif (algoritma) bertepatan eksak dengan fungsi-fungsi yang bisa dihitung oleh TM (Turing 1936; Church 1936; Sipser 2012 Ed. 3 §3.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena 'algoritma intuitif' informal, tiada bukti formal bagi tesis ini; dukungan datang dari fakta bahwa setiap model wajar (λ-kalkulus, fungsi rekursif-μ, mesin register RAM, bahasa pemrograman modern) terbukti ekuivalen dengan TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk buktikan bahasa graf seperti E_DFA terputuskan, kita cukup mendeskripsikan algoritma penandaan simpul (BFS/DFS) pada tingkat tinggi; berdasar Tesis Church-Turing, algoritma itu pasti dapat dikompilasi jadi 7-tupel TM. Latihan: Jelaskan mengapa komputer kuantum dapat mempercepat beberapa masalah namun tak mematahkan Tesis Church-Turing klasik dalam hal decidability.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Tesis Church-Turing untuk komputabilitas (decidability); Extended Church-Turing Thesis untuk waktu polinomial ialah ranah Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menjadi otorisasi resmi bagi seluruh deskripsi TM tingkat tinggi pada Bab 4 hingga Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan 'kita dapat buktikan Tesis Church-Turing dengan induksi' atau mengira komputer modern lebih kuat decidability daripada TM.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Bahasa Rekursif (Decidable) dan Rekursif Enumerable (RE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan kelas bahasa berbasis TM (R, RE, dan co-RE), buktikan sifat ketertutupannya, dan menghubungkannya dengan Hierarki Chomsky.</p>
<details>
<summary><h3>A. Karakterisasi Bahasa Decidable (Rekursif) vs. Turing-Recognizable (RE)</h3></summary>
<p><strong>Catatan:</strong> Menegaskan perbedaan struktural antara kelas R dan kelas RE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan syarat terminasi pada kelas R dan RE serta memahami terminologi klasik rekursif vs. rekursif enumerable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelas R (Turing-decidable / rekursif): punya decider yang selalu henti pada seluruh Σ*</li>
<li>Kelas RE (Turing-recognizable / rekursif enumerable): punya recognizer yang boleh loop saat w ∉ L</li>
<li>Asal istilah 'rekursif' dari teori fungsi rekursif-μ (Kleene 1952) dan 'enumerable' dari enumerator</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kelas bahasa yang diputuskan oleh TM disebut kelas bahasa decidable atau rekursif (R), sedang kelas bahasa yang dikenali oleh TM disebut Turing-recognizable atau rekursif enumerable (RE) (Sipser 2012 Ed. 3 §3.1; Hopcroft et al. 2007 Ed. 3 §9.1–9.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara formal, L ∈ R ⇔ ∃M (M decider ∧ L(M) = L), sedang L ∈ RE ⇔ ∃M (L(M) = L). Karena setiap decider ialah TM, R ⊆ RE selalu berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Himpunan bilangan prima dalam biner berada di R (TM penguji pembagi selalu berhenti), sedang himpunan ⟨M, w⟩ di mana M henti pada w hanya dijamin di RE oleh simulasi langsung karena kasus tak henti tak pernah selesai disimulasikan. Latihan: Jelaskan mengapa fungsi karakteristik χ_L komputabel total iff L ∈ R.</p>
<h4>Batas Cakupan</h4>
<p>definisi R dan RE; bukti pemisahan ketat R ≠ RE di Bab 7–8.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam definisi pengenal vs pemutus dari Subbab 1.D dan mendasari teorema komplementasi Subbab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan istilah 'rekursif' dengan fungsi yang panggil dirinya sendiri dalam pemrograman biasa.</p>
</details>
<details>
<summary><h3>B. Ko-Turing-Recognizable (co-RE) dan Teorema Komplementasi (RE ∩ co-RE = R)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan salah satu teorema simetri terpenting dalam teori decidability.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan kelas co-RE dan buktikan bahwa bahasa ialah decidable iff bahasa itu dan komplemennya sama-sama Turing-recognizable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi kelas co-RE = {L ⊆ Σ* | L̄ ∈ RE}</li>
<li>Bukti arah maju: R ⊆ RE ∩ co-RE dengan menukar q_accept dan q_reject pada decider</li>
<li>Bukti arah balik: jalankan recognizer M₁ (untuk L) dan M₂ (untuk L̄) paralel bergantian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu bahasa disebut co-Turing-recognizable (co-RE) jika komplemennya L̄ = Σ* \ L ∈ RE. Teorema Komplementasi menyatakan: L decidable (L ∈ R) iff L ∈ RE dan L ∈ co-RE (Sipser 2012 Ed. 3 Teorema 4.22; Hopcroft et al. 2007 Ed. 3 Teorema 9.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika M₁ mengenali L dan M₂ mengenali L̄, decider D untuk L jalankan satu langkah M₁ lalu satu langkah M₂ bergantian (simulasi paralel pada 2 pita). Karena ∀w ∈ Σ*, tepat satu dari w ∈ L atau w ∈ L̄ benar, tepat salah satu dari M₁ atau M₂ pasti henti terima dalam waktu berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan M₁ henti terima jika w ialah rumus yang bisa dibuktikan benar, dan M₂ henti terima jika ¬w bisa dibuktikan benar. Dengan jalankan keduanya bergantian, mesin pemutus pasti henti terima atau menolak. Latihan: Tunjukkan apa yang terjadi bila simulasi tak bergantian (jalankan M₁ penuh lalu M₂) pada w ∉ L.</p>
<h4>Batas Cakupan</h4>
<p>teorema R = RE ∩ co-RE; penerapan langsungnya pada Ā_TM dan EQ_TM di Bab 8 dan 10.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan teknik simulasi paralel 2-pita dari Bab 2.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menukar q_accept dan q_reject pada recognizer biasa M sudah cukup untuk mengenali L̄ (salah, karena M bisa loop pada w ∉ L).</p>
</details>
<details>
<summary><h3>C. Sifat Ketertutupan Bahasa Decidable terhadap Operasi Himpunan dan Bahasa</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kestabilan kelas R terhadap operasi Boolean dan bahasa reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan ketertutupan kelas R terhadap gabungan, irisan, komplemen, konkatenasi, dan bintang Kleene.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketertutupan R terhadap komplemen (tukar q_accept ↔ q_reject pada decider)</li>
<li>Ketertutupan R terhadap gabungan (L₁ ∪ L₂) dan irisan (L₁ ∩ L₂) sekuensial</li>
<li>Ketertutupan R terhadap konkatenasi (L₁L₂) dengan menguji semua n+1 pemecahan string</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kelas bahasa decidable (R) tertutup terhadap operasi komplemen, gabungan, irisan, konkatenasi, dan bintang Kleene (Sipser 2012 Ed. 3 Latihan 3.15; Hopcroft et al. 2007 Ed. 3 Teorema 9.3–9.5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk L₁L₂ dengan input w sepanjang n, decider mencoba semua n + 1 pemecahan w = uv, jalankan decider M₁ pada u dan M₂ pada v; karena keduanya pasti berhenti, decider gabungan juga pasti berhenti. Untuk L*, ada 2^(n-1) partisi string non-kosong untuk n ≥ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan w = 011, untuk menguji w ∈ L₁L₂, decider menguji pasangan (ε, 011), (0, 11), (01, 1), dan (011, ε). Jika minimal satu pasangan buat M₁ terima u dan M₂ terima v, decider terima w; jika keempatnya gagal, decider menolak. Latihan: Jelaskan mengapa kelas R TIDAK tertutup terhadap homomorfisme umum (misalnya penghapusan simbol).</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasi ketertutupan standar kelas R; ketidaktertutupan terhadap homomorfisme disinggung sebagai kontras dengan RE.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kontras langsung terhadap sifat ketertutupan kelas RE di Subbab 4.D.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menguji L* dengan bangkitkan semua string dari L* (bisa tak hingga) alih-alih mempartisi string input w yang panjangnya berhingga.</p>
</details>
<details>
<summary><h3>D. Sifat Ketertutupan Bahasa RE (Union, Intersection, Concatenation, Kleene Star)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat ketertutupan kelas RE dan kegagalan ketertutupannya terhadap komplemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu susun recognizer untuk operasi gabungan, irisan, konkatenasi, dan bintang Kleene pada bahasa RE memakai eksekusi paralel dan dovetailing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa eksekusi sekuensial gagal untuk L₁ ∪ L₂ pada RE dan perlunya simulasi paralel bergantian</li>
<li>Simulasi berurutan yang aman untuk irisan (L₁ ∩ L₂): M₁ harus terima sebelum M₂ dijalankan</li>
<li>Ketertutupan L₁L₂ dan L* pada RE memakai pemilihan nondeterministik atau dovetailing</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kelas bahasa Turing-recognizable (RE) tertutup terhadap gabungan, irisan, konkatenasi, dan bintang Kleene, namun TIDAK tertutup terhadap komplemen (Sipser 2012 Ed. 3 Latihan 3.16 &amp; Bab 4; Hopcroft et al. 2007 Ed. 3 §9.2.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk L₁ ∪ L₂ pada w, mesin D jalankan M₁(w) dan M₂(w) satu langkah bergantian dan terima segera begitu salah satu menerima. Untuk L₁L₂, NTM menebak pemecahan w = uv lalu jalankan M₁(u) dan M₂(v); berdasar Teorema 2.C, NTM ini dapat disimulasikan oleh DTM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada L₁ ∩ L₂, jalankan M₁(w) penuh lalu M₂(w) penuh tetap valid karena w ∈ L₁ ∩ L₂ mensyaratkan keduanya henti menerima; bila M₁(w) loop, memang w ∉ L₁ ∩ L₂ hingga tak masalah jika M₂ tak pernah dijalankan. Latihan: Jelaskan mengapa pada L₁L₂ jika u₁ buat M₁ loop padahal pasangan (u₂, v₂) diterima, pengujian berurutan tanpa dovetailing akan gagal.</p>
<h4>Batas Cakupan</h4>
<p>ketertutupan RE; tak bahas detail operasi inverse homomorphism atau quotient yang jarang dipakai.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan NTM dari Bab 2.B–C dan melengkapi perbandingan kelas R vs RE.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan M₁(w) sampai selesai sebelum M₂(w) pada kasus gabungan L₁ ∪ L₂.</p>
</details>
<details>
<summary><h3>E. Hubungan Hierarki Chomsky dengan Kelas R dan RE (Tata Bahasa Tipe-0)</h3></summary>
<p><strong>Catatan:</strong> Menyambungkan seluruh tangga bahasa formal dari Buku 12 dan 13 ke TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memposisikan kelas bahasa Reguler, Bebas Konteks, Sensitif Konteks (LBA), Decidable (R), dan Tipe-0 (RE) dalam Hierarki Chomsky.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tata bahasa tak batas: aturan α → β dengan α ∈ (V ∪ Σ)⁺</li>
<li>Ekuivalensi bahasa yang dibangkitkan Tata Bahasa Tipe-0 dengan kelas RE (Mesin Turing)</li>
<li>Posisi Tata Bahasa Sensitif Konteks (Tipe-1 / LBA) di dalam kelas R</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Hierarki Chomsky (Chomsky 1956; Hopcroft et al. 2007 Ed. 3 §8.6 &amp; §9.3), tata bahasa tak batas (Tipe-0) bangkitkan tepat kelas bahasa Turing-recognizable (RE), sedang tata bahasa sensitif konteks (Tipe-1) setara dengan Linear Bounded Automata (LBA) yang ialah himpunan bagian ketat dari R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simulasi tata bahasa Tipe-0 oleh NTM memakai dua pita (pita input dan pita derivasi sentensial yang dimulai dari S dan terapkan α → β nondeterministik) buktikan setiap bahasa Tipe-0 berada di RE; sebaliknya, simulasi balik konfigurasi TM uqv sebagai string aturan penulisan ulang buktikan RE ⊆ Tipe-0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aturan penulisan ulang S → aSBC | aBC, CB → BC, aB → ab, bB → bb, bC → bc, cC → cc beri {aⁿbⁿcⁿ | n ≥ 1} (Tipe-1) yang juga berada di R. Latihan: Susun sketsa aturan Tipe-0 yang meniru satu langkah transisi TM δ(q, a) = (r, b, R) pada string konfigurasi.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan Hierarki Chomsky dengan R dan RE; detail masalah LBA di Bab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan materi Buku 12 (Reguler) dan Buku 13 (CFG) ke peta besar Bab 4 dan jadi pengantar untuk Bab 5–6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Tata Bahasa Tipe-0 setara dengan kelas R, padahal Tipe-0 setara dengan RE (muat bahasa tak terputuskan seperti A_TM).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Masalah yang Dapat Diputuskan (Decidable Problems) untuk Bahasa Reguler</h2></summary>
<p><strong>Catatan:</strong> Bab ini buktikan bahwa seluruh masalah keputusan klasik pada DFA, NFA, dan ekspresi reguler bisa diputuskan oleh TM.</p>
<details>
<summary><h3>A. Masalah Keanggotaan DFA dan NFA (A_DFA, A_NFA)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability masalah pengujian keanggotaan string pada otomata berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan A_DFA dan A_NFA sebagai bahasa pengodean dan merancang decider TM yang memutuskannya terjamin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi A_DFA = {⟨B, w⟩ | B ialah DFA yang terima string w}</li>
<li>Algoritma decider untuk A_DFA: validasi pengodean ⟨B, w⟩ dan simulasi |w| langkah</li>
<li>Formulasi A_NFA = {⟨N, w⟩ | N ialah NFA yang terima string w}</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah penerimaan DFA A_DFA = {⟨B, w⟩ | B ialah DFA yang terima w} dan A_NFA = {⟨N, w⟩ | N ialah NFA yang terima w} keduanya ialah bahasa Turing-decidable (Sipser 2012 Ed. 3 Teorema 4.1–4.2; Hopcroft et al. 2007 Ed. 3 §4.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Decider M untuk A_DFA memvalidasi sintaks ⟨B, w⟩ (menolak jika format rusak), meniru keadaan aktif B dari q₀ melalui tepat |w| transisi δ, dan terima iff keadaan akhir ∈ F. Karena |w| berhingga, M pasti henti sebanyak langkah berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan ⟨B, 010⟩ dengan B punya 3 keadaan, TM baca karakter '0', '1', '0' satu per satu dan melacak keadaan aktif; setelah karakter ketiga habis, TM cek apakah keadaan itu termasuk himpunan terima F. Untuk ⟨N, w⟩, TM mengonversi N jadi DFA ekuivalen D (maksimal 2^|Q| keadaan) lalu jalankan subrutin decider A_DFA pada ⟨D, w⟩. Latihan: Mengapa simulasi langsung himpunan keadaan aktif pada A_NFA juga menjamin terminasi?</p>
<h4>Batas Cakupan</h4>
<p>Membahas decidability A_DFA dan A_NFA sebagai bahasa pengodean; dasar DFA/NFA sendiri diasumsikan sudah dipahami dari Buku 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi blok bangunan (subrutin) bagi decider EQ_DFA dan A_REX di Subbab 5.B–5.D.</p>
<h4>Kesalahan umum</h4>
<p>Lupa cek validitas sintaksis pengodean ⟨B, w⟩ pada langkah awal decider hingga mesin bisa gagal atau salah tafsir saat terima string acak.</p>
</details>
<details>
<summary><h3>B. Masalah Keanggotaan Ekspresi Reguler (A_REX) dan Konversi Terstruktur</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability keanggotaan string terhadap ekspresi reguler melalui reduksi ke NFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memformalkan A_REX dan susun decidernya dengan memanfaatkan teorema ekuivalensi Kleene dan subrutin A_NFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi A_REX = {⟨R, w⟩ | R ialah ekspresi reguler yang bangkitkan w}</li>
<li>Konversi ekspresi reguler R jadi NFA ekuivalen N (konstruksi McNaughton-Yamada-Thompson)</li>
<li>Pemanfaatan decider A_NFA sebagai subrutin untuk memutuskan ⟨N, w⟩</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah penerimaan ekspresi reguler A_REX = {⟨R, w⟩ | R ialah ekspresi reguler yang bangkitkan string w} ∈ R (Sipser 2012 Ed. 3 Teorema 4.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Decider P untuk A_REX bekerja dalam dua tahap: (1) validasi R dan konversi R jadi NFA ekuivalen N dengan prosedur komposisi rekursif (Sipser Teorema 1.54), (2) jalankan decider A_NFA (Teorema 4.2) pada ⟨N, w⟩ dan kembalikan hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk menguji ⟨(0∪1)*01, 101⟩, P mengonversi (0∪1)*01 jadi NFA N ber-8 keadaan dengan ε-transisi, lalu panggil subrutin A_NFA pada ⟨N, 101⟩ yang mengembalikan 'terima'. Latihan: Tunjukkan bahwa masalah apakah DFA dan ekspresi reguler terima bahasa sama juga decidable.</p>
<h4>Batas Cakupan</h4>
<p>komposisi decider untuk A_REX; detail langkah konstruksi Thompson tak diulang penuh karena sudah di Buku 12.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pola modularitas Subbab 5.A dan mendemonstrasikan pola pemanggilan subrutin sebelum masuk ke E_DFA.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mencocokkan ekspresi reguler tanpa buktikan penghentiannya ketika ada operator bintang Kleene bersarang seperti (a*)*.</p>
</details>
<details>
<summary><h3>C. Masalah Kekosongan DFA (E_DFA) via Penjangkauan Graf</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability pengujian apakah DFA terima setidaknya satu string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan E_DFA dan merancang algoritma penandaan graf yang memutuskan kekosongan bahasa DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi E_DFA = {⟨A⟩ | A ialah DFA dan L(A) = ∅}</li>
<li>Transformasi masalah kekosongan bahasa jadi keterjangkauan simpul dari q₀ ke F</li>
<li>Algoritma penandaan iteratif (BFS/penandaan keadaan) dengan batas |Q| iterasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah kekosongan DFA E_DFA = {⟨A⟩ | A ialah DFA dengan L(A) = ∅} ∈ R (Sipser 2012 Ed. 3 Teorema 4.4; Hopcroft et al. 2007 Ed. 3 §4.3.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Decider T menandai q₀, lalu mengulang: tandai setiap keadaan q yang punya transisi masuk dari keadaan yang sudah tertandai, hingga tiada keadaan baru yang tertandai (maksimal |Q| putaran). T terima ⟨A⟩ jika tiada satu pun keadaan terima di F yang tertandai; jika ada, T menolak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan DFA A punya Q = {q₀, q₁, q₂}, F = {q₂}, dan transisi hanya menghubungkan q₀ ↔ q₁ tanpa busur ke q₂. Algoritma penandaan menandai q₀ lalu q₁, henti pada putaran ke-2 karena tiada simpul baru; karena q₂ ∉ {q₀, q₁}, T terima ⟨A⟩ (L(A) = ∅). Latihan: Modifikasi algoritma T untuk putuskan apakah dua DFA A dan B punya irisan kosong (L(A) ∩ L(B) = ∅).</p>
<h4>Batas Cakupan</h4>
<p>algoritma penjangkauan untuk E_DFA; sebagai kontras, masalah E_TM akan dibuktikan tak terputuskan di Bab 10.A.</p>
<h4>Keterkaitan</h4>
<p>Menjadi subrutin utama untuk buktikan decidability EQ_DFA di Subbab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Menguji kekosongan L(A) dengan jalankan A pada semua string di Σ* hingga panjang tertentu tanpa tentukan batas panjang |Q|.</p>
</details>
<details>
<summary><h3>D. Masalah Ekuivalensi DFA (EQ_DFA) melalui Beda Simetris</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability kesetaraan dua DFA dengan mereduksinya ke masalah kekosongan E_DFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu susun konstruksi produk beda simetris dua DFA dan menggunakannya bersama decider E_DFA untuk memutuskan EQ_DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi EQ_DFA = {⟨A, B⟩ | A dan B ialah DFA dengan L(A) = L(B)}</li>
<li>Identitas himpunan: L(A) = L(B) ⇔ (L(A) ∩ L(B)̄) ∪ (L(A)̄ ∩ L(B)) = ∅</li>
<li>Konstruksi produk DFA C untuk beda simetris L(A) △ L(B) dengan F_C = (F_A × (Q_B \ F_B)) ∪ ((Q_A \ F_A) × F_B)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah ekuivalensi dua DFA EQ_DFA = {⟨A, B⟩ | A, B ialah DFA dengan L(A) = L(B)} ∈ R (Sipser 2012 Ed. 3 Teorema 4.5; Hopcroft et al. 2007 Ed. 3 §4.4.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstruksi DFA produk C = (Q_A × Q_B, Σ, δ_C, (q₀A, q₀B), F_C) dengan δ_C((p, q), a) = (δ_A(p, a), δ_B(q, a)) dan F_C terima tepat ketika satu komponen terima dan komponen lainnya menolak. Maka L(C) = L(A) △ L(B), hingga L(A) = L(B) ⇔ L(C) = ∅ ⇔ ⟨C⟩ ∈ E_DFA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika A terima string berawalan '0' dan B terima string berakhiran '1', C terima string seperti '00' (diterima A, ditolak B) atau '11' (ditolak A, diterima B). Subrutin E_DFA menemukan bahwa keadaan terima C dapat dijangkau dari keadaan awal, hingga EQ_DFA tolak ⟨A, B⟩. Latihan: Tunjukkan cara memodifikasi F_C untuk memutuskan masalah inklusi L(A) ⊆ L(B).</p>
<h4>Batas Cakupan</h4>
<p>reduksi positif ke E_DFA untuk DFA; masalah ekuivalensi CFG (EQ_CFG) dan TM (EQ_TM) masing-masing tak terputuskan (Bab 10 &amp; 12).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan sifat ketertutupan bahasa reguler dengan Subbab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Menguji ekuivalensi A dan B dengan bandingkan jumlah keadaan atau struktur grafnya (dua DFA non-isomorfik bisa terima bahasa yang sama).</p>
</details>
<details>
<summary><h3>E. Masalah Ketakterhinggaan DFA dan Kompleksitas Keputusan Dasar</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability pengujian apakah bahasa reguler memuat tak hingga banyak string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan masalah ketakterhinggaan DFA (INF_DFA) dan buktikan sifat decidable-nya memakai Lema Pemompaan serta deteksi siklus graf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi INF_DFA = {⟨A⟩ | A ialah DFA dengan |L(A)| = ∞}</li>
<li>Kriteria graf: ada siklus yang dapat dijangkau dari q₀ dan dapat menjangkau F</li>
<li>Kriteria panjang terbatas via Lema Pemompaan: L(A) tak hingga ⇔ ∃w ∈ L(A) dengan |Q| ≤ |w| &lt; 2|Q|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah apakah DFA terima bahasa tak hingga INF_DFA = {⟨A⟩ | A ialah DFA dan L(A) tak hingga} ∈ R (Hopcroft et al. 2007 Ed. 3 Teorema 4.21; Sipser 2012 Ed. 3 Latihan 4.10).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan panjang pumping n = |Q|, setiap string w ∈ L(A) dengan |w| ≥ 2n dapat dipompa turun jadi string dalam L(A) yang panjangnya di antara n dan 2n − 1. Jadi |L(A)| = ∞ ⇔ ada w ∈ L(A) dengan n ≤ |w| ≤ 2n − 1, yang dapat diuji sebanyak string hingga (atau dalam graf dengan mendeteksi siklus pada lintasan q₀ → F).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada DFA 3-keadaan (n = 3), cukup menguji string sepanjang 3, 4, dan 5 di atas Σ; atau lebih efisien, pangkas semua simpul yang tak terjangkau dari q₀ maupun tak bisa mencapai F, lalu periksa apakah subgraf tersisa muat siklus berarah. Latihan: Buktikan kebenaran ekuivalensi antara keberadaan siklus yang berguna dengan |L(A)| = ∞.</p>
<h4>Batas Cakupan</h4>
<p>Menutup kelompok masalah decidable untuk bahasa reguler; tak bahas efisiensi waktu polinomial detail (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan properti Lema Pemompaan dari Buku 12 sebagai alat pembuktian decidability dan jadi pembanding langsung bagi INF_CFG di Bab 6.C.</p>
<h4>Kesalahan umum</h4>
<p>Hanya cek ada tidaknya siklus di DFA tanpa memastikan siklus itu dapat dicapai dari q₀ DAN punya lintasan keluar menuju keadaan terima F.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Masalah yang Dapat Diputuskan untuk CFG (CFG)</h2></summary>
<p><strong>Catatan:</strong> Bab ini bahas masalah-masalah pada CFG (CFG) yang dapat diputuskan, dan menandai batas tepat di mana decidability berakhir.</p>
<details>
<summary><h3>A. Masalah Keanggotaan CFG (A_CFG) melalui Bentuk Normal Chomsky (CNF)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa pengujian keanggotaan string tiap CFG selalu henti dan dapat diputuskan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan A_CFG dan merancang decider memakai konversi ke Bentuk Normal Chomsky (CNF) dengan batas panjang derivasi 2n − 1.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi A_CFG = {⟨G, w⟩ | G ialah CFG yang turunkan string w}</li>
<li>Mengapa pencoba derivasi BFS/DFS langsung bisa gagal henti pada aturan ε atau unit</li>
<li>Konversi G ke Bentuk Normal Chomsky (CNF) ekuivalen dalam langkah terhingga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah keanggotaan CFG A_CFG = {⟨G, w⟩ | G ialah CFG yang bangkitkan w} ∈ R (Sipser 2012 Ed. 3 Teorema 4.7; Hopcroft et al. 2007 Ed. 3 §7.4.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam Bentuk Normal Chomsky (aturan A → BC atau A → a, serta S → ε jika ε ∈ L(G)), setiap derivasi string w panjang n ≥ 1 butuh tepat 2n − 1 langkah: n − 1 langkah aturan biner A → BC dan n langkah aturan terminal A → a. Decider cukup cek semua derivasi sepanjang 2n − 1 (atau jalankan tabel CYK).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk w = 'aba' (n = 3), setiap derivasi dalam CNF pasti punya tepat 2(3) − 1 = 5 langkah. Jika daftar berhingga semua derivasi 5-langkah dari S tak beri 'aba', decider henti dan tolak dengan pasti. Latihan: Mengapa aturan unit A → B dapat menciptakan siklus derivasi tak hingga jika G tak dikonversi ke CNF lebih dulu?</p>
<h4>Batas Cakupan</h4>
<p>jaminan terminasi dan decidability A_CFG; detail teknik parsing LL/LR dan CYK kompilator telah di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan lompatan teknik pembuktian dari simulasi langsung DFA (Bab 5.A) ke pembatasan panjang derivasi CNF.</p>
<h4>Kesalahan umum</h4>
<p>Mengira konversi ke CNF hanya optimasi kecepatan; tanpa eliminasi ε- dan unit-production, derivasi string bisa melingkar tak berujung.</p>
</details>
<details>
<summary><h3>B. Masalah Kekosongan CFG (E_CFG) dengan Penandaan Simbol Produktif</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability kekosongan bahasa yang dibangkitkan oleh CFG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan E_CFG dan merancang algoritma penandaan bottom-up dari terminal menuju simbol awal S.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi E_CFG = {⟨G⟩ | G ialah CFG dengan L(G) = ∅}</li>
<li>Mengapa menguji string satu per satu tak bisa buktikan L(G) = ∅</li>
<li>Algoritma penandaan simbol produktif iteratif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah kekosongan CFG E_CFG = {⟨G⟩ | G ialah CFG dengan L(G) = ∅} ∈ R (Sipser 2012 Ed. 3 Teorema 4.8; Hopcroft et al. 2007 Ed. 3 §7.4.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Decider R menandai seluruh simbol terminal (dan ε). Secara berulang, tiap aturan A → X₁X₂…X_k, jika seluruh X_i sudah tertandai, tandai variabel A. Ulangi hingga tiada variabel baru yang tertandai; R terima ⟨G⟩ (bahasa kosong) iff simbol awal S tak tertandai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada G dengan aturan S → AB, A → aA | a, B → bB (tanpa aturan dasar terminal untuk B), putaran pertama menandai a, b; putaran kedua menandai A (dari A → a); putaran ketiga tiada variabel baru yang tertandai karena B bergantung pada B sendiri. S tetap tak tertandai, hingga R terima ⟨G⟩ (L(G) = ∅). Latihan: Terapkan algoritma penandaan pada S → AC, A → a, B → b, C → ε.</p>
<h4>Batas Cakupan</h4>
<p>algoritma penandaan produktivitas untuk E_CFG; pembersihan simbol tak terjangkau untuk minimasi tata bahasa sudah di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kontras langsung terhadap ketakterputusan E_TM (Bab 10.A) dan masalah irisan dua CFG (Bab 12.E).</p>
<h4>Kesalahan umum</h4>
<p>Menguji E_CFG dari atas ke bawah (dari S) tanpa mendeteksi variabel non-produktif yang hanya berputar di antara variabel.</p>
</details>
<details>
<summary><h3>C. Masalah Ketakterhinggaan CFG dan Pohon Derivasi Berulang</h3></summary>
<p><strong>Catatan:</strong> Membuktikan decidability pengujian ketakterhinggaan CFL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan INF_CFG dan buktikan kebenaran uji batas panjang string atau deteksi siklus variabel produktif-terjangkau.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi INF_CFG = {⟨G⟩ | G ialah CFG dengan |L(G)| = ∞}</li>
<li>Pembersihan simbol tak berguna dan eliminasi aturan ε serta unit</li>
<li>Kriteria graf ketergantungan variabel: L(G) tak hingga iff ada siklus variabel di tata bahasa bersih</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah ketakterhinggaan CFG INF_CFG = {⟨G⟩ | G ialah CFG dan |L(G)| = ∞} ∈ R (Hopcroft et al. 2007 Ed. 3 Teorema 7.28; Sipser 2012 Ed. 3 Latihan 4.11).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah mengonversi G ke CNF dan membuang semua variabel yang tak produktif maupun tak terjangkau dari S, grafik ketergantungan variabel (busur A → B jika ada aturan A → BC atau A → CB) punya siklus berarah iff L(G) tak hingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setelah konversi ke CNF bersih, jika ada aturan A → BC, B → AD, setiap derivasi yang melewati A dapat memompa pohon parse berkali-kali beri string makin panjang tanpa batas. Sebaliknya tanpa siklus, tinggi pohon derivasi maksimal |V| hingga hanya ada berhingga string. Latihan: Jelaskan mengapa penghapusan variabel tak berguna wajib dilakukan sebelum cari siklus pada graf ketergantungan.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan decidability INF_CFG melalui struktur CNF bersih; tak mengulang bukti Lema Pemompaan CFL dari Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pemanfaatan CNF dari Subbab 6.A dan pembersihan simbol dari Subbab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menghapus aturan unit atau ε-production sebelum cari siklus, atau menyertakan variabel tak produktif dalam pengecekan siklus.</p>
</details>
<details>
<summary><h3>D. Semua CFL ialah Decidable (CFL ⊂ R)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa seluruh kelas CFL berada ketat di dalam kelas bahasa decidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan inklusi CFL ⊂ R dengan susun decider tetap tiap CFL L.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan teorema: setiap CFL ∈ R (Sipser Teorema 4.9)</li>
<li>Strategi pembuktian dengan menanamkan deskripsi tetap ⟨G⟩ ke dalam decider M_G</li>
<li>Mengapa penanaman ⟨G⟩ menghindari keharusan mengonversi CFG ke TM langkah-demi-langkah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap CFL (CFL) ∈ R, hingga CFL ⊂ R (Sipser 2012 Ed. 3 Teorema 4.9; Hopcroft et al. 2007 Ed. 3 §8.6).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Misalkan L = L(G) untuk CFG tetap G. Kita rumuskan TM M_G yang pada w langsung panggil decider A_CFG (Subbab 6.A) pada ⟨G, w⟩ dengan ⟨G⟩ tertanam sebagai konstanta internal. Karena decider A_CFG selalu henti pada setiap w, M_G juga selalu henti dan memutuskan L(G).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bahasa ekspresi aritmetika seimbang atau bahasa XML terstruktur tak perlu diprogramkan dengan logika penandaan pita manual pada TM; cukup nyatakan tata bahasa G-nya, maka M_G otomatis jadi decider. Karena {aⁿbⁿcⁿ} ∈ R (Bab 1.F) tetapi ∉ CFL, inklusi ketat: CFL ⊂ R. Latihan: Buktikan pula bahwa setiap bahasa reguler berada di R memakai argumen serupa dengan A_DFA.</p>
<h4>Batas Cakupan</h4>
<p>bukti inklusi CFL ⊂ R melalui subrutin A_CFG; hierarki kelas lalu (CSL dan RE) di Bab 19.A.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan hasil Bab 1.F ({aⁿbⁿcⁿ}), Bab 5.A, dan Bab 6.A jadi satu teorema struktur kelas bahasa.</p>
<h4>Kesalahan umum</h4>
<p>Mengira buktikan CFL ⊂ R harus dengan membangun simulasi PDA nondeterministik (yang berisiko masuk ke loop ε-transisi jika tak hati-hati).</p>
</details>
<details>
<summary><h3>E. Batas Decidability CFG: Pengantar Masalah yang Tak Terputuskan pada CFG</h3></summary>
<p><strong>Catatan:</strong> Menandai kontras tajam antara masalah yang decidable pada DFA vs. yang tak terputuskan pada CFG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan masalah CFG yang decidable (A_CFG, E_CFG, INF_CFG) dengan masalah CFG yang tak terputuskan (EQ_CFG, ALL_CFG, ambiguitas, irisan kosong).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa teknik produk DFA gagal pada EQ_CFG: CFL tak tertutup terhadap komplemen dan irisan</li>
<li>Daftar masalah tak terputuskan pada CFG: EQ_CFG, L(G) = Σ* (ALL_CFG), L(G₁) ∩ L(G₂) = ∅, dan ambiguitas CFG</li>
<li>Pengecualian khusus: ekuivalensi untuk Deterministic PDA (EQ_DPDA) terbukti decidable (Sénizergues 1997/2001)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Beda dari DFA, masalah ekuivalensi dua CFG (EQ_CFG), masalah keuniversalan L(G) = Σ* (ALL_CFG), kekosongan irisan dua CFG, dan pendeteksian ambiguitas CFG semuanya tak terputuskan (Sipser 2012 Ed. 3 §5.1–5.2; Hopcroft et al. 2007 Ed. 3 §9.5). Sebaliknya ekuivalensi DPDA terbukti decidable (Sénizergues 2001, Theor. Comput. Sci. 251:1–166).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alasan struktural kegagalan reduksi seperti EQ_DFA ialah ketidaktertutupan CFL terhadap komplemen dan irisan: untuk dua CFG G₁ dan G₂, bahasa beda simetris L(G₁) △ L(G₂) umumnya bukan CFL hingga tak bisa diumpankan ke decider E_CFG.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua kompilator bahasa pemrograman yang masing-masing didefinisikan dengan CFG umum tak punya algoritma umum untuk memverifikasi apakah keduanya terima himpunan program yang persis. Latihan: Berikan contoh dua CFL yang komplemennya atau irisannya bukan CFL sebagai ilustrasi kegagalan metode produk DFA.</p>
<h4>Batas Cakupan</h4>
<p>Menjadi jembatan motivasional menuju bukti ketakterputusan; bukti formal untuk masalah CFG ini baru dibangun di Bab 12.D–E dan Bab 13.C setelah PCP dan sejarah komputasi.</p>
<h4>Keterkaitan</h4>
<p>Menutup kelompok topik decidable Bab 5–6 dan mengantarkan Bab 7 (Diagonalisasi).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan keliru bahwa karena A_CFG dan E_CFG decidable, maka EQ_CFG pasti decidable juga seperti EQ_DFA.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Metode Diagonalisasi Cantor dan Kardinalitas Tak Terhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teknik diagonalisasi Cantor untuk bandingkan ukuran himpunan tak hingga dan buktikan eksistensi bahasa di luar jangkauan TM.</p>
<details>
<summary><h3>A. Himpunan Terhitung (Countable) dan Korespondensi Satu-ke-Satu</h3></summary>
<p><strong>Catatan:</strong> Membangun fondasi perbandingan kardinalitas himpunan tak hingga melalui bijeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan himpunan terhitung dan buktikan keterhitungan ℤ serta ℚ⁺ memakai fungsi bijeksi atau penomoran zig-zag.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi korespondensi satu-ke-satu (bijeksi) f: A → B untuk dua himpunan berhingga maupun tak hingga</li>
<li>Himpunan terhitung: berhingga atau berkorespondensi dengan ℕ</li>
<li>Keterhitungan bilangan bulat ℤ dan himpunan rasional positif ℚ⁺ melalui tabel Cantor</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua himpunan A dan B punya ukuran (kardinalitas) sama jika ada bijeksi f: A → B; himpunan disebut terhitung jika berhingga atau berkardinalitas sama dengan ℕ (ℵ₀) (Cantor 1874; Sipser 2012 Ed. 3 Definisi 4.14–4.15; Hopcroft et al. 2007 Ed. 3 §9.1.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk buktikan ℚ⁺ terhitung, susun pecahan p/q dalam matriks (p, q) ∈ ℕ × ℕ, lewati pecahan yang tak paling sederhana, lalu telusuri diagonal (p + q = 2, 3, 4, …) untuk beri korespondensi 1-ke-1 dengan ℕ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pasangan (1,1)→1/1, (2,1)→2/1, (1,2)→1/2, (3,1)→3/1, (2,2) dilewati karena 2/2=1/1, (1,3)→1/3. Dengan penelusuran diagonal ini, setiap bilangan rasional positif mendapat nomor urut tepat satu. Latihan: Tunjukkan bijeksi eksplisit f: ℕ → ℤ untuk buktikan ℤ terhitung.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dasar teori himpunan terhitung sebatas kebutuhan teori komputabilitas; tak masuk ke aritmetika ordinal transfinit lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan untuk membedakan ukuran himpunan TM (terhitung) vs himpunan bahasa (tak terhitung) pada Subbab 7.B–7.E.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung ℚ⁺ dengan mendaftar baris-demi-baris (1/1, 2/1, 3/1, …) hingga 1/2 tak pernah tercapai dalam daftar berhingga.</p>
</details>
<details>
<summary><h3>B. Bukti Diagonalisasi Cantor atas Ketakterhitungan Bilangan Riil ℝ</h3></summary>
<p><strong>Catatan:</strong> Mendemonstrasikan metode diagonalisasi Cantor klasik pada interval bilangan riil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merekonstruksi bukti diagonalisasi Cantor bahwa himpunan bilangan riil ℝ ialah tak terhitung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Asumsi kontradiksi: misalkan interval (0, 1) atau ℝ dapat didaftar f: ℕ → ℝ</li>
<li>Representasi desimal tak batas dan pencegahan ambiguitas 0,999… = 1,000…</li>
<li>Konstruksi bilangan diagonal x berbeda pada digit ke-i dari f(i)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan bilangan riil ℝ tak terhitung, dibuktikan oleh Georg Cantor (1891) memakai argumen diagonalisasi (Sipser 2012 Ed. 3 Teorema 4.17).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika daftar f(1), f(2), … memuat semua bilangan riil di (0, 1), definisikan x = 0, d₁d₂d₃… dengan pilih d_i = 4 jika digit ke-i dari f(i) bukan 4, dan d_i = 5 jika digit ke-i dari f(i) ialah 4. Karena hanya memakai digit 4 dan 5, x bebas dari ambiguitas ekor 9 berulang, namun x ≠ f(i) tiap i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika f(1) = 0,1415…, f(2) = 0,5555…, f(3) = 0,1245…, maka digit diagonal ialah (1, 5, 4), hingga x mulai dengan 0,445…. x berbeda dari f(1) di digit ke-1, dari f(2) di digit ke-2, dan dari f(3) di digit ke-3. Latihan: Mengapa pilih digit {0, 9} untuk membentuk x berisiko menimbulkan kontradiksi palsu?</p>
<h4>Batas Cakupan</h4>
<p>mekanisme pembuktian diagonalisasi Cantor klasik; tak bahas Hipotesis Kontinum (CH).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pola argumen yang diadaptasi langsung ke ruang bahasa di Subbab 7.C dan ke mesin D pada A_TM di Bab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Memilih aturan d_i = (digit_i + 1) mod 10 tanpa menghindari akhiran 999… atau 000… yang punya dua representasi desimal sama.</p>
</details>
<details>
<summary><h3>C. Ketakterhitungan Himpunan Kuasa 𝒫(ℕ) dan Ruang Bahasa Σ*</h3></summary>
<p><strong>Catatan:</strong> Mengeneralisasi diagonalisasi ke himpunan kuasa dan himpunan seluruh bahasa formal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan bahwa Σ* terhitung tetapi himpunan seluruh bahasa 𝒫(Σ*) tak terhitung melalui bijeksi dengan urutan biner tak hingga ℬ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterhitungan Σ* untuk alfabet berhingga non-kosong Σ melalui urutan shortlex</li>
<li>Representasi setiap bahasa L ⊆ Σ* sebagai urutan biner karakteristik tak hingga χ_L ∈ ℬ</li>
<li>Teorema Cantor: tiap himpunan A, |A| &lt; |𝒫(A)|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alfabet berhingga non-kosong Σ, himpunan string Σ* ialah terhitung (|Σ*| = ℵ₀), sedang himpunan seluruh bahasa ℒ = 𝒫(Σ*) tak terhitung (Sipser 2012 Ed. 3 Korolari 4.18).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan mengurutkan Σ* = {s₁, s₂, s₃, …}, setiap bahasa L ⊆ Σ* berkorespondensi 1-ke-1 dengan barisan biner tak batas B_L = b₁b₂b₃… di mana b_i = 1 iff s_i ∈ L. Argumen diagonalisasi pada himpunan barisan biner ℬ buktikan ℒ tak terhitung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Σ = {0, 1} dan daftar bahasa L₁, L₂, …, buat bahasa diagonal L_D di mana s_i ∈ L_D iff s_i ∉ L_i (membalik bit ke-i pada tabel keanggotaan). Bahasa L_D pasti berbeda dari setiap L_i dalam daftar pada string s_i. Latihan: Tunjukkan bahwa himpunan seluruh bahasa berhingga di atas Σ tetap terhitung, walau 𝒫(Σ*) tak terhitung.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kardinalitas ruang bahasa Σ* dan 𝒫(Σ*); tak bahas struktur aljabar topologi Cantor.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan perbandingan langsung dengan kardinalitas himpunan semua TM di Subbab 7.D–7.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena setiap string di Σ* panjangnya berhingga dan jumlahnya terhitung, maka himpunan bahasa 𝒫(Σ*) juga terhitung.</p>
</details>
<details>
<summary><h3>D. Keterhitungan Himpunan Semua TM (|TM| = ℵ₀)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa jumlah seluruh program atau TM mungkin hanya terhitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan bahwa himpunan semua TM berhingga-deskripsi terhitung melalui pengodean string terbatas ⟨M⟩.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap TM M dikodekan jadi string berhingga ⟨M⟩ di atas Σ* (Bab 3.A)</li>
<li>Himpunan seluruh pengodean TM valid ialah himpunan bagian dari Σ*</li>
<li>Pengurutan himpunan semua TM: M₁, M₂, M₃, … kanonik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan seluruh TM (dan seluruh program komputer) terhitung dengan kardinalitas ℵ₀ (Sipser 2012 Ed. 3 §4.2; Hopcroft et al. 2007 Ed. 3 §9.1.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena setiap TM M punya deskripsi berhingga ⟨M⟩ ∈ {0, 1}*, himpunan semua TM terinjeksi ke {0, 1}*. Karena {0, 1}* terhitung dan setiap subset dari himpunan terhitung juga terhitung, maka jumlah total TM paling banyak ℵ₀ (dan tak hingga karena bisa menambah keadaan dummy).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika kita mengurutkan semua string biner {ε, 0, 1, 00, 01, …} dan menyaring hanya valid sintaks sebagai pengodean TM, kita memperoleh daftar lengkap M₁, M₂, M₃, … tanpa ada satu pun TM yang terlewat. Latihan: Mengapa himpunan seluruh CFG dan DFA juga masing-masing hanya berjumlah terhitung?</p>
<h4>Batas Cakupan</h4>
<p>keterhitungan himpunan TM; skema detail pengodean biner sudah di Bab 3.A.</p>
<h4>Keterkaitan</h4>
<p>Bergantung pada Subbab 7.A dan Subbab 3.A, lalu digabung dengan Subbab 7.C untuk melahirkan hasil eksistensi di Subbab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena pita TM tak hingga panjangnya, maka deskripsi TM juga tak hingga panjangnya.</p>
</details>
<details>
<summary><h3>E. Eksistensi Bahasa Non-Turing-Recognizable melalui Argumen Kardinalitas</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa hampir semua bahasa di alam semesta matematis tak terkenali oleh TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu simpulkan eksistensi bahasa yang bukan Turing-recognizable (dan tak decidable) dari perbandingan kardinalitas himpunan TM dan 𝒫(Σ*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan L: {TM} → 𝒫(Σ*) yang memetakan setiap M ke L(M)</li>
<li>Fakta bahwa domain {TM} terhitung (ℵ₀) sedang kodomain 𝒫(Σ*) tak terhitung (2^ℵ₀)</li>
<li>Kesimpulan mutlak: pemetaan L mustahil surjektif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Terdapat bahasa yang tak ∈ RE (non-RE), karena himpunan semua bahasa 𝒫(Σ*) tak terhitung sedang himpunan semua TM terhitung (Sipser 2012 Ed. 3 Korolari 4.18; Hopcroft et al. 2007 Ed. 3 Teorema 9.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Banyaknya bahasa Turing-recognizable paling banyak |TM| = ℵ₀, sedang banyaknya seluruh bahasa ialah |𝒫(Σ*)| = 2^(ℵ₀) &gt; ℵ₀. Oleh karena itu, RE ⊂ 𝒫(Σ*).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Meskipun ada tak hingga banyak algoritma yang bisa ditulis manusia sepanjang sejarah, 'ukuran tak hingga' algoritma (ℵ₀) kalah jauh dibanding ukuran himpunan semua masalah keputusan (2^ℵ₀). Latihan: Tunjukkan bahwa hanya dengan argumen kardinalitas ini kita tahu ada bahasa non-RE, namun kita belum menunjuk satu bahasa konkret yang spesifik.</p>
<h4>Batas Cakupan</h4>
<p>Bukti non-konstruktif eksistensi bahasa di luar RE; konstruksi bahasa konkret seperti Ā_TM dan HALT_TM dilakukan di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup rantai logika Subbab 7.A–7.D dan memotivasi pembuktian konkret di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bukti kardinalitas langsung beri tahu bahasa mana yang non-RE (bukti ini hanya buktikan eksistensi, bukan menunjuk contoh konkretnya).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Masalah Penghentian dan A_TM</h2></summary>
<p><strong>Catatan:</strong> Bab ini buktikan konstruktif ketakterputusan bahasa penerimaan universal A_TM dan Masalah Penghentian HALT_TM, serta tunjukkan eksistensi konkret bahasa non-RE.</p>
<details>
<summary><h3>A. Formulasi A_TM = {⟨M, w⟩ | M terima w} dan Sifat Turing-Recognizable</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan masalah keputusan universal TM dan buktikan posisinya di kelas RE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan definisi formal A_TM dan buktikan bahwa A_TM ∈ RE memakai TM Universal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi A_TM = {⟨M, w⟩ | M ialah TM dan M terima w}</li>
<li>Mengapa A_TM ialah representasi formal pertanyaan: 'Apakah program M terima input w?'</li>
<li>Bukti A_TM ∈ RE melalui konstruksi recognizer U (Mesin Turing Universal)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa penerimaan TM didefinisikan sebagai A_TM = {⟨M, w⟩ | M ialah TM dan M terima w}; bahasa ini ∈ RE (A_TM ∈ RE) karena dikenali oleh TM Universal U (Sipser 2012 Ed. 3 §4.2; Turing 1936).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mesin Universal U terima input ⟨M, w⟩, memvalidasi format pengodean, dan meniru M pada w. Jika M henti di q_accept, U menerima; jika M henti di q_reject, U menolak; jika M melingkar tak hingga, U juga melingkar tak hingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M yang terima string genap dan w = '0011', U meniru M selama beberapa langkah dan henti di q_accept hingga ⟨M, 0011⟩ ∈ A_TM. Untuk M yang masuk loop tak hingga pada w = '1', U terus meniru tanpa batas hingga U bukan decider. Latihan: Mengapa kita tak bisa sekadar memasang penghitung batas langkah tetap pada U untuk menjadikannya decider?</p>
<h4>Batas Cakupan</h4>
<p>definisi A_TM dan statusnya sebagai anggota RE; pembuktian A_TM ∉ R dilakukan di Subbab 8.B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan konstruksi UTM Bab 3.B dan menyiapkan target utama bukti kontradiksi di Subbab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira A_TM tak punya recognizer sama sekali (padahal A_TM ∈ RE, yang tiada hanyalah decider untuk A_TM).</p>
</details>
<details>
<summary><h3>B. Bukti Ketakterputusan A_TM dengan Diagonalisasi (Mesin D)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan salah satu teorema paling terkenal dalam ilmu komputer: A_TM tak terputuskan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merekonstruksi bukti lengkap ketakterputusan A_TM melalui asumsi keberadaan decider H dan konstruksi mesin paradoks D.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Asumsi kontradiksi: misalkan H ialah decider untuk A_TM</li>
<li>Konstruksi mesin D yang terima input ⟨M⟩ dan panggil H(⟨M, ⟨M⟩⟩)</li>
<li>Pembalikan keluaran: D terima iff H menolak, dan D tolak iff H menerima</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa A_TM tak terputuskan: tiada TM yang dapat putuskan apakah sembarang TM M terima sembarang string w (Turing 1936; Sipser 2012 Ed. 3 Teorema 4.11; Hopcroft et al. 2007 Ed. 3 Teorema 9.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan H ialah decider untuk A_TM, yaitu H(⟨M, w⟩) terima jika M terima w dan tolak jika M tak terima w. Konstruksikan TM D dengan input ⟨M⟩ yang jalankan H pada ⟨M, ⟨M⟩⟩ dan membalik hasilnya. Saat D dijalankan pada ⟨D⟩: D terima ⟨D⟩ ⇔ H tolak ⟨D, ⟨D⟩⟩ ⇔ D tak terima ⟨D⟩, kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam tabel 2D dengan baris mesin M₁, M₂, …, D, … dan kolom pengodean ⟨M₁⟩, ⟨M₂⟩, …, ⟨D⟩, …, entri baris D pada kolom ⟨D⟩ dipaksa oleh konstruksi jadi kebalikan dari dirinya sendiri. Karena H diasumsikan selalu berhenti, D juga selalu berhenti, hingga kontradiksi tak bisa dihindari oleh non-terminasi. Latihan: Mengapa kontradiksi tak terjadi jika H diganti dengan TM Universal U (yang bukan decider)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas bukti diagonalisasi langsung untuk A_TM; bukti alternatif via Teorema Rekursi di Bab 14.C.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan metode diagonalisasi Bab 7.F pada A_TM (Subbab 8.A) dan jadi fondasi reduksi Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa syarat bahwa H haruslah decider (selalu berhenti); jika H boleh loop pada ⟨D, ⟨D⟩⟩, maka D juga akan loop dan kontradiksi menghilang.</p>
</details>
<details>
<summary><h3>C. Formulasi HALT_TM = {⟨M, w⟩ | M henti pada w}</h3></summary>
<p><strong>Catatan:</strong> Membedakan masalah penerimaan (A_TM) dengan masalah penghentian klasik (HALT_TM) dan buktikan ketakterputusannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan HALT_TM dan buktikan ketakterputusannya maupun melalui reduksi dari A_TM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi HALT_TM = {⟨M, w⟩ | M ialah TM yang henti (menerima atau menolak) pada w}</li>
<li>Perbedaan semantik: henti di q_reject masuk HALT_TM tetapi tak masuk A_TM</li>
<li>Bukti HALT_TM ∈ RE dengan jalankan simulasi UTM dan terima baik di q_accept maupun q_reject</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah penghentian HALT_TM = {⟨M, w⟩ | M henti pada w} ∈ RE namun undecidable (Turing 1936; Sipser 2012 Ed. 3 Teorema 5.1; Hopcroft et al. 2007 Ed. 3 §9.2.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan R ialah decider untuk HALT_TM. Untuk memutuskan A_TM pada ⟨M, w⟩, bangun decider S: (1) jalankan R pada ⟨M, w⟩; jika R tolak (berarti M loop pada w), S langsung menolak; (2) jika R terima (berarti M pasti henti pada w), jalankan simulasi M(w) sampai henti dan terima/tolak sesuai hasil M. Karena A_TM undecidable, R mustahil ada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan M henti di q_reject pada w = 'abc' dalam 10 langkah. Maka ⟨M, abc⟩ ∈ HALT_TM tetapi ⟨M, abc⟩ ∉ A_TM. Mesin S memanfaatkan informasi dari R untuk pastikan simulasi M(w) di langkah kedua aman dari risiko infinite loop. Latihan: Tunjukkan bahwa versi 'Blank-Tape Halting Problem' {⟨M⟩ | M henti pada pita kosong ε} juga undecidable.</p>
<h4>Batas Cakupan</h4>
<p>Membahas HALT_TM dengan bukti kontradiksi operasional; formalitas notasi reduksi pemetaan ≤_m disistematisasi di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari A_TM (Subbab 8.B) menuju konsep reduksi pemetaan di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira A_TM dan HALT_TM ialah bahasa persis, padahal pasangan ⟨M, w⟩ di mana M henti tolak termasuk HALT_TM tetapi bukan A_TM.</p>
</details>
<details>
<summary><h3>D. Bahasa Bukan co-RE: Bukti Ā_TM ∉ RE dan ¬HALT_TM ∉ RE</h3></summary>
<p><strong>Catatan:</strong> Menunjuk bahasa konkret pertama yang bahkan tak Turing-recognizable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan bahwa komplemen A_TM (Ā_TM) dan komplemen HALT_TM tak ∈ RE memakai Teorema Komplementasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerapan langsung Teorema 4.B: L ∈ RE ∧ L ∈ co-RE ⇔ L ∈ R</li>
<li>Bukti Ā_TM ∉ RE dari fakta A_TM ∈ RE dan A_TM ∉ R</li>
<li>Bukti serupa untuk ¬HALT_TM ∉ RE</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komplemen dari masalah penerimaan Ā_TM = {⟨M, w⟩ | M tak terima w} dan komplemen masalah penghentian ¬HALT_TM = {⟨M, w⟩ | M tak henti pada w} tak ∈ RE (bukan RE) (Sipser 2012 Ed. 3 Korolari 4.23; Hopcroft et al. 2007 Ed. 3 Teorema 9.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena A_TM ∈ RE (Subbab 8.A) dan A_TM ∉ R (Subbab 8.B), andaikan Ā_TM ∈ RE, maka menurut Teorema Komplementasi (Subbab 4.B), A_TM harus berada di R — kontradiksi. Dengan argumen identik, HALT_TM ∈ RE dan HALT_TM ∉ R menyiratkan ¬HALT_TM ∉ RE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kita bisa buat program penguji yang cetak daftar pasangan program-input yang berhasil henti (cukup jalankan dengan dovetailing), tetapi mustahil tulis program pencetak yang mendaftar semua pasangan program-input yang looping selamanya. Latihan: Mengapa himpunan semua string valid ⟨M, w⟩ di mana M tolak w tetap ∈ RE walau Ā_TM ∉ RE?</p>
<h4>Batas Cakupan</h4>
<p>pembuktian konkret kelas co-RE dan non-RE pertama; bahasa yang bukan RE maupun bukan co-RE (seperti EQ_TM) di Bab 10.C.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Teorema 4.B dengan hasil Bab 8.A–C dan menutup kesenjangan non-konstruktif dari Bab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Ā_TM hanya berisi kasus di mana M henti di q_reject, padahal Ā_TM juga memuat semua kasus di mana M melingkar tak hingga (dan string sintaks tak valid jika definisi komplemen penuh dipakai).</p>
</details>
<details>
<summary><h3>E. Dampak Teoretis: Batas Verifikasi Program Statis Sempurna</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan teorema A_TM dan HALT_TM dengan realitas rekayasa perangkat lunak dan ilmu komputer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan batas fundamental alat analisis statis, pendeteksi bug otomatis, dan pencegah infinite loop pada bahasa Turing-complete.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa mustahil membangun pendeteksi infinite loop otomatis yang 100% akurat dan lengkap</li>
<li>Konsekuensi pada bahasa pemrograman Turing-complete vs bahasa non-Turing-complete (total functional programming)</li>
<li>Strategi praktis menghindari undecidability: jawaban konservatif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketakterputusan HALT_TM dan A_TM menetapkan batas matematis mutlak bahwa tiada algoritma umum yang dapat memverifikasi terminasi atau kebenaran fungsional sembarang program dalam bahasa Turing-complete sempurna (Sipser 2012 Ed. 3 §4.2; Pierce 2002 / Rice 1953).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap alat analisis statis yang selalu henti pada sembarang kode sumber harus mengorbankan salah satu dari tiga hal: kelengkapan (completeness — melewatkan bug), ketepatan (soundness — beri peringatan palsu/false positive), atau henti hanya pada himpunan bahasa terbatas (misalnya tolak fitur rekursi tak berbatas).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kompilator Rust atau Java tak bisa putuskan apakah sembarang loop while(cond) selalu berhenti; alih-alih, kompilator terapkan aturan tipe atau analisis aliran kontrol konservatif (yang bisa tolak beberapa program aman) atau membatasi diri pada pemeriksaan sintaks. Latihan: Berikan satu contoh nyata pesan error kompilator yang muncul karena pendekatan konservatif terhadap masalah yang sebenarnya undecidable.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dampak konseptual HALT_TM; detail aplikasi pada abstract interpretation, model checking, dan ranking function dibahas mendalam di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dengan wawasan rekayasa sebelum memasuki alat bukti reduksi formal di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan ekstrem bahwa analisis statis program sama sekali tak berguna, padahal yang mustahil hanyalah analisis yang 100% sempurna untuk semua input tanpa false positive atau false negative.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Reduksi Pemetaan (Mapping Reducibility, ≤_m)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan metode reduksi pemetaan sebagai alat utama untuk mentransfer ketakterputusan dari satu masalah ke masalah lainnya.</p>
<details>
<summary><h3>A. Definisi Fungsi Komputabel</h3></summary>
<p><strong>Catatan:</strong> Memformalkan konsep TM sebagai penghitung fungsi string-ke-string f: Σ* → Σ*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan fungsi komputabel total oleh TM dan beri contoh fungsi transformasi pengodean mesin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model TM transduser: input w di pita awal, output f(w) tersisa di pita saat berhenti</li>
<li>Definisi fungsi komputabel total f: Σ* → Σ* (selalu henti pada setiap w ∈ Σ*)</li>
<li>Fungsi komputabel parsial vs fungsi komputabel total</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu fungsi f: Σ* → Σ* disebut fungsi komputabel jika ada TM M yang pada setiap input w ∈ Σ* selalu henti dengan hanya f(w) tertulis pada pitanya (Sipser 2012 Ed. 3 Definisi 5.17; Hopcroft et al. 2007 Ed. 3 §9.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Notasi f(w) terdefinisi untuk seluruh w ∈ Σ* mensyaratkan M tak boleh pernah loop; saat M masuk ke keadaan henti, isi pita dari sel paling kiri hingga simbol non-kosong terakhir harus persis dengan f(w).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Fungsi f(⟨M, w⟩) = ⟨M'⟩ yang ubah deskripsi mesin M jadi mesin baru M' (yang abaikan input x dan jalankan M pada w) ialah fungsi komputabel total karena M' hanya dirakit sintaktis tanpa pernah jalankan M(w). Latihan: Tunjukkan bahwa fungsi aritmetika f(x, y) = x + y dalam biner ialah fungsi komputabel.</p>
<h4>Batas Cakupan</h4>
<p>fungsi komputabel total untuk reduksi pemetaan; fungsi komputabel berbatas waktu polinomial (≤_p) di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen pembentuk definisi reduksi pemetaan di Subbab 9.B dan berhubungan erat dengan Teorema s-m-n Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira fungsi transformasi reduksi f boleh tak henti pada tertentu, padahal definisi reduksi pemetaan mewajibkan f selalu henti (total).</p>
</details>
<details>
<summary><h3>B. Definisi Formal Reduksi Pemetaan (A ≤_m B) dan Sifat Transitif</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan relasi ketereduksian pemetaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan definisi formal A ≤_m B, memverifikasi syarat 'jika dan hanya jika' (iff), dan buktikan sifat transitivitasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi: A ≤_m B jika ada fungsi komputabel f: Σ* → Σ* dengan ∀w ∈ Σ*, w ∈ A ⇔ f(w) ∈ B</li>
<li>Makna arah panah ≤_m: A tak lebih sulit untuk diputuskan/dikenali daripada B</li>
<li>Simetri komplemen: A ≤_m B ⇔ Ā ≤_m B̄</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa A dapat direduksi pemetaan ke bahasa B (ditulis A ≤_m B, disebut juga many-one reducible) jika ada fungsi komputabel f: Σ* → Σ* hingga tiap w ∈ Σ* berlaku w ∈ A ⇔ f(w) ∈ B (Sipser 2012 Ed. 3 Definisi 5.20; Post 1944; Rogers 1967 Ch. 7).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat ekuivalensi dua arah w ∈ A ⇔ f(w) ∈ B menuntut dua hal sekaligus: (1) w ∈ A ⇒ f(w) ∈ B, dan (2) w ∉ A ⇒ f(w) ∉ B. Selain itu bila A ≤_m B melalui f, fungsi f sama otomatis buktikan Ā ≤_m B̄.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan f memetakan ⟨M, w⟩ jadi ⟨M', w⟩ di mana M' terima w iff M henti pada w (dengan menukar penolakan jadi penerimaan). Maka A_TM ≤_m HALT_TM (bukan sebaliknya langsung tanpa cek, meski keduanya saling tereduksi). Latihan: Buktikan bahwa jika A ≤_m B dan B ≤_m C melalui f dan g, maka komposisi g ∘ f buktikan A ≤_m C.</p>
<h4>Batas Cakupan</h4>
<p>definisi reduksi pemetaan umum (tanpa batas waktu/ruang); reduksi waktu polinomial (≤_P) dan ruang logaritmik di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan fungsi komputabel Subbab 9.A dan melandasi teorema decidability di Subbab 9.C.</p>
<h4>Kesalahan umum</h4>
<p>Membalik arah panah reduksi (tulis B ≤_m A saat ingin buktikan B undecidable dari A) atau lupa buktikan arah kontrapositif (w ∉ A ⇒ f(w) ∉ B).</p>
</details>
<details>
<summary><h3>C. Teorema Dasar Reduksi Pemetaan untuk Decidability dan Recognizability</h3></summary>
<p><strong>Catatan:</strong> Membuktikan empat implikasi kunci dari relasi A ≤_m B untuk kelas R dan RE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan dan buktikan teorema transfer decidability serta recognizability melalui reduksi pemetaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema 1 (Transfer positif R): jika A ≤_m B dan B decidable, maka A decidable</li>
<li>Teorema 2 (Transfer negatif R): jika A ≤_m B dan A undecidable, maka B undecidable</li>
<li>Teorema 3 (Transfer positif RE): jika A ≤_m B dan B ∈ RE, maka A ∈ RE</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika A ≤_m B melalui fungsi komputabel f, maka: (1) B ∈ R ⇒ A ∈ R (kontrapositif: A ∉ R ⇒ B ∉ R), dan (2) B ∈ RE ⇒ A ∈ RE (kontrapositif: A ∉ RE ⇒ B ∉ RE) (Sipser 2012 Ed. 3 Teorema 5.22–5.23 &amp; Korolari 5.29).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti (1) dan (3): Diberikan mesin pemutus (atau pengenal) M_B untuk B, bangun mesin M_A pada w dengan menghitung y = f(w) (selalu henti karena f komputabel total) lalu jalankan M_B(y). Karena w ∈ A ⇔ f(w) ∈ B, M_A memutuskan (atau mengenali) A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk buktikan bahasa baru B tak termasuk RE maupun co-RE, cukup tunjukkan Ā_TM ≤_m B (membuktikan B ∉ RE) dan Ā_TM ≤_m B̄ atau A_TM ≤_m B̄ (membuktikan B ∉ co-RE). Latihan: Jika A ≤_m B dan A ∈ RE namun A ∉ R, apakah B bisa berada di R? Jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>empat teorema transfer ≤_m untuk R dan RE; perbedaan dengan reduksi Turing ≤_T (yang tak menjaga RE) di Bab 15.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin inferensi utama bagi seluruh Bab 10, Bab 12, dan Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengira A ≤_m B dan B ∈ RE berarti B harus mempunyai decider; atau bingung antara arah buktikan A ∈ R vs buktikan B ∉ R.</p>
</details>
<details>
<summary><h3>D. Reduksi dari A_TM ke HALT_TM (Bukti Alternatif Tanpa Diagonalisasi Langsung)</h3></summary>
<p><strong>Catatan:</strong> Mendemonstrasikan penerapan formal ≤_m pada bukti klasik ketakterputusan HALT_TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan fungsi komputabel f eksplisit yang buktikan A_TM ≤_m HALT_TM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelemahan mesin M langsung pada ⟨M, w⟩: M bisa henti di q_reject hingga ⟨M, w⟩ ∈ HALT_TM meski ∉ A_TM</li>
<li>Desain modifikasi mesin M': ubah penolakan eksplisit (q_reject) jadi infinite loop</li>
<li>Verifikasi dua arah: ⟨M, w⟩ ∈ A_TM ⇔ ⟨M', w⟩ ∈ HALT_TM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketakterputusan HALT_TM bisa dibuktikan melalui reduksi pemetaan A_TM ≤_m HALT_TM (Sipser 2012 Ed. 3 Contoh 5.24; Hopcroft et al. 2007 Ed. 3 §9.2.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Definisikan fungsi komputabel f yang memetakan input s ke ⟨M', w⟩ jika s = ⟨M, w⟩ valid, dan ke string tetap ∉ HALT_TM jika s tak valid. Di sini M' identik dengan M kecuali setiap transisi yang masuk ke q_reject dialihkan ke keadaan loop baru q_loop yang bergerak ke kanan selamanya tanpa pernah berhenti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika M terima w, M' juga terima w hingga henti (⟨M', w⟩ ∈ HALT_TM). Jika M tak terima w (baik tolak atau loop), M' pasti masuk loop dan tak henti (⟨M', w⟩ ∉ HALT_TM). Karena A_TM ≤_m HALT_TM dan A_TM undecidable, HALT_TM pasti undecidable. Latihan: Tunjukkan pula bagaimana mereduksi balik HALT_TM ≤_m A_TM.</p>
<h4>Batas Cakupan</h4>
<p>Contoh perdana konstruksi fungsi f eksplisit untuk ≤_m; pola umum konstruksi lainnya di Subbab 9.E.</p>
<h4>Keterkaitan</h4>
<p>Memformalkan ulang bukti Bab 8.C ke dalam kerangka resmi ≤_m dari Subbab 9.B–C.</p>
<h4>Kesalahan umum</h4>
<p>Memetakan ⟨M, w⟩ langsung ke ⟨M, w⟩ tanpa ubah perilaku q_reject jadi loop, hingga arah (w ∉ A ⇒ f(w) ∉ B) gagal.</p>
</details>
<details>
<summary><h3>E. Pola Konstruksi Reduksi: Memilih Bahasa Sumber dan Merancang Mesin Bantu</h3></summary>
<p><strong>Catatan:</strong> Menyusun metodologi sistematis untuk merancang reduksi pemetaan pada masalah baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu pilih bahasa sumber yang tepat (A_TM atau Ā_TM) dan merancang mesin bantu M_w berparameter untuk buktikan ketakterputusan dan non-recognizability.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga langkah baku: (1) pilih sumber A, (2) susun f(⟨M, w⟩) = ⟨M_w⟩, (3) buktikan kedua arah ekuivalensi</li>
<li>Pola mesin bantu M_w: abaikan input x atau memfilter x (misalnya |x| atau format tertentu)</li>
<li>Strategi pilih A_TM vs Ā_TM saat target masalah meminta sifat 'kosong/tak ada' atau 'universal/semua'</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstruksi reduksi pemetaan A_TM ≤_m B umumnya bekerja dengan merancang fungsi komputabel f yang memetakan ⟨M, w⟩ ke deskripsi mesin bantu ⟨M_w⟩, di mana M_w menyisipkan simulasi M(w) di dalam perilakunya (Sipser 2012 Ed. 3 §5.1 &amp; §5.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Templat baku mesin M_w pada x: (a) periksa syarat struktural x jika ada, (b) jalankan simulasi M(w) tanpa jalankan M(w) saat konstruksi f, (c) jika M terima w, terima x (atau sesuaikan agar L(M_w) memenuhi/melanggar properti B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika B uji apakah L(X) = ∅ (sifat kosong), saat M terima w maka L(M_w) = Σ* (tak kosong), dan saat M tak terima w maka L(M_w) = ∅. Ini berarti ⟨M, w⟩ ∈ A_TM ⇔ ⟨M_w⟩ ∈ B̄, atau setara dengan Ā_TM ≤_m B (yang sekaligus buktikan B ∉ RE!). Latihan: Rancang templat M_w jika properti target B ialah {⟨X⟩ | '01' ∈ L(X)}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas metodologi desain reduksi untuk teori komputabilitas; pola reduksi NP-complete (seperti gadget graf/3SAT) di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menjadi buku pegangan langsung sebelum mengeksekusi enam bukti besar di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan M(w) di dalam fungsi transformasi f itu sendiri alih-alih menanamkan instruksi simulasi M(w) ke dalam kode M_w (mengakibatkan f tak lagi komputabel total).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Masalah Tak Terputuskan Klasik pada TM</h2></summary>
<p><strong>Catatan:</strong> Bab ini buktikan ketakterputusan dan status keanggotaan kelas RE/co-RE bagi sejumlah masalah keputusan klasik pada TM dan Linear Bounded Automata (LBA).</p>
<details>
<summary><h3>A. Masalah Kekosongan TM (E_TM) dan Ketakterputusannya via Reduksi A_TM ≤_m ¬E_TM</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa pengujian kekosongan bahasa TM tak terputuskan dan bahkan bukan RE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan E_TM, susun mesin bantu M₁ untuk mereduksi A_TM ke ¬E_TM (dan Ā_TM ke E_TM), serta simpulkan E_TM ∉ RE.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi E_TM = {⟨M⟩ | M ialah TM dengan L(M) = ∅}</li>
<li>Konstruksi mesin bantu M₁ dari ⟨M, w⟩: M₁(x) tolak jika x ≠ w, dan jalankan M(w) jika x = w</li>
<li>Ekuivalensi: ⟨M, w⟩ ∈ A_TM ⇔ L(M₁) = {w} ≠ ∅ ⇔ ⟨M₁⟩ ∉ E_TM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah kekosongan TM E_TM = {⟨M⟩ | M ialah TM dan L(M) = ∅} tak terputuskan dan bahkan bukan Turing-recognizable (E_TM ∉ RE, E_TM ∈ co-RE) (Sipser 2012 Ed. 3 Teorema 5.2 &amp; 5.28; Hopcroft et al. 2007 Ed. 3 §9.3.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Diberikan ⟨M, w⟩, bangun fungsi komputabel f(⟨M, w⟩) = ⟨M₁⟩ di mana M₁ pada x cek apakah x = w; jika x ≠ w maka M₁ menolak, dan jika x = w maka M₁ meniru M(w) dan terima iff M terima w. Jadi L(M₁) = {w} jika M terima w, dan L(M₁) = ∅ jika tidak; jadi Ā_TM ≤_m E_TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Andaikan ada decider R untuk E_TM, maka untuk uji apakah M terima w, kita tak jalankan M(w), tapi susun kode M₁ (yang hanya terima w bila M terima w) lalu bertanya ke R apakah L(M₁) kosong. Karena R selalu menjawab ya/tidak, kita bisa memutuskan A_TM—kontradiksi. Latihan: Tunjukkan cara mengenali ¬E_TM = {⟨M⟩ | L(M) ≠ ∅} memakai dovetailing.</p>
<h4>Batas Cakupan</h4>
<p>E_TM melalui reduksi pemetaan; generalisasi ke semua sifat semantik non-trivial di Bab 11 (Teorema Rice).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan pola mesin bantu Bab 9.E dan jadi batu loncatan untuk REGULAR_TM dan EQ_TM di Subbab 10.B–C.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mereduksi A_TM ≤_m E_TM (padahal M terima w buat L(M₁) TIDAK kosong, hingga reduksinya ke komplemen ¬E_TM atau dari Ā_TM ke E_TM).</p>
</details>
<details>
<summary><h3>B. Masalah Regularitas TM (REGULAR_TM) dan Reduksi Penjaga Sifat Bahasa</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ketakterputusan sifat struktural bahasa yang diterima oleh TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan REGULAR_TM dan merancang mesin bantu M₂ yang bahasanya berpindah antara bahasa reguler (Σ*) dan bahasa non-reguler ({0ⁿ1ⁿ}).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi REGULAR_TM = {⟨M⟩ | M ialah TM dan L(M) ialah bahasa reguler}</li>
<li>Konstruksi mesin bantu M₂(x): terima jika x ∈ {0ⁿ1ⁿ}; jika tidak, jalankan M(w) dan terima bila M menerima</li>
<li>Analisis dua kasus L(M₂): Σ* (reguler) jika M terima w vs {0ⁿ1ⁿ} (non-reguler) jika tidak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah apakah bahasa TM reguler REGULAR_TM = {⟨M⟩ | M ialah TM dan L(M) reguler} tak terputuskan (Sipser 2012 Ed. 3 Teorema 5.3; Hopcroft et al. 2007 Ed. 3 §9.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari ⟨M, w⟩, susun M₂ yang pada x: (1) terima langsung jika x berbentuk 0ⁿ1ⁿ (untuk n ≥ 0); (2) jika bukan, jalankan M(w) dan terima bila M terima w. Jika M terima w, L(M₂) = Σ* (reguler); jika M tak terima w, L(M₂) = {0ⁿ1ⁿ} (non-reguler). Ini beri A_TM ≤_m REGULAR_TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M₂ di atas, untuk w di mana M(w) loop, string '0011' tetap diterima di langkah (1) tanpa pernah jalankan M(w), sedang string '10' memicu M(w) yang loop hingga ditolak/tak diterima; jadi L(M₂) persis {0ⁿ1ⁿ}. Latihan: Modifikasi konstruksi M₂ agar buktikan bahwa CFL_TM = {⟨M⟩ | L(M) ialah bebas konteks} juga undecidable.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ketakterputusan REGULAR_TM dengan konstruksi eksplisit sebelum Teorema Rice (Bab 11) menggeneralisasikannya.</p>
<h4>Keterkaitan</h4>
<p>Mengikuti Subbab 10.A dan beri intuisi teknik 'penjaga gerbang bahasa'.</p>
<h4>Kesalahan umum</h4>
<p>Membuat M₂ jalankan M(w) lebih dulu sebelum cek x ∈ {0ⁿ1ⁿ}, yang picu L(M₂) = ∅ (tetap reguler!) saat M tak terima w.</p>
</details>
<details>
<summary><h3>C. Masalah Ekuivalensi TM (EQ_TM) dan Statusnya di Luar RE ∪ co-RE</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa pengujian kesetaraan dua TM bahkan lebih sulit daripada A_TM: bukan RE dan bukan co-RE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan EQ_TM ∉ RE dan EQ_TM ∉ co-RE melalui dua reduksi terpisah dari A_TM dan Ā_TM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi EQ_TM = {⟨M₁, M₂⟩ | M₁, M₂ ialah TM dengan L(M₁) = L(M₂)}</li>
<li>Reduksi pertama: A_TM ≤_m ¬EQ_TM dan Ā_TM ≤_m EQ_TM (membandingkan M₁ dari E_TM dengan mesin kosong M_∅)</li>
<li>Reduksi kedua: A_TM ≤_m EQ_TM (membandingkan mesin M_w yang terima Σ* iff M(w) terima dengan mesin M_Σ*)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah ekuivalensi dua TM EQ_TM = {⟨M₁, M₂⟩ | L(M₁) = L(M₂)} tak terputuskan dan berada di luar RE ∪ co-RE (Sipser 2012 Ed. 3 Teorema 5.4 &amp; 5.30; Hopcroft et al. 2007 Ed. 3 §9.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama, karena L(M) = ∅ ⇔ L(M) = L(M_∅) untuk mesin penolak konstan M_∅, maka E_TM ≤_m EQ_TM; karena E_TM ∉ RE (Subbab 10.A), maka EQ_TM ∉ RE. Kedua, bangun f(⟨M, w⟩) = ⟨M_w, M_Σ*⟩ di mana M_w(x) abaikan x dan terima iff M terima w, sedang M_Σ* selalu menerima; maka ⟨M, w⟩ ∈ A_TM ⇔ L(M_w) = Σ* = L(M_Σ*), hingga A_TM ≤_m EQ_TM (membuktikan ¬EQ_TM ∉ RE, yakni EQ_TM ∉ co-RE).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tidak hanya mustahil putuskan apakah dua program Python selalu beri output himpunan sama, bahkan tiada prosedur yang bisa mengenumerasi semua pasangan program yang setara, maupun yang bisa mengenumerasi semua pasangan program yang berbeda. Latihan: Tunjukkan bahwa bahasa ALL_TM = {⟨M⟩ | L(M) = Σ*} juga berada di luar RE ∪ co-RE.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan status non-RE dan non-co-RE dari EQ_TM; perbandingan dengan hierarki aritmetika Π₂⁰ di Bab 15.D.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan hasil E_TM (Subbab 10.A) dan teorema transfer RE/co-RE dari Bab 9.C.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah buktikan E_TM ≤_m EQ_TM lalu keliru mengira itu sudah buktikan EQ_TM ∉ co-RE (padahal itu baru buktikan EQ_TM ∉ RE).</p>
</details>
<details>
<summary><h3>D. Masalah Keanggotaan Pita Kosong (EMPTY_TAPE_TM) dan Pita Terbatas</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ketakterputusan masalah apakah TM terima string kosong ε, serta masalah apakah TM pernah tulis atau bergerak melampaui batas sel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan ketakterputusan masalah penerimaan pita kosong dan masalah penulisan simbol non-kosong pada TM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi EMPTY_TAPE_TM = {⟨M⟩ | M terima ε (pita awal kosong)}</li>
<li>Reduksi A_TM ≤_m EMPTY_TAPE_TM dengan menanamkan w ke dalam mesin pengisi pita</li>
<li>Masalah batasan ruang/gerak: apakah kepala TM pernah keluar dari sel input atau tulis simbol tertentu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah apakah TM terima pita kosong ε, EMPTY_TAPE_TM = {⟨M⟩ | ε ∈ L(M)}, dan masalah apakah TM pernah memasuki keadaan tertentu q_target (STATE_ENTRY_TM) keduanya undecidable (Hopcroft et al. 2007 Ed. 3 Teorema 9.5–9.6; Sipser 2012 Ed. 3 Latihan 5.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk A_TM ≤_m EMPTY_TAPE_TM, petakan ⟨M, w⟩ ke ⟨M_w⟩ di mana M_w menghapus masukannya (atau abaikan pita kosong), tulis w ke pita, mengembalikan kepala ke awal, lalu jalankan M. Maka M_w terima ε iff M terima w.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk uji apakah TM pernah mencapai keadaan q_target pada w, ubah semua transisi yang masuk ke q_accept jadi transisi ke q_target baru, dan hilangkan cara lain menuju q_target; maka ⟨M, w⟩ ∈ A_TM ⇔ M' mencapai q_target pada w. Latihan: Buktikan bahwa masalah apakah TM tulis simbol '1' setidaknya sekali pada pita kosong tak terputuskan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas varian masalah dasar perilaku internal TM (pita kosong, kunjungan keadaan, penulisan simbol).</p>
<h4>Keterkaitan</h4>
<p>Memperluas variasi reduksi dari Bab 9.E dan menyiapkan transisi ke model pita terbatas (LBA) di Subbab 10.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena input w tiada (pita kosong ε), maka perilaku TM jadi lebih sederhana dan dapat diputuskan.</p>
</details>
<details>
<summary><h3>E. Ketakterputusan pada Linear Bounded Automata (LBA): A_LBA vs. E_LBA</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tajam batasan ruang linier LBA: masalah keanggotaan decidable tetapi kekosongan undecidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan LBA serta buktikan bahwa A_LBA ∈ R sedang E_LBA ∉ R.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi Linear Bounded Automaton (LBA): NTM dengan pita dibatasi hanya sepanjang input n (diapit penanda [ dan ])</li>
<li>Hitung jumlah total konfigurasi unik LBA pada panjang n: |Q| · n · |Γ|ⁿ</li>
<li>Bukti A_LBA ∈ R: simulasi dengan penghitung batas konfigurasi untuk mendeteksi pengulangan (loop)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Linear Bounded Automaton (LBA) ialah TM (umumnya nondeterministik) yang kepala pita baca-tulisnya tak diperbolehkan keluar dari segmen pita yang ditempati string input awal. Masalah penerimaan A_LBA decidable, sedang masalah kekosongan E_LBA tak terputuskan (Myhill 1960; Kuroda 1964; Sipser 2012 Ed. 3 Teorema 5.9–5.10).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk LBA M dengan |Q| keadaan, alfabet pita |Γ|, dan input w sepanjang n, hanya ada tepat q·n·gⁿ konfigurasi mungkin (dengan q = |Q|, g = |Γ|). Jika M berjalan lebih dari q·n·gⁿ langkah tanpa menerima, berdasar Prinsip Sarang Merpati pasti ada konfigurasi yang berulang hingga cabang itu masuk loop dan dapat dihentikan/ditolak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan LBA deterministik punya 2 keadaan, 3 simbol pita, dan panjang input n = 4. Jumlah konfigurasi maksimum ialah 2 × 4 × 3⁴ = 648. Jika setelah 648 langkah mesin belum masuk ke q_accept atau q_reject, mesin pasti mengulang konfigurasi dan berada dalam loop. Latihan: Hitung batas langkah LBA deterministik untuk |Q| = 4, |Γ| = 2, dan n = 5.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan A_LBA decidable dan mengenalkan kontras dengan E_LBA; bukti lengkap E_LBA undecidable memakai sejarah komputasi di Bab 13.B, sedang LBA Problem (deterministik vs nondeterministik / DSPACE(n) vs NSPACE(n)) di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kelas CSL dari Hierarki Chomsky (Bab 4.F) ke batas decidability dan mengantarkan teknik sejarah komputasi di Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengira A_LBA undecidable seperti A_TM, atau lupa hitung posisi kepala (faktor pengali n) saat menghitung jumlah konfigurasi total LBA.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Teorema Rice dan Sifat Semantik Non-Trivial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan Teorema Rice (1953), hasil paling ampuh untuk langsung buktikan ketakterputusan setiap sifat non-trivial dari bahasa yang dikenali TM.</p>
<details>
<summary><h3>A. Sifat Sintaksis vs. Sifat Semantik Bahasa TM</h3></summary>
<p><strong>Catatan:</strong> Membedakan sifat representasi kode mesin dengan sifat bahasa yang dikenali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu tentukan apakah properti P atas ⟨M⟩ ialah sifat bahasa (semantik) yang invarian terhadap ekuivalensi mesin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi sifat ekstensional/semantik P: jika L(M₁) = L(M₂), maka ⟨M₁⟩ ∈ P ⇔ ⟨M₂⟩ ∈ P</li>
<li>Definisi sifat non-trivial: ada TM yang memenuhi P dan ada TM yang tak memenuhi P (P ≠ ∅ dan P ≠ semua ⟨M⟩)</li>
<li>Contoh sifat sintaksis: 'M punya tepat 5 keadaan', 'M tulis 0 pada langkah pertama'</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu himpunan deskripsi TM P disebut sifat bahasa (sifat semantik atau ekstensional) jika keanggotaan ⟨M⟩ di P hanya bergantung pada L(M): tiap M₁, M₂ dengan L(M₁) = L(M₂), berlaku ⟨M₁⟩ ∈ P ⇔ ⟨M₂⟩ ∈ P. Sifat P disebut non-trivial jika P tak kosong dan tak memuat seluruh ⟨M⟩ (Rice 1953, Trans. AMS 74(2):358–366; Sipser 2012 Ed. 3 Soal 5.28).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sifat P memenuhi syarat Teorema Rice jika dua kondisi terpenuhi sekaligus: (1) P ekstensional: L(M₁) = L(M₂) ⇒ (⟨M₁⟩ ∈ P ⇔ ⟨M₂⟩ ∈ P), dan (2) P non-trivial: ∃M_ya ∈ P dan ∃M_tak ∉ P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Properti P₁ = {⟨M⟩ | L(M) ialah CFL} semantik dan non-trivial (ada TM dengan L = ∅ ∈ CFL, dan ada TM dengan L = {aⁿbⁿcⁿ} ∉ CFL). Sebaliknya P₂ = {⟨M⟩ | M punya ≤ 10 keadaan} BUKAN sifat semantik karena dua TM dengan 5 keadaan dan 20 keadaan bisa terima bahasa ∅ yang sama. Latihan: Uji apakah P₃ = {⟨M⟩ | M henti dalam ≤ 50 langkah pada ε} ialah sifat semantik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kriteria syarat Teorema Rice; bukti formal teorema di Subbab 11.B.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi pola sifat bahasa dari Bab 10.A–B dan menyiapkan premis Teorema Rice di Subbab 11.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sifat seperti 'M pernah masuk ke keadaan q₃ pada ε' sebagai sifat bahasa L(M), padahal itu sifat implementasi internal.</p>
</details>
<details>
<summary><h3>B. Pernyataan dan Bukti Lengkap Teorema Rice (1953)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap sifat non-trivial dari bahasa yang dikenali TM tak terputuskan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan Teorema Rice dan menuliskan bukti lengkapnya melalui reduksi dari A_TM dengan memisahkan kasus bahasa kosong M_∅.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan Teorema Rice: setiap sifat semantik non-trivial P atas bahasa RE tak terputuskan</li>
<li>Pembagian dua kasus berdasar keanggotaan mesin bahasa kosong ⟨M_∅⟩ ∈ P atau ∉ P</li>
<li>Kasus utama (⟨M_∅⟩ ∉ P): pilih M₁ dengan ⟨M₁⟩ ∈ P dan bangun mesin bantu M_w(x) = 'jalankan M(w); jika terima, jalankan M₁(x)'</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rice (Rice 1953, Theorem 1; Hopcroft et al. 2007 Ed. 3 Teorema 9.11; Sipser 2012 Ed. 3 Soal 5.28): Setiap sifat non-trivial dari himpunan bahasa Turing-recognizable ialah tak terputuskan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti (reduksi A_TM ≤_m P atau ¬P): Tanpa mengurangi keumuman, asumsikan ⟨M_∅⟩ ∉ P (jika ⟨M_∅⟩ ∈ P, terapkan pada komplemen P̄ yang pasti tak memuat ⟨M_∅⟩ dan punya decidability sama). Karena P non-trivial, pilih TM T dengan ⟨T⟩ ∈ P. Untuk ⟨M, w⟩, konstruksikan TM M_w yang pada x: (1) jalankan M(w); (2) jika M terima w, jalankan T(x) dan terima iff T terima x. Jika M terima w, L(M_w) = L(T) ⇒ ⟨M_w⟩ ∈ P; jika M tak terima w, L(M_w) = ∅ = L(M_∅) ⇒ ⟨M_w⟩ ∉ P. Jadi A_TM ≤_m P (atau A_TM ≤_m P̄).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Andaikan P = {⟨M⟩ | 'hello' ∈ L(M)}. Jelas ⟨M_∅⟩ ∉ P. Pilih T yang terima semua string (hingga 'hello' ∈ L(T)). Mesin bantu M_w cek apakah M terima w terlebih dahulu; jika ya, M_w meniru T hingga 'hello' ∈ L(M_w); jika tidak, L(M_w) = ∅ hingga 'hello' ∉ L(M_w). Latihan: Mengapa pada kasus ⟨M_∅⟩ ∈ P, reduksi langsung ke P beri A_TM ≤_m P̄?</p>
<h4>Batas Cakupan</h4>
<p>bukti Teorema Rice untuk decidability (kelas R); versi penguatan untuk recognizability (RE) di Subbab 11.E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan syarat Subbab 11.A dan pola reduksi Bab 9.E.</p>
<h4>Kesalahan umum</h4>
<p>Lupa cek kasus apakah ⟨M_∅⟩ termasuk di dalam P atau tidak, hingga arah keanggotaan reduksi terbalik.</p>
</details>
<details>
<summary><h3>C. Penerapan Teorema Rice untuk Menguji Berbagai Masalah Bahasa TM</h3></summary>
<p><strong>Catatan:</strong> Melatih penggunaan Teorema Rice sebagai alat bukti cepat dan ringkas untuk masalah-masalah undecidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan protokol verifikasi 3-langkah Teorema Rice untuk buktikan ketakterputusan berbagai properti bahasa TM dalam hitungan menit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Protokol 3-langkah: (1) definisikan P sebagai himpunan ⟨M⟩, (2) buktikan P ekstensional, (3) tunjukkan dua contoh TM M_ya ∈ P dan M_tak ∉ P</li>
<li>Aplikasi pada E_TM, REGULAR_TM, CFL_TM, ALL_TM, FINITE_TM, dan '101 ∈ L(M)'</li>
<li>Aplikasi pada sifat relasional atau gabungan: 'L(M) ∩ {0,1} = ∅' atau 'L(M) = L(M)^R'</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk buktikan himpunan P ⊆ {⟨M⟩} undecidable via Teorema Rice, cukup memverifikasi sifat ekstensionalitas dan non-trivialitas melalui dua contoh konkret M_ya ∈ P dan M_tak ∉ P (Hopcroft et al. 2007 Ed. 3 §9.3.2; Sipser 2012 Ed. 3 §5.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk masalah dua argumen seperti EQ_TM = {⟨M₁, M₂⟩ | L(M₁) = L(M₂)}, fiksasikan M₂ = M_L untuk bahasa tetap L ∈ RE (misalnya M_∅), lalu terapkan Teorema Rice pada masalah satu-argumen P_L = {⟨M₁⟩ | L(M₁) = L}; karena P_L ≤_m EQ_TM, ketakterputusan P_L langsung menyiratkan ketakterputusan EQ_TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Buktikan P = {⟨M⟩ | L(M) berisi paling sedikit 2 string} undecidable. (1) P hanya bergantung pada L(M): jika L(M₁) = L(M₂), maka |L(M₁)| ≥ 2 ⇔ |L(M₂)| ≥ 2. (2) Non-trivial: M_∅ terima 0 string (∉ P), sedang M_Σ* terima ∞ string (∈ P). Berdasarkan Teorema Rice, P undecidable. Latihan: Gunakan Teorema Rice untuk buktikan bahwa {⟨M⟩ | L(M) ialah bahasa decidable} juga undecidable.</p>
<h4>Batas Cakupan</h4>
<p>Membahas aplikasi langsung Teorema Rice pada masalah undecidable; tak tentukan posisi di RE vs co-RE (yang perlu Rice-Shapiro atau reduksi langsung).</p>
<h4>Keterkaitan</h4>
<p>Menghemat banyak tenaga bukti untuk masalah seperti Bab 10.A–B dan jadi latihan standar teori komputabilitas.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Teorema Rice pada masalah yang menanyakan apakah M memutuskan bahasa dengan 'selalu berhenti' (misalnya 'M ialah decider') — hati-hati! 'M ialah decider' ialah sifat mesin, bukan sifat L(M) semata, meski tetap undecidable lewat reduksi langsung.</p>
</details>
<details>
<summary><h3>D. Jebakan Umum Teorema Rice: Sifat Struktural (Jumlah Keadaan/Langkah)</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi batas tegas berlakunya Teorema Rice agar tak diterapkan pada sifat yang sebenarnya decidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan sifat struktural/sintaksis yang bisa diputuskan dari sifat semantik, termasuk kasus jebakan seperti 'M ialah decider'.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat sintaksis murni yang decidable: '|Q| ≤ 10', 'M punya transisi ke q_accept', 'M bergerak ke kiri pada langkah 1'</li>
<li>Sifat berbatas langkah pada input tetap: 'M terima ε dalam ≤ 100 langkah' (decidable!)</li>
<li>Jebakan 'M ialah decider' (TOTAL_TM): bukan sifat L(M) karena M₁ dan M₂ (kadang loop pada penolakan) bisa punya L(M₁) = L(M₂)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rice HANYA berlaku untuk sifat bahasa L(M), bukan sifat representasi kode atau perilaku operasional mesin M (Hopcroft et al. 2007 Ed. 3 §9.3.2; Sipser 2012 Ed. 3 §5.1). Jika dua TM M₁ dan M₂ punya L(M₁) = L(M₂) tetapi berbeda keanggotaan di P, Teorema Rice tak dapat diterapkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh uji cepat: ambil TM M₁ yang langsung terima '0' dan langsung tolak selainnya; ambil M₂ yang terima '0' dan masuk infinite loop selainnya. Keduanya punya L(M₁) = L(M₂) = {'0'}. Setiap sifat P yang membedakan M₁ dan M₂ (seperti 'M selalu berhenti') BUKAN sifat L(M).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Properti 'M mencapai keadaan q₅ saat dijalankan pada string kosong ε' BUKAN sifat bahasa L(M), karena kita bisa menambah keadaan tak terpakai atau ubah label keadaan tanpa ubah L(M). Dan untuk 'M terima ε dalam ≤ 50 langkah', cukup simulasikan M(ε) maksimal 50 langkah—sifat ini decidable! Latihan: Dari daftar berikut, tentukan mana yang decidable, mana yang undecidable tapi bukan syarat Rice, dan mana yang lolos Teorema Rice: (a) 'M punya alfabet pita ukuran 4', (b) 'M henti pada semua input', (c) 'L(M) = {0}'.</p>
<h4>Batas Cakupan</h4>
<p>pencegahan kekeliruan logika dalam pemakaian Teorema Rice; bukti undecidable untuk 'M selalu berhenti' memakai reduksi HALT_TM.</p>
<h4>Keterkaitan</h4>
<p>Menjaga ketepatan logis sebelum mempelajari Teorema Rice-Shapiro di Subbab 11.E.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Teorema Rice membuta pada setiap himpunan ⟨M⟩ yang terlihat sulit tanpa mengecek syarat ekstensionalitas L(M₁) = L(M₂).</p>
</details>
<details>
<summary><h3>E. Teorema Rice-Shapiro untuk Sifat Semantik Turing-Recognizable</h3></summary>
<p><strong>Catatan:</strong> Memperluas Teorema Rice dari decidability (R) ke recognizability (RE) untuk sifat semantik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan Teorema Rice-Shapiro dan menggunakannya untuk tentukan apakah sifat bahasa RE termasuk dalam kelas RE atau tidak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan Teorema Rice standar: hanya menjawab ∈ R vs ∉ R, tak membedakan ∈ RE vs ∉ RE</li>
<li>Pernyataan Teorema Rice-Shapiro (monotonisitas dan kekompakan terhingga): indeks bahasa berada di RE iff bergantung pada himpunan bagian berhingga</li>
<li>Implikasi 1 (Monotonisitas): jika L₁ ⊆ L₂ dan L₁ memenuhi sifat ∈ RE, maka L₂ juga harus memenuhinya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rice-Shapiro (Rice 1956; Rogers 1967 §14.8 Theorem XIV; Soare 2016) nyatakan bahwa untuk himpunan indeks semantik P = {⟨M⟩ | L(M) ∈ 𝒞} (dengan 𝒞 ⊆ RE), P ∈ RE (RE) iff L ∈ 𝒞 ⇔ ada himpunan berhingga F ⊆ L dengan F ∈ 𝒞 (dan himpunan kode F itu RE).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dua uji cepat penolakan RE dari Rice-Shapiro: (1) jika L₁ ∈ 𝒞 dan L₁ ⊂ L₂ tetapi L₂ ∉ 𝒞 (gagal monoton), maka P ∉ RE; (2) jika L ∈ 𝒞 tak hingga tetapi tiada subset berhingga F ⊆ L yang berada di 𝒞, maka P ∉ RE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk E_TM (𝒞 = {∅}), ambil L₁ = ∅ ∈ 𝒞 dan L₂ = {'0'} ∉ 𝒞. Karena ∅ ⊂ {'0'} namun {'0'} ∉ 𝒞, monotonisitas dilanggar hingga E_TM ∉ RE instan! Untuk ALL_TM (𝒞 = {Σ*}), L = Σ* ∈ 𝒞 tetapi tiada himpunan berhingga F ⊂ Σ* sama dengan Σ*, hingga ALL_TM ∉ RE. Latihan: Gunakan Rice-Shapiro untuk buktikan INF_TM = {⟨M⟩ | |L(M)| = ∞} bukan RE.</p>
<h4>Batas Cakupan</h4>
<p>aplikasi Teorema Rice-Shapiro sebagai kriteria cepat keanggotaan RE untuk properti semantik; bukti lengkap Rice-Shapiro via konstruksi rekursi/s-m-n disajikan ringkas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 dengan memetakan sifat semantik tak hanya ke luar R, tetapi juga memisahkan RE vs non-RE.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Teorema Rice standar sudah buktikan bahwa semua sifat semantik non-trivial bukan RE (padahal 'L(M) ≠ ∅' ialah sifat semantik non-trivial yang termasuk RE!).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Masalah Korespondensi Post (PCP) dan Ketakterputusan Tata Bahasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Masalah Korespondensi Post (PCP) dan menggunakannya sebagai jembatan reduksi menuju masalah-masalah tak terputuskan pada CFG (CFG).</p>
<details>
<summary><h3>A. Definisi Masalah Korespondensi Post (PCP) dan MPCP</h3></summary>
<p><strong>Catatan:</strong> Merumuskan teka-teki pencocokan domino Post (1946) beserta versi modifikasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan PCP dan MPCP formal serta menyelesaikan contoh instance kecil untuk memverifikasi keberadaan kecocokan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi PCP sebagai koleksi berhingga domino P = {[t₁/b₁], [t₂/b₂], …, [t_k/b_k]} dengan t_i, b_i ∈ Σ⁺</li>
<li>Definisi kecocokan (match): barisan indeks i₁, i₂, …, i_m (m ≥ 1) hingga t_{i₁}…t_{i_m} = b_{i₁}…b_{i_m}</li>
<li>Definisi Modified PCP (MPCP): mewajibkan indeks pertama ialah domino 1 (i₁ = 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah Korespondensi Post (PCP), diperkenalkan oleh Emil Post (1946, Bull. AMS 52:264–268), menanyakan apakah koleksi berhingga domino {[t₁/b₁], …, [t_k/b_k]} punya barisan indeks tak kosong i₁, …, i_m hingga konkatenasi atas persis dengan konkatenasi bawah: t_{i₁}…t_{i_m} = b_{i₁}…b_{i_m} (Sipser 2012 Ed. 3 §5.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modified PCP (MPCP) tambah kendala bahwa domino pertama haruslah pasangan ke-1: i₁ = 1, hingga t₁ t_{i₂}…t_{i_m} = b₁ b_{i₂}…b_{i_m}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan P = {[b/ca], [a/ab], [ca/a], [abc/c]}. Barisan indeks (2, 1, 3, 2, 4) beri string atas a·b·ca·a·abc = abcaaabc dan string bawah ab·ca·a·ab·c = abcaaabc — cocok! Sebaliknya jika tiada satu pun domino dengan t_i berawalan b_i atau b_i berawalan t_i, PCP pasti tak punya solusi. Latihan: Cari kecocokan untuk P = {[ab/abab], [b/a], [aba/b], [aa/a]} atau buktikan mustahil.</p>
<h4>Batas Cakupan</h4>
<p>definisi PCP dan MPCP; reduksi ketakterputusannya dibangun di Subbab 12.B–C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masalah perantara kombinatorial murni yang bebas dari simbol TM untuk mereduksi ke CFG.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap domino hanya boleh dipakai tepat satu kali (padahal satu jenis domino boleh dipilih berulang kali dalam barisan indeks).</p>
</details>
<details>
<summary><h3>B. Konstruksi Domino Pengode Sejarah Komputasi Penerimaan TM</h3></summary>
<p><strong>Catatan:</strong> Merancang 7 kelompok domino untuk memaksa kesesuaian string atas dan bawah meniru eksekusi bertahap TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan fungsi ketujuh bagian konstruksi domino MPCP untuk meniru komputasi penerimaan TM M pada w.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Domino awal (Bagian 1): [# / #q₀w#] yang buat string bawah unggul satu konfigurasi di depan string atas</li>
<li>Domino transisi gerak kanan dan gerak kiri (Bagian 2 &amp; 3) untuk keadaan non-terima</li>
<li>Domino penyalin simbol pita dan pembatas # (Bagian 4 &amp; 5)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mereduksi A_TM ke MPCP, kita membangun himpunan domino P' hingga setiap kecocokan yang dimulai dengan [# / #q₀w#] memaksa string atas mengejar string bawah dengan membentuk konfigurasi demi konfigurasi #C₁#C₂#…#C_l# dari komputasi penerimaan M pada w (Sipser 2012 Ed. 3 Teorema 5.15; Hopcroft et al. 2007 Ed. 3 §9.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena string bawah dimulai dengan #q₀w# sedang string atas baru # (tertinggal satu konfigurasi), agar kecocokan berlanjut, string atas harus menyalin C₁ = q₀w sambil domino transisi pada string bawah beri C₂ di belakang # berikutnya. Proses saling kejar ini hanya dapat ditutup oleh domino Bagian 6–7 iff q_accept muncul dalam konfigurasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika δ(q₀, 0) = (q₁, 1, R), konstruksi tambah domino [q₀0 / 1q₁] hingga ketika string atas baca q₀0 dari C₁, string bawah menuliskan 1q₁ pada C₂. Untuk penyalinan sisa sel yang tak disentuh kepala, domino [0/0], [1/1], [#/#] menyalin karakter tanpa perubahan. Latihan: Tuliskan domino Bagian 3 untuk transisi gerak kiri δ(q₁, 1) = (q₂, 0, L) dengan simbol tetangga kiri '0' dan '1'.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan mekanisme 7 bagian domino MPCP; asumsi TM tak pernah bergerak ke kiri keluar batas awal pita dapat dipastikan dengan penanda ujung.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan konsep konfigurasi Bab 1.C dan jadi inti bukti di Subbab 12.C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan domino pemakan simbol di sekitar q_accept (Bagian 6), padahal tanpa bagian itu string atas dan bawah tak pernah bisa menyamakan panjang akhirnya.</p>
</details>
<details>
<summary><h3>C. Bukti Reduksi A_TM ≤_m MPCP ≤_m PCP (Sipser)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan pembuktian formal bahwa Masalah Korespondensi Post (PCP) tak terputuskan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan reduksi MPCP ≤_m PCP memakai penyisipan karakter pemisah bintang (*) dan simpulkan ketakterputusan PCP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reduksi A_TM ≤_m MPCP dari konstruksi domino Subbab 12.B</li>
<li>Penghapusan syarat paksa i₁ = 1: fungsi sisip bintang ★u (kiri), u★ (kanan), dan ★u★</li>
<li>Mengapa hanya domino baru nomor 1 [★t₁ / ★b₁★] yang punya panjang awal sepadan di kedua sisi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah Korespondensi Post (PCP) tak terputuskan namun Turing-recognizable (PCP ∈ RE \ R), dibuktikan melalui rantai reduksi A_TM ≤_m MPCP ≤_m PCP (Post 1946; Sipser 2012 Ed. 3 Teorema 5.15; Hopcroft et al. 2007 Ed. 3 Teorema 9.14).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ubah MPCP P' = {[t₁/b₁], …, [t_k/b_k]} jadi PCP P: sisipkan * sebelum setiap karakter pada t_i (jadi ★t_i), sisipkan * sesudah setiap karakter pada b_i (jadi b_i★), lalu jadikan domino ke-1 sebagai [*t₁ / *b₁★] dan tambahkan domino penutup [*♦ / ♦] (simbol baru ♦). Karena hanya [*t₁ / *b₁★] yang diawali * di kedua sisi atas dan bawah, setiap kecocokan di P wajib dimulai dengan domino ke-1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Domino [ab / aba] jadi [*a*b / a*b*a*] (kecuali jika ia domino ke-1 yang jadi [*a*b / *a*b*a*]). Jika domino bukan ke-1 diletakkan pertama, sisi atas mulai dengan '*' sedang sisi bawah mulai dengan karakter bukan '*', langsung gagal cocok pada karakter pertama. Latihan: Tunjukkan cara mengenali PCP dengan enumerasi panjang barisan indeks m = 1, 2, 3, … untuk buktikan PCP ∈ RE.</p>
<h4>Batas Cakupan</h4>
<p>Menyelesaikan bukti ketakterputusan PCP (termasuk catatan kasus PCP atas alfabet ukuran 1 yang tetap decidable).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.B dan jadi sumber reduksi utama untuk masalah CFG di Subbab 12.D–E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira PCP atas alfabet unari |Σ| = 1 juga undecidable (salah, karena pada |Σ| = 1 masalahnya hanya persamaan linear bilangan bulat non-negatif yang decidable).</p>
</details>
<details>
<summary><h3>D. Reduksi PCP ke Ketakterputusan Ambiguitas CFG dan EQ_CFG</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ketakterputusan pendeteksian ambiguitas dan ekuivalensi dua CFG melalui PCP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu susun dua CFG G_top dan G_bot dari instance PCP dan buktikan ketakterputusan ambiguitas CFG serta EQ_CFG.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi CFG bagian atas G_top (aturan S_top → t_i S_top a_i | t_i a_i) dan bagian bawah G_bot (S_bot → b_i S_bot a_i | b_i a_i)</li>
<li>Penggunaan simbol indeks unik a₁, …, a_k agar setiap derivasi terekam balik pada akhir string</li>
<li>Penggabungan jadi G (S → S_top | S_bot): G ambigu iff L(G_top) ∩ L(G_bot) ≠ ∅ ⇔ PCP punya solusi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah apakah CFG ambigu (AMB_CFG) tak terputuskan, dibuktikan melalui reduksi PCP ≤_m AMB_CFG (Cantor 1962; Floyd 1962; Hopcroft et al. 2007 Ed. 3 Teorema 9.20).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Diberikan PCP {[t₁/b₁], …, [t_k/b_k]} atas Σ, tambahkan simbol indeks baru {a₁, …, a_k} yang terpisah dari Σ. Definisikan G_top dengan aturan T → t_i T a_i | t_i a_i dan G_bot dengan aturan B → b_i B a_i | b_i a_i. Masing-masing G_top dan G_bot TIDAK ambigu terpisah karena indeks a_i di ekor string tentukan pilihan produksi unik; gabungan S → T | B ambigu iff L(G_top) ∩ L(G_bot) ≠ ∅ iff PCP punya solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk domino 1=[b/ca] (indeks a₁) dan 2=[a/ab] (indeks a₂), string 'ba a₂ a₁' diturunkan unik oleh T (T ⇒ a T a₂ ⇒ ab a₁ a₂ — dengan membalik indeks), dan string sama muncul di L(B) hanya jika konkatenasi b_i cocok dengan t_i pada urutan indeks persis. Latihan: Jelaskan mengapa penulisan indeks a_i dalam urutan terbalik di ekor string wajib dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ketakterputusan ambiguitas CFG dari PCP; pengantar ambiguitas sintaksis kompilator sendiri telah di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan hasil PCP Subbab 12.C ke masalah CFG.</p>
<h4>Kesalahan umum</h4>
<p>Mengira G_top atau G_bot sendiri sudah bisa ambigu sebelum digabungkan lewat S → T | B (ekor indeks unik a₁…a_k menjamin ketunggalan derivasi internal masing-masing).</p>
</details>
<details>
<summary><h3>E. Reduksi PCP ke Masalah Irisan CFG (CFG₁ ∩ CFG₂ = ∅) dan ALL_CFG</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ketakterputusan pengujian kekosongan irisan dua CFG dan mengantarkan masalah keuniversalan CFG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan bahwa INT_CFG = {⟨G₁, G₂⟩ | L(G₁) ∩ L(G₂) = ∅} dan DISJOINT_CFG undecidable memakai G_top dan G_bot dari PCP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reduksi langsung PCP ≤_m ¬INT_CFG memakai G_top dan G_bot dari Subbab 12.D</li>
<li>Bukti bahwa L(G_top)̄ dan L(G_bot)̄ masing-masing ialah CFL (bahkan deterministik/DCFL!)</li>
<li>Konstruksi G_union untuk L(G_top)̄ ∪ L(G_bot)̄: L(G_union) = Σ* ⇔ L(G_top) ∩ L(G_bot) = ∅</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah pengujian apakah irisan dua CFG kosong (INT_CFG), masalah keuniversalan CFG (ALL_CFG = {⟨G⟩ | L(G) = Σ*}), serta masalah ekuivalensi dua CFG (EQ_CFG) semuanya undecidable (Bar-Hillel, Perles &amp; Shamir 1961; Hopcroft et al. 2007 Ed. 3 Teorema 9.21–9.22).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari G_top dan G_bot pada Subbab 12.D, keduanya ialah CFL deterministik (DCFL), hingga komplemennya L(G_top)̄ dan L(G_bot)̄ juga CFL. Maka G_U dengan L(G_U) = L(G_top)̄ ∪ L(G_bot)̄ memenuhi L(G_U) = Σ* ⇔ L(G_top) ∩ L(G_bot) = ∅ ⇔ PCP tak punya solusi, buktikan ALL_CFG undecidable. Selanjutnya EQ_CFG undecidable karena L(G) = Σ* ⇔ ⟨G, G_Σ*⟩ ∈ EQ_CFG.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan sembarang dua CFG G₁ dan G₂, walau masing-masing punya decider kekosongan E_CFG (Bab 6.B), kita tak bisa uji apakah L(G₁) ∩ L(G₂) = ∅. Akibatnya alat pembuat parser atau generator tes yang memakai dua tata bahasa tak bisa memverifikasi apakah ada input yang lolos di kedua tata bahasa. Latihan: Tunjukkan bagaimana EQ_CFG juga memutus masalah inklusi L(G₁) ⊆ L(G₂) dengan mengingat L(G₁) ⊆ L(G₂) ⇔ L(G₁) ∪ L(G₂) = L(G₂).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan INT_CFG, ALL_CFG, dan EQ_CFG dari PCP; bukti alternatif ALL_CFG melalui sejarah komputasi di Bab 13.C.</p>
<h4>Keterkaitan</h4>
<p>Menjawab seluruh pertanyaan terbuka yang ditinggalkan di Bab 6.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira komplemen sebarang CFG ialah CFG (salah; trik ini berhasil khusus karena G_top dan G_bot ialah DCFL yang tertutup terhadap komplemen!).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Sejarah Komputasi dan Masalah Formal Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teknik Sejarah Komputasi untuk buktikan ketakterputusan masalah formal di luar jangkauan reduksi standar, termasuk E_LBA, ALL_CFG, Thue, Wang Tiling, dan Masalah Kesepuluh Hilbert.</p>
<details>
<summary><h3>A. Definisi Formal Sejarah Komputasi Penerimaan pada DTM</h3></summary>
<p><strong>Catatan:</strong> Memformalkan seluruh lintasan eksekusi TM sebagai satu string konfigurasi terstruktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan sejarah komputasi penerimaan dan sejarah komputasi penolakan serta memverifikasi validitas lokal antar-konfigurasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Format string sejarah komputasi: #C₁#C₂#…#C_l# dengan C_i ∈ Γ* Q Γ*</li>
<li>Empat syarat validitas sejarah komputasi penerimaan: awal (C₁ = q₀w), transisi sah (C_i ⊢ C_{i+1}), dan akhir (q_accept ∈ C_l)</li>
<li>Mengapa pemeriksaan C_i ⊢ C_{i+1} hanya lokal (jendela 3-simbol di sekitar kepala)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sejarah komputasi penerimaan untuk DTM M pada w ialah barisan berhingga konfigurasi C₁, C₂, …, C_l di mana C₁ ialah konfigurasi awal M pada w, C_l ialah konfigurasi penerimaan, dan setiap C_i sah beri C_{i+1} (C_i ⊢ C_{i+1}) (Sipser 2012 Ed. 3 Definisi 5.5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika dikodekan sebagai satu string tunggal #C₁#C₂#…#C_l#, setiap pasangan berurutan C_i dan C_{i+1} hanya berbeda pada maksimal tiga sel di sekitar posisi kepala pada C_i, sedang seluruh sel lainnya identik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk M dengan δ(q₀, 0) = (q₁, 1, R) dan δ(q₁, 1) = (q_accept, 0, R) pada w = '01', sejarah komputasi penerimaannya ialah #q₀01#1q₁1#10q_accept#. Setiap transisi hanya ubah substring 'q₀0' → '1q₁' lalu 'q₁1' → '0q_accept'. Latihan: Tuliskan tiga jendela konfigurasi berurutan untuk transisi gerak kiri δ(q₁, a) = (q₂, b, L).</p>
<h4>Batas Cakupan</h4>
<p>definisi sejarah komputasi untuk bukti decidability/undecidability; variasi berbatas waktu polinomial dipakai di Teorema Cook-Levin pada Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik pembuktian langsung bagi E_LBA (Subbab 13.B) dan ALL_CFG (Subbab 13.C).</p>
<h4>Kesalahan umum</h4>
<p>Mengira sejarah komputasi valid bisa tak hingga panjangnya (sejarah komputasi penerimaan selalu berhingga karena C_l harus muat q_accept).</p>
</details>
<details>
<summary><h3>B. Pemanfaatan Sejarah Komputasi dalam Pembuktian E_LBA Undecidable</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ketakterputusan masalah kekosongan Linear Bounded Automaton (E_LBA) dengan menyaring sejarah komputasi penerimaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mereduksi A_TM ≤_m ¬E_LBA (atau Ā_TM ≤_m E_LBA) dengan membangun LBA B yang mengenali tepat sejarah komputasi penerimaan M pada w.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Target reduksi: diberikan ⟨M, w⟩, konstruksikan LBA B yang bahasanya L(B) = {x | x ialah sejarah komputasi penerimaan M pada w}</li>
<li>Mengapa LBA B cukup kuat cek syarat lokal C_i ⊢ C_{i+1} hanya di atas pita masukannya sendiri</li>
<li>Ekuivalensi: M terima w ⇔ ada minimal satu sejarah komputasi penerimaan ⇔ L(B) ≠ ∅</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah kekosongan Linear Bounded Automaton E_LBA = {⟨B⟩ | B ialah LBA dengan L(B) = ∅} tak terputuskan (Myhill 1960; Sipser 2012 Ed. 3 Teorema 5.10).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari ⟨M, w⟩, fungsi komputabel susun LBA B yang terima input string x = #C₁#C₂#…#C_l# jika dan hanya jika: (1) C₁ = q₀w, (2) C_l memuat q_accept, dan (3) tiap i, C_i ⊢ C_{i+1}. B cek syarat (3) dengan bandingkan karakter ke-j dari C_i dan C_{i+1} bolak-balik (menandai simbol yang sudah dicocokkan) tanpa pernah keluar dari panjang x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada input #q₀01#1q₁1#10q_accept#, B lebih dulu memastikan awalan ialah #q₀01#, lalu menandai sel pertama C₁ dan sel pertama C₂ untuk mencocokkan aturan transisi δ berpasangan; semuanya muat di dalam pita input x itu sendiri! Jika M terima w, tepat satu string sejarah penerimaan diterima B (L(B) ≠ ∅); jika tidak, L(B) = ∅. Latihan: Mengapa LBA B mampu memverifikasi C_i ⊢ C_{i+1} walau ukuran C_i tak tetap?</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan klaim ketakterputusan E_LBA yang diperkenalkan di Bab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan definisi LBA (Bab 10.E) dan sejarah komputasi (Subbab 13.A).</p>
<h4>Kesalahan umum</h4>
<p>Mencoba buat LBA B meniru M pada w (gagal karena ruang pita M pada w bisa lebih besar dari |w|; dengan terima sejarah komputasi sebagai masukan, ukuran pitanya sudah sepanjang sejarah komputasi itu!).</p>
</details>
<details>
<summary><h3>C. Pembuktian ALL_CFG = {⟨G⟩ | L(G) = Σ*} Tak Terputuskan via Sejarah Komputasi</h3></summary>
<p><strong>Catatan:</strong> Memberikan bukti independen ketakterputusan ALL_CFG tanpa melewati PCP dengan cara beri semua string yang BUKAN sejarah komputasi penerimaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu susun PDA (dan CFG ekuivalen) yang terima komplemen dari himpunan sejarah komputasi penerimaan M pada w.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengapa himpunan sejarah komputasi penerimaan sendiri BUKAN CFL, tetapi KOMPLEMENNYA ialah CFL!</li>
<li>Tiga cara string x gagal jadi sejarah komputasi penerimaan: awal salah, akhir tanpa q_accept, atau ada pasangan C_i ⊬ C_{i+1}</li>
<li>Trik pembalikan konfigurasi genap C_i^R agar PDA dapat mencocokkan C_i dan C_{i+1}^R di tumpukan LIFO</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah apakah CFG beri semua string ALL_CFG = {⟨G⟩ | L(G) = Σ*} bisa dibuktikan undecidable langsung dari A_TM memakai sejarah komputasi termodifikasi #C₁#C₂^R#C₃#C₄^R#… (Sipser 2012 Ed. 3 Teorema 5.13).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Suatu string x gagal jadi sejarah komputasi penerimaan valid iff memenuhi salah satu dari tiga kondisi yang semuanya bisa dikenali oleh PDA nondeterministik (hingga gabungannya ialah CFL yang dapat dikonversi ke CFG G): (1) C₁ ≠ q₀w, (2) C_l tak memuat q_accept, atau (3) nondeterministik pilih satu pasangan C_i dan C_{i+1}^R di mana transisi lokal melanggar δ (memakai tumpukan untuk membalik C_i hingga sejajar dengan C_{i+1}^R).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Karena PDA baca dari kiri ke kanan, untuk bandingkan karakter ke-k dari C_i dengan karakter ke-k dari C_{i+1}, C_i harus dibaca terbalik relatif terhadap C_{i+1}. Dengan membalik setiap konfigurasi berindeks genap (#C₁#C₂^R#C₃#…), PDA mem-push C_i ke tumpukan lalu langsung mem-pop untuk mencocokkannya dengan C_{i+1}^R dan menandai pelanggaran transisi δ di satu titik! Latihan: Tunjukkan kondisi yang dicek PDA jika C_{i+1} ditulis terbalik saat i genap vs ganjil.</p>
<h4>Batas Cakupan</h4>
<p>Bukti langsung ALL_CFG undecidable via sejarah komputasi (melengkapi bukti berbasis PCP di Bab 12.E).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan ekuivalensi PDA↔CFG dari Buku 13 dengan teknik sejarah komputasi Subbab 13.A.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalik setiap konfigurasi kedua (C₂^R, C₄^R, …); tanpa pembalikan, tumpukan LIFO PDA bandingkan ujung akhir C_i dengan awal C_{i+1} bukan posisi sejajar.</p>
</details>
<details>
<summary><h3>D. Masalah Thue / Semi-Thue (Word Problem) dan Ketakterputusannya (Post 1947)</h3></summary>
<p><strong>Catatan:</strong> Membahas sistem penulisan ulang string (semi-Thue) sebagai asal sejarah bukti ketakterputusan di luar TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan sistem Semi-Thue dan Word Problem serta jelaskan reduksi dari HALT_TM (atau A_TM) ke Word Problem Semi-Thue.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi sistem Semi-Thue (u_i → v_i) dan sistem Thue simetris (u_i ↔ v_i)</li>
<li>Formulasi Word Problem: diberikan u, v ∈ Σ*, apakah u ⇒* v?</li>
<li>Pengodean konfigurasi dan aturan transisi TM ke aturan produksi Semi-Thue</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sistem Semi-Thue ialah pasangan (Σ, R) dengan R himpunan berhingga aturan penulisan ulang string u → v; Word Problem untuk sistem Semi-Thue menanyakan apakah u ⇒* v dan terbukti undecidable (Post 1947, J. Symb. Logic 12(1):1–11; Hopcroft et al. 2007 Ed. 3 §9.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap aturan transisi TM δ(q, a) = (r, b, R) diterjemahkan langsung jadi aturan Semi-Thue qa → br (dengan pembatas ujung # ditambahkan ke aturan jika kepala berada di batas pita). Dengan demikian, string konfigurasi #q₀w# dapat diturunkan jadi #q_accept# (setelah penghapusan pasca-terima) iff M terima w.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sistem Semi-Thue punya aturan ab → ba dan b → ε, maka 'aab' ⇒ 'aba' ⇒ 'baa' ⇒ 'ba' ⇒ 'a'. Untuk meniru TM, aturan dibuat searah mengikuti panah δ(q, a) = (r, b, D), dan untuk sistem Thue simetris (semigrup) dibuktikan bahwa tiada jalur balik palsu dari q_accept menuju konfigurasi awal lain. Latihan: Tuliskan aturan Semi-Thue untuk transisi gerak kiri δ(q, a) = (r, b, L) dengan alfabet pita {0, 1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sistem Semi-Thue dan kaitannya dengan Word Problem semigrup; ekstensi ke Word Problem Grup (Teorema Novikov-Boone) hanya disinggung ringkas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aturan penulisan ulang Tata Bahasa Tipe-0 (Bab 4.F) dengan aljabar abstrak dan Bab 18.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira sistem Semi-Thue sama dengan CFG (dalam CFG ruas kiri hanya satu variabel non-terminal, sedang dalam Semi-Thue ruas kiri bisa sembarang string multi-simbol).</p>
</details>
<details>
<summary><h3>E. Masalah Kesepuluh Hilbert (Persamaan Diophantine) dan Teorema Matiyasevich</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan salah satu puncak teori komputabilitas abad ke-20: tiada algoritma untuk tentukan solusi bulat polinomial multivariabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan Masalah Kesepuluh Hilbert, konsep himpunan Diophantine, dan makna Teorema MRDP (Matiyasevich-Robinson-Davis-Putnam).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumusan asli Hilbert (1900): apakah polinomial D(x₁, …, x_n) = 0 berkoefisien bulat punya akar bilangan bulat?</li>
<li>Definisi himpunan Diophantine: S = {a ∈ ℕ | ∃x₁,…,x_k ∈ ℕ, P(a, x₁,…,x_k) = 0}</li>
<li>Teorema MRDP (1970): kelas himpunan Diophantine tepat sama dengan kelas himpunan RE!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah Kesepuluh Hilbert (1900) meminta algoritma umum untuk tentukan apakah sembarang persamaan Diophantine polinomial berkoefisien bulat punya solusi bilangan bulat; pada tahun 1970 Yuri Matiyasevich (melengkapi karya Martin Davis, Hilary Putnam, dan Julia Robinson) buktikan bahwa himpunan Diophantine tepat bertepatan dengan himpunan RE (Teorema MRDP), hingga Masalah Kesepuluh Hilbert undecidable (Matiyasevich 1970; Sipser 2012 Ed. 3 §4.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara formal, tiap bahasa RE L ⊆ ℕ, ada polinomial P(a, x₁, …, x_k) berkoefisien bulat hingga a ∈ L ⇔ ∃x₁, …, x_k ∈ ℕ: P(a, x₁, …, x_k) = 0. Dengan pilih L = A_TM (terkode sebagai ℕ), pemutus akar Diophantine otomatis jadi pemutus A_TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Persamaan x² + y² − z² = 0 punya solusi bulat tak trivial (3, 4, 5), sedang x³ + y³ − z³ = 0 (dengan xyz ≠ 0) tak punya. Namun untuk polinomial berderajat dan bervariabel bebas sebarang, Teorema MRDP tunjukkan ekspresi eksponensial (dan sejarah komputasi TM) dapat disandikan jadi sistem persamaan polinomial. Latihan: Jelaskan mengapa himpunan bilangan prima pun dapat dinyatakan sebagai nilai positif polinomial berkoefisien bulat berdasar Teorema MRDP.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan pernyataan dan implikasi Teorema MRDP tanpa buktikan pengodean aritmetika bilangan Fibonacci yang sangat teknis.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dengan memperlihatkan jangkauan teori TM ke teori bilangan murni.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Teorema MRDP hanya berlaku untuk polinomial berderajat 1 atau 2 (persamaan Diophantine linear dan kuadratik dua variabel tetap decidable!).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Teorema Rekursi Kleene dan Kuine</h2></summary>
<p><strong>Catatan:</strong> Bab ini bahas kemampuan TM untuk memperoleh dan memanipulasi deskripsi dirinya sendiri sah tanpa paradoks, melalui Teorema Rekursi Kleene.</p>
<details>
<summary><h3>A. Konstruksi Program Cetak-Diri (Quine) dan Mesin SELF</h3></summary>
<p><strong>Catatan:</strong> Membangun TM yang cetak deskripsi pengodeannya sendiri pada pita.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan dua komponen konstruksi mesin SELF (bagian A dan bagian B) serta fungsi pembuat deskripsi q(w).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Paradoks intuitif program cetak-diri dan cara menghindarinya dengan memisahkan data dari kode</li>
<li>Fungsi komputabel q: Σ* → Σ* yang beri ⟨P_w⟩ (mesin yang cetak w lalu berhenti)</li>
<li>Arsitektur mesin SELF = AB: B cetak ⟨A⟩ lalu panggil q(⟨B⟩) untuk cetak ⟨B⟩</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing SELF ialah mesin tanpa input (atau abaikan masukan) yang selalu henti dan meninggalkan deskripsi dirinya sendiri ⟨SELF⟩ di pita, memakai konstruksi dua bagian A dan B (Kleene 1938; Sipser 2012 Ed. 3 Lemma 6.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Definisikan fungsi komputabel q(w) = ⟨P_w⟩ di mana P_w ialah TM yang tulis w ke pita lalu berhenti. Mesin SELF terdiri atas dua bagian A dan B dengan A = P_⟨B⟩ (tulis ⟨B⟩ ke pita) dan B baca string w di pita (yakni ⟨B⟩), menghitung q(w) = ⟨P_⟨B⟩⟩ = ⟨A⟩, lalu menempelkan ⟨A⟩ di depan w untuk membentuk ⟨A⟩⟨B⟩ = ⟨AB⟩ = ⟨SELF⟩.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam bahasa pemrograman biasa, quine punya string templat S (setara bagian B) dan perintah cetak S beserta kutipan dari S itu sendiri (setara bagian A). Pada TM SELF, bagian A berjalan lebih dulu tulis deskripsi B ke pita, lalu B mengambil deskripsi dirinya sendiri dari pita dan merekonstruksi deskripsi A dari situ! Latihan: Mengapa definisi 'A tulis ⟨AB⟩' melingkar (circular), sedang 'A tulis ⟨B⟩' tidak?</p>
<h4>Batas Cakupan</h4>
<p>konstruksi mesin SELF sebagai batu loncatan Teorema Rekursi Kleene; tak bahas variasi kuine multi-bahasa pemrograman.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan bukti formal Teorema Rekursi Kleene di Subbab 14.B.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba buat bagian A menyimpan deskripsi seluruh SELF termasuk dirinya sendiri rekursif tak hingga.</p>
</details>
<details>
<summary><h3>B. Pernyataan dan Bukti Formal Teorema Rekursi Kleene</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap TM dapat mengakses deskripsi dirinya sendiri ⟨R⟩ sebagai variabel input internal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan Teorema Rekursi Kleene dan membuktikannya dengan memperluas konstruksi tiga bagian A, B, dan T.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan Teorema Rekursi (versi TM): tiap TM T yang terima ⟨M, w⟩, ada TM R yang pada w menghitung T(⟨R, w⟩)</li>
<li>Pernyataan versi Fixed-Point (Rogers): tiap fungsi komputabel total f, ada e hingga φ_e = φ_{f(e)}</li>
<li>Bukti konstruksi R = ABT: A tulis ⟨BT⟩, B merekonstruksi ⟨A⟩ dan susun ⟨ABT⟩ = ⟨R⟩, lalu T berjalan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rekursi Kleene (Kleene 1938; Sipser 2012 Ed. 3 Teorema 6.3; Rogers 1967 Theorem 11.I) nyatakan bahwa jika T ialah TM yang menghitung fungsi dua argumen atas ⟨M, w⟩, maka ada TM R yang menghitung fungsi satu argumen atas w dengan perilaku R(w) = T(⟨R, w⟩). Dalam bentuk titik tetap (fixed-point), tiap fungsi komputabel total f, ada TM R hingga L(R) = L(f(R)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstruksikan R dari tiga bagian A, B, T. Pada input w: (1) A menyimpan w dan tulis ⟨BT⟩ di pita, (2) B baca ⟨BT⟩, menghitung q(⟨BT⟩) = ⟨A⟩, lalu menggabungkan ⟨A⟩⟨BT⟩ = ⟨R⟩ di pita bersama w membentuk ⟨R, w⟩, (3) kontrol berpindah ke T yang mengeksekusi T(⟨R, w⟩).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Andaikan kita punya fungsi komputabel f yang membalik semua transisi terima/tolak mesin. Menurut versi titik tetap, ada mesin R hingga perilaku L(R) persis dengan L(f(R)) (dalam kasus pembalik terima/tolak, R tak henti pada input apa pun!). Latihan: Jelaskan perbedaan urutan penulisan pita pada A dalam SELF (hanya ⟨B⟩) vs R = ABT.</p>
<h4>Batas Cakupan</h4>
<p>Teorema Rekursi Kleene dan Fixed-Point; tak bahas Teorema Rekursi Ganda (Double Recursion Theorem) Smullyan.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi Subbab 14.A dan langsung diaplikasikan di Subbab 14.C–E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Teorema Rekursi berarti R boleh panggil dirinya sendiri tak batas (R tetap harus menyertakan logika penghentian di bagian T).</p>
</details>
<details>
<summary><h3>C. Bukti Alternatif Ketakterputusan A_TM Menggunakan Teorema Rekursi</h3></summary>
<p><strong>Catatan:</strong> Mendemonstrasikan betapa ringkasnya bukti ketakterputusan A_TM bila mesin diizinkan mengakses kodenya sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan bahwa A_TM undecidable dalam beberapa baris memakai mesin B yang meminta deskripsi dirinya sendiri ⟨B⟩.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Asumsi kontradiksi: misalkan H ialah decider untuk A_TM</li>
<li>Desain mesin B pada w: dapatkan ⟨B⟩ via Teorema Rekursi, jalankan H(⟨B, w⟩), lalu balik hasilnya</li>
<li>Evaluasi B pada sembarang w: B terima w ⇔ H tolak ⟨B, w⟩ ⇔ B tak terima w</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rekursi beri bukti ketakterputusan A_TM yang sangat ringkas tanpa perlu rumuskan mesin D dan input diagonal ⟨D⟩ (Sipser 2012 Ed. 3 Teorema 6.5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan H ialah decider untuk A_TM. Berdasarkan Teorema Rekursi, bangun TM B yang pada w melakukan: (1) peroleh deskripsi dirinya sendiri ⟨B⟩; (2) jalankan H pada ⟨B, w⟩; (3) jika H terima maka B menolak, jika H tolak maka B menerima. Maka tiap w, B(w) lakukan kebalikan dari apa yang H prediksi dilakukan oleh B(w)—kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bahkan bila dijalankan pada string kosong w = ε, jika H(⟨B, ε⟩) menjawab 'terima', B langsung tolak ε; jika H(⟨B, ε⟩) menjawab 'tolak', B langsung terima ε. Karena H selalu berhenti, kontradiksi muncul pada setiap string w ∈ Σ*! Latihan: Gunakan teknik serupa untuk buktikan HALT_TM undecidable dalam 4 langkah.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan A_TM via Teorema Rekursi; tak menggantikan pemahaman diagonalisasi Bab 8.B, tapi memperkaya sudut pandang.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Teorema Rekursi Subbab 14.B untuk memandang ulang hasil utama Bab 8.B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa langkah 'peroleh deskripsi diri ⟨B⟩' hanya diizinkan karena Teorema Rekursi Kleene menjamin eksistensi mesin B itu konstruktif.</p>
</details>
<details>
<summary><h3>D. Bahasa Minimalitas Program: MIN_TM ∉ RE via Teorema Rekursi</h3></summary>
<p><strong>Catatan:</strong> Membuktikan hasil non-recognizability pada masalah optimasi ukuran program (MIN_TM).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan MIN_TM dan buktikan bahwa tiada TM yang dapat mengenali himpunan TM minimal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi MIN_TM = {⟨M⟩ | M ialah TM minimal, yakni tiada TM M' dengan L(M') = L(M) dan |⟨M'⟩| &lt; |⟨M⟩|}</li>
<li>Mengapa reduksi standar dari Ā_TM ke MIN_TM sulit dilakukan tanpa Teorema Rekursi</li>
<li>Bukti kontradiksi: andaikan E ialah enumerator untuk MIN_TM, bangun mesin C yang cari mesin M di daftar E dengan |⟨M⟩| &gt; |⟨C⟩|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa TM minimal MIN_TM = {⟨M⟩ | M ialah TM dengan deskripsi terpendek untuk L(M)} tak ∈ RE (MIN_TM ∉ RE) (Sipser 2012 Ed. 3 Teorema 6.7; Blum 1967).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan MIN_TM ∈ RE, maka ada enumerator E yang cetak semua elemen MIN_TM (Subbab 2.D). Berdasarkan Teorema Rekursi, konstruksikan TM C pada w: (1) peroleh deskripsi dirinya sendiri ⟨C⟩; (2) jalankan E hingga menemukan ⟨M⟩ dengan panjang |⟨M⟩| &gt; |⟨C⟩| (pasti ada karena ada tak hingga banyak bahasa berbeda hingga MIN_TM tak hingga); (3) jalankan M(w). Maka L(C) = L(M) padahal |⟨C⟩| &lt; |⟨M⟩|, bertentangan dengan ⟨M⟩ ∈ MIN_TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan C berukuran 500 bit. C meminta E cetak daftar program optimal sampai E cetak program M berukuran 501 bit atau lebih (misalnya 600 bit). Begitu M ditemukan, C langsung meniru perilaku M pada w; hasilnya program 500 bit C setara dengan program 600 bit M, hingga M tak pernah minimal! Latihan: Tunjukkan bahwa masalah serupa untuk ekspresi reguler minimal MIN_REX tetap decidable.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan MIN_TM ∉ RE; kompleksitas Kolmogorov yang memakai ide minimalitas string di Bab 16.E.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan kekuatan unik Teorema Rekursi pada masalah ukuran program (yang bukan properti semantik hingga Teorema Rice tak berlaku!).</p>
<h4>Kesalahan umum</h4>
<p>Mencoba buktikan MIN_TM undecidable dengan Teorema Rice (MIN_TM BUKAN properti bahasa karena bergantung pada panjang string kode |⟨M⟩|).</p>
</details>
<details>
<summary><h3>E. Implikasi pada Virus Komputer, Replikasi Diri, dan Metaprogramming</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan keterkaitan Teorema Rekursi Kleene dengan keamanan siber, replikasi biologis-komputasional, dan kompilator bootstrap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan cara kerja teoretis program replikasi diri, virus komputer (Cohen 1984), dan pengecekan tanda tangan virus via Teorema Rekursi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model teoretis virus komputer (Fred Cohen 1984/1987) sebagai program penyebar yang menyalin kodenya sendiri</li>
<li>Mengapa deteksi virus sempurna tak terputuskan (Cohen 1987: reduksi dari HALT_TM / virus polimorfik via Teorema Rekursi)</li>
<li>Aplikasi konstruktif: kompilator yang mengompilasi dirinya sendiri dan refleksi/metaprogramming</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rekursi Kleene jadi fondasi teoretis bagi konsep replikasi diri dalam ilmu komputer, termasuk formalisasi virus komputer oleh Fred Cohen (1987, Computers &amp; Security 6(1):22–35) dan teori otomata pereplikasi diri John von Neumann (1966).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Suatu program infeksius V dapat memanfaatkan Teorema Rekursi untuk baca deskripsi dirinya sendiri ⟨V⟩, lakukan mutasi sintaksis ringan pada ⟨V⟩ (polimorfisme) agar lolos pencocokan hash, dan menyisipkan salinan baru ke berkas target tanpa pernah melanggar batasan pengodean.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cohen (1987) buktikan tiada algoritma pendeteksi virus sempurna D(P) dengan membangun program paradoks V yang panggil D(V) lalu hanya lakukan tindakan infeksi iff D(V) nyatakan V aman—struktur persis dengan bukti Teorema 14.C. Di sisi positif, kompilator GCC atau Rustc memakai prinsip serupa untuk mengompilasi kode sumber dirinya sendiri. Latihan: Mengapa antivirus modern menggabungkan tanda tangan statis, heuristik perilaku, dan sandboxing alih-alih mengklaim deteksi statis 100%?</p>
<h4>Batas Cakupan</h4>
<p>Membahas implikasi teoretis Teorema Rekursi di bidang keamanan dan kompilator; tak bahas teknik eksploitasi atau pembuatan malware praktis.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dengan menjembatani teori titik tetap Kleene ke dunia komputasi nyata.</p>
<h4>Kesalahan umum</h4>
<p>Mengira enkripsi atau obfuskasi saja ialah alasan sulitnya deteksi virus, padahal kendala utamanya ialah batas decidability matematis (Teorema Rekursi + HALT_TM).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Reduksi Turing (≤_T), Mesin Oracle, dan Hierarki Aritmetika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan reduksi yang lebih kuat daripada reduksi pemetaan—yaitu Reduksi Turing melalui Mesin Oracle—dan memetakan masalah yang lebih sulit dari A_TM ke dalam Hierarki Aritmetika.</p>
<details>
<summary><h3>A. Mesin Turing Oracle (M^B) dan Relatifisasi Komputabilitas</h3></summary>
<p><strong>Catatan:</strong> Memperluas model TM dengan kotak hitam (oracle) yang menjawab keanggotaan bahasa B dalam satu langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan TM Oracle M^B dan tentukan apakah bahasa bisa diputuskan relatif terhadap oracle A_TM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi oracle untuk bahasa B dan TM Oracle M^B dengan pita kueri khusus</li>
<li>Tiga keadaan antarmuka oracle: q_query, q_yes, dan q_no</li>
<li>Kekuatan M^{A_TM}: mampu memutuskan A_TM, Ā_TM, HALT_TM, dan E_TM dalam satu atau dua kueri</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Turing Oracle untuk bahasa B (ditulis M^B) ialah TM termodifikasi yang punya kemampuan tambahan untuk menanyakan apakah sembarang string w termasuk ke dalam B dan terima jawaban ya/tak dalam satu langkah komputasi (Turing 1939; Sipser 2012 Ed. 3 Definisi 6.17; Soare 2016 Ch. 3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara formal, M^B dilengkapi pita kueri khusus dan tiga keadaan tambahan (q_query, q_yes, q_no). Setiap kali M^B tulis string x ke pita kueri dan memasuki q_query, dalam satu langkah keadaan berpindah ke q_yes jika x ∈ B atau q_no jika x ∉ B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan oracle untuk A_TM, mesin M^{A_TM} dapat memutuskan E_TM pada ⟨N⟩ dengan susun mesin bantu N_all yang abaikan inputnya dan meniru N pada semua string dovetailing (menerima jika L(N) ≠ ∅), lalu cukup bertanya sekali kepada oracle: apakah ⟨N_all, ε⟩ ∈ A_TM? Jika tidak, maka L(N) = ∅. Latihan: Tunjukkan bahwa A_{TM}^{A_TM} tak terputuskan oleh mesin ber-oracle A_TM itu sendiri.</p>
<h4>Batas Cakupan</h4>
<p>Membahas TM Oracle untuk komputabilitas; pemakaian oracle polinomial untuk pemisahan kelas P vs NP (Teorema Baker-Gill-Solovay) di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menjadi perangkat definisional bagi Reduksi Turing (Subbab 15.B) dan Lompatan Turing (Subbab 15.C).</p>
<h4>Kesalahan umum</h4>
<p>Mengira beri oracle A_TM kepada TM buat seluruh masalah matematika jadi decidable (diagonalisasi tetap berlaku relatif terhadap oracle mana pun!).</p>
</details>
<details>
<summary><h3>B. Definisi Reduksi Turing (A ≤_T B) dan Perbedaannya dengan ≤_m</h3></summary>
<p><strong>Catatan:</strong> Membandingkan reduksi umum berbasis oracle (≤_T) dengan reduksi pemetaan satu-pemanggilan (≤_m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan A ≤_T B dan tunjukkan kasus konkret di mana A ≤_T B berlaku tetapi A ≤_m B tak berlaku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi: A ≤_T B (A Turing-reducible ke B) jika A decidable relatif terhadap B (ada decider oracle M^B untuk A)</li>
<li>Perbedaan struktural: ≤_m hanya panggil B sekali di akhir tanpa negasi; ≤_T boleh panggil B berkali-kali dan membalik jawaban</li>
<li>Pemisahan ketat: Ā_TM ≤_T A_TM berlaku (1 kueri lalu balik), tetapi Ā_TM ≤_m A_TM TIDAK berlaku!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa A dapat direduksi Turing ke bahasa B (ditulis A ≤_T B) jika A bisa diputuskan oleh TM Oracle yang memakai B sebagai oracle (Sipser 2012 Ed. 3 Definisi 6.19; Rogers 1967 Ch. 9).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap reduksi pemetaan ialah kasus khusus reduksi Turing (A ≤_m B ⇒ A ≤_T B), namun kebalikannya tak berlaku. Jika A ≤_T B dan B ∈ R, maka A ∈ R (cukup ganti panggilan oracle dengan decider B); namun B ∈ RE TIDAK menjamin A ∈ RE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk memutuskan Ā_TM memakai oracle A_TM, mesin M^{A_TM} cukup menanyakan x ∈ A_TM dan mengembalikan kebalikannya (jika q_yes → tolak, jika q_no → terima), hingga Ā_TM ≤_T A_TM. Sebaliknya Ā_TM ≤_m A_TM mustahil karena A_TM ∈ RE sedang Ā_TM ∉ RE (Subbab 8.D). Latihan: Buktikan bahwa EQ_TM ≤_T A_TM TIDAK berlaku.</p>
<h4>Batas Cakupan</h4>
<p>perbandingan ≤_m vs ≤_T; reduksi Cook (≤_p^T) vs Karp (≤_p^m) berada di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan mesin oracle Subbab 15.A dan membandingkannya dengan Bab 9.B–C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena Ā_TM ≤_T A_TM, maka Ā_TM juga ≤_m A_TM atau Ā_TM termasuk kelas RE.</p>
</details>
<details>
<summary><h3>C. Derajat Turing dan Lompatan Turing (Turing Jump, 0')</h3></summary>
<p><strong>Catatan:</strong> Mengelompokkan masalah ke dalam kelas ekuivalensi kesulitan komputasi (Turing degrees).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan ekuivalensi Turing (≡_T), derajat nol (0), dan operator Lompatan Turing (Turing jump A') beserta rantai 0 &lt; 0' &lt; 0'' &lt; …</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi ekuivalensi A ≡_T B (A ≤_T B dan B ≤_T A) membentuk derajat Turing [A]</li>
<li>Derajat paling bawah 0: himpunan semua bahasa decidable (R)</li>
<li>Operator Lompatan Turing A' = HALT^{A} (atau A_TM^{A}): masalah penghentian mesin ber-oracle A</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua bahasa A dan B berada pada derajat Turing sama (A ≡_T B) jika A ≤_T B dan B ≤_T A; kelas ekuivalensi ini disebut derajat Turing (Turing degrees). Lompatan Turing (Turing jump) dari A, ditulis A', ialah masalah penghentian untuk mesin ber-oracle A, dan selalu berada ketat di atas A (A ≤_T A' dan A' ≰_T A). Sumber: Post (1944), Kleene &amp; Post (1954), Soare (2016, hlm. 51).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara khusus, derajat 0 ialah kelas semua bahasa decidable (R); derajat 0' = [A_TM] = [HALT_TM] = [E_TM] memuat masalah tak terputuskan tingkat pertama; dan derajat 0'' = (0')' = [EQ_TM] = [ALL_TM] memuat masalah yang bahkan tak terputuskan dengan bantuan oracle A_TM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Baik A_TM, Ā_TM, HALT_TM, maupun E_TM semuanya berada pada derajat 0' sama karena saling tereduksi Turing satu sama lain. Namun EQ_TM berada di 0'': bahkan dengan oracle A_TM, Anda tetap tak bisa memutuskan L(M₁) = L(M₂), meski EQ_TM bisa diputuskan dengan oracle 0''. Latihan: Mengapa FINITE_TM = {⟨M⟩ | |L(M)| &lt; ∞} berada di derajat 0'' bukan 0'?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan struktur derajat Turing dan operator lompatan 0', 0''; struktur aljabar semilattice derajat Turing lanjutan hanya disinggung.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan menyeluruh mengapa EQ_TM dan ALL_TM terasa 'lebih sulit' daripada A_TM.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena A_TM dan E_TM sama-sama undecidable, maka semua masalah undecidable punya tingkat kesulitan Turing yang sama.</p>
</details>
<details>
<summary><h3>D. Pengantar Hierarki Aritmetika (Σ_n⁰, Π_n⁰, Δ_n⁰) dan Teorema Post</h3></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan bahasa berdasar jumlah kuantor bergantian (∃, ∀) di atas predikat decidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan tingkat-tingkat Hierarki Aritmetika dan memetakan R, RE, co-RE, serta EQ_TM / FINITE_TM ke dalam kelas Σ_n⁰, Π_n⁰, dan Δ_n⁰.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karakterisasi kuantor RE: L ∈ Σ₁⁰ iff x ∈ L ⇔ ∃t R(x, t) dengan R decidable (t = batas langkah)</li>
<li>Karakterisasi co-RE: L ∈ Π₁⁰ iff x ∈ L ⇔ ∀t R(x, t) dengan R decidable</li>
<li>Tingkat kedua: Σ₂⁰ (∃u ∀v R(x, u, v)) seperti FINITE_TM, dan Π₂⁰ (∀u ∃v R(x, u, v)) seperti ALL_TM dan EQ_TM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hierarki Aritmetika mengelompokkan himpunan berdasar pergantian kuantor bilangan asli atas relasi decidable: Δ₀⁰ = Σ₀⁰ = Π₀⁰ = R, Σ₁⁰ = RE, Π₁⁰ = co-RE, dan Σ_n⁰ / Π_n⁰ untuk n pergantian kuantor; Teorema Post (1948) menghubungkan tingkat ke-n persis dengan lompatan Turing 0^(n) (Rogers 1967 Ch. 14; Soare 2016 Ch. 4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh bentuk kuantor standar: ⟨M⟩ ∈ ALL_TM ⇔ ∀x ∃t [M terima x dalam ≤ t langkah] (bentuk ∀∃ = Π₂⁰); ⟨M⟩ ∈ FINITE_TM ⇔ ∃b ∀x ∀t [(|x| &gt; b) ⇒ M tak terima x dalam ≤ t langkah] (bentuk ∃∀ = Σ₂⁰).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari bentuk kuantor ∀x ∃t, kita langsung melihat ALL_TM ∈ Π₂⁰ (sama dengan EQ_TM ∈ Π₂⁰) dan mustahil berada di Σ₁⁰ (RE) maupun Π₁⁰ (co-RE). Dan menurut Teorema Post, karena ALL_TM ∈ Π₂⁰ ⊂ Δ₃⁰, maka ALL_TM ≤_T 0'' (perlu dua lompatan Turing!). Latihan: Tulis bentuk kuantor Σ_n⁰ / Π_n⁰ untuk masalah INF_TM = {⟨M⟩ | |L(M)| = ∞}.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan Hierarki Aritmetika dan Teorema Post untuk klasifikasi masalah komputabilitas; Hierarki Polinomial (PH) di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Memberikan kerangka formal bagi pertanyaan lanjutan dari Bab 10.C dan 10.F serta Subbab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kuantor konsekutif sama (misalnya ∀x ∀t) sebagai dua tingkat hierarki berbeda (dua kuantor sejenis dapat digabung jadi satu pasangan ⟨x, t⟩).</p>
</details>
<details>
<summary><h3>E. Masalah Post dan Eksistensi Derajat Turing Menengah (Friedberg-Muchnik)</h3></summary>
<p><strong>Catatan:</strong> Mengenal sejarah pertanyaan terkenal Emil Post (1944) apakah ada bahasa RE di antara decidable (0) dan A_TM (0').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu nyatakan Masalah Post (1944), jelaskan makna derajat Turing RE menengah, dan menyebut Teorema Friedberg-Muchnik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pertanyaan Masalah Post (1944): apakah setiap bahasa RE yang tak terputuskan pasti ≡_T 0'?</li>
<li>Latar belakang: semua masalah alami RE \ R yang ditemui (A_TM, HALT_TM, PCP) semuanya ≡_T A_TM</li>
<li>Resolusi independen Friedberg (1957) &amp; Muchnik (1956) dengan metode prioritas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah Post (Post 1944, Bull. AMS 50:284–316) menanyakan apakah ada himpunan Turing-recognizable (RE) yang derajat Turing-nya berada ketat di antara 0 dan 0' (masalah penghentian). Pertanyaan ini dijawab YA independen oleh Richard Friedberg (1957) dan Albert Muchnik (1956) dengan menemukan dua himpunan RE A dan B yang saling tak terbandingkan (A ≰_T B dan B ≰_T A), hingga keduanya berada ketat di antara 0 dan 0' (Soare 2016 Ch. 7).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara struktural, Teorema Friedberg-Muchnik mematahkan dugaan awal bahwa derajat himpunan RE hanya terdiri atas dua titik ekstrem {0, 0'}, dan buktikan bahwa tatanan parsial derajat RE padat (dense — Teorema Sacks 1964).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kontras antara dua dunia ini sering dibandingkan dengan masalah kompleksitas: hampir semua masalah komputabilitas 'alami' yang kita temui sehari-hari jatuh ke 0 atau 0' (ekuivalen A_TM), sedang derajat menengah hasil metode prioritas dibangun khusus dengan syarat diagonalisasi tak hingga. Latihan: Mengapa jika A dan B dalam Teorema Friedberg-Muchnik keduanya ∈ RE dan saling tak terbandingkan, maka mustahil salah satunya berada di 0 atau 0'?</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan pernyataan historis dan hasil Teorema Friedberg-Muchnik tanpa memaparkan detail konstruksi metode prioritas finite-injury yang panjang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dengan wawasan lengkap peta derajat Turing dan jadi paralel historis bagi Teorema Ladner (NP-intermediate) di Buku 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Teorema Friedberg-Muchnik berarti A_TM bukan lagi masalah tersulit di RE (A_TM tetap lengkap / maksimal di RE, hanya saja ada masalah RE lain yang lebih mudah dari A_TM namun tetap undecidable).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Fungsi Tak Komputabel dan Fungsi Busy Beaver</h2></summary>
<p><strong>Catatan:</strong> Bab ini bergeser dari masalah keputusan (ya/tidak) ke fungsi bilangan bulat yang tumbuh melampaui batas setiap fungsi komputabel, dipimpin oleh fungsi Busy Beaver, Kompleksitas Kolmogorov, dan Bilangan Chaitin Ω.</p>
<details>
<summary><h3>A. Definisi Fungsi Busy Beaver Σ(n) dan S(n) (Radó 1962)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan permainan memaksimalkan output dan jumlah langkah TM dengan n keadaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan himpunan TM henti n-keadaan pada pita kosong serta fungsi Busy Beaver Σ(n) dan S(n).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvensi model Radó (1962): TM pita dua-arah tak batas, alfabet biner {0, 1} (0 = kosong), n keadaan kerja + 1 keadaan henti HALT</li>
<li>Himpunan E_n: semua TM n-keadaan yang henti saat dijalankan pada pita awal serba nol</li>
<li>Fungsi produktivitas Σ(n): jumlah simbol '1' maksimum yang tersisa di pita setelah berhenti</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diperkenalkan oleh Tibor Radó (1962, Bell Syst. Tech. J. 41(3):877–884), fungsi Busy Beaver Σ(n) ialah jumlah maksimum simbol '1' yang dapat ditulis oleh DTM n-keadaan (dengan alfabet {0, 1} dan satu keadaan henti terpisah) yang henti pada pita kosong, sedang S(n) (sering ditulis BB(n)) ialah jumlah langkah maksimum sebelum berhenti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena banyaknya DTM n-keadaan beralfabet 2 berjumlah berhingga (tepatnya (4(n + 1))^(2n)), himpunan E_n berhingga dan non-kosong hingga nilai maksimum Σ(n) dan S(n) terdefinisi dengan baik tiap n ≥ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 1, mesin 1-keadaan terbaik tulis '1', menggeser kanan, lalu langsung masuk HALT (jika berbalik ke 0 lagi tanpa henti akan loop selamanya), hingga Σ(1) = 1 dan S(1) = 1. Untuk n = 2, mesin terbaik tulis 4 buah '1' dalam 6 langkah sebelum berhenti, hingga Σ(2) = 4 dan S(2) = 6. Latihan: Hitung jumlah total TM 2-keadaan berbeda dalam konvensi Radó (4(2+1))^(2×2).</p>
<h4>Batas Cakupan</h4>
<p>definisi formal Σ(n) dan S(n); bukti ketakkomputabelannya di Subbab 16.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari masalah keputusan undecidable ke fungsi tak komputabel.</p>
<h4>Kesalahan umum</h4>
<p>Mengira karena jumlah TM n-keadaan berhingga, maka kita pasti bisa menghitung nilai Σ(n) untuk semua n (kesulitan utamanya ialah memisahkan mesin yang henti vs yang loop selamanya!).</p>
</details>
<details>
<summary><h3>B. Bukti Bahwa Σ(n) Tumbuh Lebih Cepat dari Semua Fungsi Komputabel</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa Σ(n) dan S(n) tak komputabel (uncomputable).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan tiap fungsi komputabel total f(n), ada N hingga Σ(n) &gt; f(n) untuk seluruh n ≥ N.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Strategi pembuktian kontradiksi melalui komposisi mesin: M_n (tulis n), M_f (menghitung f), dan M_double (atau f(2n))</li>
<li>Konstruksi fungsi pembatas F(k) ≥ f(k) yang monoton naik dari fungsi komputabel apa pun</li>
<li>Menghitung jumlah keadaan konstan c untuk susun mesin penghitung F(n) + 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi Busy Beaver Σ(n) (dan S(n)) tumbuh lebih cepat daripada sembarang fungsi komputabel total f: ℕ → ℕ, dan jadi Σ(n) maupun S(n) bukan fungsi komputabel (Radó 1962; Boolos, Burgess &amp; Jeffrey 2007 Ch. 4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti: Andaikan f komputabel total. Definisikan g(x) = max_{y ≤ x} f(y) + x² (tetap komputabel total dan monoton naik). Misalkan TM M_g menghitung g dalam c_g keadaan. Dengan k keadaan ekstra untuk tulis input x pada pita (atau memakai mesin pengganda x ↦ 2x dalam c_d keadaan), mesin gabungan M(x) menghitung g(2x) tepat x + c_g + c_d keadaan (di mana x ditulis dalam unari oleh x keadaan awal). Untuk x ≥ c_g + c_d, total keadaan ≤ 2x, hingga Σ(2x) ≥ g(2x) + 1 &gt; f(2x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bahkan untuk fungsi yang tumbuh sangat cepat seperti fungsi Ackermann A(n, n), karena A(n, n) ialah fungsi komputabel total (butuh sejumlah tetap keadaan, katakanlah 50 keadaan), maka untuk semua n cukup besar pasti berlaku Σ(n) &gt; A(n, n)! Latihan: Tunjukkan bahwa ketakkomputabelan S(n) langsung menyiratkan ketakkomputabelan Σ(n) (petunjuk: Σ(n) ≤ S(n) + 1).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan Σ(n) dan S(n) uncomputable; hubungan langsungnya dengan Masalah Penghentian di Subbab 16.D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan konstruksi TM dasar dari Bab 1 dan melanjutkan definisi Subbab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Σ(n) tak komputabel karena nilainya 'terlalu besar untuk ditulis'; angka besar seperti Graham's number tetap komputabel, sedang Σ(n) tak komputabel karena butuh penyelesaian HALT_TM untuk mencapainya.</p>
</details>
<details>
<summary><h3>C. Nilai Diketahui Σ(1)–Σ(5) dan Batas Eksplosifnya</h3></summary>
<p><strong>Catatan:</strong> Menyajikan hasil riset komputasi modern atas nilai eksak Busy Beaver kecil dan batas pengetahuan manusia saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyebutkan nilai eksak Σ(1)–Σ(4) dan S(1)–S(5) serta jelaskan mengapa penentuan BB(6) terhubung dengan konjektur terbuka matematika.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai eksak klasik: Σ(1)=1 (S=1), Σ(2)=4 (S=6), Σ(3)=6 (S=21), Σ(4)=13 (S=107, Brady 1983)</li>
<li>Penemuan BB(5) = 47.176.870 langkah (dan Σ(5) = 4.098) terverifikasi formal dengan Coq oleh tim bbchallenge (2024)</li>
<li>Ledakan pada n = 6: BB(6) &gt; 10↑↑15 (notasi panah Knuth) dan keterlibatan masalah mirip Collatz (Antihydra)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai eksak fungsi Busy Beaver baru diketahui hingga n = 5: S(1) = 1, S(2) = 6, S(3) = 21, S(4) = 107 (Brady 1983), dan S(5) = 47.176.870 dengan Σ(5) = 4.098 (diverifikasi formal di Coq oleh kolaborasi bbchallenge 2024; Marxen &amp; Buntrock 1990 menemukan kandidatnya), sedang untuk n ≥ 6 baru diketahui batas bawah astronomis seperti S(6) &gt; 10↑↑15.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lebih jauh lagi, Aaronson dan Yedidia (2016) serta Riebel (2023) susun TM dengan jumlah keadaan sangat kecil (sekitar 745 atau 643 keadaan) yang hanya henti iff sistem aksioma ZFC tak konsisten; berdasar Teorema Ketidaklengkapan Gödel Kedua, nilai S(745) tak terbukti di dalam ZFC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk memverifikasi BB(5) = 47.176.870, tim peneliti harus menyaring sekitar 181 juta mesin 5-keadaan dan buktikan ribuan mesin 'holdout' mirip masalah Collatz benar-benar tak berhenti. Pada n = 6, satu mesin sederhana (Antihydra) memaksa kita memecahkan masalah terbuka teori bilangan agar tahu apakah ia berhenti! Latihan: Mengapa buktikan batas BAWAH Σ(6) ≥ k jauh lebih mudah daripada buktikan Σ(6) = k?</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan data terverifikasi Σ(1)–Σ(5) dan fakta independensi ZFC sebagai wawasan matematis; bukan buku riset bbchallenge.</p>
<h4>Keterkaitan</h4>
<p>Memberikan ilustrasi konkret atas bukti asimtotik Subbab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira nilai S(5) atau S(6) cukup dicari dengan jalankan semua mesin selama 1 juta langkah (mesin yang henti bisa berjalan 47 juta langkah atau jauh lebih lama sebelum akhirnya berhenti!).</p>
</details>
<details>
<summary><h3>D. Keterkaitan Busy Beaver dengan Ketakterputusan Masalah Penghentian</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan ekuivalensi timbal balik antara mengetahui batas waktu penghentian S(n) dengan memutuskan HALT_TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan bahwa jika S(n) komputabel, maka HALT_TM jadi decidable, dan sebaliknya dengan oracle HALT_TM kita dapat menghitung S(n).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reduksi komputasional: algoritma penghitung S(n) memungkinkan simulasi berbatas S(|Q|) langkah untuk memutuskan HALT_TM</li>
<li>Konversi sembarang pasangan ⟨M, w⟩ jadi TM tanpa input M_w dengan n = |Q_M| + |w| + c keadaan</li>
<li>Arah balik: dengan oracle HALT_TM, cukup uji seluruh (4(n+1))^(2n) mesin n-keadaan dan jalankan yang berhenti</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi Busy Beaver S(n) berada tepat pada derajat Turing 0' (ekuivalen dengan HALT_TM): kemampuan menghitung S(n) setara dengan kemampuan memutuskan Masalah Penghentian (Radó 1962; Boolos et al. 2007 Ch. 4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika S(n) bisa dihitung tiap n: untuk uji apakah TM M (dengan k keadaan dan 2 simbol) henti pada w sepanjang m, gabungkan M dengan mesin penulis w berukuran m + c keadaan jadi M_w ber-k + m + c keadaan di pita kosong. Hitung T = S(k + m + c), lalu jalankan M_w tepat T langkah; jika belum henti sampai langkah T, dipastikan M(w) loop selamanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Andaikan konjektur matematika seperti Hipotesis Riemann atau Konjektur Goldbach dapat ditulis sebagai program TM 25-keadaan yang cari contoh penyangkal dan henti hanya jika menemukannya. Jika kita tahu nilai eksak BB(25), kita cukup jalankan program itu sebanyak BB(25) langkah untuk memutuskan kebenaran konjektur tersebut! Latihan: Tunjukkan cara menghitung Σ(n) tepat jika diberikan oracle untuk HALT_TM.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan fungsi Busy Beaver dengan derajat 0' dari Bab 15.C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman mengapa BB(n) untuk n kecil pun menyandikan masalah matematika terbuka.</p>
<h4>Kesalahan umum</h4>
<p>Lupa ukuran input w harus ditambahkan ke jumlah keadaan mesin gabungan M_w sebelum panggil S(n) pada pita kosong.</p>
</details>
<details>
<summary><h3>E. Kompleksitas Kolmogorov K(x) sebagai Fungsi Tak Komputabel (Ringkasan)</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan ukuran keacakan algoritmis string dan buktikan bahwa K(x) tak dapat dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan Kompleksitas Kolmogorov K(x) dan buktikan ketakkomputabelannya melalui paradoks Berry versi komputasional.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi Kompleksitas Kolmogorov (atau Solomonoff-Kolmogorov-Chaitin): K(x) = panjang program TM terpendek yang cetak x dan berhenti</li>
<li>Invariansi terhadap pemilihan bahasa/UTM hingga konstanta aditif: K_U(x) ≤ K_V(x) + c</li>
<li>Eksistensi string tak termampatkan (incompressible): mayoritas string panjang n punya K(x) ≥ n</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompleksitas Kolmogorov K(x) dari string x ialah panjang deskripsi TM terpendek ⟨M⟩ yang tanpa input beri x dan berhenti; K(x) tak komputabel dan invarian hingga konstanta aditif c (Kolmogorov 1965; Chaitin 1966; Sipser 2012 Ed. 3 §6.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan K(x) komputabel oleh TM. Untuk sembarang ambang N (misalnya N = 10⁹), bangun program P yang mengiterasi semua string x dalam urutan shortlex, menghitung K(x), dan henti dengan cetak x pertama yang memenuhi K(x) ≥ N. Panjang deskripsi ⟨P⟩ hanyalah c + log₂(N) bit; untuk N cukup besar berlaku c + log₂(N) &lt; N, hingga P cetak x dengan deskripsi lebih pendek daripada K(x) ≥ N — kontradiksi!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: String berisi satu juta angka '0' punya K(x) sangat kecil (cukup program perulangan singkat ~100 bit), sedang string acak murni satu juta bit punya K(x) ≈ 1.000.000 bit. Dengan prinsip sarang merpati, karena hanya ada 2ⁿ − 1 program berpanjang &lt; n, pasti ada minimal satu string panjang n yang tak bisa dikompresi sama sekali. Latihan: Tunjukkan mengapa himpunan {(x, k) | K(x) ≤ k} RE, sedang K(x) eksak tak komputabel.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan teoretis K(x) dan ketakkomputabelannya (termasuk kaitan konseptual dengan MIN_TM Bab 14.D); tak bahas teori informasi algoritmis lanjutan penuh.</p>
<h4>Keterkaitan</h4>
<p>Memperluas ide program minimal dari MIN_TM (Bab 14.D) ke string data dan menyiapkan pengantar Bilangan Omega Chaitin di Subbab 16.F.</p>
<h4>Kesalahan umum</h4>
<p>Mengira string yang tampak rumit seperti digit π (3,14159…) punya Kompleksitas Kolmogorov tinggi (digit π dapat dibangkitkan program pendek, hingga K(π_{1..n}) = O(log n)!).</p>
</details>
<details>
<summary><h3>F. Bilangan Omega Chaitin (Ω) sebagai Probabilitas Penghentian</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan konstanta riil Chaitin Ω yang menyandikan seluruh Masalah Penghentian ke dalam satu bilangan tak komputabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan probabilitas penghentian Ω Chaitin pada TM Universal bebas-prefiks dan jelaskan sifat algoritmisnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat bebas-prefiks (prefix-free / self-delimiting TM) agar deret Kraft konvergen ≤ 1</li>
<li>Definisi Ω = ∑_{p berhenti} 2^{-|p|} ∈ (0, 1)</li>
<li>Sifat menakjubkan: mengetahui N bit pertama Ω sudah cukup untuk memutuskan HALT_TM bagi semua program hingga panjang N!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstanta Chaitin Ω ialah bilangan riil di antara 0 dan 1 yang mewakili probabilitas bahwa program biner acak yang diberikan kepada TM Universal bebas-prefiks (prefix-free UTM) akan berhenti: Ω = ∑_{U(p) berhenti} 2^{-|p|} (Chaitin 1975, J. ACM 22(3):329–340; Calude 2002).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena kode program harus bebas-prefiks (tak ada program valid yang jadi awalan program valid lain), pertidaksamaan Kraft menjamin 0 &lt; Ω ≤ 1. Jika kita mengetahui N bit pertama dari representasi biner Ω (hingga tahu Ω hingga galat &lt; 2^{-N}), kita dapat jalankan semua program dovetailing hingga jumlah bobot 2^{-|p|} program yang sudah henti melebihi aproksimasi bawah Ω − 2^{-N}; pada titik itu, tiada lagi program berpanjang ≤ N mungkin henti di masa depan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila seorang matematikawan mengetahui 10.000 bit pertama konstanta Ω, ia bisa memutuskan semua masalah matematika yang dapat diformulasikan sebagai penghentian program di bawah 10.000 bit (termasuk Konjektur Goldbach atau Riemann!). Karena itulah bit-bit Ω sepenuhnya acak dan tak termampatkan (K(Ω_{1..n}) ≥ n − O(1)). Latihan: Mengapa TM standar tak bisa langsung memakai rumus ∑ 2^{-|p|} tanpa buat jumlahnya divergen?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual Ω Chaitin; menutup kelompok teori murni Bab 16 sebelum masuk ke dua bab aplikasi (Bab 17 dan 18).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan HALT_TM (Bab 8), Kompleksitas Kolmogorov (Subbab 16.E), dan batas komputabilitas dalam satu objek bilangan riil.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Ω bisa diaproksimasi seragam hingga presisi sebarang seperti π (Ω memang batas dari barisan komputabel naik Ω_t, namun laju konvergensinya lebih lambat dari fungsi komputabel mana pun—setara S(n)!).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi 1: Batas Verifikasi Perangkat Lunak, Analisis Statis, dan Kompilator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana ketakterputusan dan Teorema Rice membentuk desain nyata analisis statis kompilator, abstract interpretation, model checking, dan verifikasi terminasi.</p>
<details>
<summary><h3>A. Dampak A_TM dan Teorema Rice pada Deteksi Bug dan Keamanan Statis</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan konsekuensi langsung Teorema Rice terhadap alat pemindai kerentanan dan penganalisis kode statis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan mengapa masalah seperti deteksi pointer null, kebocoran memori, atau akses buffer di luar batas undecidable dan pilih pendekatan kompromi yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reduksi masalah keamanan (misalnya 'apakah baris ke-k pernah dieksekusi?') ke HALT_TM</li>
<li>Konsekuensi Teorema Rice pada sifat semantik program di bahasa Turing-complete</li>
<li>Trilema analisis statis: paling banyak dua tercapai bersamaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian besar sifat keamanan dan kebenaran semantik program (seperti bebas null-pointer dereference, bebas buffer overflow, atau ketercapaian pernyataan tertentu) tak terputuskan sebagai akibat langsung dari A_TM dan Teorema Rice (Rice 1953; Cousot &amp; Cousot 1977; Nielson, Nielson &amp; Hankin 1999 Ch. 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika penganalisis statis wajib selalu henti (terminating), ia tak dapat sekaligus sound (bebas false negative) dan complete (bebas false positive). Praktisnya verifikator keamanan seperti eBPF di kernel Linux melarang loop tak berbatas agar verifikasi selalu henti dan sound.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kode C 'if (f(x) == 0) *p = 1;', tentukan apakah '*p = 1' pernah dieksekusi setara dengan tahu apakah program f(x) henti mengembalikan 0. Oleh karena itu, penganalisis statis komersial seperti Coverity atau Clang Static Analyzer pilih pendekatan sound-with-warnings atau heuristic bug-finding. Latihan: Buktikan dengan reduksi dari HALT_TM bahwa masalah 'apakah variabel x pernah bernilai 0 pada eksekusi P' undecidable.</p>
<h4>Batas Cakupan</h4>
<p>implikasi teoretis undecidability bagi rekayasa perangkat lunak; tak bahas konfigurasi alat tertentu.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam pengantar Bab 8.E dan menyiapkan detail teknik analisis di Subbab 17.B–E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menambah aturan heuristik atau pembelajaran mesin akan buat alat analisis statis 100% sound dan 100% complete.</p>
</details>
<details>
<summary><h3>B. Analisis Jangkauan (Reachability), Dead-Code Elimination, dan Over-Approximation</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara kompilator lakukan optimasi kode mati dengan aproksimasi konservatif berbasis graf kontrol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan reachability semantik dari reachability sintaktik pada Control Flow Graph (CFG) dan jelaskan aturan aman dead-code elimination.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan unreachable code semantik vs unreachable code struktural pada Control Flow Graph</li>
<li>Teknik over-approximation pada cabang kondisional: mengasumsikan kedua cabang true dan false mungkin diambil</li>
<li>Mengapa over-approximation menjaga kebenaran semantik (soundness) optimasi kompilator</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penentuan apakah blok dasar pada program benar-benar dapat dieksekusi semantis (semantic reachability) tak terputuskan, hingga kompilator modern beroperasi pada Control Flow Graph (CFG) melalui over-approximation konservatif (Aho et al. 2006 Ed. 2 Ch. 9; Cooper &amp; Torczon 2011 Ch. 8–10).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Misalkan R_exact ialah himpunan blok yang benar-benar dapat dicapai pada eksekusi nyata. Kompilator menghitung R_approx ⊇ R_exact (superset aman) dengan memperlakukan setiap percabangan non-konstan sebagai mungkin-terambil, lalu hanya menghapus blok di luar R_approx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika ada kode 'if (collatz_stops(n)) dead_fn(); else ok();', kompilator tak tahu apakah collatz_stops(n) bisa bernilai false, hingga R_approx memasukkan kedua cabang dan tak berani menghapus 'dead_fn()'. Sebaliknya pada 'if (0) dead_fn();', konstanta 0 terdeteksi lokal hingga 'dead_fn()' aman dihapus. Latihan: Mengapa under-approximation (R_approx ⊆ R_exact) berbahaya jika dipakai untuk dead-code elimination?</p>
<h4>Batas Cakupan</h4>
<p>Membahas kompromi undecidability pada optimasi kompilator; tak mengulang algoritma parsing CFG dari Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan prinsip Subbab 17.A pada satu fase konkret di kompilator.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kompilator gagal mendeteksi kode mati di cabang kompleks karena kekurangan fitur, padahal itu ialah keharusan konservatif akibat undecidability.</p>
</details>
<details>
<summary><h3>C. Abstract Interpretation dan Pemisahan Domain Terputuskan vs. Tak Terputuskan</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan kerangka matematis Abstract Interpretation (Cousot &amp; Cousot 1977) untuk menyiasati undecidability sistematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan konsep domain abstrak, pasangan Galois (α, γ), dan operator pelebaran (widening) untuk menjamin terminasi analisis statis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ide dasar Abstract Interpretation: mengeksekusi program di atas domain abstrak berhingga/bertinggi-hingga alih-alih domain konkret ℤ</li>
<li>Pasangan Galois: fungsi abstraksi α dan fungsi konkretisasi γ</li>
<li>Contoh domain abstrak: domain tanda {⊥, −, 0, +, ⊤} dan domain interval [a, b]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Abstract Interpretation (Cousot &amp; Cousot 1977, POPL '77:238–252) menyediakan teori formal untuk mengaproksimasi semantik program sound dengan mengganti domain konkret tak terhingga oleh domain abstrak terstruktur hingga analisis aliran data jadi decidable dan selalu berhenti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk domain interval [l, u] yang punya rantai naik tak terhingga (seperti [0, 1] ⊂ [0, 2] ⊂ [0, 3] ⊂ …), operator widening (∇) mempercepat lompatan batas ke +∞ atau −∞ setelah ambang iterasi tertentu agar perhitungan fixed-point selalu henti dalam waktu terhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada loop 'x = 0; while (x &lt; 100) x = x + 1;', domain tanda langsung simpulkan x ∈ {0, +} = ≥0 hanya dalam 2 iterasi tanpa perlu meniru 100 putaran loop konkret; dengan widening pada domain interval, batas atas yang terus tumbuh dilompatkan ke [0, +∞] lalu dipotong oleh kondisi x &lt; 100 jadi [0, 100]. Latihan: Evaluasi operasi abstrak (+) + (−) pada domain tanda {⊥, −, 0, +, ⊤}.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual Abstract Interpretation sebagai solusi praktis atas Teorema Rice; tak bahas konstruksi kisi poliedra kompleks.</p>
<h4>Keterkaitan</h4>
<p>Menjawab tantangan undecidability dari Subbab 17.A–B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira domain abstrak berhingga selalu bebas false positive (presisi sengaja dikorbankan di titik gabungan seperti ⊤ agar analisis tetap decidable).</p>
</details>
<details>
<summary><h3>D. Model Checking pada Sistem Terhingga vs. Sistem Keadaan Tak Terhingga</h3></summary>
<p><strong>Catatan:</strong> Membandingkan verifikasi otomatis lengkap pada sistem berkeadaan berhingga dengan sistem tak hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan mengapa model checking LTL/CTL pada sistem transisi berhingga selalu decidable, sedang pada sistem dengan dua atau lebih counter tak berbatas (Minsky machine) jadi undecidable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model checking sistem berhingga: verifikasi properti LTL/CTL selalu decidable</li>
<li>Alasan teoretis: ruang keadaan berhingga mereduksi keterjangkauan ke graf berhingga (mirip E_DFA Bab 5.C)</li>
<li>Sistem keadaan tak hingga: Mesin Counter (Minsky 1961/1967) dengan ≥ 2 counter tak berbatas ekuivalen dengan TM!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model checking atas logika temporal (LTL/CTL) pada sistem transisi berkeadaan berhingga decidable (Clarke, Emerson &amp; Sistla 1986; Baier &amp; Katoen 2008 Ch. 2–5), sedang verifikasi keterjangkauan pada sistem dengan dua atau lebih counter tak berbatas (Mesin Minsky) tak terputuskan (Minsky 1961, Ann. Math. 74:437–455).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mesin 2-counter Minsky hanya punya instruksi tambah-satu (INC), kurang-satu-dan-lompat-bila-nol (JZDEC), namun sudah Turing-complete (dapat meniru pita TM sebagai dua bilangan 2ᵃ3ᵇ). Akibatnya setiap masalah verifikasi protokol yang mampu meniru dua counter atau dua antrean FIFO tak batas langsung jadi undecidable.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Verifikator protokol perangkat keras (seperti SPIN atau NuSMV) memodelkan buffer berukuran tetap (misalnya 8 slot), hingga total keadaan berhingga dan verifikasi bebas deadlock pasti berhenti. Sebaliknya jika dua proses berkomunikasi lewat dua kanal FIFO tak batas (Communicating Finite State Machines, Brand &amp; Zafiropulo 1983), masalah keterjangkauan deadlock berubah jadi undecidable. Latihan: Mengapa sistem dengan hanya SATU counter tak berbatas tetap punya masalah keterjangkauan yang decidable?</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas decidability pada model checking; tak bahas algoritma optimasi BDD/SAT-based bounded model checking (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan E_DFA (Bab 5.C) dan LBA (Bab 10.E) ke verifikasi perangkat keras dan protokol terdistribusi.</p>
<h4>Kesalahan umum</h4>
<p>Mengira model checking gagal karena 'state explosion' saja (state explosion ialah masalah kompleksitas waktu/ruang pada sistem berhingga, sedang sistem 2-counter memang undecidable fundamental).</p>
</details>
<details>
<summary><h3>E. Verifikasi Terminasi Program dan Pembuatan Ranking Function</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan metode formal pembuktian terminasi pada program nyata meski HALT_TM undecidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu susun fungsi peringkat (ranking function / variant) ke himpunan terurut baik untuk buktikan penghentian loop formal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Strategi buktikan terminasi untuk program spesifik meski masalah umum HALT_TM undecidable</li>
<li>Definisi himpunan terurut baik: tiada rantai turun tak hingga</li>
<li>Syarat Ranking Function f: State → ℕ: bernilai ≥ 0 pada invarian loop dan turun ketat (f(s') &lt; f(s)) di tiap iterasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Meskipun tiada algoritma universal untuk memutuskan terminasi semua program (HALT_TM), terminasi program spesifik bisa dibuktikan memakai Ranking Function yang memetakan keadaan program ke himpunan terurut baik (Floyd 1967, Proc. Symp. Appl. Math. 19:19–32; Cook, Podelski &amp; Rybalchenko 2011, CACM 54(5):88–98).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk loop while(B) S dengan invarian I, fungsi peringkat V(s) ∈ ℕ buktikan penghentian jika memenuhi dua kondisi: (1) I ∧ B ⇒ V(s) ≥ 0, dan (2) setiap eksekusi badan S membawa keadaan s ke s' dengan V(s') ≤ V(s) − 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada algoritma Euclid cari FPB(a, b) dengan a, b &gt; 0 ('while (b != 0) { t = b; b = a % b; a = t; }'), pilih ranking function V(a, b) = b. Karena a mod b &lt; b tiap b &gt; 0 dan b ≥ 0, nilai b selalu turun ketat di dalam ℕ hingga loop dijamin berhenti! Latihan: Tentukan ranking function untuk buktikan terminasi loop berpasangan 'while (x &gt; 0 &amp;&amp; y &gt; 0) { if (cond) x--; else { x = y; y--; } }' memakai pasangan leksikografis (y, x) ∈ ℕ × ℕ.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 17 dengan teknik pembuktian terminasi praktis (Floyd-Hoare) sebagai jawaban rekayasa atas HALT_TM.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 8.E dan Subbab 17.A–D dengan metode pembuktian positif yang konstruktif.</p>
<h4>Kesalahan umum</h4>
<p>Memilih ranking function di atas bilangan bulat ℤ atau bilangan riil ℝ₊ tanpa batas bawah nol (bilangan riil positif 1, 1/2, 1/4, … dapat turun terus tanpa pernah mencapai nol!).</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi 2: Teori Sistem Formal, Logika Predikat, dan Entscheidungsproblem</h2></summary>
<p><strong>Catatan:</strong> Bab ini kembali ke akar matematis teori komputabilitas: bagaimana TM memecahkan Entscheidungsproblem Hilbert, terhubung ke Teorema Ketidaklengkapan Gödel, aljabar, dan sistem dinamik sederhana.</p>
<details>
<summary><h3>A. Entscheidungsproblem Hilbert-Ackermann dan Kontribusi Turing (1936)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan latar belakang sejarah masalah keputusan logika yang melahirkan ilmu komputer modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu rumuskan Entscheidungsproblem (1928) dan jelaskan mengapa formalisasi algoritma oleh Church dan Turing diperlukan untuk menjawabnya negatif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pertanyaan Hilbert &amp; Ackermann (1928): apakah ada prosedur mekanis untuk memutuskan validitas sembarang kalimat Logika Orde Pertama (FOL)?</li>
<li>Mengapa jawaban YA tak perlu definisi formal algoritma, tetapi jawaban TIDAK mutlak memerlukannya</li>
<li>Solusi paralel tahun 1936: Alonzo Church (λ-kalkulus) dan Alan Turing (Mesin Turing / a-machine)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Entscheidungsproblem ('masalah keputusan'), dirumuskan oleh David Hilbert dan Wilhelm Ackermann (1928), menanyakan apakah ada algoritma yang tentukan apakah sembarang pernyataan Logika Predikat Orde Pertama (FOL) bernilai valid universal (dapat dibuktikan dari aksioma logika); masalah ini dijawab negatif oleh Church (1936) dan Turing (1936, Proc. LMS s2-42(1):230–265).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk buktikan tiada algoritma yang dapat memutuskan FOL, para ahli logika harus terlebih dahulu rumuskan apa itu 'algoritma'—yang melahirkan model λ-kalkulus dan TM serta Tesis Church-Turing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Logika Proposisional (tanpa kuantor ∀/∃), validitas tetap decidable lewat tabel kebenaran (2ⁿ baris). Namun begitu kuantor dan predikat biner P(x, y) ditambahkan di Logika Orde Pertama, ruang interpretasinya bisa tak terhingga hingga tabel kebenaran gagal dan butuh prosedur mekanis—yang terbukti mustahil. Latihan: Jelaskan perbedaan mendasar antara keterbuktian di Logika Proposisional vs Logika Predikat Orde Pertama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sejarah dan rumusan Entscheidungsproblem; mekanisme teknis reduksinya diuraikan pada Subbab 18.B.</p>
<h4>Keterkaitan</h4>
<p>Menutup lingkaran sejarah yang dibuka di Bab 1.A dan Bab 3.D–E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan Entscheidungsproblem dengan Teorema Ketidaklengkapan Gödel (Gödel 1931 bahas ketidaklengkapan teori aritmetika Peano, sedang Entscheidungsproblem bahas ketakterputusan validitas logika orde pertama murni).</p>
</details>
<details>
<summary><h3>B. Reduksi A_TM ke Validitas Logika Predikat Orde Pertama (Teorema Church-Turing)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan sketsa reduksi eksplisit dari TM ke rumus Logika Predikat Orde Pertama (FOL).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguraikan struktur kalimat FOL φ_{M,w} hingga φ_{M,w} valid logika iff M terima w.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Strategi penyandian TM M pada w jadi rumus implikasi FOL: (Aksioma_Awal ∧ Aksioma_Transisi) → Kondisi_Terima</li>
<li>Predikat keadaan dan pita: misalnya Q_q(t, h) untuk keadaan dan posisi kepala pada waktu t, serta S_a(t, p) untuk isi sel p pada waktu t</li>
<li>Penggunaan fungsi suksesor s(x) atas bilangan asli abstrak untuk memodelkan waktu dan indeks pita</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketakterputusan Logika Predikat Orde Pertama (Teorema Church-Turing, 1936) dibuktikan dengan mereduksi A_TM (atau HALT_TM) ke masalah validitas rumus FOL φ_{M,w} (Boolos, Burgess &amp; Jeffrey 2007 Ed. 5 Ch. 11; Turing 1936 §11).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus φ_{M,w} berbentuk Konjungsi(Awal ∧ Transisi_δ ∧ Bingkai_Tidak_Berubah) → ∃t (keadaan pada waktu t ialah q_accept). Dalam setiap model (termasuk model standar ℕ), premis memaksa predikat meniru M pada w benar; jadi φ_{M,w} benar di SEMUA interpretasi (valid) iff M benar-benar terima w.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk menyandikan aturan δ(q₀, 1) = (q₁, 0, R), kita tulis rumus berkuantor universal ∀t ∀p (Q_{q₀}(t, p) ∧ S₁(t, p)) → (Q_{q₁}(s(t), s(p)) ∧ S₀(s(t), p)). Jika model memenuhi semua aksioma transisi namun M tak pernah mencapai q_accept, maka interpretasi standar ℕ memalsukan implikasi φ_{M,w}. Latihan: Mengapa dalam rumus φ_{M,w} wajib ditambahkan 'frame axioms' yang nyatakan isi sel p' ≠ p tetap sama dari waktu t ke s(t)?</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan sketsa konseptual reduksi TM ke FOL tanpa turunkan puluhan aksioma sintaksis lengkap.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan metode reduksi Bab 9 ke logika matematika (Subbab 18.A).</p>
<h4>Kesalahan umum</h4>
<p>Mengira rumus φ_{M,w} harus memakai simbol aritmetika Peano lengkap (penjumlahan + dan perkalian ×); cukup fungsi suksesor s(x) dan relasi posisi.</p>
</details>
<details>
<summary><h3>C. Sketsa Hubungan Teorema Ketidaklengkapan Gödel Pertama dengan Halting Problem</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan batas pembuktian dalam sistem aksioma matematika dengan batas komputasi TM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu buktikan versi komputasional Teorema Ketidaklengkapan Gödel Pertama memakai ketakterputusan Ā_TM (atau HALT_TM).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi sistem formal yang konsisten, sound, dan efektif (himpunan bukti dapat dicek oleh TM)</li>
<li>Fakta kunci: himpunan semua teorema yang bisa dibuktikan dalam sistem formal F RE (enumerable)!</li>
<li>Jika F lengkap (dapat buktikan φ atau ¬φ tiap pernyataan 'M tak henti pada w'), maka ¬HALT_TM jadi RE — kontradiksi!</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Ketidaklengkapan Gödel Pertama (Gödel 1931) nyatakan bahwa setiap sistem aksioma formal F yang konsisten, efektif (verifikator buktinya ialah algoritma), dan cukup kuat untuk menyandikan aritmetika dasar atau komputasi TM pasti tak lengkap: ada pernyataan benar yang tak terbukti maupun disangkal di dalam F (Sipser 2012 Ed. 3 Teorema 6.13; Kleene 1952).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan F lengkap dan sound terhadap pernyataan penghentian TM. Karena verifikasi bukti ialah prosedur efektif, kita dapat mengenumerasi semua teorema F dan menyaring pernyataan berbentuk 'M tak henti pada w'. Jika setiap pernyataan benar jenis ini terbukti di F, maka ¬HALT_TM ∈ RE — bertentangan dengan hasil Bab 8.D (¬HALT_TM ∉ RE)!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika seseorang mengklaim telah menemukan sistem aksioma matematika sempurna ZFC+ yang bisa buktikan semua kebenaran teori bilangan, kita dapat membangun satu TM spesifik (seperti mesin pencari kontradiksi ZFC+ atau mesin Collatz tertentu) yang kenyataannya berjalan selamanya, namun ZFC+ tak sanggup buktikan bahwa mesin itu berjalan selamanya! Latihan: Mengapa himpunan pernyataan 'M henti pada w' yang benar SELALU bisa dibuktikan dalam sistem aritmetika dasar, berbeda dengan 'M tak henti pada w'?</p>
<h4>Batas Cakupan</h4>
<p>bukti komputasional Teorema Ketidaklengkapan Pertama melalui ¬HALT_TM; detail pengodean Gödel aritmetika murni dan Teorema Kedua disinggung ringkas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8.D (¬HALT_TM ∉ RE) dan Bab 16.C (independen ZFC pada BB(745)) dengan logika matematika.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Teorema Gödel berarti 'ada kebenaran yang tak bisa dipikirkan manusia', padahal maknanya spesifik tentang sistem aksioma formal yang efektif dan konsisten.</p>
</details>
<details>
<summary><h3>D. Sistem Penulisan Ulang (String Rewriting) dan Ketidakputusan dalam Aljabar</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan perluasan ketakterputusan dari sistem Semi-Thue ke aljabar grup abstrak dan persamaan kata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan perbedaan Word Problem pada semigrup (Post-Markov) dengan Word Problem pada Grup berpenyajian hingga (Teorema Novikov-Boone) serta relevansinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dari sistem Semi-Thue (Bab 13.D) ke penyajian semigrup ⟨S | R⟩ dengan relasi simetris u = v</li>
<li>Word Problem untuk Grup (Dehn 1911): diberikan kata w atas generator dan inversnya, apakah w = 1 di grup G?</li>
<li>Teorema Novikov (1955) &amp; Boone (1958): ada grup berpenyajian hingga dengan Word Problem undecidable</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam aljabar abstrak, Word Problem untuk Semigrup berpenyajian hingga terbukti undecidable oleh Post (1947) dan Markov (1947), dan masalah jauh lebih sulit yaitu Word Problem untuk Grup berpenyajian hingga (Dehn 1911) dibuktikan undecidable oleh Pyotr Novikov (1955) dan William Boone (1958) (Rotman 1995 Ch. 12; Hopcroft et al. 2007 Ed. 3 §9.4).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyajian grup ⟨X | R⟩ mengizinkan invers g⁻¹ tiap generator g ∈ X, hingga setiap langkah transformasi dapat dibalik (reversible). Keberhasilan Boone dan Novikov ialah susun relasi grup yang meniru TM tanpa membiarkan jalur invers menciptakan 'pintasan palsu' ke identitas 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada grup sederhana ⟨a, b | aba⁻¹b⁻¹ = 1⟩ (grup abelian bebas ℤ²), Word Problem mudah decidable (cukup hitung jumlah total a dan b). Namun hanya dengan tambah beberapa relasi penyandian TM, ada grup berpenyajian hingga dengan ~10–20 relasi di mana tiada algoritma yang bisa tentukan apakah kata menyederhana jadi 1! Latihan: Mengapa pembalikan langkah (invers g⁻¹) buat penyandian TM ke grup jauh lebih rumit daripada ke sistem Semi-Thue searah?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan sejarah dan pernyataan Teorema Novikov-Boone; konstruksi aljabar mesin Brittons Lemma tak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 13.D (Semi-Thue) ke cabang aljabar dan topologi.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua grup berpenyajian hingga punya Word Problem yang decidable karena grup berhingga atau grup abelian sangat mudah disederhanakan.</p>
</details>
<details>
<summary><h3>E. Komputabilitas dalam Sistem Dinamik dan Cellular Automata (Rule 110)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa sistem fisik dan automata seluler sangat sederhana pun dapat Turing-complete dan punya masalah prediksi undecidable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan konsep Cellular Automaton 1D, Turing-completeness Rule 110 (Cook 2004), serta ketakterputusan prediksi jangka panjangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi 1D Elementary Cellular Automaton (ECA): pita sel biner tak hingga dan aturan transisi tetangga 3-sel (2⁸ = 256 aturan)</li>
<li>Game of Life Conway (2D) dan Elementary CA Rule 110 (Wolfram 1983; Matthew Cook 2004, Complex Systems 15:1–40)</li>
<li>Mekanisme simulasi sistem Tag Siklik oleh Rule 110 melalui struktur glider dan latar periodik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sistem dinamik diskret yang sangat sederhana seperti Game of Life 2D (Conway 1970) maupun Elementary Cellular Automaton 1D Rule 110 (dibuktikan oleh Matthew Cook 2004, Complex Systems 15(1):1–40) universal (Turing-complete), hingga masalah prediksi perilaku jangka panjangnya undecidable.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rule 110 hanya bergantung pada 3 sel (kiri, tengah, kanan) dengan aturan pembaruan biner 01101110₂. Cook buktikan TM → Sistem Tag 2 → Sistem Tag Siklik → benturan partikel (glider) di atas latar periodik selebar 14 sel pada Rule 110.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan konfigurasi awal berhingga pada latar periodik Rule 110, pertanyaan 'apakah sel pusat akan pernah jadi bernilai 1 di masa depan?' tak terputuskan oleh algoritma apa pun, karena menjawabnya setara dengan putuskan apakah Sistem Tag Siklik (dan TM yang disimulasikannya) berhenti! Latihan: Bandingkan sifat decidability masalah prediksi pada 1D CA dengan kondisi batas periodik berhingga vs pita tak hingga.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Turing-completeness dan undecidability dalam Cellular Automata (Rule 110 &amp; Game of Life); tak bahas dinamika sistem kontinu.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 18 dengan tunjukkan batas komputabilitas Turing muncul alami di fisika komputasional dan sistem kompleks.</p>
<h4>Kesalahan umum</h4>
<p>Mengira universalitas komputasi menuntut rangkaian gerbang logika kompleks atau CPU modern (satu aturan lokal 3-bit Rule 110 sudah cukup!).</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Akhir: Peta Decidability dan Jembatan ke Kompleksitas (Buku 15)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta kelas bahasa dan teknik pembuktian ketakterputusan dalam Buku 14 serta membuka pintu langsung menuju Teori Kompleksitas (Buku 15).</p>
<details>
<summary><h3>A. Peta Komprehensif Kelas Bahasa: Regular ⊂ DCFL ⊂ CFL ⊂ CSL ⊂ R ⊂ RE ⊂ Σ*</h3></summary>
<p><strong>Catatan:</strong> Menyusun peta taksonomi lengkap seluruh kelas bahasa formal dari Buku 12 hingga Buku 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menempatkan bahasa contoh dan masalah keputusan kunci ke dalam rantai inklusi ketat dari Reguler hingga 𝒫(Σ*) dan Hierarki Aritmetika.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rantai inklusi ketat lengkap: REG ⊂ DCFL ⊂ CFL ⊂ CSL (LBA) ⊂ R (Decidable) ⊂ RE (Turing-Recognizable) ⊂ 𝒫(Σ*)</li>
<li>Bahasa pemisah di tiap batas: {0ⁿ1ⁿ} (DCFL\REG), {ww^R} (CFL\DCFL), {aⁿbⁿcⁿ} (CSL\CFL), bahasa hasil diagonalisasi berbatas waktu (R\CSL), A_TM (RE\R), Ā_TM (co-RE\R), dan EQ_TM (luar RE∪co-RE)</li>
<li>Perbandingan mesin pengenal dan tata bahasa di setiap lapisan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh lanskap teori bahasa formal dan komputabilitas membentuk rantai inklusi ketat REG ⊂ DCFL ⊂ CFL ⊂ CSL ⊂ R ⊂ RE ⊂ 𝒫(Σ*) (Sipser 2012 Ed. 3 Bab 1–5; Hopcroft et al. 2007 Ed. 3 §9.3).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap batas pemisah didukung bukti konkret: {0ⁿ1ⁿ} memisahkan REG dari DCFL; {ww^R} memisahkan DCFL dari CFL; {aⁿbⁿcⁿ} memisahkan CFL dari CSL; bahasa diagonalisasi kompleksitas eksponensial ganda memisahkan CSL dari R; A_TM memisahkan R dari RE; dan Ā_TM serta EQ_TM buktikan keberadaan bahasa di luar RE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan bahasa L = {⟨M⟩ | M ialah DFA dengan L(M) = ∅}, walau deskripsinya menyebut DFA, bahasa pengodean ini bukan hanya decidable—kita bahkan perlu cek struktur graf DFA hingga E_DFA ∈ R. Sebaliknya E_TM berada di co-RE \ R. Latihan: Tempatkan masing-masing bahasa berikut pada lapisan terkecil yang tepat: (1) {aⁿbⁿcⁿ}, (2) A_CFG, (3) A_TM, (4) EQ_TM.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis akhir klasifikasi komputabilitas; subdivisi di dalam kelas R berdasar waktu/ruang (P, NP, PSPACE) di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh alur Buku 12, Buku 13, dan Bab 1–18 Buku 14.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan E_DFA atau A_CFG sebagai bahasa reguler hanya karena kedua masalah itu decidable (bahasa bisa sangat sulit struktur namun tetap decidable di kelas R).</p>
</details>
<details>
<summary><h3>B. Panduan Strategis Memilih Teknik Bukti: Diagonalisasi, ≤_m, Rice, PCP, atau Rekursi</h3></summary>
<p><strong>Catatan:</strong> Memberikan pohon keputusan praktis bagi pembaca untuk pilih metode pembuktian yang paling tepat pada soal baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi karakter masalah keputusan baru dan pilih strategi pembuktian paling ringkas (Decidable vs Rice vs ≤_m vs PCP/Sejarah Komputasi vs Teorema Rekursi).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah 1: Cek apakah masalah bisa diputuskan (apakah ada batas langkah, batas panjang string, atau graf berhingga?)</li>
<li>Langkah 2: Jika tampak undecidable dan berbentuk properti bahasa L(M), cek dua syarat Teorema Rice (dan Rice-Shapiro untuk RE)</li>
<li>Langkah 3: Jika properti bukan semantik (misal jumlah langkah/keadaan atau dua mesin), gunakan reduksi pemetaan ≤_m dari A_TM / Ā_TM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan teknik pembuktian bergantung pada struktur objek masalah: masalah properti bahasa tunggal paling cepat diselesaikan dengan Teorema Rice/Rice-Shapiro, masalah tata bahasa dengan PCP atau sejarah komputasi, dan masalah ukuran deskripsi dengan Teorema Rekursi (Sipser 2012 Ed. 3 Bab 4–6).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan keputusan: (1) Batas waktu/ruang tetap ⇒ Decidable; (2) Properti hanya bergantung pada L(M) ⇒ Teorema Rice; (3) Masalah melibatkan perilaku internal TM/2 mesin ⇒ Reduksi ≤_m dari A_TM atau Ā_TM; (4) Masalah CFG/LBA ⇒ PCP atau Sejarah Komputasi; (5) Melibatkan |⟨M⟩| minimal ⇒ Teorema Rekursi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan masalah P = {⟨M⟩ | M terima minimal satu string palindrom}. Karena ini properti murni L(M) (L(M) ∩ PAL ≠ ∅), non-trivial (M_∅ tak punya, M_Σ* punya), langsung pakai Teorema Rice dalam 4 kalimat! Sebaliknya untuk P' = {⟨M⟩ | M pernah tulis simbol 'a' pada ε}, itu perilaku internal (bukan L(M)), hingga wajib pakai reduksi langsung A_TM ≤_m P'. Latihan: Tentukan teknik terbaik untuk buktikan {⟨M⟩ | M henti pada paling sedikit satu masukan} ∈ RE \ R.</p>
<h4>Batas Cakupan</h4>
<p>Panduan taktis pembuktian komputabilitas Buku 14; teknik reduksi berbatas waktu polinomial untuk NP-completeness di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh metode bukti dari Bab 5–16 ke dalam satu kerangka operasional.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan reduksi A_TM manual yang panjang padahal Teorema Rice berlaku langsung, atau sebaliknya memaksakan Teorema Rice pada masalah sintaksis.</p>
</details>
<details>
<summary><h3>C. Dari Komputabilitas ('Apakah Mungkin?') ke Kompleksitas ('Seberapa Cepat/Hemat?')</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pergeseran paradigma dari teori decidability (Buku 14) menuju teori kompleksitas komputasi (Buku 15).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu jelaskan keterbatasan teori decidability dalam membedakan algoritma efisien dan tak efisien, serta rumuskan ukuran waktu t(n) dan ruang s(n).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan kelas R: masalah decidable seperti A_LBA atau catur tergeneralisasi bisa butuh waktu eksponensial tak layak pakai</li>
<li>Pergeseran pertanyaan: dari 'Apakah ada TM yang berhenti?' jadi 'Berapa langkah T(n) dan sel pita S(n) perlu?'</li>
<li>Contoh kontras di dalam kelas R: A_DFA (waktu linier) vs E_LBA/A_LBA (ruang linier, waktu eksponensial)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teori komputabilitas menjawab pertanyaan biner 'apakah masalah punya algoritma yang selalu berhenti?' (kelas R), sedang teori kompleksitas komputasi membagi kelas R lanjut berdasar konsumsi sumber daya waktu dan ruang sebagai fungsi dari panjang input n = |w| (Sipser 2012 Ed. 3 §7.1; Arora &amp; Barak 2009 Ch. 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dua masalah yang sama-sama berada di kelas R bisa berbeda jauh: menguji keanggotaan DFA hanya perlu |w| langkah pada DTM, sedang mensimulasikan LBA pada panjang n bisa perlu hingga |Q| · n · |Γ|ⁿ langkah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Permainan catur pada papan n × n tergeneralisasi sepenuhnya decidable (pohon permainannya berhingga jika aturan repetisi langkah diterapkan), namun jumlah keadaannya tumbuh eksponensial hingga mustahil dipecahkan dengan brute force. Oleh karena itu, Buku 15 akan memecah kelas R jadi kelas-kelas seperti P, NP, dan PSPACE. Latihan: Jelaskan mengapa dalam simulasi multi-pita ke pita-tunggal (Bab 2.A), ekuivalensi decidability tetap terjaga tetapi biaya waktunya membesar kuadratik.</p>
<h4>Batas Cakupan</h4>
<p>Menjembatani konseptual menuju Buku 15; tak rumuskan formal kelas P, NP, NP-complete, atau Cook-Levin (ranah Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti Bab 10.E dan jadi transisi langsung ke Subbab 19.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua masalah di kelas R ('decidable') otomatis mudah atau cepat diselesaikan oleh komputer nyata.</p>
</details>
<details>
<summary><h3>D. Mesin Turing Berbatas Waktu dan Ruang sebagai Dasar Buku 15</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan definisi minimal fungsi waktu TIME(t(n)) dan ruang SPACE(s(n)) pada TM sebagai pengantar langsung Buku 15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan definisi ukuran langkah T_M(n) dan ruang pita S_M(n) untuk TM deterministik dan nondeterministik sebagai bekal awal Buku 15.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi waktu lari terburuk t_M(n): jumlah langkah maksimum pada semua string panjang n</li>
<li>Definisi ruang pita terpakai s_M(n): jumlah sel pita maksimum yang disentuh kepala pada panjang n</li>
<li>Pengukuran waktu dan ruang pada NTM (panjang cabang terpanjang / ruang maksimum di cabang mana pun)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk decider M, kompleksitas waktunya t_M: ℕ → ℕ ialah jumlah langkah maksimum yang diambil M pada sembarang input panjang n, sedang kompleksitas ruangnya s_M(n) ialah jumlah sel pita berbeda maksimum yang dikunjungi M (Sipser 2012 Ed. 3 Definisi 7.1 &amp; §8.1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelas waktu TIME(t(n)) dan kelas ruang SPACE(s(n)) dibentuk dari bahasa-bahasa yang diputuskan oleh TM dalam batas t(n) atau s(n); definisi formal kelas polinomial P = ⋃_k TIME(nᵏ), NP, dan reduksi waktu polinomial ≤_P jadi fokus utama Buku 15.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: TM pendeteksi palindrom dengan satu pita lakukan gerakan bolak-balik sejauh n, n−2, n−4, … sel, hingga menghabiskan O(n²) langkah dan O(n) sel pita; dengan dua pita (Bab 2.A), waktu lari turun jadi O(n) langkah. Latihan: Hitung perkiraan jumlah langkah TM 1-pita pada panjang n = 10 untuk mesin pencocok {0ⁿ1ⁿ} dengan strategi coret bolak-balik.</p>
<h4>Batas Cakupan</h4>
<p>Hanya rumuskan ukuran dasar T(n) dan S(n) pada TM sebagai jembatan ke Buku 15; TIDAK bahas detail P, NP, NP-complete, SAT, Clique, atau Cook-Levin (dibahas lengkap di Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan model 7-tupel Bab 1 dan varian multi-pita Bab 2 ke awal Buku 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kompleksitas waktu NTM dihitung dengan menjumlahkan semua langkah di seluruh cabang pohon komputasi (padahal diukur dari cabang terpanjang pada komputasi yang berhenti).</p>
</details>
<details>
<summary><h3>E. Proyek Kapstone: Membangun Simulator TM Universal dan Verifikator Reduksi</h3></summary>
<p><strong>Catatan:</strong> Menyatukan pemahaman teori ke dalam desain proyek perangkat lunak simulator TM deterministik/nondeterministik dan penguji kasus uji reduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang spesifikasi arsitektur simulator TM (7-tupel, pelacak konfigurasi, batas langkah timeout) dan menguji reduksi A_TM ke HALT_TM maupun instance PCP kecil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen 1: Parser dan validator 7-tupel TM (memeriksa ␣ ∉ Σ, q_accept ≠ q_reject, determinisme δ)</li>
<li>Komponen 2: Eksekutor bertahap dengan pelacak jejak konfigurasi uqv dan batas langkah aman</li>
<li>Komponen 3: Modul generator reduksi otomatis (ubah deskripsi M jadi M' untuk A_TM ≤_m HALT_TM dan M₁ untuk E_TM)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Proyek kapstone mengintegrasikan teori komputabilitas jadi simulator TM Universal fungsional (lengkap dengan pelacakan konfigurasi dan transformator kode mesin) guna memverifikasi empiris konstruksi reduksi tanpa melanggar batas decidability (Sipser 2012 Ed. 3 Bab 3–5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simulator terapkan relasi transisi C_i ⊢ C_{i+1} hingga mencapai q_accept, q_reject, atau batas langkah T_max (mencegah proses komputer nyata menggantung akibat infinite loop, mengilustrasikan mengapa decider umum HALT_TM tak ada).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengguna memasukkan deskripsi TM M yang memutuskan {0ⁿ1ⁿ} dan w = '0011', simulator cetak jejak konfigurasi hingga q_accept dalam 18 langkah; lalu modul transformator ubah M jadi M' (mengalihkan q_reject ke q_loop) dan mengonfirmasi bahwa pada w = '010', M henti tolak sedang M' menyentuh T_max dalam loop. Latihan: Implementasikan modul generator domino MPCP (Subbab 12.B) untuk TM 3-keadaan dan verifikasi kecocokan domino berurutan pada yang diterima.</p>
<h4>Batas Cakupan</h4>
<p>Proyek integrasi akhir tingkat arsitektur perangkat lunak pendidikan; tak bahas optimasi kompleksitas asimtotik (Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian 19 Bab Buku 14 dengan sintesis teori dan praktik.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pemasangan batas langkah T_max pada simulator ubah masalah HALT_TM jadi decidable (T_max hanya ubah pertanyaan jadi 'apakah M henti dalam ≤ T_max langkah?', bukan masalah penghentian umum).</p>
</details>
</details>
