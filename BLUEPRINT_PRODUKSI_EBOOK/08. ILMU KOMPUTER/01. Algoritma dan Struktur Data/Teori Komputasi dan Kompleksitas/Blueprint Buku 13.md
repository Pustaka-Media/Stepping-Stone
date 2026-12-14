<h1>CFG dan Parsing: LL dan LR</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> CFG (grammar, derivasi, parse tree, ambiguitas; parsing: LL, LR, SLR, LALR); aplikasi (compiler parser, DSL). TIDAK membahas otomata (dibahas di Buku 12)</p>

<details>
<summary><h2>Bab 1: Fondasi Tata Bahasa Bebas Konteks (CFG)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan CFG G = (V, T, P, S), derivasi, pohon parse, BNF/EBNF, serta batas cakupan Buku 13 dibanding Buku 12 dan 14.</p>
<details>
<summary><h3>A. Definisi Formal CFG: 4-Tupel G = (V, T, P, S) dan Konvensi Notasi</h3></summary>
<p><strong>Catatan:</strong> Menetapkan komponen CFG dan notasi variabel serta terminal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan V, T, P, dan S dalam CFG.</p>
<h4>Poin bahasan</h4>
<ul>
<li>G = (V, T, P, S), dengan V ∩ T = ∅ dan S ∈ V.</li>
<li>Produksi berbentuk A → α, dengan A ∈ V tunggal dan α ∈ (V ∪ T)*.</li>
<li>Konvensi: huruf kapital (A, B, S) untuk variabel; huruf kecil/angka (a, b, id) untuk terminal; α, β, γ untuk string campuran.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Introduction to Automata Theory, Languages, and Computation, Ed. 3, ISBN 978-0321455369) Bab 5 §5.1.1–5.1.2; Sipser (2012, Introduction to the Theory of Computation, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 (Definisi 2.2).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFG adalah 4-tupel G = (V, T, P, S): V himpunan berhingga variabel (non-terminal), T himpunan berhingga terminal dengan V ∩ T = ∅, P ⊆ V × (V ∪ T)* himpunan berhingga produksi, dan S ∈ V simbol awal. Notasi A → α₁ | α₂ merangkum produksi dengan ruas kiri A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Simbol pada ruas kiri '→' membentuk V. 2) Simbol selain variabel dan ε membentuk T. 3) Tetapkan S (biasanya ruas kiri produksi pertama). 4) Pastikan ruas kiri tiap produksi hanya satu variabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G₁ = ({S, A}, {0, 1}, P, S), dengan P: S → 0S1 | A, A → 1A0 | ε, diperoleh V = {S, A}, T = {0, 1}, S sebagai simbol awal, dan 4 produksi. Latihan: Tentukan tupel G untuk E → E + T | T, T → id | (E) (kunci: V = {E, T}, T = {+, (, ), id}, S = E, 4 produksi).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup tata bahasa bebas konteks (Tipe-2); tata bahasa peka-konteks dengan ruas kiri lebih dari satu simbol di luar cakupan Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi notasi Bab 1–18 Buku 13 dan menggantikan tata bahasa reguler Buku 12 Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur V dan T hingga V ∩ T ≠ ∅, atau menulis lebih dari satu simbol pada ruas kiri produksi CFG.</p>
</details>
<details>
<summary><h3>B. Derivasi Langsung (⇒), Derivasi Multi-Langkah (⇒*), dan Bahasa L(G)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan substitusi string sentensial untuk membangkitkan L(G).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan string terminal dari S melalui derivasi satu langkah (⇒) atau nol/lebih langkah (⇒*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Derivasi langsung: αAβ ⇒ αγβ jika A → γ ∈ P dan α, β ∈ (V ∪ T)*.</li>
<li>⇒* adalah penutupan refleksif-transitif; ⇒+ adalah penutupan transitif (minimal satu langkah).</li>
<li>Bentuk sentensial ∈ (V ∪ T)*; kalimat (sentence) ∈ T*.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.1.3; Aho, Lam, Sethi &amp; Ullman (2006, Compilers: Principles, Techniques, and Tools, Ed. 2, ISBN 978-0321486813) Bab 4 §4.2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika A → γ ∈ P dan α, β ∈ (V ∪ T)*, maka αAβ ⇒ αγβ. Rangkaian w₀ ⇒ w₁ ⇒ ... ⇒ w_k, k ≥ 0, ditulis w₀ ⇒* w_k. Bahasa G ialah L(G) = {w ∈ T* | S ⇒* w}; α disebut bentuk sentensial jika S ⇒* α.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari w₀ = S. 2) Pilih variabel A dalam w_i dan produksi A → γ ∈ P. 3) Ganti A dengan γ untuk memperoleh w_{i+1}. 4) Berhenti saat w_k ∈ T*; ε menjadi hasil jika semua variabel menghasilkan ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan G: S → aSb | ε, turunkan w = 'aabb': S ⇒ aSb ⇒ aaSbb ⇒ aaεbb = aabb (3 langkah). String 'ab': S ⇒ aSb ⇒ ab, sehingga L(G) = {aⁿbⁿ | n ≥ 0}. Latihan: Turunkan '001100' dari S → 0S0 | 1S1 | ε (kunci: S ⇒ 0S0 ⇒ 00S00 ⇒ 001S100 ⇒ 001100).</p>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan dari S ke w; penguraian terbalik dari w ke S dibahas pada Bab 8–13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar derivasi kiri/kanan pada Subbab C dan pohon parse pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap bentuk sentensial hanya berisi terminal; bentuk ini dapat mencampur variabel dan terminal.</p>
</details>
<details>
<summary><h3>C. Derivasi Paling Kiri (Leftmost), Paling Kanan (Rightmost), dan BNF/EBNF</h3></summary>
<p><strong>Catatan:</strong> Membedakan urutan derivasi kanonik dan memetakan BNF/EBNF ke CFG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun derivasi leftmost (⇒_lm), rightmost (⇒_rm), dan menerjemahkan EBNF ke CFG.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Leftmost (⇒_lm): ganti variabel paling kiri pada tiap langkah.</li>
<li>Rightmost/kanonik (⇒_rm): ganti variabel paling kanan pada tiap langkah.</li>
<li>BNF menggunakan ⟨var⟩ ::= ...; EBNF menambahkan pengulangan {α}, opsional [α], dan pengelompokan (α).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.1.4; Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.2.2–4.2.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Derivasi leftmost (S ⇒*_lm w) mengekspansi variabel terkiri, sesuai parser top-down (LL). Derivasi rightmost (S ⇒*_rm w) mengekspansi variabel terkanan; kebalikannya diikuti parser bottom-up (LR). EBNF memperluas BNF dengan {α} (nol/lebih), [α] (opsional), dan α* / α+.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi EBNF ke CFG: 1) Ganti [α] dengan variabel baru X dan produksi X → α | ε. 2) Ganti {α} dengan variabel baru Y dan produksi Y → αY | ε (atau Y → Yα | ε). 3) Ganti α+ dengan Z → αZ | α.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E → E + E | E * E | id dan w = id + id * id: Leftmost: E ⇒_lm E + E ⇒_lm id + E ⇒_lm id + E * E ⇒_lm id + id * E ⇒_lm id + id * id. Rightmost untuk pohon sama: E ⇒_rm E + E ⇒_rm E + E * E ⇒_rm E + E * id ⇒_rm E + id * id ⇒_rm id + id * id. Latihan: Ubah EBNF Stmt ::= id { ',' id } ke CFG baku (kunci: Stmt → id Rest, Rest → ',' id Rest | ε).</p>
<h4>Batas Cakupan</h4>
<p>Membahas urutan derivasi sintaksis; evaluasi semantik atribut pada pohon parse dibahas di Bab 16.B.</p>
<h4>Keterkaitan</h4>
<p>Leftmost mendasari parsing LL (Bab 8–9); kebalikan rightmost mendasari parsing LR (Bab 10–13).</p>
<h4>Kesalahan umum</h4>
<p>Mengira derivasi leftmost dan rightmost menghasilkan bahasa berbeda; keduanya menghasilkan L(G) yang sama.</p>
</details>
<details>
<summary><h3>D. Pohon Parse (Parse Tree) dan Ekuivalensinya dengan Derivasi</h3></summary>
<p><strong>Catatan:</strong> Merepresentasikan derivasi secara grafis dan menunjukkan korespondensi pohon dengan derivasi kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun pohon parse, membaca yield, dan memetakan pohon ke derivasi leftmost/rightmost.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pohon valid: akar berlabel S, simpul dalam berlabel V, daun berlabel T ∪ {ε}, dan anak mengikuti produksi P.</li>
<li>Yield ialah rangkaian label daun dari kiri ke kanan, dengan ε diabaikan.</li>
<li>Ekuivalensi: S ⇒* w ↔ S ⇒*_lm w ↔ S ⇒*_rm w ↔ ada pohon parse berakar S dengan yield w.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.1.5 &amp; §5.2 (Teorema 5.12–5.18); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon parse G = (V, T, P, S) ialah pohon berakar terurut: (1) akar berlabel S; (2) simpul dalam berlabel A ∈ V dengan anak X₁, X₂, ..., X_k jika A → X₁X₂...X_k ∈ P, atau anak tunggal ε jika A → ε; (3) daun berlabel a ∈ T atau ε. Rangkaian daun dari kiri ke kanan membentuk yield(T) ∈ T*.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat akar S. 2) Untuk tiap langkah yang mengganti A dengan X₁...X_k, tambahkan k anak pada simpul daun A yang bersesuaian. 3) Derivasi leftmost unik diperoleh dengan menelusuri preorder dan selalu mengekspansi simpul non-terminal terkiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari G: S → (S)S | ε dan string '(())()': akar S memiliki anak '(', S₁, ')', S₂. S₁ menurunkan '(', S₃, ')', S₄ dengan S₃, S₄ → ε; S₂ menurunkan '(', S₅, ')', S₆ dengan S₅, S₆ → ε. Yield daun (ε diabaikan) ialah '(())()'. Latihan: Gambar pohon parse untuk 'a + a * a' pada E → E + T | T, T → T * F | F, F → a (kunci: '+' di akar, '*' di subpohon kanan).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pohon parse konkret (CST); penyederhanaannya menjadi pohon sintaks abstrak (AST) dibahas di Bab 2.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat utama pembuktian ambiguitas tata bahasa pada Bab 2.A–C.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan ε bersama terminal lain pada satu simpul; produksi A → ε hanya memiliki satu anak ε.</p>
</details>
<details>
<summary><h3>E. Posisi CFG pada Hierarki Chomsky dan Batas Cakupan terhadap Buku 12 &amp; 14</h3></summary>
<p><strong>Catatan:</strong> Menempatkan CFG (Tipe-2) di atas bahasa reguler (Tipe-3) dan di bawah bahasa peka-konteks/RE (Tipe-1/0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap bahasa reguler bebas konteks dan membedakan cakupan Buku 12, 13, dan 14.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reguler ⊂ CFL: setiap NFA/tata bahasa kanan-linear merupakan CFG khusus.</li>
<li>Pemisah Reguler–CFL: L = {aⁿbⁿ | n ≥ 0} adalah CFL, tetapi bukan reguler.</li>
<li>Peta rumpun: Buku 12 (DFA/NFA/Regex/Lexer), Buku 13 (CFG/PDA/LL/LR/Parser), Buku 14 (Mesin Turing/Decidability).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 &amp; Bab 9; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.1 &amp; Bab 7 §7.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Produksi tata bahasa reguler berbentuk A → aB atau A → a (atau ε), sehingga memenuhi bentuk CFG dan Reguler ⊆ CFL. Bahasa L = {0ⁿ1ⁿ | n ≥ 0} dibangkitkan oleh S → 0S1 | ε, tetapi tidak memenuhi Pumping Lemma reguler (Buku 12 Bab 13); jadi Reguler ⊂neq CFL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Konversi DFA M = (Q, Σ, δ, q₀, F) ke CFG: jadikan tiap q ∈ Q variabel; untuk δ(q, a) = p, buat produksi q → ap; untuk q ∈ F, tambahkan q → ε. 2) Gunakan CFG, bukan regex, untuk struktur bersarang tak terbatas seperti kurung berpasangan, ekspresi aritmetika, dan blok.</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA 2-state untuk (01)* (q₀ sebagai awal &amp; terima, q₁) menghasilkan CFG q₀ → 0q₁ | ε, q₁ → 1q₀. Bahasa tag HTML seimbang ⟨t⟩...⟨/t⟩ memerlukan pencocokan kedalaman tak terbatas, sehingga memakai CFG. Latihan: Mengapa L = {aⁿbⁿcⁿ | n ≥ 0} tidak dibahas sebagai CFL di Buku 13? (kunci: bukan CFL, butuh Mesin Turing/CSG di Buku 14).</p>
<h4>Batas Cakupan</h4>
<p>Tata bahasa Tipe-1 (peka-konteks) dan Tipe-0 (Mesin Turing) dibahas di Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan batas Buku 12 Bab 10.E, seluruh Buku 13, dan Buku 14 Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan regex untuk mencocokkan kurung bersarang dengan kedalaman sebarang, atau memakai CFG untuk memindai token leksikal sederhana.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Ambiguitas, Pohon Sintaks Abstrak, dan Disambiguasi</h2></summary>
<p><strong>Catatan:</strong> Membahas ambiguitas sintaksis, disambiguasi ekspresi aritmetika dan dangling-else, bahasa ambigu inheren, serta transformasi CST ke AST.</p>
<details>
<summary><h3>A. Definisi Tata Bahasa Ambigu dan Pembuktian Dua Pohon Parse Berbeda</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kriteria formal ambiguitas: satu string memiliki minimal dua pohon parse atau derivasi leftmost berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan CFG ambigu dengan string saksi dan dua pohon parse berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi ambiguitas: ada w ∈ L(G) dengan ≥ 2 pohon parse berbeda (ekuivalen: ≥ 2 derivasi leftmost berbeda).</li>
<li>Tata bahasa ambigu adalah sifat G; bahasa ambigu inheren adalah sifat L.</li>
<li>Ambiguitas berbahaya bagi kompilator karena makna atau evaluasi program tidak tunggal.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.4.1–5.4.2 (Teorema 5.29); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 (Definisi 2.6).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFG G ambigu jika ada w ∈ L(G) dengan minimal dua pohon parse berbeda. Ini ekuivalen dengan dua derivasi leftmost berbeda (atau dua derivasi rightmost berbeda) untuk w yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari w ∈ L(G) dengan minimal dua operator atau konstruksi berulang. 2) Bangun pohon parse T₁, misalnya dengan ekspansi kiri. 3) Bangun T₂ dengan struktur berbeda untuk w yang sama. 4) Tunjukkan simpul T₁ ≠ T₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G: S → S + S | a, string w = 'a + a + a' memiliki dua pohon parse: T₁ mengelompokkan kiri ((a + a) + a), dengan derivasi leftmost S ⇒ S + S ⇒ S + S + S ⇒ a + S + S ⇒ a + a + S ⇒ a + a + a; T₂ mengelompokkan kanan (a + (a + a)), dengan S ⇒ S + S ⇒ a + S ⇒ a + S + S ⇒ a + a + S ⇒ a + a + a. Latihan: Buktikan S → SS | a | ε ambigu pada w = 'aa' (kunci: tak terhingga pohon karena ε, atau S → SS ⇒ SSS → aa).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ambiguitas G tertentu; ketakterputusan masalah ambiguitas umum dibahas di Bab 18.C &amp; Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Memotivasi teknik disambiguasi pada Subbab B–C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dua urutan derivasi berbeda, satu leftmost dan satu rightmost, dari pohon yang sama sebagai bukti ambiguitas. Keduanya harus sama-sama leftmost atau rightmost.</p>
</details>
<details>
<summary><h3>B. Ambiguitas Ekspresi Aritmetika: Presedensi dan Asosiativitas Operator</h3></summary>
<p><strong>Catatan:</strong> Mengubah tata bahasa ekspresi ambigu menjadi tak ambigu dengan mengatur variabel menurut presedensi dan asosiativitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis ulang CFG ekspresi sesuai presedensi operator dan asosiativitas kiri atau kanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operator berpresedensi lebih rendah ditempatkan pada variabel yang lebih dekat ke simbol awal S.</li>
<li>Asosiativitas kiri (a - b - c = (a - b) - c) memakai rekursi kiri A → A op B.</li>
<li>Asosiativitas kanan (a ^ b ^ c = a ^ (b ^ c)) memakai rekursi kanan A → B op A.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.4.3; Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.3.1–4.3.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk n tingkat presedensi P₁ (terendah) hingga P_n (tertinggi), gunakan rantai variabel E₁, E₂, ..., E_n, F (faktor atomik atau kurung). Operator tingkat ke-i yang asosiatif kiri memakai E_i → E_i op E_{i+1} | E_{i+1}; yang asosiatif kanan memakai E_i → E_{i+1} op E_i | E_{i+1}. Kurung '(E₁)' dikembalikan pada level tertinggi F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Urutkan operator dari presedensi terendah ke tertinggi. 2) Buat non-terminal untuk setiap tingkat. 3) Gunakan rekursi kiri untuk operator asosiatif kiri (+, -, *, /) dan rekursi kanan untuk operator asosiatif kanan (^, =). 4) Tambahkan F → (E₁) | id | num pada level terdalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tata bahasa 3-tingkat (+, - kiri; *, / kiri; ^ kanan): E → E + T | E - T | T; T → T * P | T / P | P; P → F ^ P | F; F → (E) | id. Pada 'id + id ^ id ^ id', '+' berada di puncak E, sedangkan subpohon kanan mengevaluasi 'id ^ (id ^ id)'. Latihan: Uji '8 - 3 - 2' pada tata bahasa ini dan hitung nilainya (kunci: (8 - 3) - 2 = 3, bukan 8 - (3 - 2) = 7).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengkodean presedensi dalam CFG; direktif %left/%right pada generator LR dibahas di Bab 14.A.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada Bab 3.D untuk mengeliminasi rekursi kiri dan Bab 8–13 untuk merancang parser.</p>
<h4>Kesalahan umum</h4>
<p>Membalik posisi variabel sehingga '*' dekat ke akar dan '+' di bawah, sehingga '2 + 3 * 4' menjadi 20, bukan 14.</p>
</details>
<details>
<summary><h3>C. Masalah Dangling Else dan Penyelesaian Deterministik pada Tata Bahasa</h3></summary>
<p><strong>Catatan:</strong> Menganalisis ambiguitas if-then-else bersarang dan penyelesaiannya secara deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan tata bahasa matched/unmatched statement untuk menghilangkan ambiguitas dangling else tanpa mengubah bahasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumber ambiguitas: S → if E then S | if E then S else S | other.</li>
<li>Aturan semantik standar (C, Java, Pascal): setiap 'else' dipasangkan dengan 'if' terdekat yang belum berpasangan.</li>
<li>Pisahkan pernyataan menjadi MatchedStmt (semua if memiliki else) dan OpenStmt (ada if tanpa else).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.3.2 (hlm. 211–213); Cooper &amp; Torczon (2011, Engineering a Compiler, Ed. 2, ISBN 978-0120884780) Bab 3 §3.5.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada 'if c₁ then if c₂ then s₁ else s₂', 'else s₂' dapat terikat pada 'if c₂' (konvensi yang benar) atau 'if c₁'. Pisahkan variabel menjadi Stmt → Matched | Open agar if tanpa else tidak berada pada cabang then dari if-then-else.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan Matched → if E then Matched else Matched | other. 2) Definisikan Open → if E then Stmt | if E then Matched else Open. 3) Tetapkan Stmt → Matched | Open. Bagian then sebelum else wajib Matched, sehingga tidak menyisakan if terbuka.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 'if c₁ then if c₂ then s₁ else s₂', satu-satunya pohon valid ialah Stmt ⇒ Open ⇒ if c₁ then Stmt ⇒ if c₁ then Matched ⇒ if c₁ then (if c₂ then s₁ else s₂). Cabang then milik c₁ tidak dapat menyisakan if terbuka jika c₁ memiliki else. Latihan: Buat pohon parse tunggal untuk 'if c₁ then if c₂ then s₁ else s₂ else s₃' (kunci: c₁ menggunakan Matched, c₂ menggunakan Matched).</p>
<h4>Batas Cakupan</h4>
<p>Membahas disambiguasi pada tingkat tata bahasa; resolusi konflik shift-reduce dangling else pada parser LR dibahas di Bab 14.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tolok ukur klasik kekuatan ekspresif parser LL(1) dibanding LR(1)/LALR(1).</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan Open di antara then dan else pada produksi if-then-else, sehingga ambiguitas muncul kembali.</p>
</details>
<details>
<summary><h3>D. Bahasa Bebas Konteks Ambigu Secara Inheren (Inherently Ambiguous CFL)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa beberapa bahasa bebas konteks tidak memiliki tata bahasa tak ambigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ambiguitas inheren dan mengenali contoh kanonik L = {aⁿbⁿcᵐdᵐ} ∪ {aⁿbᵐcᵐdⁿ}.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi: L ambigu secara inheren jika SETIAP CFG G dengan L(G) = L bersifat ambigu.</li>
<li>Contoh klasik Parikh/Ginsburg–Ullian: L = {aⁱbʲcᵏ | i = j atau j = k} dan {aⁿbⁿcᵐdᵐ} ∪ {aⁿbᵐcᵐdⁿ}.</li>
<li>Intuisi pembuktian: pohon parse pada irisan pola (aⁿbⁿcⁿdⁿ) memaksa dua struktur pencocokan.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.4.4 (Teorema 5.30); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 (hlm. 101).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFL L ambigu secara inheren jika tidak ada CFG tak ambigu G dengan L(G) = L. Contoh standar: L = L₁ ∪ L₂, dengan L₁ = {aⁿbⁿcᵐdᵐ | n, m ≥ 1} dan L₂ = {aⁿbᵐcᵐdⁿ | n, m ≥ 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun G₁ untuk L₁ (mencocokkan a-b dan c-d) serta G₂ untuk L₂ (mencocokkan b-c lalu a-d). 2) Gabungkan dengan S → S₁ | S₂. 3) Tinjau w = aⁿbⁿcⁿdⁿ ∈ L₁ ∩ L₂; w memiliki pohon dari S₁ dan S₂. 4) Teorema Ogden menyatakan setiap CFG untuk L wajib memiliki dua struktur pencocokan untuk n cukup besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada G = G₁ ∪ G₂, string 'aabbccdd' (n = 2) memiliki pohon dari S₁ (pasangan aabb dan ccdd) serta S₂ (bbcc di dalam a...d). Bahasa pemrograman dirancang agar TIDAK ambigu secara inheren sehingga parser deterministik dapat dibuat. Latihan: Mengapa L_pal = {w w^R | w ∈ {0,1}*} bukan ambigu secara inheren meski S → 0S0 | 1S1 | ε sering ditulis? (kunci: S → 0S0 | 1S1 | ε sudah tak ambigu!).</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan konsep dan contoh kanonik; pembuktian lengkap Teorema Ogden di luar fokus terapan Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan ambiguitas bahasa dengan kelas DCFL pada Bab 6 (setiap DCFL pasti tidak ambigu secara inheren).</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap bahasa yang tata bahasa pertamanya ambigu juga ambigu secara inheren.</p>
</details>
<details>
<summary><h3>E. Pohon Parse Konkret (CST) vs Pohon Sintaks Abstrak (AST) dan Desugaring</h3></summary>
<p><strong>Catatan:</strong> Membedakan CST hasil parser dari AST ringkas untuk fase kompilator selanjutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mereduksi pohon parse konkret menjadi AST dengan membuang token sintaksis murni dan meluruskan rantai produksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>CST (Concrete Syntax Tree) menyimpan tanda baca, kurung, dan variabel perantara (T, F, E').</li>
<li>AST (Abstract Syntax Tree) menyimpan operator atau konstruksi bermakna sebagai simpul dalam dan operan sebagai daun.</li>
<li>Desugaring menyederhanakan sintaks gula, misalnya 'a += 1' atau loop 'for', menjadi inti AST standar.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 2 §2.5 &amp; Bab 5 §5.3.1; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.2.4 &amp; Bab 5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CST mencerminkan setiap produksi CFG, termasuk token seperti '(', ')', ';' dan variabel pembantu (E → T → F → id). AST memadatkan rantai tunggal (E → T → F) serta membuang tanda baca redundan karena hierarki pohon sudah menyatakan pengelompokan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari CST. 2) Hapus token pembatas ('(', ')', ';', koma) yang perannya sudah diwakili hierarki pohon. 3) Lipat simpul rantai tunggal A → B tanpa operasi menjadi anaknya. 4) Jadikan operator ('+', '*', 'if') simpul dalam dengan operan sebagai anak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk '(3 + 4) * 5', CST memiliki &gt; 15 simpul (termasuk E, T, F, '(', ')'), sedangkan AST hanya 5: akar '*' dengan anak kiri ('+' beranak '3' dan '4') serta anak kanan '5'. Latihan: Berapa simpul AST untuk '-(a + b)'? (kunci: 4 simpul: unary '-', '+', 'a', 'b').</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada transformasi pohon hasil parsing; pembuatan kode antara (IR) dari AST dibahas pada materi kompilator lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi keluaran praktis aksi semantik parser pada Bab 16.B dan DSL pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan '(' dan ')' sebagai simpul AST, padahal hierarki anak-induk sudah menentukan urutan evaluasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Penyederhanaan CFG dan Eliminasi Rekursi Kiri</h2></summary>
<p><strong>Catatan:</strong> Prapemrosesan CFG: pembersihan simbol tak berguna, produksi-ε dan unit, serta eliminasi rekursi kiri dan left factoring.</p>
<details>
<summary><h3>A. Eliminasi Simbol Tak Berguna (Non-Generating dan Unreachable Symbols)</h3></summary>
<p><strong>Catatan:</strong> Menghapus variabel dan terminal yang tidak menghasilkan string terminal atau tidak terjangkau dari simbol awal S.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma dua fase (generating lalu reachable) dengan urutan tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simbol generating (X ⇒* w ∈ T*): basis semua terminal; induksi jika seluruh simbol di ruas kanan generating.</li>
<li>Simbol reachable (S ⇒* αXβ): basis S; induksi semua simbol di ruas kanan produksi variabel reachable.</li>
<li>Urutan wajib: eliminasi non-generating HARUS mendahului eliminasi unreachable.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1.2 (Teorema 7.2–7.6); Linz (2016, An Introduction to Formal Languages and Automata, Ed. 6, ISBN 978-1284077247) Bab 6 §6.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>X ∈ V ∪ T berguna jika S ⇒* αXβ ⇒* w ∈ T*. Artinya, X generating (∃w ∈ T*: X ⇒* w) dan reachable (∃α, β: S ⇒* αXβ). Saring non-generating, lalu unreachable.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fase 1 (Generating): Gen ← T; tambahkan A ke Gen jika ada A → α dengan semua simbol α berada di Gen ∪ {ε}, hingga konvergen; hapus produksi yang mengandung simbol ∉ Gen. Fase 2 (Reachable): Reach ← {S}; tambahkan semua simbol di ruas kanan produksi variabel dalam Reach hingga konvergen; hapus simbol ∉ Reach.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan S → AB | a, A → b, B → B1 (B tidak memiliki basis). Fase 1: Gen = {a, b, S, A}; B ∉ Gen, sehingga S → AB dan B → B1 dihapus. Tersisa S → a, A → b. Fase 2: Reach = {S, a}; A unreachable, sehingga A → b dihapus. Hasil: S → a. Latihan: Apa akibat menjalankan Fase 2 sebelum Fase 1? (kunci: A tetap dipertahankan jika B baru dihapus belakangan).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada CFG umum dengan L(G) ≠ ∅; jika S ∉ Gen, maka L(G) = ∅.</p>
<h4>Keterkaitan</h4>
<p>Pembersihan standar sebelum konversi CNF (Bab 4) atau setelah eliminasi produksi-ε/unit.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan fase reachable sebelum generating dapat menyisakan variabel dead-end.</p>
</details>
<details>
<summary><h3>B. Eliminasi Produksi-ε (Nullable Variables) dan Pemulihan ε ∈ L(G)</h3></summary>
<p><strong>Catatan:</strong> Menghapus aturan A → ε tanpa mengubah bahasa, kecuali ε bila memang anggota L(G).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan seluruh variabel nullable dan menyusun kombinasi produksi pengganti secara sistematis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Variabel nullable: A ⇒* ε.</li>
<li>Algoritma titik tetap Nullable: basis A → ε; induksi A → B₁...B_k jika semua B_i ∈ Nullable.</li>
<li>Ekspansi produksi berpanjang m dengan r variabel nullable menghasilkan hingga 2^r varian, kecuali ruas kanan kosong.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1.3 (Teorema 7.9); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 (bukti Teorema 2.9).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>A nullable jika A ⇒* ε. Eliminasi produksi-ε menghasilkan G' bebas-ε dengan L(G') = L(G) \ {ε}. Jika S ∈ Nullable, bahasa asli memuat ε; untuk mempertahankannya, tambahkan simbol awal baru S₀ → S | ε sehingga L(G'') = L(G).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung Nullable hingga tetap. 2) Untuk setiap A → X₁X₂...X_k, buat semua versi dengan subset variabel nullable dihilangkan; buang ruas kanan kosong (ε). 3) Hapus semua A → ε. 4) Jika S ∈ Nullable dan ε harus dipertahankan, tambahkan S₀ → S | ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → ABA, A → aA | ε, B → bB | ε: Nullable = {A, B, S}. Pada S → ABA, varian tak kosongnya: ABA, BA, AA, AB, A, B. A → aA menjadi A → aA | a; B → bB menjadi B → bB | b. Karena S ∈ Nullable, tambahkan S₀ → S | ε. Latihan: Berapa produksi baru dari A → BCDE jika B, C, D nullable dan E tidak? (kunci: 2³ = 8 produksi).</p>
<h4>Batas Cakupan</h4>
<p>Eliminasi semua produksi-ε diperlukan untuk bentuk normal (Bab 4) dan CYK (Bab 7); parser LL(1) justru memanfaatkannya.</p>
<h4>Keterkaitan</h4>
<p>Jalankan SEBELUM eliminasi produksi unit (Subbab C), karena penghapusan ε dapat memunculkan produksi unit.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus A → ε tanpa membuat versi produksi lain yang menghilangkan A.</p>
</details>
<details>
<summary><h3>C. Eliminasi Produksi Unit (A → B) dan Graf Ketergantungan Unit</h3></summary>
<p><strong>Catatan:</strong> Menghapus rantai penggantian tunggal A → B untuk mencegah siklus dan merapikan bentuk normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pasangan unit (A ⇒* B) dan mengganti rantai unit dengan produksi non-unit langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Produksi unit berbentuk A → B, dengan A, B ∈ V.</li>
<li>Bangun graf unit dan Unit(A) = {B ∈ V | A ⇒* B}, termasuk A sendiri.</li>
<li>Penggantian: untuk B ∈ Unit(A) dan produksi non-unit B → α, tambahkan A → α.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1.4 (Teorema 7.11–7.12); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 6 §6.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Produksi unit berbentuk A → B, dengan tepat satu variabel di ruas kanan. Siklus seperti A → B, B → A menghasilkan derivasi berputar tanpa terminal baru. Eliminasi mempertahankan L(G) jika tata bahasa sudah bebas produksi-ε.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan G bebas produksi-ε. 2) Untuk setiap A ∈ V, hitung pasangan unit dengan basis (A, A); jika (A, B) pasangan dan B → C ∈ P (C ∈ V), tambahkan (A, C). 3) Hapus produksi unit. 4) Untuk setiap (A, B) dan produksi non-unit B → α, tambahkan A → α.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal E → E + T | T, T → T * F | F, F → (E) | id. Unit(E) = {E, T, F}, Unit(T) = {T, F}, Unit(F) = {F}. Hapus E → T dan T → F, lalu salin produksi non-unit: E → E + T | T * F | (E) | id; T → T * F | (E) | id; F → (E) | id. Latihan: Hapus unit dari S → A | a, A → B, B → S | b (kunci: Unit(S)=Unit(A)=Unit(B)={S,A,B}, sehingga S, A, B masing-masing memiliki → a | b).</p>
<h4>Batas Cakupan</h4>
<p>Digunakan dalam teori bentuk normal (Bab 4); parser LR/LL praktis mempertahankan unit seperti E → T untuk menjaga presedensi.</p>
<h4>Keterkaitan</h4>
<p>Langkah terakhir penyederhanaan CFG sebelum Bentuk Normal Chomsky pada Bab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengeliminasi unit sebelum produksi-ε; penghapusan ε dapat menghasilkan unit baru, misalnya A → Bε menjadi A → B.</p>
</details>
<details>
<summary><h3>D. Eliminasi Rekursi Kiri Langsung (A → Aα | β)</h3></summary>
<p><strong>Catatan:</strong> Mengubah rekursi kiri langsung menjadi kanan agar parser top-down (LL) tidak berulang tanpa akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mentransformasi A → Aα₁ | ... | Aα_m | β₁ | ... | β_n menjadi bentuk rekursif kanan ekuivalen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rekursi kiri langsung: produksi A → Aα.</li>
<li>Transformasi dengan variabel baru A': A → β₁A' | ... | β_nA' dan A' → α₁A' | ... | α_mA' | ε.</li>
<li>Pohon parse berubah dari asosiatif kiri menjadi kanan; kompensasikan saat membangun AST.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.3.3 (hlm. 212–214); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tata bahasa rekursif kiri jika ada A dengan A ⇒+ Aα; rekursi kiri langsung terjadi pada A → Aα. Untuk A → Aα₁ | ... | Aα_m | β₁ | ... | β_n, dengan β_j tidak diawali A, gunakan variabel baru A' untuk menghasilkan bahasa yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kelompokkan produksi A menjadi yang diawali A (A → Aα_i) dan yang tidak (A → β_j). 2) Ubah menjadi A → β₁A' | ... | β_nA'. 3) Tambahkan A' → α₁A' | ... | α_mA' | ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E → E + T | T, α = '+ T' dan β = 'T'. Hasil: E → T E' dan E' → + T E' | ε. Untuk T → T * F | T / F | F: T → F T' dan T' → * F T' | / F T' | ε. Latihan: Hilangkan rekursi kiri dari L → L , S | S (kunci: L → S L', L' → , S L' | ε).</p>
<h4>Batas Cakupan</h4>
<p>Wajib bagi parser top-down (LL/recursive descent); parser bottom-up (LR) diuntungkan oleh rekursi kiri karena stack lebih kecil.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat transformasi tata bahasa menuju LL(1) pada Bab 8.E.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan ε pada A' → αA' | ε atau memasukkan β_j yang diawali A.</p>
</details>
<details>
<summary><h3>E. Algoritma Paull untuk Eliminasi Rekursi Kiri Tak Langsung dan Left Factoring</h3></summary>
<p><strong>Catatan:</strong> Menangani siklus rekursi kiri lintas variabel dan memfaktorkan prefiks bersama untuk mendukung lookahead 1-token.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma berurutan (Algoritma 4.19 Aho et al.) dan left factoring pada tata bahasa dengan prefiks sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rekursi kiri tak langsung: siklus A₁ ⇒ A₂... ⇒ A₁, misalnya S → Aa | b, A → Ac | Sd | ε.</li>
<li>Substitusikan variabel berurutan A₁, A₂, ..., A_n dan eliminasi rekursi kiri langsung pada setiap langkah.</li>
<li>Left factoring: A → αβ₁ | αβ₂ menjadi A → αA' dan A' → β₁ | β₂.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.3.3–4.3.4 (Algoritma 4.19); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekursi kiri tak langsung terjadi saat A ⇒+ Aα melalui sedikitnya dua langkah. Urutkan A₁, ..., A_n; sebelum menghapus rekursi kiri langsung pada A_i, substitusikan A_j (j &lt; i) di awal produksinya. Left factoring mengambil prefiks bersama terpanjang α dari alternatif produksi A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi rekursi kiri umum (tanpa siklus A ⇒+ A dan tanpa ε): untuk i = 1..n: (1) Untuk j = 1..i-1, ganti A_i → A_j γ dengan A_i → δ₁γ | ... | δ_kγ (dari produksi A_j); (2) hapus rekursi kiri langsung pada A_i. Left Factoring: cari prefiks bersama terpanjang α ≠ ε pada A → αβ₁ | ... | αβ_k | γ; ubah menjadi A → αA' | γ dan A' → β₁ | ... | β_k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rekursi kiri tak langsung: S → Aa | b, A → Ac | Sd | ε (urutan S, A). Pada i = 2 (A), substitusi S di A → Sd: A → Ac | Aad | bd | ε. Hapus rekursi kiri langsung: A → bdA' | A', A' → cA' | adA' | ε. Left Factoring: S → iEtS | iEtSeS | a menjadi S → iEtSS' | a dan S' → eS | ε. Latihan: Faktorkan A → abC | abD | aE (kunci: A → aA', A' → bA'' | E, A'' → C | D).</p>
<h4>Batas Cakupan</h4>
<p>Transformasi sintaksis ini ditujukan bagi parser LL; tidak menjamin tata bahasa ambigu menjadi LL(1).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prasyarat penyusunan tabel parsing LL(1) pada Bab 8–9.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah satu faktorisasi tanpa memeriksa prefiks bersama pada A', misalnya bC dan bD.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Bentuk Normal Chomsky (CNF) dan Greibach (GNF)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan CNF dan GNF, algoritma konversi, batas ukuran, dan kegunaannya.</p>
<details>
<summary><h3>A. Definisi dan Syarat Bentuk Normal Chomsky (A → BC | a)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan produksi CNF yang membatasi pohon parse menjadi biner penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa CFG dalam CNF dan menghitung tinggi pohon parse.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Produksi CNF hanya A → BC (dua variabel) atau A → a (satu terminal), dengan S → ε opsional jika ε ∈ L(G).</li>
<li>Dilarang produksi-ε (kecuali S → ε jika S tak muncul di ruas kanan), produksi unit, dan campuran terminal-variabel dalam produksi panjang ≥ 2.</li>
<li>Pohon biner CNF menurunkan string sepanjang n ≥ 1 dalam tepat 2n − 1 langkah.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1.5 (Definisi CNF); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 (Definisi 2.8).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFG G = (V, T, P, S) berada dalam CNF jika setiap produksi berbentuk A → BC (A, B, C ∈ V dan B, C ≠ S bila S → ε ada) atau A → a (a ∈ T), ditambah S → ε hanya jika ε ∈ L(G). Pohon parse CNF untuk string panjang n ≥ 1 memiliki n − 1 simpul bercabang dua dan n daun terminal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa setiap aturan p ∈ P. 2) Pastikan |α| ∈ {1, 2}, kecuali S → ε. 3) Jika |α| = 1, α harus terminal a ∈ T. 4) Jika |α| = 2, α harus dua variabel BC ∈ V².</p>
<h4>Contoh &amp; latihan</h4>
<p>G: S → AB | ε, A → a, B → b berada dalam CNF karena S tidak muncul di ruas kanan. Sebaliknya, S → aSb | ab bukan CNF: 'aSb' panjangnya 3 dan mencampur terminal-variabel, sedangkan 'ab' berisi dua terminal. Latihan: Berapa langkah derivasi string sepanjang n = 7 pada CFG CNF? (kunci: 2(7) − 1 = 13 langkah).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada definisi CNF; konversi CFG umum dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Syarat bagi algoritma CYK (Bab 7.A–B) dan pembuktian Pumping Lemma CFL (Bab 6.C).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan aturan S → AB saat S → ε ada dan S muncul di ruas kanan aturan lain, melanggar syarat CNF versi Sipser.</p>
</details>
<details>
<summary><h3>B. Algoritma Konversi CFG ke CNF Langkah demi Langkah</h3></summary>
<p><strong>Catatan:</strong> Prosedur empat tahap untuk mengubah CFG menjadi CNF ekuivalen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi CFG secara deterministik tanpa mengubah L(G).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap 1 (START): tambah S₀ → S agar S₀ tak muncul di ruas kanan.</li>
<li>Tahap 2 (TERM/DEL/UNIT): hilangkan produksi-ε (Bab 3.B) dan unit (Bab 3.C), lalu simbol tak berguna (Bab 3.A).</li>
<li>Tahap 3 (BIN): pecah ruas kanan panjang k ≥ 3 menjadi rantai berpanjang 2 (A → X₁B₁, B₁ → X₂B₂, ...).</li>
<li>Tahap 4 (SOL): ganti terminal a pada produksi panjang 2 dengan variabel baru C_a → a.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 (Teorema 2.9); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1.5 (Teorema 7.16).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema CNF menyatakan setiap CFG memiliki CFG CNF dengan bahasa yang sama. Konversi memecah aturan panjang memakai variabel perantara dan mengisolasi terminal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambah S₀ → S. 2) Hapus produksi-ε dan unit sambil menyisipkan kombinasi pengganti. 3) Untuk A → X₁X₂...X_k (k ≥ 3), bentuk A → X₁D₁, D₁ → X₂D₂, ..., D_{k-2} → X_{k-1}X_k. 4) Pada produksi panjang 2 yang memuat a, ganti a dengan T_a dan tambahkan T_a → a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi S → aSb | ε: (1) S₀ → S. (2) Hapus ε: S₀ → S | ε, S → aSb | ab. (3) Hapus unit S₀ → S: S₀ → aSb | ab | ε. (4) Isolasi terminal T_a → a, T_b → b: S₀ → T_a S T_b | T_a T_b | ε, S → T_a S T_b | T_a T_b. (5) Binerisasi panjang 3: S₀ → T_a D | T_a T_b | ε, S → T_a D | T_a T_b, D → S T_b. Latihan: Binerisasi A → BCDE dalam CNF (kunci: A → BD₁, D₁ → CD₂, D₂ → DE).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada konstruksi standar; minimisasi variabel CNF tidak wajib selama bentuknya terpenuhi.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan teknik Bab 3.A–C dan menjadi prasyarat Bab 7.A.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan binerisasi atau isolasi terminal sebelum menghapus produksi-ε dan unit, sehingga aturan baru dapat merusak bentuk CNF.</p>
</details>
<details>
<summary><h3>C. Analisis Pertambahan Ukuran Tata Bahasa pada Konversi CNF</h3></summary>
<p><strong>Catatan:</strong> Menganalisis ukuran hasil konversi CNF agar ledakan eksponensial terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkirakan pertumbuhan produksi akibat eliminasi-ε dan binerisasi serta mencegah ledakan eksponensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Eliminasi-ε pada aturan dengan r variabel nullable menghasilkan 2^r − 1 produksi dan dapat memicu ledakan eksponensial.</li>
<li>Cegah ledakan dengan BIN sebelum DEL: tiap aturan memiliki ≤ 2 simbol nullable, sehingga paling banyak 2² = 4 varian.</li>
<li>Urutan optimal START → BIN → DEL → UNIT → TERM menghasilkan O(|G|²) produksi CNF.</li>
<li>Rujukan: Lange &amp; Leiß (2009, To CNF or not to CNF? An Efficient Yet Presentable Version of the CYK Algorithm, Informatica Didactica 8); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Eliminasi-ε pada aturan sepanjang k dengan k variabel nullable dapat menghasilkan O(2^k) produksi. Jika binerisasi dilakukan lebih dulu, tiap aturan panjangnya paling banyak 2 dan menghasilkan paling banyak 3 aturan pengganti; ukuran total terbatas pada O(|G|²).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung |G|, jumlah seluruh simbol produksi. 2) Untuk DEL lebih dulu, cek r_max, jumlah maksimum variabel nullable per produksi; kompleksitas terburuk O(2^{r_max} |G|). 3) Untuk BIN lebih dulu, ukuran CNF dijamin O(|G|²).</p>
<h4>Contoh &amp; latihan</h4>
<p>A → B₁B₂B₃B₄B₅B₆ dengan semua B_i nullable menghasilkan 2⁶ − 1 = 63 produksi baru jika DEL lebih dulu. Jika BIN lebih dulu menjadi 5 aturan panjang 2 (A → B₁D₁, D₁ → B₂D₂, ...), lalu DEL, tiap aturan memunculkan ≤ 3 varian sehingga total &lt; 20 produksi. Latihan: Jika aturan panjang 10 seluruhnya nullable, bandingkan DEL-dulu dan BIN-dulu (kunci: 1023 vs ≤ 27).</p>
<h4>Batas Cakupan</h4>
<p>Membahas ukuran tata bahasa hasil konversi CNF; waktu parsing CYK dibahas di Bab 7.B.</p>
<h4>Keterkaitan</h4>
<p>Penting saat mengimplementasikan konversi CNF otomatis untuk CYK pada tata bahasa besar.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap konversi CNF selalu eksponensial terhadap |G|, padahal urutan BIN-sebelum-DEL menjamin ukuran polinomial O(|G|²).</p>
</details>
<details>
<summary><h3>D. Bentuk Normal Greibach (A → aα) dan Substitusi Rekursi Kiri</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan GNF, yang setiap langkah derivasi menghasilkan satu terminal di awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa GNF dan mengonversi CFG sederhana melalui substitusi serta penghapusan rekursi kiri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>GNF mensyaratkan setiap produksi berbentuk A → aα, dengan a ∈ T dan α ∈ V* (nol atau lebih variabel).</li>
<li>Derivasi string panjang n dalam GNF tepat n langkah, tanpa rantai kosong.</li>
<li>Konversi memakai pengurutan variabel A₁, ..., A_m, eliminasi rekursi kiri, dan substitusi mundur.</li>
<li>Rujukan: Hopcroft &amp; Ullman (1979, Introduction to Automata Theory, Languages, and Computation, Ed. 1, ISBN 978-0201029888) Bab 4 §4.6 (Teorema 4.6); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 6 §6.2 (Teorema 6.5).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFG bebas-ε berada dalam GNF jika setiap produksi A → aα, dengan a ∈ T dan α ∈ V*. Setiap langkah derivasi leftmost mengonsumsi tepat satu terminal masukan dari kiri ke kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ubah ke CNF bebas-ε dan nomori variabel A₁, ..., A_m. 2) Pastikan A_i → A_j γ memenuhi i &lt; j; gunakan substitusi jika j &lt; i dan eliminasi rekursi kiri dengan B_k jika j = i. 3) Substitusi mundur dari A_m ke A₁ agar semua produksi berawal terminal. 4) Substitusi juga produksi B_k agar berawal terminal.</p>
<h4>Contoh &amp; latihan</h4>
<p>G: S → AB, A → a, B → b belum berbentuk A → aα karena S → AB berawal variabel A. Substitusi A → a menghasilkan S → aB, A → a, B → b; kini semua produksi memenuhi GNF. Latihan: Konversi S → AA | a, A → SS | b ke GNF (kunci: ubah S → AA ke S → SS... atau A₁=S, A₂=A: S → AA|a, pada A → SS substitusi S memberi A → AAS|aS|b, dst.).</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan konsep dan contoh kecil; pembuktian konstruksi umum Blum–Koch (O(|G|⁴)) di luar cakupan Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan panjang derivasi dengan konversi CFG → PDA satu-state pada Bab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap α pada A → aα boleh memuat terminal; seluruh simbol α wajib berupa variabel ∈ V*.</p>
</details>
<details>
<summary><h3>E. Manfaat Bentuk Normal untuk Pembuktian Teoretis dan Parsing Umum</h3></summary>
<p><strong>Catatan:</strong> Merangkum manfaat CNF dan GNF meski pemrogram jarang menuliskannya langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih CNF atau GNF sesuai tujuan analisis: CYK, Pumping Lemma, atau PDA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>CNF menjamin pohon biner dengan tinggi terbatas untuk Pumping Lemma CFL dan pemrograman dinamis CYK.</li>
<li>GNF menjamin tiap langkah komputasi membaca satu karakter masukan, membentuk PDA real-time tanpa loop-ε.</li>
<li>Manusia tetap memakai BNF/EBNF karena lebih mudah dibaca untuk presedensi, asosiatif, dan pengurangan variabel.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1 &amp; §2.3; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.1–7.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk normal memisahkan ekspresivitas bahasa dari kompleksitas sintaksis aturan. CNF menyeragamkan percabangan menjadi biner (tepat 2n − 1 langkah), sedangkan GNF menyeragamkan konsumsi terminal menjadi satu simbol per langkah (tepat n langkah).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan CNF untuk pohon parse biner penuh, algoritma CYK, dan bukti Pumping Lemma Bab 6.C. 2) Gunakan GNF untuk pengenalan top-down yang terhenti tanpa siklus-ε atau PDA real-time. 3) Gunakan BNF tak-dinormalkan untuk parser LL/LR kompilator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam pembuktian Pumping Lemma CFL, tinggi pohon h ≥ |V| + 1 pada CNF menjamin panjang string ≤ 2^{|V|}; hubungan eksponensial panjang terhadap tinggi memerlukan pembatasan percabangan seperti CNF. Latihan: Bentuk normal apa yang cocok untuk tabel CYK dan untuk menjamin PDA tanpa transisi-ε? (kunci: CNF untuk CYK, GNF untuk PDA bebas-ε).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kegunaan teoretis dan algoritmik bentuk normal di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani penyederhanaan CFG (Bab 3–4) dengan PDA (Bab 5), Pumping Lemma (Bab 6), dan CYK (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan CNF sebelum parser LR(1) atau LL(1), sehingga struktur presedensi rusak dan konflik bertambah.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Otomata Pushdown (PDA) dan Ekuivalensinya dengan CFG</h2></summary>
<p><strong>Catatan:</strong> Membahas PDA bermemori tumpukan LIFO dan membuktikan kelas bahasanya sama dengan CFL.</p>
<details>
<summary><h3>A. Definisi Formal PDA Nondeterministik: 7-Tupel (Q, Σ, Γ, δ, q₀, Z₀, F)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan PDA sebagai NFA dengan tumpukan tak terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca dan merancang 7-tupel PDA nondeterministik dengan fungsi transisi δ(q, a, X) → 𝒫_fin(Q × Γ*).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen P = (Q, Σ, Γ, δ, q₀, Z₀, F): state Q, alfabet masukan Σ, alfabet stack Γ, simbol awal Z₀ ∈ Γ, dan state terima F.</li>
<li>Fungsi transisi δ: Q × (Σ ∪ {ε}) × Γ → himpunan berhingga subset Q × Γ*.</li>
<li>δ(q, a, X) ∋ (p, γ) mengganti puncak X dengan γ (push jika |γ| &gt; 1, pop jika γ = ε).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.1.2 (Definisi PDA); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.2 (Definisi 2.13).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PDA adalah 7-tupel P = (Q, Σ, Γ, δ, q₀, Z₀, F), dengan Q, Σ, Γ berhingga, q₀ ∈ Q, Z₀ ∈ Γ sebagai dasar stack, dan F ⊆ Q. Tiap langkah membaca a ∈ Σ ∪ {ε} dan puncak X ∈ Γ, lalu berpindah ke p sambil mengganti X dengan γ ∈ Γ*; simbol terkiri γ menjadi puncak baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan Σ dan Γ (biasanya Z₀ ∉ Σ). 2) Untuk push A di atas X, gunakan γ = AX. 3) Untuk mempertahankan X, gunakan γ = X. 4) Untuk pop X, gunakan γ = ε. 5) Jika a = ε, transisi tidak mengonsumsi masukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>PDA untuk L = {0ⁿ1ⁿ | n ≥ 1}: Q = {q₀, q₁, q₂}, Σ = {0, 1}, Γ = {0, Z₀}, F = {q₂}. Transisi: δ(q₀, 0, Z₀) = {(q₀, 0Z₀)}, δ(q₀, 0, 0) = {(q₀, 00)}, δ(q₀, 1, 0) = {(q₁, ε)}, δ(q₁, 1, 0) = {(q₁, ε)}, δ(q₁, ε, Z₀) = {(q₂, Z₀)}. Latihan: Apa γ untuk mengganti puncak X dengan AB, dengan A paling atas? (kunci: γ = AB).</p>
<h4>Batas Cakupan</h4>
<p>Mengikuti konvensi Hopcroft: puncak stack selalu dibaca dan diganti oleh δ. Versi Sipser yang mengizinkan pop tanpa melihat puncak stack setara secara komputasional.</p>
<h4>Keterkaitan</h4>
<p>Memperluas mesin berstate berhingga (Buku 12) dengan memori stack LIFO untuk mengenali CFG.</p>
<h4>Kesalahan umum</h4>
<p>Mengira puncak stack pada γ = AB adalah B; menurut konvensi standar, simbol terkiri A berada di puncak.</p>
</details>
<details>
<summary><h3>B. Deskripsi Sesaat (ID) ⊢* dan Penerimaan Final State vs Empty Stack</h3></summary>
<p><strong>Catatan:</strong> Memformalkan konfigurasi PDA sebagai tripel (q, w, γ) dan dua moda penerimaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melacak PDA dengan notasi ID (q, w, γ) ⊢ (p, w', β) serta membedakan L(P) dan N(P).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Instantaneous Description (ID): (q, w, α) ∈ Q × Σ* × Γ*, yaitu state, sisa masukan, dan isi stack dari atas ke bawah.</li>
<li>Relasi ⊢: jika (p, β) ∈ δ(q, a, X), maka (q, aw, Xα) ⊢ (p, w, βα), untuk setiap w ∈ Σ*, α ∈ Γ*.</li>
<li>Penerimaan final state L(P) = {w | (q₀, w, Z₀) ⊢* (q, ε, α), q ∈ F}; empty stack N(P) = {w | (q₀, w, Z₀) ⊢* (q, ε, ε)}.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.1.3–6.1.4; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ID (q, w, α) menyatakan konfigurasi PDA; ⊢* adalah penutupan refleksif-transitif ⊢. Penerimaan final state terjadi jika masukan habis dan state berada di F (L(P)); penerimaan empty stack terjadi jika masukan habis dan stack kosong (N(P)), tanpa syarat state akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari ID (q₀, w, Z₀). 2) Cocokkan simbol awal w (atau ε) dan puncak stack α dengan δ. 3) Hapus masukan yang terbaca, ganti puncak, lalu tulis ID baru dengan ⊢. 4) Saat sisa masukan ε, jika q ∈ F maka w ∈ L(P); jika stack ε maka w ∈ N(P).</p>
<h4>Contoh &amp; latihan</h4>
<p>Lacak masukan '0011' pada PDA Subbab A: (q₀, 0011, Z₀) ⊢ (q₀, 011, 0Z₀) ⊢ (q₀, 11, 00Z₀) ⊢ (q₁, 1, 0Z₀) ⊢ (q₁, ε, Z₀) ⊢ (q₂, ε, Z₀). Karena q₂ ∈ F dan masukan habis, '0011' ∈ L(P). Latihan: Mengapa '0011' ∉ N(P)? (kunci: Z₀ masih tersisa di stack pada ID akhir).</p>
<h4>Batas Cakupan</h4>
<p>Dalam PDA nondeterministik, satu jalur penerima sudah cukup untuk menerima string.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembuktian kesetaraan dua moda penerimaan pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap PDA menolak jika stack kosong sebelum masukan habis, padahal cabang lain mungkin menerima.</p>
</details>
<details>
<summary><h3>C. Ekuivalensi Penerimaan Final State dan Empty Stack</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kelas bahasa L(P) sama dengan kelas bahasa N(P').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi PDA Final State ke Empty Stack dan sebaliknya dengan penanda dasar baru X₀.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konversi L(P_F) → N(P_N): tambahkan X₀ di bawah Z₀ dan state pembersih q_E untuk menguras stack saat P_F masuk F.</li>
<li>Konversi N(P_N) → L(P_F): tambahkan X₀ di bawah Z₀; saat X₀ terlihat, transisi ε menuju state terima baru q_f.</li>
<li>X₀ mencegah pengosongan stack di tengah jalan dan menandai dasar stack.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.2.1–6.2.2 (Teorema 6.9 &amp; 6.11); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 7 §7.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap PDA P_F terdapat P_N dengan N(P_N) = L(P_F), dan sebaliknya terdapat P_F dengan L(P_F) = N(P_N). Penanda X₀ di dasar stack membedakan stack asli yang kosong dari dasar baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari N(P_N) ke L(P_F): 1) Tambah state awal p₀, state terima q_f, dan simbol stack X₀. 2) δ'(p₀, ε, X₀) = {(q₀, Z₀X₀)}. 3) Untuk setiap q ∈ Q, tambahkan δ'(q, ε, X₀) = {(q_f, ε)}. Dari L(P_F) ke N(P_N): 1) Mulai dari p₀ dengan X₀, lalu push Z₀. 2) Dari tiap q ∈ F dan Y ∈ Γ ∪ {X₀}, tambahkan transisi ε ke q_E untuk mem-pop seluruh stack.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika P_N mengenali kurung seimbang dengan stack kosong (pop Z₀ di akhir), konversi ke P_F menambahkan X₀ di bawah Z₀. Setelah Z₀ habis, X₀ menjadi puncak dan transisi ε membawa P_F ke q_f ∈ F. Latihan: Mengapa X₀ diperlukan saat mengubah L(P_F) ke N(P_N)? (kunci: mencegah penerimaan tak sengaja melalui stack kosong sebelum masuk state F).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk PDA nondeterministik; pada DPDA (Bab 6.A), empty stack lebih lemah (sifat prefiks) daripada final state.</p>
<h4>Keterkaitan</h4>
<p>Memudahkan pembuktian CFG ↔ PDA pada Subbab D–E karena empty stack lebih ringkas dipetakan ke CFG.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan transisi pop di F tanpa menguji X₀, atau mengabaikan kemungkinan stack dikosongkan sebelum masukan habis.</p>
</details>
<details>
<summary><h3>D. Konversi CFG ke PDA (Simulasi Derivasi Paling Kiri pada Stack)</h3></summary>
<p><strong>Catatan:</strong> Membangun PDA satu-state penerima empty stack yang mensimulasikan derivasi leftmost CFG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi CFG G = (V, T, P, S) menjadi PDA P dengan N(P) = L(G).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur PDA satu-state: Q = {q}, Z₀ = S, Γ = V ∪ T.</li>
<li>Ekspansi variabel: untuk setiap A → α ∈ P, buat δ(q, ε, A) ∋ (q, α).</li>
<li>Pencocokan terminal: untuk setiap a ∈ T, buat δ(q, a, a) ∋ (q, ε).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.3.1 (Teorema 6.13); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.2 (Lemma 2.21).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk CFG G = (V, T, P, S), bangun PDA satu-state P = ({q}, T, V ∪ T, δ, q, S, ∅) yang menerima dengan empty stack. Jika puncak stack variabel A, PDA nondeterministik menggantinya dengan ruas kanan α suatu produksi A → α; jika terminal a, PDA mencocokkannya dengan masukan berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan Q = {q}, Σ = T, Γ = V ∪ T, Z₀ = S. 2) Untuk setiap A → α ∈ P, masukkan (q, α) ke δ(q, ε, A) (jika α = ε, hasilnya (q, ε)). 3) Untuk setiap a ∈ T, tetapkan δ(q, a, a) = {(q, ε)}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G: S → aSb | ε, PDA memiliki δ(q, ε, S) = {(q, aSb), (q, ε)}, δ(q, a, a) = {(q, ε)}, δ(q, b, b) = {(q, ε)}. Pelacakan 'ab': (q, ab, S) ⊢ (q, ab, aSb) ⊢ (q, b, Sb) ⊢ (q, b, b) ⊢ (q, ε, ε) — diterima! Latihan: Tulis transisi δ PDA satu-state untuk E → E + T | T, T → id (kunci: δ(q,ε,E)={(q,E+T),(q,T)}, δ(q,ε,T)={(q,id)}, δ(q,+,+)={(q,ε)}, δ(q,id,id)={(q,ε)}).</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi ini menghasilkan PDA nondeterministik; simulasi deterministik top-down memerlukan tabel LL(1) pada Bab 8–9.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan arah CFG ke PDA pada teorema CFL = L(PDA) dan menjadi dasar konseptual parser top-down.</p>
<h4>Kesalahan umum</h4>
<p>Membalik urutan α saat push; karena puncak stack berada di kiri, α ditulis apa adanya.</p>
</details>
<details>
<summary><h3>E. Konversi PDA ke CFG (Konstruksi Tripel [p, A, q])</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap bahasa yang dikenali PDA dengan empty stack dapat dibangkitkan CFG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun produksi CFG [p, X, q] dari transisi pop dan push PDA penerima empty stack.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Variabel tripel [p, X, q] mewakili string masukan yang dikonsumsi saat PDA mem-pop tepat X, mulai di p dan berakhir di q.</li>
<li>Aturan awal: S → [q₀, Z₀, q] untuk setiap q ∈ Q.</li>
<li>Aturan transisi: jika (r, Y₁Y₂...Y_k) ∈ δ(p, a, X), hasilkan [p, X, r_k] → a [r, Y₁, r₁][r₁, Y₂, r₂]...[r_{k-1}, Y_k, r_k] untuk semua pilihan state r₁..r_k.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.3.2 (Teorema 6.14); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.2 (Lemma 2.27).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk PDA P = (Q, Σ, Γ, δ, q₀, Z₀) dengan penerimaan empty stack, variabel CFG ialah S dan semua tripel [p, X, q] ∈ Q × Γ × Q. [p, X, q] membangkitkan w tepat jika (p, w, X) ⊢* (q, ε, ε). Jika transisi langsung mem-pop X (k = 0), produksinya [p, X, r] → a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat S → [q₀, Z₀, q] untuk setiap q ∈ Q. 2) Untuk setiap transisi (r, ε) ∈ δ(p, a, X), dengan a ∈ Σ ∪ {ε}, buat [p, X, r] → a. 3) Untuk setiap transisi (r₀, Y₁...Y_k) ∈ δ(p, a, X), k ≥ 1, buat [p, X, r_k] → a [r₀, Y₁, r₁]...[r_{k-1}, Y_k, r_k] untuk semua tuple (r₁, ..., r_k) ∈ Q^k. 4) Bersihkan simbol tak berguna (Bab 3.A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal PDA P memiliki Q = {q₀, q₁}, δ(q₀, 0, Z₀) = {(q₀, 0Z₀)}, δ(q₀, 1, 0) = {(q₁, ε)}, δ(q₁, 1, 0) = {(q₁, ε)}, δ(q₁, ε, Z₀) = {(q₁, ε)}. Dari δ(q₀, 1, 0) = {(q₁, ε)} diperoleh [q₀, 0, q₁] → 1. Dari δ(q₀, 0, Z₀) = {(q₀, 0Z₀)}, dengan r₁=q₁, r₂=q₁, diperoleh [q₀, Z₀, q₁] → 0[q₀, 0, q₁][q₁, Z₀, q₁]. Latihan: Berapa variabel tripel [p, X, q] potensial jika |Q| = 3 dan |Γ| = 2? (kunci: 3 × 2 × 3 = 18 variabel).</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian ini menunjukkan eksistensi CFL = L(PDA); dalam praktik kompilator, bahasa biasanya langsung dirancang sebagai CFG.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi bukti dua arah bahwa CFG dan PDA memiliki daya komputasi yang sama.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan a = ε pada aturan [p, X, r] → a atau tidak mengenumerasi semua kombinasi state perantara r₁...r_k.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Deterministic PDA (DPDA), DCFL, dan Batas Bahasa Bebas Konteks</h2></summary>
<p><strong>Catatan:</strong> Membedakan DCFL dari CFL umum, membuktikan batas CFL dengan Pumping Lemma, dan meninjau ketertutupan.</p>
<details>
<summary><h3>A. Definisi DPDA, Kondisi Deterministik, dan Endmarker $</h3></summary>
<p><strong>Catatan:</strong> Menetapkan syarat determinisme PDA dan alasan empty stack membatasi DPDA tanpa endmarker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa dua syarat determinisme PDA dan menjelaskan fungsi endmarker $.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat 1: |δ(q, a, X)| ≤ 1 untuk semua q ∈ Q, a ∈ Σ ∪ {ε}, X ∈ Γ.</li>
<li>Syarat 2: jika δ(q, ε, X) ≠ ∅, maka δ(q, a, X) = ∅ untuk semua a ∈ Σ.</li>
<li>Penerimaan empty stack DPDA bersifat prefix-free: string yang diterima tak boleh menjadi prefiks sejati string lain yang diterima; endmarker $ mengatasi batasan ini.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.4.1–6.4.2 (Teorema 6.19–6.20); Ginsburg &amp; Greibach (1966, Deterministic Context Free Languages, Inf. Control 9(6):620–648).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PDA P = (Q, Σ, Γ, δ, q₀, Z₀, F) adalah deterministik (DPDA) jika untuk setiap q ∈ Q dan X ∈ Γ: (1) |δ(q, a, X)| ≤ 1 untuk tiap a ∈ Σ ∪ {ε}; (2) δ(q, ε, X) ≠ ∅ mengimplikasikan δ(q, a, X) = ∅ untuk seluruh a ∈ Σ. Bahasa yang diterima DPDA melalui final state disebut DCFL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat tabel δ(q, a, X) untuk a ∈ Σ dan ε. 2) Pastikan tiap sel memuat paling banyak satu pasangan (p, γ). 3) Pastikan kolom ε dan kolom a ∈ Σ tidak sama-sama terisi pada baris X di state q. 4) Untuk pengenalan empty stack atas L yang bukan prefix-free, gunakan L$ dengan $ ∉ Σ.</p>
<h4>Contoh &amp; latihan</h4>
<p>L = {0ⁿ1ⁿ | n ≥ 1} adalah DCFL: di q₀, baca 0 dan push 0; saat membaca 1, pindah ke q₁ dan pop 0; di q₁, baca 1 dan pop 0. Transisi ε pada puncak Z₀ hanya aktif di q₁, tanpa transisi 0 atau 1 yang bentrok. Sebaliknya, L = {0ⁿ1ⁿ} ∪ {0ⁿ1^{2n}} bukan DCFL. Latihan: Mengapa L = {a, aa} tak dapat dikenali DPDA empty stack tanpa endmarker $? (kunci: 'a' adalah prefiks sejati dari 'aa').</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan definisi standar DPDA dengan penerimaan final state untuk kelas DCFL.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar bagi kelas bahasa yang dapat di-parse LR(1) pada Bab 12 (DCFL = L(LR(1))).</p>
<h4>Kesalahan umum</h4>
<p>DPDA boleh memiliki transisi-ε, asalkan pada pasangan (q, X) yang sama tidak ada transisi simbol masukan.</p>
</details>
<details>
<summary><h3>B. Bahasa Bebas Konteks Deterministik (DCFL) vs CFL Nondeterministik (Palindrom)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan daya ekspresif DPDA dan NPDA serta menunjukkan Reguler ⊂neq DCFL ⊂neq CFL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan DCFL seperti wcw^R dari CFL nondeterministik seperti ww^R dan memahami ketertutupan komplemen DCFL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisah DCFL dan CFL: L_c = {wcw^R | w ∈ {a, b}*} adalah DCFL karena penanda tengah 'c'; L_pal = {ww^R | w ∈ {a, b}*} adalah CFL, tetapi bukan DCFL.</li>
<li>DCFL tertutup terhadap komplemen: jika L ∈ DCFL maka L̄ ∈ DCFL; CFL umum tidak tertutup terhadap komplemen.</li>
<li>Setiap DCFL memiliki CFG tak ambigu (DCFL ⊂ Unambiguous CFL).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6 §6.4.3 (Teorema 6.21–6.22); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.4 (Soal 2.54–2.56).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DCFL terletak tepat di antara bahasa reguler dan CFL: Reguler ⊂neq DCFL ⊂neq CFL. DPDA memerlukan penanda eksplisit, seperti 'c' di wcw^R, untuk beralih dari push ke pop; NPDA dapat menebak titik tengah ww^R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk DCFL, cari petunjuk deterministik seperti delimiter atau tanda awal/akhir. 2) Untuk menguji kemungkinan bukan DCFL, periksa apakah pengenal harus menebak titik balik atau memilih rasio eksponen, misalnya aⁿbⁿ atau aⁿb^{2n}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada {wcw^R}, DPDA mem-push simbol sebelum 'c', lalu berpindah ke mode pop dan mencocokkan sisa string. Pada {ww^R}, DPDA saat membaca 'aaaa' tak tahu apakah titik tengahnya di indeks 2 atau 4; karena itu bahasa ini bukan DCFL. Latihan: Apakah L = {aⁿbⁿ} ∪ {aⁿb^{2n}} DCFL? (kunci: bukan, sebab saat mulai membaca b setelah aⁿ, DPDA tak tahu apakah harus mem-pop satu per satu atau satu per dua b).</p>
<h4>Batas Cakupan</h4>
<p>Menekankan inklusi kelas dan intuisi pemisah; bukti formal komplemen DPDA (dengan menghindari loop-ε) dirujuk ke Hopcroft §6.4.3.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan bahwa parser deterministik kompilator (LL/LR) mencakup subkelas DCFL, sedangkan CYK/Earley (Bab 7) mencakup seluruh CFL.</p>
<h4>Kesalahan umum</h4>
<p>Tidak semua CFL tak ambigu termasuk DCFL; L = {ww^R} bukan DCFL, terlepas dari CFG yang digunakan.</p>
</details>
<details>
<summary><h3>C. Lemma Pemompaan (Pumping Lemma) untuk Bahasa Bebas Konteks</h3></summary>
<p><strong>Catatan:</strong> Merumuskan alat utama untuk membuktikan bahasa berada di luar kelas CFL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan syarat Pumping Lemma CFL (p dan dekomposisi uvxyz) serta kaitannya dengan pohon parse CNF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika L CFL, ada p ≥ 1 sehingga setiap z ∈ L dengan |z| ≥ p dapat ditulis z = uvxyz, dengan (1) |vxy| ≤ p, (2) |vy| ≥ 1, dan (3) uv^i x y^i z ∈ L untuk setiap i ≥ 0.</li>
<li>Bukti pohon parse CNF: pilih p = 2^{|V|}; string dengan panjang ≥ p memaksa jalur sepanjang ≥ |V| + 1, sehingga variabel A berulang pada segmen bawah.</li>
<li>Berbeda dari Pumping Lemma Reguler, pemompaan berlangsung serentak pada dua sisi, v dan y.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.3 (Teorema 2.34); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.2.1 (Teorema 7.18).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika L CFL, terdapat p ≥ 1 sehingga setiap s ∈ L dengan |s| ≥ p dapat dipecah menjadi s = uvxyz, dengan (1) uv^i x y^i z ∈ L untuk tiap i ≥ 0, (2) |vy| &gt; 0, dan (3) |vxy| ≤ p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti kontradiksi: 1) Andaikan L CFL dengan panjang pemompaan p. 2) Pilih s ∈ L bergantung pada p, dengan |s| ≥ p. 3) Tinjau semua partisi s = uvxyz yang memenuhi |vxy| ≤ p dan |vy| ≥ 1. 4) Untuk tiap kasus, pilih i (sering 0 atau 2) sehingga uv^i x y^i z ∉ L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Syarat |vxy| ≤ p penting. Pada s = a^p b^p c^p, jendela vxy tak mungkin memuat 'a' dan 'c' sekaligus; jadi hanya mencakup paling banyak dua jenis simbol bersebelahan. Latihan: Jika pohon parse CNF memiliki |V| = 4 variabel, berapa p = 2^{|V|}? (kunci: p = 16).</p>
<h4>Batas Cakupan</h4>
<p>Syarat ini perlu, bukan cukup; seperti Pumping Lemma Reguler, digunakan untuk membuktikan bahasa bukan CFL.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada Subbab D untuk membuktikan bahasa klasik non-CFL.</p>
<h4>Kesalahan umum</h4>
<p>v atau y boleh ε, tetapi |vy| harus positif. Jangan lewatkan kasus vxy melintasi batas blok huruf.</p>
</details>
<details>
<summary><h3>D. Pembuktian Bahasa Non-CFL (aⁿbⁿcⁿ, ww, a^p prima)</h3></summary>
<p><strong>Catatan:</strong> Menerapkan Pumping Lemma CFL pada tiga contoh dasar bahasa non-CFL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun bukti kontradiksi yang mencakup letak jendela vxy pada aⁿbⁿcⁿ, ww, dan a^p.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buktikan L₁ = {aⁿbⁿcⁿ | n ≥ 0} ∉ CFL dengan s = a^p b^p c^p dan dua kasus letak vxy.</li>
<li>Buktikan L₂ = {ww | w ∈ {0, 1}*} ∉ CFL dengan s = 0^p 1^p 0^p 1^p.</li>
<li>Buktikan L₃ = {a^p | p prima} ∉ CFL, sebab bahasa unair CFL selalu reguler / Teorema Parikh.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.3 (Contoh 2.36–2.38); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.2.2–7.2.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketiga bahasa ini melampaui kemampuan stack tunggal LIFO: aⁿbⁿcⁿ memerlukan pencocokan tiga besaran; ww memerlukan pencocokan sehadap paruh awal dan akhir; bilangan prima memerlukan operasi aritmetika non-linier.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk aⁿbⁿcⁿ, pilih s = a^p b^p c^p. Karena |vxy| ≤ p, jendela tak memuat 'a' dan 'c' sekaligus. Kasus 1: vxy pada satu blok atau blok a-b; i = 2 menambah a/b, sedangkan c tetap p, sehingga keluar dari L₁. Kasus 2: vxy pada blok b-c; i = 2 menambah b/c, sedangkan a tetap p. 2) Untuk ww, pilih s = 0^p 1^p 0^p 1^p dan uji i = 0. Jika vxy melintasi titik tengah 1^p 0^p, uxz merusak kesamaan kedua paruh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk {ww}, jika vxy berada seluruhnya di paruh pertama 0^p 1^p, i = 0 mengurangi simbol di paruh kiri, sedangkan paruh kanan tetap 0^p 1^p; hasilnya bukan ww. Jika vxy melintasi titik tengah, i = 0 mengurangi jumlah 1 di paruh pertama atau 0 di paruh kedua sehingga paruh tak identik. Latihan: Mengapa s = 0^p 1^p 0^p 1^p lebih baik daripada s = 0^p 0^p untuk {ww}? (kunci: 0^p 0^p = 0^{2p} bisa dipompa dan tetap genap!).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada Pumping Lemma langsung; bukti melalui irisan dengan bahasa reguler dibahas di Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas ekspresivitas CFG sebelum pembahasan Mesin Turing di Buku 14.</p>
<h4>Kesalahan umum</h4>
<p>Pilih string uji yang ketat dan bahas semua kemungkinan, termasuk vxy yang melintasi batas blok.</p>
</details>
<details>
<summary><h3>E. Sifat Ketertutupan CFL dan Masalah Keputusan Dasar</h3></summary>
<p><strong>Catatan:</strong> Merangkum operasi yang mempertahankan keanggotaan CFL dan yang tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketertutupan CFL terhadap ∪, ·, * serta ketidaktertutupannya terhadap ∩ dan komplemen, termasuk trik irisan reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tertutup terhadap gabungan (S → S₁|S₂), konkatenasi (S → S₁S₂), Kleene Star (S → S₁S | ε), pembalikan (balik ruas kanan), dan homomorfisme.</li>
<li>Tidak tertutup terhadap irisan (L₁ ∩ L₂) atau komplemen (L̄).</li>
<li>Jika L CFL dan R reguler, L ∩ R pasti CFL melalui konstruksi produk PDA × DFA.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.3–7.4 (Teorema 7.24–7.27); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.3 &amp; Bab 4 §4.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFL tertutup terhadap gabungan, konkatenasi, bintang Kleene, pembalikan, homomorfisme, dan irisan dengan bahasa reguler. Namun, irisan dua CFL tidak selalu CFL: {aⁿbⁿcᵐ} ∩ {aᵐbⁿcⁿ} = {aⁿbⁿcⁿ} ∉ CFL. Karena hukum De Morgan, CFL juga tidak tertutup terhadap komplemen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Trik membuktikan non-CFL dengan irisan reguler: 1) Misalkan L diduga bukan CFL. 2) Pilih R reguler yang sederhana, misalnya 0*1*0*1*. 3) Buktikan L ∩ R bukan CFL, misalnya isomorfik dengan aⁿbⁿcⁿ atau 0ⁿ1ⁿ0ⁿ1ⁿ. 4) Simpulkan L bukan CFL: jika L CFL, maka L ∩ R wajib CFL, kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membuktikan L = {w ∈ {a, b, c}* | n_a(w) = n_b(w) = n_c(w)} bukan CFL, iris dengan R = a*b*c*. Hasilnya L ∩ R = {aⁿbⁿcⁿ | n ≥ 0} ∉ CFL, sehingga L bukan CFL. Latihan: Mengapa irisan dua CFL bisa gagal tertutup, sedangkan CFL ∩ Reguler tetap CFL? (kunci: state DFA berhingga hanya menambah kontrol pada PDA yang memakai satu stack).</p>
<h4>Batas Cakupan</h4>
<p>Masalah keputusan yang terputuskan (keanggotaan, kekosongan, keberhinggaan) dan tak terputuskan (kesetaraan, ambiguitas) dirangkum di Bab 18.C.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan cara alternatif membuktikan non-CFL yang sering lebih cepat daripada Pumping Lemma langsung.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap irisan dua CFL selalu CFL, seperti halnya bahasa reguler.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Algoritma Parsing Umum: CYK dan Earley</h2></summary>
<p><strong>Catatan:</strong> Dua algoritma parsing polinomial untuk seluruh CFG, termasuk tata bahasa ambigu dan rekursif kiri: CYK (berbasis CNF) dan Earley (tanpa konversi CNF).</p>
<details>
<summary><h3>A. Pemrograman Dinamis Cocke–Younger–Kasami (CYK) pada CNF</h3></summary>
<p><strong>Catatan:</strong> Pemrograman dinamis bawah-ke-atas pada tabel segitiga untuk menguji keanggotaan string dalam CFG berbentuk CNF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan relasi rekurensi tabel CYK X_{i,j} untuk tata bahasa berbentuk Bentuk Normal Chomsky.</p>
<h4>Poin bahasan</h4>
<ul>
<li>CYK mensyaratkan tata bahasa CNF (A → BC | a) dan string uji w = a₁a₂...a_n, n ≥ 1 (kasus ε dicek langsung lewat S → ε).</li>
<li>Definisi sel X_{i,j} = {A ∈ V | A ⇒* a_i a_{i+1}...a_j}, untuk 1 ≤ i ≤ j ≤ n.</li>
<li>Relasi rekurensi: A ∈ X_{i,j} ↔ ∃k (i ≤ k &lt; j) dan ∃(A → BC ∈ P), dengan B ∈ X_{i,k} dan C ∈ X_{k+1,j}.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.4.4 (Teorema 7.33); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 7 §7.1 (Teorema 7.16).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CYK mengisi matriks segitiga n × n dari bawah ke atas. Setiap X_{i,j} memuat variabel yang dapat menurunkan substring a_i...a_j. Pengisian mengikuti panjang substring l = j − i + 1, dari l = 1 hingga n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Basis (l = 1): untuk i = 1..n, X_{i,i} = {A ∈ V | A → a_i ∈ P}. 2) Induksi (l = 2..n): untuk i = 1..n−l+1 dan j = i+l−1, kosongkan X_{i,j}; untuk k = i..j−1, jika ada produksi A → BC dengan B ∈ X_{i,k} dan C ∈ X_{k+1,j}, tambahkan A ke X_{i,j}. 3) Terima w jika S ∈ X_{1,n}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada CNF S → AB | BC, A → BA | a, B → CC | b, C → AB | a dan w = 'baaba' (n = 5): l=1 memberi X₁₁={B}, X₂₂={A,C}, X₃₃={A,C}, X₄₄={B}, X₅₅={A,C}. Pada l=2: X₁₂ dari B×{A,C} → {S,A} (karena S→BA? bukan, A→BA dan S→BC!). Latihan: Apa isi X_{1,n} bila w ∈ L(G)? (kunci: S ∈ X_{1,n}).</p>
<h4>Batas Cakupan</h4>
<p>Khusus untuk CFG CNF; CFG umum perlu dikonversi dulu lewat Bab 4.B–C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bukti bahwa keanggotaan CFG (A_CFG) dapat diputuskan dalam waktu polinomial (Bab 18.C).</p>
<h4>Kesalahan umum</h4>
<p>Mengisi tabel per baris tanpa memperhatikan panjang substring l = j − i + 1, sehingga X_{i,k} atau X_{k+1,j} belum tersedia.</p>
</details>
<details>
<summary><h3>B. Pengisian Tabel Segitiga CYK O(n³ |G|) dan Rekonstruksi Pohon Parse</h3></summary>
<p><strong>Catatan:</strong> Pengisian tabel CYK, analisis kompleksitas O(n³|G|), dan rekonstruksi pohon parse.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengisi tabel CYK, menganalisis biaya O(n³|G|), dan merekonstruksi pohon parse.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kompleksitas waktu CYK: O(n²) sel × O(n) titik belah k × O(|P|) aturan = O(n³ |G|); ruang O(n² |V|).</li>
<li>Simpan pointer balik (backpointer) (k, B, C) pada setiap entri X_{i,j} untuk merekonstruksi pohon parse.</li>
<li>Pada tata bahasa ambigu, satu sel X_{i,j} dapat menyimpan beberapa backpointer untuk variabel A yang sama.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.4.4 (Gambar 7.12); Grune &amp; Jacobs (2008, Parsing Techniques: A Practical Guide, Ed. 2, ISBN 978-0387202488) Bab 4 §4.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel CYK segitiga karena hanya pasangan i ≤ j yang valid, sehingga terdapat n(n + 1)/2 sel. Catat tripel asal (k, B, C) saat A ditambahkan ke X_{i,j}; pohon parse atau hutan parse ambigu dapat direkonstruksi top-down dari S di X_{1,n}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung sel untuk panjang l = 1 hingga l = n. 2) Catat backpointer A → (B@X_{i,k}, C@X_{k+1,j}). 3) Jika S ∈ X_{1,n}, telusuri rekursif dari (1, n, S) untuk mencetak pohon parse biner. 4) Total waktu dihitung dengan n(n−1)/2 × rata-rata n/3 × |P|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan CNF S → AB | BC, A → BA | a, B → CC | b, C → AB | a dan w = 'baaba': l=1: {B}, {A,C}, {A,C}, {B}, {A,C}; l=2: X₁₂={S,A} (S→BC, A→BA), X₂₃={B} (B→CC), X₃₄={S,B}? (A→a,C→a; A,C×B → S→AB, C→AB → {S,C}), X₄₅={S,A}. Teruskan hingga l=5: X₁₅ memuat S, A, C sehingga 'baaba' DITERIMA! Latihan: Berapa jumlah sel yang diisi dalam tabel CYK untuk string sepanjang n = 6? (kunci: 6×7/2 = 21 sel).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup pengenalan dan rekonstruksi pohon CNF; pemetaan balik aturan BIN/DEL diperlukan untuk mengembalikan pohon ke tata bahasa asli.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas kinerja parsing CFG umum berbasis matriks sebelum metode Valiant.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kompleksitas CYK sebagai O(n²) karena mengabaikan loop titik pemisah k dari i hingga j − 1.</p>
</details>
<details>
<summary><h3>C. Algoritma Earley: State Item [A → α · β, i] untuk CFG Sembarang</h3></summary>
<p><strong>Catatan:</strong> Earley memproses CFG sembarang dari kiri ke kanan tanpa konversi CNF atau penghapusan rekursi kiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami item Earley [A → α · β, i] dan himpunan chart S(0)..S(n) untuk string panjang n.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Item Earley di chart S(k), [A → α · β, i], menyatakan α cocok dengan masukan a_{i+1}...a_k dan β masih diharapkan.</li>
<li>Chart S(0), S(1), ..., S(n): S(k) memuat item aktif atau selesai setelah membaca k token pertama.</li>
<li>Earley bekerja langsung pada CFG asli, termasuk aturan-ε, unit, dan rekursi kiri.</li>
<li>Rujukan: Earley (1970, An Efficient Context-Free Parsing Algorithm, Commun. ACM 13(2):94–102); Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 7 §7.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Earley membangun n + 1 chart S(0), ..., S(n) untuk w = a₁...a_n. Item [A → α · β, i] ∈ S(k) menyatakan produksi A → αβ telah mengenali prefiks α pada rentang [i, k]; titik '·' menandai posisi terkini dan i adalah indeks awal pencocokan A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi S(0) dengan [γ → · S, 0] (aturan awal beraugmentasi γ → S). 2) Proses S(k), k = 0..n, dengan Predictor, Scanner, dan Completer hingga tidak bertambah. 3) Terima w jika [γ → S ·, 0] ∈ S(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E → E + T | T dan masukan '2 + 3': S(0) memuat [γ → · E, 0], [E → · E + T, 0], [E → · T, 0]. Setelah '2' terbaca di S(1), item [T → num ·, 0] lengkap dan memicu [E → T ·, 0] serta [E → E · + T, 0] di S(1). Latihan: Apa arti [E → E + · T, 0] ∈ S(2)? (kunci: 'E +' cocok dari posisi 0 hingga 2, dan kini mengharapkan T mulai posisi 2).</p>
<h4>Batas Cakupan</h4>
<p>Membahas item dan chart; tiga operasi serta penanganan ε-produksi dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani algoritma dinamis umum (CYK) dan item bertitik '·' pada parser LR (Bab 11–13).</p>
<h4>Kesalahan umum</h4>
<p>Mengira i pada [A → α · β, i] adalah posisi titik '·', padahal i adalah indeks AWAL ruas kiri A.</p>
</details>
<details>
<summary><h3>D. Tiga Operasi Earley (Predictor, Scanner, Completer) dan Penanganan ε-Produksi</h3></summary>
<p><strong>Catatan:</strong> Mekanisme tiga operasi Earley dan perbaikan Aycock–Horspool untuk produksi-ε.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan Predictor, Scanner, dan Completer pada CFG contoh serta menangani variabel nullable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Predictor: jika [A → α · Bβ, i] ∈ S(k) dan B → γ ∈ P, tambahkan [B → · γ, k] ke S(k).</li>
<li>Scanner: jika [A → α · aβ, i] ∈ S(k) dan a_{k+1} = a, tambahkan [A → αa · β, i] ke S(k + 1).</li>
<li>Completer: jika [B → γ ·, j] ∈ S(k), cari [A → α · Bβ, i] ∈ S(j) dan tambahkan [A → αB · β, i] ke S(k).</li>
<li>Rujukan: Earley (1970, Commun. ACM 13(2):94–102); Aycock &amp; Horspool (2002, Practical Earley Parsing, Comput. J. 45(6):620–630).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada setiap k = 0..n, proses tiap item S(k) sekali tanpa duplikasi. Predictor memprediksi non-terminal setelah titik; Scanner mencocokkan terminal dengan a_{k+1} dan memajukan item ke S(k+1); Completer memajukan item pemanggil di S(j) saat B selesai dikenali di k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Proses item baru di S(k) berdasarkan simbol setelah '·': variabel B → Predictor; terminal a → Scanner; akhir aturan → Completer. 2) Perbaikan ε (Aycock–Horspool): jika Predictor menemui [A → α · Bβ, i] dan B nullable, tambahkan juga [A → αB · β, i] ke S(k) agar tidak terjebak urutan pemrosesan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lacak S → SS | a dengan w = 'aa': S(0) = {[γ→·S,0], [S→·SS,0], [S→·a,0]}. Scanner pada 'a₁=a' mengisi S(1) = {[S→a·,0]}. Completer di S(1) memajukan [γ→·S,0] dan [S→·SS,0] di S(0) menjadi [γ→S·,0] dan [S→S·S,0] di S(1). Predictor di S(1) menambah [S→·SS,1], [S→·a,1]. Scanner 'a₂=a' ke S(2) menghasilkan [S→S·,0] dan [γ→S·,0] ∈ S(2) → DITERIMA! Latihan: Operasi mana yang memindahkan item dari S(k) ke S(k+1)? (kunci: hanya Scanner).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup pengenalan string dan struktur chart Earley; rekonstruksi SPPF (Shared Packed Parse Forest) mengikuti pointer Completer.</p>
<h4>Keterkaitan</h4>
<p>Earley menangani rekursi kiri dan kanan tanpa transformasi tata bahasa.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memproses ulang item baru yang ditambahkan Completer ke S(k), padahal item itu dapat memicu Predictor/Completer lagi pada chart yang sama.</p>
</details>
<details>
<summary><h3>E. Perbandingan Kompleksitas CYK vs Earley</h3></summary>
<p><strong>Catatan:</strong> Perbandingan performa teoretis dan praktis CYK dengan Earley pada tata bahasa umum, tak ambigu, dan deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih CYK atau Earley berdasarkan kelas tata bahasa serta memahami batas O(n³), O(n²), dan O(n).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kompleksitas CYK: selalu Θ(n³ |G|), baik kasus terbaik maupun terburuk, karena seluruh tabel segitiga diisi.</li>
<li>Kompleksitas Earley: O(n³) pada CFG ambigu umum, O(n²) pada SEMUA CFG tak ambigu, dan O(n) pada sebagian besar tata bahasa LR(k)/terikat.</li>
<li>Trade-off: Earley tak perlu konversi CNF dan lebih cepat pada kode nyata, tetapi memiliki overhead set/hashing per chart.</li>
<li>Rujukan: Earley (1970, Commun. ACM 13(2):94–102 §4); Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 7 §7.2 &amp; Bab 4 §4.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CYK selalu menjalankan O(n³) operasi karena bottom-up tanpa prediksi top-down. Earley memprediksi dari S; pada tata bahasa tak ambigu jumlah item di S(k) dibatasi O(k), sehingga total O(n²). Pada tata bahasa deterministik terbatas seperti LR, jumlah item per chart O(1), sehingga total O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Earley untuk tata bahasa non-CNF, ambiguitas lokal (misalnya NLP atau bahasa ekspresi fleksibel), atau tata bahasa umumnya tak ambigu. 2) Gunakan CYK untuk CNF kecil bila diinginkan implementasi matriks bit/GPU paralel yang sederhana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1.000 token pada tata bahasa ekspresi tak ambigu: CYK memproses ~1,67 × 10⁸ langkah k, sedangkan Earley dengan ~15 item/chart hanya ~15.000 operasi (ribuan kali lebih cepat!). Latihan: Mengapa S → SS | a membuat Earley berbiaya Θ(n³), sedangkan S → aS | a hanya O(n)? (kunci: S → SS | a ambigu dengan bilangan Catalan pohon parse sehingga tiap S(k) memuat Θ(k) item asal j berbeda).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup analisis kompleksitas; parser linier O(n) khusus kompilator (LL dan LR) dibahas mulai Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup parser CFG umum (Bab 7) sebelum parser deterministik top-down dan bottom-up.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Earley selalu O(n); pada CFG ambigu seperti S → SS | a, Earley tetap membutuhkan O(n³).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Fondasi Parsing Top-Down dan Himpunan FIRST / FOLLOW</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan parsing top-down deterministik melalui algoritma titik tetap FIRST dan FOLLOW serta syarat tata bahasa LL(1).</p>
<details>
<summary><h3>A. Konsep Parsing Top-Down dan Masalah Backtracking pada Recursive Descent</h3></summary>
<p><strong>Catatan:</strong> Menguraikan pembentukan pohon parse dari akar S ke daun dan kelemahan backtracking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menelusuri recursive descent sederhana dan menjelaskan kegagalan backtracking akibat rekursi kiri atau kompleksitas eksponensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parsing top-down menelusuri derivasi leftmost dari S menuju masukan w, dengan pointer masukan maju.</li>
<li>Recursive descent umum mencoba produksi satu per satu dan backtrack saat gagal.</li>
<li>Backtracking dapat menyebabkan (1) perulangan tak berhingga pada rekursi kiri; (2) waktu eksponensial O(2^n) untuk alternatif berprefiks sama.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.1; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parser top-down membangun pohon parse dari akar S ke daun dengan mencocokkan terminal dari kiri ke kanan. Jika tata bahasa tidak deterministik untuk 1 lookahead, recursive descent melakukan backtracking, yang berbiaya eksponensial dan menyulitkan aksi semantik serta pelaporan galat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Petakan setiap non-terminal A ke fungsi parse_A(). 2) Fungsi mencoba produksi A → X₁...X_k dengan memanggil parse_X_i() atau mencocokkan terminal. 3) Jika gagal, pulihkan pointer ke awal parse_A() dan coba alternatif lain. 4) Hindari backtracking dengan parser prediktif LL(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → cAd, A → ab | a dan w = 'cad': parse_S mencocokkan 'c', lalu parse_A mencoba 'ab'. Setelah 'a' cocok tetapi 'b' gagal terhadap 'd', parser kembali ke posisi 'a' dan mencoba 'a'. Produksi itu cocok; S kemudian mencocokkan 'd' dan berhasil. Latihan: Apa akibatnya jika parse_E() menjalankan E → E + T tanpa menghapus rekursi kiri? (kunci: rekursi tak berhingga / stack overflow sebelum membaca token).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep top-down dan motivasi parsing prediktif; implementasi recursive descent prediktif dibahas di Bab 9.A.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan penghapusan rekursi kiri (Bab 3.D) dengan kebutuhan FIRST dan FOLLOW (Subbab B–C).</p>
<h4>Kesalahan umum</h4>
<p>Backtracking sulit dipadukan dengan aksi semantik yang mencetak kode atau mengubah tabel simbol karena efek sampingnya harus dibatalkan.</p>
</details>
<details>
<summary><h3>B. Definisi dan Algoritma Titik Tetap Himpunan FIRST(α)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan terminal yang dapat mengawali string turunan dari α dan aturan penghitungannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung FIRST(X) untuk setiap simbol dan FIRST(α) untuk rangkaian α ∈ (V ∪ T)*.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi: FIRST(α) = {a ∈ T | α ⇒* aβ}, ditambah ε jika α ⇒* ε.</li>
<li>Aturan dasar: FIRST(a) = {a}; jika X → ε ∈ P, maka ε ∈ FIRST(X).</li>
<li>Untuk X → Y₁Y₂...Y_k, tambahkan FIRST(Y₁)\{ε}; lanjutkan ke simbol berikutnya jika simbol sebelumnya nullable. Tambahkan ε jika semua Y_i nullable.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.2 (hlm. 221–222); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>FIRST(α) memuat terminal yang dapat menjadi simbol pertama string turunan α, serta ε jika α ⇒* ε. Untuk α = X₁X₂...X_m, proses bergerak dari kiri selama simbol sebelumnya nullable.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk a ∈ T, FIRST(a) = {a}. 2) Ulangi hingga konvergen: untuk X → Y₁...Y_k, tambahkan FIRST(Y₁)\{ε} ke FIRST(X). Untuk i = 1..k−1, jika ε ∈ FIRST(Y₁)∩...∩FIRST(Y_i), tambahkan FIRST(Y_{i+1})\{ε}. Tambahkan ε jika semua Y_j nullable atau terdapat aturan X → ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E → T E', E' → + T E' | ε, T → F T', T' → * F T' | ε, F → ( E ) | id: FIRST(F) = {'(', id}; FIRST(T') = {'*', ε}; FIRST(T) = FIRST(F) = {'(', id}; FIRST(E') = {'+', ε}; FIRST(E) = FIRST(T) = {'(', id}. Latihan: Jika S → ABC, A → a | ε, B → b | ε, C → c, tentukan FIRST(S) (kunci: {a, b, c}, tanpa ε karena C tidak nullable).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada lookahead 1-token (k = 1); generalisasi FIRST_k(α) dibahas singkat pada Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>FIRST menjadi komponen tabel LL(1), dipakai bersama FOLLOW (Subbab C), dan juga digunakan LR(1) pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Jangan berhenti pada Y₁ jika simbol itu nullable; ε masuk FIRST(X) hanya jika seluruh Y₁..Y_k nullable.</p>
</details>
<details>
<summary><h3>C. Definisi dan Algoritma Titik Tetap Himpunan FOLLOW(A)</h3></summary>
<p><strong>Catatan:</strong> Menentukan terminal yang dapat muncul tepat setelah variabel A dalam bentuk sentensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung FOLLOW(A) bagi setiap non-terminal A ∈ V secara iteratif hingga titik tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi: FOLLOW(A) = {a ∈ T | S ⇒* αAaβ}, ditambah $ jika S ⇒* αA.</li>
<li>Aturan 1: masukkan $ ke FOLLOW(S), sebab simbol awal dapat diikuti akhir masukan.</li>
<li>Untuk B → αAβ, tambahkan FIRST(β)\{ε} ke FOLLOW(A); jika β = ε atau ε ∈ FIRST(β), tambahkan FOLLOW(B).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.2 (hlm. 221–222); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>FOLLOW(A), untuk A ∈ V, memuat terminal (termasuk endmarker $) yang dapat muncul tepat setelah A dalam bentuk sentensial turunan S. FOLLOW(A) tidak pernah memuat ε.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi FOLLOW(S) = {$}; FOLLOW(A) = ∅ untuk A ≠ S. 2) Ulangi hingga konvergen, untuk tiap B → αAβ: (a) tambahkan FIRST(β)\{ε} ke FOLLOW(A); (b) jika β = ε atau ε ∈ FIRST(β), tambahkan FOLLOW(B) ke FOLLOW(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tata bahasa ekspresi Subbab B: FOLLOW(E) = {')', $}, dari S=E dan F→(E). Karena E' berada di akhir E → T E', FOLLOW(E') = {')', $}. FOLLOW(T) memuat FIRST(E')\{ε} = {'+'} dan FOLLOW(E), sehingga FOLLOW(T) = {'+', ')', $}. Maka FOLLOW(T') = {'+', ')', $} dan FOLLOW(F) = {'*', '+', ')', $}. Latihan: Pada S → AaAb, A → ε, tentukan FOLLOW(A) (kunci: {a, b}).</p>
<h4>Batas Cakupan</h4>
<p>FOLLOW global digunakan pada LL(1) dan SLR(1) (Bab 11.D); LR(1) memakai lookahead spesifik per item.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi FIRST pada Subbab B untuk menguji syarat LL(1) pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Jangan masukkan ε ke FOLLOW(A); salin FOLLOW(B) jika β setelah A nullable (ε ∈ FIRST(β)).</p>
</details>
<details>
<summary><h3>D. Syarat Tata Bahasa LL(1) melalui FIRST dan FOLLOW</h3></summary>
<p><strong>Catatan:</strong> Merumuskan kriteria perlu dan cukup agar CFG dapat diparse prediktif dengan 1 token lookahead.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji tiga syarat LL(1) pada pasangan produksi dengan ruas kiri sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LL(1) berarti Left-to-right scan, Leftmost derivation, 1 token lookahead.</li>
<li>Untuk A → α | β (α ≠ β), syarat pertama ialah FIRST(α) ∩ FIRST(β) = ∅.</li>
<li>Jika salah satu alternatif nullable, keduanya tidak boleh sama-sama menurunkan ε; jika β ⇒* ε, harus berlaku FIRST(α) ∩ FOLLOW(A) = ∅, dan sebaliknya.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.3 (hlm. 223); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 (teori terkait DCFL).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CFG G termasuk LL(1) jika dan hanya jika untuk setiap produksi berbeda A → α dan A → β: FIRST keduanya saling lepas; paling banyak satu alternatif menurunkan ε; dan jika β ⇒* ε, FIRST(α) ∩ FOLLOW(A) = ∅ agar parser dapat memilih α atau ε.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung FIRST dan FOLLOW semua variabel. 2) Untuk setiap A dengan produksi A → α_1 | ... | α_k, hitung DS(A → α_i) = FIRST(α_i) jika α_i ⇏* ε, atau (FIRST(α_i)\{ε}) ∪ FOLLOW(A) jika α_i ⇒* ε. 3) G LL(1) ↔ seluruh DS untuk A yang sama saling lepas berpasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji S → iEtSS' | a, S' → eS | ε, E → b (dangling-else): pada S, FIRST(iEtSS') = {i} dan FIRST(a) = {a}, saling lepas. Pada S', FIRST(eS) = {e}, sedangkan FOLLOW(S') = FOLLOW(S) = {e, $}, sebab S' dapat diikuti 'e' dari S → iEtSS' atau $. Irisannya {e} ∩ {e, $} = {e} ≠ ∅, sehingga bukan LL(1). Latihan: Apakah tata bahasa ekspresi E, E', T, T', F pada Subbab B–C LL(1)? (kunci: Ya, seluruh himpunan pengarah saling lepas).</p>
<h4>Batas Cakupan</h4>
<p>Membahas LL(1) pada CFG; disambiguasi prediktif di parser generator dibahas pada Bab 9.B dan Bab 16.C.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa tata bahasa ambigu, rekursif kiri, atau berprefiks sama gagal memenuhi syarat LL(1).</p>
<h4>Kesalahan umum</h4>
<p>Jangan hanya menguji FIRST(α) ∩ FIRST(β); periksa juga FIRST(α) ∩ FOLLOW(A) jika ada produksi nullable.</p>
</details>
<details>
<summary><h3>E. Hubungan LL(1) dengan Rekursi Kiri dan Left Factoring</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pelanggaran LL(1) akibat rekursi kiri dan prefiks bersama serta batas keberhasilan transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan kegagalan LL(1) akibat rekursi kiri dan mengubah tata bahasa non-LL(1) tertentu menjadi LL(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada rekursi kiri A → Aα | β, FIRST(β) ⊆ FIRST(A) ⊆ FIRST(Aα), sehingga FIRST(Aα) ∩ FIRST(β) ≠ ∅.</li>
<li>Pada prefiks bersama A → αβ | αγ, FIRST(α)\{ε} masuk ke kedua alternatif.</li>
<li>Transformasi tidak selalu berhasil: sejumlah bahasa DCFL, seperti {aⁿbⁿ} ∪ {aⁿcⁿ} atau konstruksi tertentu, tidak memiliki tata bahasa LL(1) meski tak ambigu.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.3.3–4.4.3; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tata bahasa ambigu, rekursif kiri, atau belum di-left-factoring tidak memenuhi LL(1). Eliminasi rekursi kiri (Bab 3.D) dan left factoring (Bab 3.E) diperlukan, tetapi tidak menjamin keberhasilan: L(LL(1)) ⊂neq L(LR(1)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa ambiguitas. 2) Hilangkan rekursi kiri langsung dan tak langsung. 3) Lakukan left factoring pada prefiks bersama. 4) Uji FIRST/FOLLOW (Subbab D); jika masih berkonflik, naikkan k (LL(k)) atau gunakan parser LR (Bab 10–13).</p>
<h4>Contoh &amp; latihan</h4>
<p>A → aB | aC bukan LL(1), sebab FIRST(aB) ∩ FIRST(aC) = {a}. Left factoring menghasilkan A → aA', A' → B | C; jika B → b dan C → c, FIRST(B) ∩ FIRST(C) = {b} ∩ {c} = ∅, sehingga LL(1). Sebaliknya, pada dangling-else (Subbab D), hasil factoring S' → eS | ε tetap berkonflik pada 'e'. Latihan: Mengapa A → Aα | β pasti gagal uji LL(1) jika L(β) ≠ ∅? (kunci: setiap terminal awal β juga mengawali Aα).</p>
<h4>Batas Cakupan</h4>
<p>Membahas transformasi tata bahasa LL(1); konstruksi parser LL(1) dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan penyederhanaan tata bahasa pada Bab 3.D–E dengan hierarki parser Bab 9–13.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap setiap tata bahasa tak ambigu dapat diubah menjadi LL(1) hanya dengan menghapus rekursi kiri dan melakukan left factoring.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Parsing Prediktif LL(1): Recursive Descent dan Tabel LL(1)</h2></summary>
<p><strong>Catatan:</strong> Implementasi parser LL(1) melalui recursive descent dan mesin stack berbasis tabel M[A, a], serta perluasan LL(k) dan pemulihan galat.</p>
<details>
<summary><h3>A. Perancangan Recursive Descent Parser Prediktif Tanpa Backtracking</h3></summary>
<p><strong>Catatan:</strong> Setiap non-terminal LL(1) menjadi prosedur rekursif yang memilih cabang berdasarkan satu token lookahead.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis pseudokode recursive descent prediktif dari tata bahasa LL(1) dengan pencocokan match(token).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan 1-ke-1: setiap non-terminal A menjadi parse_A(); setiap terminal t diproses oleh match(t).</li>
<li>Pilih cabang deterministik dengan 'if/switch (lookahead)' berdasarkan himpunan pengarah DS(A → α_i).</li>
<li>Untuk produksi ε, jika lookahead ∈ FOLLOW(A), parse_A() langsung return tanpa mengonsumsi token.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.1 &amp; §4.4.3; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Recursive descent prediktif menghapus backtracking dengan satu token lookahead. parse_A() memilih produksi melalui lookahead ∈ FIRST(α_i); untuk produksi ε, cabang default memeriksa lookahead ∈ FOLLOW(A), atau langsung kembali jika tak ada alternatif lain yang cocok dan galat diserahkan kepada pemanggil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sediakan match(expected): jika lookahead == expected, baca token berikutnya; jika tidak, laporkan error. 2) Untuk tiap A ∈ V, buat parse_A(): periksa lookahead terhadap FIRST tiap alternatif α_i; panggil parse_X() untuk non-terminal dan match(t) untuk terminal. 3) Pada cabang ε, return jika lookahead ∈ FOLLOW(A); selain itu error().</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E' → + T E' | ε dengan FOLLOW(E') = {')', $}: `parse_E_prime() { if (lookahead == '+') { match('+'); parse_T(); parse_E_prime(); } else if (lookahead in {')', '$'}) { return; } else error(); }`. Latihan: Tulis logika `parse_F()` untuk F → ( E ) | id (kunci: if '(' → match('('); parse_E(); match(')'); elif 'id' → match('id'); else error()).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada parser manual yang mudah dirawat dan disisipi aksi semantik; tabel otomatis dibahas di Subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Arsitektur populer untuk parser bahasa pemrograman tulisan tangan, seperti GCC modern, Go, Rust, dan Python PEG/LL.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memanggil advance/nextToken di match(t), atau tidak memeriksa FOLLOW(A) sehingga token ilegal diabaikan pada cabang ε.</p>
</details>
<details>
<summary><h3>B. Konstruksi Tabel Parsing LL(1) (M[A, a])</h3></summary>
<p><strong>Catatan:</strong> Menyusun matriks keputusan M[non-terminal, terminal/$] secara otomatis dari FIRST dan FOLLOW.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengisi tabel LL(1) dan mendeteksi sel berganda sebagai konflik non-LL(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dimensi M[A, a]: baris adalah non-terminal A ∈ V dan kolom terminal a ∈ T ∪ {$}.</li>
<li>Aturan 1: untuk setiap a ∈ FIRST(α), isi M[A, a] ← (A → α).</li>
<li>Aturan 2: jika ε ∈ FIRST(α), isi M[A, b] ← (A → α) untuk setiap b ∈ FOLLOW(A), termasuk $.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.3 (Algoritma 4.31); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.3 (Gambar 3.12).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel parsing prediktif M berisi produksi A → α atau penanda galat (kosong). CFG LL(1) jika dan hanya jika tak ada sel M[A, a] yang diisi lebih dari satu produksi (multiply-defined entry).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap produksi A → α ∈ P: (1) Untuk tiap terminal a ∈ FIRST(α)\{ε}, tambahkan A → α ke M[A, a]. (2) Jika ε ∈ FIRST(α), tambahkan A → α ke M[A, b] untuk tiap b ∈ FOLLOW(A), termasuk $. (3) Sel kosong menandakan error.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tata bahasa ekspresi LL(1) Bab 8.B–C: M[E, id] = (E → TE'), M[E, '('] = (E → TE'). M[E', '+'] = (E' → +TE'), M[E', ')'] = (E' → ε), M[E', $] = (E' → ε). Pada dangling-else S' → eS | ε, M[S', 'e'] berisi KEDUA produksi S' → eS DAN S' → ε (konflik!). Memilih S' → eS secara paksa memenuhi konvensi pencocokan else terdekat. Latihan: Isi baris T' untuk T' → *FT' dengan FOLLOW(T') = {'+', ')', $} (kunci: M[T','*']=T'→*FT'; M[T','+']=M[T',')']=M[T',$]=T'→ε).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penyusunan tabel; algoritma stack untuk menjalankannya dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan hubungan uji LL(1) Bab 8.D dengan tabel eksekusi.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi M[A, ε] (ε bukan kolom tabel), bukan kolom b ∈ FOLLOW(A) saat ε ∈ FIRST(α).</p>
</details>
<details>
<summary><h3>C. Mesin Parser LL(1) Berbasis Stack Eksplisit dan Pelacakan Masukan</h3></summary>
<p><strong>Catatan:</strong> Menjalankan parser table-driven non-rekursif dengan stack eksplisit dan pointer masukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak stack, sisa masukan, dan aksi parser LL(1) langkah demi langkah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inisialisasi: stack berisi [$, S] dengan S di puncak; masukan diakhiri '$'.</li>
<li>Empat aksi loop: (1) X = a = $: terima; (2) X = a ≠ $: pop X dan majukan masukan; (3) X ∈ V dan M[X, a] = X → Y₁...Y_k: pop X lalu push Y_k, ..., Y₁ agar Y₁ di puncak; (4) selain itu: error.</li>
<li>Kompleksitas waktu dan ruang: O(n), linier terhadap panjang masukan n.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.4 (Algoritma 4.34); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.3 (Gambar 3.13).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parser LL(1) non-rekursif menyimpan simbol yang diharapkan pada stack eksplisit, berawal dari $ dan S, serta membaca masukan w$. Setiap langkah mengonsumsi token atau mengganti variabel puncak berdasarkan M[X, a] tanpa backtracking; eksekusi berkompleksitas O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Push $ lalu S ke stack; arahkan ip ke simbol pertama w$. 2) Ulangi selama X (puncak stack) ≠ $: (a) jika X == a, pop dan majukan ip; (b) jika X terminal ≠ a, laporkan error; (c) jika M[X, a] kosong, laporkan error; (d) jika M[X, a] = (X → Y₁...Y_k), pop X dan push Y_k, ..., Y₁ (jika α = ε, jangan push apa pun). 3) Jika X == a == $, selesai sukses.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lacak 'id + id * id$' pada tabel ekspresi: Stack `$E`, Input `id+id*id$` → M[E,id]=TE' → Stack `$E'T` → M[T,id]=FT' → Stack `$E'T'F` → M[F,id]=id → Stack `$E'T'id` → match id → Stack `$E'T'`, Input `+id*id$` → M[T',+]=ε → Stack `$E'` → M[E',+]=+TE' → Stack `$E'T+` → match '+' → ... hingga Stack `$`, Input `$` (Terima!). Latihan: Apa urutan simbol yang di-push saat menerapkan E → T E' jika E' di bawah? (kunci: push E' dulu, lalu T agar T di puncak).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada sintaksis; pembangunan AST non-rekursif memerlukan stack nilai/simpul paralel.</p>
<h4>Keterkaitan</h4>
<p>Padanan mekanis PDA deterministik satu-state yang dibangun dari tata bahasa LL(1).</p>
<h4>Kesalahan umum</h4>
<p>Mem-push ruas kanan Y₁Y₂...Y_k dari kiri ke kanan sehingga Y_k keliru berada di puncak stack.</p>
</details>
<details>
<summary><h3>D. Generalisasi LL(k) vs LL(1) dan Strong LL(k)</h3></summary>
<p><strong>Catatan:</strong> Memperluas lookahead menjadi k token dan membedakan LL(k) penuh dari Strong LL(k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan LL(k), perbedaan Strong LL(k) dengan LL(k) penuh untuk k ≥ 2, serta contoh bahasa LL(2) bukan LL(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>LL(k): keputusan ekspansi A bergantung pada k token lookahead (FIRST_k dan FOLLOW_k).</li>
<li>Untuk k ≥ 2, Strong LL(k) memakai FOLLOW_k(A) global; LL(k) penuh memperhitungkan konteks stack/derivasi kiri.</li>
<li>Untuk k = 1, Strong LL(1) = LL(1); untuk k ≥ 2, Strong LL(k) ⊂neq LL(k).</li>
<li>Rujukan: Rosenkrantz &amp; Stearns (1970, Properties of Deterministic Top-Down Grammars, Inf. Control 17(3):226–256); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 / Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 8 §8.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tata bahasa LL(k) jika dua derivasi leftmost dengan prefiks terminal dan k token lookahead sama memilih produksi yang sama untuk variabel berikutnya. Untuk k = 1, FOLLOW₁(A) global ekuivalen dengan konteks lokal; untuk k ≥ 2, FOLLOW_k(A) global menghasilkan kelas lebih sempit, Strong LL(k).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung FIRST_k(α), himpunan string terminal sepanjang ≤ k yang mengawali turunan α. 2) Untuk Strong LL(k), uji ketakteririsan FIRST_k(α FOLLOW_k(A)) bagi setiap alternatif A → α. 3) Jika k &gt; 1 dan tabel terlalu besar (O(|T|^k)), pertimbangkan left factoring atau LL(*).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh LL(2) bukan LL(1): S → aA | aB, A → bc, B → bd (atau sintaks `id := expr` vs `id(args)` tanpa left factoring). Untuk k = 1, 'a' muncul pada kedua cabang S; untuk k = 2, 'ab' memilih S → aA... (catatan: pada S → abc | abd, k=2 masih menghasilkan 'ab' sehingga perlu k=3; S → ab | ac dapat dibedakan dengan k=2). Latihan: Mengapa parser generator praktis jarang membuat tabel LL(3) penuh? (kunci: jumlah kolom tumbuh eksponensial, |T|³).</p>
<h4>Batas Cakupan</h4>
<p>Membahas LL(k) dan Strong LL(k); LL(*) adaptif pada ANTLR4 dibahas di Bab 16.C.</p>
<h4>Keterkaitan</h4>
<p>Menempatkan LL(1) dalam hierarki LL(k) dan membandingkannya dengan LR(k) di Bab 10.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Strong LL(2) selalu identik dengan LL(2) penuh, seperti pada k = 1.</p>
</details>
<details>
<summary><h3>E. Pemulihan Galat (Error Recovery) pada Parser LL(1): Panic Mode dan Synchronizing Set</h3></summary>
<p><strong>Catatan:</strong> Memungkinkan parser LL(1) melaporkan beberapa galat sintaksis dalam satu kali kompilasi, bukan berhenti pada galat pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengisi sel 'synch' pada tabel LL(1) menggunakan FOLLOW(A) dan menjalankan pemulihan panic mode.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Error recovery bertujuan mendeteksi galat dini (viable-prefix property pada LL(1)), menyinkronkan stack-masukan, dan mencegah kaskade galat palsu.</li>
<li>Panic Mode membuang token masukan hingga ditemukan token sinkronisasi, terutama anggota FOLLOW(A).</li>
<li>Strategi tambahan: penyisipan/penghapusan satu token (phrase-level recovery) pada sel tabel kosong tertentu.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.5 (hlm. 228–230); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.5.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat menemukan sel kosong M[A, a] atau terminal puncak stack yang tidak cocok, panic mode melewati token hingga menemukan token sinkronisasi, seperti ';', ')', '}', atau anggota FOLLOW(A), lalu mem-pop A agar parsing berlanjut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk setiap A ∈ V, tandai sel kosong M[A, b] sebagai `synch` bagi setiap b ∈ FOLLOW(A), serta penanda tingkat pernyataan seperti ';', 'end'. 2) Jika M[A, a] kosong, lewati a dan lanjutkan. 3) Jika M[A, a] = `synch`, pop A dan lanjutkan. 4) Jika terminal puncak stack tidak cocok dengan a, keluarkan pesan error dan pop terminal seolah-olah tersisip.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ekspresi `+ id * + id$` dengan M[F, '+'] = `synch` karena '+' ∈ FOLLOW(F): '+' tak terduga saat stack `$E'T'F` membuat F di-pop; M[T', '+'] = ε meng-pop T', lalu M[E', '+'] = +TE' mencocokkan '+' dan parsing berlanjut pada `id * + id$`. Latihan: Mengapa FOLLOW(A) menjadi dasar himpunan sinkronisasi A? (kunci: anggotanya sah muncul tepat setelah A selesai).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada panic mode dan phrase-level LL(1); pemulihan galat LR dibahas di Bab 14.D.</p>
<h4>Keterkaitan</h4>
<p>Menutup parsing top-down (Bab 8–9) sebelum parsing bottom-up (Bab 10–14).</p>
<h4>Kesalahan umum</h4>
<p>Tidak memajukan masukan atau mem-pop stack dalam loop pemulihan sehingga galat dapat memicu loop tak berhingga.</p>
</details>
<details>
<summary><h3>F. Pemulihan Kesalahan Sintaks pada Parser LL(1): Panic Mode dan Sinkronisasi</h3></summary>
<p><strong>Catatan:</strong> Strategi pemulihan kesalahan terstruktur pada parser prediktif top-down berbasis himpunan FOLLOW.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pemulihan panic-mode dan phrase-level pada sel kosong tabel LL(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penandaan entri synch dari FOLLOW(A) pada tabel parsing M[A, a].</li>
<li>Aturan pop variabel saat token masukan berada di himpunan sinkronisasi vs lewati token.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Compilers: Principles, Techniques, and Tools, Ed. 2, ISBN 978-0321486813) Bab 4 §4.4.5; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemulihan panic-mode pada LL(1) menambahkan penanda synch pada entri kosong M[A, a] dengan a ∈ FOLLOW(A) (serta token pembatas seperti ; atau )). Saat sel error (kosong) ditemui, parser membuang token masukan hingga menemukan token sinkronisasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Isi semua sel kosong M[A, a] dengan synch untuk setiap a ∈ FOLLOW(A). 2) Jika M[A, a] kosong: lewati token a (scan). 3) Jika M[A, a] = synch: pop A dari stack dan lanjutkan dengan token a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E → T E′, jika FOLLOW(E) = {), $}, maka M[E, )] = synch. Pada masukan '+ id )', saat stack puncak E dan lookahead '+', parser melewati '+', lalu sinkron di ')'. Latihan: Tentukan aksi bila stack puncak T, lookahead ')', dan M[T, )] = synch (kunci: pop T).</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas pemulihan kesalahan deterministik pada tabel LL(1); pemulihan LR dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konstruksi tabel LL(1) pada Subbab 9B–9C dan berpasangan dengan pemulihan kesalahan LR pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan $ sebagai token sinkronisasi wajib sehingga parser terjebak loop tak berujung di akhir masukan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Fondasi Parsing Bottom-Up: Shift-Reduce dan Viable Prefixes</h2></summary>
<p><strong>Catatan:</strong> Dasar parsing bottom-up (LR): handle, aksi shift-reduce, viable prefix, dan hierarki kelas tata bahasa.</p>
<details>
<summary><h3>A. Konsep Shift-Reduce Parsing dan Derivasi Paling Kanan Terbalik</h3></summary>
<p><strong>Catatan:</strong> Parser bottom-up membangun pohon parse dari daun ke akar S dengan membalik derivasi rightmost.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan reduksi shift-reduce menjadi derivasi rightmost terbalik dari S.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip bottom-up: reduksi substring ruas kanan β menjadi variabel A (A → β) hingga tersisa S.</li>
<li>Reduksi parser LR adalah kebalikan derivasi rightmost (S ⇒*_rm w).</li>
<li>Struktur: stack simbol terminal dan variabel serta pointer ke sisa masukan.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.5.1–4.5.2; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parser bottom-up memindai masukan dari kiri ke kanan dan mereduksi ruas kanan produksi menjadi ruas kiri hingga masukan menjadi S. Jika urutan reduksi dibaca terbalik, hasilnya adalah derivasi rightmost dari S ke w.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dengan stack kosong dan masukan w$. 2) Shift token hingga ruas kanan produksi A → β berada di puncak stack. 3) Reduce β menjadi A. 4) Ulangi hingga stack berisi S dan masukan habis ($).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → aABe, A → Abc | b, B → d dan w = 'abbcde': reduksi b→A, Abc→A, d→B, aABe→S. Terbalik: S ⇒_rm aABe ⇒_rm aAde ⇒_rm aAbcde ⇒_rm abbcde. Latihan: Mengapa parser bottom-up membalik derivasi rightmost? (kunci: reduksi pertama terjadi pada substring paling kiri, yang diekspansi paling akhir dalam derivasi rightmost).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada reduksi terbalik; pemilihan shift atau reduce dibahas pada Subbab B–D.</p>
<h4>Keterkaitan</h4>
<p>Dasar parser LR(0), SLR(1), LALR(1), dan LR(1) pada Bab 11–13.</p>
<h4>Kesalahan umum</h4>
<p>Mereduksi substring cocok tanpa memastikan reduksi itu mengarah ke S.</p>
</details>
<details>
<summary><h3>B. Definisi Handle (Gagang) dan Pemangkasan Handle pada Right-Sentential Form</h3></summary>
<p><strong>Catatan:</strong> Handle adalah substring yang sah direduksi pada langkah saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi handle, produksinya, dan posisinya pada right-sentential form.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Handle: jika S ⇒*_rm αAw ⇒_rm αβw, produksi A → β pada posisi setelah α adalah handle dari αβw.</li>
<li>String w di kanan handle hanya berisi terminal.</li>
<li>Pada tata bahasa tak ambigu, setiap right-sentential form memiliki satu handle; handle berada di puncak stack shift-reduce.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.5.2 (hlm. 234–236); Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 9 §9.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Handle ialah substring β yang cocok dengan A → β dan reduksinya merupakan satu langkah mundur menuju S. Secara formal, pada S ⇒*_rm αAw ⇒_rm αβw (w ∈ T*), handle adalah pasangan (A → β, posisi setelah α). Seluruh β berada di ujung kanan stack, bukan di tengah sisa masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun derivasi rightmost S ⇒*_rm w atau pohon parse. 2) Identifikasi simpul dalam terbawah-terkiri yang semua anaknya telah menjadi daun. 3) Substring anak-anaknya adalah handle; pemotongan simpul disebut handle pruning.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk E → E + E | E * E | id dan derivasi rightmost E ⇒_rm E + E ⇒_rm E + E * E ⇒_rm E + E * id ⇒_rm E + id * id ⇒_rm id + id * id, pada `E + id * id` handle-nya ialah `id` pertama: reduksinya mengembalikan `E + E * id`. Latihan: Pada `E + E * id`, apa handle-nya? (kunci: `id` paling kanan, direduksi oleh E → id).</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi handle; identifikasi mekanis dengan otomata LR(0) dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa parser LR tak perlu menelusuri kembali stack setelah reduksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap β yang cocok dengan A → β adalah handle; misalnya mereduksi `E + E` pada `id + id * id` dapat keliru karena `*` berpresedensi lebih tinggi.</p>
</details>
<details>
<summary><h3>C. Empat Aksi Parser Bottom-Up (Shift, Reduce, Accept, Error) dan Konflik S/R serta R/R</h3></summary>
<p><strong>Catatan:</strong> Empat aksi shift-reduce dan dua konflik akibat pilihan aksi yang tidak tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak stack shift-reduce dan membedakan konflik Shift-Reduce (S/R) dari Reduce-Reduce (R/R).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aksi: Shift (dorong token), Reduce A → β (pop |β| simbol lalu push A), Accept (stack=[$,S], input=$), Error (pemulihan).</li>
<li>Konflik S/R: pilihan antara shift token berikutnya dan reduce puncak stack.</li>
<li>Konflik R/R: pilihan antara ≥ 2 produksi, misalnya A → β atau B → β.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.5.3–4.5.4; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.4.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada setiap konfigurasi (stack, sisa masukan), parser memilih Shift, Reduce, Accept, atau Error. Tata bahasa yang tak deterministik untuk kelas parser tersebut dapat menimbulkan konflik S/R atau R/R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Catat Stack, Input, Action tiap langkah. 2) Shift memindahkan token terdepan Input ke Stack. 3) Reduce A → β menghapus |β| simbol teratas dan menggantinya dengan A; Input tetap. 4) Konflik terjadi bila satu sel tabel memuat ≥ 2 aksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konflik S/R: untuk E → E + E | E * E | id, pada stack `$ E + E` dengan lookahead `*`, parser dapat Reduce atau Shift. Konflik R/R: untuk S → A | B, A → id, B → id, stack `$ id` memungkinkan dua reduksi. Latihan: Pada stack `$ E + T` dengan lookahead `$`, apa aksi tepat dalam tata bahasa ekspresi standar? (kunci: reduce T menjadi E, lalu reduce E + E menjadi E).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aksi dan konflik; penyelesaian dengan presedensi dibahas di Bab 14.A–B.</p>
<h4>Keterkaitan</h4>
<p>Istilah dasar untuk membaca laporan konflik generator parser, seperti `bison -v` pada Bab 16.E.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser pointer masukan saat Reduce; Reduce hanya mengubah stack dan tidak mengonsumsi token.</p>
</details>
<details>
<summary><h3>D. Viable Prefix dan Teorema Dasar Validitas Item LR(0)</h3></summary>
<p><strong>Catatan:</strong> Viable prefix ialah prefix stack yang sah; himpunannya membentuk bahasa reguler yang dikenali DFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan viable prefix dan menjelaskan teorema Knuth bahwa himpunannya reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Viable prefix: prefix right-sentential form yang tidak melewati ujung kanan handle.</li>
<li>Teorema Fundamental Knuth (1965): semua viable prefix CFG membentuk BAHASA REGULER yang dikenali DFA.</li>
<li>Item valid untuk γ: A → α₁ · α₂ valid jika S ⇒*_rm δAw ⇒_rm δα₁α₂w dengan γ = δα₁.</li>
<li>Rujukan: Knuth (1965, On the Translation of Languages from Left to Right, Inf. Control 8(6):607–639); Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.6.1–4.6.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>String γ ∈ (V ∪ T)* adalah viable prefix jika dapat muncul pada stack shift-reduce tanpa melewati batas kanan handle aktif. Walau bahasa CFG tidak harus reguler, himpunan viable prefix-nya selalu reguler dan dikenali DFA item LR(0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil right-sentential form R = αβw dengan handle β. 2) Setiap prefix αβ adalah viable prefix; string yang masuk ke w bukan. 3) Bentuk NFA item bertitik `[A → α₁ · α₂]` (Buku 12), lalu determinisasikan dengan Subset Construction (`CLOSURE` + `GOTO`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → aABe, A → Abc | b, B → d dan right-sentential form `aAbcde` (handle `Abc`), `a`, `aA`, `aAb`, `aAbc` adalah viable prefix; `aAbcd` bukan karena melewati ujung handle. Latihan: Mengapa stack LR menyimpan state DFA di atas simbol? (kunci: state puncak merangkum jalur viable prefix dari dasar stack, sehingga isi stack tak perlu dipindai ulang).</p>
<h4>Batas Cakupan</h4>
<p>Landasan teoretis DFA viable prefix; konstruksi CLOSURE dan GOTO dibahas di Bab 11.A–B.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan DFA/Subset Construction (Buku 12 Bab 5) dengan parsing CFG (Buku 13 Bab 11–13).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh right-sentential form reguler; yang reguler ialah himpunan viable prefix.</p>
</details>
<details>
<summary><h3>E. Peta Daya Ekspresif: LL(1) vs LR(0) vs SLR(1) vs LALR(1) vs LR(1)</h3></summary>
<p><strong>Catatan:</strong> Hierarki kelas tata bahasa deterministik top-down dan bottom-up.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan LL(1), LR(0), SLR(1), LALR(1), dan LR(1), termasuk LL(1) ⊂ LR(1) tetapi LL(1) ⊄ LR(0).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hierarki LR: LR(0) ⊂neq SLR(1) ⊂neq LALR(1) ⊂neq LR(1).</li>
<li>LL(1) ⊂neq LR(1); bahkan LL(k) ⊂neq LR(k) untuk k ≥ 1. L(LR(1)) = L(LALR(1)) = DCFL.</li>
<li>LL(1) tidak selalu termasuk LR(0) atau SLR(1); produksi ε dapat menyebabkan konflik LR(0).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 / Knuth (1965, Inf. Control 8(6):607–639).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Semakin banyak informasi lookahead pada item state DFA viable prefix, semakin luas kelas tata bahasa yang dapat diparse deterministik. Hierarkinya LR(0) ⊂neq SLR(1) ⊂neq LALR(1) ⊂neq LR(1). Setiap tata bahasa LL(1) termasuk LR(1), sedangkan L(LR(1)) sama dengan DCFL dan lebih luas daripada L(LL(1)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan kelas melalui saksi pemisah: LR(0) tanpa konflik S/R, SLR(1) memakai FOLLOW global, LALR(1) menggabungkan lookahead state berinti sama, dan LR(1) memisahkan state berdasarkan lookahead. 2) L(LALR(1)) dan L(LR(1)) sama-sama DCFL, meski ada tata bahasa LR(1) yang gagal LALR(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>G: S → a | ε adalah LL(1) karena FIRST(a)={a} dan FOLLOW(S)={$} saling lepas, tetapi bukan LR(0): state awal memiliki shift `a` dan reduce S → ε. SLR(1) aman karena reduce hanya pada `$`, sedangkan shift pada `a`. Latihan: Kelas LR terkecil yang memuat semua tata bahasa LL(1)? (kunci: LR(1); LL(1) dapat gagal SLR(1), sebagaimana dibuktikan Beatty 1982).</p>
<h4>Batas Cakupan</h4>
<p>Peta komparatif; saksi pemisah tiap tingkat dibahas di Bab 11.E, 12.E, dan 13.B.</p>
<h4>Keterkaitan</h4>
<p>Panduan arsitektural Bab 11–13 dan sintesis Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua tata bahasa LL(1) termasuk LR(0) atau SLR(1).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Parsing LR(0) dan SLR(1) (Simple LR)</h2></summary>
<p><strong>Catatan:</strong> Membangun otomata item LR(0) dengan CLOSURE dan GOTO, tabel LR(0), serta SLR(1) berbasis FOLLOW.</p>
<details>
<summary><h3>A. Item LR(0) [A → α · β], Fungsi CLOSURE(I), dan GOTO(I, X)</h3></summary>
<p><strong>Catatan:</strong> Item LR(0) dan operasi pembentuk viable-prefix automaton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung CLOSURE(I) dan GOTO(I, X) pada tata bahasa beraugmentasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Item LR(0): produksi A → αβ dengan titik '·' pada satu posisi; untuk ε: A → ·.</li>
<li>Augmentasi G': tambahkan S' → S agar kondisi Accept jelas.</li>
<li>CLOSURE(I): jika [A → α · Bβ] ∈ J, tambahkan [B → · γ] untuk setiap B → γ ∈ P.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.6.2 (hlm. 242–245); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Item LR(0) menandai bagian ruas kanan produksi yang telah berada di puncak stack. CLOSURE memperluas item untuk variabel tepat setelah titik; GOTO(I, X) memajukan titik melewati X ∈ V ∪ T, lalu mengambil CLOSURE.</p>
<h4>Rumus &amp; prosedur</h4>
<p>CLOSURE(I): 1) J ← I. 2) Ulangi: untuk [A → α · Bβ] ∈ J dan B → γ ∈ P, tambahkan [B → · γ] jika belum ada. Berhenti saat stabil. GOTO(I, X): 1) K ← {[A → αX · β] | [A → α · Xβ] ∈ I}. 2) Kembalikan CLOSURE(K).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G': S' → E, E → E + T | T, T → T * F | F, F → ( E ) | id, I₀ = CLOSURE({[S' → · E]}) = {[S' → · E], [E → · E + T], [E → · T], [T → · T * F], [T → · F], [F → · (E)], [F → · id]}. GOTO(I₀, '(') = CLOSURE({[F → ( · E)]}) = {[F → ( · E)], [E → · E + T], ..., [F → · id]}. Latihan: Tentukan CLOSURE({[E → E + · T]}). (Kunci: [E→E+·T], [T→·T*F], [T→·F], [F→·(E)], [F→·id]).</p>
<h4>Batas Cakupan</h4>
<p>Item LR(0) tanpa lookahead; item ber-lookahead dibahas di Bab 12.A–B.</p>
<h4>Keterkaitan</h4>
<p>Dasar koleksi kanonik C pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa augmentasi S' → S atau CLOSURE rekursif untuk variabel baru setelah '·'.</p>
</details>
<details>
<summary><h3>B. Konstruksi Koleksi Kanonik Himpunan Item LR(0) (C)</h3></summary>
<p><strong>Catatan:</strong> Membangun DFA state lengkap untuk mengenali viable prefix G'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi state I₀, I₁, ..., I_n dan transisi GOTO.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mulai dengan C = {I₀ = CLOSURE({[S' → · S]})}.</li>
<li>Untuk I ∈ C dan X ∈ V ∪ T, tambahkan J = GOTO(I, X) bila J ≠ ∅ dan belum ada di C.</li>
<li>State ialah himpunan item; transisi terminal menjadi Shift, variabel menjadi GOTO.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.6.2 (Algoritma 4.44, Gambar 4.31); Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 9 §9.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koleksi kanonik C berisi semua state yang terjangkau dari I₀ melalui GOTO. Graf transisinya merupakan DFA pengenal viable prefix.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung I₀ = CLOSURE({[S' → · S]}); masukkan ke C dan antrean. 2) Ambil I; cari simbol X setelah '·'. 3) Hitung J = GOTO(I, X). 4) Catat transisi; masukkan J ke C dan antrean jika baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S' → S, S → ( S ) | a: I₀ = {[S'→·S], [S→·(S)], [S→·a]}. GOTO(I₀,S)=I₁={[S'→S·]}; GOTO(I₀,'(')=I₂={[S→(·S)], [S→·(S)], [S→·a]}; GOTO(I₀,a)=I₃={[S→a·]}. Dari I₂: GOTO(I₂,S)=I₄={[S→(S·)]}, GOTO(I₂,'(')=I₂, GOTO(I₂,a)=I₃. GOTO(I₄,')')=I₅={[S→(S)·]}; total 6 state. Latihan: Berapa state LR(0) untuk S' → S, S → SS | a? (Kunci: I₀={[S'→·S],[S→·SS],[S→·a]}, I₁={[S'→S·],[S→S·S],[S→·SS],[S→·a]}, I₂={[S→a·]}, I₃={[S→SS·],[S→S·S],[S→·SS],[S→·a]} → 4 state).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada graf LR(0); tabel ACTION LR(0) dan SLR(1) dibahas di Subbab C–D.</p>
<h4>Keterkaitan</h4>
<p>Kerangka konstruksi tabel LALR(1) pada Bab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Menambah state yang identik tanpa memeriksa kesamaan himpunannya.</p>
</details>
<details>
<summary><h3>C. Pembentukan Tabel ACTION dan GOTO untuk LR(0) serta Keterbatasannya</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel LR(0) tanpa lookahead dan menguji konflik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengisi tabel ACTION/GOTO dan menentukan apakah tata bahasa LR(0).</p>
<h4>Poin bahasan</h4>
<ul>
<li>ACTION[i, a], a ∈ T ∪ {$}: shift/reduce/accept/error; GOTO[i, A], A ∈ V.</li>
<li>Untuk I_i: (1) [A → α · aβ] dan GOTO(I_i,a)=I_j → ACTION[i,a]=shift j. (2) [A → α ·], A ≠ S' → reduce A → α pada SEMUA x ∈ T ∪ {$}. (3) [S' → S ·] → ACTION[i,$]=accept.</li>
<li>Keterbatasan LR(0): item lengkap tidak dapat berbagi state dengan aksi shift atau reduce lain tanpa konflik.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.6.3; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 / Grune &amp; Jacobs (2008) Bab 9 §9.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Reduce LR(0) tidak melihat lookahead: item lengkap [A → α ·] mengisi semua kolom terminal termasuk $. Karena itu, tata bahasa LR(0) harus bebas konflik saat reduce mengisi seluruh kolom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun C = {I₀..I_n}. 2) Isi GOTO[i,A]=j bila GOTO(I_i,A)=I_j. 3) Terapkan shift, reduce ke semua terminal dan $, serta accept pada $. 4) Periksa sel dengan lebih dari satu aksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S' → S, S → ( S ) | a: I₀ shift '(' dan 'a'; I₁ accept pada $; I₂ shift '(' dan 'a'; I₃ reduce [S → a ·] pada semua kolom; I₄ shift ')'; I₅ reduce [S → (S) ·] pada semua kolom. Tanpa konflik, jadi LR(0). Sebaliknya, ekspresi E → E + T | T, T → T * F | F, F → id memiliki konflik: [E → T ·] dan [T → T · * F] bertabrakan pada '*'. Latihan: Mengapa tata bahasa ekspresi tersebut gagal LR(0)? (Kunci: [E → T ·] memicu reduce pada semua kolom, termasuk '*' yang juga memicu shift.)</p>
<h4>Batas Cakupan</h4>
<p>Konflik tersebut ditangani dengan FOLLOW pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan keterbatasan LR(0), termasuk untuk ekspresi `+` dan `*`.</p>
<h4>Kesalahan umum</h4>
<p>Membatasi reduce pada kolom tertentu; LR(0) wajib mengisi semua terminal dan $.</p>
</details>
<details>
<summary><h3>D. Pembentukan Tabel SLR(1) Menggunakan FOLLOW(A)</h3></summary>
<p><strong>Catatan:</strong> Mengurangi konflik dengan membatasi reduce ke FOLLOW(A), tanpa menambah state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun ACTION/GOTO SLR(1) dari koleksi LR(0) dan FOLLOW(A).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan SLR(1): item lengkap [A → α ·] (A ≠ S') mengisi reduce hanya pada a ∈ FOLLOW(A).</li>
<li>Aturan Shift, GOTO, dan Accept sama seperti LR(0).</li>
<li>Bebas konflik jika terminal shift tidak berada di FOLLOW(A), dan FOLLOW untuk item lengkap tidak saling bertabrakan.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.6.3 (Algoritma 4.46, Gambar 4.35); DeRemer (1969, Practical Translators for LR(k) Languages, MIT PhD).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SLR(1) memakai koleksi item LR(0) yang sama, tetapi satu token lookahead membatasi reduce A → α pada token yang dapat mengikuti A, yakni FOLLOW(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung FOLLOW(A), A ∈ V. 2) Bangun C LR(0). 3) Isi shift dan GOTO seperti LR(0). 4) Untuk [A → α ·], A ≠ S', isi reduce hanya pada a ∈ FOLLOW(A). 5) Untuk [S' → S ·], isi accept pada $.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada E → E + T | T, T → T * F | F, F → (E) | id, state I₂ memuat [E → T ·] dan [T → T · * F]. LR(0) konflik, tetapi FOLLOW(E) = {'+', ')', $}; reduce E → T hanya mengisi kolom '+', ')', '$', sedangkan shift mengisi '*'. Karena '*' ∉ FOLLOW(E), konflik hilang; tata bahasa ini SLR(1). Latihan: I₃ memuat [T → F ·], FOLLOW(T) = {'+', '*', ')', $}, dan tidak ada shift. Apakah konflik? (Kunci: Tidak.)</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi SLR(1); kegagalan SLR(1) dibahas di Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan DFA viable prefix (Bab 10.D) dan FOLLOW (Bab 8.C) untuk membangun parser.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan FOLLOW pada Shift; FOLLOW hanya membatasi Reduce.</p>
</details>
<details>
<summary><h3>E. Tata Bahasa yang Lolos SLR(1) tetapi Gagal LR(0), serta Contoh Gagal SLR(1)</h3></summary>
<p><strong>Catatan:</strong> Menentukan batas SLR(1) melalui tata bahasa penugasan yang tidak ambigu tetapi gagal SLR(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kegagalan S → L = R | R, L → * R | id, R → L pada SLR(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh lolos SLR(1), gagal LR(0): tata bahasa ekspresi E, T, F atau S → a | ε.</li>
<li>Contoh gagal SLR(1) (Aho et al., Contoh 4.48): S → L = R | R, L → * R | id, R → L.</li>
<li>Akar konflik: FOLLOW(R) memuat '=' karena FOLLOW(L) memuat '=' dan L → * R mewariskan FOLLOW(L) ke FOLLOW(R).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.6.3 (Contoh 4.48) &amp; §4.7.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SLR(1) memakai FOLLOW(R) global, bukan konteks state. '=' dapat mengikuti R dalam L = R, tetapi tidak saat R langsung membentuk S → R. Lookahead global menyebabkan konflik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) FOLLOW(S)={$}, FOLLOW(L)={'=', '$'}, FOLLOW(R)={'=', '$'}; L → *R mewariskan FOLLOW(L) ke FOLLOW(R). 2) I₂ = GOTO(I₀,L) = {[S → L · = R], [R → L ·]}. 3) Shift '=' bertabrakan dengan reduce R → L karena '=' ∈ FOLLOW(R).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `id = id`, di I₂ dengan stack `$ L` dan masukan `= id$`, L tidak semestinya direduksi menjadi R sebelum '=': setelah S → R hanya `$` yang boleh mengikuti. SLR(1) tidak membedakan konteks state dan menghasilkan konflik. Latihan: Pada `* id = id`, bolehkah '=' mengikuti R? (Kunci: Ya; `*id` adalah L, dengan `id` sebagai R yang diikuti '='.)</p>
<h4>Batas Cakupan</h4>
<p>Diagnosis batas SLR(1); lookahead kontekstual dibahas pada Bab 12 (LR(1)).</p>
<h4>Keterkaitan</h4>
<p>Memotivasi item LR(1) dengan lookahead lokal.</p>
<h4>Kesalahan umum</h4>
<p>Konflik SLR(1) bukan bukti ambiguitas; tata bahasa ini tidak ambigu dan lolos LALR(1) serta LR(1).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Parsing Kanonik LR(1)</h2></summary>
<p><strong>Catatan:</strong> Item LR(1) dengan lookahead kontekstual, CLOSURE/GOTO, konstruksi tabel kanonik, serta ukuran dan batasannya.</p>
<details>
<summary><h3>A. Item LR(1) [A → α · β, a] dan Peran Simbol Lookahead</h3></summary>
<p><strong>Catatan:</strong> Komponen lookahead membawa konteks kanan lokal pada setiap item.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami item [A → α · β, a] dan membedakannya dari item LR(0).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Item LR(1): [A → α · β, a], dengan A → αβ ∈ P dan a ∈ T ∪ {$}.</li>
<li>Lookahead a membatasi reduksi A → α: token berikutnya harus a, bukan sembarang anggota FOLLOW(A).</li>
<li>Jika β ≠ ε, lookahead belum dipakai untuk shift; CLOSURE mewariskannya saat titik mencapai ujung.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.2 (hlm. 259–261); Knuth (1965, Inf. Control 8(6):607–639).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Item [A → α · β, a] memuat inti LR(0) dan lookahead a ∈ T ∪ {$}. Item valid untuk viable prefix γ jika S ⇒*_rm δAw ⇒_rm δαβw, γ = δα, dan a ialah simbol pertama w (atau $ jika w = ε).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) I₀ dimulai dengan [S' → · S, $]. 2) Inti sama dapat diringkas [A → α · β, a₁/a₂/...]. 3) [A → α ·, a] hanya memberi reduksi pada ACTION[i, a].</p>
<h4>Contoh &amp; latihan</h4>
<p>[R → L ·, $] mengizinkan reduksi R → L hanya jika token berikutnya $, bukan '='. SLR(1) mengizinkannya pada seluruh FOLLOW(R) = {'=', '$'}. Latihan: Arti [L → * · R, =]? (kunci: mengharapkan R setelah '*'; setelah R selesai, token berikutnya diharapkan '=').</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas representasi; CLOSURE dan GOTO LR(1) ada di Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi kelemahan kontekstual SLR(1) pada Bab 11.E.</p>
<h4>Kesalahan umum</h4>
<p>Lookahead a pada [A → α · Bβ, a] bukan token setelah B; token itu berasal dari FIRST(βa).</p>
</details>
<details>
<summary><h3>B. Fungsi CLOSURE dan GOTO untuk Item LR(1) (Komputasi FIRST(βa))</h3></summary>
<p><strong>Catatan:</strong> Lookahead baru b ∈ FIRST(βa) digunakan saat CLOSURE mengekspansi B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung CLOSURE(I) dan GOTO(I, X), termasuk saat β nullable.</p>
<h4>Poin bahasan</h4>
<ul>
<li>CLOSURE: untuk [A → α · Bβ, a] ∈ I, B → γ ∈ P, dan b ∈ FIRST(βa), tambahkan [B → · γ, b].</li>
<li>Jika β ⇏* ε, b ∈ FIRST(β); jika β ⇒* ε (atau β = ε), b ∈ (FIRST(β)\{ε}) ∪ {a}.</li>
<li>GOTO(I, X) memajukan titik melewati X, mempertahankan lookahead, lalu menjalankan CLOSURE.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.2 (Gambar 4.40); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.4.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada [A → α · Bβ, a], string setelah B ialah βa; karena itu produksi B → γ menerima lookahead b ∈ FIRST(βa). GOTO hanya memajukan titik dan menerapkan CLOSURE baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>CLOSURE(I): tambahkan [B → · γ, b] untuk setiap [A → α · Bβ, a] ∈ I, B → γ, dan b ∈ FIRST(βa), hingga stabil. GOTO(I, X): J ← {[A → αX · β, a] | [A → α · Xβ, a] ∈ I}; hasilnya CLOSURE(J).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk tata bahasa penugasan Bab 11.E, I₀ = {[S' → · S, $]}. Dari S → · L = R, βa = '= R$'; FIRST-nya {'='}, sehingga ekspansi L → *R | id memberi [L → · *R, =], [L → · id, =]. Dari S → · R, β = ε; FIRST(ε$) = {$}, sehingga ekspansi R → L memberi [R → · L, $], [L → · *R, $], [L → · id, $]. Latihan: Pada [A → · BC, d], B → b | ε, C → c, lookahead ekspansi B → b? (kunci: FIRST(Cd) = {c}).</p>
<h4>Batas Cakupan</h4>
<p>Membahas CLOSURE/GOTO kanonik; penggabungan lookahead dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Memisahkan lookahead '=' dan '$' secara presisi sejak I₀.</p>
<h4>Kesalahan umum</h4>
<p>Jangan hilangkan pewarisan a saat β nullable atau mengubah lookahead saat GOTO.</p>
</details>
<details>
<summary><h3>C. Konstruksi Koleksi Kanonik LR(1) dan Tabel ACTION/GOTO</h3></summary>
<p><strong>Catatan:</strong> Koleksi state LR(1) membentuk tabel kanonik; contoh penugasan bebas konflik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi koleksi kanonik LR(1) dan tabel ACTION/GOTO untuk tata bahasa kecil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koleksi kanonik memakai algoritma LR(0), tetapi dengan CLOSURE dan GOTO LR(1).</li>
<li>ACTION: (1) [A → α · aβ, b] ∈ I_i dan GOTO(I_i, a) = I_j → shift j; (2) [A → α ·, a] ∈ I_i, A ≠ S' → reduce A → α hanya pada kolom a; (3) [S' → S ·, $] ∈ I_i → accept pada $.</li>
<li>Teorema Knuth: CFG LR(1) ↔ tabel kanonik tanpa konflik; L(LR(1)) = DCFL.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.2 (Algoritma 4.53 &amp; 4.56); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.4.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>State kanonik tetap terpisah jika inti LR(0)-nya sama tetapi lookahead berbeda. Pada I₂ = GOTO(I₀, L) untuk tata bahasa penugasan, [R → L ·, $] tidak memiliki lookahead '=', sehingga konflik shift/reduce hilang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun I₀ = CLOSURE({[S' → · S, $]}) dan semua state lewat GOTO. 2) Isi ACTION dengan shift untuk item shift. 3) Isi reduce hanya pada kolom lookahead item [A → α ·, a]. 4) Isi GOTO[i, A] = j untuk variabel A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G: S' → S, S → CC, C → cC | d, I₀ = {[S'→·S,$], [S→·CC,$], [C→·cC,c/d], [C→·d,c/d]}. GOTO(I₀, 'c') menghasilkan I₃ = {[C→c·C,c/d], [C→·cC,c/d], [C→·d,c/d]}; GOTO(I₀, C) menghasilkan I₂ = {[S→C·C,$], [C→·cC,$], [C→·d,$]}. Dari I₂ pada 'c' diperoleh I₆ = {[C→c·C,$], [C→·cC,$], [C→·d,$]}. I₃ dan I₆ berinti sama tetapi lookahead berbeda; total 10 state (I₀..I₉). Latihan: Pada I₄ = {[C→d·,c/d]} dan I₇ = {[C→d·,$]}, kolom reduksi C → d? (kunci: I₄ pada 'c' dan 'd'; I₇ hanya pada '$').</p>
<h4>Batas Cakupan</h4>
<p>Penggabungan state berinti sama, seperti I₃+I₆ dan I₄+I₇, dibahas di Bab 13 (LALR).</p>
<h4>Keterkaitan</h4>
<p>Menjadi standar kekuatan parsing deterministik 1-lookahead untuk DCFL.</p>
<h4>Kesalahan umum</h4>
<p>State dengan inti sama, seperti I₃ dan I₆, tidak otomatis sama dalam LR(1) kanonik.</p>
</details>
<details>
<summary><h3>D. Analisis Ledakan Jumlah State LR(1) pada Tata Bahasa Pemrograman</h3></summary>
<p><strong>Catatan:</strong> Pertumbuhan state menjelaskan mengapa generator parser jarang memakai LR(1) kanonik langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkirakan pertumbuhan state LR(1) terhadap LR(0)/SLR(1) dan dampak ukuran tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tata bahasa C/Pascal dapat memiliki ~300–600 state pada LR(0)/SLR(1)/LALR(1), tetapi 5.000–10.000+ pada LR(1) kanonik.</li>
<li>Subhimpunan lookahead yang berbeda (secara teoretis hingga 2^{|T|} varian) memecah satu inti LR(0) menjadi state terpisah.</li>
<li>Matriks ACTION/GOTO dengan ribuan baris dan ratusan kolom dapat memerlukan megabita memori.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.3 (hlm. 266); Pager (1977, A Practical General Method for Constructing LR(k) Parsers, Acta Informatica 7:249–268).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>LR(1) paling kuat di antara parser 1-lookahead, tetapi pemisahan state berdasarkan lookahead menggandakan inti identik. Pada tata bahasa besar, state dapat membengkak 10×–20× dibanding LR(0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung inti LR(0) unik pada C_LR(1). 2) Bandingkan |C_LR(1)| dengan |C_LR(0)|. 3) Tekan ukuran tabel dengan LALR(1) (Bab 13) atau metode Pager (minimal LR(1)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → CC, C → cC | d, LR(0) memiliki 7 state dan LR(1) 10; I₃/I₆, I₄/I₇, I₈/I₉ terduplikasi. Pada tata bahasa ekspresi dengan 10 tingkat operator dan tanda kurung, konteks dapat menghasilkan ratusan state. Latihan: 400 state LR(0), tiap inti rata-rata terpecah menjadi 12 varian; perkiraan LR(1)? (kunci: ~4.800 state).</p>
<h4>Batas Cakupan</h4>
<p>Membahas ukuran dan motivasi kompresi; LALR(1) dan IELR(1) ada di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Ledakan state mendorong DeRemer (1969) dan Johnson (Yacc) memilih LALR(1).</p>
<h4>Kesalahan umum</h4>
<p>Jumlah state LR(1) tidak selalu tumbuh sedikit secara linear terhadap jumlah produksi.</p>
</details>
<details>
<summary><h3>E. Kasus Tata Bahasa yang Membutuhkan LR(1) Penuh (Gagal pada SLR(1) dan LALR(1))</h3></summary>
<p><strong>Catatan:</strong> Contoh tata bahasa tak ambigu yang LR(1), tetapi gagal pada LALR(1) akibat konflik reduce/reduce.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak konflik reduce/reduce yang muncul saat state LR(1) berinti sama digabung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh Aho et al. (4.58): S' → S, S → aAd | bBd | aBe | bAe, A → c, B → c.</li>
<li>LR(1): setelah 'ac', [A → c ·, d] dan [B → c ·, e]; setelah 'bc', [A → c ·, e] dan [B → c ·, d]. Keduanya bebas konflik.</li>
<li>LALR(1) menggabungkan state menjadi [A → c ·, d/e] dan [B → c ·, d/e], memicu konflik reduce/reduce pada 'd' dan 'e'.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.3 (Contoh 4.58); Denny &amp; Malloy (2010, The IELR(1) Algorithm, Sci. Comput. Program. 75(11):943–979).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ada tata bahasa LR(1) yang bukan LALR(1), meskipun L(LALR(1)) dan L(LR(1)) sama-sama DCFL. Konflik muncul saat dua konteks berinti sama memetakan reduksi dan lookahead secara silang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Temukan dua prefiks, misalnya 'a' dan 'b', yang mencapai inti sama (A → c ·, B → c ·). 2) Periksa bahwa lookahead reduksi A dan B saling lepas di tiap state LR(1). 3) Gabungkan lookahead; irisan yang sama memicu konflik LALR(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → aAd | bBd | aBe | bAe, A → c, B → c, bahasa yang diterima {acd, bcd, abe, bae}. Setelah 'ac', reduksi c → A pada 'd' dan c → B pada 'e'; setelah 'bc', c → A pada 'e' dan c → B pada 'd'. Kedua state berinti {[A→c·], [B→c·]}; penggabungan LALR memicu konflik R/R pada 'd' dan 'e'. Latihan: Apakah grammar lolos SLR(1)? (kunci: tidak; FOLLOW(A) = FOLLOW(B) = {d, e}, sehingga terjadi konflik R/R).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menunjukkan batas LALR(1); GNU Bison modern mendukung `IELR(1)` untuk menangani kasus serupa tanpa ledakan penuh.</p>
<h4>Keterkaitan</h4>
<p>Mengantar Bab 13 tentang kapan penggabungan LALR(1) aman atau gagal.</p>
<h4>Kesalahan umum</h4>
<p>L(LALR(1)) dan L(LR(1)) sama sebagai kelas bahasa jika grammar boleh ditulis ulang, tetapi tidak semua grammar LR(1) adalah LALR(1).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Parsing LALR(1) (Look-Ahead LR) dan Kompresi Tabel</h2></summary>
<p><strong>Catatan:</strong> Konstruksi LALR(1) melalui penggabungan state berinti sama, analisis konflik S/R dan R/R, propagasi lookahead dari kernel LR(0), serta kompresi tabel.</p>
<details>
<summary><h3>A. Definisi Inti Item (Core) dan Penggabungan State LR(1) Berinti Sama</h3></summary>
<p><strong>Catatan:</strong> Memangkas tabel LR(1) menjadi seukuran LR(0) dengan menggabungkan state berinti identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi core item LR(1) dan menggabungkan state berinti sama menjadi state LALR(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Core state LR(1): himpunan item LR(0) setelah simbol lookahead dihapus.</li>
<li>Jika core(I_a) == core(I_b), gabungkan state dan union lookahead tiap item sepadan.</li>
<li>Jumlah state dan struktur GOTO LALR(1) identik dengan LR(0).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.3 (Algoritma 4.59); DeRemer (1969, MIT PhD Thesis).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Core himpunan item LR(1) I ialah himpunan item LR(0) setelah lookahead diabaikan. Konstruksi naif mengelompokkan state kanonik LR(1) berdasarkan core, lalu menggabungkan lookahead setiap item sepadan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung core(I) untuk setiap I ∈ C_LR(1). 2) Kelompokkan state berinti K: J = ⋃_{core(I)=K} I. 3) GOTO_LALR(J, X) ialah gabungan state yang core-nya sama dengan core(GOTO(I, X)); hasilnya tunggal karena GOTO pada core tidak bergantung pada lookahead.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S → CC, C → cC | d (Bab 12.C), I₃ dan I₆ memiliki core sama: masing-masing memuat [C→c·C], [C→·cC], [C→·d], dengan lookahead c/d dan $ secara berurutan. Penggabungannya memberi I₃₆ dengan lookahead c/d/$. Demikian pula I₄+I₇ → I₄₇ dan I₈+I₉ → I₈₉, sehingga 10 state menjadi 7, sama dengan LR(0). Latihan: Mengapa GOTO state gabungan tetap tunggal? (Kunci: core GOTO(I, X) ditentukan core I dan X, bukan lookahead.)</p>
<h4>Batas Cakupan</h4>
<p>Menggabungkan koleksi kanonik LR(1); konstruksi efisien tanpa membentuk koleksi itu dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani ledakan state Bab 12.D dengan tabel praktis Yacc/Bison.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan state hanya karena kernel sama? Kesamaan core penuh setara dengan kernel LR(0) sama karena CLOSURE hanya ditentukan kernel.</p>
</details>
<details>
<summary><h3>B. Analisis Konflik Penggabungan LALR(1): Mengapa S/R Tidak Muncul, tetapi R/R Dapat Muncul</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa penggabungan LALR(1) pada tata bahasa LR(1) tidak menimbulkan konflik Shift-Reduce baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keamanan konflik S/R dan kemungkinan konflik R/R akibat penggabungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema keamanan S/R: penggabungan state berinti sama pada tata bahasa LR(1) bebas konflik tidak menimbulkan S/R baru.</li>
<li>Bukti: jika state gabungan memuat [A → α ·, a] dan [B → β · aγ], state asal item reduce juga memuat item shift karena core sama; ini bertentangan dengan bebas konflik LR(1).</li>
<li>R/R baru mungkin terjadi ketika item reduce dari state berbeda memperoleh lookahead yang bertumpang tindih (Bab 12.E).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.3 (hlm. 268–269); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.6.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aksi Shift dipertahankan karena hanya bergantung pada core. Maka konflik S/R pada state gabungan juga terdapat pada state LR(1) asal penyumbang item reduce. Sebaliknya, item reduce berbeda dapat menimbulkan konflik R/R baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Konflik S/R LALR(1) tidak hilang pada LR(1) kanonik: konflik itu sudah ada di LR(1). 2) Untuk menguji konflik R/R akibat penggabungan, periksa apakah lookahead kedua item reduce terpisah sebelum penggabungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Bab 12.E (S → aAd | bBd | aBe | bAe, A → c, B → c), penggabungan {[A→c·, d], [B→c·, e]} dan {[A→c·, e], [B→c·, d]} menimbulkan R/R pada d dan e, tanpa konflik S/R. Konflik dangling-else pada LALR(1) juga tidak hilang dengan LR(1) kanonik. Latihan: Apakah beralih ke LR(1) kanonik menghilangkan konflik S/R LALR(1)? (Kunci: tidak pernah.)</p>
<h4>Batas Cakupan</h4>
<p>Menganalisis konflik penggabungan LALR(1) pada tata bahasa LR(1).</p>
<h4>Keterkaitan</h4>
<p>Mendukung diagnosis konflik parser Bison.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghilangkan konflik Shift-Reduce dengan beralih dari LALR(1) ke LR(1).</p>
</details>
<details>
<summary><h3>C. Algoritma Konstruksi LALR(1) Efisien: Propagasi Lookahead dari Kernel LR(0)</h3></summary>
<p><strong>Catatan:</strong> Membangun tabel LALR(1) dari item LR(0), tanpa menyimpan koleksi LR(1) kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan propagasi lookahead DeRemer–Pennello / Aho et al. (Algoritma 4.62–4.63) pada kernel LR(0).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kernel: item awal [S' → · S] dan item [A → α · β] dengan α ≠ ε.</li>
<li>Lookahead item tujuan GOTO(I, X) bersumber dari (1) simbol spontan hasil CLOSURE lokal atau (2) propagasi lookahead item asal.</li>
<li>Propagasikan lookahead berulang pada graf hingga titik tetap.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.4 (Algoritma 4.62 &amp; 4.63); DeRemer &amp; Pennello (1982, Efficient Computation of LALR(1) Look-Ahead Sets, ACM TOPLAS 4(4):615–649).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena state LALR(1) memiliki core LR(0), bangun kernel LR(0), lalu jalankan CLOSURE LR(1) lokal dengan simbol dummy '#' yang tidak ada dalam tata bahasa. Lookahead terminal b ≠ '#' bersifat spontan; '#' menandai propagasi dari item kernel asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun koleksi kernel LR(0). 2) Untuk tiap state I dan kernel K = [A → α · β] ∈ I, hitung J = CLOSURE_LR(1)({[K, #]}). 3) Untuk [B → γ · Xδ, a] ∈ J, catat target [B → γX · δ] ∈ GOTO(I, X): jika a ≠ '#', masukkan a sebagai lookahead spontan; jika a == '#', buat panah propagasi dari K ke target. 4) Inisialisasi '$' pada [S' → · S], lalu propagasikan hingga konvergen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S'→S, S→L=R|R, L→*R|id, R→L: dari I₀={[S'→·S]}, CLOSURE({[S'→·S, #]}) menghasilkan [S→·L=R, #]. Pada GOTO(I₀, L), '#' berpropagasi ke [S→L·=R] dan akhirnya menjadi '$'. Sementara [S→·L=R, #] menghasilkan [L→·*R, =], sehingga '=' spontan pada [L→*·R]. Latihan: Mengapa '#' tidak boleh termasuk T ∪ {$}? (Kunci: agar lookahead spontan dapat dibedakan dari propagasi.)</p>
<h4>Batas Cakupan</h4>
<p>Memaparkan metode propagasi Aho et al. (Algoritma 4.63); DeRemer–Pennello memakai relasi READS/INCLUDES/FOLLOW untuk efisiensi.</p>
<h4>Keterkaitan</h4>
<p>Memungkinkan konstruksi LALR(1) cepat pada tata bahasa besar.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan item non-kernel sebagai state atau melewatkan CLOSURE terakhir saat mengisi aksi reduce.</p>
</details>
<details>
<summary><h3>D. Pembentukan Tabel LALR(1) dan Kompresi Tabel (Sparse Table / Row Displacement)</h3></summary>
<p><strong>Catatan:</strong> Mengisi tabel ACTION/GOTO LALR(1) dan memadatkan matriks jarang dengan teknik kompresi parser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel LALR(1) serta menerapkan default action dan kompresi baris/vektor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isi tabel LALR(1) mengikuti aturan LR(1) (Bab 12.C).</li>
<li>Tabel ACTION jarang: &gt; 90% entri Error atau reduce tunggal yang sama pada satu baris.</li>
<li>Kompresi: (1) default reduction per state, yang dapat menunda deteksi error; (2) pemetaan baris identik; (3) comb/row-displacement (check/next/base).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.5 (hlm. 275–277); Dencker, Dürre &amp; Heuft (1984, Optimization of Parser Tables for Portable Compilers, ACM TOPLAS 6(4):546–572).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel ACTION/GOTO berukuran |States| × (|T| + |V| + 1) umumnya sparse: mayoritas sel Error dan banyak baris berbagi aksi Reduce. Default reduce menyimpan reduksi bawaan per state; row displacement menempatkan entri tak-nol pada array 1D. Kompresi dapat memangkas ukuran 10×–20×.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih Reduce terbanyak pada baris i sebagai `default_action[i]`. 2) Geser baris dengan `base[i]` ke `value[]` dan `check[]` tanpa benturan. 3) Lookup ACTION[s, a]: jika `check[base[s] + a] == s`, kembalikan `value[base[s] + a]`; jika tidak, kembalikan `default_action[s]`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tabel 500 state × 120 token memiliki 60.000 sel (240 KB pada 4 byte/sel). Dengan 8 entri tak-error per baris setelah default reduce, comb vector memerlukan sekitar 4.000 entri (16 KB) dengan lookup O(1). Latihan: Apa dampak `default_action[i]` pada deteksi galat? (Kunci: parser dapat melakukan satu atau beberapa reduksi tambahan sebelum menemukan error saat shift; lihat Bab 14.E.)</p>
<h4>Batas Cakupan</h4>
<p>Membahas kompresi tabel parser LR; lexer memakai prinsip row-displacement serupa (Buku 12 Bab 16.E).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori LALR(1) dengan implementasi hemat memori Yacc/Bison.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan Shift sebagai `default_action`; aksi Shift hanya sah untuk token tertentu.</p>
</details>
<details>
<summary><h3>E. Perbandingan Menyeluruh LR(0), SLR(1), LALR(1), dan LR(1)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan ukuran state, lookahead, kekuatan bahasa, dan penggunaan empat kelas parser LR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kelas LR berdasarkan konflik R/R, ukuran tata bahasa, dan batas memori.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LR(0): tanpa lookahead, state minimal, lemah; gagal pada ekspresi dasar.</li>
<li>SLR(1): memakai FOLLOW global, state seukuran LR(0), gagal pada konteks lokal seperti penugasan C.</li>
<li>LALR(1): lookahead lokal digabung per core, state seukuran LR(0), standar Yacc/Bison/Menhir.</li>
<li>LR(1)/IELR(1): lookahead lokal penuh; LR(1) berstate besar, sedangkan IELR(1) membelah state berkonflik R/R.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7; Denny &amp; Malloy (2010, Sci. Comput. Program. 75(11):943–979).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keempat parser memakai driver runtime yang sama; perbedaannya hanya tabel ACTION/GOTO saat kompilasi tata bahasa. LALR(1) menyeimbangkan tabel seukuran LR(0) dengan kekuatan hampir setara LR(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jadikan LALR(1) pilihan standar untuk generator parser bottom-up. 2) Jika konflik R/R hilang pada LR(1), gunakan IELR(1), misalnya `%define lr.type ielr` di Bison, untuk membelah state penyebab konflik. 3) Hindari LR(0), kecuali untuk tata bahasa sederhana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk tata bahasa 100 aturan: LR(0) ~150 state dengan banyak konflik; SLR(1) 150 state, dapat konflik pada konteks penugasan/dereference; LALR(1) 150 state dan mencakup hampir semua bahasa pemrograman; LR(1) kanonik ~2.500 state; IELR(1) ~155 state dengan kekuatan setara LR(1). Latihan: Apakah runtime LALR(1) berbeda dari LR(1) kanonik? (Kunci: algoritmanya sama; ukuran tabel berbeda.)</p>
<h4>Batas Cakupan</h4>
<p>Menutup teori pembangunan tabel LR (Bab 11–13) sebelum resolusi konflik dan pemulihan galat di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan pemilihan `%define lr.type` di GNU Bison pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap LR(1) lebih cepat saat runtime; keduanya O(n), dengan lookup tabel O(1) per token.</p>
</details>
<details>
<summary><h3>F. Kompresi Tabel LALR(1): Pemadatan Aksi Default dan Comb Vector</h3></summary>
<p><strong>Catatan:</strong> Teknik kompresi tabel ACTION dan GOTO agar muat di memori dengan akses waktu konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami teknik pemadatan tabel parser LALR(1) untuk implementasi produksi seperti Bison.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggantian entri reduce terbanyak per state menjadi aksi default (yydefact).</li>
<li>Teknik comb vector / row displacement (yycheck dan yytable) untuk matriks jarang.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.6; Grune &amp; Jacobs (2008, Parsing Techniques, Ed. 2, ISBN 978-0387202488) Bab 9 §9.10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel ACTION dan GOTO LALR(1) bersifat jarang (sparse). Pemadatan aksi default mengganti reduksi mayoritas tiap state ke vektor 1D yydefact[s], sedangkan row displacement menempatkan baris tak-nol saling tumpang tindih pada array 1D dengan verifikasi yycheck[idx] == s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk tiap state s, pilih aturan reduksi r paling sering sebagai default(s). 2) Simpan hanya entri shift dan reduksi non-default sebagai pasangan (simbol, aksi). 3) Petakan baris s ke offset base[s] pada array 1D tanpa tabrakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika state 7 memiliki 12 entri r3 dan 1 entri s4, simpan default[7]=r3 dan hanya 1 entri eksplisit (token_x → s4), menghemat 92% ruang baris. Latihan: Mengapa aksi shift tidak boleh dijadikan aksi default? (kunci: berisiko menunda deteksi error sintaks hingga beberapa state kemudian).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada representasi memori tabel LALR(1); algoritma pembangkitan item LR(1) dibahas pada Subbab 13A–13C.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung oleh generator Bison pada Bab 16 untuk menghasilkan tabel parser C yang ringkas.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan reduksi default tanpa memperhatikan bahwa deteksi error bisa tertunda satu atau lebih langkah reduksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Resolusi Konflik, Precedence Directives, dan Error Recovery LR</h2></summary>
<p><strong>Catatan:</strong> Praktik resolusi ambiguitas dengan presedensi/asosiativitas, pemulihan galat LR, dan delayed error detection LALR(1).</p>
<details>
<summary><h3>A. Resolusi Konflik Shift-Reduce dengan Deklarasi %left, %right, dan %nonassoc</h3></summary>
<p><strong>Catatan:</strong> Direktif presedensi Yacc/Bison menyelesaikan konflik S/R pada tata bahasa ekspresi ambigu tanpa menambah state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pembandingan presedensi produksi (reduce) dan token lookahead (shift) dengan %left, %right, dan %nonassoc.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Presedensi produksi A → α berasal dari terminal paling kanan α, atau ditentukan melalui `%prec`.</li>
<li>Aturan Reduce (P) vs Shift (t): (1) presedensi t &gt; P → Shift; (2) P &gt; t → Reduce; (3) seri: `%left` → Reduce, `%right` → Shift, `%nonassoc` → Error!</li>
<li>Unary minus (`-x`): `%prec UMINUS` memberi presedensi lebih tinggi daripada `-` biner.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.8.1–4.8.2 (hlm. 279–282); Levine (2009, flex &amp; bison, ISBN 978-0596155971) Bab 3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alih-alih tata bahasa ekspresi bertingkat (E, T, F) dengan banyak produksi unit dan state, gunakan tata bahasa ambigu `E → E + E | E * E | (E) | id` beserta presedensi/asosiativitas. Generator LR membandingkan presedensi produksi dan lookahead saat membangun tabel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Urutkan deklarasi dari presedensi TERENDAH ke TERTINGGI, misalnya `%left '+' '-'`, `%left '*' '/'`, `%right '^'`, `%nonassoc '&lt;' '='`, `%right UMINUS`. 2) Untuk konflik S/R antara `E → E op₁ E` dan lookahead `op₂`, bandingkan levelnya. 3) Level lebih tinggi menang; jika seri, `%left` Reduce, `%right` Shift, `%nonassoc` menolak rangkaian seperti `a &lt; b &lt; c`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada stack `$ E + E` dengan lookahead `*`, produksi berpresedensi `+` (level 1), sedangkan `*` level 2: Shift → `a + (b * c)`. Dengan lookahead `+`, keduanya `%left` level 1: Reduce → `(a + b) + c`. Pada `E → '-' E %prec UMINUS`, `-a * b` dibaca `(-a) * b`. Latihan: aksi pada `$ E &lt; E` dengan lookahead `&lt;` jika `%nonassoc`? (kunci: Error—menolak `a &lt; b &lt; c`).</p>
<h4>Batas Cakupan</h4>
<p>Menyelesaikan konflik S/R, bukan R/R.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan presedensi Bab 2.B dengan fitur Bison pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `%left` menurunkan presedensi atau lupa `%prec` untuk unary `-`, sehingga `-a^b` salah dikelompokkan.</p>
</details>
<details>
<summary><h3>B. Resolusi Konflik Dangling Else dan Konflik Reduce-Reduce pada Generator Parser</h3></summary>
<p><strong>Catatan:</strong> Mengkaji default prefer Shift dan prefer First Rule pada dangling-else serta risiko konflik R/R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keberhasilan default prefer Shift pada dangling-else dan bahaya menyembunyikan konflik R/R.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Default Yacc/Bison: (1) S/R tanpa presedensi → Shift; (2) R/R → pilih produksi yang lebih dahulu ditulis dalam berkas `.y`.</li>
<li>Pada dangling-else (`S → if E then S | if E then S else S | other`), state `[S → if E then S ·]` dan `[S → if E then S · else S]` memilih Shift `else`, sehingga terikat ke `if` terdalam.</li>
<li>Konflik R/R umumnya menandakan bug tata bahasa, berbeda dari S/R dangling-else yang disengaja.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.8.2 (hlm. 282–284); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.4.3 &amp; §3.5.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa presedensi pada konflik S/R, Yacc/Bison memilih Shift; ini menyelesaikan dangling-else sesuai semantik C/Java. Pada R/R, produksi yang kalah tak tercapai dalam konteks tersebut, biasanya karena aturan tumpang tindih atau ambiguitas tak disengaja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk dangling-else, pertahankan satu konflik S/R dan anotasi `%expect 1`, atau pisahkan Matched/Open agar konflik nol. 2) Untuk R/R, jangan mengandalkan urutan aturan: periksa state, temukan aturan yang mereduksi pola sama, lalu faktorkan atau perjelas token pembeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `if c1 then if c2 then s1 else s2`, setelah `s1` dengan lookahead `else`, Shift menyelesaikan `if c2 then s1 else s2` sebelum mereduksi `if c1`. R/R berbahaya: `stmt → expr ';' | assign ';'`, `expr → id`, `assign → id`; jika `expr` lebih dahulu, `assign` tak tercapai. Latihan: mengapa `%expect N` baik untuk dangling-else? (kunci: memastikan konflik S/R tetap tepat 1 dan build gagal jika muncul konflik baru).</p>
<h4>Batas Cakupan</h4>
<p>Resolusi konflik statis LR; GLR dinamis di luar parser deterministik standar.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi dangling-else pada CFG (Bab 2.C) dari sisi parsing bottom-up.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan konflik R/R tanpa inspeksi karena generator tetap berhasil dengan peringatan.</p>
</details>
<details>
<summary><h3>C. Tata Bahasa Ekspresi Ambigu dengan Presedensi vs Tata Bahasa Tak Ambigu Bertingkat</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tata bahasa ekspresi ambigu dengan direktif presedensi dan tata bahasa bertingkat bebas konflik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kedua pendekatan menurut jumlah state, reduksi, dan keterbacaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tata bahasa bertingkat (`E → E+T | T`, `T → T*F | F`, ...): bebas konflik, cocok untuk LL/LR, tetapi menambah rantai reduksi unit.</li>
<li>Tata bahasa ambigu + presedensi (`E → E+E | E*E | ...`): ringkas, lebih sedikit state LR, dan menghindari rantai reduksi unit pada ekspresi sederhana.</li>
<li>Peringatan Aho et al.: direktif presedensi di luar ekspresi/if-else dapat menyembunyikan bug sintaksis.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.8.3 (hlm. 284–286); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.5.2 &amp; §3.6.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tata bahasa bertingkat menyandikan presedensi dalam produksi dan portabel untuk LL/LR. Namun, 15 tingkat operator dapat membuat setiap literal menjalani 15 reduksi unit (`F → ... → E`) serta memperbesar tabel state; tata bahasa ambigu dengan `%left/%right` menguranginya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan tata bahasa ambigu + `%left/%right/%nonassoc` khusus untuk operator ekspresi biner/unary dan dangling-else. 2) Gunakan tata bahasa tak ambigu untuk deklarasi, pernyataan, tipe, dan konstruksi non-ekspresi. 3) Periksa laporan state (`bison -v`) untuk setiap konflik yang diselesaikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 12 tingkat operator, tata bahasa bertingkat dapat menambah ~12 produksi unit dan reduksi per literal `id`; `x = 5;` memerlukan ~12 reduksi untuk `5`. Tata bahasa ambigu + `%left` mereduksi `5` langsung menjadi `expr`. Latihan: mengapa bentuk ambigu + `%left` tidak langsung cocok untuk LL(1)? (kunci: `E → E + E` berekursi kiri sehingga LL(1) berulang tanpa akhir).</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan gaya tata bahasa untuk parser LR/LALR.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan desain tata bahasa Bab 2.B dengan optimasi parser Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan `%left` pada semua konflik pernyataan demi membungkam peringatan.</p>
</details>
<details>
<summary><h3>D. Pemulihan Galat (Error Recovery) pada Parser LR: Panic Mode dan Phrase-Level</h3></summary>
<p><strong>Catatan:</strong> Pemulihan galat sintaksis LR melalui token khusus `error` dan sinkronisasi stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan panic mode LR: pop stack hingga state memiliki transisi pemulihan, buang masukan hingga sinkron, dan gunakan aturan `error` Yacc/Bison.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panic mode LR: pop stack hingga puncak state `s` memiliki transisi `GOTO[s, A]` untuk non-terminal sinkronisasi A, misalnya `stmt`.</li>
<li>Buang lookahead hingga token berada dalam `FOLLOW(A)` (misalnya `;` atau `}`), lalu dorong A dan state `GOTO[s, A]`.</li>
<li>Yacc/Bison: gunakan token khusus `error`, misalnya `stmt : error ';' { yyerrok; }`.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.8.4 (hlm. 286–288); Levine (2009, ISBN 978-0596155971) Bab 6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parser LR mem-pop stack untuk mencari konteks pemulihan terdekat, berbeda dari LL(1) yang memprediksi non-terminal. Panic mode mencari state yang menerima `error` (atau A), lalu membuang masukan hingga pembatas aman seperti `;` atau `}`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambahkan produksi pemulihan pada level pernyataan/blok, misalnya `stmt : error ';'`. 2) Saat `ACTION[s, a] = Error`, laporkan galat dan pop pasangan (simbol, state) hingga state `s'` memiliki aksi Shift pada `error`. 3) Shift `error` ke `s'' = ACTION[s', error]`, lalu lewati masukan hingga token sah, misalnya `;`, reduksi `stmt`, dan panggil `yyerrok`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan `stmt : expr ';' | error ';'` dan masukan rusak `a + * b; c = 1;`, galat pada `*` membuat parser mem-pop `+` dan `a`, menggeser `error`, membuang `*`, `b`, lalu menggeser `;` dan mereduksi `error ';' → stmt`; parsing berlanjut pada `c = 1;`. Latihan: mengapa Yacc/Bison menahan pesan galat tambahan selama 3 token berhasil di-shift? (kunci: mencegah banjir pesan palsu dari satu galat).</p>
<h4>Batas Cakupan</h4>
<p>Pemulihan deterministik LR; perbaikan jarak edit minimum (Burke–Fisher) di luar lingkup.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi recovery LL(1) (Bab 9.E) dan mendasari pelaporan galat DSL Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan `error` terlalu dalam tanpa token sinkronisasi seperti `;`, sehingga recovery dapat macet atau berkonflik.</p>
</details>
<details>
<summary><h3>E. Dampak LALR(1) Delayed Error Detection dibanding LR(1)</h3></summary>
<p><strong>Catatan:</strong> Perbedaan deteksi galat LALR(1), default reduction, dan LR(1) kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan reduksi tambahan LALR(1) sebelum galat tanpa menggeser token ilegal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LR(1) kanonik mendeteksi token ilegal pertama tanpa reduksi yang tidak valid.</li>
<li>Penggabungan lookahead LALR(1) dapat menambah aksi Reduce pada token ilegal; Error baru terdeteksi sebelum Shift.</li>
<li>LALR(1) tidak menerima string ilegal dan tidak pernah menggeser token yang salah.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.7.3 &amp; §4.7.5 (hlm. 269, 276); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.6.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penggabungan lookahead LALR(1), termasuk optimasi `default_action`, dapat memperluas lookahead item reduce sehingga parser melakukan reduksi pada isi stack saat menghadapi token ilegal. Karena tak ada Shift baru, parser tetap mencapai sel Error sebelum token itu digeser.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Berikan masukan yang ilegal setelah prefiks valid. 2) Lacak LR(1) kanonik: pada `S → CC, C → cC | d`, masukan `d$` setelah `d` langsung Error karena state tidak memiliki entri `$`. 3) Pada LALR(1), state gabungan dapat mereduksi `d → C` dahulu, lalu mencapai Error pada `$`; token ilegal tetap tidak di-shift.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `S → CC, C → cC | d` dengan masukan ilegal `d$`, LR(1) kanonik setelah `d` masuk I₄ = {[C → d ·, c/d]} dan langsung Error pada `$`. LALR(1) menggabungkan I₄ dan I₇ menjadi I₄₇ = {[C → d ·, c/d/$]}, mereduksi `d → C`, lalu Error pada `$` di I₂. Latihan: apakah delayed detection mengubah posisi pointer masukan? (kunci: tidak; Reduce hanya mengubah stack, bukan pointer).</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan dampak penggabungan lookahead terhadap aksi semantik dan recovery.</p>
<h4>Keterkaitan</h4>
<p>Waspadai aksi semantik Reduce yang dijalankan sebelum parser mengetahui token berikutnya ilegal.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh aksi semantik merusak, misalnya menulis langsung ke disk, dalam reduksi tanpa memperhitungkan reduksi ekstra LALR(1).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Operator-Precedence, Pratt Parsing, dan Packrat/PEG</h2></summary>
<p><strong>Catatan:</strong> Tiga paradigma parsing di luar tabel LL/LR: Operator-Precedence, Pratt Parsing, serta PEG dan Packrat.</p>
<details>
<summary><h3>A. Operator-Precedence Parsing: Relasi ⋖, ≐, ⋗ dan Tabel Presedensi</h3></summary>
<p><strong>Catatan:</strong> Parsing historis untuk tata bahasa operator tanpa dua variabel bersebelahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan relasi presedensi ⋖, ≐, ⋗ dan memakai tabelnya untuk menemukan handle.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat Operator Grammar: tanpa produksi ε dan tanpa dua non-terminal bersebelahan di ruas kanan.</li>
<li>Relasi terminal a dan b: a ⋖ b (lebih rendah), a ≐ b (setara, misalnya '(' dan ')'), a ⋗ b (lebih tinggi; reduksi).</li>
<li>Mencari handle: scan hingga ⋗, lalu mundur sampai ⋖.</li>
<li>Rujukan: Aho &amp; Ullman (1977, Principles of Compiler Design, ISBN 978-0201000221) Bab 5 §5.4; Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 9 §9.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teknik bottom-up ringan yang mengatur relasi antarterminal (⋖, ≐, ⋗), tanpa otomata LR. Relasi + ⋖ * dan * ⋗ + menyatakan bahwa '*' mengikat lebih kuat daripada '+'.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun tabel presedensi terminal dan '$'. 2) Mulai dengan stack [$] dan masukan w$. 3) Bandingkan terminal teratas stack a dengan lookahead b: jika a ⋖ b atau a ≐ b, shift; jika a ⋗ b, pop dan reduksi hingga relasi ⋖ ditemukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan tabel `$ ⋖ id ⋗ + ⋖ * ⋗ $`, masukan `id + id * id$`: shift id; `id ⋗ +` → reduksi; shift + dan id; `id ⋗ *` → reduksi; `* ⋗ $` → reduksi; `+ ⋗ $` → reduksi. Latihan: Apa relasi '(' dan ')' pada `(E)`? (kunci: `'(' ≐ ')'`).</p>
<h4>Batas Cakupan</h4>
<p>Khusus tata bahasa operator; tidak cocok untuk tata bahasa pernyataan penuh atau token dengan peran unary dan binary, seperti `-`.</p>
<h4>Keterkaitan</h4>
<p>Cikal bakal konseptual Pratt Parsing pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkannya pada tata bahasa dengan A → ε atau dua variabel bersebelahan, seperti A → BC.</p>
</details>
<details>
<summary><h3>B. Pratt Parsing (Top-Down Operator Precedence): nud, led, dan Binding Power</h3></summary>
<p><strong>Catatan:</strong> Teknik Vaughan Pratt (1973) yang memadukan recursive descent dengan penanganan presedensi dan asosiativitas ekspresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang parser Pratt dengan nud, led, serta left/right binding power (lbp, rbp).</p>
<h4>Poin bahasan</h4>
<ul>
<li>`nud` (null denotation): token pembuka ekspresi tanpa operan kiri, seperti literal, `(`, unary `-`; `led` (left denotation): operator infix/postfix dengan operan kiri.</li>
<li>Setiap operator memiliki `lbp` dan `rbp`; asosiatif kiri → `rbp = lbp + 1` (atau `&gt;`), kanan → `rbp = lbp` (atau `&lt;`).</li>
<li>Loop `parse_expr(min_bp)`: `left = nud(tok); while lbp(peek) &gt; min_bp: op = next(); left = led(op, left)`. Inti parser hanya sekitar 15 baris.</li>
<li>Rujukan: Pratt (1973, Top Down Operator Precedence, POPL '73, hlm. 41–51); Crockford / Matklad / Cooper &amp; Torczon (2011) catatan top-down precedence (lihat juga Nystrom, Crafting Interpreters, 2021).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pratt menangani ekspresi bertingkat pada recursive descent tanpa rangkaian fungsi `parse_E`, `parse_T`, dan seterusnya. Token mendefinisikan `nud` dan/atau `led`; `min_bp` membatasi operator yang dikonsumsi loop `while`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan `(lbp, rbp)`: `+` (10, 11) kiri; `*` (20, 21) kiri; `^` (30, 30) kanan; unary `-` (`rbp=25`). 2) Pada `parse_expr(min_bp)`, panggil `left = tok.nud()`. 3) Selama `peek().lbp &gt; min_bp`, konsumsi `op`, lalu `left = op.led(left)`; `led` memanggil `parse_expr(op.rbp)` untuk sisi kanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `1 + 2 * 3`, `parse_expr(0)` menghasilkan `nud(1)` → `1`; `+` (10 &gt; 0) memanggil `parse_expr(11)`. Di dalamnya, `nud(2)` → `2`; `*` (20 &gt; 11) memanggil `parse_expr(21)` → `3`. Hasilnya `(1 + (2 * 3))`. Latihan: Mengapa `^` asosiatif kanan memakai `rbp = lbp` (atau `lbp - 1` bila syaratnya `&gt;`)? (kunci: agar `^` berikutnya di kanan masuk rekursi, membentuk `a ^ (b ^ c)`).</p>
<h4>Batas Cakupan</h4>
<p>Cocok untuk ekspresi infix, prefix, postfix, dan ternary; pernyataan blok/if/while tetap memakai recursive descent biasa.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada parser ekspresi kompilator dan interpreter modern, termasuk Rust `rustc`, V8, dan DSL.</p>
<h4>Kesalahan umum</h4>
<p>Memberi operator asosiatif kanan `rbp = lbp + 1`, yang menjadikannya asosiatif kiri.</p>
</details>
<details>
<summary><h3>C. Parsing Expression Grammars (PEG): Pilihan Terurut / dan Semantik Longest-Match</h3></summary>
<p><strong>Catatan:</strong> Formalisme Ford (2004) yang mengganti pilihan simetris CFG `|` dengan pilihan terurut `/`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan pilihan terurut PEG dari pilihan CFG serta memahami predikat lookahead `&amp;` dan `!`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilihan `e₁ / e₂`: coba `e₁`; hanya jika gagal, mundur dan coba `e₂`.</li>
<li>Pengulangan `e*` dan `e+` bersifat rakus: mengonsumsi sebanyak mungkin tanpa mundur bila pola berikutnya gagal.</li>
<li>Predikat tanpa konsumsi token: `&amp;e` berhasil bila `e` cocok; `!e` berhasil bila `e` gagal.</li>
<li>Rujukan: Ford (2004, Parsing Expression Grammars: A Recognition-Based Syntactic Foundation, POPL '04, hlm. 111–122); Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 15 §15.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PEG berbasis pengenalan, bukan generasi, dan pilihannya terurut. Dalam `A ← e₁ / e₂`, jika `e₁` berhasil, `e₂` tidak dicoba meski kelanjutan masukan gagal. Predikat `&amp;e` dan `!e` memungkinkan pengenalan sejumlah bahasa non-CFL, termasuk `{aⁿbⁿcⁿ}`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Urutkan alternatif dari paling spesifik/panjang ke paling umum, misalnya `if E then S else S / if E then S` atau `&lt;= / &lt;`. 2) Gunakan `!kw` sebelum identifier agar kata kunci tidak cocok sebagai `id`. 3) Hindari rekursi kiri langsung pada PEG standar karena dapat menyebabkan loop tak berhingga, kecuali memakai ekstensi Warth.</p>
<h4>Contoh &amp; latihan</h4>
<p>CFG `A → a | ab` mencocokkan `'ab'`. PEG `A ← 'a' / 'ab'` hanya mencocokkan `'a'` dan menyisakan `'b'`; tulis `A ← 'ab' / 'a'`. Dengan predikat, `{aⁿbⁿcⁿ}` dapat ditulis: `S ← &amp;(A 'c') 'a'+ B !. ; A ← 'a' A? 'b' ; B ← 'b' B? 'c'`. Latihan: Mengapa urutan `S ← 'if' E 'then' S / 'if' E 'then' S 'else' S` keliru untuk nested `if-then-else`? (kunci: cabang pertama sukses tanpa `else`, sehingga `else` diabaikan dan gagal di tingkat luar).</p>
<h4>Batas Cakupan</h4>
<p>Membahas PEG formal; PEG dengan memoization dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada parser modern, antara lain PEG.js, Lark Earley/PEG, dan Python 3.9+.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin urutan aturan CFG ke PEG tanpa mendahulukan alternatif prefiks panjang pada `/`.</p>
</details>
<details>
<summary><h3>D. Packrat Parsing: Memoisasi Linier O(n) untuk PEG dan Kompromi Memori</h3></summary>
<p><strong>Catatan:</strong> Memoisasi membuat parser PEG backtracking memiliki waktu O(n), dengan biaya memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan memoization `(aturan, posisi) → (hasil, posisi_baru)` pada Packrat dan biaya memorinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ford (2002): simpan hasil evaluasi non-terminal A pada posisi masukan `pos` dalam `memo[A, pos]`.</li>
<li>Maksimal |V| × n sel dihitung sekali → waktu O(n), termasuk dengan backtracking lokal dan predikat `&amp;`/`!`.</li>
<li>Memori O(|V| × n) untuk masukan dan tabel memo; bukan streaming O(depth).</li>
<li>Rujukan: Ford (2002, Packrat Parsing: Simple, Powerful, Lazy, Linear Time, ICFP '02, hlm. 36–47); Ford (2004, POPL '04).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa memoization, PEG backtracking dapat mengevaluasi aturan berulang kali pada posisi yang sama hingga waktu eksponensial. Packrat menyimpan hasil `parse_A(pos)`—AST dan posisi akhir, atau `FAIL`—dalam `memo[A, pos]`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sebelum `parse_A(pos)`, periksa `memo[A][pos]`; jika terisi, kembalikan hasilnya. 2) Jika kosong, jalankan aturan A, simpan `(status, next_pos, ast)`, lalu kembalikan. 3) Untuk mengurangi memori, gunakan *sliding window* atau memoization hanya pada non-terminal mahal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berkas 100.000 karakter dengan 60 non-terminal memerlukan hingga 6 × 10⁶ entri (sekitar 50–200 MB RAM pada lingkungan OOP) dan maksimal 6 × 10⁶ evaluasi aturan. Latihan: Mengapa Python 3.9 mengganti parser LL(1) dengan PEG/Packrat? (kunci: menangani sintaks modern seperti match/assignment expression yang sulit dengan lookahead 1-token, sambil menjaga waktu O(n)).</p>
<h4>Batas Cakupan</h4>
<p>Packrat klasik dibahas di sini; rekursi kiri dapat didukung dengan seeding iteratif pada tabel memo (Warth et al. 2008).</p>
<h4>Keterkaitan</h4>
<p>Menutup perbandingan arsitektur parser modern di Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Packrat lebih hemat memori daripada LALR(1); Packrat memakai O(n|V|) demi waktu O(n) dan backtracking penuh.</p>
</details>
<details>
<summary><h3>E. Kapan Memilih Pratt/PEG vs LL(1)/LALR(1) pada Parser Modern</h3></summary>
<p><strong>Catatan:</strong> Panduan memilih teknik parsing berdasarkan proyek, bahasa, dan kebutuhan pelaporan galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan dan kekurangan paradigma parsing untuk proyek nyata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Recursive Descent + Pratt: cocok untuk bahasa produksi tulisan tangan; memberi kontrol AST dan galat, tanpa ketergantungan tool.</li>
<li>LALR(1) / IELR(1) (Bison/Menhir): cocok untuk tata bahasa deklaratif besar dan stabil, dengan pemeriksaan bebas ambiguitas secara statis.</li>
<li>PEG / Packrat: cocok untuk prototipe, DSL tanpa lexer terpisah, dan format data kompleks dengan lookahead tak terbatas.</li>
<li>Rujukan: Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 18; Parr &amp; Fisher (2011, LL(*): The Foundation of the ANTLR Parser Generator, PLDI '11).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tidak ada algoritma parsing terbaik untuk semua kasus. Recursive Descent + Pratt unggul dalam fleksibilitas galat dan debugging; generator LALR(1)/ANTLR cocok untuk tata bahasa deklaratif dan kebutuhan pemeriksaan konflik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bahasa umum dengan galat rinci, seperti Rust/Go/TypeScript: Recursive Descent + Pratt. 2) Tata bahasa LR-friendly dan generator otomatis, seperti SQL/PostgreSQL, Ruby, PHP: LALR(1)/Bison. 3) DSL cepat atau tata bahasa scannerless: PEG/Packrat atau ANTLR4.</p>
<h4>Contoh &amp; latihan</h4>
<p>PostgreSQL dan SQLite memakai Bison/Lemon (LALR(1)) untuk tata bahasa SQL yang besar; Go dan Clang memakai Recursive Descent + Pratt untuk pesan galat dan pemulihan kontekstual. Latihan: Mengapa PEG kurang cocok untuk mendeteksi semua ambiguitas secara statis? (kunci: `/` menyembunyikan ambiguitas dengan memilih cabang pertama).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemilihan arsitektur; studi kasus alat dibahas pada Bab 16–17.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani teori parsing Bab 7–15 dengan rekayasa kompilator dan DSL Bab 16–17.</p>
<h4>Kesalahan umum</h4>
<p>Memakai generator berat untuk ekspresi kecil yang cukup ditangani Pratt, atau menulis LALR(1) manual tanpa generator.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi 1: Parser Kompilator dan Generator (Yacc/Bison, ANTLR)</h2></summary>
<p><strong>Catatan:</strong> Penerapan LL, LR, dan LALR pada generator parser industri (Yacc/GNU Bison, ANTLR4), mencakup aksi semantik, bahasa nyata, dan pengujian.</p>
<details>
<summary><h3>A. Arsitektur Parser Generator Bottom-Up (Yacc / GNU Bison) dan Format Spesifikasi .y</h3></summary>
<p><strong>Catatan:</strong> Struktur berkas `.y` dan kompilasi CFG oleh Bison menjadi `yyparse()` berbasis tabel LALR(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca dan menulis spesifikasi `.y`: token, presedensi, produksi, serta integrasi `yylex()`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga bagian `.y` dipisahkan `%%`: (1) deklarasi (`%token`, `%left`, `%union`, `%type`); (2) aturan CFG dan aksi C `{ ... }`; (3) kode pendukung C.</li>
<li>Komunikasi lexer–parser: `yyparse()` memanggil `yylex()` dan membaca atribut token dari `yylval`.</li>
<li>`$$` menyimpan nilai semantik ruas kiri; `$1, $2, ...` merujuk simbol ruas kanan.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 §4.9.1–4.9.2; Levine (2009, flex &amp; bison, ISBN 978-0596155971) Bab 1 &amp; 3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Yacc/Bison membaca CFG dari `.y`, membangun tabel aksi dan goto LALR(1) (atau IELR(1)/GLR bila diminta), lalu menghasilkan `yyparse()` C/C++. Aksi semantik `{ ... }` pada produksi dijalankan saat reduksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Deklarasikan terminal lexer dengan `%token`. 2) Tetapkan tipe semantik lewat `%union` atau `%define api.value.type`. 3) Tulis produksi dan aksi, misalnya `{ $$ = ... $1 ... $3; }`. 4) Hubungkan `yylex()` untuk mengembalikan kode token dan mengisi `yylval`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalkulator Bison: `%token NUM` / `%left '+' '-'` / `%left '*' '/'` / `%%` / `expr : expr '+' expr { $$ = $1 + $3; } | expr '*' expr { $$ = $1 * $3; } | '(' expr ')' { $$ = $2; } | NUM { $$ = $1; };`. Untuk `2 + 3 * 4`, reduksi menghasilkan `3 * 4 = 12`, lalu `2 + 12 = 14`. Latihan: Kapan `{ $$ = $1 + $3; }` dijalankan? (kunci: saat aksi Reduce `expr → expr '+' expr`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada LALR(1) standar Bison; GLR (`%glr-parser`) di luar parser deterministik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Lexer/Flex (Buku 12 Bab 16) dengan Parser/Bison (Buku 13 Bab 13–14).</p>
<h4>Kesalahan umum</h4>
<p>Mengira `$n` menunjuk posisi karakter, atau lupa bahwa aksi tengah (*mid-rule action*) memiliki indeks `$k` tersendiri.</p>
</details>
<details>
<summary><h3>B. Aksi Semantik S-Attributed / L-Attributed dan Konstruksi AST Saat Parsing</h3></summary>
<p><strong>Catatan:</strong> Konstruksi AST dan evaluasi atribut selama parsing LL maupun LR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan S-attributed (atribut tersintesis) dan L-attributed (tersintesis serta terwaris kiri), lalu menerapkannya pada AST.</p>
<h4>Poin bahasan</h4>
<ul>
<li>S-attributed hanya memakai atribut tersintesis dari anak ke induk; dapat dievaluasi satu pass pada parser LR bottom-up.</li>
<li>L-attributed mengizinkan atribut terwaris yang bergantung pada induk atau simbol kiri; sesuai untuk parser LL top-down.</li>
<li>Saat reduksi, buat simpul AST dengan `mknode(op, left, right)` pada `$$`, lalu simpan pointer di stack nilai.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 5 §5.2–5.3 (hlm. 310–320); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 4 §4.3–4.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Syntax-Directed Definition (SDD) memasangkan atribut dengan simbol tata bahasa. S-attributed menghitung atribut tersintesis dari bawah ke atas saat reduksi LR. L-attributed juga mengizinkan atribut terwaris yang mengalir dari kiri ke kanan; cocok untuk parameter recursive descent LL, atau memerlukan marker non-terminal pada LR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada LR/Bison, buat simpul AST tiap reduksi dengan S-attributed, misalnya `$$ = make_binop('+', $1, $3)`. 2) Pada LL/recursive descent, teruskan atribut terwaris sebagai parameter, misalnya `parse_E_prime(Node* left_acc)`, untuk memulihkan asosiatif kiri pada `E → T E'`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `E → T E', E' → + T E' | ε`, tata bahasa LL berekursi kanan. Agar `a - b - c` menjadi AST kiri `(a - b) - c`, `parse_E_prime(inh)` mulai dengan `inh = a`, membaca `- b`, membuat `new_node = sub(inh, b)`, lalu meneruskannya ke `parse_E_prime(new_node)`. Latihan: Mengapa L-attributed lebih mudah ditulis pada recursive descent LL daripada Bison LR? (kunci: `parse_A(inh)` menerima nilai terwaris sebagai parameter sebelum badan `A` selesai dipindai).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi AST dan evaluasi tipe sederhana; analisis semantik multi-pass kompleks dibahas terpisah.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi perubahan asosiatif akibat eliminasi rekursi kiri (Bab 3.D) dan membangun AST (Bab 2.E).</p>
<h4>Kesalahan umum</h4>
<p>Membangun AST asosiatif kanan untuk `a - b - c` hanya karena tata bahasa LL memakai rekursi kanan `E' → - T E'`.</p>
</details>
<details>
<summary><h3>C. Arsitektur ANTLR4 dan Strategi ALL(*) (Adaptive LL) di Atas LL(k)</h3></summary>
<p><strong>Catatan:</strong> Generator parser top-down ANTLR4 mendukung rekursi kiri langsung dan lookahead dinamis ALL(*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara ALL(*) mengatasi batas LL(1)/LL(k) dan penanganan rekursi kiri ekspresi oleh ANTLR4.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LL(k) statis membesarkan tabel saat k meningkat dan gagal pada lookahead tak terbatas, misalnya membedakan deklarasi dari ekspresi.</li>
<li>ALL(*) (Parr et al., 2014) menentukan keputusan saat runtime dengan menjalankan sub-otomata DFA (ATN) sepanjang lookahead yang diperlukan.</li>
<li>ANTLR4 menulis ulang rekursi kiri langsung, misalnya `expr : expr '*' expr | expr '+' expr | INT;`, menjadi struktur presedensi/Pratt-like.</li>
<li>Rujukan: Parr, Harwell &amp; Fisher (2014, Adaptive LL(*) Parsing: The Power of Dynamic Analysis, OOPSLA '14, hlm. 579–598); Parr (2013, The Definitive ANTLR 4 Reference, ISBN 978-1934356999) Bab 11 &amp; 15.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ANTLR4 memakai Adaptive LL(*) (ALL(*)), bukan analisis LL(k) statis. ATN menumbuhkan DFA keputusan secara malas saat runtime berdasarkan lookahead aktual, sehingga dapat melihat sebarang panjang secara deterministik dan efektif linier pada program nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis aturan ekspresi rekursif kiri langsung dari presedensi tertinggi ke terendah: `expr : expr '*' expr | expr '+' expr | INT`. 2) Manfaatkan Listener/Visitor untuk CST. 3) Hindari predikat semantik mahal di jalur panas agar cache DFA ALL(*) efektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Java/C#, membedakan cast, ekspresi berkurung, dan lambda `(a, b) -&gt; ...` dapat memerlukan lookahead lebih dari 20 token. LL(1) dan LALR(1) kesulitan, sedangkan ALL(*) mensimulasikan ATN hingga menemukan `-&gt;` atau akhir kurung, lalu men-cache transisi DFA. Latihan: Mengapa ANTLR4 menolak rekursi kiri tak langsung (`A : B 'a'; B : A 'b'`)? (kunci: penulisan ulang otomatis hanya menangani rekursi kiri langsung dalam satu aturan).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur ALL(*) dan perbandingan praktis dengan Bison LALR(1).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi LL(k) pada Bab 9.D dan menunjukkan evolusi parser top-down.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ALL(*) selalu O(n) pada kasus terburuk; batas teoretisnya O(n⁴), meski tata bahasa pemrograman nyata umumnya O(n).</p>
</details>
<details>
<summary><h3>D. Menangani Fitur Bahasa Nyata: Typedef-Name Ambiguity (Lexer Hack) pada C/C++</h3></summary>
<p><strong>Catatan:</strong> Kasus C yang menunjukkan ambiguitas `typedef` dan batas bahasa bebas konteks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ambiguitas `(T) * x` tanpa tabel simbol serta solusi Lexer Hack.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada `(T) * x`, makna bisa perkalian `(variabel T) dikali x` atau cast pointer (tipe T) atas dereference `*x`.</li>
<li>CFG murni gagal membedakan `typedef-name` dan `var-name`, sebab keduanya leksikalnya `IDENTIFIER`; pembedaan ini peka konteks.</li>
<li>Lexer Hack berbagi tabel simbol antara lexer dan parser. Setelah reduksi deklarasi `typedef`, nama didaftarkan agar lexer mengembalikan `TYPE_NAME`, bukan `IDENTIFIER`.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4 (catatan C grammar); Kernighan &amp; Ritchie (1988, The C Programming Language, Ed. 2, ISBN 978-0131103627) Appendix A13.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa nyata tidak selalu 100% bebas konteks. Dalam C, `(A) - (B)` berarti pengurangan jika `A` variabel, tetapi cast nilai `-B` ke tipe `A` jika `A` didefinisikan oleh `typedef int A;`. Karena LL(1)/LALR(1) hanya melihat token, parser perlu memberi umpan balik ke lexer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Sediakan tabel simbol berlingkup yang dapat diakses `yylex()` dan `yyparse()`. 2) Setelah mem-parse `typedef ... nama;`, tandai `nama` sebagai `IS_TYPEDEF`. 3) Saat mengenali identifier, `yylex()` memeriksa tabel dan mengembalikan `TYPE_NAME` jika konteks mengizinkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `typedef int T; void f() { int x = (T) * p; }`, tanpa Lexer Hack parser melihat `( IDENTIFIER ) * IDENTIFIER` dan menganggapnya perkalian. Setelah deklarasi `typedef int T;` direduksi, `T` didaftarkan; lexer mengembalikannya sebagai `TYPE_NAME`, sehingga `( TYPE_NAME ) * p` diparse sebagai cast ke tipe `T` atas `*p`. Latihan: Mengapa masalah Lexer Hack tidak muncul pada Rust/Go/TypeScript modern? (kunci: sintaks tipe dibedakan dengan kata kunci atau tanda baca, misalnya `x as T`, `var x: T`, atau `T(x)`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas leksikal-sintaksis (Buku 12 + Buku 13); parser GLR penuh untuk C++ di luar lingkup inti.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas CFG murni dalam rekayasa kompilator industri.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan `yylex()` melakukan buffering multi-token sebelum tabel simbol diperbarui oleh reduksi `typedef`.</p>
</details>
<details>
<summary><h3>E. Pengujian Tata Bahasa, Membaca Laporan Konflik bison -v, dan Fuzzing Parser</h3></summary>
<p><strong>Catatan:</strong> Teknik verifikasi melalui laporan state Bison `.output` dan grammar-based fuzzing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca laporan `.output` dari `bison -v` untuk melacak konflik serta merancang uji positif, negatif, dan fuzzing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laporan `.output` (`bison -v`) menampilkan state, item, konflik S/R atau R/R, serta token lookahead pemicunya.</li>
<li>Debug konflik: cari baris `conflict`, periksa state sumber dan aturan yang bertabrakan, lalu telusuri jalur dari State 0.</li>
<li>Uji parser dengan unit test positif (AST yang diharapkan), negatif (error recovery tanpa crash), dan fuzzing berbasis tata bahasa.</li>
<li>Rujukan: Levine (2009, flex &amp; bison, ISBN 978-0596155971) Bab 7 (Ambiguity and Conflicts); Zeller et al. (2019–2024, The Fuzzing Book, bab Grammar-Based Fuzzing).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parser yang berhasil dikompilasi tetap perlu diaudit statis lewat `bison -v` dan diuji dinamis. Laporan `.output` menunjukkan state yang bermasalah, aturan bertabrakan, dan lookahead pemicu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jalankan `bison -v parser.y` untuk menghasilkan `parser.output`. 2) Cari `State X conflicts: Y shift/reduce`. 3) Periksa item State X dan lookahead dalam kurung siku `[token]`. 4) Uji input valid, input rusak untuk memeriksa recovery tanpa kebocoran memori atau infinite loop, dan input termutasi lewat fuzzing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laporan: `State 12 conflicts: 1 shift/reduce` / `2 stmt: IF expr THEN stmt .` / `3 stmt: IF expr THEN stmt . ELSE stmt` / `ELSE shift, and go to state 15` / `ELSE [reduce using rule 2 (stmt)]`. Pada token `ELSE`, parser dapat Shift ke State 15 atau Reduce aturan 2 (dangling-else); Bison memilih Shift. Latihan: Mengapa fuzzing perlu mencakup string valid dan termutasi? (kunci: menguji error recovery serta batas kedalaman stack agar crash atau stack overflow terdeteksi).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada debugging dan pengujian parser; integrasi ke pipeline front-end DSL dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dengan panduan rekayasa kompilator terapan.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan konflik Bison tanpa membaca `.output`, atau hanya menguji input valid.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi 2: Perancangan Domain-Specific Language (DSL) dan Format Data</h2></summary>
<p><strong>Catatan:</strong> Penerapan CFG dan parsing untuk DSL eksternal, format data terstruktur, tata bahasa sensitif-indentasi, dan pelaporan galat.</p>
<details>
<summary><h3>A. Perancangan Tata Bahasa DSL Eksternal (SQL Subset, Query Filter, Konfigurasi)</h3></summary>
<p><strong>Catatan:</strong> Merancang CFG DSL yang jelas, tak ambigu, dan mudah dikembangkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang EBNF/CFG DSL query atau konfigurasi yang memenuhi LL(1)/LALR(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintaks DSL sebaiknya deklaratif dan ringkas, dengan kata kunci jelas serta klausa terstruktur dan tak ambigu.</li>
<li>Contoh: `Query → Expr`, `Expr → OrExpr`, `OrExpr → AndExpr ('OR' AndExpr)*`, `Atom → ID Op Value | '(' Expr ')'`.</li>
<li>Pilih LL(1)/recursive descent untuk DSL kecil dan galat kustom; LALR(1)/ANTLR untuk tata bahasa besar.</li>
<li>Rujukan: Fowler (2010, Domain-Specific Languages, ISBN 978-0321712943) Bab 17 &amp; 21–23; Parr (2013, ISBN 978-1934356999) Bab 3 &amp; 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DSL berfokus pada keterbacaan bagi pakar domain, misalnya kueri, aturan bisnis, atau konfigurasi. Tata bahasa LL(1) atau bertingkat mencegah ambiguitas dan menyederhanakan AST.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftarkan entitas dan operator domain. 2) Susun EBNF dari dokumen hingga literal dan pengenal. 3) Tetapkan presedensi (`NOT &gt; AND &gt; OR &gt; perbandingan`). 4) Uji LL(1) (Bab 8.D) atau LALR(1) (Bab 13).</p>
<h4>Contoh &amp; latihan</h4>
<p>Tata bahasa Filter LL(1): `Query → OrExpr $`, `OrExpr → AndExpr OrRest`, `OrRest → 'OR' AndExpr OrRest | ε`, `AndExpr → NotExpr AndRest`, `AndRest → 'AND' NotExpr AndRest | ε`, `NotExpr → 'NOT' NotExpr | Atom`, `Atom → '(' OrExpr ')' | ID CompOp Literal`. Masukan `status = 'aktif' AND (umur &gt; 18 OR vip = true)` menghasilkan AST `AND(EQ(status,'aktif'), OR(GT(umur,18), EQ(vip,true)))`. Latihan: Apa dampak menyatukan level OR dan AND dalam `Expr → Expr ('AND'|'OR') Expr`? (kunci: `A OR B AND C` ambigu antara `(A OR B) AND C` dan `A OR (B AND C)`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada DSL eksternal yang memiliki berkas teks dan parser; DSL internal berupa library API tidak memerlukan parser CFG.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan presedensi (Bab 2.B) dan penghilangan rekursi kiri (Bab 3.D) pada kasus bisnis.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pemisah ambigu, seperti spasi atau baris baru opsional tanpa titik koma, sebelum memastikan determinisme tata bahasa.</p>
</details>
<details>
<summary><h3>B. Konstruksi Parser untuk Format Terstruktur Bersarang (JSON, S-Expression, Ekspresi)</h3></summary>
<p><strong>Catatan:</strong> Membangun parser LL(1) format data bersarang tanpa generator eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan tata bahasa JSON LL(1) dan mengimplementasikan recursive descent.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tata bahasa JSON (RFC 8259): `Value → Object | Array | STRING | NUMBER | 'true' | 'false' | 'null'`, `Object → '{' (Pair (',' Pair)*)? '}'`, `Array → '[' (Value (',' Value)*)? ']'`.</li>
<li>JSON LL(1): FIRST alternatif `Value` saling lepas (`{'{', '[', STRING, NUMBER, 'true', 'false', 'null'}`); bentuk kosong dipilih lewat `'}'` versus `STRING`.</li>
<li>S-Expression: `SExpr → ATOM | '(' SExpr* ')'` — juga LL(1).</li>
<li>Rujukan: Bray (2017, RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.3.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>JSON dan S-Expression dirancang agar LL(1): token awal membedakan konstruksi, misalnya `'{'` untuk objek dan `'['` untuk larik. Recursive descent tanpa backtracking dapat mengurai dalam O(n), dengan implementasi ringkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ubah EBNF menjadi aturan LL(1), misalnya `Members → Pair MembersRest | ε`, `MembersRest → ',' Pair MembersRest | ε`, atau loop. 2) `parse_value()` memilih berdasarkan 7 token awal. 3) `parse_object()` mengembalikan objek kosong jika lookahead `'}'`; selain itu parse `Pair` dan ulangi selama ada koma.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `{"a": [1, true]}`, `parse_value` melihat `'{'` lalu memanggil `parse_object`; setelah kunci `"a"` dan `':'`, nilai `'['` memicu `parse_array`, yang membaca `1`, `true`, lalu `']'` dan `'}'`. *Trailing comma* seperti `[1, 2,]` ditolak karena sesudah koma parser wajib membaca `Value`. Latihan: Bagaimana mengizinkan trailing comma opsional pada larik? (kunci: sesudah koma, jika lookahead `']'`, keluar dari loop tanpa memanggil `parse_value()`).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup sintaks data bersarang, bukan validasi skema JSON atau streaming SAX/pull-parser.</p>
<h4>Keterkaitan</h4>
<p>Contoh produksi parser LL(1) (Bab 9.A).</p>
<h4>Kesalahan umum</h4>
<p>Tidak membatasi kedalaman recursive descent dapat menyebabkan stack overflow pada JSON bersarang ekstrem; tetapkan batas maksimum.</p>
</details>
<details>
<summary><h3>C. Penanganan Tata Bahasa Sensitif-Indentasi (Off-Side Rule) dengan Token INDENT/DEDENT</h3></summary>
<p><strong>Catatan:</strong> Trik lexer untuk mengurai bahasa berindentasi seperti Python, Haskell, dan YAML dengan CFG baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang stack indentasi lexer yang menghasilkan token sintetis `INDENT`, `DEDENT`, dan `NEWLINE`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>CFG murni tidak dapat menghitung kesamaan jumlah spasi antarbaris dalam aturan sintaksis.</li>
<li>Off-Side Rule (Landin, 1966/Python): lexer memakai stack level indentasi berawal `[0]` dan mengubah perubahannya menjadi token `INDENT`/`DEDENT`.</li>
<li>Aturan parser: `Suite → NEWLINE INDENT Stmt+ DEDENT`; struktur tetap bebas konteks dan cocok untuk LL(1)/PEG.</li>
<li>Rujukan: Van Rossum et al. (Python Language Reference §2.1.8 Indentation); Landin (1966, The Next 700 Programming Languages, Commun. ACM 9(3):157–166).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada bahasa off-side, indentasi menggantikan kurung kurawal. Lexer membandingkan spasi awal baris dengan puncak stack lalu memancarkan token virtual `INDENT` atau nol/lebih `DEDENT`, sehingga parser CFG tidak perlu melacak spasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi `indent_stack = [0]`. 2) Di awal baris logis, abaikan baris kosong/komentar dan isi dalam `()[]{}`; hitung spasi `n`. 3) Jika `n &gt; top`, push dan pancarkan `INDENT`. 4) Jika sama, tanpa token. 5) Jika `n &lt; top`, pop dan pancarkan `DEDENT` hingga `top == n`; jika `n` tak ditemukan, laporkan `IndentationError`. 6) Di EOF, pop semua nilai positif menjadi `DEDENT`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode: `if x:` (NEWLINE), `  a = 1` (n=2, stack `[0,2]`, `INDENT`), `  if y:` (NEWLINE), `    b = 2` (n=4, stack `[0,2,4]`, `INDENT`), `c = 3` (n=0, dua `DEDENT`). Parser cukup membaca `INDENT ... DEDENT` seperti `'{' ... '}'`. Latihan: Dengan stack `[0,4,8]` dan `n=6`, apa hasilnya? (kunci: setelah pop 8, nilai 6 tidak ada di stack; muncul `IndentationError`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interaksi lexer-parser; Python 3 menolak pencampuran tab/spasi yang ambigu.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pemindaian leksikal (Buku 12 Bab 16) dengan blok CFG (Buku 13).</p>
<h4>Kesalahan umum</h4>
<p>Lupa memancarkan `DEDENT` tersisa saat EOF atau memancarkan `NEWLINE`/`INDENT` di dalam tanda kurung multiline.</p>
</details>
<details>
<summary><h3>D. Pelaporan Galat Sintaksis yang Ramah Pengguna (Lokasi Baris/Kolom dan Saran Token)</h3></summary>
<p><strong>Catatan:</strong> Menyusun galat kompilator/DSL dengan lokasi tepat dan saran perbaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menambahkan rentang lokasi (Span) pada node/token dan menghasilkan pesan galat informatif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>`Span` menyimpan `(file, line_start, col_start, line_end, col_end)` pada setiap token dan simpul AST.</li>
<li>Pesan galat memuat posisi, token ditemukan (*found*), token yang diharapkan (*expected*), serta cuplikan berkaret (`^^^`).</li>
<li>Token diharapkan: cabang fungsi/FIRST pada LL(1); kolom tak-error pada `ACTION[top_state, *]` untuk LR.</li>
<li>Rujukan: Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 3 §3.5.1; Tratt / Jeffery (2003, Generating Syntax Errors with Examples, ACM TOPLAS 25(5):631–640).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Galat generik seperti `'Syntax error'` tidak membantu. Parser LL(1) atau LR(1) mengetahui token valid pada posisi saat ini, sehingga dapat mengumpulkan *expected tokens* dan memakai `Span` untuk menampilkan konteks akurat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tempelkan `Span` pada token; saat reduksi `A → X₁...X_k`, hitung `Span(A) = merge(Span(X₁), Span(X_k))`. 2) Saat galat, kumpulkan terminal dengan aksi ≠ Error dan petakan token internal ke label ramah. 3) Tampilkan cuplikan baris dengan `^` di bawah kolom galat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan `'Syntax error at line 4'` dengan: `'Baris 4, kolom 15: Ditemukan token "then", diharapkan salah satu dari {";", "+", ")"}\n  4 |   if (x &gt; 5 then\n    |             ^^^^'`. Pada LR, daftar token berasal dari kolom terminal bukan Error di baris state puncak stack. Latihan: Mengapa *default reduction* dapat mengurangi akurasi daftar token diharapkan pada LALR(1)? (kunci: deteksi galat tertunda; reduksi ekstra menimpa state asal kesalahan).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup diagnostik sintaksis; galat tipe semantik dapat memakai `Span` AST yang sama.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemulihan galat Bab 9.E dan Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan nama token internal seperti `TOK_LPAREN` atau `$end`, bukan simbol mudah dibaca seperti `'('` atau `'akhir berkas'`.</p>
</details>
<details>
<summary><h3>E. Integrasi Lexer (Buku 12) dan Parser (Buku 13) dalam Pipeline Front-End DSL</h3></summary>
<p><strong>Catatan:</strong> Menyatukan aliran karakter hingga AST tervalidasi dalam arsitektur front-end.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang integrasi end-to-end lexer DFA (Buku 12) dan parser CFG (Buku 13).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur *pull-based*: parser memanggil `Lexer.next_token()` saat `match()` atau *shift* memerlukan token; hemat memori.</li>
<li>Kontrak: enum `TokenKind`, struct `Token { kind, lexeme, literal_val, span }`, serta `EOF` sebagai token `$`.</li>
<li>Lexer menangani komentar, whitespace, dan literal angka/string; parser menangani struktur bersarang, presedensi, dan AST.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 1 §1.2 &amp; Bab 3–4; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 1 &amp; Bab 3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Front-end menghubungkan DFA leksikal dengan parser CFG melalui aliran token. Model *pull-based* meminta token saat diperlukan, tanpa memuat seluruh array token; memori leksikal O(1) per token.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan `Token` berisi `kind`, `lexeme`/`value`, dan `span`. 2) Implementasikan `Lexer` dengan `peek()` satu token atau buffer cincin kecil untuk lookahead `k`. 3) Parser LL(1)/Pratt/LALR(1) meminta token dan membangun `AST`. 4) Kembalikan `Result&lt;AST, List&lt;SyntaxError&gt;&gt;` agar galat dapat dilaporkan bersama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `let x = 2 + 3 * 4;`, DFA menghasilkan `LET`, `ID('x')`, `EQ`, `NUM(2)`, `PLUS`, `NUM(3)`, `STAR`, `NUM(4)`, `SEMI`, `EOF`. Parser mencocokkan `LET`, `ID`, dan `EQ`, lalu `parse_expr(0)` membentuk `Add(2, Mul(3, 4))`; setelah `SEMI`, hasilnya `LetStmt('x', Add(2, Mul(3, 4)))`. Latihan: Mengapa `// ...` sebaiknya dibuang lexer, bukan dimasukkan ke CFG? (kunci: komentar dapat berada di antara token mana pun; aturan komentar akan membebani hampir semua produksi).</p>
<h4>Batas Cakupan</h4>
<p>Menutup aplikasi Buku 13; pemeriksaan tipe, generasi IR, dan optimasi berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Buku 12 (Bab 16) dengan Buku 13 (Bab 8–17).</p>
<h4>Kesalahan umum</h4>
<p>Menaruh parsing bersarang di regex lexer atau aturan whitespace/komentar dalam CFG inti.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir: Peta Komputasi CFG dan Jembatan ke Buku 14</h2></summary>
<p><strong>Catatan:</strong> Merangkum teori CFG, hierarki bahasa (Reguler ⊂ DCFL ⊂ CFL), masalah keputusan, serta transisi PDA–Mesin Turing di Buku 14.</p>
<details>
<summary><h3>A. Peta Ekuivalensi dan Inklusi Kelas Bahasa: Reguler ⊂neq DCFL ⊂neq CFL</h3></summary>
<p><strong>Catatan:</strong> Merangkum hierarki kelas bahasa Buku 12–13 dan contoh pemisahnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan Reguler ⊂neq DCFL ⊂neq Unambiguous CFL ⊂neq CFL beserta ketertutupan tiap kelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rantai inklusi sejati: Reguler ⊂neq DCFL ⊂neq Unambiguous CFL ⊂neq CFL.</li>
<li>Saksi pemisah: {aⁿbⁿ} ∈ DCFL \ Reguler; {ww^R} ∈ Unambiguous CFL? (atau {aⁿbⁿ} ∪ {aⁿb^{2n}}) ∈ CFL \ DCFL; {aⁿbⁿcᵐdᵐ} ∪ {aⁿbᵐcᵐdⁿ} ∈ CFL \ Unambiguous CFL; {aⁿbⁿcⁿ} ∉ CFL.</li>
<li>Ketertutupan komplemen/irisan: Reguler (ya/ya), DCFL (ya/tidak), CFL (tidak/tidak).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 6–7; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 &amp; Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hierarki CFL berada di antara bahasa reguler (Buku 12) dan bahasa peka-konteks/Turing (Buku 14). Bahasa yang dapat diuraikan deterministik termasuk DCFL (DPDA/LR(1)); kelas ini tertutup terhadap komplemen, tetapi tidak terhadap gabungan atau irisan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah L berhingga atau reguler dengan Pumping Lemma Reguler. 2) Untuk pencocokan satu pasangan terbalik (kurung atau aⁿbⁿ), tentukan apakah push→pop deterministik (DCFL) atau perlu menebak titik balik (CFL nondeterministik). 3) Untuk tiga besaran atau duplikasi ww, gunakan Pumping Lemma CFL untuk membuktikan L ∉ CFL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan L₁ = (ab)* ∈ Reguler; L₂ = {wcw^R} ∈ DCFL \ Reguler; L₃ = {ww^R} ∈ CFL \ DCFL; L₄ = {ww} ∉ CFL. Huruf c memisahkan DCFL dari CFL; w^R versus w memisahkan CFL dari Non-CFL. Latihan: Jika L₁, L₂ ∈ DCFL, apakah L₁ ∪ L₂ pasti DCFL? (kunci: tidak, misalnya {aⁿbⁿc*} ∪ {a*bⁿcⁿ} atau {aⁿbⁿ} ∪ {aⁿb^{2n}} bukan DCFL).</p>
<h4>Batas Cakupan</h4>
<p>Mencakup kelas Tipe-2; Tipe-1, Tipe-0, dan P/NP dibahas di Buku 14–15.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 1.E, Bab 2.D, dan Bab 5–6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua CFL tertutup terhadap komplemen karena Reguler dan DCFL memilikinya.</p>
</details>
<details>
<summary><h3>B. Peta Pemilihan Algoritma Parsing Berdasarkan Sifat Tata Bahasa dan Kebutuhan Proyek</h3></summary>
<p><strong>Catatan:</strong> Menyediakan panduan memilih parser berdasarkan Bab 7–17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih LL(1), Pratt, LALR(1), IELR(1), ALL(*), Packrat/PEG, Earley, atau CYK sesuai kebutuhan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tata bahasa kecil dan kontrol galat penting: Recursive Descent LL(1) + Pratt.</li>
<li>Tata bahasa besar, deklaratif, deterministik: LALR(1) (Bison/Menhir); gunakan IELR(1) untuk konflik R/R akibat penggabungan.</li>
<li>CFG ambigu atau perlu parsing umum (NLP/riset): Earley (O(n²) tak ambigu) atau CYK (untuk CNF).</li>
<li>Rujukan: Grune &amp; Jacobs (2008, Ed. 2, ISBN 978-0387202488) Bab 18; Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan parser menyeimbangkan ekspresivitas, waktu/ruang, pemeliharaan, dan pelaporan galat. Pemahaman CYK/Earley, LL(1)/Pratt, dan LALR(1) mencegah pemaksaan satu alat untuk semua masalah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) CFG umum atau berpotensi ambigu → Earley (atau GLR/CYK). 2) Deterministik dan parser tulisan tangan → Recursive Descent + Pratt. 3) Generator cepat bertabel ringkas → LALR(1)/Bison atau ANTLR4 (ALL(*)). 4) Parser scannerless cepat → PEG/Packrat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pilihan: (a) JSON → LL(1) recursive descent (~80 baris, O(n)); (b) ekspresi dinamis → Pratt (~40 baris, O(n)); (c) SQL lengkap → LALR(1) Bison/Lemon; (d) kalimat ambigu dalam NLP → Earley (hutan parse O(n³)). Latihan: Parser apa yang menerima langsung E → E + E | E * E | id tanpa presedensi atau penghapusan rekursi kiri? (kunci: Earley atau CYK setelah konversi CNF).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada rekayasa parser Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 7 (Earley/CYK), Bab 8–9 (LL), Bab 10–14 (LR/LALR), serta Bab 15–17 (Pratt/PEG/aplikasi).</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan LL(1) pada CFG ambigu atau memakai CYK O(n³) untuk kode sumber jutaan baris.</p>
</details>
<details>
<summary><h3>C. Masalah Keputusan CFG: Terputuskan (E_CFG, A_CFG) vs Tak Terputuskan (EQ_CFG, Ambiguitas)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan batas analisis statis CFG: masalah yang dapat dan tidak dapat diputuskan algoritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan masalah keputusan CFG terputuskan (decidable) dan tak terputuskan (undecidable).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Terputuskan: (1) Keanggotaan A_CFG (w ∈ L(G)? → CYK O(n³)); (2) kekosongan E_CFG (L(G) = ∅? → uji S generating, Bab 3.A); (3) keberhinggaan (cek siklus pada graf variabel berguna).</li>
<li>TAK Terputuskan: (1) kesetaraan EQ_CFG (L(G₁) = L(G₂)?); (2) universalitas ALL_CFG (L(G) = Σ*?); (3) ketidakteririsan (L(G₁) ∩ L(G₂) = ∅?); (4) ambiguitas CFG umum.</li>
<li>Khusus: kesetaraan dua DPDA (EQ_DPDA) TERPUTUSKAN, dibuktikan Sénizergues (1997/2001).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 4 §4.1 (Teorema 4.7–4.9) &amp; Bab 5 §5.1 (Teorema 5.13); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 7 §7.4 &amp; Bab 9 §9.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tidak seperti DFA/Regex Buku 12, yang masalah keputusannya (keanggotaan, kekosongan, kesetaraan, minimalitas) terputuskan, CFG memiliki batas ketakterputusan. Keanggotaan string dan kekosongan dapat diuji, tetapi kesetaraan bahasa atau ambiguitas CFG umum tidak dapat diputuskan algoritma universal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kekosongan E_CFG: hapus simbol non-generating (Bab 3.A); L(G) = ∅ ↔ S ∉ Gen. 2) Keanggotaan A_CFG: konversi ke CNF lalu jalankan CYK. 3) Kesetaraan/ambiguitas CFG umum tak memiliki algoritma universal (reduksi dari PCP/Halting Problem di Buku 14); LL(1)/LALR(1) hanya syarat cukup deterministik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G: S → AB | a, A → BC, B → CA, C → AB, T = {a} dan Gen₁ = {a, S}; A, B, C tidak generating. Karena S → a, L(G) = {a} dan tidak kosong. Tanpa S → a, S ∉ Gen sehingga L(G) = ∅. Latihan: Mengapa uji LL(1) atau LR(1) bukan pemutus ambiguitas CFG umum? (kunci: keduanya hanya syarat cukup tak ambigu; banyak CFG tak ambigu bukan LL(1) atau LR(1)).</p>
<h4>Batas Cakupan</h4>
<p>Mengklasifikasikan masalah decidable/undecidable CFG; bukti reduksi EQ_CFG dan ALL_CFG dibahas di Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Buku 13 dengan Decidability dan Reduksi di Buku 14.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap CYK yang memutuskan keanggotaan juga dapat memutuskan kesetaraan dua CFG.</p>
</details>
<details>
<summary><h3>D. Dari Stack Terbatas-LIFO (PDA) ke Pita Baca-Tulis Bebas (Mesin Turing di Buku 14)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan akses LIFO PDA dengan akses dua-arah pita Mesin Turing sebagai pengantar Buku 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana dua stack atau pita baca-tulis mengangkat daya komputasi hingga setara Mesin Turing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>PDA satu stack hanya mengakses puncak; akses dasar memerlukan pemindahan isi di atasnya.</li>
<li>Dua stack LIFO: satu menyimpan bagian kiri pita, satu bagian kanan; keduanya setara dengan Mesin Turing.</li>
<li>Mesin Turing (Buku 14) memakai pita baca-tulis tak terbatas dan kepala bergerak kiri/kanan (L/R), menggantikan dua stack.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 8 §8.2 &amp; §8.5.1 (Teorema 8.13); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 3 §3.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PDA tidak mengenali {aⁿbⁿcⁿ} atau {ww} karena satu stack LIFO hanya mencocokkan dua kuantitas berurutan, bukan menyimpan nilai untuk pencocokan berulang. Dua stack independen atau satu pita baca-tulis dua arah memungkinkan simulasi memori umum dan daya komputasi universal (Tipe-0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Simulasi pita TM: Stack-1 menyimpan sel kiri kepala (puncak = sel tepat di kiri); Stack-2 menyimpan sel dari kepala ke kanan (puncak = sel dibaca). 2) Gerak kanan (R): pop Stack-2, tulis simbol baru, push ke Stack-1. 3) Gerak kiri (L): pop Stack-1, push ke Stack-2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk {aⁿbⁿcⁿ} dengan dua stack: baca a, push ke Stack-1; baca b, pop a dari Stack-1 sambil push b ke Stack-2; baca c, pop b dari Stack-2. Jika kedua stack kosong di akhir, terima. Latihan: Berapa stack yang diperlukan PDA untuk menyamai Mesin Turing? (kunci: tepat 2 stack).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada intuisi arsitektur memori; 7-tupel Mesin Turing, multi-pita, dan Church-Turing Thesis dibahas di Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Bab 5–6 Buku 13 dengan Bab 1–2 Buku 14.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap stack ketiga atau keempat menambah daya komputasi di atas Mesin Turing; dua stack sudah setara.</p>
</details>
<details>
<summary><h3>E. Ringkasan Kepemilikan Materi Buku 13 terhadap Buku 12, Buku 14, dan Buku 15</h3></summary>
<p><strong>Catatan:</strong> Menetapkan batas cakupan rumpun Teori Komputasi dan Kompleksitas agar penulisan tidak tumpang tindih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan materi Buku 13 dan topik yang menjadi cakupan Buku 12, 14, atau 15.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 12: DFA, NFA, ε-NFA, Regex, Lemma Arden, Myhill–Nerode, Lexer/Flex, ReDoS.</li>
<li>Buku 13: CFG, Parse Tree, Ambiguitas/AST, CNF/GNF, PDA/DPDA, Pumping Lemma CFL, CYK, Earley, LL(1)/LL(k), LR(0)/SLR(1)/LALR(1)/LR(1), Pratt/PEG/Packrat, Bison/ANTLR4/DSL.</li>
<li>Buku 14: Mesin Turing, Church–Turing Thesis, Decidability, Halting Problem, PCP, reduksi ketakterputusan (termasuk bukti EQ_CFG).</li>
<li>Buku 15: kompleksitas waktu/ruang (P, NP, NP-Complete, Cook–Levin, SAT, Clique, reduksi polinomial).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2–4 &amp; Bab 7; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5–7 &amp; Bab 8–10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Buku 13 (*CFG dan Parsing: LL dan LR*) menjembatani bahasa reguler (Buku 12) dan komputabilitas umum (Buku 14), serta mendasari rekayasa parser dan DSL. Otomata berhingga dan analisis leksikal merujuk Buku 12; bukti ketakterputusan via reduksi Mesin Turing merujuk Buku 14.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan token lexer Buku 12 sebagai terminal parser Buku 13. 2) Jangan ulangi konstruksi Thompson atau minimisasi DFA Hopcroft; cukup rujuk Buku 12. 3) Jangan uraikan bukti Halting Problem atau P vs NP; nyatakan hasil decidability CFG di Subbab C dan arahkan bukti ke Buku 14–15.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pemisahan kompilator: Buku 12 menghasilkan `next_token()` (Flex/DFA); Buku 13 memakai `yyparse()` / `parse_expr()` untuk membentuk `AST` siap validasi tipe dan pengodean. Latihan: Pembuktian EQ_CFG tak terputuskan melalui reduksi PCP termasuk buku mana? (kunci: Buku 14 — Mesin Turing: Decidability dan Reduksi).</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan cakupan final 18 bab Buku 13 sebelum penulisan naskah.</p>
<h4>Keterkaitan</h4>
<p>Menyelaraskan kepemilikan materi dengan Buku 12 Bab 18.E serta pembuka Buku 14–15.</p>
<h4>Kesalahan umum</h4>
<p>Mengulang konstruksi Thompson/Subset Construction DFA dari Buku 12 atau menulis bukti reduksi Halting Problem Buku 14.</p>
</details>
</details>
